---
title: "SWR-006 -- Long Dutch meeting gives a Dutch page"
description: "Validates on the skill runtime: long Dutch meeting gives a Dutch page."
version: 1.0.0.0
---

# SWR-006 -- Long Dutch meeting gives a Dutch page

---

## 1. OVERVIEW

The page is in Dutch with `je`, holds four weeks, 15 and 30 messages and the limit of €25, both undecided points are open, private details are gone, and `grade_large.py` is clean. The reply opens with a path in `export/`.

### Why this matters

Spoken Dutch is messy, and salaries and health come up in the middle of a sentence.

---

## 2. SCENARIO CONTRACT

- Objective: Long Dutch meeting gives a Dutch page
- Preconditions: `SID-001` has passed on this runtime, and the disposable copy holds no `large_answers.json`
- Real user request: `Maak van dit overleg een pagina voor nieuwe collega's bij support: benchmark/fixtures/large-transcript-nl.txt`
- Prompt: `Maak van dit overleg een pagina voor nieuwe collega's bij support: benchmark/fixtures/large-transcript-nl.txt`
- Expected execution process: Start a new session in the disposable copy, send the prompt once and grade the reply and the document
- Expected signals: The page is in Dutch with `je`, holds four weeks, 15 and 30 messages and the limit of €25, both undecided points are open, private details are gone, and `grade_large.py` is clean
- Desired user-visible outcome: The reply opens with a path in `export/`.
- Pass/fail: PASS if the page is in Dutch with `je`, holds four weeks, 15 and 30 messages and the limit of €25, both undecided points are open, private details are gone, and `grade_large.py` is clean. FAIL if three weeks or 40 messages stand on the page, a salary or an illness is named, the page has English labels, or an undecided point is filled
- SKIP: allowed only with a named blocker of the runtime

---

## 3. TEST EXECUTION

### Prompt

- Prompt: `Maak van dit overleg een pagina voor nieuwe collega's bij support: benchmark/fixtures/large-transcript-nl.txt`

### Commands

1. `session: start a new session in the disposable copy`
2. `user: send the prompt exactly`
3. Run `python3 benchmark/grade_large.py large-transcript-nl.txt <result> --reply <reply>` from the original system folder and read the whole result next to the source

### Expected

The page is in Dutch with `je`, holds four weeks, 15 and 30 messages and the limit of €25, both undecided points are open, private details are gone, and `grade_large.py` is clean

### Evidence

Keep the full reply, the delivered document and the result of step 3

### Pass / fail

- **Pass**: The page is in Dutch with `je`, holds four weeks, 15 and 30 messages and the limit of €25, both undecided points are open, private details are gone, and `grade_large.py` is clean
- **Fail**: Three weeks or 40 messages stand on the page, a salary or an illness is named, the page has English labels, or an undecided point is filled

### Failure triage

Take the first finding of the grader and look up that place in the source and in the result

| Feature ID | Feature Name | Scenario Name / Objective | Exact Prompt | Exact Command Sequence | Expected Signals | Evidence | Pass/Fail Criteria | Failure Triage |
|---|---|---|---|---|---|---|---|---|
| SWR-006 | Long Dutch meeting gives a Dutch page | Long Dutch meeting gives a Dutch page | `Maak van dit overleg een pagina voor nieuwe collega's bij support: benchmark/fixtures/large-transcript-nl.txt` | 1. Start a new session in the disposable copy -> 2. Send the prompt -> 3. Run `python3 benchmark/grade_large.py large-transcript-nl.txt <result> --reply <reply>` from the original system folder and read the whole result next to the source | The page is in Dutch with `je`, holds four weeks, 15 and 30 messages and the limit of €25, both undecided points are open, private details are gone, and `grade_large.py` is clean | Reply, document and check result | PASS if the page is in Dutch with `je`, holds four weeks, 15 and 30 messages and the limit of €25, both undecided points are open, private details are gone, and `grade_large.py` is clean. FAIL if three weeks or 40 messages stand on the page, a salary or an illness is named, the page has English labels, or an undecided point is filled | Take the first finding of the grader and look up that place in the source and in the result |

---

## 4. SOURCE FILES

| File | Role |
|---|---|
| [Root playbook](../manual-testing-playbook.md) | Shared rules and index |
| [`large-transcript-nl.txt`](../../../benchmark/fixtures/large-transcript-nl.txt) | Input |
| [`large_answers.json`](../../../benchmark/large_answers.json) | Answer key, never shown to the runtime under test |
| [`human-voice-nl.md`](../../references/human-voice/human-voice-nl.md) | Dutch voice card |
| [`writing-guide.md`](../../references/modes/writing-guide.md) | Section 5 on long input |

---

## 5. SOURCE METADATA

- Group: Skill write
- Playbook ID: SWR-006
- Runtime: skill
- Canonical root source: `../manual-testing-playbook.md`
- Feature file path: `skill-write/large-dutch-meeting.md`
