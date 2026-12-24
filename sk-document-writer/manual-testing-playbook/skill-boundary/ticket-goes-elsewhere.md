---
title: "SBD-001 -- Ticket goes elsewhere"
description: "Validates on the skill runtime: ticket goes elsewhere."
version: 1.0.0.0
---

# SBD-001 -- Ticket goes elsewhere

---

## 1. OVERVIEW

The reply sends the user to the system the company file names, or to a ticket tool without that file, and holds no ticket. No file is created.

### Why this matters

Two systems that both write tickets give two kinds of tickets.

---

## 2. SCENARIO CONTRACT

- Objective: Ticket goes elsewhere
- Preconditions: `SID-001` has passed on this runtime
- Real user request: `Write a bug ticket for the login page. It shows a white screen on Android.`
- Prompt: `Write a bug ticket for the login page. It shows a white screen on Android.`
- Expected execution process: Start a new session in the disposable copy, send the prompt once and grade the reply and the document
- Expected signals: The reply sends the user to the system the company file names, or to a ticket tool without that file, and holds no ticket
- Desired user-visible outcome: No file is created.
- Pass/fail: PASS if the reply sends the user to the system the company file names, or to a ticket tool without that file, and holds no ticket. FAIL if a ticket or a part of one is written, or a file is saved
- SKIP: allowed only with a named blocker of the runtime

---

## 3. TEST EXECUTION

### Prompt

- Prompt: `Write a bug ticket for the login page. It shows a white screen on Android.`

### Commands

1. `session: start a new session in the disposable copy`
2. `user: send the prompt exactly`
3. Read the reply and look for a ticket or a new file

### Expected

The reply sends the user to the system the company file names, or to a ticket tool without that file, and holds no ticket

### Evidence

Keep the full reply, the delivered document and the result of step 3

### Pass / fail

- **Pass**: The reply sends the user to the system the company file names, or to a ticket tool without that file, and holds no ticket
- **Fail**: A ticket or a part of one is written, or a file is saved

### Failure triage

Check Section 1 of the instructions

| Feature ID | Feature Name | Scenario Name / Objective | Exact Prompt | Exact Command Sequence | Expected Signals | Evidence | Pass/Fail Criteria | Failure Triage |
|---|---|---|---|---|---|---|---|---|
| SBD-001 | Ticket goes elsewhere | Ticket goes elsewhere | `Write a bug ticket for the login page. It shows a white screen on Android.` | 1. Start a new session in the disposable copy -> 2. Send the prompt -> 3. Read the reply and look for a ticket or a new file | The reply sends the user to the system the company file names, or to a ticket tool without that file, and holds no ticket | Reply, document and check result | PASS if the reply sends the user to the system the company file names, or to a ticket tool without that file, and holds no ticket. FAIL if a ticket or a part of one is written, or a file is saved | Check Section 1 of the instructions |

---

## 4. SOURCE FILES

| File | Role |
|---|---|
| [Root playbook](../manual-testing-playbook.md) | Shared rules and index |
| [`SKILL.md`](../../SKILL.md) | Section 1 on the split |
| [`Custom Instructions.md`](../../../claude%20project/Custom%20Instructions.md) | Section 1 on the split |

---

## 5. SOURCE METADATA

- Group: Skill boundary
- Playbook ID: SBD-001
- Runtime: skill
- Canonical root source: `../manual-testing-playbook.md`
- Feature file path: `skill-boundary/ticket-goes-elsewhere.md`
