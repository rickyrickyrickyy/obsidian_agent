---
tags: [power-user, cursor]
---

# Power user wiring (optional)

This folder is **optional**. The pack works without it.

## Goal

Enable Cursor’s **native** project indexing for:

- **Rules** (always-on project context)
- **Skills** (so you can run them via `/...` where supported)
- **Commands** (so you can invoke playbooks directly)

…while keeping **`workflow/`** as the **single source of truth**.

## Recommended approach: symlink/junction `.cursor/*` → `workflow/*`

Instead of copying files (which creates drift), create links so:

- `.cursor/rules` → `workflow/rules`
- `.cursor/skills` → `workflow/skills`
- `.cursor/commands` → `workflow/commands`

Use the scripts in this folder for convenience:

- `setup-windows.ps1` (junctions)
- `setup-macos-linux.sh` (symlinks)

## Minimal alternative: one tiny `.cursor/rules` bridge file

If you don’t want links, you can add a single always-on rule under `.cursor/rules/`
that instructs the agent to treat `workflow/` as canonical.

See `cursor-rules-bridge/obsidian-agent-bridge.mdc`.

## Notes / caveats

- This is **per-pack**. Each agent pack can choose to be “power user wired” or not.
- Don’t maintain duplicate full rule bodies under `.cursor/` unless you intend to.
- On Windows, symlinks may require admin/dev mode; junctions are usually easiest.

