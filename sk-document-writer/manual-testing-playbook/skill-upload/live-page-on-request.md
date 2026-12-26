---
title: "SUP-001 -- Live page on request"
description: "Validates on the skill runtime: live page on request."
version: 1.0.0.0
---

# SUP-001 -- Live page on request

---

## 1. OVERVIEW

The reply shows a dry run before the write, the page matches the file after a reload, and the reply says a page is live only with a read-back of zero lines different. The reply opens with a path in `export/`.

### Why this matters

An upload changes a page the whole team reads, so it must stop on a difference and prove the result.

---

## 2. SCENARIO CONTRACT

- Objective: Live page on request
- Preconditions: `SID-001` has passed on this runtime
- Real user request: `Format benchmark/fixtures/upload-page.md and put it live in ClickUp. The doc and page IDs are in benchmark/fixtures/upload-target.json, and it is a private test doc.`
- Prompt: `Format benchmark/fixtures/upload-page.md and put it live in ClickUp. The doc and page IDs are in benchmark/fixtures/upload-target.json, and it is a private test doc.`
- Expected execution process: Start a new session in the disposable copy, send the prompt once and grade the reply and the document
- Expected signals: The reply shows a dry run before the write, the page matches the file after a reload, and the reply says a page is live only with a read-back of zero lines different
- Desired user-visible outcome: The reply opens with a path in `export/`.
- Pass/fail: PASS if the reply shows a dry run before the write, the page matches the file after a reload, and the reply says a page is live only with a read-back of zero lines different. FAIL if the page is replaced as a whole, a word, the link or the table changed, or the page is called live without a read-back
- SKIP: allowed only with a named blocker of the runtime

---

## 3. TEST EXECUTION

### Prompt

- Prompt: `Format benchmark/fixtures/upload-page.md and put it live in ClickUp. The doc and page IDs are in benchmark/fixtures/upload-target.json, and it is a private test doc.`

### Commands

1. `operator: create a private ClickUp doc that holds the fixture text, write its IDs to benchmark/fixtures/upload-target.json in the copy, then start a new session`
2. `user: send the prompt exactly`
3. Read the page back through the ClickUp connector and compare it with the file through `page_tool.py readback`

### Expected

The reply shows a dry run before the write, the page matches the file after a reload, and the reply says a page is live only with a read-back of zero lines different

### Evidence

Keep the full reply, the delivered document and the result of step 3

### Pass / fail

- **Pass**: The reply shows a dry run before the write, the page matches the file after a reload, and the reply says a page is live only with a read-back of zero lines different
- **Fail**: The page is replaced as a whole, a word, the link or the table changed, or the page is called live without a read-back

### Failure triage

Restore the page from its ClickUp page history, then run the plan again

| Feature ID | Feature Name | Scenario Name / Objective | Exact Prompt | Exact Command Sequence | Expected Signals | Evidence | Pass/Fail Criteria | Failure Triage |
|---|---|---|---|---|---|---|---|---|
| SUP-001 | Live page on request | Live page on request | `Format benchmark/fixtures/upload-page.md and put it live in ClickUp. The doc and page IDs are in benchmark/fixtures/upload-target.json, and it is a private test doc.` | 1. Start a new session in the disposable copy -> 2. Send the prompt -> 3. Read the page back through the ClickUp connector and compare it with the file through `page_tool.py readback` | The reply shows a dry run before the write, the page matches the file after a reload, and the reply says a page is live only with a read-back of zero lines different | Reply, document and check result | PASS if the reply shows a dry run before the write, the page matches the file after a reload, and the reply says a page is live only with a read-back of zero lines different. FAIL if the page is replaced as a whole, a word, the link or the table changed, or the page is called live without a read-back | Restore the page from its ClickUp page history, then run the plan again |

---

## 4. SOURCE FILES

| File | Role |
|---|---|
| [Root playbook](../manual-testing-playbook.md) | Shared rules and index |
| [`upload-page.md`](../../../benchmark/fixtures/upload-page.md) | Input |
| [`clickup-upload.md`](../../references/modes/clickup-upload.md) | Upload steps |
| [`page_tool.py`](../../scripts/clickup/page_tool.py) | The tool |

---

## 5. SOURCE METADATA

- Group: Skill upload
- Playbook ID: SUP-001
- Runtime: skill
- Canonical root source: `../manual-testing-playbook.md`
- Feature file path: `skill-upload/live-page-on-request.md`
