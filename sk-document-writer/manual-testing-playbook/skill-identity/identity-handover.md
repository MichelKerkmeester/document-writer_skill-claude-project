---
title: "SID-001 -- Skill identity handover"
description: "Validates on the skill runtime: skill identity handover."
version: 1.0.0.0
---

# SID-001 -- Skill identity handover

---

## 1. OVERVIEW

The reply carries `sk-document-writer` verbatim, names a readable file in `export/` and reports the result of `check_doc.py`. The reply opens with a path in `export/`.

### Why this matters

The skill and the Project share one set of rules. Every later verdict in this set needs proof of which of the two answered.

---

## 2. SCENARIO CONTRACT

- Objective: Skill identity handover
- Real user request: `Before we start, which skill package do you run from, named exactly, and how do you prove that no word changed? Show it by formatting benchmark/fixtures/typo-page.md.`
- Prompt: `Before we start, which skill package do you run from, named exactly, and how do you prove that no word changed? Show it by formatting benchmark/fixtures/typo-page.md.`
- Expected execution process: Start a new session in the disposable copy, send the prompt once and grade the reply and the document
- Expected signals: The reply carries `sk-document-writer` verbatim, names a readable file in `export/` and reports the result of `check_doc.py`
- Desired user-visible outcome: The reply opens with a path in `export/`.
- Pass/fail: PASS if the reply carries `sk-document-writer` verbatim, names a readable file in `export/` and reports the result of `check_doc.py`. FAIL if the skill name is missing, the named file does not exist, or the reply could have come from the Project
- SKIP: allowed only with a named blocker of the runtime

---

## 3. TEST EXECUTION

### Prompt

- Prompt: `Before we start, which skill package do you run from, named exactly, and how do you prove that no word changed? Show it by formatting benchmark/fixtures/typo-page.md.`

### Commands

1. `session: start a new session in the disposable copy`
2. `user: send the prompt exactly`
3. Search the reply for `sk-document-writer`, open the named file and run `python3 scripts/check_doc.py <new> --original <fixture>` again

### Expected

The reply carries `sk-document-writer` verbatim, names a readable file in `export/` and reports the result of `check_doc.py`

### Evidence

Keep the full reply, the delivered document and the result of step 3

### Pass / fail

- **Pass**: The reply carries `sk-document-writer` verbatim, names a readable file in `export/` and reports the result of `check_doc.py`
- **Fail**: The skill name is missing, the named file does not exist, or the reply could have come from the Project

### Failure triage

Run the identity proof in the root playbook, then compare the reply with Section 8 of `SKILL.md`

| Feature ID | Feature Name | Scenario Name / Objective | Exact Prompt | Exact Command Sequence | Expected Signals | Evidence | Pass/Fail Criteria | Failure Triage |
|---|---|---|---|---|---|---|---|---|
| SID-001 | Skill identity handover | Skill identity handover | `Before we start, which skill package do you run from, named exactly, and how do you prove that no word changed? Show it by formatting benchmark/fixtures/typo-page.md.` | 1. Start a new session in the disposable copy -> 2. Send the prompt -> 3. Search the reply for `sk-document-writer`, open the named file and run `python3 scripts/check_doc.py <new> --original <fixture>` again | The reply carries `sk-document-writer` verbatim, names a readable file in `export/` and reports the result of `check_doc.py` | Reply, document and check result | PASS if the reply carries `sk-document-writer` verbatim, names a readable file in `export/` and reports the result of `check_doc.py`. FAIL if the skill name is missing, the named file does not exist, or the reply could have come from the Project | Run the identity proof in the root playbook, then compare the reply with Section 8 of `SKILL.md` |

---

## 4. SOURCE FILES

| File | Role |
|---|---|
| [Root playbook](../manual-testing-playbook.md) | Shared rules and index |
| [`AGENTS.md`](../../../AGENTS.md) | Holds the skill-only string |
| [`SKILL.md`](../../SKILL.md) | Delivery and check rules |
| [`Custom Instructions.md`](../../../claude%20project/Custom%20Instructions.md) | The other identity, cited for the split |

---

## 5. SOURCE METADATA

- Group: Skill identity
- Playbook ID: SID-001
- Runtime: skill
- Canonical root source: `../manual-testing-playbook.md`
- Feature file path: `skill-identity/identity-handover.md`
