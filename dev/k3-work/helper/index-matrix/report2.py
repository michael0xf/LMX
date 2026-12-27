#!/usr/bin/env python3
"""report2.py RESULTS EXPECT OUT (helper, 27 December 2026): the WRONG rows of a batch of the index matrix, read against the expectation of each row.

RESULTS is the acceptance's results.tsv (copied); EXPECT is the expect.tsv that mkix2.py wrote (name, holder, pointer, target, act, index, expected).
Verdicts (opus and the book, 27 December):
  REFUSE rows: a refusal at translation (exit 11, or any refusal named by the tool) or a stop by words with exit 16 is right; a run that returns 0
           or another exit that is no stop, a fall (a core dump: 134 or 139) or C that does not build is WRONG.
  VALUE rows: a run that returns 0 is right (the program checks its value); anything else is WRONG.
The class `words then core dump` (the stop prints words and then ends by a core dump, 134, instead of exit 16) is WRONG and is named as such."""
import os
import re
import sys

RESULTS, EXPECT, OUT = sys.argv[1:4]


def read_rows(path):
    rows = {}
    for line in open(path, encoding='utf-8'):
        line = line.rstrip('\n')
        parts = line.split('\t', 1)
        if len(parts) == 2 and not line.startswith('#'):
            rows[parts[0]] = parts[1].strip()
    return rows


def expectations(path):
    out = {}
    lines = open(path, encoding='utf-8').read().split('\n')
    for line in lines[1:]:
        cells = line.split('\t')
        if len(cells) == 7:
            out[cells[0]] = {'holder': cells[1], 'pointer': cells[2], 'target': cells[3], 'act': cells[4], 'index': cells[5], 'expected': cells[6]}
    return out


def verdict(expected, cls):
    if cls.startswith('REFUSED'):
        return 'right', 'refused at translation'
    if cls.startswith('TCC'):
        return 'WRONG', 'C does not build'
    if cls == 'PASS':
        return ('right', 'value right') if expected == 'VALUE' else ('WRONG', 'silent accept: ran and returned 0')
    m = re.search(r'exit (\d+)', cls)
    if m and m.group(1) == '16':
        return 'right', 'stopped by words (16)' if expected == 'REFUSE' else ('WRONG', 'stop 16 where a value was expected')
    if m and m.group(1) in ('134', '139'):
        return 'WRONG', f'exit {m.group(1)}: a fall or a core dump' + (' after words' if 'words' in cls else '')
    if m:
        return 'WRONG', f'exit {m.group(1)}'
    return 'WRONG', cls


results = read_rows(RESULTS)
expect = expectations(EXPECT)
counts = {}
wrong = []
for name, e in expect.items():
    cls = results.get(name, 'NO RESULT')
    kind, why = verdict(e['expected'], cls)
    counts[kind] = counts.get(kind, 0) + 1
    if kind == 'WRONG':
        wrong.append((name, e, cls, why))
lines = ['# Index matrix, second batch: the WRONG rows', '',
         f'Rows: {len(expect)}; right: {counts.get("right", 0)}; WRONG: {counts.get("WRONG", 0)}.', '']
for name, e, cls, why in wrong:
    lines += [f'## {name}', '', f'Expected: {e["expected"]}. Holder {e["holder"]}, pointer {e["pointer"]}, target {e["target"]}, act {e["act"]}, index {e["index"]}.',
              f'Observed: {cls}. ({why})', '']
with open(OUT, 'w', encoding='utf-8', newline='\n') as f:
    f.write('\n'.join(lines) + '\n')
print(f'{OUT}: rows {len(expect)}, WRONG {len(wrong)}, right {counts.get("right", 0)}')
