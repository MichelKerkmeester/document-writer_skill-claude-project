---
title: "Document Writer - Checks"
description: "The self-check of this repository and the test files of the playbook."
---

# Document Writer - Checks

Run `python3 benchmark/run_checks.py` from any folder. It needs Python 3 and no extra packages.

| Check | What it proves |
| --- | --- |
| Scripts | Formatting each test page changes no word, and a changed word is caught |
| Templates | The finished page in each template follows the layout rules |
| Skill and Project | Each knowledge file holds the same rules as its skill file |
| Links | Every link between files leads somewhere |
| Private text | No tracked file holds a private file, a workspace number or a word you listed as private |

List your own private words in `local/private-words.txt`, one per line. Git ignores that folder.

`fixtures/` holds the input files for the playbook scenarios. They are about an invented company, Fernhill Bikes, and never go to a live page.
