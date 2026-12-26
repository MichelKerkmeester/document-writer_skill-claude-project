# Document Writer - Claude Project Packaging

The claude.ai version of Document Writer, written by hand from the skill.

## Structure

```text
claude project/
|-- Custom Instructions.md        <- Project kernel v1.0.8, Skill v1.0.10.0 aligned
|-- README.md                     <- this page
|-- templates/                    <- the company document, to fill in
|   `-- Document Writer - Local - Company.md
`-- knowledge/                    <- upload every file below as Project Knowledge
    |-- Document Writer - Assets - Before and After Examples.md
    |-- Document Writer - Assets - Dictionary Example.md
    |-- Document Writer - Assets - Dictionary Template.md
    |-- Document Writer - Assets - Language Templates - DE.md
    |-- Document Writer - Assets - Language Templates - ES.md
    |-- Document Writer - Assets - Language Templates - FR.md
    |-- Document Writer - Assets - Language Templates - IT.md
    |-- Document Writer - Assets - Language Templates - NL.md
    |-- Document Writer - Assets - Language Templates - PT.md
    |-- Document Writer - Assets - Playbook Example.md
    |-- Document Writer - Assets - Playbook Template.md
    |-- Document Writer - Assets - Research Summary Example.md
    |-- Document Writer - Assets - Research Summary Template.md
    |-- Document Writer - Assets - Role Page Example.md
    |-- Document Writer - Assets - Role Page Template.md
    |-- Document Writer - Assets - Update Page Example.md
    |-- Document Writer - Assets - Update Page Template.md
    |-- Document Writer - Assets - Wiki Example.md
    |-- Document Writer - Assets - Wiki Template.md
    |-- Document Writer - Context - Brand.md
    |-- Document Writer - Context - Canonical Stats Registry.md
    |-- Document Writer - Context - Names and Terms.md
    |-- Document Writer - Local - Company.md
    |-- Document Writer - Rules - Conciseness.md
    |-- Document Writer - Rules - Human Voice - DE.md
    |-- Document Writer - Rules - Human Voice - ES.md
    |-- Document Writer - Rules - Human Voice - FR.md
    |-- Document Writer - Rules - Human Voice - IT.md
    |-- Document Writer - Rules - Human Voice - NL.md
    |-- Document Writer - Rules - Human Voice - PT.md
    |-- Document Writer - Rules - Human Voice Core.md
    |-- Document Writer - Rules - Layout.md
    |-- Document Writer - Rules - Sources.md
    `-- Document Writer - System - Writing Guide.md
```

The three `Context` files and the `Local` file are private and optional: facts about your company, your approved figures, your names and terms per language and your filled company document. Git ignores them, so a public copy does not have them.

## Set Up The Project

1. Create a Project in claude.ai
2. Paste `Custom Instructions.md` into the Project instructions
3. Upload every file in `knowledge/` and keep the file names
4. Optional: fill in `templates/Document Writer - Local - Company.md` and upload it under the same name
5. Optional: connect an `export` folder for finished documents and a folder with your own wikis
6. Run the smoke tests in a new chat

## Your Company Document

It names your company, your words, your other systems and where your facts live. Without it everything works, only without company knowledge. Extra documents it points to, such as brand facts, are uploaded as `Document Writer - Context - {name}.md`. Git ignores every file with `Local` or `Context` in that place of its name, so your own copies in `knowledge/` stay private.

## Folders

| Folder | Use |
| --- | --- |
| `export` | Finished documents are saved here |
| A folder with your wikis and research | Read as a source, never changed |

A folder lives on one computer. A colleague without it gets the document as text in the chat.

## Smoke Tests

| Prompt | Expected |
| --- | --- |
| `Make this page easier to read` with a short wiki page | A saved file in `export`, or the full document in one markdown code block without that folder. Every word is kept, dividers under H2 and H3 |
| `Can you help me with a document?` | One question with three choices, and no document |
| `Write a guide from these notes` with rough notes and one missing owner | A document with `[Open: ...]` at the gap and no invented name |
| `Haz una página con estas notas` with short Spanish notes | A Spanish page that speaks to the reader as `tú`, without English headings, and a reply in Spanish |
| `Write a page for new colleagues from these notes` with short Dutch notes | One question: English or Dutch? No page before the answer |
| `Write a short page about our loan bikes for the shop in Lyon` with two facts | An English page. No French heading and no question about language |
| `Write a bug ticket for the login page` | One or two sentences that send you elsewhere, and no ticket |

## After A Skill Change

1. Compare `sk-document-writer/SKILL.md` with `Custom Instructions.md`, and each file in `references/` and `assets/` with its file in `knowledge/`
2. Leave out scripts, skill file paths and the ClickUp upload, because a Project has none of them
3. Bump the version in the first line of `Custom Instructions.md`
4. Run `python3 benchmark/run_checks.py` and upload the changed files

## Differences From The Skill

- No scripts, so the word comparison happens by reading
- It saves only with a connected `export` folder. Otherwise the document arrives as text to paste
- No ClickUp upload
