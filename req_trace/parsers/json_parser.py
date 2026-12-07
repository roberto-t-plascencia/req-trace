"""Read requirements from JSON."""

from req_trace.models import Requirement


def parse_json(path: str) -> list[Requirement]:
    """Return the requirements in a .json file shaped like samples/charging_pad_spec.json:

        {"requirements": [{"id": "REQ-001", "section": "Power", "text": "..."}]}
    """
    raise NotImplementedError("TODO")
