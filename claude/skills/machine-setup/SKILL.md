---
name: machine-setup
description: Reference for configuring Claude Code on this machine — auth modes (work API key vs personal Claude.ai), toggle script, apiKeyHelper, direnv/CLAUDE_KEY pattern, global gitignore, and skills structure. Use when setting up a new machine, debugging auth, or wiring up a new project.
---

# Machine setup — Claude Code configuration

## Auth modes

Claude Code supports two auth methods. Toggle between them with `~/.claude/toggle-auth.sh`.

| Mode | When to use | How it works |
|---|---|---|
| **Work** | Company projects using the API | `apiKeyHelper` fetches key via direnv / `$CLAUDE_KEY` |
| **Personal** | Own projects on Claude.ai subscription | No `apiKeyHelper`; Claude uses stored OAuth token |

Check current mode:
```bash
claude auth status
```

Switch mode — run inside Claude Code:
```
/toggle-auth
```
Or directly from the terminal:
```bash
~/.claude/toggle-auth.sh
```

If switching to personal for the first time on a new machine:
```bash
claude auth login   # browser OAuth flow
~/.claude/toggle-auth.sh  # remove apiKeyHelper
```

## apiKeyHelper

Defined in `~/.claude/settings.json`:
```json
"apiKeyHelper": "direnv allow . & echo $CLAUDE_KEY"
```

When present, Claude Code runs this command to obtain the API key instead of reading `ANTHROPIC_API_KEY` directly. The command:
1. Runs `direnv allow .` to load the project's `.envrc`
2. Echoes `$CLAUDE_KEY`, which direnv exports from the project's `.envrc`

**To set up a work project:** add to the project's `.envrc`:
```bash
export CLAUDE_KEY=sk-ant-api03-...
```

Then `direnv allow .` (the `apiKeyHelper` does this automatically on each invocation).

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

`apiKeyHelper` is added by `toggle-auth.sh` in work mode and absent in
personal mode. Because the file is a symlink into host-configs, toggling
shows up as an uncommitted change there.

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
> "Check machine-setup — how do I toggle auth?"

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
      — this symlinks settings.json, CLAUDE.md, toggle-auth.sh, agents,
      commands, skills and the global gitignore into place
- [ ] `claude auth login` (personal OAuth)
- [ ] Install direnv: `brew install direnv` and hook into shell (`.zshrc`: `eval "$(direnv hook zsh)"`)
- [ ] For work projects: add `export CLAUDE_KEY=<key>` to each project's `.envrc`
