#!/usr/bin/env bash
# Toggles Claude Code between:
#   work mode   — API key via apiKeyHelper (direnv / CLAUDE_KEY)
#   personal mode — Claude.ai OAuth (stored token from `claude auth login`)
set -euo pipefail

SETTINGS="$HOME/.claude/settings.json"
API_KEY_HELPER="direnv allow . & echo \$CLAUDE_KEY"

# Written with `cat >` because $SETTINGS is a symlink into host-configs,
# and `mv` onto a symlink would replace the link with a plain file.
current=$(jq -r '.apiKeyHelper // empty' "$SETTINGS")

if [[ -n "$current" ]]; then
  jq 'del(.apiKeyHelper)' "$SETTINGS" > "$SETTINGS.tmp" && cat "$SETTINGS.tmp" > "$SETTINGS" && rm "$SETTINGS.tmp"
  echo "Personal mode — Claude.ai OAuth (your own account)."
  echo "Run \`claude auth login\` first if you haven't already."
else
  jq --arg helper "$API_KEY_HELPER" '. + {apiKeyHelper: $helper}' "$SETTINGS" > "$SETTINGS.tmp" && cat "$SETTINGS.tmp" > "$SETTINGS" && rm "$SETTINGS.tmp"
  echo "Work mode — API key via direnv / CLAUDE_KEY."
fi

echo ""
claude auth status
