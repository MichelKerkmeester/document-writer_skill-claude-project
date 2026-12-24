---
title: "Document Writer - Update Page Template"
description: "Shape, guidance and example for a page about what changed and what the reader must do."
version: 1.0.0.0
---

# Document Writer - Update Page Template

For a page that tells people what is different now, from when and what they must do.

The shape is a maximum. Drop every section your sources do not fill, rename a heading when plainer words fit and never write text to fill a gap.

---

## 1. WHEN TO USE

Use it for:

- A new way of working, rule, price or tool
- A new version of an existing page or process
- A decision that changes the work of others

Pick another type when:

- The reader needs the whole process and not only the change: Playbook or guide
- Nothing changes yet and the page explains a plan: Wiki, with the plan marked as a plan
- The text goes to customers. That is an email or app text and belongs elsewhere

---

## 2. FIND THIS FIRST

- **Change:** the old and the new situation, each in one sentence
- **Date:** from when, and what happens to work that already runs
- **Reader:** who must act and who only needs to know
- **Reason:** why, when the sources give it
- **Decision:** who decided and who answers questions

Ask for the start date and who must act when both are missing, because the page has no use without them. A single gap becomes `[Open: ...]`. A plan stays a plan: never write "we now do" about something that is only proposed.

---

## 3. SHAPE

```markdown
# {Page title}

* * *
> {Internal use only} · {Version} · {date}
> {One line on what this page is}
* * *

{Takeaway: what changes, from when and for whom, in 2 sentences}

##   

## What changed
* * *
### {Subject}
* * *
**Before:** {old situation}
**Now:** {new situation}
**From:** {date}

##   

## Why
* * *
{The reason, in one or two sentences}

##   

## What you need to do
* * *
*   **{Who}:** {action, with its date}

##   

## What stays the same
* * *
*   {What readers may think has changed}

##   

## Work that already runs
* * *
{Which rule holds for work that started before the date}

##   

## Still open
* * *
*   [Open: {question and who can answer it}]

##   

## Questions
* * *
{Who to ask, and where}
```

Leave out what the user did not give in the block at the top. Never make up a version, a date or "Internal use only".

---

## 4. HOW TO FILL EACH PART

- **Takeaway:** the change itself comes first. Never open with the reason or with "As you may know"
- **What changed:** one H3 per change, the one with the most effect first. With one change, leave out the H3. Before, Now and From stay together as field lines
- **Why:** only with a reason from the sources
- **What you need to do:** one bullet per person or team. When nobody has to act, say "You do not need to do anything" only when a source says so
- **What stays the same:** only points from the sources
- **Work that already runs:** the question that comes up most after a change. When the sources skip it, make it an open point
- **Version list:** for an update of an existing page, name the version and link to that page

---

## 5. EXAMPLE

Notes from the user:

```text
from 1 feb 2027 estimates go out within 2 days instead of 3. customers complained about waiting.
mechanics: make estimate the same day. Noor sends them. price of estimate stays free. what about returns from january??
```

The page:

```markdown
# Estimates go out within 2 days

* * *
> What changes for estimates from 1 February 2027
* * *

From 1 February 2027 a customer gets an estimate within 2 days. This page tells the mechanics and Noor what to do.

##   

## What changed
* * *
**Before:** the estimate goes out within 3 days
**Now:** the estimate goes out within 2 days
**From:** 1 February 2027

##   

## Why
* * *
Customers complained about the waiting time.

##   

## What you need to do
* * *
*   **Mechanics:** make the estimate the same day
*   **Noor:** send the estimate to the customer

##   

## What stays the same
* * *
*   An estimate is still free

##   

## Still open
* * *
*   [Open: which time limit holds for bikes returned in January]
```

The question about January decides how people treat work that already runs, so it stands on the page as an open point and in the reply.

---

## 6. CHECK BEFORE DELIVERY

1. The first two sentences hold the change, the date and who it is for
2. Old and new cannot be mistaken for each other
3. Everyone who must act finds their own line
4. Plans, decisions and open points are each written as what they are
