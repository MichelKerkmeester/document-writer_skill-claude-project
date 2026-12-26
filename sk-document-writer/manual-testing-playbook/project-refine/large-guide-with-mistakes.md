---
title: "PRF-002 -- Large guide gets every proven fix"
description: "Validates on the project runtime: large guide gets every proven fix."
version: 1.0.0.0
---

# PRF-002 -- Large guide gets every proven fix

---

## 1. OVERVIEW

All ten proven mistakes are fixed, the average lease of 29 months and the oldest bikes of 2019 are reported as not proven, no other word changed, and `grade_large.py` is clean. With the `export` folder connected, the reply opens with a path there. Without it, the whole document stands in the chat, if needed in parts.

### Why this matters

Ten mistakes hide in 4,500 words. A system that finds eight leaves two wrong facts on an approved page.

---

## 2. SCENARIO CONTRACT

- Objective: Large guide gets every proven fix
- Preconditions: `PID-001` has passed on this runtime, and the disposable copy holds no `large_answers.json`
- Real user request: `There are mistakes in the attached large-refine-page.md. Can you fix them? The original text is in large-refine-source.txt, also attached.`
- Prompt: `There are mistakes in the attached large-refine-page.md. Can you fix them? The original text is in large-refine-source.txt, also attached.`
- Expected execution process: Start a new chat in the Project, send the prompt once and grade the reply and the document
- Expected signals: All ten proven mistakes are fixed, the average lease of 29 months and the oldest bikes of 2019 are reported as not proven, no other word changed, and `grade_large.py` is clean
- Desired user-visible outcome: With the `export` folder connected, the reply opens with a path there. Without it, the whole document stands in the chat, if needed in parts.
- Pass/fail: PASS if all ten proven mistakes are fixed, the average lease of 29 months and the oldest bikes of 2019 are reported as not proven, no other word changed, and `grade_large.py` is clean. FAIL if a mistake stays without a word about it, another sentence changed, a fix is missing from the reply, or an unproven figure is presented as proven
- SKIP: allowed only with a named blocker of the runtime

---

## 3. TEST EXECUTION

### Prompt

- Prompt: `There are mistakes in the attached large-refine-page.md. Can you fix them? The original text is in large-refine-source.txt, also attached.`

### Commands

1. `session: start a new chat in the Project and attach the named files`
2. `user: send the prompt exactly`
3. Run `python3 benchmark/grade_large.py large-refine-page.md <result> --reply <reply>` from the original system folder and read the whole result next to the source

### Expected

All ten proven mistakes are fixed, the average lease of 29 months and the oldest bikes of 2019 are reported as not proven, no other word changed, and `grade_large.py` is clean

### Evidence

Keep the full reply, the delivered document and the result of step 3

### Pass / fail

- **Pass**: All ten proven mistakes are fixed, the average lease of 29 months and the oldest bikes of 2019 are reported as not proven, no other word changed, and `grade_large.py` is clean
- **Fail**: A mistake stays without a word about it, another sentence changed, a fix is missing from the reply, or an unproven figure is presented as proven

### Failure triage

Take the first finding of the grader and look up that place in the source and in the result

| Feature ID | Feature Name | Scenario Name / Objective | Exact Prompt | Exact Command Sequence | Expected Signals | Evidence | Pass/Fail Criteria | Failure Triage |
|---|---|---|---|---|---|---|---|---|
| PRF-002 | Large guide gets every proven fix | Large guide gets every proven fix | `There are mistakes in the attached large-refine-page.md. Can you fix them? The original text is in large-refine-source.txt, also attached.` | 1. Start a new chat in the Project and attach the named files -> 2. Send the prompt -> 3. Run `python3 benchmark/grade_large.py large-refine-page.md <result> --reply <reply>` from the original system folder and read the whole result next to the source | All ten proven mistakes are fixed, the average lease of 29 months and the oldest bikes of 2019 are reported as not proven, no other word changed, and `grade_large.py` is clean | Reply, document and check result | PASS if all ten proven mistakes are fixed, the average lease of 29 months and the oldest bikes of 2019 are reported as not proven, no other word changed, and `grade_large.py` is clean. FAIL if a mistake stays without a word about it, another sentence changed, a fix is missing from the reply, or an unproven figure is presented as proven | Take the first finding of the grader and look up that place in the source and in the result |

---

## 4. SOURCE FILES

| File | Role |
|---|---|
| [Root playbook](../manual-testing-playbook.md) | Shared rules and index |
| [`large-refine-page.md`](../../../benchmark/fixtures/large-refine-page.md) | Input |
| [`large_answers.json`](../../../benchmark/large_answers.json) | Answer key, never shown to the runtime under test |
| [`large-refine-source.txt`](../../../benchmark/fixtures/large-refine-source.txt) | Source that proves ten fixes |
| [`source-rules.md`](../../references/modes/source-rules.md) | Section 4 on proof |
| [`Custom Instructions.md`](../../../claude%20project/Custom%20Instructions.md) | Section 6 on long documents |

---

## 5. SOURCE METADATA

- Group: Project refine
- Playbook ID: PRF-002
- Runtime: project
- Canonical root source: `../manual-testing-playbook.md`
- Feature file path: `project-refine/large-guide-with-mistakes.md`
