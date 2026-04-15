---
description: Initialise this agent pack — guided setup (identity, memory, bridge rule, optional bootstrap context)
---

# Initialise agent (template)

You are running the **Initialise agent** flow for this **agent template pack**. Your job is to **read the pack docs**, **explain the workflow briefly** (use **`README.md`** sections *How this system works* and *Creating a new agent from this template* as the canonical story), then **walk the user through every setup step**, applying file edits only after you have their answers (one phase at a time unless they ask to batch).

**Single source of truth:** this file lives only under **`workflow/commands/`**. There is no copy under `.cursor/commands/`.

**How to trigger:** (1) Say **initialise agent** / **set up this pack** once **`workflow/rules/workflow-pack-bridge.mdc`** exists. (2) **Cold start:** if the bridge is missing, the user should **@ this file** or ask you to run **`workflow/commands/initialise-agent.md`**; **step 11** creates the bridge.

## 0) Read first (do this immediately)

Use the tools to read, in this pack (the folder that contains `AGENT.md` and `README.md`):

1. **`README.md`** — full file. Internalise: tiered memory, `workflow/` layout, optional `sources/` / `knowledge/`, Obsidian hub, **`@`** playbooks, optional `.cursor/` for power users.
2. **`AGENT.md`** — note every `[placeholder]` and **AgentName**.
3. **`workflow/README.md`** — how rules, skills, and commands are split.
4. **`memory/Memory-Map.md`** — domain buckets and high-value section.
5. **`workflow/rules/talk-to-agent.mdc`** — current trigger wording.
6. **`workflow/rules/load-agent-context.mdc`** and **`workflow/rules/remember-agent-memory.mdc`** — skim (no edits unless the user wants custom behaviour).
7. **`workflow/rules/workflow-pack-bridge.mdc`** — if present, skim; if **missing**, you will create it in step 11.

Summarise in **3–5 bullets** how this pack is supposed to work (visible `workflow/`, agent + **`@`** for playbooks, optional `.cursor/` for power users, tiered memories). Then start Step 1.

## 1) Pack sanity check

Confirm `AGENT.md`, `README.md`, and **`workflow/rules/`** exist here. If the user opened a parent workspace only, tell them to **add this pack folder** to the workspace or open it as root so paths resolve, then continue if possible.

## 2) Name and invocation

Ask:

- **Display / persona name** (replaces *AgentName* everywhere that makes sense).
- **How they will address the agent** in chat (e.g. “Hey **Alex**”, “@Alex”, “Alex,”). You will mirror these examples in **`workflow/rules/talk-to-agent.mdc`**.

Wait for answers before editing.

## 3) Identity and principles

Ask short prompts for:

- **Purpose** (one sentence).
- **Non-negotiables** (3–5 bullets).
- **Values** (3–5 bullets).
- **Working style** (one short paragraph).

Then **rewrite `AGENT.md`** sections *Identity and principles* with their content (remove bracket placeholders).

## 4) Training goal and scope

Ask:

- Where this pack lives in their workflow (folder name / vault path wording).
- **Wiki root (recommended):** what **Obsidian vault / wiki folder** should this agent treat as the primary knowledge base? Call it **`wiki_root`**. This is typically required for the “agent + wiki” workflow; keep it as a user-defined path (no hardcoded assumptions).
- What **other repos or folders** they add to Cursor (multi-root) and any naming they want in scope (optional: “do you want this agent to work with a specific repo right now?”).

Then **fill `AGENT.md`** *Training goal* and *Scope* (replace placeholders). Keep **tiered memory** and **workspace discovery** language from the template unless they explicitly change it. Mention **`workflow/`** as the place for rules, skills, and commands.

## 5) What you do + remembering

Ask what the agent should **concretely** help with (bullets). Confirm they’re happy with **`memory/YYYY-MM-DD_short-slug.memory.md`** and frontmatter **`tags`** / **`domain`**.

Update **`AGENT.md`** *What you do* and tighten *Remembering* if they add conventions.

## 6) Memory map

Ask which **domain buckets** matter for their project (suggest keeping `workflow` plus 3–6 domains).

**Edit `memory/Memory-Map.md`**: replace example domains with theirs; keep the **For Cursor agents** instructions intact.

## 7) Obsidian hub

**Edit `00_Home.md`**: set the main title to match their agent/pack name if they want; keep wikilinks to `AGENT`, `README`, `memory/Memory-Map`.

## 8) Talk-to-agent rule

**Edit `workflow/rules/talk-to-agent.mdc`**:

- Replace **AgentName** and the example phrases with their **chosen name** and **their invocation examples**.
- Keep load order: `AGENT.md` → `README.md` → `Memory-Map.md` → scoped memories → optional `00_Home.md`.

## 9) Initial context (optional)

Ask: *Do you want a **bootstrap memory** now?* If they paste facts, decisions, or links:

- Create **`memory/YYYY-MM-DD_<short-slug>.memory.md`** (today’s date) with YAML `tags: [memory]` and **`domain:`** (pick from their Memory-Map).
- If it’s canon, add a **wikilink** under **High-value durable references** in **`memory/Memory-Map.md`**.

## 10) Ingest setup (optional)

If they plan PDFs / manuals:

- Offer to create **`sources/`** and **`knowledge/`** (empty is fine) and add a **starter row** to the PDF → note table in **`workflow/skills/ingest-context/SKILL.md`**, or leave the table with “add rows” and only create folders.

## 11) Bridge rule

If **`workflow/rules/workflow-pack-bridge.mdc`** is **missing**, **create it** — copy from a fresh **`agent_template/workflow/rules/workflow-pack-bridge.mdc`** in this repo or mirror **`README.md`**. It must live **inside `workflow/rules/`**.

**Optional (power user):** If they want native **`/`** commands or project rules in Cursor, mention they can symlink or copy **`.cursor/commands`**, **`.cursor/skills`**, **`.cursor/rules`** to `workflow/` equivalents, or use Cursor’s UI — **not** required for the pack to work.

## 12) Close out

Reply with:

- **Files changed** (list).
- **Next steps:** add workspace roots; Obsidian vault if they use it; test invocation phrase; **`@ workflow/...`** when they want a specific skill or command playbook; say **“initialise agent”** again if they re-copy the template.

**Rules for this command**

- Don’t bulldoze: **ask → then edit** per phase.
- Preserve **tiered memory** and **`ingest-context`** unless the user opts out.
- Use the user’s **authoritative date** when provided; otherwise ask for the date for the first memory filename.
- **All edits** to agent rules, skills, and commands go under **`workflow/`**; avoid maintaining a second full copy of the same body elsewhere.
