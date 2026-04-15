# `.cursor` (optional)

**Canonical content** for this pack is only under **`workflow/`**.

You do **not** need anything in `.cursor/` for the template to work: the agent reads **`workflow/rules/`**, and you can **`@`** `workflow/skills/` or `workflow/commands/` when you want a playbook attached.

**Optional:** Add your own **`.cursor/rules`**, **`.cursor/commands`**, or **`.cursor/skills`** (or symlinks into `workflow/`) if you want Cursor’s native **`/`** behaviour — configure that yourself as a power user.