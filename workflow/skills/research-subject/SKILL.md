---
name: research-subject
description: >-
  Deep research on a subject with directed sources: web search, your wiki/vault, and/or your repos.
  Produces a structured report with citations, open questions, and recommended next actions. Use when
  the user says "research X", "deep dive X with sources", "compile what we know about X", or wants a
  write-up that includes links and references.
---

# Research subject (report)

**Goal:** Create a durable, structured research report on a topic, based on explicitly chosen sources:

- **Web** (search + fetch)
- **Your vault/wiki** (Obsidian markdown, `knowledge/`, `memory/`, or a separate wiki root)
- **Your repos** (code/docs in workspace roots)

## 0) Inputs (ask only if missing)

- **Subject:** what are we researching?
- **Scope / lens:** for what purpose? (e.g. “choose a tool”, “implement in Home Assistant”, “security review”)
- **Sources to use:** web only / local only / both. If local: which root(s) (pack, wiki root, repo root).
- **Output location:** one of:
  - `knowledge/<subject-slug>.md` (inside this pack)
  - `{wiki_root}/Research/<subject-slug>.md` (if the user has a wiki root)
  - `docs/<...>.md` in a target repo (if the user wants it there)

If the user doesn’t care, default to `knowledge/<subject-slug>.md` in this pack.

## 1) Research method

### A) Web pass (when enabled)

1. Run targeted searches with date/version qualifiers when relevant.
2. Open 3–10 high-signal sources.
3. Extract only what matters to the user’s scope; keep a short bibliography of URLs.

### B) Local pass (when enabled)

1. Read the most relevant hub docs first (`AGENT.md`, `README.md`, `memory/Memory-Map.md`, then scoped memories).
2. Search the chosen roots for existing notes/code about the subject.
3. Prefer updating/merging into existing canonical notes instead of duplicating.

### C) Synthesis

Reconcile conflicts between sources. If sources disagree, say so and record uncertainty.

## 2) Report format

Write a single markdown report with:

- **Summary** (5–10 bullets)
- **Key concepts / definitions** (short)
- **Findings** (grouped by theme)
- **Trade-offs** (pros/cons, risks, operational concerns)
- **Implementation notes** (only if relevant: concrete steps, gotchas, prerequisites)
- **Open questions** (what to verify next)
- **Recommendations / next actions** (ordered)
- **Sources** (links + local file references)

## 3) Quality bar

- Cite sources for claims that matter.
- Avoid dumping raw search results; distill.
- Keep the report actionable for follow-up work in Cursor.

