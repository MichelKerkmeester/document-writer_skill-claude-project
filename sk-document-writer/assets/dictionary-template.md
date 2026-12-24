---
title: "Document Writer - Dictionary Template"
description: "Shape, guidance and example for a list of terms with a Dutch and an English meaning."
version: 1.0.0.0
---

# Document Writer - Dictionary Template

For a list of terms that gives everyone the same word for the same thing, in Dutch and English.

The shape is a maximum. Drop every section your sources do not fill, rename a heading when plainer words fit and never write text to fill a gap.

---

## 1. WHEN TO USE

Use it for:

- Terms a team uses every day and new colleagues do not know
- Terms that are easily mixed up
- The fixed translation of a term

Pick another type when:

- One term needs more than a few sentences: give it a Wiki page and link to it
- The list holds tasks, prices or contacts and no meanings: Wiki

---

## 2. FIND THIS FIRST

- **Terms:** the exact spelling the company uses
- **Meanings:** what the term means here, which can differ from the general meaning
- **Languages:** which of the two the sources give
- **Themes:** how a reader would group the terms
- **Doubles:** two words for one thing, or one word for two things

Ask what a term means here when the sources use it without a meaning. Never write a meaning from general knowledge as if it is the company's own. You may translate a given meaning, and the reply says which ones you translated.

---

## 3. SHAPE

```markdown
# {Page title}

* * *
> {Internal use only} · {Version} · {date}
> {One line on what this page is}
* * *

{Takeaway: which terms this list covers and who it is for, in 1 or 2 sentences}

##   

## {Theme}
* * *
{One line on what these terms are about}

*   **{Term}** ({translation})
    *   {Dutch meaning}
    *   {English meaning}
*   **{Term}** ({translation})
    *   {Dutch meaning}
    *   {English meaning}

##   

## {Next theme}
* * *
*   **{Term}** ({translation})
    *   {Dutch meaning}
    *   {English meaning}

##   

## Easily mixed up
* * *
*   **{Term}** and **{term}**
    *   {Het verschil in één zin}
    *   {The difference in one sentence}

##   

## Still open
* * *
*   [Open: {term without a meaning, and who can give it}]
```

Leave out what the user did not give in the block at the top. Never make up a version, a date or "Internal use only".

---

## 4. HOW TO FILL EACH PART

- **Themes:** three to ten terms each. With fewer than ten terms in total, use one theme. Keep the user's order in an existing list, and sort a new list by alphabet inside each theme
- **Term:** in bold with the translation in brackets. When both languages use the same word, leave the brackets out
- **Meaning:** one or two sentences. Say what it is, then what makes it different. Never use the term to explain itself
- **Two languages:** always Dutch first and English second, each in its own sub-bullet and without a slash. Both say the same, with the same numbers
- **Abbreviations:** write the full words first in the meaning
- **Easily mixed up:** only pairs the sources show or the user asks about
- **Existing list:** in Format every word stays. Only the slash between the languages and the period or colon after the term may go

---

## 5. EXAMPLE

Notes from the user:

```text
list for everyone who talks to customers
aanbetaling = deposit, what customer pays before the lease starts, comes back at the end
inruil = trade-in: old bike goes to us, its value goes off the first payment
restwaarde - residual value. ???
```

The page:

```markdown
# Lease terms

* * *
> The words we use around a bike lease, in Dutch and English
* * *

This list explains lease terms for everyone who talks to customers.

##   

## Money in a lease
* * *
*   **Aanbetaling** (Deposit)
    *   Het bedrag dat de klant betaalt voordat de lease begint. De klant krijgt het aan het einde terug
    *   The amount the customer pays before the lease starts. The customer gets it back at the end
*   **Inruil** (Trade-in)
    *   De klant levert een oude fiets bij ons in. De waarde gaat van de eerste betaling af
    *   The customer hands in an old bike to us. Its value goes off the first payment

##   

## Still open
* * *
*   [Open: what residual value (restwaarde) means in our leases]
```

The term without a meaning is an open point, also when its general meaning is well known. The notes say who the list is for, and the takeaway uses that.

---

## 6. CHECK BEFORE DELIVERY

1. Every term has a meaning in both languages, and the two say the same
2. No term appears twice, also not under another spelling
3. Terms in the meanings are written the same way as in the list
4. The reply names each meaning you translated yourself
