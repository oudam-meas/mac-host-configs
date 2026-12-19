# AGENTS.md — setting up a Mac from host-configs

This file is for any coding assistant (Claude Code, Gemini CLI,
Antigravity, Codex, or another). It says how to set up a new Mac from
this repo, and how to port personal instructions, skills and agents to
the assistant the user prefers. `CLAUDE.md` and `GEMINI.md` point here,
so every assistant reads the same guide.

Use short, plain sentences with the user.

The tracked files are generic. Anything tied to one machine, person,
employer or client goes in `local/` (gitignored). Your job is to fill
`local/` by asking the user just enough questions.

## 1. Detect first

Run read-only checks before you ask anything. Change nothing yet.

| Check | How |
|---|---|
| Managed machine | `profiles status -type enrollment` |
| Saved assistant | `cat ~/.config/host-configs/assistant` |
| Installed assistants | `command -v claude gemini codex agy` |
| Git identity | `git config --global user.name`, `git config --global user.email` |
| SSH config | Does `~/.ssh/config` exist? List its `Host` lines. |
| SSH keys | `ls ~/.ssh` — file **names** only |
| GitHub CLI | `gh auth status` |
| Existing local files | `ls local/` |
| Synced folders | `~/My Drive`, `~/Dropbox`, `~/Library/Mobile Documents` |

Never open, print or copy a private key. Reading `*.pub` is fine.

Show the user a short summary of what you found.

## 2. Ask just enough

Ask only what detection did not answer. Ask at most 3 questions at a
time. Give each question a default from what you found, so the user can
answer "yes". Skip a question when `local/` already answers it.

**Core questions**

1. **Coding assistant.** "Which coding assistant do you use on this
   machine? I found: `<list>`." Choices: `claude`, `gemini`, `codex`,
   `antigravity`, `other`.
2. **Main git identity.** "What name and email should your commits use
   by default?"
3. **Main git auth.**
   - If `~/.ssh/config` exists: "Do you have an SSH config ready for
     your main git profile? I found these hosts: `<list>`. Which one?"
   - If not: "How do you sign in to git? SSH key (which one?), HTTPS
     with `gh`, or not set up yet?"
4. **Extra git profiles.** "Do you use other git identities, for
   example for an employer or a client?" If yes, for each one ask:
   a short profile name, the email, the SSH key or host, and the
   folder(s) its repos live in.

**Only if relevant**

5. **Managed machine.** Only if detection says it is managed: "This
   Mac is managed by an organisation. May I install tools on it?"
6. **Machine-only tools.** "Are there tools only this machine needs?"
   (Default: none.) These go in `local/Brewfile`.
7. **Synced folder link.** Only if a synced folder was found: "Do you
   want a short link to `<folder>`, for example `~/Personal`?"
   (Default: no.)

Stop when you have enough. Write anything still open at the end of your
summary to the user.

## 3. Write `local/`, then install

1. Fill the templates from `local.example/` into `local/`:

   | Answer | File |
   |---|---|
   | Main identity, main auth, folder rules | `local/gitconfig` |
   | Each extra profile | `local/gitconfig-<profile>` |
   | Machine-only tools | `local/Brewfile` |
   | Synced folder link | `local/host.env` |

2. Show the user every file you will write. Wait for a clear yes.
3. Steps that need the Mac password (Homebrew install) must run in a
   terminal the user can see. Give them the exact command to paste into
   the Terminal app. Never type the password for them.
4. Run, in this order:

   ```bash
   git clone https://github.com/oudam-meas/mac-host-configs.git ~/host-configs
   ASSISTANT=<name> ~/host-configs/bootstrap.sh   # tools
   ASSISTANT=<name> ~/host-configs/install.sh     # symlinks, incl. local/
   asdf install                                   # runtimes (slow)
   ```

   - `bootstrap.sh` installs Homebrew if missing, then `Brewfile`,
     `Brewfile.<assistant>` and `local/Brewfile`. A failed package does
     not stop the run. Report failures; do not silently edit a Brewfile.
   - `install.sh` backs up any existing file as `<name>.backup-<stamp>`
     before it links. If a tracked source is missing it links nothing.
   - Both scripts are safe to re-run.

Do not create, move or copy SSH keys. If a key the user named is
missing, tell them to copy it to `~/.ssh/` themselves.

## 4. Verify

Report the result of each check:

- `zsh -i -c 'echo ok'` prints `ok` with no warnings.
- `git config user.email` shows the main email in a normal folder.
- In one repo folder per extra profile, `git config user.email` shows
  that profile's email.
- Main auth works: `ssh -T git@<host>` or `gh auth status`.

If a check fails, explain the likely cause and ask before fixing it.

## Extending this setup

To cover a new area (for example cloud CLIs or a container runtime),
add it in the same shape:

1. **Detect** — a read-only check in section 1.
2. **Ask** — one question in section 2, under "Only if relevant", with
   a default and a condition for when to ask it.
3. **Store** — machine-only answers go in a new `local/` file, with a
   template in `local.example/`. Generic config goes in the tracked
   files.
4. **Apply** — have `install.sh` or `bootstrap.sh` read the new file
   if it exists. Never make it required.
5. **Verify** — one check in section 4.

## 5. Personal instructions, skills and agents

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

## 6. After installing something new

```bash
brew bundle dump --force --file=~/host-configs/Brewfile
```

Then move machine-only tools into `local/Brewfile` and assistant-specific
tools into `Brewfile.<assistant>`, and remove libraries that are only
dependencies of other formulae.
