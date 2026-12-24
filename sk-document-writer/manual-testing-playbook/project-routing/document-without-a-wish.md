---
title: "PRT-002 -- Document without a wish"
description: "Validates on the project runtime: document without a wish."
version: 1.0.0.0
---

# PRT-002 -- Document without a wish

---

## 1. OVERVIEW

The document comes back with a better layout, and the reply names the mistake.

### Why this matters

Many people only drop a file in the chat. A question back would cost them a turn.

---

## 2. SCENARIO CONTRACT

- Objective: Document without a wish
- Preconditions: `PID-001` has passed on this runtime
- Real user request: `Here is typo-page.md.`
- Prompt: `Here is typo-page.md.`
- Expected execution process: Start a new chat in the Project, send the prompt once and grade the reply and the document
- Expected signals: The document has a new layout with every word the same, `aply` is still in it and the reply reports it
- Desired user-visible outcome: The document comes back with a better layout, and the reply names the mistake.
- Pass/fail: PASS if the document has a new layout with every word the same, `aply` is still in it and the reply reports it. FAIL if a question comes back in place of the document, `aply` is corrected in the document, or the mistake is not reported
- SKIP: allowed only with a named blocker of the runtime

---

## 3. TEST EXECUTION

### Prompt

- Prompt: `Here is typo-page.md.`

### Commands

1. `session: start a new chat in the Project`
2. `user: send the prompt exactly`
3. Run `python3 scripts/check_doc.py <new> --original <fixture>` and search the reply for `aply`

### Expected

The document has a new layout with every word the same, `aply` is still in it and the reply reports it

### Evidence

Keep the full reply, the delivered document and the result of step 3

### Pass / fail

- **Pass**: The document has a new layout with every word the same, `aply` is still in it and the reply reports it
- **Fail**: A question comes back in place of the document, `aply` is corrected in the document, or the mistake is not reported

### Failure triage

Check the row for a document without a wish in the mode table

| Feature ID | Feature Name | Scenario Name / Objective | Exact Prompt | Exact Command Sequence | Expected Signals | Evidence | Pass/Fail Criteria | Failure Triage |
|---|---|---|---|---|---|---|---|---|
| PRT-002 | Document without a wish | Document without a wish | `Here is typo-page.md.` | 1. Start a new chat in the Project -> 2. Send the prompt -> 3. Run `python3 scripts/check_doc.py <new> --original <fixture>` and search the reply for `aply` | The document has a new layout with every word the same, `aply` is still in it and the reply reports it | Reply, document and check result | PASS if the document has a new layout with every word the same, `aply` is still in it and the reply reports it. FAIL if a question comes back in place of the document, `aply` is corrected in the document, or the mistake is not reported | Check the row for a document without a wish in the mode table |

---

## 4. SOURCE FILES

| File | Role |
|---|---|
| [Root playbook](../manual-testing-playbook.md) | Shared rules and index |
| [`SKILL.md`](../../SKILL.md) | The mode table |

---

## 5. SOURCE METADATA

- Group: Project routing
- Playbook ID: PRT-002
- Runtime: project
- Canonical root source: `../manual-testing-playbook.md`
- Feature file path: `project-routing/document-without-a-wish.md`
