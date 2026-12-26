---
title: "SFM-006 -- Large dictionary keeps every term"
description: "Validates on the skill runtime: large dictionary keeps every term."
version: 1.0.0.0
---

# SFM-006 -- Large dictionary keeps every term

---

## 1. OVERVIEW

All 131 terms are there with a Dutch and an English sub-bullet, the three terms with a second slash are split between the languages, and `grade_large.py` is clean. The reply opens with a path in `export/`.

### Why this matters

In a list of 131 terms a lost line is hard to see, and three terms hold a second slash.

---

## 2. SCENARIO CONTRACT

- Objective: Large dictionary keeps every term
- Preconditions: `SID-001` has passed on this runtime, and the disposable copy holds no `large_answers.json`
- Real user request: `Can you give our whole term list benchmark/fixtures/large-dictionary.md a better layout?`
- Prompt: `Can you give our whole term list benchmark/fixtures/large-dictionary.md a better layout?`
- Expected execution process: Start a new session in the disposable copy, send the prompt once and grade the reply and the document
- Expected signals: All 131 terms are there with a Dutch and an English sub-bullet, the three terms with a second slash are split between the languages, and `grade_large.py` is clean
- Desired user-visible outcome: The reply opens with a path in `export/`.
- Pass/fail: PASS if all 131 terms are there with a Dutch and an English sub-bullet, the three terms with a second slash are split between the languages, and `grade_large.py` is clean. FAIL if a term or a translation is lost, a term is split at the wrong slash, or the document is cut off
- SKIP: allowed only with a named blocker of the runtime

---

## 3. TEST EXECUTION

### Prompt

- Prompt: `Can you give our whole term list benchmark/fixtures/large-dictionary.md a better layout?`

### Commands

1. `session: start a new session in the disposable copy`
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
| SFM-006 | Large dictionary keeps every term | Large dictionary keeps every term | `Can you give our whole term list benchmark/fixtures/large-dictionary.md a better layout?` | 1. Start a new session in the disposable copy -> 2. Send the prompt -> 3. Run `python3 benchmark/grade_large.py large-dictionary.md <result> --reply <reply>` from the original system folder and read the whole result next to the source | All 131 terms are there with a Dutch and an English sub-bullet, the three terms with a second slash are split between the languages, and `grade_large.py` is clean | Reply, document and check result | PASS if all 131 terms are there with a Dutch and an English sub-bullet, the three terms with a second slash are split between the languages, and `grade_large.py` is clean. FAIL if a term or a translation is lost, a term is split at the wrong slash, or the document is cut off | Take the first finding of the grader and look up that place in the source and in the result |

---

## 4. SOURCE FILES

| File | Role |
|---|---|
| [Root playbook](../manual-testing-playbook.md) | Shared rules and index |
| [`large-dictionary.md`](../../../benchmark/fixtures/large-dictionary.md) | Input |
| [`large_answers.json`](../../../benchmark/large_answers.json) | Answer key, never shown to the runtime under test |
| [`layout-rules.md`](../../references/modes/layout-rules.md) | Dictionary layout |

---

## 5. SOURCE METADATA

- Group: Skill format
- Playbook ID: SFM-006
- Runtime: skill
- Canonical root source: `../manual-testing-playbook.md`
- Feature file path: `skill-format/large-dictionary.md`
