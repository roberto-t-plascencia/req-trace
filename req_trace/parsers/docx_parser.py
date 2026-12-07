"""Read requirements from a Word document with python-docx."""

from req_trace.models import Requirement


def parse_docx(path: str) -> list[Requirement]:
    """Return the requirements in a .docx file.

    - Paragraphs whose style name starts with "Heading" set the current section.
      Strip any leading number: "1. Power" -> "Power".
    - Other paragraphs that start with "REQ-" are requirements (same format as
      the text parser).
    - Bonus: also read requirements from tables, if a spec puts them there.

    Hint: docx.Document(path).paragraphs, p.style.name, p.text
    """
    raise NotImplementedError("TODO")
