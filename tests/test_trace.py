from req_trace.cli import load_tests
from req_trace.models import Requirement
from req_trace.parsers import parse_file
from req_trace.trace import coverage_report, diff_requirements


def test_coverage_on_samples(samples):
    reqs = parse_file(str(samples / "charging_pad_spec.json"))
    report = coverage_report(reqs, load_tests(str(samples / "tests.json")))
    assert report["total"] == 8
    assert report["covered"] == 6
    assert report["coverage_pct"] == 75.0
    assert report["untested"] == ["REQ-005", "REQ-008"]
    assert report["unknown_refs"] == ["REQ-099"]
    assert len(report["matrix"]["REQ-001"]) == 2
    assert report["matrix"]["REQ-005"] == []


def test_coverage_with_no_requirements():
    assert coverage_report([], [])["coverage_pct"] == 0.0


def test_diff_on_samples(samples):
    old = parse_file(str(samples / "charging_pad_spec.json"))
    new = parse_file(str(samples / "charging_pad_spec_v2.json"))
    assert diff_requirements(old, new) == {
        "added": ["REQ-009"], "removed": ["REQ-008"], "changed": ["REQ-003"],
    }


def test_diff_ignores_section_moves():
    old = [Requirement("REQ-1", "Same text", "A")]
    new = [Requirement("REQ-1", "Same text", "B")]
    assert diff_requirements(old, new) == {"added": [], "removed": [], "changed": []}
