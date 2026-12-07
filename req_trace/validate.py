"""Check test cases the LLM returns before trusting them. Practice problem 3."""

from req_trace.models import TestCase

REQUIRED_FIELDS = {"req_id": str, "title": str, "steps": list, "expected": str}


def validate_test_case(data: dict) -> list[str]:
    """Return a list of problems with one test case (an empty list means it's valid).

    Messages the tests expect:
    - "missing <field>"                for each missing field in REQUIRED_FIELDS
    - "<field> should be <type name>"  for a wrong type, e.g. "steps should be list"
    - "steps is empty"                 when steps is an empty list
    - "steps must all be strings"      when any step is not a string
    """
    raise NotImplementedError("TODO: practice problem 3")


def parse_test_cases(raw: str) -> tuple[list[TestCase], list[str]]:
    """Parse the model's raw output: a JSON array of test case objects.

    Return (valid_test_cases, errors). Never raise.
    - Invalid JSON -> ([], ["invalid JSON: <message>"])
    - Not a list   -> ([], ["expected a JSON array"])
    - For each item, prefix its errors with its position: "item 1: missing title"
      (positions start at 0). Valid items become TestCase objects.
    - Models often wrap JSON in ```json fences: strip those first.
    """
    raise NotImplementedError("TODO")
