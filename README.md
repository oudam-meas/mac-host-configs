# host-configs

Machine-level tool configs, tracked here and symlinked into place.

## Setup on a new machine

Order matters. The configs reference tools that have to exist first.

```bash
git clone <this-repo> ~/host-configs
~/host-configs/bootstrap.sh   # installs the tools
~/host-configs/install.sh     # symlinks the configs
asdf install                  # runtimes named in asdf/tool-versions
```

Both scripts are safe to re-run.

`install.sh` checks that every source exists before it links anything.
If one is missing it links nothing and exits non-zero. A half-applied
run is what broke the previous dotfiles setup: `~/.zshrc` was deleted,
the replacement link pointed at a file that was not there, and the
config silently stopped matching the machine.

## What bootstrap.sh installs

| Thing | How |
|---|---|
| 73 formulae, 13 casks, 6 taps | `brew bundle` from `Brewfile` |
| oh-my-zsh | curl installer |
| powerlevel10k | git clone into `~/.oh-my-zsh/custom/themes` |
| zsh-autosuggestions, zsh-syntax-highlighting | git clone into `~/.oh-my-zsh/custom/plugins` |
| asdf plugins: golang, nodejs, python, ruby | `asdf plugin add` |

The theme and the two zsh plugins are git clones rather than brew
formulae, which is why a Brewfile alone is not enough to rebuild the
shell.

After installing something new, refresh the record:

```bash
brew bundle dump --force --file=~/host-configs/Brewfile
```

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
