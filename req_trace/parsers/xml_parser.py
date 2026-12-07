"""Read requirements from XML with the standard library."""

from req_trace.models import Requirement


def parse_xml(path: str) -> list[Requirement]:
    import xml.etree.ElementTree as ET

    root = ET.parse(path).getroot()
    return [
        Requirement(
            id=el.get("id"),
            text=(el.findtext("text") or "").strip(),
            section=el.get("section"),
        )
        for el in root.iter("requirement")
    ]