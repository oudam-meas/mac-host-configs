# host-configs

Machine-level tool configs, tracked here and symlinked into place.

## Setup on a new machine

Using a coding assistant? Ask it to read `AGENTS.md`. It covers the
steps below and how to port instructions, skills and agents to any
assistant (Claude Code, Gemini CLI, Antigravity, Codex, ...).

By hand:

```bash
git clone https://github.com/oudam-meas/mac-host-configs.git ~/host-configs
~/host-configs/bootstrap.sh          # tools
~/host-configs/install.sh            # symlinks the configs
asdf install                         # runtimes named in asdf/tool-versions
```

Both scripts ask once which coding assistant you use, and save the
answer in `~/.config/host-configs/assistant`. Set `ASSISTANT=claude`
(or `gemini`, `codex`, `antigravity`, `other`) to skip the question.

Both scripts are safe to re-run.

`install.sh` checks that every source exists before it links anything.
If one is missing it links nothing and exits non-zero. A half-applied
run is what broke the previous dotfiles setup: `~/.zshrc` was deleted,
the replacement link pointed at a file that was not there, and the
config silently stopped matching the machine.

## What bootstrap.sh installs

| Thing | How |
|---|---|
| Homebrew, if missing | official installer (asks for your password) |
| Everyday tools and apps | `brew bundle` from `Brewfile` |
| Assistant-specific tools | `Brewfile.<assistant>`, if that file exists |
| Machine-only tools | `local/Brewfile`, if that file exists |
| oh-my-zsh | curl installer |
| powerlevel10k | git clone into `~/.oh-my-zsh/custom/themes` |
| zsh-autosuggestions, zsh-syntax-highlighting | git clone into `~/.oh-my-zsh/custom/plugins` |
| asdf plugins: golang, nodejs, python, ruby | `asdf plugin add` |

A package that fails does not stop the run. `bootstrap.sh` lists the
failures at the end and exits non-zero.

The theme and the two zsh plugins are git clones rather than brew
formulae, which is why a Brewfile alone is not enough to rebuild the
shell.

After installing something new, refresh the record:

```bash
brew bundle dump --force --file=~/host-configs/Brewfile
```

Then move machine-only entries to `local/Brewfile`, assistant-specific ones
to `Brewfile.<assistant>`, and drop libraries that are only dependencies.

## What is tracked

| Repo path | Symlinked to |
|---|---|
| `shell/zshrc` | `~/.zshrc` |
| `shell/zprofile` | `~/.zprofile` |
| `shell/aliases.zsh` | `~/.aliases.zsh` |
| `shell/p10k.zsh` | `~/.p10k.zsh` |
| `git/gitconfig` | `~/.gitconfig` |
| `git/gitignore_global` | `~/.gitignore_global` |
| `vim/init.vim` | `~/.vimrc` |
| `vim/nvim-init.lua` | `~/.config/nvim/init.lua` |
| `vim/ideavimrc` | `~/.ideavimrc` |
| `tmux/tmux.conf` | `~/.tmux.conf` |
| `vscode/settings.json` | `~/Library/Application Support/Code/User/settings.json` |
| `vscode/keybindings.json` | `~/Library/Application Support/Code/User/keybindings.json` |
| `asdf/asdfrc` | `~/.asdfrc` |
| `asdf/tool-versions` | `~/.tool-versions` |
| `claude/settings.json` | `~/.claude/settings.json` (Claude only) |
| `claude/CLAUDE.md` | `~/.claude/CLAUDE.md` |
| `claude/toggle-auth.sh` | `~/.claude/toggle-auth.sh` |
| `claude/agents/` | `~/.claude/agents` |
| `claude/commands/` | `~/.claude/commands` |
| `claude/skills/` | `~/.claude/skills` |

The `claude/` rows are linked only when the assistant is `claude`. For
other assistants, see `AGENTS.md`.

Because these are symlinks, editing the live file edits the repo.

VSCode extensions are not tracked separately — the `vscode "..."` lines
in `Brewfile` install them via `brew bundle`, so `bootstrap.sh` covers
it.

## Vim, Neovim, IdeaVim, VSCode

`vim/init.vim` (plain vim, `~/.vimrc`) and `vim/nvim-init.lua` (Neovim,
`~/.config/nvim/init.lua`) share one source: the Neovim config's first
line is `source ~/.vimrc`, so leader key, window nav, and options live
in one place. Real sharing is possible here because both read
vimscript.

VSCode shares that same file too, through the **vscode-neovim**
extension (`asvetliakov.vscode-neovim` in the Brewfile) — it runs a
real headless Neovim process as VSCode's editing engine, reading
`~/.config/nvim/init.lua` like any other Neovim install, instead of
reimplementing Vim in JavaScript the way VSCodeVim does. UI-only
plugins (nvim-tree, telescope, lualine, treesitter highlighting) are
disabled inside VSCode with `cond = not vim.g.vscode`, since VSCode
already owns the file tree, fuzzy search, and highlighting.

IdeaVim can't share that file — it's JetBrains' vimscript-plus-actions
dialect, not read by real Neovim. Its baseline (leader, Ctrl-hjkl
window nav, search-clear) is kept in sync with `vim/init.vim` by hand
instead.

Neovim's plugins (nvim-tree, telescope, treesitter, lualine, managed
by lazy.nvim) install themselves on first launch — no bootstrap.sh
step needed. Requires Neovim 0.12+ (`vim.list`, used by
nvim-treesitter's `main` branch) and `tree-sitter-cli` / `ripgrep` /
`fd` from the Brewfile.

vscode-neovim's own defaults stop at the editor's edges — pane
navigation into the Explorer/terminal, undo/redo, folding, and cursor
movement across closed folds all needed extra mappings in
`vim/nvim-init.lua` to route through VSCode's own commands instead of
Neovim's. See the `vscode-neovim` Claude skill
(`claude/skills/vscode-neovim/SKILL.md`) for what's fixed and why.

After `install.sh` runs, reload VSCode ("Developer: Reload Window") so
the extension picks up the settings and config.

`install.sh` also sets `ApplePressAndHoldEnabled -bool false` for
`com.microsoft.VSCode` — without it, macOS shows the accent picker
instead of repeating held h/j/k/l, which breaks Neovim movement.

## iTerm2

iTerm2 has no single settings file to symlink, so `install.sh` points
it at the whole `iterm/` folder instead (`PrefsCustomFolder`,
`LoadPrefsFromCustomFolder`). It reads
`iterm/com.googlecode.iterm2.plist` from there on launch.

To also write back to that file automatically, check "Save changes to
folder when iTerm2 quits" once in Preferences > General > Preferences.
That's a GUI-only setting; `install.sh` can't set it for you.

## Machine-only files (`local/`)

Anything tied to one machine, person, employer or client stays out of
the tracked files. It lives in `local/`, which is gitignored.
`local.example/` holds a template for each file.

| File | Holds | Used by |
|---|---|---|
| `local/gitconfig` | Git name, main email, main auth, `includeIf` folder rules | linked to `~/.gitconfig.local` |
| `local/gitconfig-<profile>` | One extra git identity (email, SSH key) | linked to `~/.gitconfig-<profile>` |
| `local/Brewfile` | Tools only this machine needs | `bootstrap.sh` |
| `local/host.env` | Optional synced-folder link (`SYNC_FOLDER`, `SYNC_LINK`) | `install.sh` |

On a new machine, ask your coding assistant to run the setup in
`AGENTS.md`. It asks a few questions and writes these files. Or copy
the templates and edit them by hand.

`local/` is not backed up by git. Keep a copy somewhere private if you
want it on the next machine.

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
