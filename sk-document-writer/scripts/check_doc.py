#!/usr/bin/env python3
"""Check a finished document, and prove that formatting changed no words.

Usage: check_doc.py <new.md>                            layout rules only
       check_doc.py <new.md> --original <old.md>        layout rules and word check
       ... [--fixes <fixes.json>] [--dictionary]

fixes.json holds the approved text corrections: [{"page": "...", "old": "...", "new": "..."}].
Exit 0 when clean, 1 on a finding, 2 on wrong use.
"""
import argparse
import difflib
import json
import re
import sys
from collections import Counter

from doc_model import DIVIDER, fence_mask, kind, level, split_lead, stays_together
from format_doc import LONG, drop_contents


def layout_findings(text):
    lines = text.split('\n')
    mask = fence_mask(lines)
    bad, notes = [], []
    for i, line in enumerate(lines):
        if mask[i]:
            continue
        k, nxt = kind(line), lines[i + 1] if i + 1 < len(lines) else ''
        if k == 'heading' and level(line) in (2, 3) and nxt.strip() != DIVIDER:
            bad.append(f'line {i + 1}: no divider directly under "{line[:60]}"')
        if k == 'heading' and level(line) >= 4 and kind(nxt) == 'divider':
            bad.append(f'line {i + 1}: a small label has no divider, "{line[:60]}"')
        if k == 'divider' and line.strip() != DIVIDER:
            bad.append(f'line {i + 1}: the divider is `{DIVIDER}`')
        # A table keeps the empty line markdown needs, and ClickUp shows no gap there. A page may end on a divider.
        after = next((x for x in lines[i + 1:] if kind(x) != 'blank'), '# ')
        if (k == 'divider' and kind(nxt) == 'blank' and i and level(lines[i - 1]) in (2, 3)
                and kind(after) != 'table' and not re.match(r'# ', after)):
            bad.append(f'line {i + 1}: empty line under a divider')
        if k == 'text' and split_lead(line):
            bad.append(f'line {i + 1}: a bold title shares its line with the text, "{line[:60]}"')
        if k == kind(nxt) == 'text' and not mask[i + 1] and not stays_together(line, nxt):
            bad.append(f'line {i + 1}: two paragraphs touch, "{line[-40:]}"')
        if k == 'item' and kind(nxt) == 'text' and not nxt.startswith(' '):
            bad.append(f'line {i + 1}: text sits directly under a list, "{nxt[:40]}"')
        if k == 'text' and len(line) > LONG and not line.lstrip().startswith(('“', '"')):
            notes.append(f'line {i + 1}: {len(line)} characters in one paragraph')
    if drop_contents(lines) != lines:
        bad.append('a written contents list, ClickUp shows its own outline')
    return bad, notes


def undo_fixes(text, fixes):
    """Put the approved corrections back, so anything else that changed stands out."""
    bad = []
    for fix in fixes:
        if fix['new'] and text.count(fix['new']) == 1:
            text = text.replace(fix['new'], fix['old'])
        elif fix['new']:
            bad.append(f'fix found {text.count(fix["new"])} times, not once: {fix["new"][:60]}')
    return text, bad


def words(text):
    text = '\n'.join(x for x in text.split('\n') if kind(x) not in ('divider', 'spacer'))
    return re.sub(r'(?m)^( *)(?:[*-]|\d+\.) +', r'\1', text).split()


def word_findings(old, new, fixes, dictionary):
    old = '\n'.join(drop_contents(old.split('\n')))
    removed = [f['old'] for f in fixes if not f['new']]
    bad = []
    for part in removed:
        if old.count(part) != 1:
            bad.append(f'removal found {old.count(part)} times in the original: {part[:60]}')
        old = old.replace(part, '', 1)
    new, more = undo_fixes(new, [f for f in fixes if f['new']])
    bad += more
    a, b = words(old), words(new)
    for op, i, j, k, l in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        if op == 'equal':
            continue
        x, y = a[i:j], b[k:l]
        if dictionary and op == 'delete' and x == ['/']:
            continue
        if dictionary and len(x) == len(y) and all(p in (q, q + ':') for p, q in zip(x, y)):
            continue
        # A bold lead-in that gets its own line drops the period or colon at its end.
        if len(x) == len(y) and all(p == q or re.sub(r'[.:](\*\*)$', r'\1', p) == q for p, q in zip(x, y)):
            continue
        bad.append(f'{op}: "{" ".join(x)[:90]}" became "{" ".join(y)[:90]}"')
    ka, kb = (Counter(kind(x) for x in t.split('\n')) for t in (old, new))
    for k in ('heading', 'table', 'card') + (() if dictionary else ('item',)):
        if ka[k] != kb[k]:
            bad.append(f'{k} lines: {ka[k]} before, {kb[k]} now')
    for mark, name in (('](', 'links'), ('**', 'bold marks')):
        if old.count(mark) != new.count(mark):
            bad.append(f'{name}: {old.count(mark)} before, {new.count(mark)} now')
    return bad


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('new')
    p.add_argument('--original')
    p.add_argument('--fixes')
    p.add_argument('--dictionary', action='store_true')
    a = p.parse_args()
    new = open(a.new, encoding='utf-8').read()
    bad, notes = layout_findings(new)
    if a.original:
        fixes = json.load(open(a.fixes, encoding='utf-8')) if a.fixes else []
        bad += word_findings(open(a.original, encoding='utf-8').read(), new, fixes, a.dictionary)
    for x in notes:
        print('NOTE', x)
    for x in bad:
        print('FAIL', x)
    print('clean' if not bad else f'{len(bad)} findings')
    return bool(bad)


if __name__ == '__main__':
    sys.exit(main())
