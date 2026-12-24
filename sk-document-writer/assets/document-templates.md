---
title: "Document Writer - Document Templates"
description: "One starting shape for each of the six document types."
version: 1.0.0.0
---

# Document Writer - Document Templates

Pick the shape that fits, then drop every section that has no content. Rename a heading when plainer words fit the subject.

| Type | Use it for |
| --- | --- |
| Wiki | What something is and how it works |
| Role page | What one person or team owns and does |
| Playbook or guide | How to do something, step by step |
| Research summary | What a study found and what it means for the company |
| Dictionary | Terms with a Dutch and an English meaning |
| Update page | What changed since the last version |

---

## 1. OPENING BLOCK

Every type opens like this. Leave out what the user did not give. Never make up a version, a date or "Internal use only".

```markdown
# {Page title}

* * *
> {Internal use only} · {Version} · {date}  
> {One line on what this page is}
* * *

{Takeaway: what the reader learns or can do here, in 2 sentences}
```

---

## 2. WIKI

```markdown
##   

## {What it is}
* * *
{Answer first, then the explanation}

##   

## {How it works}
* * *
### {Part}
* * *
{Explanation}

##   

## {What to remember}
* * *
*   {Fact with its scope}

##   

## Sources
* * *
*   {Document, owner, date}
```

---

## 3. ROLE PAGE

```markdown
##   

## Your role in one line
* * *
{What this role owns}

##   

## Your tasks
* * *
### {Phase or moment}
* * *
1. {Step}

**Hand over to:** {name or role}
**Deadline:** {time}

##   

## Rules that apply
* * *
*   {Rule}
```

---

## 4. PLAYBOOK OR GUIDE

```markdown
##   

## Before you start
* * *
*   {What must be ready}

##   

## Steps
* * *
### 1. {Step as an action}
* * *
{How to do it and how to see that it worked}

##   

## When something goes wrong
* * *
**{Problem}**
{What to do and who to ask}
```

---

## 5. RESEARCH SUMMARY

```markdown
##   

## The study
* * *
{Who did it, when, how many people and in which countries}

##   

## What it found
* * *
### {Finding as a sentence}
* * *
{Figure with its scope, then the meaning}

##   

## What it means for us
* * *
{Conclusions, marked as ours and not as the study's}

##   

## Sources
* * *
*   {Study, year, page}
```

---

## 6. DICTIONARY

```markdown
##   

## {Theme}
* * *
{One line on what the terms cover}

*   **{Term}** ({translation})
    *   {Dutch meaning}
    *   {English meaning}
```

---

## 7. UPDATE PAGE

```markdown
##   

## What changed
* * *
### {Subject}
* * *
{Old situation, new situation and from when}

##   

## What you need to do
* * *
*   {Action, owner and date}

##   

## Still open
* * *
*   {Question and who answers it}
```
