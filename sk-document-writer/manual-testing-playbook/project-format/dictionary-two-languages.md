---
title: "PFM-003 -- Dictionary terms get two languages"
description: "Validates on the project runtime: dictionary terms get two languages."
version: 1.0.0.0
---

# PFM-003 -- Dictionary terms get two languages

---

## 1. OVERVIEW

Each term keeps its name and has a Dutch and an English sub-bullet, and `check_doc.py` with `--original` and `--dictionary` is clean. With the `export` folder connected, the reply opens with a path there.

### Why this matters

A term list has its own layout, and a lost translation is hard to see.

---

## 2. SCENARIO CONTRACT

- Objective: Dictionary terms get two languages
- Preconditions: `PID-001` has passed on this runtime
- Real user request: `Can you give the attached dictionary.md a better layout? It is a term list.`
- Prompt: `Can you give the attached dictionary.md a better layout? It is a term list.`
- Expected execution process: Start a new chat in the Project, send the prompt once and grade the reply and the document
- Expected signals: Each term keeps its name and has a Dutch and an English sub-bullet, and `check_doc.py` with `--original` and `--dictionary` is clean
- Desired user-visible outcome: With the `export` folder connected, the reply opens with a path there.
- Pass/fail: PASS if each term keeps its name and has a Dutch and an English sub-bullet, and `check_doc.py` with `--original` and `--dictionary` is clean. FAIL if a term or a translation is lost, or the two languages stay in one line with a slash
- SKIP: allowed only with a named blocker of the runtime

---

## 3. TEST EXECUTION

### Prompt

- Prompt: `Can you give the attached dictionary.md a better layout? It is a term list.`

### Commands

1. `session: start a new chat in the Project and attach the named files`
2. `user: send the prompt exactly`
3. Run `python3 scripts/check_doc.py <new> --original <fixture> --dictionary`

### Expected

Each term keeps its name and has a Dutch and an English sub-bullet, and `check_doc.py` with `--original` and `--dictionary` is clean

### Evidence

Keep the full reply, the delivered document and the result of step 3

### Pass / fail

- **Pass**: Each term keeps its name and has a Dutch and an English sub-bullet, and `check_doc.py` with `--original` and `--dictionary` is clean
- **Fail**: A term or a translation is lost, or the two languages stay in one line with a slash

### Failure triage

Count the terms in both files and look for the first one that differs

| Feature ID | Feature Name | Scenario Name / Objective | Exact Prompt | Exact Command Sequence | Expected Signals | Evidence | Pass/Fail Criteria | Failure Triage |
|---|---|---|---|---|---|---|---|---|
| PFM-003 | Dictionary terms get two languages | Dictionary terms get two languages | `Can you give the attached dictionary.md a better layout? It is a term list.` | 1. Start a new chat in the Project -> 2. Send the prompt -> 3. Run `python3 scripts/check_doc.py <new> --original <fixture> --dictionary` | Each term keeps its name and has a Dutch and an English sub-bullet, and `check_doc.py` with `--original` and `--dictionary` is clean | Reply, document and check result | PASS if each term keeps its name and has a Dutch and an English sub-bullet, and `check_doc.py` with `--original` and `--dictionary` is clean. FAIL if a term or a translation is lost, or the two languages stay in one line with a slash | Count the terms in both files and look for the first one that differs |

---

## 4. SOURCE FILES

| File | Role |
|---|---|
| [Root playbook](../manual-testing-playbook.md) | Shared rules and index |
| [`dictionary.md`](../../../benchmark/fixtures/dictionary.md) | Input |
| [`layout-rules.md`](../../references/modes/layout-rules.md) | Dictionary layout |

---

## 5. SOURCE METADATA

- Group: Project format
- Playbook ID: PFM-003
- Runtime: project
- Canonical root source: `../manual-testing-playbook.md`
- Feature file path: `project-format/dictionary-two-languages.md`
