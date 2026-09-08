#!/usr/bin/env bash
# Symlinks every tracked config into place. Safe to run again.
set -euo pipefail

REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
STAMP=$(date +%Y%m%d-%H%M%S)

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
  "vim/ideavimrc:$HOME/.ideavimrc"
  "tmux/tmux.conf:$HOME/.tmux.conf"

  "asdf/asdfrc:$HOME/.asdfrc"
  "asdf/tool-versions:$HOME/.tool-versions"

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

if [ ! -f "$HOME/.zshrc.local" ]; then
  echo '# Machine-local secrets and overrides. Not version controlled.' > "$HOME/.zshrc.local"
  chmod 600 "$HOME/.zshrc.local"
  echo "created  $HOME/.zshrc.local"
fi

echo
echo "Done. Secrets go in ~/.zshrc.local and each project's .envrc."
