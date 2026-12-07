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
    """Return the prompt for one requirement.

    Include: the requirement id, section and text; the exact JSON shape you want
    back (an array of {"req_id", "title", "steps", "expected"}); an instruction to
    return only JSON; and, when `feedback` is given, the errors from the last try
    so the model can fix them.
    """
    raise NotImplementedError("TODO")


def generate_test_cases(req: Requirement, llm: LLM, max_attempts: int = 2) -> list[TestCase]:
    """Draft test cases for `req`.

    - Call llm(build_prompt(req)) and parse the result with parse_test_cases().
    - If there are errors, call again with build_prompt(req, feedback=errors).
    - Drop any test case whose req_id doesn't match req.id, and count that as an error.
    - Return the test cases once a try has no errors.
    - Raise GenerationError after max_attempts tries that still have errors.
    """
    raise NotImplementedError("TODO")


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
