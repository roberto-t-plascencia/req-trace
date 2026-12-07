"""Read requirements from a PDF with pdfplumber."""

from req_trace.models import Requirement


def parse_pdf(path: str) -> list[Requirement]:
    """Return the requirements in a .pdf file.

    Extract the text of every page, join the pages with blank lines, and hand
    it to extract_requirements() from parsers/text.py.

    Hint: with pdfplumber.open(path) as pdf: page.extract_text() or ""
    """
    raise NotImplementedError("TODO")
