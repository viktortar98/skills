# Agent Skills

Reusable skills and supporting notes for coding agents (Claude Code, Codex, Antigravity, Pi, OpenCode).

## Install

```bash
git clone https://github.com/viktortar98/skills.git ~/skills
~/skills/install.sh
```

`install.sh` links each folder in `skills/` into:

- `~/.agents/skills` (Codex, Pi, OpenCode)
- `~/.claude/skills` (Claude Code)
- `~/.gemini/config/skills` (Antigravity)

It also links `corrections/`, `authoring/`, and `review/` into `~/.agents/` so cross-references inside the skills resolve across harnesses regardless of where you cloned the repository. Existing files or links you already own are never overwritten.

## Update

```bash
git -C ~/skills pull --ff-only
~/skills/install.sh
```

Edits to existing skills take effect immediately after `git pull`. Re-running `install.sh` adds links for newly added skills and removes links for removed ones.

## Uninstall

```bash
~/skills/install.sh --uninstall
```

Removes only the symlinks pointing into this clone.
