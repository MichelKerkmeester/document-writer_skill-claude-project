---
title: "Document Writer - Research Summary Template"
description: "Shape, guidance and example for a page about what a study found and what it means."
version: 1.0.5.0
---

# Document Writer - Research Summary Template

For a page that gives colleagues the findings of a study they will not read themselves.

The shape is a maximum. Drop every section your sources do not fill, rename a heading when plainer words fit and never write text to fill a gap.

---

## 1. WHEN TO USE

Use it for:

- A report, survey, interview round or data analysis
- Several studies about one question, when each finding names its own study
- An outside study that supports or changes a decision

Pick another type when:

- The subject matters and the study is only one of the sources: Wiki
- The page tells what the company changes because of the study: Update page
- The text sells the result to outsiders. That is marketing copy and belongs elsewhere

---

## 2. FIND THIS FIRST

- **Study:** full name, who did it and for whom, year and link or file
- **Method:** how, how many people, which group, which countries and when
- **Question:** what the study wanted to know
- **Findings:** each figure with its year, group and page
- **Limits:** what the study itself says it cannot prove, and figures that disagree

Ask which decision the summary supports when the report is long and the user names no reader. A missing sample or year becomes `[Open: ...]`, because a figure without it cannot be weighed.

---

## 3. SHAPE

```markdown
# {Page title}

* * *
> {Internal use only} · {Version} · {date}
> {One line on what this page is}
* * *

{Takeaway: the main finding with its figure and scope, and what it means for the reader, in 2 sentences}

##   

## The study
* * *
**Name:** {study}
**By:** {who did it, and for whom}
**When:** {period}
**Who took part:** {number, group and countries}
**How:** {survey, interviews, data}

##   

## What it found
* * *
### {Finding as a full sentence}
* * *
{Figure with its scope. Then what it says, in plain words}

###   

### {Next finding as a full sentence}
* * *
{Figure with its scope and meaning}

##   

## What it does not prove
* * *
*   {Limit from the study, or a figure that disagrees}

##   

## What it means for us
* * *
{Conclusions, marked as ours and not as the study's}

##   

## Still open
* * *
*   [Open: {question and who can answer it}]

##   

## Sources
* * *
*   {Study, year, page or question number}
```

Leave out what the user did not give in the block at the top. Never make up a version, a date or "Internal use only".

---

## 4. HOW TO FILL EACH PART

### Title and opening block

The title is the question the study answers, such as "Why riders lease and why they stop". The opening block names the study and its year in one line.

### Takeaway

The most important finding with its figure and its group, then what it means for the reader. Describe the result and never the report.

- **Weak:** "In 2026 a survey was held to gain insight into the wishes of riders."
- **Better:** "In our survey of 212 lease riders, 58% use their bike for work every day. Moving house is the main reason to stop leasing, with 31%."

### The study

Field lines that stay together: name, who did it, when, who took part and how. Leave out a line without an answer, except the year and the number of people. Mark those as open, because a figure without them cannot be weighed.

Give the number of people who answered and not only the number who were asked. When the study has a survey and interviews, give both numbers.

### What it found

Three to six findings, the most useful one first. The heading is the finding itself as a full sentence, such as "Riders renew because of the repair service". Under it come the figure with its group, then what it says in plain words.

Copy figures exactly. "61% of riders" is wrong when the study asked 200 riders in one city. When a percentage covers a smaller group than the whole study, name that group in the same sentence.

- **Weak:** "34% leave because they move house."
- **Better:** "Of the 90 riders who want to stop, 34% name moving house."

### Comparisons

Compare two years or two groups only when the study asked the same question to the same kind of group. When it did not, say so next to the comparison or leave the comparison out. Never add up figures from different studies.

### What it does not prove

Look for these limits in the method, the footnotes and the appendix, because a summary in the report often skips them:

- A group that hardly answered, or was never asked
- Two figures about one subject that differ
- A pattern the study cannot explain. Two things that go together are not cause and effect
- A question that was not asked, although the conclusion needs it

### What it means for us

Only conclusions the user or a source gives, marked as ours and not as the study's. An idea stays an idea until someone decides. Without conclusions the section goes, and the reply can offer to add it.

### Quotes

Exact words only, with who said it as far as the study allows. One or two quotes that make a finding clear are enough. A quote is never proof of how many people think so.

### Still open and Sources

Open points are questions the reader needs answered before they can use a finding. Sources gives the study, the year and the page or chapter of the figures.

---

## 5. SHORT AND LONG VERSIONS

**A few figures in a message.** The takeaway, "The study" with what is known, and the findings as bullets. Mark the missing number of people as open.

**One to two screens.** The normal size. Use three to six findings, the limits and the conclusions the sources give.

**A report of many pages.** The summary stays short, whatever the length of the report:

1. Read the whole report, the method and the appendix included, before you choose
2. Write down every figure with its group and its place in the report
3. Choose the findings that matter for the reader and the decision. Leave out the rest and say in the reply which subjects you left out
4. Check each chosen figure against its table, because the text and the table can differ

**Several studies on one question.** Give each finding its own study and year in the sentence. Put the studies together in one list under "The studies". Where they disagree, show both figures and say what differs in the way they asked.

---

## 6. COMMON MISTAKES

- **The study speaks for everyone.** "Riders want more colours" becomes "of the 212 riders who answered, 40% want more colours"
- **A figure loses its group.** The percentage of people who leave is copied as a percentage of all people
- **A cause that nobody proved.** "Slow repairs make riders unhappy" becomes "riders with a slow repair gave a lower score"
- **A growth that is not there.** Last year's study asked another group, so 41% to 47% is no growth
- **A small difference as news.** Two groups that differ by one point are about equal, unless the study says the difference counts
- **An idea reads as a decision.** "We introduce a pause option" becomes "marketing wants to look at a pause option"
- **Everything is in it.** Twenty findings on a page hide the three that matter

---

## 7. EXAMPLE

Notes from the user:

```text
survey under 212 lease riders, march 2026, own online survey. 58% uses bike for work every day. in 2025 that was 49% (n=180).
main reason to stop leasing: moved house 31%, price 22%.
marketing wants to look at a pause option for people who move. no idea if people who move would come back, not asked.
```

The page:

```markdown
# Why riders lease and why they stop

* * *
> Summary of our rider survey of March 2026
* * *

In our survey of 212 lease riders, 58% use their bike for work every day. Moving house is the main reason to stop leasing, with 31%.

##   

## The study
* * *
**When:** March 2026
**Who took part:** 212 lease riders
**How:** our own online survey

##   

## What it found
* * *
### More riders use the bike for work every day
* * *
In 2026 it is 58% of 212 riders. In 2025 it was 49% of 180 riders.

###   

### Moving house is the main reason to stop
* * *
Moving house comes first with 31%. Price follows with 22%.

##   

## What it does not prove
* * *
*   The survey did not ask whether riders who move would come back

##   

## What it means for us
* * *
Marketing wants to look at a pause option for riders who move. This is our own idea and not a result of the survey.
```

The idea of marketing stands apart from the findings and is marked as ours. The gap in the survey is named, because the idea depends on it.

---

## 8. CHECK BEFORE DELIVERY

1. Every figure matches the source to the digit and has its group and year
2. Findings, conclusions and ideas cannot be mistaken for each other
3. No sentence makes a cause out of a pattern
4. A reader who only sees the headings knows what the study found
