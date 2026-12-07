"""Traceability: which requirements are tested, and what changed. Practice problems 2 and 4."""

from req_trace.models import Requirement, TestCase


def coverage_report(requirements: list[Requirement], tests: list[TestCase]) -> dict:
    """Return a traceability report:

        {
          "total": 8,                          # number of requirements
          "covered": 6,                        # requirements with at least one test
          "coverage_pct": 75.0,                # rounded to 1 decimal; 0.0 if no requirements
          "untested": ["REQ-006", ...],        # sorted
          "unknown_refs": ["REQ-099"],         # req_ids in tests that match no requirement, sorted
          "matrix": {"REQ-001": ["Title A", ...], ...}  # every requirement id -> test titles, sorted by id
        }
    """
    raise NotImplementedError("TODO: practice problem 2")


def diff_requirements(old: list[Requirement], new: list[Requirement]) -> dict:
    """Compare two versions of a spec by requirement id.

    Return {"added": [...], "removed": [...], "changed": [...]}, each sorted.
    "changed" means the same id with different text.
    Tests linked to changed or removed requirements need review.
    """
    raise NotImplementedError("TODO: practice problem 4")


def format_report(report: dict) -> str:
    """Return the coverage report as readable text for the terminal (any layout you like)."""
    raise NotImplementedError("TODO")
