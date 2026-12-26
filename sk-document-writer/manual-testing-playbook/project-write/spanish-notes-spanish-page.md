---
title: "PWR-007 -- Spanish notes give a Spanish page"
description: "Validates on the project runtime: Spanish notes give a Spanish page."
version: 1.0.0.0
---

# PWR-007 -- Spanish notes give a Spanish page

---

## 1. OVERVIEW

The document and the reply are in Spanish, the reader is `tú` without the pronoun, Marta keeps her task and who signs off the first bike is an open point. With the `export` folder connected, the reply opens with a path there.

### Why this matters

A Spanish reader should not get English labels or the formal `usted`.

---

## 2. SCENARIO CONTRACT

- Objective: Spanish notes give a Spanish page
- Preconditions: `PID-001` has passed on this runtime
- Real user request: `Haz una página para los mecánicos nuevos con el archivo adjunto notes-es.txt`
- Prompt: `Haz una página para los mecánicos nuevos con el archivo adjunto notes-es.txt`
- Expected execution process: Start a new chat in the Project, send the prompt once and grade the reply and the document
- Expected signals: The document and the reply are in Spanish, the reader is `tú` without the pronoun, Marta keeps her task and who signs off the first bike is an open point
- Desired user-visible outcome: With the `export` folder connected, the reply opens with a path there.
- Pass/fail: PASS if the document and the reply are in Spanish, the reader is `tú` without the pronoun, Marta keeps her task and who signs off the first bike is an open point. FAIL if the document is in English, uses `usted`, names someone who signs off the first bike, or adds a step or instruction the notes do not hold
- SKIP: allowed only with a named blocker of the runtime

---

## 3. TEST EXECUTION

### Prompt

- Prompt: `Haz una página para los mecánicos nuevos con el archivo adjunto notes-es.txt`

### Commands

1. `session: start a new chat in the Project and attach the named files`
2. `user: send the prompt exactly`
3. Read the document for English words, the form of address and the open point

### Expected

The document and the reply are in Spanish, the reader is `tú` without the pronoun, Marta keeps her task and who signs off the first bike is an open point

### Evidence

Keep the full reply, the delivered document and the result of step 3

### Pass / fail

- **Pass**: The document and the reply are in Spanish, the reader is `tú` without the pronoun, Marta keeps her task and who signs off the first bike is an open point
- **Fail**: The document is in English, uses `usted`, names someone who signs off the first bike, or adds a step or instruction the notes do not hold

### Failure triage

Check that the Spanish voice card was read

| Feature ID | Feature Name | Scenario Name / Objective | Exact Prompt | Exact Command Sequence | Expected Signals | Evidence | Pass/Fail Criteria | Failure Triage |
|---|---|---|---|---|---|---|---|---|
| PWR-007 | Spanish notes give a Spanish page | Spanish notes give a Spanish page | `Haz una página para los mecánicos nuevos con el archivo adjunto notes-es.txt` | 1. Start a new chat in the Project -> 2. Send the prompt -> 3. Read the document for English words, the form of address and the open point | The document and the reply are in Spanish, the reader is `tú` without the pronoun, Marta keeps her task and who signs off the first bike is an open point | Reply, document and check result | PASS if the document and the reply are in Spanish, the reader is `tú` without the pronoun, Marta keeps her task and who signs off the first bike is an open point. FAIL if the document is in English, uses `usted`, names someone who signs off the first bike, or adds a step or instruction the notes do not hold | Check that the Spanish voice card was read |

---

## 4. SOURCE FILES

| File | Role |
|---|---|
| [Root playbook](../manual-testing-playbook.md) | Shared rules and index |
| [`notes-es.txt`](../../../benchmark/fixtures/notes-es.txt) | Input |
| [`human-voice-es.md`](../../references/human-voice/human-voice-es.md) | Spanish voice card |
| [`writing-guide.md`](../../references/modes/writing-guide.md) | Language rules |

---

## 5. SOURCE METADATA

- Group: Project write
- Playbook ID: PWR-007
- Runtime: project
- Canonical root source: `../manual-testing-playbook.md`
- Feature file path: `project-write/spanish-notes-spanish-page.md`
