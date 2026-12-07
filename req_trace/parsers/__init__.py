"""Pick the right parser for a file by its extension."""

from pathlib import Path

from req_trace.models import Requirement


def parse_file(path: str) -> list[Requirement]:
    ext = Path(path).suffix.lower()        # ".PDF" -> ".pdf"

    if ext == ".json":
        from req_trace.parsers.json_parser import parse_json
        reqs = parse_json(path)
    elif ext == ".txt":
        from req_trace.parsers.text import extract_requirements
        reqs = extract_requirements(Path(path).read_text(encoding="utf-8"))
    elif ext == ".xml":
        from req_trace.parsers.xml_parser import parse_xml
        reqs = parse_xml(path)
    elif ext == ".docx":
        from req_trace.parsers.docx_parser import parse_docx
        reqs = parse_docx(path)
    elif ext == ".pdf":
        from req_trace.parsers.pdf_parser import parse_pdf
        reqs = parse_pdf(path)
    else:
        raise ValueError(f"Unsupported file extension: {ext}")  # the error type the docstring asks for, with a message

    for r in reqs:
         r.source = Path(path).name                    # just the file name, not the full path (hint: Path(path).name)
    return reqs
