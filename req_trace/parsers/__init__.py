"""Pick the right parser for a file by its extension."""

from pathlib import Path

from req_trace.models import Requirement


def parse_file(path: str) -> list[Requirement]:
    """Parse any supported spec file: .docx, .pdf, .xml, .json or .txt.

    - Choose the parser from the file extension (case-insensitive).
    - Raise ValueError for any other extension.
    - Every Requirement returned should have `source` set to the file name.

    Import the parsers inside this function, so a missing package only
    breaks the format that needs it.
    """
    raise NotImplementedError("TODO")
