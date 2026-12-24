---
title: "Document Writer - Wiki Template"
description: "Shape, guidance and example for a page that explains what something is and how it works."
version: 1.0.0.0
---

# Document Writer - Wiki Template

For a page that explains what something is, how it works and what a colleague must remember about it.

The shape is a maximum. Drop every section your sources do not fill, rename a heading when plainer words fit and never write text to fill a gap.

---

## 1. WHEN TO USE

Use it for:

- A product, service, tool, team or topic that people look up
- The rules or terms behind something, explained for a colleague who is new to it
- One page that replaces the same answer given again and again

Pick another type when:

- The reader must do something step by step: Playbook or guide
- The page is about what one person or team owns: Role page
- The page only lists terms: Dictionary
- The page only tells what is different now: Update page

---

## 2. FIND THIS FIRST

- **Subject and scope:** what the page covers and what it leaves out
- **Reader:** what they already know and what they come to look up
- **Parts:** the two to five things a reader must understand
- **Limits:** when it does not apply, exceptions and prices with their terms
- **Owner:** who keeps the page right

Ask only when the subject itself is unclear. A missing owner, price or limit becomes `[Open: ...]`.

---

## 3. SHAPE

```markdown
# {Page title}

* * *
> {Internal use only} · {Version} · {date}
> {One line on what this page is}
* * *

{Takeaway: what this is, who it is for and what the reader can do with it, in 2 sentences}

##   

## {What it is}
* * *
{The answer in one or two sentences. Then why it exists}

##   

## {Who it is for}
* * *
*   **{Group}:** {what it does for them}

##   

## {How it works}
* * *
### {First part}
* * *
{What happens, in the order the reader meets it}

###   

### {Second part}
* * *
{Explanation}

##   

## {Limits and exceptions}
* * *
*   {When it does not apply, with the condition}

##   

## {Common questions}
* * *
**{Question in the reader's words}**
{Answer first, then the reason}

##   

## {What to remember}
* * *
*   {Fact with its scope}

##   

## Still open
* * *
*   [Open: {question and who can answer it}]

##   

## Sources
* * *
*   {Document, owner, date}
```

Leave out what the user did not give in the block at the top. Never make up a version, a date or "Internal use only".

---

## 4. HOW TO FILL EACH PART

- **Takeaway:** a reader who stops here still knows what the subject is
- **What it is:** no history first. Say what it is, then why it exists
- **Who it is for:** only when groups get something different. Otherwise the takeaway covers it
- **How it works:** one H3 per part. Give each part a name the reader would search for. With one part, leave out the H3
- **Limits and exceptions:** the place for terms, prices and exceptions. Keep a number and its condition in the same sentence
- **Common questions:** only questions that stand in the sources. Never think of new ones
- **What to remember:** three to five facts, and only on a page that is long enough to need them
- **Sources:** what the page is based on. Leave it out when the user is the only source

---

## 5. EXAMPLE

Notes from the user:

```text
loan bikes: customer with a repair longer than 2 days gets a loan bike, free. only for lease customers, not for one-off repairs.
pick up at the shop, bring ID. max 14 days. damage = customer pays first 50 euro.
e-bike customers get a normal bike, we have no loan e-bikes. who approves longer than 14 days?
```

The page:

```markdown
# Loan bikes

* * *
> What a loan bike is and who gets one
* * *

A lease customer whose repair takes longer than 2 days gets a free loan bike. This page tells you who qualifies and which limits apply.

##   

## Who gets one
* * *
*   **Lease customers:** yes, when the repair takes longer than 2 days
*   **Customers with a one-off repair:** no

##   

## How it works
* * *
The customer picks up the loan bike at the shop and brings an ID.

##   

## Limits
* * *
*   A loan lasts 14 days at most
*   The customer pays the first €50 of any damage
*   Customers with an e-bike get a normal bike, because we have no loan e-bikes

##   

## Still open
* * *
*   [Open: who approves a loan longer than 14 days]
```

The notes hold no common questions and no sources, so those sections are gone. The missing approver stays an open point.

---

## 6. CHECK BEFORE DELIVERY

1. The first paragraph says what the subject is without the rest of the page
2. Every limit, price and number has its condition next to it
3. No section repeats another one
4. A new colleague understands every term, or the page explains it the first time
