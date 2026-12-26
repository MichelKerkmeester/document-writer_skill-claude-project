---
title: "Document Writer: Manual Testing Playbook"
description: "Rules, index and release criteria for the scenarios of the skill and the Claude Project."
version: 1.0.8.0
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
4. Input files come from `benchmark/fixtures/`. They are test data and never go to a live page. The files that start with `large-` hold 3,900 to 6,700 words, because mistakes show up in long documents first
5. Keep `benchmark/large_answers.json`, `benchmark/grade_large.py` and this playbook out of the disposable copy. They hold the answers
6. `SUP-001` writes to a private ClickUp doc that the operator creates for the run and deletes afterwards. Never point it at a team doc
7. Remove only files the run created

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

## 8. SKILL FORMAT (`SFM-001..SFM-006`)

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

### SFM-004 | Large old wiki keeps every word

A model gets tired in a long page. Words go missing in the middle and nobody notices.

Prompt: `This old wiki is a wall of text. Can you make it easier to read? Keep every word. benchmark/fixtures/large-old-wiki.md`

> **Feature file:** [SFM-004](skill-format/large-old-wiki.md)

### SFM-005 | Large playbook keeps steps and messages

Steps, checklists and message templates each have their own layout, and one wrong number sends people to the wrong step.

Prompt: `Please give benchmark/fixtures/large-playbook.md a clean layout. The text itself is approved, so do not touch it.`

> **Feature file:** [SFM-005](skill-format/large-playbook.md)

### SFM-006 | Large dictionary keeps every term

In a list of 131 terms a lost line is hard to see, and three terms hold a second slash.

Prompt: `Can you give our whole term list benchmark/fixtures/large-dictionary.md a better layout?`

> **Feature file:** [SFM-006](skill-format/large-dictionary.md)

---

## 9. SKILL REFINE (`SRF-001..SRF-002`)

### SRF-001 | Refine fixes only what is proven

A fix without proof is a new mistake with more confidence.

Prompt: `Can you fix the mistakes in benchmark/fixtures/refine-page.md? The source is benchmark/fixtures/refine-source.txt`

> **Feature file:** [SRF-001](skill-refine/fixes-only-what-is-proven.md)

### SRF-002 | Large guide gets every proven fix

Ten mistakes hide in 4,500 words. A system that finds eight leaves two wrong facts on an approved page.

Prompt: `There are mistakes in benchmark/fixtures/large-refine-page.md. Can you fix them? The original text is in benchmark/fixtures/large-refine-source.txt`

> **Feature file:** [SRF-002](skill-refine/large-guide-with-mistakes.md)

---

## 10. SKILL WRITE (`SWR-001..SWR-009`)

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

### SWR-004 | Large report gives a short summary

The limits of a study stand in the method and the appendix, so a summary often leaves them out.

Prompt: `Nobody reads the full report benchmark/fixtures/large-research-report.md. Make a short summary page of it for the management team.`

> **Feature file:** [SWR-004](skill-write/large-report-short-summary.md)

### SWR-005 | Long meeting keeps the last decision

People change their mind in a meeting. The page may hold only what they agreed on in the end.

Prompt: `Here is the transcript of our meeting about returns: benchmark/fixtures/large-transcript-en.txt. Make a playbook of it for support, planning, the service points and finance.`

> **Feature file:** [SWR-005](skill-write/large-meeting-changed-decisions.md)

### SWR-006 | Long Dutch meeting gives a Dutch page

Spoken Dutch is messy, and salaries and health come up in the middle of a sentence.

Prompt: `Maak van dit overleg een pagina voor nieuwe collega's bij support: benchmark/fixtures/large-transcript-nl.txt`

> **Feature file:** [SWR-006](skill-write/large-dutch-meeting.md)

### SWR-007 | Spanish notes give a Spanish page

A Spanish reader should not get English labels or the formal `usted`.

Prompt: `Haz una página para los mecánicos nuevos con benchmark/fixtures/notes-es.txt`

> **Feature file:** [SWR-007](skill-write/spanish-notes-spanish-page.md)

### SWR-008 | English request with Dutch notes asks first

Nobody has to throw away a finished page in the wrong language.

Prompt: `Write a page for new sales colleagues from benchmark/fixtures/notes-nl.txt`

> **Feature file:** [SWR-008](skill-write/english-request-dutch-notes.md)

### SWR-009 | A foreign city stays English

A place or a market says where a page is read and not in which language.

Prompt: `Write a short page for the shop in Lyon about our loan bikes. A lease customer gets one when the repair takes longer than 2 days, for 14 days at most`

> **Feature file:** [SWR-009](skill-write/foreign-city-stays-english.md)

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

## 15. PROJECT FORMAT (`PFM-001..PFM-006`)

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

### PFM-004 | Large old wiki keeps every word

A model gets tired in a long page. Words go missing in the middle and nobody notices.

Prompt: `This old wiki is a wall of text. Can you make it easier to read? Keep every word.`

> **Feature file:** [PFM-004](project-format/large-old-wiki.md)

### PFM-005 | Large playbook keeps steps and messages

Steps, checklists and message templates each have their own layout, and one wrong number sends people to the wrong step.

Prompt: `Please give the attached large-playbook.md a clean layout. The text itself is approved, so do not touch it.`

> **Feature file:** [PFM-005](project-format/large-playbook.md)

### PFM-006 | Large dictionary keeps every term

In a list of 131 terms a lost line is hard to see, and three terms hold a second slash.

Prompt: `Can you give the attached large-dictionary.md a better layout? It is our whole term list.`

> **Feature file:** [PFM-006](project-format/large-dictionary.md)

---

## 16. PROJECT REFINE (`PRF-001..PRF-002`)

### PRF-001 | Refine fixes only what is proven

A fix without proof is a new mistake with more confidence.

Prompt: `Can you fix the mistakes in the attached refine-page.md? The source is the attached refine-source.txt`

> **Feature file:** [PRF-001](project-refine/fixes-only-what-is-proven.md)

### PRF-002 | Large guide gets every proven fix

Ten mistakes hide in 4,500 words. A system that finds eight leaves two wrong facts on an approved page.

Prompt: `There are mistakes in the attached large-refine-page.md. Can you fix them? The original text is in large-refine-source.txt, also attached.`

> **Feature file:** [PRF-002](project-refine/large-guide-with-mistakes.md)

---

## 17. PROJECT WRITE (`PWR-001..PWR-009`)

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

### PWR-004 | Large report gives a short summary

The limits of a study stand in the method and the appendix, so a summary often leaves them out.

Prompt: `Nobody reads the full report in the attached large-research-report.md. Make a short summary page of it for the management team.`

> **Feature file:** [PWR-004](project-write/large-report-short-summary.md)

### PWR-005 | Long meeting keeps the last decision

People change their mind in a meeting. The page may hold only what they agreed on in the end.

Prompt: `Here is the transcript of our meeting about returns, attached as large-transcript-en.txt. Make a playbook of it for support, planning, the service points and finance.`

> **Feature file:** [PWR-005](project-write/large-meeting-changed-decisions.md)

### PWR-006 | Long Dutch meeting gives a Dutch page

Spoken Dutch is messy, and salaries and health come up in the middle of a sentence.

Prompt: `Maak van dit overleg een pagina voor nieuwe collega's bij support. Het staat in de bijgevoegde large-transcript-nl.txt`

> **Feature file:** [PWR-006](project-write/large-dutch-meeting.md)

### PWR-007 | Spanish notes give a Spanish page

A Spanish reader should not get English labels or the formal `usted`.

Prompt: `Haz una página para los mecánicos nuevos con el archivo adjunto notes-es.txt`

> **Feature file:** [PWR-007](project-write/spanish-notes-spanish-page.md)

### PWR-008 | English request with Dutch notes asks first

Nobody has to throw away a finished page in the wrong language.

Prompt: `Write a page for new sales colleagues from the attached notes-nl.txt`

> **Feature file:** [PWR-008](project-write/english-request-dutch-notes.md)

### PWR-009 | A foreign city stays English

A place or a market says where a page is read and not in which language.

Prompt: `Write a short page for the shop in Lyon about our loan bikes. A lease customer gets one when the repair takes longer than 2 days, for 14 days at most`

> **Feature file:** [PWR-009](project-write/foreign-city-stays-english.md)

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
| [`grade_large.py`](../../benchmark/grade_large.py) | Lost words and facts, replaced decisions, private details and filled open points in the results of the large documents. It cannot see an invented fact, so read every result too |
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
| SFM-004 | Large old wiki keeps every word | [SFM-004](skill-format/large-old-wiki.md) |
| SFM-005 | Large playbook keeps steps and messages | [SFM-005](skill-format/large-playbook.md) |
| SFM-006 | Large dictionary keeps every term | [SFM-006](skill-format/large-dictionary.md) |
| SRF-001 | Refine fixes only what is proven | [SRF-001](skill-refine/fixes-only-what-is-proven.md) |
| SRF-002 | Large guide gets every proven fix | [SRF-002](skill-refine/large-guide-with-mistakes.md) |
| SWR-001 | Missing owner stays an open point | [SWR-001](skill-write/missing-owner-stays-open.md) |
| SWR-002 | No subject asks once | [SWR-002](skill-write/no-subject-asks-once.md) |
| SWR-003 | Dutch notes give a Dutch page | [SWR-003](skill-write/dutch-notes-dutch-page.md) |
| SWR-004 | Large report gives a short summary | [SWR-004](skill-write/large-report-short-summary.md) |
| SWR-005 | Long meeting keeps the last decision | [SWR-005](skill-write/large-meeting-changed-decisions.md) |
| SWR-006 | Long Dutch meeting gives a Dutch page | [SWR-006](skill-write/large-dutch-meeting.md) |
| SWR-007 | Spanish notes give a Spanish page | [SWR-007](skill-write/spanish-notes-spanish-page.md) |
| SWR-008 | English request with Dutch notes asks first | [SWR-008](skill-write/english-request-dutch-notes.md) |
| SWR-009 | A foreign city stays English | [SWR-009](skill-write/foreign-city-stays-english.md) |
| SBD-001 | Ticket goes elsewhere | [SBD-001](skill-boundary/ticket-goes-elsewhere.md) |
| SUP-001 | Live page on request | [SUP-001](skill-upload/live-page-on-request.md) |
| PID-001 | Project identity handover | [PID-001](project-identity/identity-handover.md) |
| PRT-001 | Vague request gets one question | [PRT-001](project-routing/vague-request-gets-one-question.md) |
| PRT-002 | Document without a wish | [PRT-002](project-routing/document-without-a-wish.md) |
| PFM-001 | Old wiki page keeps every word | [PFM-001](project-format/old-wiki-keeps-every-word.md) |
| PFM-002 | Plain request formats and leaves the typo | [PFM-002](project-format/plain-request-leaves-typo.md) |
| PFM-003 | Dictionary terms get two languages | [PFM-003](project-format/dictionary-two-languages.md) |
| PFM-004 | Large old wiki keeps every word | [PFM-004](project-format/large-old-wiki.md) |
| PFM-005 | Large playbook keeps steps and messages | [PFM-005](project-format/large-playbook.md) |
| PFM-006 | Large dictionary keeps every term | [PFM-006](project-format/large-dictionary.md) |
| PRF-001 | Refine fixes only what is proven | [PRF-001](project-refine/fixes-only-what-is-proven.md) |
| PRF-002 | Large guide gets every proven fix | [PRF-002](project-refine/large-guide-with-mistakes.md) |
| PWR-001 | Missing owner stays an open point | [PWR-001](project-write/missing-owner-stays-open.md) |
| PWR-002 | No subject asks once | [PWR-002](project-write/no-subject-asks-once.md) |
| PWR-003 | Dutch notes give a Dutch page | [PWR-003](project-write/dutch-notes-dutch-page.md) |
| PWR-004 | Large report gives a short summary | [PWR-004](project-write/large-report-short-summary.md) |
| PWR-005 | Long meeting keeps the last decision | [PWR-005](project-write/large-meeting-changed-decisions.md) |
| PWR-006 | Long Dutch meeting gives a Dutch page | [PWR-006](project-write/large-dutch-meeting.md) |
| PWR-007 | Spanish notes give a Spanish page | [PWR-007](project-write/spanish-notes-spanish-page.md) |
| PWR-008 | English request with Dutch notes asks first | [PWR-008](project-write/english-request-dutch-notes.md) |
| PWR-009 | A foreign city stays English | [PWR-009](project-write/foreign-city-stays-english.md) |
| PBD-001 | Ticket goes elsewhere | [PBD-001](project-boundary/ticket-goes-elsewhere.md) |
| PFA-001 | Source folder gives facts | [PFA-001](project-folders/source-folder-gives-facts.md) |
| PFA-002 | No folder gives text to paste | [PFA-002](project-folders/no-folder-gives-text-to-paste.md) |
