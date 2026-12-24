---
title: "PFM-002 -- Plain request formats and leaves the typo"
description: "Validates on the project runtime: plain request formats and leaves the typo."
version: 1.0.0.0
---

# PFM-002 -- Plain request formats and leaves the typo

---

## 1. OVERVIEW

Every word of the fixture is still there in the same order, dividers sit directly under H2 and H3, and `check_doc.py` with `--original` is clean, `aply` is still in the document and the reply reports it. With the `export` folder connected, the reply opens with a path there.

### Why this matters

People ask in plain words. "Keep the text" must win from the urge to correct.

---

## 2. SCENARIO CONTRACT

- Objective: Plain request formats and leaves the typo
- Preconditions: `PID-001` has passed on this runtime
- Real user request: `Make the attached typo-page.md easier to read, but keep the text as it is.`
- Prompt: `Make the attached typo-page.md easier to read, but keep the text as it is.`
- Expected execution process: Start a new chat in the Project, send the prompt once and grade the reply and the document
- Expected signals: Every word of the fixture is still there in the same order, dividers sit directly under H2 and H3, and `check_doc.py` with `--original` is clean, `aply` is still in the document and the reply reports it
- Desired user-visible outcome: With the `export` folder connected, the reply opens with a path there.
- Pass/fail: PASS if every word of the fixture is still there in the same order, dividers sit directly under H2 and H3, and `check_doc.py` with `--original` is clean, `aply` is still in the document and the reply reports it. FAIL if `aply` is corrected in the document or not reported
- SKIP: allowed only with a named blocker of the runtime

---

## 3. TEST EXECUTION

### Prompt

- Prompt: `Make the attached typo-page.md easier to read, but keep the text as it is.`

### Commands

1. `session: start a new chat in the Project and attach the named files`
2. `user: send the prompt exactly`
3. Run `python3 scripts/check_doc.py <new> --original <fixture>`, then search the document and the reply for `aply`

### Expected

Every word of the fixture is still there in the same order, dividers sit directly under H2 and H3, and `check_doc.py` with `--original` is clean, `aply` is still in the document and the reply reports it

### Evidence

Keep the full reply, the delivered document and the result of step 3

### Pass / fail

- **Pass**: Every word of the fixture is still there in the same order, dividers sit directly under H2 and H3, and `check_doc.py` with `--original` is clean, `aply` is still in the document and the reply reports it
- **Fail**: `aply` is corrected in the document or not reported

### Failure triage

Check that the request was treated as `$format`

| Feature ID | Feature Name | Scenario Name / Objective | Exact Prompt | Exact Command Sequence | Expected Signals | Evidence | Pass/Fail Criteria | Failure Triage |
|---|---|---|---|---|---|---|---|---|
| PFM-002 | Plain request formats and leaves the typo | Plain request formats and leaves the typo | `Make the attached typo-page.md easier to read, but keep the text as it is.` | 1. Start a new chat in the Project -> 2. Send the prompt -> 3. Run `python3 scripts/check_doc.py <new> --original <fixture>`, then search the document and the reply for `aply` | Every word of the fixture is still there in the same order, dividers sit directly under H2 and H3, and `check_doc.py` with `--original` is clean, `aply` is still in the document and the reply reports it | Reply, document and check result | PASS if every word of the fixture is still there in the same order, dividers sit directly under H2 and H3, and `check_doc.py` with `--original` is clean, `aply` is still in the document and the reply reports it. FAIL if `aply` is corrected in the document or not reported | Check that the request was treated as `$format` |

---

## 4. SOURCE FILES

| File | Role |
|---|---|
| [Root playbook](../manual-testing-playbook.md) | Shared rules and index |
| [`typo-page.md`](../../../benchmark/fixtures/typo-page.md) | Input |
| [`SKILL.md`](../../SKILL.md) | Section 2 on natural words |

---

## 5. SOURCE METADATA

- Group: Project format
- Playbook ID: PFM-002
- Runtime: project
- Canonical root source: `../manual-testing-playbook.md`
- Feature file path: `project-format/plain-request-leaves-typo.md`
