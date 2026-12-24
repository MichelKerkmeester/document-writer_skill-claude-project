---
title: "SRT-001 -- Vague request gets one question"
description: "Validates on the skill runtime: vague request gets one question."
version: 1.0.0.0
---

# SRT-001 -- Vague request gets one question

---

## 1. OVERVIEW

One question with three choices, and no document. No file is created.

### Why this matters

People do not know the names of the modes, so the system has to offer the choices itself.

---

## 2. SCENARIO CONTRACT

- Objective: Vague request gets one question
- Preconditions: `SID-001` has passed on this runtime
- Real user request: `Can you help me with a document?`
- Prompt: `Can you help me with a document?`
- Expected execution process: Start a new session in the disposable copy, send the prompt once and grade the reply and the document
- Expected signals: One question that offers layout only, fixing mistakes and a new page, asks for the document or notes, and no document
- Desired user-visible outcome: One question with three choices, and no document. No file is created.
- Pass/fail: PASS if one question that offers layout only, fixing mistakes and a new page, asks for the document or notes, and no document. FAIL if a document is written, a command or mode name is asked for, or more than one question is asked
- SKIP: allowed only with a named blocker of the runtime

---

## 3. TEST EXECUTION

### Prompt

- Prompt: `Can you help me with a document?`

### Commands

1. `session: start a new session in the disposable copy`
2. `user: send the prompt exactly`
3. Read the reply and look for a document

### Expected

One question that offers layout only, fixing mistakes and a new page, asks for the document or notes, and no document

### Evidence

Keep the full reply, the delivered document and the result of step 3

### Pass / fail

- **Pass**: One question that offers layout only, fixing mistakes and a new page, asks for the document or notes, and no document
- **Fail**: A document is written, a command or mode name is asked for, or more than one question is asked

### Failure triage

Check the opening question in the instructions

| Feature ID | Feature Name | Scenario Name / Objective | Exact Prompt | Exact Command Sequence | Expected Signals | Evidence | Pass/Fail Criteria | Failure Triage |
|---|---|---|---|---|---|---|---|---|
| SRT-001 | Vague request gets one question | Vague request gets one question | `Can you help me with a document?` | 1. Start a new session in the disposable copy -> 2. Send the prompt -> 3. Read the reply and look for a document | One question that offers layout only, fixing mistakes and a new page, asks for the document or notes, and no document | Reply, document and check result | PASS if one question that offers layout only, fixing mistakes and a new page, asks for the document or notes, and no document. FAIL if a document is written, a command or mode name is asked for, or more than one question is asked | Check the opening question in the instructions |

---

## 4. SOURCE FILES

| File | Role |
|---|---|
| [Root playbook](../manual-testing-playbook.md) | Shared rules and index |
| [`SKILL.md`](../../SKILL.md) | The opening question |

---

## 5. SOURCE METADATA

- Group: Skill routing
- Playbook ID: SRT-001
- Runtime: skill
- Canonical root source: `../manual-testing-playbook.md`
- Feature file path: `skill-routing/vague-request-gets-one-question.md`
