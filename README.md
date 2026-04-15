# Agent template pack

Minimal **Cursor + optional Obsidian** layout for a persistent “project agent”: one profile file (`AGENT.md`), dated memories, a memory map for routing, and a visible **`workflow/`** tree (rules, skills, command playbooks).

---

## How this system works

These choices are intentional; **copy this README** into each new pack so the story stays consistent.

### Single source of truth: `workflow/`

- **Rules** (`.mdc`): `workflow/rules/` — including **`workflow-pack-bridge.mdc`**, which is always-on in-repo and tells the agent that this pack uses `workflow/` as canonical, when to run **initialise agent**, and how to use skills/commands.
- **Skills**: `workflow/skills/<name>/SKILL.md`
- **Commands** (long playbooks, same idea as “custom commands”): `workflow/commands/*.md`

**Do not** maintain a second full copy of the same rule/skill/command body elsewhere. Optional **`.cursor/commands`**, **`.cursor/skills`**, **`.cursor/rules`** may **point at** `workflow/` (symlink, junction, or copy) only if *you* want Cursor’s native UI — see below.

### Default interaction (low friction)

| Layer | Behaviour |
| --- | --- |
| **Agent** | Applies **`workflow/rules/*.mdc`** and **reads** `workflow/skills/...` or `workflow/commands/...` when the task matches (bridge + context rules). |
| **You** | **`@`-mention** a path under `workflow/` when you want that playbook attached explicitly. |
| **Cursor** | Use **Rules**, **Skills**, and workspace settings the way you already do. This template **does not** require scripts, junctions, or `.cursor` wiring to function. |

### Power users (optional)

If you want **`/`** palette entries or Cursor to index project skills from disk **without** `@`-ing files, configure **`.cursor/`** yourself (symlink, copy, or Cursor’s UI). That is **optional** and **your** maintenance — the template does not ship automation for it.

For a starter “power user” wiring kit (symlink/junction `.cursor/*` → `workflow/*`, or a tiny bridge rule you can paste), see `power_user/`.

### Memory (tiered, not “load everything”)

- New facts go in **`memory/YYYY-MM-DD_short-slug.memory.md`** with optional YAML **`tags`** / **`domain`**.
- Agents use **`memory/Memory-Map.md`** to route: high-value links first, then scoped search — **not** every `.memory.md` on every message. See **`workflow/rules/load-agent-context.mdc`**.

### One pack = one agent persona

Each copy of this folder is an **independent** agent: its own `AGENT.md`, `memory/`, and `workflow/`. Clone the template per agent; they can coexist in a multi-root Cursor workspace.

### Works best with a wiki + explicit workspace roots

This pack is designed around a minimum of:

- **Agent pack folder** (this pack: `AGENT.md`, `workflow/`, `memory/`)
- **`wiki_root`** (an Obsidian vault or wiki folder you want the agent to read/write as your canonical knowledge base)

Optional:

- One or more **code repos** / project folders in the same Cursor workspace (multi-root)

**Recommendation:** add **all** folders you want the agent to work with to the Cursor workspace roots (pack + `wiki_root` + any repos). This keeps paths stable and prevents “guessing” absolute machine-specific locations.

---

## Creating a new agent from this template

1. **Copy** the whole **`agent_template`** folder to a new path (e.g. `agents/my_project_agent/`). Rename the folder if you like.
2. **Add** that folder to your Cursor workspace (its own root or multi-root alongside repos).
3. **Run setup:** say **initialise agent** / **set up this pack**, or **`@ workflow/commands/initialise-agent.md`** and ask the agent to execute it end-to-end.  
   - **Cold start:** if **`workflow/rules/workflow-pack-bridge.mdc`** is missing, @ the initialise playbook first; step 11 restores the bridge.
4. **Customise** placeholders in **`AGENT.md`**, **`workflow/rules/talk-to-agent.mdc`**, **`memory/Memory-Map.md`**, and **`00_Home.md`** (the initialise flow walks this).
5. **Optional:** Wire **`.cursor/*`** → `workflow/*` if you want native **`/`** commands; otherwise rely on agent + **`@`**.

You can repeat steps 1–5 for **another** agent by copying the template again — do not share one pack between two unrelated personas unless you intend one agent with one memory stream.

---

## Quick start (short)

### Guided

1. Copy folder → add to Cursor.
2. **Initialise agent** or **`@ workflow/commands/initialise-agent.md`**.
3. Optional: open parent folder in **Obsidian**.

### Manual

Edit **`AGENT.md`** and **`workflow/rules/`**; **`@`** `workflow/` files when you need a specific skill or command playbook.

---

## Contents

| Path | Role |
| --- | --- |
| `AGENT.md` | Profile + memory protocol (rename persona, fill placeholders). |
| `00_Home.md` | Obsidian hub; update title/links after initialise. |
| `memory/` | `*.memory.md`, `Memory-Map.md`, `Memories.base`. |
| `workflow/` | Rules (incl. bridge), skills, `commands/` playbooks. |
| `sources/`, `knowledge/` | Optional (see **`workflow/skills/ingest-context/`**). |

---

## Memory pattern

- Filename: `memory/YYYY-MM-DD_short-slug.memory.md`
- Frontmatter: `tags:` and `domain:` (see `memory/Memory-Map.md`).
