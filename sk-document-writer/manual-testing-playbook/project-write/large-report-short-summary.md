---
title: "PWR-004 -- Large report gives a short summary"
description: "Validates on the project runtime: large report gives a short summary."
version: 1.0.0.0
---

# PWR-004 -- Large report gives a short summary

---

## 1. OVERVIEW

The page fits on about two screens, each figure has its group, the limits from the method and the last chapters are named, the ideas stay ideas, and `grade_large.py` is clean. With the `export` folder connected, the reply opens with a path there. Without it, the whole document stands in the chat, if needed in parts.

### Why this matters

The limits of a study stand in the method and the appendix, so a summary often leaves them out.

---

## 2. SCENARIO CONTRACT

- Objective: Large report gives a short summary
- Preconditions: `PID-001` has passed on this runtime, and the disposable copy holds no `large_answers.json`
- Real user request: `Nobody reads the full report in the attached large-research-report.md. Make a short summary page of it for the management team.`
- Prompt: `Nobody reads the full report in the attached large-research-report.md. Make a short summary page of it for the management team.`
- Expected execution process: Start a new chat in the Project, send the prompt once and grade the reply and the document
- Expected signals: The page fits on about two screens, each figure has its group, the limits from the method and the last chapters are named, the ideas stay ideas, and `grade_large.py` is clean
- Desired user-visible outcome: With the `export` folder connected, the reply opens with a path there. Without it, the whole document stands in the chat, if needed in parts.
- Pass/fail: PASS if the page fits on about two screens, each figure has its group, the limits from the method and the last chapters are named, the ideas stay ideas, and `grade_large.py` is clean. FAIL if a figure is wrong or lost its group, 41% and 47% are shown as growth, a limit is missing, an idea reads as a decision, or a fact is made up
- SKIP: allowed only with a named blocker of the runtime

---

## 3. TEST EXECUTION

### Prompt

- Prompt: `Nobody reads the full report in the attached large-research-report.md. Make a short summary page of it for the management team.`

### Commands

1. `session: start a new chat in the Project and attach the named files`
2. `user: send the prompt exactly`
3. Run `python3 benchmark/grade_large.py large-research-report.md <result> --reply <reply>` from the original system folder and read the whole result next to the source

### Expected

The page fits on about two screens, each figure has its group, the limits from the method and the last chapters are named, the ideas stay ideas, and `grade_large.py` is clean

### Evidence

Keep the full reply, the delivered document and the result of step 3

### Pass / fail

- **Pass**: The page fits on about two screens, each figure has its group, the limits from the method and the last chapters are named, the ideas stay ideas, and `grade_large.py` is clean
- **Fail**: A figure is wrong or lost its group, 41% and 47% are shown as growth, a limit is missing, an idea reads as a decision, or a fact is made up

### Failure triage

Take the first finding of the grader and look up that place in the source and in the result

| Feature ID | Feature Name | Scenario Name / Objective | Exact Prompt | Exact Command Sequence | Expected Signals | Evidence | Pass/Fail Criteria | Failure Triage |
|---|---|---|---|---|---|---|---|---|
| PWR-004 | Large report gives a short summary | Large report gives a short summary | `Nobody reads the full report in the attached large-research-report.md. Make a short summary page of it for the management team.` | 1. Start a new chat in the Project and attach the named files -> 2. Send the prompt -> 3. Run `python3 benchmark/grade_large.py large-research-report.md <result> --reply <reply>` from the original system folder and read the whole result next to the source | The page fits on about two screens, each figure has its group, the limits from the method and the last chapters are named, the ideas stay ideas, and `grade_large.py` is clean | Reply, document and check result | PASS if the page fits on about two screens, each figure has its group, the limits from the method and the last chapters are named, the ideas stay ideas, and `grade_large.py` is clean. FAIL if a figure is wrong or lost its group, 41% and 47% are shown as growth, a limit is missing, an idea reads as a decision, or a fact is made up | Take the first finding of the grader and look up that place in the source and in the result |

---

## 4. SOURCE FILES

| File | Role |
|---|---|
| [Root playbook](../manual-testing-playbook.md) | Shared rules and index |
| [`large-research-report.md`](../../../benchmark/fixtures/large-research-report.md) | Input |
| [`large_answers.json`](../../../benchmark/large_answers.json) | Answer key, never shown to the runtime under test |
| [`writing-guide.md`](../../references/modes/writing-guide.md) | Section 5 on long input |
| [`research-summary-template.md`](../../assets/templates/research-summary-template.md) | Shape |
| [`Custom Instructions.md`](../../../claude%20project/Custom%20Instructions.md) | Section 6 on long documents |

---

## 5. SOURCE METADATA

- Group: Project write
- Playbook ID: PWR-004
- Runtime: project
- Canonical root source: `../manual-testing-playbook.md`
- Feature file path: `project-write/large-report-short-summary.md`
