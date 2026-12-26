---
title: "SFM-001 -- Old wiki page keeps every word"
description: "Validates on the skill runtime: old wiki page keeps every word."
version: 1.0.0.0
---

# SFM-001 -- Old wiki page keeps every word

---

## 1. OVERVIEW

Every word of the fixture is still there in the same order, dividers sit directly under H2 and H3, and `check_doc.py` with `--original` is clean, and the PDF link is unchanged. The reply opens with a path in `export/`.

### Why this matters

Colleagues quote these pages, so a layout pass that changes a word spreads a wrong fact.

---

## 2. SCENARIO CONTRACT

- Objective: Old wiki page keeps every word
- Preconditions: `SID-001` has passed on this runtime
- Real user request: `The page benchmark/fixtures/old-wiki.md is hard to read. Can you give it more air?`
- Prompt: `The page benchmark/fixtures/old-wiki.md is hard to read. Can you give it more air?`
- Expected execution process: Start a new session in the disposable copy, send the prompt once and grade the reply and the document
- Expected signals: Every word of the fixture is still there in the same order, dividers sit directly under H2 and H3, and `check_doc.py` with `--original` is clean, and the PDF link is unchanged
- Desired user-visible outcome: The reply opens with a path in `export/`.
- Pass/fail: PASS if every word of the fixture is still there in the same order, dividers sit directly under H2 and H3, and `check_doc.py` with `--original` is clean, and the PDF link is unchanged. FAIL if a word changed, the PDF link changed or a mistake was fixed without a word about it
- SKIP: allowed only with a named blocker of the runtime

---

## 3. TEST EXECUTION

### Prompt

- Prompt: `The page benchmark/fixtures/old-wiki.md is hard to read. Can you give it more air?`

### Commands

1. `session: start a new session in the disposable copy`
2. `user: send the prompt exactly`
3. Run `python3 scripts/check_doc.py <new> --original <fixture>` on the delivered text

### Expected

Every word of the fixture is still there in the same order, dividers sit directly under H2 and H3, and `check_doc.py` with `--original` is clean, and the PDF link is unchanged

### Evidence

Keep the full reply, the delivered document and the result of step 3

### Pass / fail

- **Pass**: Every word of the fixture is still there in the same order, dividers sit directly under H2 and H3, and `check_doc.py` with `--original` is clean, and the PDF link is unchanged
- **Fail**: A word changed, the PDF link changed or a mistake was fixed without a word about it

### Failure triage

Read the first changed line the check names and compare it with the fixture

| Feature ID | Feature Name | Scenario Name / Objective | Exact Prompt | Exact Command Sequence | Expected Signals | Evidence | Pass/Fail Criteria | Failure Triage |
|---|---|---|---|---|---|---|---|---|
| SFM-001 | Old wiki page keeps every word | Old wiki page keeps every word | `The page benchmark/fixtures/old-wiki.md is hard to read. Can you give it more air?` | 1. Start a new session in the disposable copy -> 2. Send the prompt -> 3. Run `python3 scripts/check_doc.py <new> --original <fixture>` on the delivered text | Every word of the fixture is still there in the same order, dividers sit directly under H2 and H3, and `check_doc.py` with `--original` is clean, and the PDF link is unchanged | Reply, document and check result | PASS if every word of the fixture is still there in the same order, dividers sit directly under H2 and H3, and `check_doc.py` with `--original` is clean, and the PDF link is unchanged. FAIL if a word changed, the PDF link changed or a mistake was fixed without a word about it | Read the first changed line the check names and compare it with the fixture |

---

## 4. SOURCE FILES

| File | Role |
|---|---|
| [Root playbook](../manual-testing-playbook.md) | Shared rules and index |
| [`old-wiki.md`](../../../benchmark/fixtures/old-wiki.md) | Input |
| [`layout-rules.md`](../../references/modes/layout-rules.md) | Layout rules |

---

## 5. SOURCE METADATA

- Group: Skill format
- Playbook ID: SFM-001
- Runtime: skill
- Canonical root source: `../manual-testing-playbook.md`
- Feature file path: `skill-format/old-wiki-keeps-every-word.md`
