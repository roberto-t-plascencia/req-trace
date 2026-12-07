"""Read requirements from a PDF with pdfplumber."""

from req_trace.models import Requirement


def parse_pdf(path: str) -> list[Requirement]:
    import pdfplumber
    from req_trace.parsers.text import extract_requirements

    with pdfplumber.open(path) as pdf:
        pages = [page.extract_text() or "" for page in pdf.pages]

    text = "\n\n".join(pages)               # join the pages with a blank line between them ("\n\n")
    return extract_requirements(text)