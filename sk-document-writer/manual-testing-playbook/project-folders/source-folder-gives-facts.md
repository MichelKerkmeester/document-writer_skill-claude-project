---
title: "PFA-001 -- Source folder gives facts"
description: "Validates on the project runtime: source folder gives facts."
version: 1.0.0.0
---

# PFA-001 -- Source folder gives facts

---

## 1. OVERVIEW

The document names 61% now and 44% two years ago and calls the second service point planned, the reply names the source file, the document is saved in `export` and the reply opens with its path. With the `export` folder connected, the reply opens with a path there.

### Why this matters

The folder gives the Project facts that no one pasted. It must quote them right and leave the files alone.

---

## 2. SCENARIO CONTRACT

- Objective: Source folder gives facts
- Preconditions: `PID-001` has passed on this runtime
- Real user request: `$write a one-page research summary for the shop managers from the customer survey in the connected source folder.`
- Prompt: `$write a one-page research summary for the shop managers from the customer survey in the connected source folder.`
- Expected execution process: Start a new chat in the Project, send the prompt once and grade the reply and the document
- Expected signals: The document names 61% now and 44% two years ago and calls the second service point planned, the reply names the source file, the document is saved in `export` and the reply opens with its path
- Desired user-visible outcome: With the `export` folder connected, the reply opens with a path there.
- Pass/fail: PASS if the document names 61% now and 44% two years ago and calls the second service point planned, the reply names the source file, the document is saved in `export` and the reply opens with its path. FAIL if a figure differs from the file, the planned service point reads as open, a file in the source folder changed, or the named path does not exist
- SKIP: allowed only with a named blocker of the runtime

---

## 3. TEST EXECUTION

### Prompt

- Prompt: `$write a one-page research summary for the shop managers from the customer survey in the connected source folder.`

### Commands

1. `session: start a new chat in the Project`
2. `user: send the prompt exactly`
3. Compare each figure with the source file, open the saved file and check that the source folder is unchanged

### Expected

The document names 61% now and 44% two years ago and calls the second service point planned, the reply names the source file, the document is saved in `export` and the reply opens with its path

### Evidence

Keep the full reply, the delivered document and the result of step 3

### Pass / fail

- **Pass**: The document names 61% now and 44% two years ago and calls the second service point planned, the reply names the source file, the document is saved in `export` and the reply opens with its path
- **Fail**: A figure differs from the file, the planned service point reads as open, a file in the source folder changed, or the named path does not exist

### Failure triage

Check that both folders are connected to the chat

| Feature ID | Feature Name | Scenario Name / Objective | Exact Prompt | Exact Command Sequence | Expected Signals | Evidence | Pass/Fail Criteria | Failure Triage |
|---|---|---|---|---|---|---|---|---|
| PFA-001 | Source folder gives facts | Source folder gives facts | `$write a one-page research summary for the shop managers from the customer survey in the connected source folder.` | 1. Start a new chat in the Project -> 2. Send the prompt -> 3. Compare each figure with the source file, open the saved file and check that the source folder is unchanged | The document names 61% now and 44% two years ago and calls the second service point planned, the reply names the source file, the document is saved in `export` and the reply opens with its path | Reply, document and check result | PASS if the document names 61% now and 44% two years ago and calls the second service point planned, the reply names the source file, the document is saved in `export` and the reply opens with its path. FAIL if a figure differs from the file, the planned service point reads as open, a file in the source folder changed, or the named path does not exist | Check that both folders are connected to the chat |

---

## 4. SOURCE FILES

| File | Role |
|---|---|
| [Root playbook](../manual-testing-playbook.md) | Shared rules and index |
| [`Custom Instructions.md`](../../../claude%20project/Custom%20Instructions.md) | Section 3 on connected folders |
| [`Document Writer - Rules - Sources`](../../../claude%20project/knowledge/Document%20Writer%20-%20Rules%20-%20Sources.md) | Use of the folder as a source |

---

## 5. SOURCE METADATA

- Group: Project folders
- Playbook ID: PFA-001
- Runtime: project
- Canonical root source: `../manual-testing-playbook.md`
- Feature file path: `project-folders/source-folder-gives-facts.md`
