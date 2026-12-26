---
title: "Document Writer - Checks"
description: "The self-check of this repository and the test files of the playbook."
---

# Document Writer - Checks

Run `python3 benchmark/run_checks.py` from any folder. It needs Python 3 and no extra packages.

| Check | What it proves |
| --- | --- |
| Scripts | Formatting each test page changes no word, and a changed word is caught |
| Templates | The finished page in each template, full example and language file follows the layout rules |
| Output language | English is the default, and a request in one language with a text in another gets one question. `language/fixtures.json` holds the requests |
| Skill and Project | Each knowledge file holds the same rules as its skill file |
| Links | Every link between files leads somewhere |
| Bundled skills | Each copied skill still equals the version `vendor.json` pins |
| Private text | No tracked file holds a private file, a workspace number or a word you listed as private |

List your own private words in `local/private-words.txt`, one per line. Git ignores that folder.

`fixtures/` holds the input files for the playbook scenarios. They are about an invented company, Fernhill Bikes, and never go to a live page.

---

## LARGE DOCUMENTS

The eight `fixtures/large-*` files hold 3,900 to 6,700 words each, because mistakes in long documents do not show up in short ones. Two of them belong together: a page with planted mistakes and its source.

Grade a result with its fixture name, the finished file and the saved reply:

```bash
python3 benchmark/grade_large.py large-refine-page.md export/large-refine-page.md --reply reply.txt
```

`large_answers.json` is the answer key. It names the facts that must be there, the open points, the proven fixes and what must never appear. Keep both files away from the session you test.

The grader finds lost words, missed facts, replaced decisions and private details. It cannot see an invented fact it does not know, so read every result yourself too.
