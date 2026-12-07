"""Read requirements from JSON."""

from req_trace.models import Requirement


def parse_json(path: str) -> list[Requirement]:
    """Return the requirements in a .json file shaped like samples/charging_pad_spec.json:

        {"requirements": [{"id": "REQ-001", "section": "Power", "text": "..."}]}
    """
    import json

    with open(path, encoding="utf-8") as f:
        data = json.load(f)                          # load the file into a dict

    return [
        Requirement(id= item["id"], text=item["text"], section=item.get("section"))
        for item in data["requirements"]
    ]