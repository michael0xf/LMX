#!/usr/bin/env python3
"""Compose RUSSIAN-PAIRS.md from the verified finds of the reading subagents (mac-haiku, 23 December 2026).

The finds of LMX_semantics pairs 351-1866 come from the five files finds/semantics-*.json; the finds of
kernel-implementation pairs 1-318 come from finds/implementation-1-318.json. Pair numbers repeat between the two
documents, so the kernel-implementation finds carry the prefix K (K0015), and the semantics finds keep P (P0352).
The finds already in RUSSIAN-PAIRS.md (pairs 1-350) stay as they are, above the new sections.

Run from this folder:  python3 -B compose_pairs.py          (writes RUSSIAN-PAIRS.md)
                       python3 -B compose_pairs.py --check  (checks only, writes nothing)
"""
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
PAIRS = HERE / 'RUSSIAN-PAIRS.md'
MARK = '<!-- finds are added above this line -->'
SEMANTICS = [
    ('finds/semantics-351-650.json', 351, 650),
    ('finds/semantics-651-950.json', 651, 950),
    ('finds/semantics-951-1250.json', 951, 1250),
    ('finds/semantics-1251-1550.json', 1251, 1550),
    ('finds/semantics-1551-1866.json', 1551, 1866),
]
IMPLEMENTATION = ('finds/implementation-1-318.json', 1, 318)


def number(pair):
    return int(pair[1:])


def entry(prefix, f):
    """One find in the format of the file: heading, EN and RU quotes, the difference, category and book."""
    num = number(f['pair'])
    label = 'K%04d' % num if prefix == 'K' else 'P%04d' % num
    head = '### %s · EN %s · RU %s · %s / %s (%s)' % (
        label, f['en_lines'], f['ru_lines'], f['en_quote'], f['ru_quote'], f['category'])
    lines = [
        head,
        '- EN: "%s"' % f['en_quote'],
        '- RU: "%s"' % f['ru_quote'],
        '- Difference: %s' % f['difference'],
    ]
    if f.get('book'):
        lines.append('- Book: %s' % f['book'])
    return '\n'.join(lines) + '\n'


def load(path):
    data = json.loads((HERE / path).read_text(encoding='utf-8'))
    finds = sorted(data['finds'], key=lambda f: number(f['pair']))
    return data, finds


def build():
    text = PAIRS.read_text(encoding='utf-8')
    head, sep, tail = text.partition(MARK)
    if not sep:
        raise SystemExit('marker not found in RUSSIAN-PAIRS.md')
    if '## Finds — LMX_semantics, pairs 351–1866' in head:
        raise SystemExit('the sections are already in the file: restore the file before composing again')
    sections = []
    counts = {}
    sem_total = 0
    sem_section = ['## Finds — LMX_semantics, pairs 351–1866', '']
    for path, lo, hi in SEMANTICS:
        data, finds = load(path)
        if data['range'] != [lo, hi] or data['pairs_not_read']:
            raise SystemExit('%s: range or unread pairs do not match' % path)
        for f in finds:
            sem_section.append(entry('P', f))
        sem_total += len(finds)
    counts['semantics'] = sem_total
    impl_path, lo, hi = IMPLEMENTATION
    data, finds = load(impl_path)
    if data['range'] != [lo, hi] or data['pairs_not_read']:
        raise SystemExit('%s: range or unread pairs do not match' % impl_path)
    impl_section = ['## Finds — kernel-implementation, pairs 1–318', '']
    for f in finds:
        impl_section.append(entry('K', f))
    counts['implementation'] = len(finds)
    new_text = '\n'.join(sem_section) + '\n' + '\n'.join(impl_section) + '\n'
    # the status line: everything read, the number of finds
    old_read = re.search(r'^Read so far: .*$', head, flags=re.M)
    if not old_read:
        raise SystemExit('the "Read so far" line is missing')
    status = ('Read: all 1866 pairs of LMX_semantics (P0001–P1866) and all 318 pairs of kernel-implementation '
              '(K0001–K0318). Finds: %d in LMX_semantics (P) and %d in kernel-implementation (K), plus the finds '
              'of pairs 1–350 below.' % (counts['semantics'], counts['implementation']))
    head = head[:old_read.start()] + status + head[old_read.end():]
    return head + new_text + sep + tail, counts, finds_check(new_text)


def finds_check(new_text):
    """Every find's two quotes appear verbatim in the composed text."""
    problems = []
    for path, _lo, _hi in SEMANTICS + [IMPLEMENTATION]:
        data, finds = load(path)
        for f in finds:
            if f['en_quote'] not in new_text or f['ru_quote'] not in new_text:
                problems.append(f['pair'] + ' quote missing')
    return problems


def main():
    check_only = '--check' in sys.argv
    text, counts, problems = build()
    if problems:
        raise SystemExit('; '.join(problems[:12]))
    print('semantics finds: %d; kernel-implementation finds: %d; quotes: all present' % (
        counts['semantics'], counts['implementation']))
    if not check_only:
        PAIRS.write_text(text, encoding='utf-8')
        print('wrote %s' % PAIRS)


if __name__ == '__main__':
    main()
