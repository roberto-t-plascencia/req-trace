"""Ask an LLM to draft test cases for a requirement.

The core function takes `llm` as a plain function (prompt in, text out), so the
tests can pass a fake one and never call a real model.
"""

from typing import Callable

from req_trace.models import Requirement, TestCase
from req_trace.validate import parse_test_cases

LLM = Callable[[str], str]
DEFAULT_MODEL = "claude-sonnet-4-5"   # check the current model name in Anthropic's docs


class GenerationError(Exception):
    """The model could not produce valid test cases."""


def build_prompt(req: Requirement, feedback: list[str] | None = None) -> str:
    prompt = (
        f"Write test cases for requirement {req.id} ({req.section}):\n"
        f"{req.text}\n\n"
        "Return only a JSON array. Each item must have:\n"
        '  "req_id": "' + req.id + '",\n'
        '  "title": a short title,\n'
        '  "steps": a list of step strings,\n'
        '  "expected": the measurable expected result.\n'
        "Include at least one boundary or failure case."
    )
    if feedback:
        prompt += "\n\nFix these errors from your last answer:\n" + "\n".join(feedback)
    return prompt


def generate_test_cases(req: Requirement, llm: LLM, max_attempts: int = 2) -> list[TestCase]:
    feedback = None
    for _ in range(max_attempts):
        raw = llm(build_prompt(req, feedback))
        cases, errors = parse_test_cases(raw)

        wrong = [c for c in cases if c.req_id != req.id]
        errors += [f"wrong req_id {c.req_id}" for c in wrong]
        cases = [c for c in cases if c.req_id == req.id]

        if not errors:
            return cases
        feedback = errors
    raise GenerationError("; ".join(feedback or ["generation failed"]))


def claude_llm(model: str = DEFAULT_MODEL) -> LLM:
    """Return an `llm` function backed by Claude (needs ANTHROPIC_API_KEY).

    Hint:
        client = anthropic.Anthropic()
        resp = client.messages.create(model=model, max_tokens=2000,
                                      messages=[{"role": "user", "content": prompt}])
        text = resp.content[0].text
    Stretch: turn this into an agent loop with a get_requirement tool, as in the
    Python refresher section of the prep doc.
    """
    raise NotImplementedError("TODO")
