import pytest

from req_trace.parsers import parse_file
from req_trace.parsers.text import extract_requirements

EXPECTED_IDS = [f"REQ-00{i}" for i in range(1, 9)]
REQ_004 = "The pad surface temperature shall not exceed 41 °C during continuous charging at 25 °C ambient."


# --- text parser (practice problem 1) ---

def test_extracts_colon_and_dash_formats():
    reqs = extract_requirements("REQ-1: First thing.\nREQ-2 - Second thing.")
    assert [(r.id, r.text) for r in reqs] == [("REQ-1", "First thing."), ("REQ-2", "Second thing.")]


def test_ignores_other_lines():
    assert extract_requirements("Title\n\nSome note\n") == []


def test_heading_sets_section():
    reqs = extract_requirements("1. Power\nREQ-1: A.\n2. Safety\nREQ-2: B.")
    assert [r.section for r in reqs] == ["Power", "Safety"]


def test_continuation_line_is_joined():
    reqs = extract_requirements("REQ-1: Starts here\n    and ends here.")
    assert reqs[0].text == "Starts here and ends here."


def test_blank_line_ends_requirement():
    reqs = extract_requirements("REQ-1: Done.\n\nNote: not part of it.")
    assert reqs[0].text == "Done."


def test_source_is_set():
    assert extract_requirements("REQ-1: A.", source="spec.txt")[0].source == "spec.txt"


# --- every sample format gives the same 8 requirements ---

@pytest.mark.parametrize("name", [
    "charging_pad_spec.txt",
    "charging_pad_spec.docx",
    "charging_pad_spec.pdf",
    "charging_pad_spec.xml",
    "charging_pad_spec.json",
])
def test_sample_formats(samples, name):
    reqs = parse_file(str(samples / name))
    assert [r.id for r in reqs] == EXPECTED_IDS
    by_id = {r.id: r for r in reqs}
    assert by_id["REQ-004"].text == REQ_004
    assert by_id["REQ-004"].section == "Safety"
    assert by_id["REQ-006"].section == "User Interface"
    assert all(r.source == name for r in reqs)


def test_unknown_extension_raises():
    with pytest.raises(ValueError):
        parse_file("spec.rtf")
