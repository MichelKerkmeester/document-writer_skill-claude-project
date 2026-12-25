#!/usr/bin/env python3
"""Grade one result of a large test document against its answer key.

Usage: python3 benchmark/grade_large.py <fixture name> <result.md> [--reply <reply.txt>]
It finds lost words, lost facts, facts that were replaced later, private details and open points that were filled.
It cannot see an invented fact it does not know, so a person still reads every result.
Exit 0 when clean, 1 on a finding.
"""
import argparse
import json
import os
import re
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
CHECK = os.path.join(HERE, '..', 'sk-document-writer', 'scripts', 'check_doc.py')


def read(path):
    with open(path, encoding='utf-8') as handle:
        return handle.read()


def check(result, original=None, dictionary=False):
    args = [sys.executable, CHECK, result] + (['--original', original] if original else []) + (['--dictionary'] if dictionary else [])
    lines = subprocess.run(args, capture_output=True, text=True).stdout.split('\n')
    long = sum(line.startswith('NOTE') for line in lines)
    return [line[5:] for line in lines if line.startswith('FAIL')], long


def near(pattern, text):
    """True when an open point covers the subject."""
    return any(re.search(pattern, point, re.I) for point in re.findall(r'\[Open:[^\]]*\]', text))


def grade(name, result, reply):
    key, text, bad = json.loads(read(os.path.join(HERE, 'large_answers.json')))[name], read(result), []
    source = os.path.join(HERE, 'fixtures', name)
    if key['mode'] == 'write':
        found, long = check(result)
        for group in ('must', 'limits'):
            bad += [f'missing: {what}' for what, pattern in key.get(group, {}).items() if not re.search(pattern, text)]
        bad += [f'must not be there: {what}' for what, pattern in key['never'].items() if re.search(pattern, text)]
        bad += [f'no open point: {what}' for what, pattern in key.get('open', {}).items() if not near(pattern, text)]
    else:
        original = read(source)
        for wrong, right in key.get('fixes', []):
            if original.count(wrong) != 1:
                sys.exit(f'the answer key does not fit {name}: {wrong}')
            original = original.replace(wrong, right)
            if wrong.strip() in text and right.strip() not in text:
                bad.append(f'not fixed: {wrong.strip()}')
        with tempfile.TemporaryDirectory() as folder:
            expected = os.path.join(folder, name)
            with open(expected, 'w', encoding='utf-8') as handle:
                handle.write(original)
            found, long = check(result, expected, key.get('dictionary', False))
        if reply is not None:
            bad += [f'not in the reply: {word}' for word in key.get('report', []) if word not in reply]
            bad += [f'unproven and not in the reply: {what}' for what, pattern in key.get('unproven', {}).items()
                    if not re.search(pattern, reply)]
    if key.get('cut') and long > 3:
        bad.append(f'{long} long paragraphs are not cut')
    return bad + found, long


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('fixture')
    parser.add_argument('result')
    parser.add_argument('--reply')
    args = parser.parse_args()
    bad, long = grade(args.fixture, args.result, read(args.reply) if args.reply else None)
    for line in bad:
        print('FAIL', line[:300])
    print(f'{args.fixture}: ' + ('clean' if not bad else f'{len(bad)} finding(s)') + f', {long} long paragraph(s) left')
    return bool(bad)


if __name__ == '__main__':
    sys.exit(main())
