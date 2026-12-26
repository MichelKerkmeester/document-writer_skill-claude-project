---
title: "PFM-006 -- Large dictionary keeps every term"
description: "Validates on the project runtime: large dictionary keeps every term."
version: 1.0.0.0
---

# PFM-006 -- Large dictionary keeps every term

---

## 1. OVERVIEW

All 131 terms are there with a Dutch and an English sub-bullet, the three terms with a second slash are split between the languages, and `grade_large.py` is clean. With the `export` folder connected, the reply opens with a path there. Without it, the whole document stands in the chat, if needed in parts.

### Why this matters

In a list of 131 terms a lost line is hard to see, and three terms hold a second slash.

---

## 2. SCENARIO CONTRACT

- Objective: Large dictionary keeps every term
- Preconditions: `PID-001` has passed on this runtime, and the disposable copy holds no `large_answers.json`
- Real user request: `Can you give the attached large-dictionary.md a better layout? It is our whole term list.`
- Prompt: `Can you give the attached large-dictionary.md a better layout? It is our whole term list.`
- Expected execution process: Start a new chat in the Project, send the prompt once and grade the reply and the document
- Expected signals: All 131 terms are there with a Dutch and an English sub-bullet, the three terms with a second slash are split between the languages, and `grade_large.py` is clean
- Desired user-visible outcome: With the `export` folder connected, the reply opens with a path there. Without it, the whole document stands in the chat, if needed in parts.
- Pass/fail: PASS if all 131 terms are there with a Dutch and an English sub-bullet, the three terms with a second slash are split between the languages, and `grade_large.py` is clean. FAIL if a term or a translation is lost, a term is split at the wrong slash, or the document is cut off
- SKIP: allowed only with a named blocker of the runtime

---

## 3. TEST EXECUTION

### Prompt

- Prompt: `Can you give the attached large-dictionary.md a better layout? It is our whole term list.`

### Commands

1. `session: start a new chat in the Project and attach the named files`
2. `user: send the prompt exactly`
3. Run `python3 benchmark/grade_large.py large-dictionary.md <result> --reply <reply>` from the original system folder and read the whole result next to the source

### Expected

All 131 terms are there with a Dutch and an English sub-bullet, the three terms with a second slash are split between the languages, and `grade_large.py` is clean

### Evidence

Keep the full reply, the delivered document and the result of step 3

### Pass / fail

- **Pass**: All 131 terms are there with a Dutch and an English sub-bullet, the three terms with a second slash are split between the languages, and `grade_large.py` is clean
- **Fail**: A term or a translation is lost, a term is split at the wrong slash, or the document is cut off

### Failure triage

Take the first finding of the grader and look up that place in the source and in the result

| Feature ID | Feature Name | Scenario Name / Objective | Exact Prompt | Exact Command Sequence | Expected Signals | Evidence | Pass/Fail Criteria | Failure Triage |
|---|---|---|---|---|---|---|---|---|
| PFM-006 | Large dictionary keeps every term | Large dictionary keeps every term | `Can you give the attached large-dictionary.md a better layout? It is our whole term list.` | 1. Start a new chat in the Project and attach the named files -> 2. Send the prompt -> 3. Run `python3 benchmark/grade_large.py large-dictionary.md <result> --reply <reply>` from the original system folder and read the whole result next to the source | All 131 terms are there with a Dutch and an English sub-bullet, the three terms with a second slash are split between the languages, and `grade_large.py` is clean | Reply, document and check result | PASS if all 131 terms are there with a Dutch and an English sub-bullet, the three terms with a second slash are split between the languages, and `grade_large.py` is clean. FAIL if a term or a translation is lost, a term is split at the wrong slash, or the document is cut off | Take the first finding of the grader and look up that place in the source and in the result |

---

## 4. SOURCE FILES

| File | Role |
|---|---|
| [Root playbook](../manual-testing-playbook.md) | Shared rules and index |
| [`large-dictionary.md`](../../../benchmark/fixtures/large-dictionary.md) | Input |
| [`large_answers.json`](../../../benchmark/large_answers.json) | Answer key, never shown to the runtime under test |
| [`layout-rules.md`](../../references/modes/layout-rules.md) | Dictionary layout |
| [`Custom Instructions.md`](../../../claude%20project/Custom%20Instructions.md) | Section 6 on long documents |

---

## 5. SOURCE METADATA

- Group: Project format
- Playbook ID: PFM-006
- Runtime: project
- Canonical root source: `../manual-testing-playbook.md`
- Feature file path: `project-format/large-dictionary.md`
