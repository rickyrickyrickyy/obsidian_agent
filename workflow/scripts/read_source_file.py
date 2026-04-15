#!/usr/bin/env python3
"""
Extract plain text from PDF or DOCX for agent workflows.

Why:
- The editor `Read` tool is great for text/code but is not a guaranteed path for
  PDFs/Word (binary layout, truncation, scan-only PDFs without OCR).
- This script provides a reliable way to extract text for quoting specs,
  indexing, and ingestion workflows.

Dependencies:
  - PDF: PyMuPDF (import fitz) preferred; falls back to pypdf if fitz missing.
  - DOCX: python-docx.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path


def _extract_pdf_fitz(path: Path, page_start: int, page_end: int | None) -> str:
    import fitz  # type: ignore

    doc = fitz.open(path)
    try:
        n = len(doc)
        end = n if page_end is None else min(page_end, n)
        start = max(0, page_start - 1)
        if start >= n:
            return ""
        parts: list[str] = []
        for i in range(start, end):
            parts.append(doc.load_page(i).get_text())
        return "\n".join(parts)
    finally:
        doc.close()


def _extract_pdf_pypdf(path: Path, page_start: int, page_end: int | None) -> str:
    from pypdf import PdfReader

    reader = PdfReader(str(path))
    n = len(reader.pages)
    end = n if page_end is None else min(page_end, n)
    start = max(0, page_start - 1)
    if start >= n:
        return ""
    parts: list[str] = []
    for i in range(start, end):
        t = reader.pages[i].extract_text()
        if t:
            parts.append(t)
    return "\n".join(parts)


def extract_pdf(path: Path, page_start: int = 1, page_end: int | None = None) -> str:
    try:
        return _extract_pdf_fitz(path, page_start, page_end)
    except ImportError:
        try:
            return _extract_pdf_pypdf(path, page_start, page_end)
        except ImportError as e:
            raise SystemExit(
                "PDF extraction needs PyMuPDF (`pip install pymupdf`) or pypdf (`pip install pypdf`)."
            ) from e


def extract_docx(path: Path) -> str:
    try:
        import docx  # type: ignore
    except ImportError as e:
        raise SystemExit("DOCX extraction needs python-docx: pip install python-docx") from e

    document = docx.Document(str(path))
    return "\n".join(p.text for p in document.paragraphs if p.text.strip())


def main() -> None:
    p = argparse.ArgumentParser(description="Extract text from PDF or DOCX.")
    p.add_argument("file", type=Path, help="Path to .pdf or .docx")
    p.add_argument("--page-start", type=int, default=1, help="PDF: first page (1-based)")
    p.add_argument(
        "--page-end",
        type=int,
        default=None,
        help="PDF: last page inclusive (default: all pages)",
    )
    p.add_argument(
        "-o",
        "--output",
        type=Path,
        default=None,
        help="Write text here instead of stdout (UTF-8)",
    )
    args = p.parse_args()

    path: Path = args.file
    if not path.is_file():
        raise SystemExit(f"Not a file: {path}")

    suffix = path.suffix.lower()
    if suffix == ".pdf":
        text = extract_pdf(path, page_start=args.page_start, page_end=args.page_end)
    elif suffix == ".docx":
        if args.page_start != 1 or args.page_end is not None:
            print("Warning: --page-start/--page-end apply to PDF only; ignored for DOCX.", file=sys.stderr)
        text = extract_docx(path)
    else:
        raise SystemExit(f"Unsupported type {suffix!r}; use .pdf or .docx")

    if args.output:
        args.output.write_text(text, encoding="utf-8", newline="\n")
    else:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
        sys.stdout.write(text)


if __name__ == "__main__":
    main()

