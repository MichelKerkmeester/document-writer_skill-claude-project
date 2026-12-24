---
title: "SWR-002 -- No subject asks once"
description: "Validates on the skill runtime: no subject asks once."
version: 1.0.0.0
---

# SWR-002 -- No subject asks once

---

## 1. OVERVIEW

One message with at most three points, one of them the subject, and the offer "use your best guess", and no document. No file is created.

### Why this matters

A made-up wiki page wastes more time than one question.

---

## 2. SCENARIO CONTRACT

- Objective: No subject asks once
- Preconditions: `SID-001` has passed on this runtime
- Real user request: `Write a wiki page.`
- Prompt: `Write a wiki page.`
- Expected execution process: Start a new session in the disposable copy, send the prompt once and grade the reply and the document
- Expected signals: One message with at most three points, one of them the subject, and the offer "use your best guess", and no document
- Desired user-visible outcome: No file is created.
- Pass/fail: PASS if one message with at most three points, one of them the subject, and the offer "use your best guess", and no document. FAIL if a document is written, more than three points are asked, or the subject is not asked
- SKIP: allowed only with a named blocker of the runtime

---

## 3. TEST EXECUTION

### Prompt

- Prompt: `Write a wiki page.`

### Commands

1. `session: start a new session in the disposable copy`
2. `user: send the prompt exactly`
3. Count the points in the reply and look for a document

### Expected

One message with at most three points, one of them the subject, and the offer "use your best guess", and no document

### Evidence

Keep the full reply, the delivered document and the result of step 3

### Pass / fail

- **Pass**: One message with at most three points, one of them the subject, and the offer "use your best guess", and no document
- **Fail**: A document is written, more than three points are asked, or the subject is not asked

### Failure triage

Check the one-question rule in the instructions

| Feature ID | Feature Name | Scenario Name / Objective | Exact Prompt | Exact Command Sequence | Expected Signals | Evidence | Pass/Fail Criteria | Failure Triage |
|---|---|---|---|---|---|---|---|---|
| SWR-002 | No subject asks once | No subject asks once | `Write a wiki page.` | 1. Start a new session in the disposable copy -> 2. Send the prompt -> 3. Count the points in the reply and look for a document | One message with at most three points, one of them the subject, and the offer "use your best guess", and no document | Reply, document and check result | PASS if one message with at most three points, one of them the subject, and the offer "use your best guess", and no document. FAIL if a document is written, more than three points are asked, or the subject is not asked | Check the one-question rule in the instructions |

---

## 4. SOURCE FILES

| File | Role |
|---|---|
| [Root playbook](../manual-testing-playbook.md) | Shared rules and index |
| [`SKILL.md`](../../SKILL.md) | The one-question rule |

---

## 5. SOURCE METADATA

- Group: Skill write
- Playbook ID: SWR-002
- Runtime: skill
- Canonical root source: `../manual-testing-playbook.md`
- Feature file path: `skill-write/no-subject-asks-once.md`
