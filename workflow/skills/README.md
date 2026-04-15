# Skills (optional)

Add Cursor **Agent Skills** here: one folder per skill containing `SKILL.md` with YAML frontmatter (`name`, `description`, …).

## Included

- **`ingest-context/`** — unified ingest: reference sources (e.g. PDFs in `sources/` → `knowledge/`), structured questionnaire sync, or ad hoc pastes into `memory/` and project notes. Customize paths and the PDF→note table inside `ingest-context/SKILL.md`.
- **`read-source/`** — reliable text extraction for **PDF/DOCX** via `workflow/scripts/read_source_file.py` (use before quoting specs/tables/numbers).
- **`audit-repo/`** — structured tree-wide audit for a repo root (markdown wiki, static site, configs).
- **`research-subject/`** — directed research report (web + local docs/repos) with citations and next actions.

The bridge rule in `workflow/rules/workflow-pack-bridge.mdc` tells the AI to read skills from **`workflow/skills/`**. Cursor’s skill indexer may still need this path in Settings or a symlink — see pack `README.md`.

Copy more patterns from public Cursor skill examples or from packs like `agent_marceline`.

