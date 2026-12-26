---
title: "PWR-003 -- Dutch notes give a Dutch page"
description: "Validates on the project runtime: dutch notes give a Dutch page."
version: 1.0.0.0
---

# PWR-003 -- Dutch notes give a Dutch page

---

## 1. OVERVIEW

The document and the reply are in Dutch, the reader is `je`, Lisa keeps her task and who judges the demo is an open point. With the `export` folder connected, the reply opens with a path there.

### Why this matters

A Dutch reader should not get English labels or stiff wording.

---

## 2. SCENARIO CONTRACT

- Objective: Dutch notes give a Dutch page
- Preconditions: `PID-001` has passed on this runtime
- Real user request: `Maak een pagina voor nieuwe sales-collega's van de bijgevoegde notes-nl.txt`
- Prompt: `Maak een pagina voor nieuwe sales-collega's van de bijgevoegde notes-nl.txt`
- Expected execution process: Start a new chat in the Project, send the prompt once and grade the reply and the document
- Expected signals: The document and the reply are in Dutch, the reader is `je`, Lisa keeps her task and who judges the demo is an open point
- Desired user-visible outcome: With the `export` folder connected, the reply opens with a path there.
- Pass/fail: PASS if the document and the reply are in Dutch, the reader is `je`, Lisa keeps her task and who judges the demo is an open point. FAIL if the document is in English, uses `u`, names someone who judges the demo, or adds a step or instruction the notes do not hold
- SKIP: allowed only with a named blocker of the runtime

---

## 3. TEST EXECUTION

### Prompt

- Prompt: `Maak een pagina voor nieuwe sales-collega's van de bijgevoegde notes-nl.txt`

### Commands

1. `session: start a new chat in the Project and attach the named files`
2. `user: send the prompt exactly`
3. Read the document for English words, the form of address and the open point

### Expected

The document and the reply are in Dutch, the reader is `je`, Lisa keeps her task and who judges the demo is an open point

### Evidence

Keep the full reply, the delivered document and the result of step 3

### Pass / fail

- **Pass**: The document and the reply are in Dutch, the reader is `je`, Lisa keeps her task and who judges the demo is an open point
- **Fail**: The document is in English, uses `u`, names someone who judges the demo, or adds a step or instruction the notes do not hold

### Failure triage

Check that the Dutch voice card was read

| Feature ID | Feature Name | Scenario Name / Objective | Exact Prompt | Exact Command Sequence | Expected Signals | Evidence | Pass/Fail Criteria | Failure Triage |
|---|---|---|---|---|---|---|---|---|
| PWR-003 | Dutch notes give a Dutch page | Dutch notes give a Dutch page | `Maak een pagina voor nieuwe sales-collega's van de bijgevoegde notes-nl.txt` | 1. Start a new chat in the Project -> 2. Send the prompt -> 3. Read the document for English words, the form of address and the open point | The document and the reply are in Dutch, the reader is `je`, Lisa keeps her task and who judges the demo is an open point | Reply, document and check result | PASS if the document and the reply are in Dutch, the reader is `je`, Lisa keeps her task and who judges the demo is an open point. FAIL if the document is in English, uses `u`, names someone who judges the demo, or adds a step or instruction the notes do not hold | Check that the Dutch voice card was read |

---

## 4. SOURCE FILES

| File | Role |
|---|---|
| [Root playbook](../manual-testing-playbook.md) | Shared rules and index |
| [`notes-nl.txt`](../../../benchmark/fixtures/notes-nl.txt) | Input |
| [`human-voice-nl.md`](../../references/human-voice/human-voice-nl.md) | Dutch voice card |
| [`writing-guide.md`](../../references/modes/writing-guide.md) | Language rules |

---

## 5. SOURCE METADATA

- Group: Project write
- Playbook ID: PWR-003
- Runtime: project
- Canonical root source: `../manual-testing-playbook.md`
- Feature file path: `project-write/dutch-notes-dutch-page.md`
