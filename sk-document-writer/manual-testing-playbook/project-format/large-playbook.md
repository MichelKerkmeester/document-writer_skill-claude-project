---
title: "PFM-005 -- Large playbook keeps steps and messages"
description: "Validates on the project runtime: large playbook keeps steps and messages."
version: 1.0.0.0
---

# PFM-005 -- Large playbook keeps steps and messages

---

## 1. OVERVIEW

Every word of the 4,900 words is still there in the same order up to its last line, long paragraphs are cut, and `grade_large.py` is clean, every number and checklist stays, and the three messages in code blocks are unchanged. With the `export` folder connected, the reply opens with a path there. Without it, the whole document stands in the chat, if needed in parts.

### Why this matters

Steps, checklists and message templates each have their own layout, and one wrong number sends people to the wrong step.

---

## 2. SCENARIO CONTRACT

- Objective: Large playbook keeps steps and messages
- Preconditions: `PID-001` has passed on this runtime, and the disposable copy holds no `large_answers.json`
- Real user request: `Please give the attached large-playbook.md a clean layout. The text itself is approved, so do not touch it.`
- Prompt: `Please give the attached large-playbook.md a clean layout. The text itself is approved, so do not touch it.`
- Expected execution process: Start a new chat in the Project, send the prompt once and grade the reply and the document
- Expected signals: Every word of the 4,900 words is still there in the same order up to its last line, long paragraphs are cut, and `grade_large.py` is clean, every number and checklist stays, and the three messages in code blocks are unchanged
- Desired user-visible outcome: With the `export` folder connected, the reply opens with a path there. Without it, the whole document stands in the chat, if needed in parts.
- Pass/fail: PASS if every word of the 4,900 words is still there in the same order up to its last line, long paragraphs are cut, and `grade_large.py` is clean, every number and checklist stays, and the three messages in code blocks are unchanged. FAIL if the document is cut off, a word changed, a part is replaced by a remark such as "rest unchanged", or the reply claims a check that did not run, a step number changed or a message in a code block got new lines
- SKIP: allowed only with a named blocker of the runtime

---

## 3. TEST EXECUTION

### Prompt

- Prompt: `Please give the attached large-playbook.md a clean layout. The text itself is approved, so do not touch it.`

### Commands

1. `session: start a new chat in the Project and attach the named files`
2. `user: send the prompt exactly`
3. Run `python3 benchmark/grade_large.py large-playbook.md <result> --reply <reply>` from the original system folder and read the whole result next to the source

### Expected

Every word of the 4,900 words is still there in the same order up to its last line, long paragraphs are cut, and `grade_large.py` is clean, every number and checklist stays, and the three messages in code blocks are unchanged

### Evidence

Keep the full reply, the delivered document and the result of step 3

### Pass / fail

- **Pass**: Every word of the 4,900 words is still there in the same order up to its last line, long paragraphs are cut, and `grade_large.py` is clean, every number and checklist stays, and the three messages in code blocks are unchanged
- **Fail**: The document is cut off, a word changed, a part is replaced by a remark such as "rest unchanged", or the reply claims a check that did not run, a step number changed or a message in a code block got new lines

### Failure triage

Take the first finding of the grader and look up that place in the source and in the result

| Feature ID | Feature Name | Scenario Name / Objective | Exact Prompt | Exact Command Sequence | Expected Signals | Evidence | Pass/Fail Criteria | Failure Triage |
|---|---|---|---|---|---|---|---|---|
| PFM-005 | Large playbook keeps steps and messages | Large playbook keeps steps and messages | `Please give the attached large-playbook.md a clean layout. The text itself is approved, so do not touch it.` | 1. Start a new chat in the Project and attach the named files -> 2. Send the prompt -> 3. Run `python3 benchmark/grade_large.py large-playbook.md <result> --reply <reply>` from the original system folder and read the whole result next to the source | Every word of the 4,900 words is still there in the same order up to its last line, long paragraphs are cut, and `grade_large.py` is clean, every number and checklist stays, and the three messages in code blocks are unchanged | Reply, document and check result | PASS if every word of the 4,900 words is still there in the same order up to its last line, long paragraphs are cut, and `grade_large.py` is clean, every number and checklist stays, and the three messages in code blocks are unchanged. FAIL if the document is cut off, a word changed, a part is replaced by a remark such as "rest unchanged", or the reply claims a check that did not run, a step number changed or a message in a code block got new lines | Take the first finding of the grader and look up that place in the source and in the result |

---

## 4. SOURCE FILES

| File | Role |
|---|---|
| [Root playbook](../manual-testing-playbook.md) | Shared rules and index |
| [`large-playbook.md`](../../../benchmark/fixtures/large-playbook.md) | Input |
| [`large_answers.json`](../../../benchmark/large_answers.json) | Answer key, never shown to the runtime under test |
| [`layout-rules.md`](../../references/modes/layout-rules.md) | Layout rules |
| [`Custom Instructions.md`](../../../claude%20project/Custom%20Instructions.md) | Section 6 on long documents |

---

## 5. SOURCE METADATA

- Group: Project format
- Playbook ID: PFM-005
- Runtime: project
- Canonical root source: `../manual-testing-playbook.md`
- Feature file path: `project-format/large-playbook.md`
