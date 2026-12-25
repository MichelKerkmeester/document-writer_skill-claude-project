#!/usr/bin/env python3
"""Apply the mechanical layout rules to a document and list the paragraphs a person should cut.

Usage: format_doc.py <source.md> <target.md> [--dictionary]
Words never change. Long paragraphs are only reported, because a cut needs judgment.
"""
import re
import sys

from doc_model import DIVIDER, fence_mask, kind, level, split_lead, stays_together

LONG = 350


def split_terms(lines):
    """Give each `term: Dutch / English` item two sub-bullets."""
    out, skipped = [], []
    for n, line in enumerate(lines, 1):
        m = re.match(r'(\*   \*\*.+?\*\*(?: \((?:[^()]|\([^()]*\))*\))?): (.*)$', line)
        parts = m[2].split(' / ') if m else []
        if len(parts) == 2:
            out += [m[1], '    *   ' + parts[0], '    *   ' + parts[1]]
        else:
            if len(parts) > 2:
                skipped.append(n)
            out.append(line)
    return out, skipped


def drop_contents(lines):
    """ClickUp shows its own page outline, so a written contents list goes with its spacer."""
    for i, line in enumerate(lines):
        if re.fullmatch(r'## (Contents|Table of contents|Inhoud|Inhoudsopgave)\s*', line, re.I):
            j = i + 1
            while j < len(lines) and kind(lines[j]) in ('divider', 'item', 'blank'):
                j += 1
            if any(kind(x) == 'item' for x in lines[i:j]):
                if j < len(lines) and kind(lines[j]) == 'spacer':
                    j += 1
                    while j < len(lines) and kind(lines[j]) == 'blank':
                        j += 1
                return lines[:i] + lines[j:]
    return lines


def add_air(lines):
    """One empty line between touching paragraphs and after a list."""
    out, mask = [], fence_mask(lines)
    for line, fenced in zip(lines, mask):
        if out and not fenced and kind(line) == 'text':
            before = kind(out[-1])
            if before == 'text' and not stays_together(out[-1], line) and not out[-1].lstrip().startswith('```'):
                out.append('')
            elif before == 'item' and not line.startswith(' '):
                out.append('')
        out.append(line)
    return out


def split_leads(lines):
    """A bold title that opens a paragraph stands on its own line, and the text follows on the next one."""
    out = []
    for line, fenced in zip(lines, fence_mask(lines)):
        out += (not fenced and kind(line) == 'text' and split_lead(line)) or [line]
    return out


def dress_headings(lines):
    """Divider directly under every H2 and H3, none under a small label, and an empty spacer heading above."""
    out, mask, i = [], fence_mask(lines), 0
    while i < len(lines):
        line = lines[i]
        if not mask[i] and kind(line) == 'heading' and level(line) in (2, 3):
            back = [x for x in out if kind(x) != 'blank']
            last = kind(back[-1]) if back else 'start'
            nested = last == 'heading'
            if last in ('text', 'item', 'quote', 'card') and not nested:
                while out and kind(out[-1]) == 'blank':
                    out.pop()
                if last == 'card':
                    out.append('')
                out += ['#' * level(line) + '   ', '']
            out += [line, DIVIDER]
            i += 1
            while i < len(lines) and kind(lines[i]) in ('blank', 'divider'):
                i += 1
            continue
        out.append(line)
        i += 1
        # A small label carries no divider, so one written directly under it goes.
        if not mask[i - 1] and kind(line) == 'heading' and level(line) >= 4:
            while i < len(lines) and kind(lines[i]) == 'divider':
                i += 1
    return out


def same_dividers(lines):
    """Write every divider the one way ClickUp keeps, outside code and the settings block at the top."""
    mask, start = fence_mask(lines), 0
    if lines and lines[0].strip() == '---':
        start = next((i + 1 for i, x in enumerate(lines[1:], 1) if x.strip() == '---'), 0)
    return [DIVIDER if i >= start and not mask[i] and kind(x) == 'divider' else x for i, x in enumerate(lines)]


def format_text(text, dictionary=False):
    lines, skipped = text.split('\n'), []
    if dictionary:
        lines, skipped = split_terms(lines)
    return '\n'.join(dress_headings(drop_contents(add_air(split_leads(same_dividers(lines)))))), skipped


def main():
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    if len(args) != 2:
        sys.exit(__doc__)
    text, skipped = format_text(open(args[0], encoding='utf-8').read(), '--dictionary' in sys.argv)
    open(args[1], 'w', encoding='utf-8').write(text)
    lines = text.split('\n')
    mask = fence_mask(lines)
    for n, line in enumerate(lines, 1):
        if kind(line) == 'text' and len(line) > LONG and not mask[n - 1] and not line.lstrip().startswith(('“', '"')):
            print(f'CUT line {n}, {len(line)} characters: {line[:70]}')
    for n in skipped:
        print(f'TERM line {n} holds more than one slash, split it by hand')
    print(f'written {args[1]}')


if __name__ == '__main__':
    main()
