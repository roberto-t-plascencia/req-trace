"""Pull requirements out of plain text. Practice problem 1.

The PDF parser reuses this, so get it working first.
"""

import re

from req_trace.models import Requirement

# Hints, not requirements: you can change these.
REQ_LINE = re.compile(r"^\s*(REQ-\d+)\s*[:\-]\s*(.+)$")   # "REQ-001: The pad shall ..."
SECTION_LINE = re.compile(r"^\s*\d+\.?\s+([A-Z][A-Za-z &/-]+)\s*$")  # "1. Power"


def extract_requirements(text: str, source: str | None = None) -> list[Requirement]:
    """Return every requirement in `text`, in the order they appear.

    Rules (the tests in tests/test_parsers.py check each one):
    - A line like "REQ-001: The pad shall ..." or "REQ-002 - The pad shall ..."
      starts a requirement. Strip whitespace from the text.
    - A heading line like "1. Power" sets the section for the requirements below it.
    - A non-blank line right after a requirement line (no blank line between)
      continues that requirement: join it to the text with a single space.
    - A blank line ends the current requirement. Other lines are ignored.
    - Set `source` on every Requirement you return.
    """
    requirements = []
    section = None
    current = None

    for line in text.splitlines():
        if not line.strip():
            current = None  # a blank line ends the requirement
            continue

        m = REQ_LINE.match(line)
        if m: 
            current = Requirement (
                id = m.group(1),
                text= m.group(2).strip(),
                section= section,
                source= source,
            ) 

            requirements.append(current)
            continue

        h = SECTION_LINE.match(line)
        if h:
            section = h.group(1)                  # the heading name from the regex
            continue

        if current is not None:          
            current.text += " " + line.strip()                            # add this line to current.text with one space

    return requirements