---
title: "Document Writer - ClickUp Upload"
description: "How to bring a finished document live in ClickUp, only when the user asks for it."
version: 1.0.6.0
---

# Document Writer - ClickUp Upload

Read this only when the user asks to put a document in ClickUp. A finished document is not a request to upload it.

---

## 1. BEFORE YOU START

- The Aside browser is open and signed in to ClickUp. Run `aside guide repl` once per session
- The workspace ID is set, in `../local/company.md` or as `CLICKUP_WORKSPACE_ID`
- The user named the doc, or the file name carries its link
- `scripts/check_doc.py` is clean
- The ClickUp tools answer. A terminal agent started in this repository gets them from the bundled Code Mode server. When they are missing, `../mcp-code-mode/INSTALL-GUIDE.md` has the setup. Run the first-use check in Section 3 of `../mcp-click-up/references/mcp-tools.md` once per session

Uploading changes a page the whole team reads. For several docs, bring one live first and let the user look at it before the rest.

---

## 2. AN EXISTING DOC

The tool edits the live page in place with real key presses. PDF cards, tables, colours and links stay untouched. It never replaces a whole page.

1. Get the page list through Code Mode with `clickup_official.clickup_official_clickup_list_document_pages` and save the pages in order as `pages.json`, `[{"id": "...", "name": "..."}]`
2. Dry run: `python3 scripts/clickup/page_tool.py plan <file> --doc <doc id> --pages pages.json`
3. A mismatch means someone changed the page. Take that change into the local file first, then run the plan again
4. Text fixes go first: `... fix <file> --doc <doc id> --pages pages.json --fixes fixes.json`
5. Then the layout: `... write <file> --doc <doc id> --pages pages.json`. It reloads each page and checks it again
6. Read the pages back with `clickup_get_document_pages` in `text/md`, save the result and run `... readback <file> --doc <doc id> --pages pages.json --saved <result>`
7. Look at every changed page: `... shot <file> --doc <doc id> --pages pages.json --out <folder>`

Give each fix its page name and text from one paragraph only:

```json
[{"page": "Chapter 3", "old": "Budget pressues", "new": "Budget pressures"}]
```

Add `"in"` when the old text appears more than once on the page. It holds other words from the same paragraph. Add `"drop": true` with an empty `"new"` to remove a whole paragraph.

---

## 3. A NEW DOC OR PAGE

Follow the browser-first page write in `../mcp-click-up/references/doc-pages.md`. When the browser cannot be used, give the user the file to paste. Never replace the body on a page that holds a PDF card, because it replaces the whole body. Ask where the new doc belongs when the user did not say.

---

## 4. WHEN SOMETHING IS WRONG

- Aside does not answer: `../mcp-browser-use/mcp-aside-devtools/SKILL.md` has the checks
- The tool stops at the first page that fails. Do not go on with other pages
- Restore a damaged page from the ClickUp page history
- An empty line after a divider at the very end of a page is normal, because the editor keeps it
- An empty line under a divider in the read-back text is normal, because ClickUp writes its markdown that way
- A link that shows as a card gives a mismatch in the plan. That page is fine when the plan lists no edits for it
- Report a page as live only after step 6 shows zero lines different
