"""Text from a PDF, a Word document and a spreadsheet, best effort and never raising on a file it cannot read.

Each extractor returns ``None`` when its optional library is not installed or the file yields nothing, so the caller falls back to
an honest note. No hard dependency: ``pypdf`` (or ``PyPDF2``) for PDF, ``python-docx`` for ``.docx``, ``openpyxl`` for ``.xlsx``.
"""
from __future__ import annotations

import importlib
import io
from typing import List, Optional


def extract_pdf(data: bytes) -> Optional[str]:
    """Extract text from a PDF IF a light extractor is already installed; else None.

    No hard dependency: tries pypdf then PyPDF2 (common, optional). Returns None if neither is
    available or extraction yields nothing, so the caller falls back to a binary note.
    """
    for modname, reader_attr in (("pypdf", "PdfReader"), ("PyPDF2", "PdfReader")):
        try:
            mod = __import__(modname)
        except ImportError:
            continue
        try:
            reader = getattr(mod, reader_attr)(io.BytesIO(data))
            pages = [(p.extract_text() or "") for p in reader.pages]
            text = "\n".join(pages).strip()
            return text or None
        except Exception:  # noqa: BLE001 - a broken or encrypted PDF just falls to the note
            return None
    return None


def extract_docx(data: bytes) -> Optional[str]:
    """Extract text from a .docx IF python-docx is installed; else None."""
    try:
        docx = importlib.import_module("docx")  # python-docx, optional
    except ImportError:
        return None
    try:
        document = docx.Document(io.BytesIO(data))
        text = "\n".join(p.text for p in document.paragraphs).strip()
        return text or None
    except Exception:  # noqa: BLE001
        return None


def extract_xlsx(data: bytes) -> Optional[str]:
    """Extract cell text from a .xlsx IF openpyxl is installed; else None.

    One block per sheet, one tab-separated line per non-empty row, cached cell VALUES (not
    formulas). Bounded: at most 20 sheets and 5000 rows per sheet, so a huge workbook cannot stall
    a turn."""
    try:
        openpyxl = importlib.import_module("openpyxl")
    except ImportError:
        return None
    try:
        workbook = openpyxl.load_workbook(io.BytesIO(data), read_only=True, data_only=True)
        blocks: List[str] = []
        for sheet in list(workbook.worksheets)[:20]:
            rows: List[str] = []
            for index, row in enumerate(sheet.iter_rows(values_only=True)):
                if index >= 5000:
                    rows.append("... (more rows not shown)")
                    break
                cells = ["" if value is None else str(value) for value in row]
                if any(cells):
                    rows.append("\t".join(cells).rstrip())
            blocks.append(f"## Sheet: {sheet.title}\n" + "\n".join(rows))
        workbook.close()
        return "\n\n".join(blocks).strip() or None
    except Exception:  # noqa: BLE001
        return None
