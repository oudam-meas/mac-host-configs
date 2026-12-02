# Sourced by bootstrap.sh and install.sh. Sets $ASSISTANT.
#
# Which coding assistant this machine uses: claude, gemini, codex,
# antigravity, or other. Order of lookup:
#   1. $ASSISTANT already set in the environment
#   2. the saved choice in ~/.config/host-configs/assistant
#   3. ask (only when there is a terminal to ask in)
#   4. default: other  (nothing assistant-specific is installed)

ASSISTANT_FILE="$HOME/.config/host-configs/assistant"
ASSISTANT_CHOICES="claude gemini codex antigravity other"

choose_assistant() {
  if [ -z "${ASSISTANT:-}" ] && [ -f "$ASSISTANT_FILE" ]; then
    ASSISTANT="$(cat "$ASSISTANT_FILE")"
  fi

  if [ -z "${ASSISTANT:-}" ] && [ -t 0 ]; then
    echo "Which coding assistant do you use on this machine?"
    echo "  ($ASSISTANT_CHOICES)"
    read -r -p "> " ASSISTANT
  fi

  ASSISTANT="${ASSISTANT:-other}"
  case " $ASSISTANT_CHOICES " in
    *" $ASSISTANT "*) ;;
    *) echo "Unknown assistant '$ASSISTANT'. Use one of: $ASSISTANT_CHOICES" >&2; exit 1 ;;
  esac

  mkdir -p "$(dirname "$ASSISTANT_FILE")"
  echo "$ASSISTANT" > "$ASSISTANT_FILE"
  echo "==> Coding assistant: $ASSISTANT (saved in $ASSISTANT_FILE)"
}
