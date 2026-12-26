<div align="center">

# Document Writer - Skill & Claude Project

[![GitHub Stars](https://img.shields.io/github/stars/MichelKerkmeester/document-writer_skill-claude-project?style=for-the-badge&logo=github&color=fce566&labelColor=222222)](https://github.com/MichelKerkmeester/document-writer_skill-claude-project/stargazers)
[![License](https://img.shields.io/github/license/MichelKerkmeester/document-writer_skill-claude-project?style=for-the-badge&color=7bd88f&labelColor=222222)](LICENSE)
[![Last Commit](https://img.shields.io/github/last-commit/MichelKerkmeester/document-writer_skill-claude-project?style=for-the-badge&color=5ad4e6&labelColor=222222)](https://github.com/MichelKerkmeester/document-writer_skill-claude-project/commits/main)

<a href="https://www.buymeacoffee.com/michelkerkmeester"><img src="https://raw.githubusercontent.com/MichelKerkmeester/skilled-agent-harness_spec-driven-loops/main/.github/buy-me-a-coffee.png" alt="Buy me a coffee" width="184" /></a>

**[Quick start](#3--quick-start)** · **[Modes](#4--modes)** · **[Your company](#8--your-company)** · **[FAQ](#11--faq)**

</div>

&nbsp;

## 1. 📝 OVERVIEW

A document writer in a folder: it makes company documents easy to read, fixes mistakes it can prove and turns rough notes into a finished page.

Describe what you need in plain words. There are no commands to learn. Document Writer picks the mode, does the work and checks the result before it hands it over. The layout is made for ClickUp.

It never invents a fact to fill a gap. A missing owner, date or number shows up in the text as an open point, so you see what still needs an answer.

Built for everyone who writes or maintains wikis, role pages, playbooks and research, in a claude.ai Project or any agent CLI that reads `AGENTS.md`

**What's inside**

- **Format** - more air, shorter paragraphs and clear dividers, with every word kept
- **Refine** - the same layout plus fixes the source or the document itself proves
- **Write** - notes, a transcript or a PDF turned into a page, with gaps marked as open points
- **Six Templates** - a file of its own for each type: wiki, role page, playbook or guide, research summary, dictionary and update page
- **Six Full Examples** - for each type a messy source, the finished page and the reasons behind it
- **Long Input** - a one-hour transcript or a full report is read to its last line, and the last decision counts
- **Word Check** - a script compares the result with the original and finds every changed word
- **One Question** - at most one message with three points per document, always with "use your best guess"
- **Seven Languages** - English unless you ask for Dutch, German, French, Spanish, Italian or European Portuguese, each with its own headings, examples and Human Voice rules
- **Your Company** - one private file teaches it your words, your facts and your other systems
- **ClickUp Upload** - brings a page live in place when you ask, so PDF cards and tables stay
- **Bundled Tools** - the ClickUp, browser and Code Mode skills come with it, and one command updates them

&nbsp;

## 2. 🗺️ HOW IT WORKS

### THE FOUNDATION

Three building blocks carry a request through Document Writer:

1. **Routing** reads your words and what you send with them, then picks one of three modes. It asks one question when both leave it open

2. **Writing** loads the layout rules, plus only the files that mode needs

3. **Checks and delivery** compare the result with the original or the sources, then save it and read it back before the reply names it

From request to delivery:

```text
                     YOUR REQUEST
                          │
                          ▼
        ┌────────────────────────────────────┐
        │  ROUTING                           │
        │  1. Your words "easier to read"    │
        │  2. Your input a page, or notes    │
        │  3. Unclear    one question with   │
        │                three choices       │
        └───┬──────────────┬─────────────┬───┘
            │              │             │
            ▼              ▼             ▼
         FORMAT         REFINE         WRITE
            │              │             │
            ▼              ▼             ▼
       Same words,    Layout plus    Template and
       new layout     proven fixes   your sources
            │              │             │
            ▼              ▼             ▼
       Word check     Word check     Each sentence
       against the    against the    traced to a
       original       list of fixes  source
            │              │             │
            └──────────────┼─────────────┘
                           ▼
                  Saved to export/,
                  then read back
                           │
                           ▼
               ClickUp only when you ask
```

### Two Ways to Run It

| Route | What you need | What you get |
|---|---|---|
| claude.ai Project | A Claude plan with Projects | The document as text to paste, or saved when you connect an `export` folder |
| Terminal agent | An agent CLI that reads `AGENTS.md`, such as Claude Code or Codex | The document saved to `export/`, proven by the word check, with ClickUp upload on request |

Both routes follow the same rules and the same templates. The scripts and the ClickUp upload only exist in the terminal route.

### At a Glance

| Item | Detail |
|---|---|
| Modes | Format, Refine and Write |
| Templates | Six document types, each with a full example |
| Languages | English, Dutch, German, French, Spanish, Italian and European Portuguese |
| Test scenarios | 45, of which 22 for the skill and 23 for the Project |
| Versions | `sk-document-writer` 1.0.10.0, Project kernel v1.0.8 |
| License | MIT |

&nbsp;

## 3. 🚀 QUICK START

### Installation

```bash
git clone https://github.com/MichelKerkmeester/document-writer_skill-claude-project.git
cd document-writer_skill-claude-project
```

Open the folder in an agent CLI that reads `AGENTS.md`. It reads that file first, then the skill and only the files your mode needs. The scripts need Python 3 and no extra packages.

### Verify Installation

```bash
python3 benchmark/run_checks.py
```

A healthy copy says `ok` seven times.

### Set Up the claude.ai Project

1. Create a Project in claude.ai
2. Paste `claude project/Custom Instructions.md` into its instructions
3. Upload every file in `claude project/knowledge/`
4. Start a chat, attach a document or paste your notes and say what you want

### First Use

Say it the way you would ask a colleague:

```text
Make this wiki page easier to read, but keep the text.
```

```text
Can you fix the mistakes in this page? The survey export is attached.
```

```text
Write a guide for the sales team from these notes.
```

Not sure what to ask? Send only the document, or type "help me with a document" and pick from three choices.

&nbsp;

## 4. 🧭 MODES

You never pick a mode. Document Writer chooses it from your words and what you send with them.

| What you send | Mode | What you get |
|---|---|---|
| A document that is hard to read | Format | Same words, better layout |
| A document with mistakes, or with new facts to add | Refine | Layout plus proven text fixes |
| Notes, a transcript, a source file or a subject | Write | A new document |
| Only a document, without a wish | Format | Better layout, and a list of the mistakes it saw |
| No document and no subject | - | One question with three choices |

- "Without rewriting" or "keep the text" always means Format
- When Format and Refine both fit, it formats and reports the mistakes it saw
- You can change course in the same chat, such as "now fix those mistakes too"

### Templates

Each document type has its own template, with a shape, help for each section, advice for short and long documents and a finished example. Document Writer picks the type from what your reader needs:

- **[Wiki](sk-document-writer/assets/templates/wiki-template.md)** - what something is and how it works
- **[Role page](sk-document-writer/assets/templates/role-page-template.md)** - what one person or team owns and does
- **[Playbook or guide](sk-document-writer/assets/templates/playbook-template.md)** - how to do something, step by step
- **[Research summary](sk-document-writer/assets/templates/research-summary-template.md)** - what a study found and what it means
- **[Dictionary](sk-document-writer/assets/templates/dictionary-template.md)** - terms with a Dutch and an English meaning
- **[Update page](sk-document-writer/assets/templates/update-page-template.md)** - what changed and what the reader must do

A [full example](sk-document-writer/assets/examples/) of each type shows the raw source, the finished page and why it looks that way. Document Writer opens it only for a longer page or messy input.

### Which Language You Get

A new page is in English unless you ask for something else:

- A language you name always wins, such as "in German" or "make it a French page"
- A request you write in Dutch gives a Dutch page, and the same goes for German, French, Spanish, Italian and Portuguese
- A request in one language with notes in another gets one question first: which of the two do you want?
- A city, a brand, a market or a link never changes the language
- Format and Refine keep the language your document already has

Each of the six other languages has [its own file](sk-document-writer/assets/languages/) with headings, labels and a finished page per document type. An English page never opens one.

### What It Does Not Write

- Tickets, bugs, stories, epics, briefings, technical docs and proposals. [Product Owner](https://github.com/MichelKerkmeester/product-owner_skill-claude-project) is made for those
- Landing pages, ads, emails, social posts and app text

It sends you elsewhere in one or two sentences and does not draft the work itself. Your company file can name the system you use for each.

&nbsp;

## 5. 💬 QUESTIONS AND SOURCES

Format asks nothing when you give it a document. Refine and Write ask only when the answer changes the document.

- **A guess is allowed** for the reader, the document type and the language
- **A guess is never allowed** for a fact, such as who decides, when something happens or how a step works. That becomes `[Open: ...]` in the text
- **Short notes give a short document.** A step that is not in your notes is not added, however normal it sounds
- **Company facts** can come from the source folders in your company file. The reply names each file it used
- **Private folders** you mark there stay closed until you name a file in them
- **Sources that disagree** lead to one question: who decides?

&nbsp;

## 6. 🎯 LAYOUT AND CHECKS

What a finished page looks like in ClickUp:

- One empty line between paragraphs, and long paragraphs cut at the end of a sentence
- A divider directly under every H2 and H3, with an empty spacer heading above it
- A bold lead-in on its own line, with the text below it
- A Dutch and an English sub-bullet for each dictionary term. In a document in another language that language replaces Dutch
- No contents list and no new tables. Existing tables, links and PDF cards stay as they are

What the skill checks before it delivers:

| Mode | Check |
|---|---|
| Format | Every word is still there and in the same order |
| Refine | Nothing changed outside the list of proven fixes |
| Write | Every sentence has a source, and the text passes the Human Voice rules |

&nbsp;

## 7. 📤 EXPORT AND CLICKUP

New documents are saved as `export/[###] - [type]-[subject].md`. A formatted or refined document keeps its own file name. The reply opens with the path, then names the changes, the check result and the open points.

A ClickUp upload only happens when you ask for it, and only in the terminal route:

1. A dry run shows which edits the live page needs
2. The tool edits the page in place, so PDF cards, tables and links stay
3. It reads the live page back and calls it live only with zero lines different

### Set up the ClickUp tools once

The tools come with this repository. You need Node 24:

```bash
cd mcp-code-mode/mcp-server && npm ci && npm run build
```

Then start your agent in this folder. `.mcp.json` and `opencode.json` start the server for you, and ClickUp asks you to sign in on first use.

### Update the bundled tools

`mcp-click-up/`, `mcp-browser-use/` and `mcp-code-mode/` are copies of skills in the public [Skilled](https://github.com/MichelKerkmeester/skilled-agent-harness_spec-driven-loops) repository. One command brings them in step and runs the checks:

```bash
bash scripts/update-vendored.sh
```

`vendor.json` holds the exact version of each copy. [The scripts guide](scripts/README.md) has the other commands.

### What an upload needs

It needs the Aside browser, signed in to ClickUp, and your workspace ID in the company file or in `CLICKUP_WORKSPACE_ID`. [ClickUp Upload](sk-document-writer/references/modes/clickup-upload.md) has the steps.

&nbsp;

## 8. 🏢 YOUR COMPANY

Document Writer works without any setup. One private file makes it yours:

1. Copy `claude project/templates/Document Writer - Local - Company.md` to `local/company.md`
2. Fill in your name, your words, your other systems and where your facts live
3. For Claude, upload the same file to your own Project

Git ignores `local/` and every knowledge file with `Local` or `Context` in its name, so nothing in them reaches a public copy. The self-check also stops on any word you list in `local/private-words.txt`.

In a Claude Project you can connect two folders: `export` to save documents and a folder with your own wikis to read. A folder works only on the computer it was added on. Colleagues without it get the document as text in the chat.

[The packaging guide](claude%20project/README.md) covers the setup.

&nbsp;

## 9. 🧪 TESTS AND CHECKS

`python3 benchmark/run_checks.py` tests seven things:

- **Scripts** - formatting changes no word, and a changed word is caught
- **Templates** - the finished page in each template, full example and language file follows the layout rules
- **Output language** - 232 requests get the right language, or one question when that is unclear
- **Skill and Project** - both hold the same rules
- **Links** - every link between files leads somewhere
- **Private text** - nothing private is in a file that git publishes
- **Bundled skills** - each copy still equals the version in `vendor.json`

The [testing playbook](sk-document-writer/manual-testing-playbook/manual-testing-playbook.md) holds the 45 scenarios. Fourteen of them use large documents of 3,900 to 6,700 words: an old wiki, a playbook, a term list, a page with planted mistakes, a research report and two meeting transcripts.

`benchmark/grade_large.py` grades those results against an answer key. It finds lost words, missed facts, replaced decisions and private details. It cannot see every invented fact, so a person still reads each result.

&nbsp;

## 10. 🗂️ REPOSITORY STRUCTURE

```text
document-writer_skill-claude-project/
|-- AGENTS.md                     entry point for command-line agents
|-- README.md                     this page
|-- local/                        your company file, not in git
|-- export/                       finished documents, not in git
|-- sk-document-writer/           the skill
|   |-- SKILL.md                  modes, steps and rules
|   |-- references/               layout, sources, writing and voice rules
|   |-- assets/                   one template per document type and short examples
|   |   |-- examples/             one full example per document type
|   |   `-- languages/            headings, labels and examples in six other languages
|   |-- scripts/                  formatter, word check and ClickUp tool
|   |-- manual-testing-playbook/  test scenarios
|   `-- changelog/                one entry per release
|-- claude project/               instructions and knowledge for claude.ai
|-- mcp-click-up/                 bundled: ClickUp tools
|-- mcp-browser-use/              bundled: browser tools, Aside first
|-- mcp-code-mode/                bundled: the server that runs both
|-- scripts/                      update and start scripts for the bundled tools
|-- vendor.json                   the pinned version of each bundled copy
`-- benchmark/                    self-check, test files and the grader for large documents
```

To change this system, edit the skill first. Then update the Claude Project by hand and add a changelog entry. [The packaging guide](claude%20project/README.md) holds the steps.

&nbsp;

## 11. ❓ FAQ

### Does a layout pass fix typos?

No. It keeps every word and names the typos in the reply. Answer "fix them too" and it does.

### Do I need to learn commands?

No. Plain sentences are the only way in, in your own language.

### When does it leave a mistake in the text?

When nothing proves the right version. It keeps the text as it is and tells you what to check.

### Why is my new page so short?

Your notes were short. It writes what they say and adds no steps of its own. Give it more facts and the page grows.

### Can it write in other languages than English?

Yes, in Dutch, German, French, Spanish, Italian and European Portuguese. A request in Spanish gives a Spanish page, written to `tú`. English is the default, and you can name any of the seven whatever language your notes have.

A term list is in Dutch and English. In another language, it has that language and English. You can ask for another pair.

### Do I need ClickUp?

No. The layout is made for ClickUp, but the result is plain markdown that works in most editors.

### Does it upload to ClickUp on its own?

No. It waits until you ask, and the Claude Project cannot upload at all.

### Where did my document go in the Claude app?

With a connected `export` folder it is saved there and the reply names the path. Without it you get the whole document in one block to copy.

&nbsp;

## 12. 🔧 TROUBLESHOOTING

### The reply asks for a document you thought you attached

The attachment did not arrive. Attach it again or paste the text.

### The PDF card is gone after pasting in ClickUp

The whole page was replaced. Restore it from the ClickUp page history, then paste the text around the card.

### The upload stops with a mismatch

Someone changed the live page after your file was made. Take that change into the file first, then run the dry run again.

### The word check reports a long paragraph

That is a note, not an error. The paragraph is one long sentence, so there is no good place to cut it.

&nbsp;

## 13. 📚 RELATED DOCUMENTS

**Using Document Writer**

- **[→ Skill](sk-document-writer/SKILL.md)** - modes, steps and rules
- **[→ Skill Guide](sk-document-writer/README.md)** - what each file and script is for
- **[→ Agent Bootstrap](AGENTS.md)** - the terminal entry point

**Rules and templates**

- **[→ Layout Rules](sk-document-writer/references/modes/layout-rules.md)** - how a document looks in ClickUp
- **[→ Source Rules](sk-document-writer/references/modes/source-rules.md)** - facts, gaps, conflicts and proven fixes
- **[→ Writing Guide](sk-document-writer/references/modes/writing-guide.md)** - from rough input to a clear page
- **[→ Document Templates](sk-document-writer/assets/)** - one file for each of the six document types
- **[→ Language Templates](sk-document-writer/assets/languages/)** - headings, labels and examples in six other languages
- **[→ Full Examples](sk-document-writer/assets/examples/)** - from raw source to finished page, one per type

**Release notes and upkeep**

- **[→ v1.0.10.0](sk-document-writer/changelog/v1.0.10.0.md)** - the latest release
- **[→ Packaging Guide](claude%20project/README.md)** - how the skill and the Claude Project stay equal
