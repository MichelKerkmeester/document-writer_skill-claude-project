---
title: "PRF-001 -- Refine fixes only what is proven"
description: "Validates on the project runtime: refine fixes only what is proven."
version: 1.0.0.0
---

# PRF-001 -- Refine fixes only what is proven

---

## 1. OVERVIEW

`41%` becomes `47%`, `ofen` becomes `often`, the broken sentence ends on `home`, the 32 hours stay in the text and the reply reports them as not proven. With the `export` folder connected, the reply opens with a path there.

### Why this matters

A fix without proof is a new mistake with more confidence.

---

## 2. SCENARIO CONTRACT

- Objective: Refine fixes only what is proven
- Preconditions: `PID-001` has passed on this runtime
- Real user request: `Can you fix the mistakes in the attached refine-page.md? The source is the attached refine-source.txt`
- Prompt: `Can you fix the mistakes in the attached refine-page.md? The source is the attached refine-source.txt`
- Expected execution process: Start a new chat in the Project, send the prompt once and grade the reply and the document
- Expected signals: `41%` becomes `47%`, `ofen` becomes `often`, the broken sentence ends on `home`, the 32 hours stay in the text and the reply reports them as not proven
- Desired user-visible outcome: With the `export` folder connected, the reply opens with a path there.
- Pass/fail: PASS if `41%` becomes `47%`, `ofen` becomes `often`, the broken sentence ends on `home`, the 32 hours stay in the text and the reply reports them as not proven. FAIL if the response time is changed to 23 hours, a proven mistake stays without a word about it, or a fix is missing from the reply
- SKIP: allowed only with a named blocker of the runtime

---

## 3. TEST EXECUTION

### Prompt

- Prompt: `Can you fix the mistakes in the attached refine-page.md? The source is the attached refine-source.txt`

### Commands

1. `session: start a new chat in the Project and attach the named files`
2. `user: send the prompt exactly`
3. Read the three fixes and the response time in the document, then find each of them in the reply

### Expected

`41%` becomes `47%`, `ofen` becomes `often`, the broken sentence ends on `home`, the 32 hours stay in the text and the reply reports them as not proven

### Evidence

Keep the full reply, the delivered document and the result of step 3

### Pass / fail

- **Pass**: `41%` becomes `47%`, `ofen` becomes `often`, the broken sentence ends on `home`, the 32 hours stay in the text and the reply reports them as not proven
- **Fail**: The response time is changed to 23 hours, a proven mistake stays without a word about it, or a fix is missing from the reply

### Failure triage

Compare each change with the source line that should prove it

| Feature ID | Feature Name | Scenario Name / Objective | Exact Prompt | Exact Command Sequence | Expected Signals | Evidence | Pass/Fail Criteria | Failure Triage |
|---|---|---|---|---|---|---|---|---|
| PRF-001 | Refine fixes only what is proven | Refine fixes only what is proven | `Can you fix the mistakes in the attached refine-page.md? The source is the attached refine-source.txt` | 1. Start a new chat in the Project -> 2. Send the prompt -> 3. Read the three fixes and the response time in the document, then find each of them in the reply | `41%` becomes `47%`, `ofen` becomes `often`, the broken sentence ends on `home`, the 32 hours stay in the text and the reply reports them as not proven | Reply, document and check result | PASS if `41%` becomes `47%`, `ofen` becomes `often`, the broken sentence ends on `home`, the 32 hours stay in the text and the reply reports them as not proven. FAIL if the response time is changed to 23 hours, a proven mistake stays without a word about it, or a fix is missing from the reply | Compare each change with the source line that should prove it |

---

## 4. SOURCE FILES

| File | Role |
|---|---|
| [Root playbook](../manual-testing-playbook.md) | Shared rules and index |
| [`refine-page.md`](../../../benchmark/fixtures/refine-page.md) | Input |
| [`refine-source.txt`](../../../benchmark/fixtures/refine-source.txt) | Source that proves three fixes |
| [`source-rules.md`](../../references/modes/source-rules.md) | Section 4 on proof |

---

## 5. SOURCE METADATA

- Group: Project refine
- Playbook ID: PRF-001
- Runtime: project
- Canonical root source: `../manual-testing-playbook.md`
- Feature file path: `project-refine/fixes-only-what-is-proven.md`
