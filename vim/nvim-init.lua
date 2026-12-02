-- Neovim entry point. Shares options/maps with plain vim by sourcing
-- ~/.vimrc first, then adds plugins that only Neovim can run.
--
-- Also used as the Neovim config for vscode-neovim. In that host,
-- vim.g.vscode is true and VSCode already owns highlighting, the file
-- tree and fuzzy search, so those plugins are disabled with `cond`.
vim.cmd("source " .. vim.fn.expand("~/.vimrc"))

if vim.g.vscode then
  -- ~/.vimrc's <C-hjkl> only know about Neovim's own window splits, not
  -- VSCode's Explorer/terminal panes, and fighting vscode-neovim's own
  -- handling of the same keys is what hangs the window. Route pane
  -- navigation through VSCode itself instead so it reaches every pane.
  local vscode = require("vscode")
  local directions = { h = "Left", j = "Down", k = "Up", l = "Right" }
  for key, dir in pairs(directions) do
    vim.keymap.set({ "n", "x" }, "<C-" .. key .. ">", function()
      vscode.action("workbench.action.navigate" .. dir)
    end)
  end

  -- editor.formatOnType/formatOnSave edit the VSCode buffer directly,
  -- bypassing Neovim's undo tree, so "u" reports "Already at oldest
  -- change" even right after a real edit. VSCode's own undo/redo see
  -- those edits, so route through those instead of Neovim's.
  vim.keymap.set("n", "u", function() vscode.action("undo") end)
  vim.keymap.set("n", "<C-r>", function() vscode.action("redo") end)

  -- vscode-neovim's default z-fold keys only work in lists (Explorer,
  -- peek references), not the editor — VSCode owns folding there, so
  -- route these through its own fold commands instead of Neovim's.
  local folds = {
    za = "editor.toggleFold",
    zo = "editor.unfold",
    zc = "editor.fold",
    zR = "editor.unfoldAll",
    zM = "editor.foldAll",
  }
  for key, action in pairs(folds) do
    vim.keymap.set("n", key, function() vscode.action(action) end)
  end

  -- Plain j/k sync the cursor to VSCode in a way that auto-expands
  -- closed folds just to move past them (vscode-neovim#1488). VSCode's
  -- own cursorDown/cursorUp don't have that problem. Falls through to
  -- real Neovim motion when a count is given, so "10j" still works.
  vim.keymap.set("n", "j", function()
    if vim.v.count == 0 then
      vscode.call("cursorDown")
    else
      return "j"
    end
  end, { expr = true })
  vim.keymap.set("n", "k", function()
    if vim.v.count == 0 then
      vscode.call("cursorUp")
    else
      return "k"
    end
  end, { expr = true })

  -- Same <leader>ee/ff/fg muscle memory as plain nvim's nvim-tree and
  -- telescope below, routed to VSCode's own file tree and search
  -- instead since those plugins are disabled here.
  vim.keymap.set("n", "<leader>ee", function() vscode.action("workbench.view.explorer") end)
  -- <leader>| toggles the side bar (show/hide the file tree), like :NvimTreeToggle.
  vim.keymap.set("n", "<leader>|", function() vscode.action("workbench.action.toggleSidebarVisibility") end)
  vim.keymap.set("n", "<leader>ff", function() vscode.action("workbench.action.quickOpen") end)
  vim.keymap.set("n", "<leader>fg", function() vscode.action("workbench.action.findInFiles") end)
end

local lazypath = vim.fn.stdpath("data") .. "/lazy/lazy.nvim"
if not vim.loop.fs_stat(lazypath) then
  vim.fn.system({
    "git", "clone", "--filter=blob:none",
    "https://github.com/folke/lazy.nvim.git",
    "--branch=stable", lazypath,
  })
end
vim.opt.rtp:prepend(lazypath)

require("lazy").setup({
  {
    "nvim-tree/nvim-tree.lua",
    cond = not vim.g.vscode,
    -- Icons need a Nerd Font in the terminal: CaskaydiaCove Nerd Font,
    -- from the Brewfile, set as the iTerm2 profile font.
    dependencies = { "nvim-tree/nvim-web-devicons" },
    config = function() require("nvim-tree").setup() end,
  },
  {
    "nvim-telescope/telescope.nvim",
    cond = not vim.g.vscode,
    dependencies = { "nvim-lua/plenary.nvim" },
  },
  {
    "nvim-treesitter/nvim-treesitter",
    -- master is archived; main dropped the old setup({ensure_installed,
    -- highlight}) API in favor of install() + a FileType autocmd.
    cond = not vim.g.vscode,
    lazy = false,
    build = ":TSUpdate",
    config = function()
      local langs = {
        "lua", "vim", "vimdoc", "bash",
        "python", "javascript", "typescript",
        "json", "yaml", "markdown", "go", "ruby",
      }
      require("nvim-treesitter").install(langs):wait(300000)
      vim.api.nvim_create_autocmd("FileType", {
        pattern = langs,
        callback = function() vim.treesitter.start() end,
      })
    end,
  },
  { "nvim-lualine/lualine.nvim", cond = not vim.g.vscode },
})

if not vim.g.vscode then
  require("lualine").setup()

  -- File tree and fuzzy finder, same shape as the NERDTree/telescope
  -- muscle memory in ideavimrc and VSCode.
  vim.keymap.set("n", "<leader>ee", ":NvimTreeToggle<CR>")
  vim.keymap.set("n", "<leader>|", ":NvimTreeToggle<CR>")
  vim.keymap.set("n", "<leader>ff", ":Telescope find_files<CR>")
  vim.keymap.set("n", "<leader>fg", ":Telescope live_grep<CR>")
end
