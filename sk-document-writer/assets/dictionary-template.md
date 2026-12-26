---
title: "Document Writer - Dictionary Template"
description: "Shape, guidance and example for a list of terms with a Dutch and an English meaning."
version: 1.0.9.0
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

### Title and opening block

The title names the field, such as "Lease terms". The opening block says in one line that this is a term list in Dutch and English.

### Takeaway

One or two sentences: which terms the list covers and who uses it. Say it here when the company's meaning differs from the general one.

- **Weak:** "Below you can find an overview of terms and definitions."
- **Better:** "This list explains lease terms for everyone who talks to customers."

### Themes

Three to ten terms each, with one line on what they are about. Name a theme after the situation in which people meet the words, such as "Money in a lease". With fewer than ten terms in total, use one theme. Keep the user's order in an existing list, and sort a new list by alphabet inside each theme.

### Term

The term in bold with the translation in brackets. Write it as people use it in a sentence, in the singular and with a capital only at the start. When both languages use the same word, leave the brackets out. The language the company uses most comes first, and that choice is the same through the whole list.

### Meaning

One or two sentences. Say what kind of thing it is, then what makes it different from its neighbours. Keep a number or a limit that belongs to the meaning.

- **Weak:** "Deposit: the deposit the customer pays."
- **Better:** "Deposit: the amount the customer pays before the lease starts. The customer gets it back at the end."

### Two languages

Dutch first and English second for a request in Dutch or English, each in its own sub-bullet and without a slash. Both say the same, with the same numbers and the same limits. Translate the meaning and not word by word. When you translated a meaning yourself, name that term in the reply. For a document in another language, that language comes first and English second. The user can ask for another pair.

### Abbreviations

Write the full words first in the meaning, then what it is. When people use only the abbreviation, that is the term. Put the full words in the meaning and give no second entry.

### Easily mixed up

Only pairs the sources show or the user asks about. Give the difference in one sentence per language, and name when to use which.

### Still open

Each term without a meaning, and each term with two meanings that disagree. A general meaning you happen to know is no source.

---

## 5. SHORT AND LONG VERSIONS

**Up to ten terms.** One theme, no "Easily mixed up" unless the sources ask for it.

**Ten to forty terms.** The normal size: three to six themes on one page.

**More than forty terms.** Readers search and do not scroll, so consistency counts more than the introduction:

1. Give a theme with more than about ten terms a second look. Often it holds two themes
2. Make a theme its own page with an H1 when the list passes about a hundred terms
3. Check for doubles across the themes, because the same term often stands under money and under contracts
4. Work theme by theme and count the terms before and after

**An existing list that only needs layout.** Every word stays. Only the slash between the two languages and the period or colon after the term may go. A meaning that holds a slash of its own, such as "12 / 24 months", needs a look: split at the slash between the languages and keep the other one.

---

## 6. COMMON MISTAKES

- **The term explains itself.** "A trade-in is when a bike is traded in" tells nothing new
- **The languages say different things.** The Dutch line has the limit of 14 days and the English line misses it
- **A meaning from general knowledge.** The company may use "residual value" in its own way. Ask or leave it open
- **One thing under two names.** Choose the company's word and mention the other one in the meaning: "Also called garage in older texts"
- **A rule dressed as a meaning.** "Deposit: always ask for it before you order" is an instruction. The meaning says what it is
- **A lost term.** In a long list one line disappears easily. Count them

---

## 7. EXAMPLE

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

## 8. CHECK BEFORE DELIVERY

1. Every term has a meaning in both languages, and the two say the same
2. No term appears twice, also not under another spelling
3. Terms in the meanings are written the same way as in the list
4. The reply names each meaning you translated yourself
