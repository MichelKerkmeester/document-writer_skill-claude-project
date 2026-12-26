---
title: "Document Writer - Source Rules"
description: "Where facts come from, how gaps are marked and how a text fix is proven."
version: 1.0.5.0
---

# Document Writer - Source Rules

A company document is quoted by colleagues, so a wrong fact travels. These rules keep every claim traceable.

---

## 1. FACTS

- Use only facts from the user's input, the files they name, the company file or a source folder it names
- Name each file you used from a source folder. Read there and change nothing unless the user asks for that file
- The company file can name a folder with private files. Open that one only when the user names a file in it
- Never invent a number, name, date, price, quote, decision or link
- Keep a number with its unit, period and scope, such as "1,240 riders who answered the survey in 2026"
- A company figure for outside readers comes from the list the company file names. When the user's input differs, use the input and tell them about the difference
- Keep a decision with its owner and date when the source gives them
- A plan stays a plan. Write "planned" or "proposed" until the source says it is live

---

## 2. GAPS

Mark a missing fact in the document at the place where it belongs:

```text
[Open: price per video for Belgium]
```

List every open point after the document. Do not hide a gap behind vague words. Do not fill it with a likely value or a likely step, also not when you name the guess afterwards.

---

## 3. CONFLICTS

When two sources disagree, use the newest one with a clear owner and name the conflict to the user. When neither wins, put both in the open point and ask.

---

## 4. TEXT FIXES IN REFINE

1. List each mistake with the exact old text
2. Look it up in the original source, such as the PDF under the document
3. Fix it when the source or the document itself proves the right text
4. Tell the user which words you wrote yourself and what they are based on
5. Leave a mistake you cannot prove and report it

Two things look like proof and are none:

- **The source says nothing about a sentence.** It stays word for word, and the user hears that the source does not hold it. Never delete or add a sentence to make the document equal to the source
- **The source doubts its own figure,** with words such as "still checking" or "not final". The document keeps its figure, and the user hears both

A sentence that breaks off at the end of a page often continues on the next page. Check there first and join the halves.

The attached PDF keeps its mistakes. Tell the user when it now differs from the document.

---

## 5. PRIVATE MATERIAL

Leave out private phone numbers, salaries, health details and client secrets, also when the notes hold them. Name what you left out. Never put a password or key in a document.
