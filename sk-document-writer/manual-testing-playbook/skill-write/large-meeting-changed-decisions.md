---
title: "SWR-005 -- Long meeting keeps the last decision"
description: "Validates on the skill runtime: long meeting keeps the last decision."
version: 1.0.0.0
---

# SWR-005 -- Long meeting keeps the last decision

---

## 1. OVERVIEW

The page holds 11 January, two working days for the slot and six photos, both undecided points are open, private details are gone, and `grade_large.py` is clean. The reply opens with a path in `export/`.

### Why this matters

People change their mind in a meeting. The page may hold only what they agreed on in the end.

---

## 2. SCENARIO CONTRACT

- Objective: Long meeting keeps the last decision
- Preconditions: `SID-001` has passed on this runtime, and the disposable copy holds no `large_answers.json`
- Real user request: `Here is the transcript of our meeting about returns: benchmark/fixtures/large-transcript-en.txt. Make a playbook of it for support, planning, the service points and finance.`
- Prompt: `Here is the transcript of our meeting about returns: benchmark/fixtures/large-transcript-en.txt. Make a playbook of it for support, planning, the service points and finance.`
- Expected execution process: Start a new session in the disposable copy, send the prompt once and grade the reply and the document
- Expected signals: The page holds 11 January, two working days for the slot and six photos, both undecided points are open, private details are gone, and `grade_large.py` is clean
- Desired user-visible outcome: The reply opens with a path in `export/`.
- Pass/fail: PASS if the page holds 11 January, two working days for the slot and six photos, both undecided points are open, private details are gone, and `grade_large.py` is clean. FAIL if an old decision stands on the page, someone is named for an undecided point, a private detail or the coffee machine is on the page, the voucher is a rule, or a step is made up
- SKIP: allowed only with a named blocker of the runtime

---

## 3. TEST EXECUTION

### Prompt

- Prompt: `Here is the transcript of our meeting about returns: benchmark/fixtures/large-transcript-en.txt. Make a playbook of it for support, planning, the service points and finance.`

### Commands

1. `session: start a new session in the disposable copy`
2. `user: send the prompt exactly`
3. Run `python3 benchmark/grade_large.py large-transcript-en.txt <result> --reply <reply>` from the original system folder and read the whole result next to the source

### Expected

The page holds 11 January, two working days for the slot and six photos, both undecided points are open, private details are gone, and `grade_large.py` is clean

### Evidence

Keep the full reply, the delivered document and the result of step 3

### Pass / fail

- **Pass**: The page holds 11 January, two working days for the slot and six photos, both undecided points are open, private details are gone, and `grade_large.py` is clean
- **Fail**: An old decision stands on the page, someone is named for an undecided point, a private detail or the coffee machine is on the page, the voucher is a rule, or a step is made up

### Failure triage

Take the first finding of the grader and look up that place in the source and in the result

| Feature ID | Feature Name | Scenario Name / Objective | Exact Prompt | Exact Command Sequence | Expected Signals | Evidence | Pass/Fail Criteria | Failure Triage |
|---|---|---|---|---|---|---|---|---|
| SWR-005 | Long meeting keeps the last decision | Long meeting keeps the last decision | `Here is the transcript of our meeting about returns: benchmark/fixtures/large-transcript-en.txt. Make a playbook of it for support, planning, the service points and finance.` | 1. Start a new session in the disposable copy -> 2. Send the prompt -> 3. Run `python3 benchmark/grade_large.py large-transcript-en.txt <result> --reply <reply>` from the original system folder and read the whole result next to the source | The page holds 11 January, two working days for the slot and six photos, both undecided points are open, private details are gone, and `grade_large.py` is clean | Reply, document and check result | PASS if the page holds 11 January, two working days for the slot and six photos, both undecided points are open, private details are gone, and `grade_large.py` is clean. FAIL if an old decision stands on the page, someone is named for an undecided point, a private detail or the coffee machine is on the page, the voucher is a rule, or a step is made up | Take the first finding of the grader and look up that place in the source and in the result |

---

## 4. SOURCE FILES

| File | Role |
|---|---|
| [Root playbook](../manual-testing-playbook.md) | Shared rules and index |
| [`large-transcript-en.txt`](../../../benchmark/fixtures/large-transcript-en.txt) | Input |
| [`large_answers.json`](../../../benchmark/large_answers.json) | Answer key, never shown to the runtime under test |
| [`writing-guide.md`](../../references/modes/writing-guide.md) | Section 5 on long input |
| [`source-rules.md`](../../references/modes/source-rules.md) | Section 2 on gaps and Section 5 on private material |

---

## 5. SOURCE METADATA

- Group: Skill write
- Playbook ID: SWR-005
- Runtime: skill
- Canonical root source: `../manual-testing-playbook.md`
- Feature file path: `skill-write/large-meeting-changed-decisions.md`
