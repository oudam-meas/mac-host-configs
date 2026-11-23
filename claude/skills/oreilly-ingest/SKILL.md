---
name: oreilly-ingest
description: The tool on this machine that finds and downloads O'Reilly books as Markdown, PDF, EPUB, JSON or text — where it lives, the `./oreilly` CLI, how the Chrome cookie login works, and how to pull upstream changes into the fork. Use when the user wants to search, download or export an O'Reilly book, when `oreilly status` reports an expired token, or when updating the tool.
---

# oreilly-ingest

Exports O'Reilly Learning books for reading and for LLM use. Needs a valid
O'Reilly subscription.

- Path: `~/Personal/Projects/active/oreilly-books/tools/oreilly-ingest/`
- Fork: `git@github.com:oudam-meas/oreilly-ingest.git` (remote `origin`)
- Upstream: `https://github.com/Mosaibah/oreilly-ingest.git` (remote `upstream`)
- Working branch: `feature/cli`. It holds the `./oreilly` CLI, which upstream
  does not have.
- Books land in `output/<book-slug>/`.

## Commands

Run from the repo folder. `./oreilly` uses `.venv/bin/python`, so no venv
activation is needed.

```bash
./oreilly serve                                     # web UI on http://localhost:8008, refreshes cookies
./oreilly status                                    # is the saved session usable?
./oreilly search "MLOps"                            # prints book IDs
./oreilly chapters <id>                             # numbered chapter list
./oreilly download <id> --format md --chapters 1-5  # export
./oreilly refresh                                   # copy fresh cookies from Chrome
```

## Login

Cookies are copied from one Chrome profile. `~/.zshrc` sets
`OREILLY_CHROME_PROFILE="Profile 1"`. That is the folder name shown as
"Profile Path" in `chrome://version`, not the name shown in Chrome's profile
menu.

The `orm-jwt` token lasts about 15 minutes. `serve` and `download` refresh it
on a thread. Chrome only mints a new token while an O'Reilly tab is open, so
keep one open during a long export.

`oreilly status` printing `Not usable: token_expired` means: open O'Reilly in
that Chrome profile, then run `./oreilly refresh`.

## Local changes

The default port is changed from 8000 to 8008 in `main.py`, `web/server.py`,
`cli/__main__.py`, `Dockerfile`, `docker-compose.yml`, `README.md` and
`CLAUDE.md`. Upstream still uses 8000, so these files can conflict on merge.

## Pulling upstream changes

```bash
git fetch upstream
git branch -f main upstream/main     # main tracks upstream and holds no own work
git checkout feature/cli
git merge main
```

Stash uncommitted work first.

## Tests

`pytest` is not installed in `.venv`. Use:

```bash
.venv/bin/python -m unittest discover -s tests
```

Since upstream `442b112`, one test fails on upstream's own code:
`test_link_rewriting.TestMarkdownLinkTargets.test_images_untouched`. It expects
`./Images/foo.png`, but upstream PR #30 moved Markdown image paths to
`../OEBPS/Images/` on purpose (`plugins/markdown.py`). The test is stale. The
code is correct.

Some tests call the live API and print `HTTP 401` when the session has expired.
