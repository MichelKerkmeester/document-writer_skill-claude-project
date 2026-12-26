#!/usr/bin/env python3
"""Self-check of this repository: scripts, templates, skill and Project parity, links and private text.

Usage: python3 benchmark/run_checks.py
Exit 0 when clean, 1 on a finding.
"""
import json
import os
import re
import subprocess
import sys
import tempfile
import urllib.parse

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKILL = os.path.join(ROOT, 'sk-document-writer')
KNOWLEDGE = os.path.join(ROOT, 'claude project', 'knowledge')
FIXTURES = os.path.join(ROOT, 'benchmark', 'fixtures')
PAIRS = {
    'Assets - Before and After Examples': 'assets/examples/before-after-examples.md',
    'Assets - Wiki Template': 'assets/templates/wiki-template.md',
    'Assets - Wiki Example': 'assets/examples/wiki-example.md',
    'Assets - Role Page Template': 'assets/templates/role-page-template.md',
    'Assets - Role Page Example': 'assets/examples/role-page-example.md',
    'Assets - Language Templates - NL': 'assets/languages/templates-nl.md',
    'Assets - Language Templates - DE': 'assets/languages/templates-de.md',
    'Assets - Language Templates - FR': 'assets/languages/templates-fr.md',
    'Assets - Language Templates - ES': 'assets/languages/templates-es.md',
    'Assets - Language Templates - IT': 'assets/languages/templates-it.md',
    'Assets - Language Templates - PT': 'assets/languages/templates-pt.md',
    'Assets - Playbook Template': 'assets/templates/playbook-template.md',
    'Assets - Playbook Example': 'assets/examples/playbook-example.md',
    'Assets - Research Summary Template': 'assets/templates/research-summary-template.md',
    'Assets - Research Summary Example': 'assets/examples/research-summary-example.md',
    'Assets - Dictionary Template': 'assets/templates/dictionary-template.md',
    'Assets - Dictionary Example': 'assets/examples/dictionary-example.md',
    'Assets - Update Page Template': 'assets/templates/update-page-template.md',
    'Assets - Update Page Example': 'assets/examples/update-page-example.md',
    'Rules - Conciseness': 'references/rules/conciseness.md',
    'Rules - Human Voice - DE': 'references/human-voice/human-voice-de.md',
    'Rules - Human Voice - ES': 'references/human-voice/human-voice-es.md',
    'Rules - Human Voice - FR': 'references/human-voice/human-voice-fr.md',
    'Rules - Human Voice - IT': 'references/human-voice/human-voice-it.md',
    'Rules - Human Voice - NL': 'references/human-voice/human-voice-nl.md',
    'Rules - Human Voice - PT': 'references/human-voice/human-voice-pt.md',
    'Rules - Human Voice Core': 'references/human-voice/hvr-core.md',
    'Rules - Layout': 'references/modes/layout-rules.md',
    'Rules - Sources': 'references/modes/source-rules.md',
    'System - Writing Guide': 'references/modes/writing-guide.md',
}
# The Project names documents where the skill names files. Only these words may differ.
WORDS = [
    ('the company document or a connected source folder', 'the company file or a source folder it names'),
    ('company document can', 'company file can'),
    ('the company document names', 'the company file names'),
    ('the company document gives', 'the company file gives'),
    ('Compare the result with the original, paragraph by paragraph, before you deliver. Say in the reply that you '
     'compared it by reading, because a Project has no check script.',
     '`scripts/check_doc.py` proves it. A finding means the work is not done.'),
]
PRIVATE_PATHS = re.compile(r'^(local/|SYNC\.md$|claude project/knowledge/Document Writer - (Local|Context) - )')
WORKSPACE = re.compile(r'\bt?90\d{9}\b')


def read(path):
    with open(path, encoding='utf-8') as handle:
        return handle.read()


def run(script, *args):
    return subprocess.run([sys.executable, os.path.join(SKILL, 'scripts', script), *args], capture_output=True, text=True)


def body(text):
    return re.sub(r'\A---\n.*?\n---\n\n?', '', text, flags=re.S).strip()


def check_scripts():
    with tempfile.TemporaryDirectory() as folder:
        for name in ('old-wiki.md', 'typo-page.md', 'refine-page.md', 'upload-page.md', 'dictionary.md',
                     'large-old-wiki.md', 'large-playbook.md', 'large-refine-page.md', 'large-dictionary.md'):
            extra = ['--dictionary'] if name.endswith('dictionary.md') else []
            source, new = os.path.join(FIXTURES, name), os.path.join(folder, name)
            run('format_doc.py', source, new, *extra)
            result = run('check_doc.py', new, '--original', source, *extra)
            if result.returncode:
                yield f'{name}: formatting is not clean: {result.stdout.strip()[-200:]}'
            changed = os.path.join(folder, 'changed-' + name)
            with open(changed, 'w', encoding='utf-8') as handle:
                handle.write(re.sub(r'\b(the|test|Two)\b', 'changedword', read(new), count=1))
            if not run('check_doc.py', changed, '--original', source, *extra).returncode:
                yield f'{name}: a changed word was not caught'


def check_templates():
    """The finished page in each template and full example follows the layout rules it teaches."""
    assets = os.path.join(SKILL, 'assets')
    names = sorted(f'templates/{n}' for n in os.listdir(os.path.join(assets, 'templates')))
    names += sorted(f'examples/{n}' for n in os.listdir(os.path.join(assets, 'examples')) if n.endswith('-example.md'))
    names += sorted(f'languages/{n}' for n in os.listdir(os.path.join(assets, 'languages')))
    with tempfile.TemporaryDirectory() as folder:
        for name in names:
            pages = re.findall(r'```markdown\n(.*?)```', read(os.path.join(assets, name)), re.S)
            # A language file holds one finished page per document type, and every other file ends on its finished page.
            wanted = {'examples': 1, 'languages': 6}.get(name.split('/')[0], 2)
            if len(pages) != wanted:
                yield f'{name}: needs {wanted} page(s) in markdown, found {len(pages)}'
                continue
            for number, finished in enumerate(pages if name.startswith('languages/') else pages[-1:], 1):
                page = os.path.join(folder, f'{number}-{os.path.basename(name)}')
                with open(page, 'w', encoding='utf-8') as handle:
                    handle.write(finished)
                result = run('check_doc.py', page)
                if result.returncode:
                    yield f'{name}: finished page {number} is not clean: {result.stdout.strip()[-300:]}'


def check_language():
    """The output language rule: English by default, and one question when a request and its text differ.

    Format and Refine keep the language of the document, so the fixtures run with that expectation.
    """
    script = os.path.join(ROOT, 'benchmark', 'language', 'language_switch.py')
    result = subprocess.run([sys.executable, script, '--edits-keep'], capture_output=True, text=True)
    if result.returncode:
        yield (result.stdout + result.stderr).strip()[-600:]


def check_parity():
    for name, path in PAIRS.items():
        project = body(read(os.path.join(KNOWLEDGE, f'Document Writer - {name}.md')))
        for ours, theirs in WORDS:
            project = project.replace(ours, theirs)
        if project != body(read(os.path.join(SKILL, path))):
            yield f'{name}: the Project copy differs from {path}'
    kernel = re.search(r'v([\d.]+)$', read(os.path.join(ROOT, 'claude project', 'Custom Instructions.md')).split('\n')[0])
    skill = re.search(r'^version: ([\d.]+)$', read(os.path.join(SKILL, 'SKILL.md')), re.M)
    line = f'Project kernel v{kernel.group(1)}, Skill v{skill.group(1)} aligned'
    if line not in read(os.path.join(ROOT, 'claude project', 'README.md')):
        yield f'claude project/README.md does not say "{line}"'
    if not os.path.exists(os.path.join(SKILL, 'changelog', f'v{skill.group(1)}.md')):
        yield f'no changelog entry for v{skill.group(1)}'


def public_files():
    """Every file git publishes: tracked or new, and not ignored."""
    listed = subprocess.run(['git', '-C', ROOT, 'ls-files', '-z', '-co', '--exclude-standard'], capture_output=True, text=True)
    names = [n for n in listed.stdout.split('\0') if n and os.path.isfile(os.path.join(ROOT, n))]
    # In a repository that also keeps the private files, those are skipped here by their path.
    outer = subprocess.run(['git', '-C', ROOT, 'rev-parse', '--show-prefix'], capture_output=True, text=True).stdout.strip()
    return [n for n in names if not (outer and PRIVATE_PATHS.match(n))]


def bundled_folders():
    """The folders vendor.json lists. They are copies of public skills and are changed only at their source."""
    return tuple(f'{package["local_path"]}/' for package in json.loads(read(os.path.join(ROOT, 'vendor.json')))['packages'])


def check_bundled():
    """Every bundled skill still equals the version vendor.json pins."""
    script = os.path.join(ROOT, 'scripts', 'vendor-sync.py')
    result = subprocess.run([sys.executable, script, 'status', '--local'], capture_output=True, text=True)
    if result.returncode:
        yield (result.stdout + result.stderr).strip()[-600:]


def check_links(names):
    for name in names:
        if not name.endswith('.md') or '/fixtures/' in name:
            continue
        text = re.sub(r'```.*?```', '', read(os.path.join(ROOT, name)), flags=re.S)
        for link in re.findall(r'\]\(([^)\s]+)\)', text):
            target = urllib.parse.unquote(link.split('#')[0])
            if target and not re.match(r'[a-z]+:', target) and '...' not in target:
                if not os.path.exists(os.path.normpath(os.path.join(ROOT, os.path.dirname(name), target))):
                    yield f'{name}: broken link {link}'


def check_private(names):
    listed = os.path.join(ROOT, 'local', 'private-words.txt')
    words = [w.strip() for w in read(listed).split('\n') if w.strip()] if os.path.exists(listed) else []
    pattern = re.compile('|'.join(re.escape(w) for w in words), re.I) if words else None
    for name in names:
        if PRIVATE_PATHS.match(name):
            yield f'{name}: a private file is published'
        if pattern and pattern.search(name):
            yield f'{name}: the file name holds a private word'
        try:
            text = read(os.path.join(ROOT, name))
        except UnicodeDecodeError:
            continue
        for number, line in enumerate(text.split('\n'), 1):
            hit = WORKSPACE.search(line) or (pattern and pattern.search(line))
            if hit:
                yield f'{name}:{number}: private text "{hit.group(0)}"'


def main():
    names, failed = public_files(), 0
    own = [n for n in names if not n.startswith(bundled_folders())]
    for title, findings in (('Scripts', check_scripts()), ('Templates', check_templates()), ('Output language', check_language()),
                            ('Skill and Project', check_parity()),
                            ('Links', check_links(own)), ('Private text', check_private(own)),
                            ('Bundled skills', check_bundled())):
        found = list(findings)
        failed += len(found)
        print(f'{title}: ' + ('ok' if not found else f'{len(found)} finding(s)'))
        for finding in found:
            print('  ' + finding)
    print(f'{len(own)} public files checked, {len(names) - len(own)} more in bundled skills')
    return 1 if failed else 0


if __name__ == '__main__':
    sys.exit(main())
