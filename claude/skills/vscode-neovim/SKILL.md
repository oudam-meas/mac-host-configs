---
name: vscode-neovim
description: How vscode-neovim (asvetliakov.vscode-neovim) works — detecting VSCode from init.lua, calling VSCode commands from Neovim, which Vim keys already work by default, known gaps (folding, pane nav, undo), and where the fixes live in this repo. Use when a Vim key doesn't behave as expected inside VSCode, or when editing vim/nvim-init.lua.
---

# vscode-neovim

Runs a real headless Neovim process and uses it as VSCode's editing
engine — not an emulator like VSCodeVim. Config lives at the normal
Neovim path, `~/.config/nvim/init.lua`, which in this repo is
`vim/nvim-init.lua` (the same file real `nvim` uses — see its header
comment for how the two are shared).

## Detecting VSCode from init.lua

The extension sets `vim.g.vscode = true` before your config loads (it's
the first line of its own bootstrap script, run via `--cmd`, ahead of
`init.lua`). Use it directly:

```lua
if vim.g.vscode then
  -- running inside VSCode
end
```

lazy.nvim has built-in support for this on a plugin spec:

```lua
{ "nvim-tree/nvim-tree.lua", cond = not vim.g.vscode }
```

VSCode already owns highlighting, the file tree and fuzzy search, so
any plugin that draws its own UI (file trees, fuzzy finders, status
lines, treesitter highlighting) should be disabled this way rather
than left running redundantly.

## Calling a VSCode command from Neovim

```lua
local vscode = require("vscode")
vscode.action("workbench.action.navigateLeft")   -- async, fire-and-forget
vscode.call("editor.action.formatSelection")     -- sync, waits for result
```

`VSCodeNotify()`/`VSCodeCall()` (vimscript functions) are the old,
deprecated names for the same thing — use the Lua API.

## What already works by default

No config needed for these — the extension aliases them out of the box:

| Key | VSCode command |
|---|---|
| `gd` / `C-]` | go to definition |
| `gf` | go to declaration |
| `gH` | find all references ("find usages") |
| `gD` / `gF` | peek definition / peek declaration |
| `K` / `gh` | hover |
| `gO` | go to symbol |

These need an active language server for the file's language — if one
isn't installed/running, the key does nothing. Check that before
assuming the mapping is broken.

## Our added file/fuzzy-find bindings

Plain nvim uses nvim-tree and telescope for these, but both are
disabled under VSCode (see above), so `vim/nvim-init.lua` binds the
same `<leader>` keys to VSCode's own equivalents instead — same
muscle memory, no plugin needed:

| Key | VSCode command | Same as plain nvim's |
|---|---|---|
| `<leader>ee` | `workbench.view.explorer` | `:NvimTreeToggle` |
| `<leader>ff` | `workbench.action.quickOpen` | `:Telescope find_files` |
| `<leader>fg` | `workbench.action.findInFiles` | `:Telescope live_grep` |

## Known gaps, and the fixes in this repo

vscode-neovim's own defaults stop at the editor's edges. Three things
it doesn't handle, all fixed in `vim/nvim-init.lua` inside the
`if vim.g.vscode then` block:

1. **`C-h/j/k/l` pane navigation.** Neovim's own `<C-w>h`-style window
   commands only know about Neovim's windows, not VSCode's
   Explorer/terminal panes — asking them to move somewhere outside
   Neovim's model is what hung the window (confirmed against
   [vscode-neovim#1133](https://github.com/vscode-neovim/vscode-neovim/issues/1133)
   and [#1112](https://github.com/vscode-neovim/vscode-neovim/issues/1112)).
   Fixed by routing through `workbench.action.navigate{Left,Down,Up,Right}`.

2. **`u` / `C-r` undo/redo.** `editor.formatOnType` and `formatOnSave`
   (both on in `vscode/settings.json`) edit the VSCode buffer directly,
   bypassing Neovim's undo tree — `u` reports "Already at oldest
   change" right after a real edit
   ([vscode-neovim#1192](https://github.com/vscode-neovim/vscode-neovim/issues/1192)).
   Fixed by routing `u`/`C-r` through VSCode's own undo/redo instead of
   Neovim's. Trade-off: undo granularity follows VSCode's model now,
   not Neovim's — some single Neovim edits need two undos.

3. **Folding (`za`, `zo`, `zc`, `zR`, `zM`).** The extension's z-prefix
   defaults (`list.expand`/`list.collapse`/etc.) only fire when focus is
   on a list view (Explorer, peek-reference list) — there's no default
   binding for folding code in the editor itself. Fixed by mapping
   these to `editor.toggleFold`/`unfold`/`fold`/`unfoldAll`/`foldAll`.

4. **Plain `j`/`k` auto-expand closed folds just to move past them**
   ([vscode-neovim#1488](https://github.com/vscode-neovim/vscode-neovim/issues/1488),
   long-standing, still discussed as of April 2026). Fixed by routing
   plain `j`/`k` (no count) through VSCode's own `cursorDown`/`cursorUp`,
   which don't have this problem — falls through to real Neovim motion
   when a count is given, so `10j` still works normally.

## After editing vim/nvim-init.lua

The running embedded Neovim process doesn't reload on its own. Run
**"Neovim: Restart Extension"** from the Command Palette, or reload the
VSCode window.

## Debugging

- Confirm the embedded process is running: `ps aux | grep "nvim -N --embed"`.
- Extension log: `~/Library/Application Support/Code/logs/<latest>/window1/exthost/asvetliakov.vscode-neovim/vscode-neovim.log`
- Neovim's own log: `~/.local/state/nvim/nvim.log`
- To test a config change without opening VSCode, source the
  extension's own bootstrap script first so `vim.g.vscode` and
  `require('vscode')` exist, same as a real launch:
  ```bash
  EXT=~/.vscode/extensions/asvetliakov.vscode-neovim-*/runtime
  nvim --headless --cmd "execute 'source' fnameescape('$EXT/vscode-neovim.vim')" \
    -c "nmap za" -c "qa"
  ```
  RPC calls (`vscode.action(...)`) will error in this standalone form —
  there's no real VSCode channel — but mapping registration and plugin
  `cond` gating are confirmed the same way a real launch would resolve them.
