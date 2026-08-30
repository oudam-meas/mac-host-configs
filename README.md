# host-configs

Machine-level tool configs, version controlled and symlinked into place.

## Setup on a new machine

```bash
git clone <this-repo> ~/host-configs

# Claude Code
ln -s ~/host-configs/claude/settings.json ~/.claude/settings.json
```

## Structure

| Directory | Symlink target |
|-----------|---------------|
| `claude/settings.json` | `~/.claude/settings.json` |
