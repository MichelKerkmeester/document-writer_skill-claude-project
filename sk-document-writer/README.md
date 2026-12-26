---
title: "sk-document-writer"
description: "The skill package: three modes, a formatter, a word check and a ClickUp page tool."
---

# sk-document-writer

`SKILL.md` holds the rules. This page says what the files are for.

---

## 1. FILES

| Path | What it holds |
| --- | --- |
| `references/modes/layout-rules.md` | How a document looks in ClickUp |
| `references/modes/source-rules.md` | Facts, gaps, conflicts and proven fixes |
| `references/modes/writing-guide.md` | From rough input to a clear document |
| `references/modes/clickup-upload.md` | Bringing a document live, on request only |
| `references/human-voice/hvr-core.md`, `human-voice-rules.md`, `human-voice-nl.md`, `-de`, `-fr`, `-es`, `-it`, `-pt`, `conciseness.md` | What never to write, in each of the seven languages, and how to keep a text short |
| `../local/company.md` | Your own company file. It is private and optional |
| `assets/` | One template for each of the six document types, and short examples |
| `assets/examples/` | One full example per type: raw source, finished page and reasons |
| `assets/languages/` | Headings, labels and six finished pages in Dutch, German, French, Spanish, Italian and Portuguese, one file per language |
| `manual-testing-playbook/` | 45 test scenarios, 14 of them on large documents: `S` IDs for the skill, `P` IDs for the Claude Project |
| `changelog/` | One entry per release |

---

## 2. SCRIPTS

| Script | What it does |
| --- | --- |
| `scripts/format_doc.py` | Applies the layout rules and lists paragraphs to cut by hand |
| `scripts/check_doc.py` | Checks the layout and proves that no word changed |
| `scripts/clickup/page_tool.py` | Dry run, text fixes, layout edits, read-back and screenshots on a live ClickUp doc |
| `scripts/clickup/layout_edit.js`, `text_edit.js` | The part of the ClickUp tool that runs in the page. `page_tool.py` sends them, so never run them alone |
| `scripts/doc_model.py` | Line types both scripts share |

They need Python 3 and no extra packages. The ClickUp tool also needs the `aside` command and a signed-in Aside browser.
