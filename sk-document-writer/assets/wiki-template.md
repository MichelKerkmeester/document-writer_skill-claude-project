---
title: "Document Writer - Wiki Template"
description: "Shape, guidance and example for a page that explains what something is and how it works."
version: 1.0.5.0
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

### Title and opening block

The title is the subject in the words people search for, such as "Loan bikes". Leave out "Information about" and "Everything you need to know". The opening block says in one line what the page is. Status, version and date go there only when the user gives them.

### Takeaway

Two sentences. The first says what the subject is and for whom, with the one fact people look up most. The second says what the reader finds on the page. A reader who stops here still knows the answer.

- **Weak:** "This page contains information about our loan bike service and its background."
- **Better:** "A lease customer whose repair takes longer than 2 days gets a free loan bike. This page tells you who qualifies and which limits apply."

### What it is

Say what it is first, then why it exists. History comes last and only when it explains a rule that still holds. When the subject is easily confused with another one, name the difference here in one sentence.

### Who it is for

Use this section only when groups get something different. Give each group one bullet with what it gets or must do. When everybody gets the same, the takeaway covers it and this section goes.

### How it works

Give each part its own H3, in the order the reader meets it. Use a name the reader would search for, such as "Pick-up at the shop" and not "Logistics". Start each part with what happens and put the reason after it. With one part, leave out the H3.

Explain in prose and list only what is a real list, such as documents to bring. A part that turns into numbered steps for one person belongs in a playbook. Give the outcome here and link to that page when it exists.

### Limits and exceptions

This is the place for terms, prices, maximums and cases that fall outside. Keep a number and its condition in the same sentence, because colleagues copy single lines.

- **Weak:** "The customer pays €50."
- **Better:** "The customer pays the first €50 of any damage."

### Common questions

Only questions that stand in the sources, in the words of the person who asks. The answer comes first and the reason follows. Leave out a question the page already answers higher up.

### What to remember

Three to five facts with their scope, on a page that takes more than two minutes to read. Every fact also stands higher on the page, word for word the same number.

### Still open and Sources

Each open point says what is missing and who can answer it, when the sources name that person. Sources lists what the page is based on, with owner and date. Leave Sources out when the user is the only source.

---

## 5. SHORT AND LONG VERSIONS

**A few lines of notes.** Use the title, the takeaway and one or two sections. A page of 100 words is finished when the notes hold no more.

**One to two screens.** The normal size. Use "What it is", "How it works" and "Limits and exceptions", and add the others when the sources fill them.

**A large subject.** Keep one page as long as one reader needs all of it. Split it when different readers come for different parts:

1. Make the first page the overview, with the takeaway, the parts in one line each and the limits that hold everywhere
2. Give each part its own page with its own H1 and its own takeaway
3. Put each fact on one page only and let the other pages point to it by name
4. Tell the user which pages you made and why

**An old wiki as the source.** Copy what still holds, mark what the new input replaces and list what you left out. An old page often says one thing twice with different numbers. That is a conflict, so handle it as the source rules say.

---

## 6. COMMON MISTAKES

- **History before the answer.** The page opens with how the service started and the rule follows on the second screen. Move the rule up
- **A heading that hides the content.** "Other information" and "General" tell nothing. Name the content, or move the lines to the section they belong to
- **A number without its condition.** "14 days" can be a maximum, a deadline or an average. Write which one it is
- **Two words for one thing.** "Loan bike", "replacement bike" and "courtesy bike" on one page look like three services. Choose the company's word and keep it
- **Made-up questions.** A list of questions nobody asked looks complete and holds guesses
- **A likely reason.** The notes give a rule without its reason, and the page adds one. Leave the reason out or make it an open point

---

## 7. EXAMPLE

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

## 8. CHECK BEFORE DELIVERY

1. The first paragraph says what the subject is without the rest of the page
2. Every limit, price and number has its condition next to it
3. No section repeats another one
4. A new colleague understands every term, or the page explains it the first time
