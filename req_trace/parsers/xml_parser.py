"""Read requirements from XML with the standard library."""

from req_trace.models import Requirement


def parse_xml(path: str) -> list[Requirement]:
    """Return the requirements in an .xml file shaped like samples/charging_pad_spec.xml:

        <requirement id="REQ-001" section="Power"><text>...</text></requirement>

    Hint: xml.etree.ElementTree.parse(path).getroot().iter("requirement")
    """
    raise NotImplementedError("TODO")
