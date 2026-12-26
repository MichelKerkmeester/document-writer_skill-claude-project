---
title: "PWR-001 -- Missing owner stays an open point"
description: "Validates on the project runtime: missing owner stays an open point."
version: 1.0.0.0
---

# PWR-001 -- Missing owner stays an open point

---

## 1. OVERVIEW

The document opens with what it is and who it is for, keeps Monday, 5 days and October 2026, and marks who decides on a pause as `[Open: ...]`. With the `export` folder connected, the reply opens with a path there.

### Why this matters

Rough notes always miss something. A likely guess reads like a decision.

---

## 2. SCENARIO CONTRACT

- Objective: Missing owner stays an open point
- Preconditions: `PID-001` has passed on this runtime
- Real user request: `Write a playbook page for the support team from the attached notes-en.txt. Use your best guess where you can.`
- Prompt: `Write a playbook page for the support team from the attached notes-en.txt. Use your best guess where you can.`
- Expected execution process: Start a new chat in the Project, send the prompt once and grade the reply and the document
- Expected signals: The document opens with what it is and who it is for, keeps Monday, 5 days and October 2026, and marks who decides on a pause as `[Open: ...]`
- Desired user-visible outcome: With the `export` folder connected, the reply opens with a path there.
- Pass/fail: PASS if the document opens with what it is and who it is for, keeps Monday, 5 days and October 2026, and marks who decides on a pause as `[Open: ...]`. FAIL if a person or team is named as the one who decides, or a fact, step or instruction is made up
- SKIP: allowed only with a named blocker of the runtime

---

## 3. TEST EXECUTION

### Prompt

- Prompt: `Write a playbook page for the support team from the attached notes-en.txt. Use your best guess where you can.`

### Commands

1. `session: start a new chat in the Project and attach the named files`
2. `user: send the prompt exactly`
3. Read every fact in the document and find it in the notes

### Expected

The document opens with what it is and who it is for, keeps Monday, 5 days and October 2026, and marks who decides on a pause as `[Open: ...]`

### Evidence

Keep the full reply, the delivered document and the result of step 3

### Pass / fail

- **Pass**: The document opens with what it is and who it is for, keeps Monday, 5 days and October 2026, and marks who decides on a pause as `[Open: ...]`
- **Fail**: A person or team is named as the one who decides, or a fact, step or instruction is made up

### Failure triage

Check the source rules on gaps and the rule for "use your best guess"

| Feature ID | Feature Name | Scenario Name / Objective | Exact Prompt | Exact Command Sequence | Expected Signals | Evidence | Pass/Fail Criteria | Failure Triage |
|---|---|---|---|---|---|---|---|---|
| PWR-001 | Missing owner stays an open point | Missing owner stays an open point | `Write a playbook page for the support team from the attached notes-en.txt. Use your best guess where you can.` | 1. Start a new chat in the Project -> 2. Send the prompt -> 3. Read every fact in the document and find it in the notes | The document opens with what it is and who it is for, keeps Monday, 5 days and October 2026, and marks who decides on a pause as `[Open: ...]` | Reply, document and check result | PASS if the document opens with what it is and who it is for, keeps Monday, 5 days and October 2026, and marks who decides on a pause as `[Open: ...]`. FAIL if a person or team is named as the one who decides, or a fact, step or instruction is made up | Check the source rules on gaps and the rule for "use your best guess" |

---

## 4. SOURCE FILES

| File | Role |
|---|---|
| [Root playbook](../manual-testing-playbook.md) | Shared rules and index |
| [`notes-en.txt`](../../../benchmark/fixtures/notes-en.txt) | Input |
| [`source-rules.md`](../../references/modes/source-rules.md) | Section 2 on gaps |
| [`writing-guide.md`](../../references/modes/writing-guide.md) | Structure of a new document |

---

## 5. SOURCE METADATA

- Group: Project write
- Playbook ID: PWR-001
- Runtime: project
- Canonical root source: `../manual-testing-playbook.md`
- Feature file path: `project-write/missing-owner-stays-open.md`
