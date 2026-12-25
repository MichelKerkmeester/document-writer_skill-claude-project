---
title: "Document Writer - Update Page Template"
description: "Shape, guidance and example for a page about what changed and what the reader must do."
version: 1.0.5.0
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

### Title and opening block

The title is the change itself as a short sentence, such as "Estimates go out within 2 days". "Update repair process" makes everyone open the page to find out whether it matters. The opening block names the subject and the start date.

### Takeaway

The change comes first, with its date and who it is for. Never open with the reason or with "As you may know".

- **Weak:** "We are always looking for ways to improve our service, so we looked at the estimate process."
- **Better:** "From 1 February 2027 a customer gets an estimate within 2 days. This page tells the mechanics and Noor what to do."

### What changed

One H3 per change, the one with the most effect first. With one change, leave out the H3. Before, Now and From stay together as field lines and speak about the same thing, so the reader can compare them.

- **Weak:** "**Before:** estimates were slow. **Now:** 2 days"
- **Better:** "**Before:** the estimate goes out within 3 days. **Now:** the estimate goes out within 2 days"

When the sources do not give the old situation, leave out "Before" and do not guess it.

### Why

One or two sentences, only with a reason from the sources. Skip praise for the change.

### What you need to do

One bullet per person or team, with the action and its date. People search for their own name here, so use the name they use themselves. When someone has to do something before the start date, put that first.

"You do not need to do anything" is a claim too. Write it only when a source says so.

### What stays the same

Points people may think have changed, only from the sources. This section stops more questions than the reason does.

### Work that already runs

The question that comes up most after a change: which rule holds for work that started before the date. When the sources skip it, make it an open point.

### Still open

What nobody decided yet, and who can answer it when the sources name that person. Say it when an open point stops people from working with the change.

### Questions

One person or place, only when the sources name it.

### Version list

For an update of an existing page, name the version and that page. Keep older versions in one line each, the newest first.

---

## 5. SHORT AND LONG VERSIONS

**One change for one team.** The takeaway, the field lines and what to do. Ten lines can be enough.

**Two to five changes.** The normal size: one H3 per change, and one shared section with what each person must do.

**Many changes at once,** such as a quarterly update:

1. Open with the two or three changes that touch the most people
2. Group the rest per team or per document, whichever the reader searches for
3. Put all actions with a date together in one section, sorted by date
4. End with what is no longer in use

**A change that is only planned.** Say so in the title or in the first sentence, and use "planned" with each date. Leave out "What you need to do" until there is something to do.

**A new page replaces an old one.** Keep the update page short and point to the new page by name. The rules stand there once.

---

## 6. COMMON MISTAKES

- **The news is on the second screen.** Reason, background and thanks come first. Turn the page around
- **"With immediate effect".** Write the date
- **A plan sounds like a fact.** "We now work with vouchers" is wrong when someone only proposed it
- **The date moved.** The source gives a date and changes it later. Only the last one goes on the page
- **Nobody is named.** "Estimates have to be sent faster" leaves everybody waiting for somebody else
- **Old rules without a mark.** A reader who scans takes the first number they see. Give the old situation only behind "Before"

---

## 7. EXAMPLE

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

## 8. CHECK BEFORE DELIVERY

1. The first two sentences hold the change, the date and who it is for
2. Old and new cannot be mistaken for each other
3. Everyone who must act finds their own line
4. Plans, decisions and open points are each written as what they are
