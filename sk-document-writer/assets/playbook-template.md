---
title: "Document Writer - Playbook or Guide Template"
description: "Shape, guidance and example for a page that shows how to do something step by step."
version: 1.0.5.0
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

### Title and opening block

The title says what the reader wants to do, such as "How to take back a lease bike". The opening block says in one line where the process starts and ends. Status, version and date go there only when the user gives them.

### Takeaway

Two sentences: what the reader can do after this page, and when they need it. When the process starts on a later date, that date stands here.

- **Weak:** "This playbook outlines the return process and its various phases."
- **Better:** "This guide shows how to take back a lease bike. Follow it in this order each time a customer returns one."

### When to use this

The event that starts the process, and the cases that follow another route. Leave this section out when the takeaway already says it.

### Before you start

Only what stops the reader halfway when it is missing, such as access, a form or an approval. Leave out things everybody has.

### Steps

Start each heading with a verb and give each step one action. Begin a new step when the owner changes or when the reader has to wait. Write the action first, then how, then the limit. Speak to the owner of the step. When someone else acts, such as the customer, name them: "The customer takes their own bag off the bike."

- **Weak:** "Photos: damage should be documented properly."
- **Better:** "Take photos of the damage from all sides."

Short steps can be one numbered list under a single H2, without an H3 each. Name one owner at the top when the same person does everything.

### Who, Deadline and Done when

Short field lines under the step, only with an answer in the sources. "Done when" is something the reader can see, such as "the app shows the bike as in stock". Count a deadline from a clear moment: "within 3 days after the check".

### Choices

Put a choice inside the step where it comes up, as bullets with a bold start. Name the condition first and the action second. Check that every case has a line. When the sources miss one, such as a customer who never answers, make that an open point in the step.

### When something goes wrong

Problems from the sources, in the words the reader would use. Give the action and who helps. A likely problem without a source stays out. A problem that belongs to one step stands in that step.

### Example

A real case the user gave, from start to end. Never make one up on a company page.

### Still open

Each gap with the step it blocks, and who can answer it when the sources name that person. Ideas nobody decided on do not become steps. Put them here as an idea, or leave them out and name them in the reply.

---

## 5. SHORT AND LONG VERSIONS

**Up to about six short steps.** One numbered list, without a heading per step. Put choices as sub-bullets under the step.

**One to two screens.** The normal size: one H3 per step with one to three sentences and the field lines.

**A long process.** Group the steps in phases:

1. Give each phase an H2 and each step an H3, and number the steps through the whole page
2. Start each phase with its owner and its deadline when one person or team does all of it
3. Put a short overview above the first phase: one line per phase with its owner
4. Keep the exact messages people send in code blocks, so they can be copied

**Several owners who read only their part.** Keep one page, because the order is what they share. Make sure each step names its owner in the same way, so people can search for their team.

**A meeting transcript as the source.** Read it to the end before you write. Later decisions replace earlier ones, also when nobody says so. Take the last number and the last date.

---

## 6. COMMON MISTAKES

- **Two actions in one step.** "Check the frame number and take photos" hides the moment to stop. Make two steps
- **A step that only sounds logical.** "Inform the customer" fits in every process. Without a source it is made up
- **A deadline without a start.** "Within 3 days" after what? Take the start from the source or make it an open point
- **"Contact the relevant team".** Name the team, or write that the source does not
- **An idea turned into a rule.** "Maybe we could give a voucher" is not a step. Keep it as an idea
- **A lost exception.** The normal route is complete and the one sentence about e-bikes is gone. Look for "except", "only", "unless" and "but" in the source before you finish

---

## 7. EXAMPLE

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

## 8. CHECK BEFORE DELIVERY

1. Someone who never did this can follow the steps from top to bottom
2. Every step is one action and starts with a verb
3. Each choice says what decides it
4. Find every step in the sources. Take out the ones that only sound logical
