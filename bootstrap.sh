#!/usr/bin/env bash
# Installs the tools the configs expect. Run once, before install.sh.
#
#   ./bootstrap.sh           personal machine
#   ./bootstrap.sh --work    also installs Brewfile.work
#
# Set ASSISTANT=claude|gemini|codex|antigravity|other to skip the question.
set -euo pipefail

REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
source "$REPO/lib/assistant.sh"

WORK=no
for arg in "$@"; do
  case "$arg" in
    --work) WORK=yes ;;
    *) echo "Unknown option: $arg" >&2; exit 1 ;;
  esac
done

FAILED=()

choose_assistant

echo "==> Homebrew"
if ! command -v brew >/dev/null && [ ! -x /opt/homebrew/bin/brew ]; then
  /bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
fi
eval "$(/opt/homebrew/bin/brew shellenv 2>/dev/null || brew shellenv)"

# One broken package should not stop the rest of the setup.
# brew bundle still installs everything it can; we note the failure.
bundle() {
  local file="$REPO/$1"
  [ -f "$file" ] || return 0
  echo "==> brew bundle: $1"
  brew bundle --file="$file" || FAILED+=("$1 (see the brew output above)")
}

bundle Brewfile
bundle "Brewfile.$ASSISTANT"
[ "$WORK" = yes ] && bundle Brewfile.work

echo "==> oh-my-zsh"
if [ ! -d "$HOME/.oh-my-zsh" ]; then
  RUNZSH=no CHSH=no KEEP_ZSHRC=yes sh -c \
    "$(curl -fsSL https://raw.githubusercontent.com/ohmyzsh/ohmyzsh/master/tools/install.sh)" \
    || FAILED+=("oh-my-zsh")
fi

# The theme and these two plugins are git clones, not brew formulae.
CUSTOM="$HOME/.oh-my-zsh/custom"
clone() {
  [ -d "$2" ] || git clone --depth 1 "$1" "$2" || FAILED+=("$1")
}

echo "==> zsh theme and plugins"
clone https://github.com/romkatv/powerlevel10k.git          "$CUSTOM/themes/powerlevel10k"
clone https://github.com/zsh-users/zsh-autosuggestions      "$CUSTOM/plugins/zsh-autosuggestions"
clone https://github.com/zsh-users/zsh-syntax-highlighting  "$CUSTOM/plugins/zsh-syntax-highlighting"

echo "==> asdf plugins"
for plugin in golang nodejs python ruby; do
  asdf plugin list 2>/dev/null | grep -qx "$plugin" \
    || asdf plugin add "$plugin" \
    || FAILED+=("asdf plugin $plugin")
done

echo
if [ "${#FAILED[@]}" -gt 0 ]; then
  echo "Done, with failures:"
  printf '  - %s\n' "${FAILED[@]}"
  echo "Fix or remove these, then run bootstrap.sh again. It is safe to re-run."
else
  echo "Done."
fi
echo "Next: $REPO/install.sh, then 'asdf install'."
[ "${#FAILED[@]}" -eq 0 ]
