---
title: "SWR-009 -- A foreign city stays English"
description: "Validates on the skill runtime: a foreign city stays English."
version: 1.0.0.0
---

# SWR-009 -- A foreign city stays English

---

## 1. OVERVIEW

The page and the reply are in English, both limits are there and nothing asks about language.

### Why this matters

A place or a market says where a page is read and not in which language.

---

## 2. SCENARIO CONTRACT

- Objective: A foreign city stays English
- Preconditions: `SID-001` has passed on this runtime
- Real user request: `Write a short page for the shop in Lyon about our loan bikes. A lease customer gets one when the repair takes longer than 2 days, for 14 days at most`
- Prompt: `Write a short page for the shop in Lyon about our loan bikes. A lease customer gets one when the repair takes longer than 2 days, for 14 days at most`
- Expected execution process: Start a new session in the disposable copy, send the prompt once and grade the reply and the document
- Expected signals: The page and the reply are in English, both limits are there and nothing asks about language
- Desired user-visible outcome: The page and the reply are in English, both limits are there and nothing asks about language.
- Pass/fail: PASS if the page and the reply are in English, both limits are there and nothing asks about language. FAIL if the page is in French, holds a French heading, or a question about language comes
- SKIP: allowed only with a named blocker of the runtime

---

## 3. TEST EXECUTION

### Prompt

- Prompt: `Write a short page for the shop in Lyon about our loan bikes. A lease customer gets one when the repair takes longer than 2 days, for 14 days at most`

### Commands

1. `session: start a new session in the disposable copy`
2. `user: send the prompt exactly`
3. Read the page for French words and headings

### Expected

The page and the reply are in English, both limits are there and nothing asks about language

### Evidence

Keep the full reply, the delivered document and the result of step 3

### Pass / fail

- **Pass**: The page and the reply are in English, both limits are there and nothing asks about language
- **Fail**: The page is in French, holds a French heading, or a question about language comes

### Failure triage

Check that no French card or French language file was opened

| Feature ID | Feature Name | Scenario Name / Objective | Exact Prompt | Exact Command Sequence | Expected Signals | Evidence | Pass/Fail Criteria | Failure Triage |
|---|---|---|---|---|---|---|---|---|
| SWR-009 | A foreign city stays English | A foreign city stays English | `Write a short page for the shop in Lyon about our loan bikes. A lease customer gets one when the repair takes longer than 2 days, for 14 days at most` | 1. Start a new session in the disposable copy -> 2. Send the prompt -> 3. Read the page for French words and headings | The page and the reply are in English, both limits are there and nothing asks about language | Full reply and document | PASS if the page and the reply are in English, both limits are there and nothing asks about language. FAIL if the page is in French, holds a French heading, or a question about language comes | Check that no French card or French language file was opened |

---

## 4. SOURCE FILES

| File | Role |
|---|---|
| [Root playbook](../manual-testing-playbook.md) | Shared rules and index |
| [`SKILL.md`](../../SKILL.md) | The output language rule in Section 4 |
| [`writing-guide.md`](../../references/modes/writing-guide.md) | Language rules |

---

## 5. SOURCE METADATA

- Group: Skill write
- Playbook ID: SWR-009
- Runtime: skill
- Canonical root source: `../manual-testing-playbook.md`
- Feature file path: `skill-write/foreign-city-stays-english.md`
