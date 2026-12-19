---
name: machine-setup
description: Reference for configuring Claude Code on this machine — global settings, global gitignore, and skills structure. Use when setting up a new machine or wiring up a new project.
---

# Machine setup — Claude Code configuration

## Global settings — `~/.claude/settings.json`

A symlink to `~/host-configs/claude/settings.json`. Current contents:

```json
{
  "model": "opus[1m]",
  "skipWorkflowUsageWarning": true,
  "theme": "dark-daltonized",
  "agentPushNotifEnabled": true
}
```

Because the file is a symlink into host-configs, a change made in the
app shows up as an uncommitted change there.

## Global gitignore — `~/.gitignore_global`

Configured via `git config --global core.excludesfile ~/.gitignore_global`.

Claude-related entries:
```
**/.claude/settings.local.json
**/.claude/skills/pood-design/
```

Pattern for any private skill or local-only config: `**/.claude/skills/<skill-name>/`.

## How to invoke a skill

These are **not** CLI slash commands — typing `/machine-setup` in the terminal gives "Unknown command". Instead, mention the skill by name in conversation:

> "Use pood-design to review this class."
> "Check machine-setup — where do skills live?"

Claude reads the relevant SKILL.md and applies it.

## Skills structure

```
~/.claude/skills/          ← host-level (available in all projects)
├── machine-setup/
│   └── SKILL.md
└── pood-design/           ← OO design method (Metz/POODR/99Bottles)
    ├── SKILL.md
    └── references/        ← deep guides, smells, recipes, per-chapter notes
        ├── 10-decision-guide.md
        ├── 20-review-guide.md
        ├── 30-refactoring-recipes.md
        ├── 40-testing-guide.md
        ├── 41-smells.md
        ├── 42-rules-index.md
        ├── 43-procedures.md
        ├── 44-vocabulary.md
        ├── 45-triggers.md
        ├── 46-quotes.md
        └── notes/         ← poodr-ch1…9, 99b-ch1…9

<project>/.claude/skills/  ← project-level (that project only)
```

Host-level skills live in `~/host-configs/claude/skills`, symlinked to `~/.claude/skills`. Project-level skills should be gitignored if private — add `**/.claude/skills/<name>/` to `~/.gitignore_global`.

**To add a new skill:**
1. Create `~/.claude/skills/<name>/SKILL.md` with frontmatter `name:` and `description:`
2. Reference it by name in conversation

## New machine checklist

- [ ] Install Claude Code: `brew install --cask claude-code`
- [ ] `git clone <host-configs> ~/host-configs && ~/host-configs/install.sh`
      — this symlinks settings.json, CLAUDE.md, agents, skills and
      the global gitignore into place
- [ ] `claude auth login`
- [ ] Install direnv: `brew install direnv` and hook into shell (`.zshrc`: `eval "$(direnv hook zsh)"`)
