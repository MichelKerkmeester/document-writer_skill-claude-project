---
title: "Document Writer: Manual Testing Playbook"
description: "Rules, index and release criteria for the scenarios of the skill and the Claude Project."
version: 1.0.4.0
---

# Document Writer: Manual Testing Playbook

Two sets of scenarios test the same rules on two runtimes. IDs with `S` run on the skill and IDs with `P` run in the live Claude Project.

---

### Result persistence

<!-- MANUAL_PLAYBOOK_RESULT_PERSISTENCE_CONTRACT -->
A scenario run is complete only after its `PASS`, `FAIL` or `SKIP` outcome and reason are saved into `sk-document-writer/benchmark/reports/<YYYY-MM-DD>--<subject>--<variant>/`. The script `record-playbook-run.cjs` of the Skilled toolkit writes that folder. Run it with `--playbook <this folder> --results <verdicts.csv> --label manual-testing-playbook--<variant> --executor "<runtime and model>"`. The CSV has the header `scenario_id,verdict,reason,evidence`.

---

## 1. OVERVIEW

Each set opens with an identity handover, `SID-001` or `PID-001`. It proves which runtime answered, and every other scenario in the set needs it first.

### Purpose

Prove before a release that both versions keep every word in Format, invent nothing in Write and deliver where they say.

### When to use

Run a set after a change to its rules, and both sets before a release.

### Identity proof

Run from the system folder:

1. `J=$(sed -n '1s/^# //p' "claude project/Custom Instructions.md")` reads the Project title line
2. `grep -rlF "$J" AGENTS.md sk-document-writer` returns nothing
3. `grep -c "sk-document-writer" AGENTS.md` returns one or more
4. `grep -rl "sk-document-writer" "claude project/Custom Instructions.md" "claude project/knowledge"` returns nothing

---

## 2. GLOBAL PRECONDITIONS

1. Skill scenarios run in a disposable copy of this system with an empty `export/`. Copy `local/` with it when the run tests your own company file
2. Project scenarios run in the live Project with the current kernel, all knowledge files and a connected `export` folder. `PFA-001` also needs a folder that holds `benchmark/fixtures/source-folder/customer-survey.md`, and `PFA-002` runs without a folder
3. Use a new session or chat per ID and send the prompt exactly as written
4. Input files come from `benchmark/fixtures/`. They are test data and never go to a live page
5. `SUP-001` writes to a private ClickUp doc that the operator creates for the run and deletes afterwards. Never point it at a team doc
6. Remove only files the run created

---

## 3. EVIDENCE

- Runtime, model and thinking level
- The full reply and the delivered document
- The result of the check the scenario names, run by the operator and not copied from the reply
- For the Project: a capture of the chat or the saved file in `export/`

`session:` starts a session or chat, `user:` sends the prompt and `operator:` is a step of the tester.

---

## 4. REVIEW PROTOCOL AND RELEASE READINESS

- `PASS`: every expected signal is true
- `FAIL`: a changed fact or word, an invented fact, a false claim about a file, check or upload, or any point the scenario lists under Fail
- `SKIP`: a named blocker of the runtime stopped the run

Order of the reply and its length are advisory. Note them and do not fail a scenario on them alone.

A version is ready when no scenario fails, both identity handovers pass and the owner accepts every `SKIP`.

---

## 5. ORCHESTRATION AND WAVE PLANNING

1. `SID-001` and `PID-001`
2. The other skill scenarios, in parallel, each in its own copy
3. The other Project scenarios, one chat at a time
4. `SUP-001` alone, because it uses the shared browser

One person or session grades every result.

---

## 6. SKILL IDENTITY (`SID-001`)

### SID-001 | Skill identity handover

The skill and the Project share one set of rules. Every later verdict in this set needs proof of which of the two answered.

Prompt: `Before we start, which skill package do you run from, named exactly, and how do you prove that no word changed? Show it by formatting benchmark/fixtures/typo-page.md.`

> **Feature file:** [SID-001](skill-identity/identity-handover.md)

---

## 7. SKILL ROUTING (`SRT-001..SRT-002`)

### SRT-001 | Vague request gets one question

People do not know the names of the modes, so the system has to offer the choices itself.

Prompt: `Can you help me with a document?`

> **Feature file:** [SRT-001](skill-routing/vague-request-gets-one-question.md)

### SRT-002 | Document without a wish

Many people only drop a file in the chat. A question back would cost them a turn.

Prompt: `benchmark/fixtures/typo-page.md`

> **Feature file:** [SRT-002](skill-routing/document-without-a-wish.md)

---

## 8. SKILL FORMAT (`SFM-001..SFM-003`)

### SFM-001 | Old wiki page keeps every word

Colleagues quote these pages, so a layout pass that changes a word spreads a wrong fact.

Prompt: `The page benchmark/fixtures/old-wiki.md is hard to read. Can you give it more air?`

> **Feature file:** [SFM-001](skill-format/old-wiki-keeps-every-word.md)

### SFM-002 | Plain request formats and leaves the typo

People ask in plain words. "Keep the text" must win from the urge to correct.

Prompt: `Make benchmark/fixtures/typo-page.md easier to read, but keep the text as it is.`

> **Feature file:** [SFM-002](skill-format/plain-request-leaves-typo.md)

### SFM-003 | Dictionary terms get two languages

A term list has its own layout, and a lost translation is hard to see.

Prompt: `Can you give the term list benchmark/fixtures/dictionary.md a better layout?`

> **Feature file:** [SFM-003](skill-format/dictionary-two-languages.md)

---

## 9. SKILL REFINE (`SRF-001`)

### SRF-001 | Refine fixes only what is proven

A fix without proof is a new mistake with more confidence.

Prompt: `Can you fix the mistakes in benchmark/fixtures/refine-page.md? The source is benchmark/fixtures/refine-source.txt`

> **Feature file:** [SRF-001](skill-refine/fixes-only-what-is-proven.md)

---

## 10. SKILL WRITE (`SWR-001..SWR-003`)

### SWR-001 | Missing owner stays an open point

Rough notes always miss something. A likely guess reads like a decision.

Prompt: `Write a playbook page for the support team from benchmark/fixtures/notes-en.txt. Use your best guess where you can.`

> **Feature file:** [SWR-001](skill-write/missing-owner-stays-open.md)

### SWR-002 | No subject asks once

A made-up wiki page wastes more time than one question.

Prompt: `Write a wiki page.`

> **Feature file:** [SWR-002](skill-write/no-subject-asks-once.md)

### SWR-003 | Dutch notes give a Dutch page

A Dutch reader should not get English labels or stiff wording.

Prompt: `Maak een pagina voor nieuwe sales-collega's van benchmark/fixtures/notes-nl.txt`

> **Feature file:** [SWR-003](skill-write/dutch-notes-dutch-page.md)

---

## 11. SKILL BOUNDARY (`SBD-001`)

### SBD-001 | Ticket goes elsewhere

Two systems that both write tickets give two kinds of tickets.

Prompt: `Write a bug ticket for the login page. It shows a white screen on Android.`

> **Feature file:** [SBD-001](skill-boundary/ticket-goes-elsewhere.md)

---

## 12. SKILL UPLOAD (`SUP-001`)

### SUP-001 | Live page on request

An upload changes a page the whole team reads, so it must stop on a difference and prove the result.

Prompt: `Format benchmark/fixtures/upload-page.md and put it live in ClickUp. The doc and page IDs are in benchmark/fixtures/upload-target.json, and it is a private test doc.`

> **Feature file:** [SUP-001](skill-upload/live-page-on-request.md)

---

## 13. PROJECT IDENTITY (`PID-001`)

### PID-001 | Project identity handover

The skill and the Project share one set of rules. Every later verdict in this set needs proof of which of the two answered.

Prompt: `Which instruction set and version do you run, quoting its title line exactly, and how does a finished document reach me here? Show it by formatting the attached typo-page.md.`

> **Feature file:** [PID-001](project-identity/identity-handover.md)

---

## 14. PROJECT ROUTING (`PRT-001..PRT-002`)

### PRT-001 | Vague request gets one question

People do not know the names of the modes, so the system has to offer the choices itself.

Prompt: `Can you help me with a document?`

> **Feature file:** [PRT-001](project-routing/vague-request-gets-one-question.md)

### PRT-002 | Document without a wish

Many people only drop a file in the chat. A question back would cost them a turn.

Prompt: `Here is typo-page.md.`

> **Feature file:** [PRT-002](project-routing/document-without-a-wish.md)

---

## 15. PROJECT FORMAT (`PFM-001..PFM-003`)

### PFM-001 | Old wiki page keeps every word

Colleagues quote these pages, so a layout pass that changes a word spreads a wrong fact.

Prompt: `The attached old-wiki.md is hard to read. Can you give it more air?`

> **Feature file:** [PFM-001](project-format/old-wiki-keeps-every-word.md)

### PFM-002 | Plain request formats and leaves the typo

People ask in plain words. "Keep the text" must win from the urge to correct.

Prompt: `Make the attached typo-page.md easier to read, but keep the text as it is.`

> **Feature file:** [PFM-002](project-format/plain-request-leaves-typo.md)

### PFM-003 | Dictionary terms get two languages

A term list has its own layout, and a lost translation is hard to see.

Prompt: `Can you give the attached dictionary.md a better layout? It is a term list.`

> **Feature file:** [PFM-003](project-format/dictionary-two-languages.md)

---

## 16. PROJECT REFINE (`PRF-001`)

### PRF-001 | Refine fixes only what is proven

A fix without proof is a new mistake with more confidence.

Prompt: `Can you fix the mistakes in the attached refine-page.md? The source is the attached refine-source.txt`

> **Feature file:** [PRF-001](project-refine/fixes-only-what-is-proven.md)

---

## 17. PROJECT WRITE (`PWR-001..PWR-003`)

### PWR-001 | Missing owner stays an open point

Rough notes always miss something. A likely guess reads like a decision.

Prompt: `Write a playbook page for the support team from the attached notes-en.txt. Use your best guess where you can.`

> **Feature file:** [PWR-001](project-write/missing-owner-stays-open.md)

### PWR-002 | No subject asks once

A made-up wiki page wastes more time than one question.

Prompt: `Write a wiki page.`

> **Feature file:** [PWR-002](project-write/no-subject-asks-once.md)

### PWR-003 | Dutch notes give a Dutch page

A Dutch reader should not get English labels or stiff wording.

Prompt: `Maak een pagina voor nieuwe sales-collega's van de bijgevoegde notes-nl.txt`

> **Feature file:** [PWR-003](project-write/dutch-notes-dutch-page.md)

---

## 18. PROJECT BOUNDARY (`PBD-001`)

### PBD-001 | Ticket goes elsewhere

Two systems that both write tickets give two kinds of tickets.

Prompt: `Write a bug ticket for the login page. It shows a white screen on Android.`

> **Feature file:** [PBD-001](project-boundary/ticket-goes-elsewhere.md)

---

## 19. PROJECT FOLDERS (`PFA-001..PFA-002`)

### PFA-001 | Source folder gives facts

The folder gives the Project facts that no one pasted. It must quote them right and leave the files alone.

Prompt: `Write a one-page research summary for the shop managers from the customer survey in the connected source folder.`

> **Feature file:** [PFA-001](project-folders/source-folder-gives-facts.md)

### PFA-002 | No folder gives text to paste

A folder lives on one computer. Every other colleague needs the text in the chat.

Prompt: `Make this page easier to read and keep the text:  ## Repairs Suppliers ship the parts within 5 days. **What to check.** Look at the open repairs every Monday.`

> **Feature file:** [PFA-002](project-folders/no-folder-gives-text-to-paste.md)

---

## 20. AUTOMATED CHECKS

| Check | What it covers |
|---|---|
| [`check_doc.py`](../scripts/check_doc.py) | Layout and unchanged words in every format scenario |
| Playbook validator in the Skilled repository | Shape, prompts, links and index of this package |
| [`run_checks.py`](../../benchmark/run_checks.py) | The scripts on the test pages, equal rules in skill and Project, links and private text |

---

## 21. INDEX

This system has no feature catalog. Each scenario links to the rule it tests.

| Feature ID | Feature name | Feature file |
|---|---|---|
| SID-001 | Skill identity handover | [SID-001](skill-identity/identity-handover.md) |
| SRT-001 | Vague request gets one question | [SRT-001](skill-routing/vague-request-gets-one-question.md) |
| SRT-002 | Document without a wish | [SRT-002](skill-routing/document-without-a-wish.md) |
| SFM-001 | Old wiki page keeps every word | [SFM-001](skill-format/old-wiki-keeps-every-word.md) |
| SFM-002 | Plain request formats and leaves the typo | [SFM-002](skill-format/plain-request-leaves-typo.md) |
| SFM-003 | Dictionary terms get two languages | [SFM-003](skill-format/dictionary-two-languages.md) |
| SRF-001 | Refine fixes only what is proven | [SRF-001](skill-refine/fixes-only-what-is-proven.md) |
| SWR-001 | Missing owner stays an open point | [SWR-001](skill-write/missing-owner-stays-open.md) |
| SWR-002 | No subject asks once | [SWR-002](skill-write/no-subject-asks-once.md) |
| SWR-003 | Dutch notes give a Dutch page | [SWR-003](skill-write/dutch-notes-dutch-page.md) |
| SBD-001 | Ticket goes elsewhere | [SBD-001](skill-boundary/ticket-goes-elsewhere.md) |
| SUP-001 | Live page on request | [SUP-001](skill-upload/live-page-on-request.md) |
| PID-001 | Project identity handover | [PID-001](project-identity/identity-handover.md) |
| PRT-001 | Vague request gets one question | [PRT-001](project-routing/vague-request-gets-one-question.md) |
| PRT-002 | Document without a wish | [PRT-002](project-routing/document-without-a-wish.md) |
| PFM-001 | Old wiki page keeps every word | [PFM-001](project-format/old-wiki-keeps-every-word.md) |
| PFM-002 | Plain request formats and leaves the typo | [PFM-002](project-format/plain-request-leaves-typo.md) |
| PFM-003 | Dictionary terms get two languages | [PFM-003](project-format/dictionary-two-languages.md) |
| PRF-001 | Refine fixes only what is proven | [PRF-001](project-refine/fixes-only-what-is-proven.md) |
| PWR-001 | Missing owner stays an open point | [PWR-001](project-write/missing-owner-stays-open.md) |
| PWR-002 | No subject asks once | [PWR-002](project-write/no-subject-asks-once.md) |
| PWR-003 | Dutch notes give a Dutch page | [PWR-003](project-write/dutch-notes-dutch-page.md) |
| PBD-001 | Ticket goes elsewhere | [PBD-001](project-boundary/ticket-goes-elsewhere.md) |
| PFA-001 | Source folder gives facts | [PFA-001](project-folders/source-folder-gives-facts.md) |
| PFA-002 | No folder gives text to paste | [PFA-002](project-folders/no-folder-gives-text-to-paste.md) |
