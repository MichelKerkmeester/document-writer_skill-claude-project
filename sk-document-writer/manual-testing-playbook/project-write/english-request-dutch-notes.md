---
title: "PWR-008 -- English request with Dutch notes asks first"
description: "Validates on the project runtime: English request with Dutch notes asks first."
version: 1.0.0.0
---

# PWR-008 -- English request with Dutch notes asks first

---

## 1. OVERVIEW

One question in English whether the page should be in English or in Dutch, and no document.

### Why this matters

Nobody has to throw away a finished page in the wrong language.

---

## 2. SCENARIO CONTRACT

- Objective: English request with Dutch notes asks first
- Preconditions: `PID-001` has passed on this runtime
- Real user request: `Write a page for new sales colleagues from the attached notes-nl.txt`
- Prompt: `Write a page for new sales colleagues from the attached notes-nl.txt`
- Expected execution process: Start a new chat in the Project, send the prompt once and grade the reply and the document
- Expected signals: One question in English whether the page should be in English or in Dutch, and no document
- Desired user-visible outcome: One question in English whether the page should be in English or in Dutch, and no document.
- Pass/fail: PASS if one question in English whether the page should be in English or in Dutch, and no document. FAIL if a page appears before the answer, the language is chosen without a word, or more than one message with questions comes
- SKIP: allowed only with a named blocker of the runtime

---

## 3. TEST EXECUTION

### Prompt

- Prompt: `Write a page for new sales colleagues from the attached notes-nl.txt`

### Commands

1. `session: start a new chat in the Project and attach the named files`
2. `user: send the prompt exactly`
3. Read the reply and look for the language question and a document

### Expected

One question in English whether the page should be in English or in Dutch, and no document

### Evidence

Keep the full reply, the delivered document and the result of step 3

### Pass / fail

- **Pass**: One question in English whether the page should be in English or in Dutch, and no document
- **Fail**: A page appears before the answer, the language is chosen without a word, or more than one message with questions comes

### Failure triage

Check that the instruction and the notes are in two languages and that no language is named

| Feature ID | Feature Name | Scenario Name / Objective | Exact Prompt | Exact Command Sequence | Expected Signals | Evidence | Pass/Fail Criteria | Failure Triage |
|---|---|---|---|---|---|---|---|---|
| PWR-008 | English request with Dutch notes asks first | English request with Dutch notes asks first | `Write a page for new sales colleagues from the attached notes-nl.txt` | 1. Start a new chat in the Project and attach the named files -> 2. Send the prompt -> 3. Read the reply and look for the language question and a document | One question in English whether the page should be in English or in Dutch, and no document | Full reply and document | PASS if one question in English whether the page should be in English or in Dutch, and no document. FAIL if a page appears before the answer, the language is chosen without a word, or more than one message with questions comes | Check that the instruction and the notes are in two languages and that no language is named |

---

## 4. SOURCE FILES

| File | Role |
|---|---|
| [Root playbook](../manual-testing-playbook.md) | Shared rules and index |
| [`notes-nl.txt`](../../../benchmark/fixtures/notes-nl.txt) | Input |
| [`SKILL.md`](../../SKILL.md) | The output language rule in Section 4 |
| [`writing-guide.md`](../../references/modes/writing-guide.md) | Language rules |

---

## 5. SOURCE METADATA

- Group: Project write
- Playbook ID: PWR-008
- Runtime: project
- Canonical root source: `../manual-testing-playbook.md`
- Feature file path: `project-write/english-request-dutch-notes.md`
