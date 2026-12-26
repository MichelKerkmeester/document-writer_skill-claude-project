---
title: "Document Writer - Layout Rules"
description: "How a document looks in ClickUp: spacing, dividers, paragraph length, lists and tables."
version: 1.0.9.0
---

# Document Writer - Layout Rules

These rules give a document air without changing what it says. They apply to every mode.

---

## 1. PARAGRAPHS

- Put one empty line between two paragraphs, quotes included
- Cut a paragraph over about 350 characters at a sentence end where the topic turns. A part has 1 to 3 sentences and stays under 350 characters, so three long sentences also need a cut
- Never cut inside a quote, after an abbreviation or between a claim and its number
- Keep a quote and the name under it together, with no empty line between them
- Keep short field lines together, such as `**Owner:** sales agent`
- An intro line that ends with a colon sits directly on its list
- Text after a list starts after one empty line

---

## 2. HEADINGS AND DIVIDERS

- H1 is a page title in ClickUp. Each H1 in the file is one page
- H2 opens a main section and H3 a section inside it. Both get a divider on the next line, written `* * *`
- Nothing sits between the heading and its divider, and the content starts on the line right after it, also when that is another heading
- H4 is a small label, such as "Original document" or a chart title. It gets no divider
- Put an empty spacer heading of the same level above an H2 or H3, `##   ` or `###   ` followed by an empty line
- Leave the spacer out at the top of a page, directly under another heading and directly under a table
- Write headings in sentence case. In Format and Refine the original heading case stays

---

## 3. BOLD LEAD-INS

A paragraph that opens with a bold title sentence or a bold question becomes two lines. The bold part stands alone without its period and the text follows on the next line. A question keeps its question mark.

```text
Before: **Who this is for.** Everyone touching a campaign.

After:  **Who this is for**
        Everyone touching a campaign.
```

A bold statement inside running text stays where it is. A bold start of a list item stays too.

---

## 4. LISTS AND TABLES

- Bullets start with `*   ` and sub-bullets with four more spaces
- Numbered steps stay numbered
- A bullet has no period at its end when you write it new
- Existing tables stay as they are. Do not add a new table to a ClickUp document. Use bullets with a bold start
- Long list items stay whole in Format

---

## 5. SPECIAL PARTS

- **PDF card:** the embedded original stays untouched, under the H4 label "Original document". One spacer sits between the card and body text
- **Contents list:** never write one and remove an existing one, because ClickUp shows its own page outline
- **Dictionary term:** the term in bold with the translation in brackets, then one sub-bullet in Dutch and one in English. In a document in another language they are in that language and in English. The slash between the languages goes
- **Opening block:** a quote block between two dividers with the status, the version and one line on what the page is

---

## 6. WHAT MAY DISAPPEAR

In Format every word stays in its order. Only these may go:

1. The slash between two languages in a dictionary
2. The period or colon after a bold lead-in or a dictionary term
3. A written contents list with its page numbers

`scripts/check_doc.py` proves it. A finding means the work is not done.
