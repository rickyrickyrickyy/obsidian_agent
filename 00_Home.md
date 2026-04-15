---
tags: [hub, agent]
---

# Agent pack — home

## Core files

- [[AGENT]] — single profile (identity + operations)
- [[README]] — *How this system works*, *Creating a new agent*, quick start, memory pattern
- `workflow/README.md` — rules, skills, commands

## Run a playbook explicitly

**`@`-mention** in Cursor chat, e.g.:

- `workflow/commands/initialise-agent.md` — guided setup
- `workflow/skills/ingest-context/SKILL.md` — ingest workflow

The agent also loads these when rules/context call for it.

## Memory

- [[memory/Memory-Map]] — routing index for agents and humans
- Open `memory/Memories.base` in Obsidian for table views over `*.memory.md`

## New memory files

Add `memory/YYYY-MM-DD_short-slug.memory.md` with frontmatter `tags` and optional `domain` (see Memory-Map).
