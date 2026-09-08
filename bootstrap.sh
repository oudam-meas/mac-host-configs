#!/usr/bin/env bash
# Installs the tools the configs expect. Run once, before install.sh.
set -euo pipefail

REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

if ! command -v brew >/dev/null; then
  echo "Install Homebrew first: https://brew.sh" >&2
  exit 1
fi

echo "==> Homebrew packages"
brew bundle --file="$REPO/Brewfile"

echo "==> oh-my-zsh"
if [ ! -d "$HOME/.oh-my-zsh" ]; then
  RUNZSH=no CHSH=no sh -c \
    "$(curl -fsSL https://raw.githubusercontent.com/ohmyzsh/ohmyzsh/master/tools/install.sh)"
fi

# The theme and these two plugins are git clones, not brew formulae.
CUSTOM="$HOME/.oh-my-zsh/custom"
clone() {
  [ -d "$2" ] || git clone --depth 1 "$1" "$2"
}

echo "==> zsh theme and plugins"
clone https://github.com/romkatv/powerlevel10k.git          "$CUSTOM/themes/powerlevel10k"
clone https://github.com/zsh-users/zsh-autosuggestions      "$CUSTOM/plugins/zsh-autosuggestions"
clone https://github.com/zsh-users/zsh-syntax-highlighting  "$CUSTOM/plugins/zsh-syntax-highlighting"

echo "==> asdf plugins"
for plugin in golang nodejs python ruby; do
  asdf plugin list 2>/dev/null | grep -qx "$plugin" || asdf plugin add "$plugin"
done

echo
echo "Done. Next: $REPO/install.sh, then 'asdf install'."
