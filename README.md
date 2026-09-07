# host-configs

Machine-level tool configs, tracked here and symlinked into place.

## Setup on a new machine

```bash
git clone <this-repo> ~/host-configs
~/host-configs/install.sh
```

`install.sh` creates every symlink in the table below. Re-running is
safe. Anything already at a destination is renamed to
`<name>.backup-<timestamp>` first.

## What is tracked

| Repo path | Symlinked to |
|---|---|
| `shell/zshrc` | `~/.zshrc` |
| `shell/zprofile` | `~/.zprofile` |
| `shell/aliases.zsh` | `~/.aliases.zsh` |
| `shell/p10k.zsh` | `~/.p10k.zsh` |
| `git/gitconfig` | `~/.gitconfig` |
| `git/gitconfig-personal` | `~/.gitconfig-personal` |
| `git/gitconfig-work` | `~/.gitconfig-work` |
| `git/gitignore_global` | `~/.gitignore_global` |
| `vim/init.vim` | `~/.vimrc` |
| `vim/ideavimrc` | `~/.ideavimrc` |
| `tmux/tmux.conf` | `~/.tmux.conf` |
| `asdf/asdfrc` | `~/.asdfrc` |
| `asdf/tool-versions` | `~/.tool-versions` |
| `claude/settings.json` | `~/.claude/settings.json` |
| `claude/CLAUDE.md` | `~/.claude/CLAUDE.md` |
| `claude/toggle-auth.sh` | `~/.claude/toggle-auth.sh` |
| `claude/agents/` | `~/.claude/agents` |
| `claude/commands/` | `~/.claude/commands` |
| `claude/skills/` | `~/.claude/skills` |

Because these are symlinks, editing the live file edits the repo.

## Secrets stay out

| File | Holds | Kept where |
|---|---|---|
| `~/.zshrc.local` | `FOLIO_TOKEN` | home only, mode 600, sourced by `shell/zshrc` |
| `~/.envrc` | `CLAUDE_KEY`, `LOCALSTACK_API_KEY` | home only |
| `~/.npmrc` | npm registry auth token | home only |

`install.sh` creates an empty `~/.zshrc.local` if none exists.

## Claude Code settings

Two things write to `~/.claude/settings.json`: the Claude Code app, when
you change theme or model, and `claude/toggle-auth.sh`, when you switch
auth mode. Those writes go through the symlink into this repo, so
`git status` will show the file as modified. Commit the change or run
`git checkout claude/settings.json` to drop it.

## Installed packages

Not tracked here. `brew leaves` and `brew list --cask` list what is
installed.
