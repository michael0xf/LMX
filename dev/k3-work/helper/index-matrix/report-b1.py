#!/usr/bin/env python3
"""report-b1.py RESULTS PROGRAMS OUT (helper, 27 December 2026): the WRONG rows of a batch of the index matrix.

The rule (opus, 27 December): for a bare `@` over an Array, a refusal at translation or a stop by words with exit 16 is right. A value (a silent
accept: exit 0), a fall (a core dump: exit 134 or 139), another exit that is no stop, or C that does not build (TCC) is WRONG.
RESULTS is the acceptance's results.tsv (copied); PROGRAMS is the folder of the batch's programs; OUT is the report in Markdown."""
import os
import re
import sys

RESULTS, PROGRAMS, OUT = sys.argv[1:4]


def verdict(cls):
    if cls.startswith('REFUSED'):
        return 'right', 'refused at translation'
    if cls == 'PASS':
        return 'WRONG', 'silent accept: ran and returned 0'
    if cls.startswith('TCC'):
        return 'WRONG', 'C does not build'
    m = re.search(r'exit (\d+)', cls)
    if m and m.group(1) == '16':
        return 'right', 'stopped by words (16)'
    if m:
        return 'WRONG', f'exit {m.group(1)}: a core dump or another exit, not the stop 16'
    return 'WRONG', cls


rows = []
for line in open(RESULTS, encoding='utf-8'):
    line = line.rstrip('\n')
    parts = line.split('\t', 1)
    if len(parts) == 2 and parts[0].startswith('ix_'):
        rows.append((parts[0], parts[1].strip()))

wrong = []
counts = {}
for name, cls in rows:
    kind, why = verdict(cls)
    counts[kind] = counts.get(kind, 0) + 1
    if kind == 'WRONG':
        wrong.append((name, cls, why))

lines = ['# Index matrix, batch 1 (bare `@` over [6]int): the WRONG rows', '',
         f'Rows: {len(rows)}; right: {counts.get("right", 0)}; WRONG: {counts.get("WRONG", 0)}.',
         'The rule (opus, 27 December): for a bare `@` over an Array, a refusal at translation or a stop by words with exit 16 is right;',
         'a value, a fall (a core dump), or C that does not build is WRONG. Where a fall printed words first, the words are on the case run.err.', '']
for name, cls, why in wrong:
    path = os.path.join(PROGRAMS, name + '.lm2')
    text = open(path, encoding='utf-8').read().rstrip('\n') if os.path.exists(path) else '(program missing)'
    lines += [f'## {name}', '', f'Verdict: WRONG. Observed: {cls}. ({why})', '', '```', text, '```', '']
with open(OUT, 'w', encoding='utf-8', newline='\n') as f:
    f.write('\n'.join(lines) + '\n')
print(f'{OUT}: rows {len(rows)}, WRONG {len(wrong)}, right {counts.get("right", 0)}')
