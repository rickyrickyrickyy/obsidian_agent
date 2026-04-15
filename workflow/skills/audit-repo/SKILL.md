---
name: audit-repo
description: >-
  Audits and (optionally) edits files across a repo root: markdown, HTML, JSON/YAML configs, etc.
  Use for tree-wide coherence sweeps, nav fixes, broken link cleanup, content consistency, and
  light refactors. Keeps wiring generic for multi-root workspaces.
---

# Audit repo (generic)

**Goal:** Do a structured pass over a repo (or folder tree) and return a high-signal report, applying fixes only when requested.

## Inputs

- **`repo_root`**: the target repo/folder root (workspace-relative or absolute). Do not assume a machine-specific path.
- **Optional `preset`**: `markdown-wiki` | `static-site` | `config` | `generic`

If `repo_root` is unclear, ask one question: “Which folder should I audit (path)?”

## Before you start

1. Confirm `repo_root`.
2. Load pack context: `AGENT.md`, `README.md`, `memory/Memory-Map.md`, then **task-scoped** memories (not every memory file unless the user asked for a full-history audit).
3. Inventory `repo_root` recursively. Default skips:
   - `.git/` (contents)
   - `node_modules/`
   - `dist/`, `build/`, `.next/` (unless user wants generated output audited)
   - vendor/binary blobs (`.pdf`, `.png`, `.zip`) unless explicitly in scope
   Honor `.gitignore` where practical.

## Audit workflow (per file)

For each file in scope:

### Writing / content

- Purpose and terminology match the current context.
- No orphan bullets; tables/lists have short lead-ins where helpful.
- Cross-file naming and headings are consistent.

### Links / navigation

- No broken internal links.
- For markdown wikis: spot broken `[[wikilinks]]` patterns and orphan pages.
- For static sites: nav structure matches folder structure; add “back/overview” links when appropriate.

### Machine-readable config (JSON/YAML/etc.)

- Valid syntax.
- Obvious broken references/paths surfaced.
- Do not rewrite unrelated formatting unless the repo has a formatter and the user wants a format pass.

## Edits

- If the user asked you to **fix**: apply changes in-repo, keep them proportional, and avoid drive-by rewrites.
- After substantial changes, offer to save a concise memory note (`memory/YYYY-MM-DD_<slug>.memory.md`) capturing durable conventions or decisions.

## Output

- **Summary:** what was audited, what was skipped, biggest issues found.
- **Top issues:** 5–15 bullets, grouped by theme (nav, naming, broken links, config errors, missing docs).
- **If edits applied:** list files changed + what changed (high-level).

---

## Presets

### `generic`

- Breadth-first inventory; file-type checks based on what exists.

### `markdown-wiki`

- Prefer `**/*.md`: frontmatter consistency, wikilinks, index/hub structure, broken anchors.

### `static-site`

- Prefer `.html`, `.md`, `.css`: nav/breadcrumbs, heading structure, cross-links, copy coherence.

### `config`

- Prefer `.json`, `.yaml`, `.yml`, `.toml`: syntax validity, missing keys/paths, environment conventions.

