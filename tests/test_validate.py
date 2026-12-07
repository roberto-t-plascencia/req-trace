from req_trace.models import TestCase
from req_trace.validate import parse_test_cases, validate_test_case

GOOD = {"req_id": "REQ-1", "title": "T", "steps": ["do it"], "expected": "works"}


def test_valid_case_has_no_errors():
    assert validate_test_case(GOOD) == []


def test_missing_field():
    data = {k: v for k, v in GOOD.items() if k != "title"}
    assert validate_test_case(data) == ["missing title"]


def test_wrong_type():
    assert validate_test_case({**GOOD, "steps": "do it"}) == ["steps should be list"]


def test_empty_steps():
    assert validate_test_case({**GOOD, "steps": []}) == ["steps is empty"]


def test_non_string_step():
    assert validate_test_case({**GOOD, "steps": ["ok", 3]}) == ["steps must all be strings"]


def test_parse_valid_array():
    cases, errors = parse_test_cases('[{"req_id": "REQ-1", "title": "T", "steps": ["a"], "expected": "b"}]')
    assert errors == []
    assert cases == [TestCase("REQ-1", "T", ["a"], "b")]


def test_parse_strips_code_fences():
    raw = '```json\n[{"req_id": "REQ-1", "title": "T", "steps": ["a"], "expected": "b"}]\n```'
    cases, errors = parse_test_cases(raw)
    assert errors == [] and len(cases) == 1


def test_parse_invalid_json_never_raises():
    cases, errors = parse_test_cases('[{"req_id": ')
    assert cases == [] and errors[0].startswith("invalid JSON")


def test_parse_not_a_list():
    assert parse_test_cases('{"req_id": "REQ-1"}') == ([], ["expected a JSON array"])


def test_parse_reports_item_position():
    raw = '[{"req_id": "REQ-1", "title": "T", "steps": ["a"], "expected": "b"}, {"req_id": "REQ-1"}]'
    cases, errors = parse_test_cases(raw)
    assert len(cases) == 1
    assert "item 1: missing title" in errors
