# Workflow (agent behaviour)

| Subfolder | Contents |
| --- | --- |
| `rules/` | `.mdc` rules + **`workflow-pack-bridge.mdc`** |
| `skills/` | `*/SKILL.md` — agent loads when relevant; **user can `@` the file** to run it explicitly |
| `scripts/` | Helper scripts for workflows (e.g. **`read_source_file.py`** for reliable **PDF / DOCX** text; see **`skills/read-source/`**) |
| `commands/` | `*.md` playbooks (e.g. **`initialise-agent.md`**) — same: agent or **`@`** |

**Default:** no junctions. **Power users** may wire **`.cursor/*`** to these folders themselves for **`/`** palette support.
