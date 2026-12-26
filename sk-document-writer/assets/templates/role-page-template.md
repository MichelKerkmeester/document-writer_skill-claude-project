---
title: "Document Writer - Role Page Template"
description: "Shape, guidance and example for a page about what one person or team owns and does."
version: 1.0.5.0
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

### Title and opening block

The title is the role as the company calls it, such as "Workshop planner". Use a person's name in the title only when the user asks for it, because a role outlives a person. The opening block says in one line what the page is.

### Takeaway

Two sentences that let the reader see that this page is about them. Name the role, then the kinds of work and decisions the page covers.

- **Weak:** "This document describes the responsibilities of the planning function."
- **Better:** "This page is for the workshop planner. It holds the weekly planning, what to do when a part is late and which decisions need the shop manager."

### Your role in one line

A result, not a list of tasks. "You make sure every bike leaves the shop safe" is a result. "You do inspections" is a task. Use it only when the sources name the result.

### What you decide

Only decisions the sources name. Write what this role decides alone, what it asks first and who then decides. Give the limit with the decision, such as "a refund up to €25". This section prevents most questions, so ask for it when the user can answer.

A decision nobody took yet is an open point. A task is not a decision either: someone who sends the estimate does not decide on it.

### Your tasks

Group tasks by the moment that starts them, such as "Every Monday" or "When a part is late". Follow the order of the day, the week or the process. Number the steps when the order matters and use bullets when it does not.

Start each step with a verb and give each step one action. Keep a target or limit with the step it belongs to.

- **Weak:** "Responsible for customer communication around delays."
- **Better:** "Call the customer the same day when a part is late."

### Hand over to and Deadline

Short field lines that stay together under the task. Leave out a line the sources do not answer. Mark it as open when the work cannot go on without it.

### Who you work with

One line per person or team, with what you get from them or give to them. Leave this section out when the handovers already say it.

### Rules that apply

Rules that hold in every task. A rule for one task stands with that task. Write a hard rule as a hard rule: "never" in the source stays "never" on the page.

### Tools and pages

Each tool with what this role uses it for. A list of names alone helps nobody. Never put a password or a key here.

### Still open

What is missing, and who can answer it when the sources name that person. Put a gap in a task in the task itself as well.

---

## 5. SHORT AND LONG VERSIONS

**A few lines of notes.** The takeaway, "Your tasks" and the rules. Often that is all there is.

**One to two screens.** The normal size. Add "What you decide" and the handovers, because those bring people back to the page.

**A start page for a new colleague.** The moments are the days and weeks. Say in the takeaway how long the whole period takes. Use one H3 per week, with what the person can do alone at the end of it. Put the rules that hold from day one above the weeks.

**A role with many tasks.** With more than about seven moments, group them under H2 headings such as "Every day" and "Every month". A long process with its own order gets its own playbook, and this page names it in one line.

**Several roles in one source.** Make one page per role when each person reads only their own part. Give a shared rule on every page where it applies, with the same words and numbers.

---

## 6. COMMON MISTAKES

- **A job advert.** "You are a team player with an eye for detail" is no task. Leave it out
- **Tasks without a moment.** "Checks the planning" leaves the reader asking when. Take the moment from the source or make it an open point
- **A person's duty moves.** The notes say Noor sends the planning and the page says the team does. Keep the owner the notes give
- **A guess at who decides.** The highest person in the notes looks like the logical one. Nobody said so, which makes it an open point
- **Private facts.** Salary, health, holidays and reviews never go on a role page, also when the notes hold them. Tell the user that you left them out
- **Old and new agreement together.** People change their mind in a meeting. The page holds the last decision only

---

## 7. EXAMPLE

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

## 8. CHECK BEFORE DELIVERY

1. The reader knows after the first paragraph that this page is about them
2. Every task has a moment that starts it
3. Each person keeps the task the sources give them
4. Nothing on the page says or suggests a decision the sources do not give to this role
