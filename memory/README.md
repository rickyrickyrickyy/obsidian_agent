# Memory folder

**Pack architecture** (rules, skills, `@` playbooks, new-agent flow): **`../README.md`**.

## Tiered loading (for Cursor agents)

1. Read `../AGENT.md`, `../README.md`, and **`Memory-Map.md`** first.
2. Open **High-value** entries in Memory-Map when they match the task; then search `*.memory.md` for `domain:` / `tags:` / keywords.
3. Load **all** `*.memory.md` oldest-first only for a full recap, audit, or cross-cutting pass.

**Rules:** `../workflow/rules/*.mdc` (incl. **`workflow-pack-bridge.mdc`**). The agent reads these from `workflow/`; optionally add project rules in Cursor settings if you use them.

## Filename pattern

`YYYY-MM-DD_short-slug.memory.md`

## Frontmatter example

```yaml
---
tags: [memory]
domain: workflow
---
```

## Obsidian

`Memories.base` lists the same files in table views — same metadata agents use for search.
