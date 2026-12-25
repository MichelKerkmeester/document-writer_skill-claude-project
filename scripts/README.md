---
title: "Document Writer - Scripts"
description: "How the bundled ClickUp, browser and Code Mode skills are updated and started."
---

# Document Writer - Scripts

`mcp-click-up/`, `mcp-browser-use/`, `mcp-code-mode/` and `scripts/vendored/code-mode/` are exact copies from the public Skilled repository. `vendor.json` holds the commit and the hash of every file.

---

## 1. UPDATE THE COPIES

```bash
bash scripts/update-vendored.sh
```

This brings each copy in step, then runs the self-check. When it prints a `rebuild:` line, run that command too, because the check cannot see an old build. Commit the changed files together with `vendor.json`.

- `--package mcp-click-up` updates one copy
- `--remote` reads the public repository, also when a local Skilled folder exists
- `--ref <commit>` with `--remote` pins an older or newer version

---

## 2. OTHER COMMANDS

| Command | What it does |
| --- | --- |
| `python3 scripts/vendor-sync.py status` | Shows which copy is behind |
| `python3 scripts/vendor-sync.py status --local` | Checks the copies without the source |
| `python3 scripts/vendor-sync.py diff` | Shows what an update would change |
| `python3 scripts/vendor-sync.py add --package <name> --upstream .skilled/skills/<path>` | Bundles another skill |
| `python3 scripts/vendor-sync.py push --package <name>` | Sends a fix made here to a local Skilled folder |

Never keep an edit only here. Change the skill in Skilled, or push the fix there, and then update.

In a repository with a Skilled folder above it, the script reads that folder. Set `VENDOR_UPSTREAM_ROOT` to read another one.

---

## 3. FILES

| File | What it does |
| --- | --- |
| `update-vendored.sh` | The one command of Section 1 |
| `vendor-sync.py` | Compares, pulls and pushes the copies |
| `code-mode.cjs` | Starts the bundled Code Mode server. `.mcp.json` and `opencode.json` call it |
| `tests/test_vendor_sync.py` | Tests the sync script in a temporary folder |

The Code Mode copy leaves out `node_modules` and `dist`, so your own build stays when you update.
