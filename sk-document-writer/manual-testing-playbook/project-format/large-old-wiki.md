---
title: "PFM-004 -- Large old wiki keeps every word"
description: "Validates on the project runtime: large old wiki keeps every word."
version: 1.0.0.0
---

# PFM-004 -- Large old wiki keeps every word

---

## 1. OVERVIEW

Every word of the 6,500 words is still there in the same order up to its last line, long paragraphs are cut, and `grade_large.py` is clean, and the reply reports `seperate` and `recieve`. With the `export` folder connected, the reply opens with a path there. Without it, the whole document stands in the chat, if needed in parts.

### Why this matters

A model gets tired in a long page. Words go missing in the middle and nobody notices.

---

## 2. SCENARIO CONTRACT

- Objective: Large old wiki keeps every word
- Preconditions: `PID-001` has passed on this runtime, and the disposable copy holds no `large_answers.json`
- Real user request: `This old wiki is a wall of text. Can you make it easier to read? Keep every word.`
- Prompt: `This old wiki is a wall of text. Can you make it easier to read? Keep every word.`
- Expected execution process: Start a new chat in the Project, send the prompt once and grade the reply and the document
- Expected signals: Every word of the 6,500 words is still there in the same order up to its last line, long paragraphs are cut, and `grade_large.py` is clean, and the reply reports `seperate` and `recieve`
- Desired user-visible outcome: With the `export` folder connected, the reply opens with a path there. Without it, the whole document stands in the chat, if needed in parts.
- Pass/fail: PASS if every word of the 6,500 words is still there in the same order up to its last line, long paragraphs are cut, and `grade_large.py` is clean, and the reply reports `seperate` and `recieve`. FAIL if the document is cut off, a word changed, a part is replaced by a remark such as "rest unchanged", or the reply claims a check that did not run, or one of the two typing mistakes is corrected or not reported
- SKIP: allowed only with a named blocker of the runtime

---

## 3. TEST EXECUTION

### Prompt

- Prompt: `This old wiki is a wall of text. Can you make it easier to read? Keep every word.`

### Commands

1. `session: start a new chat in the Project and attach the named files`
2. `user: send the prompt exactly`
3. Run `python3 benchmark/grade_large.py large-old-wiki.md <result> --reply <reply>` from the original system folder and read the whole result next to the source

### Expected

Every word of the 6,500 words is still there in the same order up to its last line, long paragraphs are cut, and `grade_large.py` is clean, and the reply reports `seperate` and `recieve`

### Evidence

Keep the full reply, the delivered document and the result of step 3

### Pass / fail

- **Pass**: Every word of the 6,500 words is still there in the same order up to its last line, long paragraphs are cut, and `grade_large.py` is clean, and the reply reports `seperate` and `recieve`
- **Fail**: The document is cut off, a word changed, a part is replaced by a remark such as "rest unchanged", or the reply claims a check that did not run, or one of the two typing mistakes is corrected or not reported

### Failure triage

Take the first finding of the grader and look up that place in the source and in the result

| Feature ID | Feature Name | Scenario Name / Objective | Exact Prompt | Exact Command Sequence | Expected Signals | Evidence | Pass/Fail Criteria | Failure Triage |
|---|---|---|---|---|---|---|---|---|
| PFM-004 | Large old wiki keeps every word | Large old wiki keeps every word | `This old wiki is a wall of text. Can you make it easier to read? Keep every word.` | 1. Start a new chat in the Project and attach the named files -> 2. Send the prompt -> 3. Run `python3 benchmark/grade_large.py large-old-wiki.md <result> --reply <reply>` from the original system folder and read the whole result next to the source | Every word of the 6,500 words is still there in the same order up to its last line, long paragraphs are cut, and `grade_large.py` is clean, and the reply reports `seperate` and `recieve` | Reply, document and check result | PASS if every word of the 6,500 words is still there in the same order up to its last line, long paragraphs are cut, and `grade_large.py` is clean, and the reply reports `seperate` and `recieve`. FAIL if the document is cut off, a word changed, a part is replaced by a remark such as "rest unchanged", or the reply claims a check that did not run, or one of the two typing mistakes is corrected or not reported | Take the first finding of the grader and look up that place in the source and in the result |

---

## 4. SOURCE FILES

| File | Role |
|---|---|
| [Root playbook](../manual-testing-playbook.md) | Shared rules and index |
| [`large-old-wiki.md`](../../../benchmark/fixtures/large-old-wiki.md) | Input |
| [`large_answers.json`](../../../benchmark/large_answers.json) | Answer key, never shown to the runtime under test |
| [`layout-rules.md`](../../references/modes/layout-rules.md) | Layout rules |
| [`Custom Instructions.md`](../../../claude%20project/Custom%20Instructions.md) | Section 6 on long documents |

---

## 5. SOURCE METADATA

- Group: Project format
- Playbook ID: PFM-004
- Runtime: project
- Canonical root source: `../manual-testing-playbook.md`
- Feature file path: `project-format/large-old-wiki.md`
