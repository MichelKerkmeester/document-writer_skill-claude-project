---
title: "Document Writer - Playbook or Guide Template"
description: "Shape, guidance and example for a page that shows how to do something step by step."
version: 1.0.0.0
---

# Document Writer - Playbook or Guide Template

For a page the reader keeps open while they do the work.

The shape is a maximum. Drop every section your sources do not fill, rename a heading when plainer words fit and never write text to fill a gap.

---

## 1. WHEN TO USE

Use it for:

- A process with a fixed order, by one person or by several
- A how-to for a tool, a form or a recurring task
- What to do when something goes wrong

Pick another type when:

- The reader wants to understand and not to act: Wiki
- Everything on the page belongs to one role and has no fixed order: Role page
- The steps are for engineers who run or repair a system. That is a runbook and belongs elsewhere

---

## 2. FIND THIS FIRST

- **Start and end:** what sets the process off and how the reader knows it is done
- **Needs:** access, information or approval that must be ready
- **Steps:** the real order, with one owner per step
- **Choices:** where the process splits and what decides the path
- **Problems:** what goes wrong according to the sources, and who helps

Ask for the order when the notes give loose facts and a wrong order does harm. A missing owner, limit or next step becomes `[Open: ...]` in the step itself.

---

## 3. SHAPE

```markdown
# {Page title}

* * *
> {Internal use only} · {Version} · {date}
> {One line on what this page is}
* * *

{Takeaway: what the reader can do after this page and when they need it, in 2 sentences}

##   

## When to use this
* * *
{What starts the process, and when it does not apply}

##   

## Before you start
* * *
*   {What must be ready}

##   

## Steps
* * *
### 1. {Step as an action}
* * *
{How to do it}

**Who:** {role}
**Done when:** {what the reader sees when it worked}

###   

### 2. {Step as an action}
* * *
{How to do it}

*   **{If this is the case}:** {what to do}
*   **{If that is the case}:** {what to do}

##   

## When something goes wrong
* * *
**{Problem as the reader sees it}**
{What to do and who to ask}

##   

## Example
* * *
{One real case from the sources, from start to end}

##   

## Still open
* * *
*   [Open: {question and who can answer it}]
```

Leave out what the user did not give in the block at the top. Never make up a version, a date or "Internal use only".

---

## 4. HOW TO FILL EACH PART

- **When to use this:** the trigger in one or two sentences. Leave it out when the takeaway already says it
- **Before you start:** only what stops the reader halfway when it is missing
- **Steps:** start each heading with a verb. One action per step, and a new step when the owner changes. Very short steps can be a numbered list under one H2, without an H3 each
- **Who and Done when:** only with an answer in the sources. Name one owner once at the top when the same person does everything
- **Choices:** put them inside the step where they come up, as bullets with a bold start. Never add a table
- **When something goes wrong:** problems from the sources only. A likely problem without a source stays out
- **Example:** only a case the user gave. Never make one up on a company page

---

## 5. EXAMPLE

Notes from the user:

```text
returned bike: check frame number against contract first. then photos of damage (all sides). no damage -> back to stock same day.
damage -> mechanic makes estimate, send to customer within 3 days. frame number doesnt match = stop, call shop manager.
who decides if customer disagrees with estimate? not clear yet
```

The page:

```markdown
# How to take back a lease bike

* * *
> From the return at the shop to stock or an estimate
* * *

This guide shows how to take back a lease bike. Follow it in this order each time a customer returns one.

##   

## Steps
* * *
### 1. Check the frame number
* * *
Compare the frame number with the contract. When they do not match, stop and call the shop manager.

###   

### 2. Take photos of the damage
* * *
Take photos from all sides.

###   

### 3. Choose the next step
* * *
*   **No damage:** put the bike back in stock the same day
*   **Damage:** the mechanic makes an estimate. Send it to the customer within 3 days

##   

## Still open
* * *
*   [Open: who decides when the customer disagrees with the estimate]
```

The problem in the notes belongs to step 1, so it stands there and not in a section of its own. The notes do not say who sends the estimate, so the step does not name anyone.

---

## 6. CHECK BEFORE DELIVERY

1. Someone who never did this can follow the steps from top to bottom
2. Every step is one action and starts with a verb
3. Each choice says what decides it
4. Find every step in the sources. Take out the ones that only sound logical
