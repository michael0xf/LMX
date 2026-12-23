#!/usr/bin/env python3
"""Checks the JSON finds of the reading subagents against the pairs (mac-haiku, 23 December 2026).

For every file in dev/k3-work/mac-haiku/finds/*.json:
  - the pair number must lie in the declared range and exist in the file's pairing;
  - the declared line ranges must match the pair's lines;
  - every non-empty quote must be a verbatim substring of the pair's text as shown by
    pair_russian.py show (multi-line units are joined with " / ");
  - pairs_read must equal the size of the range, minus the listed pairs_not_read.
Prints a report; changes nothing.

usage: python3 -B dev/k3-work/mac-haiku/check_finds.py [file.json ...]
"""
import glob
import importlib.util
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('pr', os.path.join(HERE, 'pair_russian.py'))
pr = importlib.util.module_from_spec(spec)
spec.loader.exec_module(pr)

CATEGORIES = {'meaning', 'modal', 'number', 'clause', 'term', 'order', 'borderline'}


def norm_lines(s):
    s = (s or '').strip()
    if '-' in s:
        a, b = s.split('-', 1)
        return a if a == b else '%s-%s' % (a, b)
    return s


def norm_words(text):
    '''The words of a text: line breaks and the joins " / " of multi-line units count as one space each.'''
    return ' '.join(text.replace(' / ', ' ').replace('\n', ' ').split())


def check_file(path, tables):
    with open(path, encoding='utf-8') as f:
        data = json.load(f)
    name = data['file']
    lo, hi = data['range']
    pairs = {p['n']: p for p in tables[name]}
    problems = []
    cats = {}
    for item in data.get('finds', []):
        pid = item.get('pair', '')
        if not pid.startswith('P') or not pid[1:].isdigit():
            problems.append('bad pair id %r' % pid)
            continue
        n = int(pid[1:])
        if not (lo <= n <= hi):
            problems.append('%s outside range %d-%d' % (pid, lo, hi))
        p = pairs.get(n)
        if p is None:
            problems.append('%s does not exist in %s' % (pid, name))
            continue
        en_label = norm_lines(item.get('en_lines'))
        ru_label = norm_lines(item.get('ru_lines'))
        if en_label != norm_lines(pr.label(p['en'])) or ru_label != norm_lines(pr.label(p['ru'])):
            problems.append('%s lines differ: declared EN %s RU %s, actual EN %s RU %s' % (
                pid, item.get('en_lines'), item.get('ru_lines'), pr.label(p['en']), pr.label(p['ru'])))
        en_disp = norm_words(p['en']['text']) if p['en'] else ''
        ru_disp = norm_words(p['ru']['text']) if p['ru'] else ''
        eq = item.get('en_quote', '')
        rq = item.get('ru_quote', '')
        if eq and norm_words(eq) not in en_disp:
            problems.append('%s EN quote not verbatim: %r' % (pid, eq[:80]))
        if rq and norm_words(rq) not in ru_disp:
            problems.append('%s RU quote not verbatim: %r' % (pid, rq[:80]))
        if not eq and not rq:
            problems.append('%s has no quote at all' % pid)
        cat = item.get('category', '')
        if cat not in CATEGORIES:
            problems.append('%s unknown category %r' % (pid, cat))
        cats[cat] = cats.get(cat, 0) + 1
    size = hi - lo + 1
    read = data.get('pairs_read')
    not_read = data.get('pairs_not_read', [])
    if read != size - len(not_read):
        problems.append('pairs_read %s, expected %d (range %d, not read %d)' % (
            read, size - len(not_read), size, len(not_read)))
    return {
        'path': path,
        'file': name,
        'range': [lo, hi],
        'finds': len(data.get('finds', [])),
        'categories': cats,
        'pairs_read': read,
        'not_read': not_read,
        'problems': problems,
    }


def main(argv):
    files = argv[1:] or sorted(glob.glob(os.path.join(HERE, 'finds', '*.json')))
    tables = {}
    for name in ('semantics', 'implementation'):
        pairs, _, _ = pr.build(name)
        tables[name] = pairs
    ok = True
    for path in files:
        try:
            rep = check_file(path, tables)
        except Exception as e:  # report and go on with the other files
            print('%s: cannot check: %s' % (path, e))
            ok = False
            continue
        print('== %s' % os.path.basename(path))
        print('   range %d-%d, pairs_read %s, finds %d, categories %s' % (
            rep['range'][0], rep['range'][1], rep['pairs_read'], rep['finds'], rep['categories']))
        if rep['not_read']:
            print('   not read: %s' % '; '.join(rep['not_read']))
        for pmsg in rep['problems']:
            print('   PROBLEM: %s' % pmsg)
            ok = False
        if not rep['problems']:
            print('   all quotes verbatim, lines match, counts match')
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main(sys.argv))
