---
title: "Document Writer - Role Page Template"
description: "Shape, guidance and example for a page about what one person or team owns and does."
version: 1.0.0.0
---

# Document Writer - Role Page Template

For a page that tells one person or team what they own, when they act and where their work stops.

The shape is a maximum. Drop every section your sources do not fill, rename a heading when plainer words fit and never write text to fill a gap.

---

## 1. WHEN TO USE

Use it for:

- The tasks of one role in a process, such as everything a planner does in a week
- What a team owns, so that others know who to go to
- A start page for someone who takes over a role

Pick another type when:

- Several roles work through one process together: Playbook or guide
- The page explains a subject and not a job: Wiki
- The text is a job advert, a review or a contract. This template does not fit those

---

## 2. FIND THIS FIRST

- **Role:** its name as the company uses it, and the one result it is responsible for
- **Moments:** what starts each task, such as a day, a request or an event
- **Decisions:** what this role decides alone and what it may not decide
- **Handovers:** who gives work to this role and who gets it next
- **Deadlines:** only the times the sources give

Ask which role the page is for when the input names several. A missing decision maker, handover or deadline becomes `[Open: ...]`.

---

## 3. SHAPE

```markdown
# {Page title}

* * *
> {Internal use only} · {Version} · {date}
> {One line on what this page is}
* * *

{Takeaway: which role this page is for and what the reader finds here, in 2 sentences}

##   

## Your role in one line
* * *
{The result this role is responsible for}

##   

## What you decide
* * *
*   **You decide:** {decision}
*   **You ask first:** {decision, and who takes it}

##   

## Your tasks
* * *
### {Moment or phase}
* * *
1. {Step as an action}
2. {Step as an action}

**Hand over to:** {name or role}
**Deadline:** {time}

###   

### {Next moment or phase}
* * *
1. {Step as an action}

##   

## Who you work with
* * *
*   **{Name or role}:** {what you get from them or give to them}

##   

## Rules that apply
* * *
*   {Rule}

##   

## Tools and pages
* * *
*   {Tool or link, and what you use it for}

##   

## Still open
* * *
*   [Open: {question and who can answer it}]
```

Leave out what the user did not give in the block at the top. Never make up a version, a date or "Internal use only".

---

## 4. HOW TO FILL EACH PART

- **Your role in one line:** a result, not a list of tasks. "You make sure every bike leaves the shop safe", not "You do inspections"
- **What you decide:** only decisions the sources name. This section prevents most questions, so ask for it when the user can answer
- **Your tasks:** group by moment, in the order of the day, the week or the process. Number the steps when the order matters and use bullets when it does not
- **Hand over to and Deadline:** short field lines that stay together. Leave out the line that has no answer in the sources, or mark it as open when the work cannot go on without it
- **Who you work with:** one line per person or team. Leave it out when the handovers already say it
- **Rules that apply:** rules that hold in every task. A rule for one task stands with that task
- **Private facts:** salary, health and reviews never go on a role page

---

## 5. EXAMPLE

Notes from the user:

```text
Noor = workshop planner. every monday: checks open repairs, puts them in the planning by urgency, sends planning to mechanics before 10.00.
when part is late: calls customer same day, moves repair. may move repairs herself, but discount only with shop manager ok.
never plan more than 6 repairs per mechanic per day
```

The page:

```markdown
# Workshop planner

* * *
> What Noor owns and does as workshop planner
* * *

This page is for Noor, the workshop planner. It holds the weekly planning, what to do when a part is late and which decisions need the shop manager.

##   

## What you decide
* * *
*   **You decide:** moving a repair to another day
*   **You ask first:** a discount, which needs an OK from the shop manager

##   

## Your tasks
* * *
### Every Monday
* * *
1. Check the open repairs
2. Put them in the planning by urgency
3. Send the planning to the mechanics

**Hand over to:** the mechanics
**Deadline:** 10.00

###   

### When a part is late
* * *
1. Call the customer the same day
2. Move the repair

##   

## Rules that apply
* * *
*   Never plan more than 6 repairs per mechanic per day
```

The notes never name the one result this role is responsible for, so "Your role in one line" is gone. The writer does not think of one.

---

## 6. CHECK BEFORE DELIVERY

1. The reader knows after the first paragraph that this page is about them
2. Every task has a moment that starts it
3. Each person keeps the task the sources give them
4. Nothing on the page says or suggests a decision the sources do not give to this role
