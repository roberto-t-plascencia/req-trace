"""Read requirements from a Word document with python-docx."""

from req_trace.models import Requirement


def parse_docx(path: str) -> list[Requirement]:
    import re
    import docx
    from req_trace.parsers.text import REQ_LINE

    reqs = []
    section = None

    for p in docx.Document(path).paragraphs:
        if p.style.name.startswith("Heading"):
            section = re.sub(r"^\s*\d+\.?\s*", "", p.text).strip()    # p.text is "1. Power"; you want "Power"
            continue

        m = REQ_LINE.match(p.text)
        if m:
            reqs.append(Requirement(id=m.group(1), text=m.group(2).strip(), section=section))

    return reqs
