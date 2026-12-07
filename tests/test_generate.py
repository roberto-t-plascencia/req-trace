import json

import pytest

from req_trace.generate import GenerationError, build_prompt, generate_test_cases
from req_trace.models import Requirement

REQ = Requirement("REQ-003", "The pad shall stop power transfer within 2 seconds.", "Safety")
GOOD = json.dumps([{"req_id": "REQ-003", "title": "Coin test", "steps": ["Place coin"], "expected": "Stops in 2 s"}])


class FakeLLM:
    """Stands in for Claude: returns canned replies and records every prompt."""

    def __init__(self, *replies):
        self.replies = list(replies)
        self.prompts = []

    def __call__(self, prompt):
        self.prompts.append(prompt)
        return self.replies.pop(0)


def test_prompt_includes_requirement():
    prompt = build_prompt(REQ)
    assert "REQ-003" in prompt and "2 seconds" in prompt


def test_prompt_includes_feedback():
    assert "missing title" in build_prompt(REQ, feedback=["item 0: missing title"])


def test_returns_valid_cases_first_try():
    llm = FakeLLM(GOOD)
    cases = generate_test_cases(REQ, llm)
    assert [c.title for c in cases] == ["Coin test"]
    assert len(llm.prompts) == 1


def test_retries_with_feedback_after_bad_output():
    llm = FakeLLM("not json", GOOD)
    cases = generate_test_cases(REQ, llm)
    assert len(cases) == 1
    assert "invalid JSON" in llm.prompts[1]


def test_wrong_req_id_counts_as_error():
    wrong = json.dumps([{"req_id": "REQ-999", "title": "X", "steps": ["a"], "expected": "b"}])
    llm = FakeLLM(wrong, GOOD)
    assert [c.req_id for c in generate_test_cases(REQ, llm)] == ["REQ-003"]


def test_gives_up_after_max_attempts():
    with pytest.raises(GenerationError):
        generate_test_cases(REQ, FakeLLM("bad", "still bad"), max_attempts=2)
