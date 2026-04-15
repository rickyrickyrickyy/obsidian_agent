---
name: ingest-context
description: >-
  Ingests new information into this agent pack: reference PDFs or long sources,
  structured questionnaires or capture docs, or ad hoc pastes. Routes outputs to
  knowledge notes, project docs you define, memory, or drafts. Use when the user
  says ingest, sync context, process this questionnaire, load a book/source, or
  apply a large paste to the vault/pack.
---

# Ingest context (unified)

**Pack root:** the folder containing `AGENT.md` (e.g. `agents/agent_template/`). Paths below are from that root unless you open only this folder in Cursor (then drop the prefix).

**Workspace:** Other git repos and project trees are separate roots — **discover them from the workspace**; do not assume fixed paths.

**Optional wiki:** If you maintain a separate wiki/vault folder (Obsidian “program wiki”), treat it as another workspace root and write outputs there when the user directs. Keep this skill generic: do not hardcode a specific wiki path; ask for the intended `wiki_root` when placement matters.

## 1) Choose a route (agent)

| User intent / input | Route | Primary outputs |
| --- | --- | --- |
| PDFs or books in `sources/` (or path user gives), “re-ingest handbooks” | **A — Reference / corpus** | `knowledge/*.md`, optional index note (e.g. `references.md`), optional `memory/` |
| A structured questionnaire, intake form, or “sync answers into project state” | **B — Structured capture** | Canonical notes you maintain (see §B), scoped `memory/*.memory.md`, `Memory-Map.md` if durable |
| Large paste, new `.md`, chat dump, “put this in the agent pack” | **C — Ad hoc chunk** | Triage: `memory/` + relevant project files + optional `knowledge/` draft |

If unclear, ask **one** question: *reference source, structured capture, or free-form context?*

---

## A) Reference / corpus (PDFs, manuals, books)

**Canonical inputs:** `sources/*.pdf` (or other files the user names) — create `sources/` if missing.

**PDF → knowledge note mapping:** Extend this table in this skill (or in `README.md`) as you add sources:

| PDF (example) | Knowledge note (example) |
| --- | --- |
| _(add rows)_ | `knowledge/<short-topic-slug>.md` |

**Procedure:** Inventory `sources/` → for each mapped file, extract text reliably for PDFs/DOCX using **`workflow/skills/read-source/SKILL.md`** (`workflow/scripts/read_source_file.py`) when accuracy matters → update matching `knowledge/*.md` with frontmatter (`status`, `source_pdf`, `ingested_at`, anchors or chapter map) → refresh a single **index** note listing corpus (e.g. root `references.md` or section in `AGENT.md`) → optional `memory/YYYY-MM-DD_<slug>.memory.md` for major milestones. Large books: prefer **lookup strategy** and section index, not a full paste summary.

---

## B) Structured capture (questionnaires, intake, forms)

**Inputs:** Paths **you define** for your project (examples: `captures/intake.md`, `research/questions-answered.md`). Document the canonical paths in `AGENT.md` or `README.md` so agents stay consistent.

**Procedure:** Read new answers → synthesize into bullets → update the **canonical** destination notes the user chose (e.g. area-specific context files in another repo, or `knowledge/<topic>.md`) → preserve any **locked** or **baseline** sections; add **Contradictions** when new text disagrees with existing locked content → `memory/YYYY-MM-DD_<slug>.memory.md` for cross-cutting facts → add to `memory/Memory-Map.md` **High-value** list when the note is durable.

**Rules:** Do not treat questionnaire answers as final contract unless the user says so; flag conflicts explicitly.

---

## C) Ad hoc chunk (anything else)

1. **Classify:** project work / personal workflow / reference / mixed.
2. **Place:**
   - **Durable decisions, risks, preferences** → `memory/YYYY-MM-DD_<slug>.memory.md` with `domain:` / `tags:` + optional `Memory-Map.md` bullet.
   - **Topic-specific working state** → the user’s designated note(s) in this pack or another workspace root (short section, no wall of paste).
   - **Long technical drafts** → `knowledge/<descriptive-name>.md` or a path in another repo + one-line link from a hub note.
   - **New reference PDF** → add to `sources/`, add row to **§A table**, run route A.
3. **Never:** silently overwrite sections the user marks as locked or baseline; append contradictions or ask first.
4. **Reply:** List files touched and what was **not** merged (if ambiguous).

---

## Verification (any route)

- [ ] Outputs match any **workflow doc** the user points to (e.g. `AGENT.md`, project `CONTRIBUTING.md`).
- [ ] No contradictory “locked” claims without a **Contradictions** callout.
- [ ] For route A: every mapped `sources/*` file has a corresponding `knowledge/*.md` (or explicit stub) and appears in the corpus index.
- [ ] Memory writes use tiered-friendly frontmatter where possible (`domain`, `tags`).
