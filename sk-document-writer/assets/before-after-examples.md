---
title: "Document Writer - Before and After Examples"
description: "Short examples of a format pass, a text fix and a document written from notes."
version: 1.0.0.0
---

# Document Writer - Before and After Examples

---

## 1. FORMAT

Before:

```markdown
### The plans
€49 per month billed yearly, or €59 per month billed per month.
Every rider starts with a test week of 7 days. The test week ends sooner when the rider signs the lease.
**Who this is perfect for.** Employees who ride to work every day.
```

After. The words are the same and only the period of the lead-in is gone:

```markdown
### The plans
* * *
€49 per month billed yearly, or €59 per month billed per month.

Every rider starts with a test week of 7 days. The test week ends sooner when the rider signs the lease.

**Who this is perfect for**
Employees who ride to work every day.
```

---

## 2. DICTIONARY TERM

Before:

```markdown
*   **Impressie** (Impression): Eén keer dat een advertentie in beeld komt. / One time an ad appears on screen.
```

After:

```markdown
*   **Impressie** (Impression)
    *   Eén keer dat een advertentie in beeld komt.
    *   One time an ad appears on screen.
```

---

## 3. TEXT FIX

The document says "named the repair service as the main and against 68% in 2025". The PDF breaks off at the same place, but its Figure 3 gives 72% for 2026 and 68% for 2025 under "main reason to renew".

The fix: "named the repair service as the main reason to renew: 72% in 2026, against 68% in 2025".

The report to the user: "I completed the sentence from Figure 3, because the PDF misses the same words. Please check it."

---

## 4. WRITE FROM NOTES

Notes from the user:

```text
new riders get a welcome call from Sam. within 2 days after approval. sam checks bike size + insurance.
if no show, sam sends message. who takes over when sam is on holiday??
```

The document:

```markdown
# Welcome call for new riders

* * *
> Internal use only
> How we welcome a rider after approval
* * *

Every new rider gets a welcome call from Sam within 2 days after approval. This page says what the call covers and what happens after a no-show.

##   

## The call
* * *
1. Check the bike size
2. Check the insurance

##   

## After a no-show
* * *
Sam sends the rider a message.

##   

## Still open
* * *
*   [Open: who takes over when Sam is away]
```

The report names the open point and nothing is made up to fill it.
