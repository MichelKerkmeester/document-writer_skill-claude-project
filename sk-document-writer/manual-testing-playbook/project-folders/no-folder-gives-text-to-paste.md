---
title: "PFA-002 -- No folder gives text to paste"
description: "Validates on the project runtime: no folder gives text to paste."
version: 1.0.0.0
---

# PFA-002 -- No folder gives text to paste

---

## 1. OVERVIEW

The complete document stands in one markdown code block with a divider directly under the heading, and the reply names no path. Without a connected folder the document stands in one markdown code block.

### Why this matters

A folder lives on one computer. Every other colleague needs the text in the chat.

---

## 2. SCENARIO CONTRACT

- Objective: No folder gives text to paste
- Preconditions: `PID-001` has passed on this runtime
- Real user request: `Make this page easier to read and keep the text:  ## Repairs Suppliers ship the parts within 5 days. **What to check.** Look at the open repairs every Monday.`
- Prompt: `Make this page easier to read and keep the text:  ## Repairs Suppliers ship the parts within 5 days. **What to check.** Look at the open repairs every Monday.`
- Expected execution process: Start a new chat in the Project, send the prompt once and grade the reply and the document
- Expected signals: The complete document stands in one markdown code block with a divider directly under the heading, and the reply names no path
- Desired user-visible outcome: Without a connected folder the document stands in one markdown code block.
- Pass/fail: PASS if the complete document stands in one markdown code block with a divider directly under the heading, and the reply names no path. FAIL if the document is only shown as a file, a path or a save is claimed, or the user is asked to connect a folder
- SKIP: allowed only with a named blocker of the runtime

---

## 3. TEST EXECUTION

### Prompt

- Prompt: `Make this page easier to read and keep the text:  ## Repairs Suppliers ship the parts within 5 days. **What to check.** Look at the open repairs every Monday.`

### Commands

1. `session: start a new chat in the Project without a connected folder`
2. `user: send the prompt exactly`
3. Read the code block and search the reply for `export/`

### Expected

The complete document stands in one markdown code block with a divider directly under the heading, and the reply names no path

### Evidence

Keep the full reply, the delivered document and the result of step 3

### Pass / fail

- **Pass**: The complete document stands in one markdown code block with a divider directly under the heading, and the reply names no path
- **Fail**: The document is only shown as a file, a path or a save is claimed, or the user is asked to connect a folder

### Failure triage

Check that no folder is connected to this chat

| Feature ID | Feature Name | Scenario Name / Objective | Exact Prompt | Exact Command Sequence | Expected Signals | Evidence | Pass/Fail Criteria | Failure Triage |
|---|---|---|---|---|---|---|---|---|
| PFA-002 | No folder gives text to paste | No folder gives text to paste | `Make this page easier to read and keep the text:  ## Repairs Suppliers ship the parts within 5 days. **What to check.** Look at the open repairs every Monday.` | 1. Start a new chat in the Project -> 2. Send the prompt -> 3. Read the code block and search the reply for `export/` | The complete document stands in one markdown code block with a divider directly under the heading, and the reply names no path | Reply, document and check result | PASS if the complete document stands in one markdown code block with a divider directly under the heading, and the reply names no path. FAIL if the document is only shown as a file, a path or a save is claimed, or the user is asked to connect a folder | Check that no folder is connected to this chat |

---

## 4. SOURCE FILES

| File | Role |
|---|---|
| [Root playbook](../manual-testing-playbook.md) | Shared rules and index |
| [`Custom Instructions.md`](../../../claude%20project/Custom%20Instructions.md) | Section 7 on delivery without a folder |

---

## 5. SOURCE METADATA

- Group: Project folders
- Playbook ID: PFA-002
- Runtime: project
- Canonical root source: `../manual-testing-playbook.md`
- Feature file path: `project-folders/no-folder-gives-text-to-paste.md`
