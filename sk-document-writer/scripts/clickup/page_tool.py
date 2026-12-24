#!/usr/bin/env python3
"""Bring an existing ClickUp doc in line with a finished local file, in place, through the Aside browser.

Usage: page_tool.py <action> <doc.md> --doc <doc id> --pages <pages.json> [--only <page id> ...] [options]

Actions
  plan      dry run: match every live block with the file and list the edits, changes nothing
  fix       apply approved text corrections from --fixes, run this before write
  write     apply the layout edits, then reload and check again
  readback  compare a saved ClickUp markdown read-back (--saved) with the file
  shot      save screenshots of each page to --out

pages.json holds the ClickUp page list in order: [{"id": "...", "name": "..."}]. Each page name must be an H1 in the
file. A doc with one page may leave its H1 out. The tool stops at the first page that fails a check.
"""
import argparse
import base64
import difflib
import json
import os
import re
import subprocess
import sys
import tempfile
import urllib.parse
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from doc_model import kind  # noqa: E402

COMPANY = os.path.join(HERE, '..', '..', '..', 'local', 'company.md')


def workspace():
    """The ClickUp workspace ID, from the environment or from the private company file."""
    found = os.environ.get('CLICKUP_WORKSPACE_ID')
    if not found and os.path.exists(COMPANY):
        match = re.search(r'Workspace ID:\**\s*(\d+)', open(COMPANY, encoding='utf-8').read())
        found = match and match.group(1)
    return found or ''


WORKSPACE = workspace()


def plain(line):
    line = re.sub(r'\[((?:\\.|[^\]\\])*)\]\(((?:[^()\s]|\([^)]*\))*)\)', r'\1', line)
    return re.sub(r'[\s\u200b\ufeff*_\\`]', '', line)


def target(text):
    """The block list the live page has to match, in the short names layout_edit.js uses."""
    short = {'text': 'p', 'item': 'li', 'heading': 'h', 'divider': 'hr', 'table': 'tbl', 'quote': 'q',
             'card': 'card', 'spacer': 'spacer'}
    blocks, gap = [], False
    for line in text.split('\n'):
        if kind(line) == 'blank':
            gap = True
            continue
        k, body, indent = short[kind(line)], line, 0
        if k == 'li':
            indent = (len(line) - len(line.lstrip(' '))) // 4
            body = re.sub(r'^\s*(?:[*-]|\d+\.)\s*', '', line)
        elif k == 'p' and not gap and blocks and blocks[-1]['k'] == 'li' and line.startswith('    '):
            # ClickUp shows an indented line under an item as a list line without a bullet.
            k, indent = 'li', (len(line) - len(line.lstrip(' '))) // 4
        elif k == 'h':
            body = re.sub(r'^#+ ', '', line)
        elif k == 'q':
            body = re.sub(r'^>\s?', '', line)
        words = '' if k in ('tbl', 'card', 'hr', 'spacer') else plain(body)
        if blocks and k == blocks[-1]['k'] == 'tbl' and not gap:
            continue
        if blocks and k == blocks[-1]['k'] == 'q':
            blocks[-1]['t'] += words
            gap = False
            continue
        blocks.append({'k': k, 't': words, 'gap': gap, 'ind': indent})
        gap = False
    return blocks


def sections(path, pages):
    """Split the file at the page names."""
    text, at, pos = '\n' + open(path, encoding='utf-8').read(), [], 0
    for page in pages:
        m = re.compile(r'\n# ' + re.escape(page['name']) + r'[ \t]*(?=\n|$)').search(text, pos)
        if not m:
            if len(pages) == 1 and not re.search(r'\n# ', text):
                return [(page, text)]
            sys.exit(f'page title not found in the file: {page["name"]!r}')
        at.append((m.start(), m.end()))
        pos = m.end()
    ends = [a for a, _ in at[1:]] + [len(text)]
    return [(p, text[a[1]:end]) for p, a, end in zip(pages, at, ends)]


def aside(script, constants, timeout=170):
    head = ''.join(f'const {k} = {json.dumps(v, ensure_ascii=False)};\n' for k, v in constants.items())
    with tempfile.NamedTemporaryFile('w', suffix='.js', delete=False, encoding='utf-8') as f:
        f.write(head + script)
    try:
        return subprocess.run(['aside', 'repl', '--agent', 'claude-code', '--title', 'Document Writer', '--json',
                               '--file', f.name], capture_output=True, text=True, timeout=timeout,
                              stdin=subprocess.DEVNULL).stdout
    finally:
        os.remove(f.name)


def run_layout(mode, batch):
    out = aside(open(HERE + '/layout_edit.js', encoding='utf-8').read(),
                {'MODE': mode, 'WORKSPACE': WORKSPACE, 'TARGETS': batch})
    found = [json.loads(urllib.parse.unquote(x)) for x in re.findall(r'@@([^@\s"\\]+)@@', out)]
    if len(found) < len(batch):
        sys.exit('Aside returned no result for every page:\n' + out[-800:])
    return found


def same_counts(before, after):
    """Cards, tables, links and headings stay. Only the planned dividers and the dropped contents list may differ."""
    n = Counter(o['op'] for o in before['ops'])
    want = dict(before['counts'])
    want['hr'] += n['hr'] - n['drop']
    want['h'] += n['spacer'] - 2 * n['drop']
    cut = sum(1 for o in before['ops'] if o.get('cut', '').strip())
    return all(abs(want[k] - after['counts'][k]) <= (cut if k == 'bold' else 0)
               for k in want if not (k == 'bold' and n['drop']))


def layout(mode, a, parts):
    todo = [{'doc': a.doc, 'page': p['id'], 'name': p['name'], 'T': target(s)} for p, s in parts]
    size, bad = (5 if mode == 'plan' else 1), 0
    for i in range(0, len(todo), size):
        for r in run_layout(mode, todo[i:i + size]):
            b, after = r.get('before') or {}, r.get('after')
            ops, err = b.get('ops', []), list(b.get('err', []))
            print(f'{r["page"]} {r["name"][:45]}: {len(ops)} edits {dict(Counter(o["op"] for o in ops))}, '
                  f'{len(err)} mismatches', flush=True)
            for e in err[:5]:
                print('   ', e)
            if r.get('fail'):
                sys.exit('STOP: ' + r['fail'])
            if mode == 'write' and err:
                sys.exit('STOP: the live page differs from the file, nothing was written on this page')
            if mode == 'write' and ops:
                if not after or after['ops'] or after['err'] or not same_counts(b, after):
                    sys.exit('STOP: the page does not match after the reload ' + json.dumps(after)[:600])
                print('    checked after a reload: matches')
            bad += len(err)
    return bool(bad)


def fix(a, parts):
    edits = []
    for f in json.load(open(a.fixes, encoding='utf-8')):
        page = next((p for p, _ in parts if p['name'] == f['page']), None)
        if not page:
            sys.exit(f'fix names an unknown page: {f["page"]!r}')
        if '\n' in f['old'] or '\n' in f['new']:
            sys.exit(f'one fix stays inside one paragraph: {f["old"][:60]!r}')
        edits.append({'doc': a.doc, 'page': page['id'], 'has': f.get('in') or f['old'], 'sel': '' if f.get('drop') else f['old'],
                      'type': f['new'], 'mode': 'dropBlock' if f.get('drop') else ''})
    out = aside(open(HERE + '/text_edit.js', encoding='utf-8').read(), {'WORKSPACE': WORKSPACE, 'EDITS': edits})
    done = re.findall(r'(DONE|FAIL) ([^\n"]+)', out)
    for state, rest in done:
        print(state, rest[:160])
    return sum(s == 'DONE' for s, _ in done) != len(edits)


def readback(a, parts):
    saved = open(a.saved, encoding='utf-8').read()
    m = re.search(r'"(?:list|pages)":\s*', saved)
    live = {p['id']: p['content'] for p in json.JSONDecoder().raw_decode(saved[m.end():] if m else saved)[0]}

    def norm(text):
        rows = []
        for line in text.split('\n'):
            line = re.sub(r'\s+', ' ', line.replace('\xa0', ' ')).strip()
            if line and not re.fullmatch(r'#+', line):
                rows.append(re.sub(r'^(\|.*\|)$', lambda t: re.sub(r'[ -]+', '', t[1]), line))
        return rows
    bad = 0
    for page, text in parts:
        if page['id'] not in live:
            print(page['id'], 'is missing from the read-back')
            bad += 1
            continue
        diff = [x for x in difflib.unified_diff(norm(text), norm(live[page['id']]), lineterm='', n=0)
                if x[0] in '+-' and x[:3] not in ('+++', '---')]
        print(f'{page["id"]} {page["name"][:45]}: {len(diff)} lines differ')
        for x in diff[:8]:
            print('   ', x[:170])
        bad += len(diff)
    return bool(bad)


def shot(a, parts):
    os.makedirs(a.out, exist_ok=True)
    js = '''for (const page of PAGES) {
  const t = await openTab(`https://app.clickup.com/${WORKSPACE}/v/dc/${DOC}/${page}`, { waitUntil: "domcontentloaded" });
  await t.setViewportSize({ width: 1300, height: 1700 }); await sleep(10000);
  const [H, V] = await t.evaluate(() => { let e = document.querySelector('[data-test="task-editor"] .ql-editor') || document.querySelector(".ql-editor.ql-cls-checklist"); while (e && !(e.scrollHeight > e.clientHeight + 20 && /auto|scroll/.test(getComputedStyle(e).overflowY))) e = e.parentElement; window.__sc = e; return e ? [e.scrollHeight, e.clientHeight] : [0, 1]; });
  for (let y = 0; y === 0 || y < H - 200; y += V - 60) { await t.evaluate((y) => { if (window.__sc) window.__sc.scrollTop = y; }, y); await sleep(500); display(await t.screenshot()); }
  await closeTab(t);
}'''
    bad = False
    for page, _ in parts:
        out = aside(js, {'WORKSPACE': WORKSPACE, 'DOC': a.doc, 'PAGES': [page['id']]})
        images = re.findall(r'"data":\s*"([A-Za-z0-9+/=]{1000,})"', out)
        bad |= not images
        for n, data in enumerate(images):
            name = f'{a.out}/{page["id"]}-{n:02}.jpg'
            open(name, 'wb').write(base64.b64decode(data))
            print(name)
    return bad


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('action', choices=['plan', 'fix', 'write', 'readback', 'shot'])
    p.add_argument('file')
    p.add_argument('--doc', required=True)
    p.add_argument('--pages', required=True)
    p.add_argument('--only', nargs='*')
    p.add_argument('--fixes')
    p.add_argument('--saved')
    p.add_argument('--out')
    a = p.parse_args()
    if not WORKSPACE:
        p.error('no ClickUp workspace ID. Set CLICKUP_WORKSPACE_ID or fill it in local/company.md')
    need = {'fix': 'fixes', 'readback': 'saved', 'shot': 'out'}.get(a.action)
    if need and not getattr(a, need):
        p.error(f'{a.action} needs --{need}')
    parts = sections(a.file, json.load(open(a.pages, encoding='utf-8')))
    parts = [(q, s) for q, s in parts if not a.only or q['id'] in a.only]
    if a.action in ('plan', 'write'):
        return layout(a.action, a, parts)
    return {'fix': fix, 'readback': readback, 'shot': shot}[a.action](a, parts)


if __name__ == '__main__':
    sys.exit(main())
