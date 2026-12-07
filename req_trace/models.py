"""Shared data types. These are complete; every other module builds on them."""

from dataclasses import dataclass, field, asdict
from typing import Optional


@dataclass
class Requirement:
    """One requirement pulled from a spec document."""

    id: str                        # e.g. "REQ-001"
    text: str                      # e.g. "The pad shall deliver up to 15 W ..."
    section: Optional[str] = None  # e.g. "Power"
    source: Optional[str] = None   # file it came from, e.g. "charging_pad_spec.pdf"

    def to_dict(self) -> dict:
        return asdict(self)


@dataclass
class TestCase:
    """One test case, linked to the requirement it verifies."""

    __test__ = False               # tell pytest this is not a test class

    req_id: str
    title: str
    steps: list[str] = field(default_factory=list)
    expected: str = ""

    def to_dict(self) -> dict:
        return asdict(self)
