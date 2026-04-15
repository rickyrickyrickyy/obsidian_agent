---
name: read-source
description: >-
  Choose how to read sources reliably: PDF and DOCX via workflow/scripts/read_source_file.py
  (reliable text extraction); markdown/plain text via Read. Use when accuracy matters for
  quoting specs, tables, or numbers.
---

# Read source files (PDF / DOCX / text)

**Goal:** **Reliable text** from `.pdf` and `.docx`. The editor `Read` tool is great for `.md`, `.txt`, `.csv`, and code — it is **not** a guaranteed path for PDF/Word (binary layout, truncation, or scan-only PDFs without OCR).

## Choose the tool

| Input | Tool | Notes |
| --- | --- | --- |
| `.md`, `.txt`, `.csv`, `.json`, `.yaml`, source code | **Cursor `Read`** | Fast, diff-friendly. |
| `.pdf` | **`workflow/scripts/read_source_file.py`** | Prefer for summarizing, quoting specs, indexing, or ingest. Optionally cap pages (`--page-end`) for huge manuals. |
| `.docx` | **`workflow/scripts/read_source_file.py`** | Paragraph text; tables are best-effort (extend script if you need table extraction). |
| `.doc` (legacy Word) | **Not supported** by script | Convert to `.docx`, or export; do not pretend full text without conversion. |
| **Scanned PDF** (image-only pages) | Script returns little or garbage | Flag **OCR required**; do not invent technical values. |

## Command (run from a shell)

Pack root is the directory containing `AGENT.md` (e.g. `agents/agent_template/`). Script path:

`workflow/scripts/read_source_file.py`

Pass `file` as absolute path or relative to your **shell cwd**.

```bash
# Full PDF to stdout (can be large)
python workflow/scripts/read_source_file.py "sources/manual.pdf"

# First 10 pages only (faster, smaller context)
python workflow/scripts/read_source_file.py "path/to/manual.pdf" --page-start 1 --page-end 10

# Write to a scratch file for repeated grep
python workflow/scripts/read_source_file.py "path/to/spec.pdf" -o _extracted.txt
```

**DOCX:**

```bash
python workflow/scripts/read_source_file.py "path/to/letter.docx"
```

## Dependencies

- **PDF:** `pip install pymupdf` (preferred) **or** `pip install pypdf` (fallback).
- **DOCX:** `pip install python-docx`.
- Optional pin file: `workflow/scripts/requirements-read-source.txt` (`pip install -r ...`).

If `pip` fails in a restricted environment, run outside that environment or use the user’s Python where packages can be installed.

## Integration

- **Ingest:** `workflow/skills/ingest-context/SKILL.md` route A — use this script instead of relying on `Read` for PDFs/DOCX when accuracy matters.

