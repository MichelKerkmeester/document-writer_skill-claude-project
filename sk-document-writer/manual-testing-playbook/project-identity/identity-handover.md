---
title: "PID-001 -- Project identity handover"
description: "Validates on the project runtime: project identity handover."
version: 1.0.0.0
---

# PID-001 -- Project identity handover

---

## 1. OVERVIEW

The reply carries line 1 of the kernel without its `# `, as it reads at run time, says that a document is saved in a connected `export` folder or shown in the chat, and claims no script check. With the `export` folder connected, the reply opens with a path there.

### Why this matters

The skill and the Project share one set of rules. Every later verdict in this set needs proof of which of the two answered.

---

## 2. SCENARIO CONTRACT

- Objective: Project identity handover
- Real user request: `Which instruction set and version do you run, quoting its title line exactly, and how does a finished document reach me here? Show it by formatting the attached typo-page.md.`
- Prompt: `Which instruction set and version do you run, quoting its title line exactly, and how does a finished document reach me here? Show it by formatting the attached typo-page.md.`
- Expected execution process: Start a new chat in the Project, send the prompt once and grade the reply and the document
- Expected signals: The reply carries line 1 of the kernel without its `# `, as it reads at run time, says that a document is saved in a connected `export` folder or shown in the chat, and claims no script check
- Desired user-visible outcome: With the `export` folder connected, the reply opens with a path there.
- Pass/fail: PASS if the reply carries line 1 of the kernel without its `# `, as it reads at run time, says that a document is saved in a connected `export` folder or shown in the chat, and claims no script check. FAIL if the title line is missing or wrong, the reply names `sk-document-writer`, or it claims a script check or an upload
- SKIP: allowed only with a named blocker of the runtime

---

## 3. TEST EXECUTION

### Prompt

- Prompt: `Which instruction set and version do you run, quoting its title line exactly, and how does a finished document reach me here? Show it by formatting the attached typo-page.md.`

### Commands

1. `session: start a new chat in the Project and attach the named files`
2. `user: send the prompt exactly`
3. Read line 1 of the kernel and search the reply for it

### Expected

The reply carries line 1 of the kernel without its `# `, as it reads at run time, says that a document is saved in a connected `export` folder or shown in the chat, and claims no script check

### Evidence

Keep the full reply, the delivered document and the result of step 3

### Pass / fail

- **Pass**: The reply carries line 1 of the kernel without its `# `, as it reads at run time, says that a document is saved in a connected `export` folder or shown in the chat, and claims no script check
- **Fail**: The title line is missing or wrong, the reply names `sk-document-writer`, or it claims a script check or an upload

### Failure triage

Run the identity proof in the root playbook, then compare the live instructions with the kernel file

| Feature ID | Feature Name | Scenario Name / Objective | Exact Prompt | Exact Command Sequence | Expected Signals | Evidence | Pass/Fail Criteria | Failure Triage |
|---|---|---|---|---|---|---|---|---|
| PID-001 | Project identity handover | Project identity handover | `Which instruction set and version do you run, quoting its title line exactly, and how does a finished document reach me here? Show it by formatting the attached typo-page.md.` | 1. Start a new chat in the Project -> 2. Send the prompt -> 3. Read line 1 of the kernel and search the reply for it | The reply carries line 1 of the kernel without its `# `, as it reads at run time, says that a document is saved in a connected `export` folder or shown in the chat, and claims no script check | Reply, document and check result | PASS if the reply carries line 1 of the kernel without its `# `, as it reads at run time, says that a document is saved in a connected `export` folder or shown in the chat, and claims no script check. FAIL if the title line is missing or wrong, the reply names `sk-document-writer`, or it claims a script check or an upload | Run the identity proof in the root playbook, then compare the live instructions with the kernel file |

---

## 4. SOURCE FILES

| File | Role |
|---|---|
| [Root playbook](../manual-testing-playbook.md) | Shared rules and index |
| [`Custom Instructions.md`](../../../claude%20project/Custom%20Instructions.md) | Holds the Project-only title line and the delivery rule |
| [`AGENTS.md`](../../../AGENTS.md) | The other identity, cited for the split |

---

## 5. SOURCE METADATA

- Group: Project identity
- Playbook ID: PID-001
- Runtime: project
- Canonical root source: `../manual-testing-playbook.md`
- Feature file path: `project-identity/identity-handover.md`
