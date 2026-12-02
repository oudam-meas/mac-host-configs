# AGENTS.md — setting up a Mac from host-configs

This file is for any coding assistant (Claude Code, Gemini CLI,
Antigravity, Codex, or another). It says how to set up a new Mac from
this repo, and how to port the personal instructions, skills and agents
to the assistant the user prefers. `CLAUDE.md` and `GEMINI.md` point
here, so every assistant reads the same guide.

The user is a non-native English speaker. Use short, plain sentences.

## 1. Before you start

1. Confirm this is the right machine. Work laptops may be managed by the
   company: check `profiles status -type enrollment`. If it is managed,
   ask before installing anything.
2. Ask which coding assistant the user prefers on this machine:
   `claude`, `gemini`, `codex`, `antigravity` or `other`.
   Pass it to the scripts as `ASSISTANT=<name>`. The scripts save it in
   `~/.config/host-configs/assistant`.
3. Ask if this is a work machine. If yes, add `--work` to bootstrap.
4. Steps that need the user's Mac password (Homebrew install) must run
   in a terminal the user can see. Give them the exact command to paste
   into the Terminal app. Never type the password for them.

## 2. Setup steps

Order matters. The configs reference tools that must exist first.

```bash
git clone https://github.com/oudam-meas/mac-host-configs.git ~/host-configs
ASSISTANT=<name> ~/host-configs/bootstrap.sh [--work]   # tools
ASSISTANT=<name> ~/host-configs/install.sh              # symlinks
asdf install                                            # runtimes (slow)
```

- `bootstrap.sh` installs Homebrew if missing, then `Brewfile`,
  `Brewfile.<assistant>` and (with `--work`) `Brewfile.work`. A failed
  package does not stop the run: failures are listed at the end and the
  script exits non-zero. Report them to the user; do not silently edit
  the Brewfile.
- `install.sh` backs up any existing file as `<name>.backup-<stamp>`
  before it links. If a source is missing it links nothing.
- Both scripts are safe to re-run.

Check the result: open a new shell (`zsh -i -c 'echo ok'`) and report
any warnings. A warning about `~/.ssh` means the user still has to copy
their SSH keys.

## 3. Personal instructions, skills and agents

The source of truth lives in `claude/`, in Claude Code's format:

| Path | What it is |
|---|---|
| `claude/CLAUDE.md` | Global personal instructions: how the user wants the assistant to work and write |
| `claude/skills/<name>/SKILL.md` | Skills: a frontmatter `name` and `description`, then instructions; may include `references/`, `scripts/`, `examples/` |
| `claude/agents/*.md` | Sub-agent definitions: frontmatter (name, description, tools) and a system prompt |
| `claude/commands/*.md` | Slash commands: a prompt run by `/<file name>` |
| `claude/settings.json` | Claude Code settings only. Do not port. |
| `claude/toggle-auth.sh` | Claude Code auth helper only. Do not port. |

### If the assistant is Claude Code

`install.sh` links everything above into `~/.claude/`. Nothing to port.

### Other coding assistants

`install.sh` does not link `claude/` for other assistants. You, the
agent, port the content into your own format. Decide the mapping from
your own documentation; do not guess. As a guide:

1. **Instructions.** Put the content of `claude/CLAUDE.md` where your
   assistant reads global user instructions (for example
   `~/.gemini/GEMINI.md` for Gemini CLI, `~/.codex/AGENTS.md` for Codex).
   Prefer a symlink to the repo file over a copy, so edits stay in one
   place. Remove or reword anything that only makes sense for Claude.
2. **Skills.** If your assistant supports skills or a similar on-demand
   instruction format, link or convert each `claude/skills/<name>/`.
   Keep the `description` text: it says when the skill applies. If there
   is no such feature, add a short index of skills (name, one-line
   description, path to `SKILL.md`) to the global instructions, so you
   can read a skill when it is relevant.
3. **Agents and commands.** Map them to your sub-agent or custom
   command feature if one exists. If not, list them in the index from
   step 2 as prompts the user can ask for by name.
4. **Write it down.** Put any conversion script or new config files in
   this repo (for example `gemini/` next to `claude/`), add the links to
   `install.sh` under a block for your assistant, and update this
   section. Then the next machine needs no porting.
5. Show the user the list of what you ported, what you skipped, and why.

## 4. After installing something new

```bash
brew bundle dump --force --file=~/host-configs/Brewfile
```

Then move work-only tools into `Brewfile.work` and assistant-specific
tools into `Brewfile.<assistant>`, and remove libraries that are only
dependencies of other formulae.
