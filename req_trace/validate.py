"""Check test cases the LLM returns before trusting them. Practice problem 3."""

from req_trace.models import TestCase

REQUIRED_FIELDS = {"req_id": str, "title": str, "steps": list, "expected": str}


def validate_test_case(data: dict) -> list[str]:
    errors = []
    for field, expected_type in REQUIRED_FIELDS.items():
        if field not in data:
            errors.append(f"missing {field}")
        elif not isinstance(data[field], expected_type):
            errors.append(f"{field} should be {expected_type.__name__}")

    steps = data.get("steps")
    if isinstance(steps, list):
        if not steps:                                  # the list is empty
            errors.append("steps is empty")
        elif not all(isinstance(s, str) for s in steps):  # every step is a string
            errors.append("steps must all be strings")
    return errors

def parse_test_cases(raw: str) -> tuple[list[TestCase], list[str]]:
    import json, re

    raw = re.sub(r"^\s*```(?:json)?\s*|\s*```\s*$", "", raw)

    try:
        data = json.loads(raw)
    except json.JSONDecodeError as e:
        return [], [f"invalid JSON: {e.msg}"]

    if not isinstance(data, list):
        return [], ["expected a JSON array"]

    cases, errors = [], []
    for i, item in enumerate(data):
        item_errors = validate_test_case(item)
        if item_errors:
            errors += [f"item {i}: {e}" for e in item_errors]
        else:
            cases.append(TestCase(**item))
    return cases, errors
