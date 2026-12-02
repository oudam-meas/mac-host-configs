#!/usr/bin/env bash
# Symlinks every tracked config into place. Safe to run again.
set -euo pipefail

REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
STAMP=$(date +%Y%m%d-%H%M%S)
source "$REPO/lib/assistant.sh"
choose_assistant

LINKS=(
  "shell/zshrc:$HOME/.zshrc"
  "shell/zprofile:$HOME/.zprofile"
  "shell/aliases.zsh:$HOME/.aliases.zsh"
  "shell/p10k.zsh:$HOME/.p10k.zsh"

  "git/gitconfig:$HOME/.gitconfig"
  "git/gitconfig-personal:$HOME/.gitconfig-personal"
  "git/gitconfig-work:$HOME/.gitconfig-work"
  "git/gitignore_global:$HOME/.gitignore_global"

  "vim/init.vim:$HOME/.vimrc"
  "vim/nvim-init.lua:$HOME/.config/nvim/init.lua"
  "vim/ideavimrc:$HOME/.ideavimrc"
  "tmux/tmux.conf:$HOME/.tmux.conf"

  "vscode/settings.json:$HOME/Library/Application Support/Code/User/settings.json"
  "vscode/keybindings.json:$HOME/Library/Application Support/Code/User/keybindings.json"

  "asdf/asdfrc:$HOME/.asdfrc"
  "asdf/tool-versions:$HOME/.tool-versions"
)

# Claude Code reads these files natively. Other assistants do not: their
# agent ports the content instead (see AGENTS.md, "Other coding assistants").
CLAUDE_LINKS=(
  "claude/settings.json:$HOME/.claude/settings.json"
  "claude/CLAUDE.md:$HOME/.claude/CLAUDE.md"
  "claude/toggle-auth.sh:$HOME/.claude/toggle-auth.sh"
  "claude/agents:$HOME/.claude/agents"
  "claude/commands:$HOME/.claude/commands"
  "claude/skills:$HOME/.claude/skills"
)

link() {
  local src="$REPO/$1" dest="$2"

  if [ "$(readlink "$dest" 2>/dev/null)" = "$src" ]; then
    echo "ok       $dest"
    return
  fi

  if [ -e "$dest" ] || [ -L "$dest" ]; then
    mv "$dest" "$dest.backup-$STAMP"
    echo "backup   $dest.backup-$STAMP"
  fi

  mkdir -p "$(dirname "$dest")"
  ln -s "$src" "$dest"
  echo "linked   $dest"
}

if [ "$ASSISTANT" = claude ]; then
  LINKS+=("${CLAUDE_LINKS[@]}")
fi

missing=0
for entry in "${LINKS[@]}"; do
  src="$REPO/${entry%%:*}"
  if [ ! -e "$src" ]; then
    echo "missing source: $src" >&2
    missing=1
  fi
done
if [ "$missing" -ne 0 ]; then
  echo "Nothing was linked." >&2
  exit 1
fi

for entry in "${LINKS[@]}"; do
  link "${entry%%:*}" "${entry##*:}"
done

# iTerm2 has no per-file symlink target. Point it at the whole folder
# instead: it reads iterm/com.googlecode.iterm2.plist from there, and
# (once "Save changes to folder when iTerm2 quits" is checked in
# Preferences > General > Preferences) writes back into the same file.
defaults write com.googlecode.iterm2 PrefsCustomFolder -string "$REPO/iterm"
defaults write com.googlecode.iterm2 LoadPrefsFromCustomFolder -bool true
echo "linked   iTerm2 custom prefs folder -> $REPO/iterm"

# Without this, held h/j/k/l don't repeat in VSCode (macOS shows the
# accent picker instead) — breaks vscode-neovim movement.
defaults write com.microsoft.VSCode ApplePressAndHoldEnabled -bool false
echo "set      com.microsoft.VSCode ApplePressAndHoldEnabled -> false"

if [ ! -f "$HOME/.zshrc.local" ]; then
  echo '# Machine-local secrets and overrides. Not version controlled.' > "$HOME/.zshrc.local"
  chmod 600 "$HOME/.zshrc.local"
  echo "created  $HOME/.zshrc.local"
fi

echo
echo "Done. Secrets go in ~/.zshrc.local and each project's .envrc."

if [ "$ASSISTANT" != claude ]; then
  echo
  echo "Your coding assistant is '$ASSISTANT', so claude/ was not linked."
  echo "Open $REPO in your assistant and ask it:"
  echo "  \"Read AGENTS.md and port my instructions, skills and agents.\""
fi
