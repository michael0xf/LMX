#!/usr/bin/env python3
# books_classes.py OUT.tsv STATEMENTS.tsv REPORT.md ROWS.tsv (helper, 28 December 2026; opus: "the count by class against expected, and the rows that differ
# from 227's column by name: every one either the new exit value (right) or a fault").
# OUT.tsv: name, DIRECT (the translator's road: the root calls Probe\run()), LETTER (the interpreter's road: the on-demand interpreter gets the message).
# STATEMENTS.tsv: expected (column 7) and the 227 results of the two roads: translator (8) = DIRECT, interpreter (9) = LETTER.
# Answers: an integer (the exit value of the program); `Tool 11` or `Tool 15` (the tool refused by words); `Tool 9`, `Tool 13` (the tool failed);
# `TinyCC n` (the C did not build); `собран без запуска` (built, not run: a refusal expected); `нет ответа …` (no answer: the interpreter's call was not made,
# that is its refusal by words); `LMX signal n` (the program crashed); `Tool timeout`, `timeout` (a stage ran out of time).
import csv
import re
import sys
from collections import Counter

OUT, TABLE, REPORT, ROWS = sys.argv[1:5]


def parse(answer):
    s = answer.strip()
    m = re.match(r'^(-?\d+)(\s|$)', s)
    if m:
        return ('value', int(m.group(1)))
    if s.startswith('нет ответа'):
        return ('no-answer', None)
    m = re.match(r'^Tool (\d+)', s)
    if m:
        return ('refused', None) if m.group(1) in ('11', '15') else ('tool-error', int(m.group(1)))
    if 'timeout' in s:
        return ('timeout', None)
    if s.startswith('TinyCC'):
        return ('tinycc', None)
    if s.startswith('собран без запуска'):
        return ('built', None)
    if s.startswith('LMX signal'):
        return ('signal', None)
    if s.startswith('not prepared'):
        return ('not-prepared', None)
    return ('other', s[:60])


def expected_of(text):
    t = text.strip()
    if t.startswith('отказ'):
        return ('refusal', None)
    if t.lstrip('-').isdigit():
        return ('value', int(t))
    return ('text', t)


def verdict(exp, got):
    """the class of one answer against the expectation: right, or the kind of fault"""
    if exp[0] == 'value':
        if got[0] == 'value':
            return 'right: value = expected' if got[1] == exp[1] else 'FAULT: value differs from expected'
        if got[0] in ('refused', 'no-answer'):
            return 'FAULT: refused where a value is expected'
        if got[0] in ('tinycc', 'tool-error', 'built'):
            return 'FAULT: no value where a value is expected (%s)' % got[0]
        if got[0] in ('signal', 'timeout'):
            return 'FAULT: %s where a value is expected' % got[0]
        return 'FAULT: other'
    if exp[0] == 'refusal':
        if got[0] in ('refused', 'no-answer'):
            return 'right: refused as expected'
        if got[0] == 'value':
            return 'FAULT: a value where a refusal is expected'
        if got[0] == 'built':
            return 'FAULT: built where a refusal is expected'
        if got[0] in ('tinycc', 'tool-error', 'signal', 'timeout'):
            return 'FAULT: %s where a refusal is expected' % got[0]
        return 'FAULT: other'
    return 'by hand: text expectation'


def short(answer):
    return answer.strip()[:58]


table = list(csv.reader(open(TABLE, encoding='utf-8'), delimiter='\t'))
data = table[1:]
rows = [r for r in data if len(r) > 9 and r[5] != '-']
out = [l.rstrip('\n').split('\t') for l in open(OUT, encoding='utf-8') if l.strip()]
if len(out) != len(rows) or any(o[0] != r[5] for o, r in zip(out, rows)):
    print('the rows of out and the table differ', file=sys.stderr)
    sys.exit(2)

counts = {'DIRECT': Counter(), 'LETTER': Counter()}
changed = []
for o, r in zip(out, rows):
    name, direct, letter = o[0], o[1], o[2]
    exp = expected_of(r[7])
    for road, new, old in (('DIRECT', direct, r[8]), ('LETTER', letter, r[9])):
        v_new = verdict(exp, parse(new))
        counts[road][v_new] += 1
        if parse(new) != parse(old):
            v_old = verdict(exp, parse(old))
            if v_old.startswith('right') and v_new.startswith('FAULT'):
                tag = 'REGRESSION: 227 was right, now a fault'
            else:
                tag = v_new
            changed.append((name, road, r[7].strip(), short(old), short(new), tag))

with open(ROWS, 'w', encoding='utf-8', newline='\n') as f:
    f.write('name\troad\texpected\t227\tnew\tverdict\n')
    for c in changed:
        f.write('\t'.join(c) + '\n')

with open(REPORT, 'w', encoding='utf-8', newline='\n') as f:
    f.write('# Book statements: 710 rows, by class against expected, and the rows that differ from 227 (helper, 28 December 2026)\n\n')
    f.write('out.tsv: DIRECT = the translator (the root calls Probe\\run()), LETTER = the interpreter (the on-demand interpreter gets the message).\n')
    f.write('227 = the columns translator (DIRECT) and interpreter (LETTER) of STATEMENTS.tsv. "right" = the new answer agrees with expected.\n\n')
    for road in ('DIRECT', 'LETTER'):
        f.write('## %s, all rows (%d)\n\n' % (road, sum(counts[road].values())))
        for k, n in sorted(counts[road].items(), key=lambda kv: -kv[1]):
            f.write('- %s: %d\n' % (k, n))
        f.write('\n')
    f.write('## Rows that differ from 227 (%d of 1420 road answers)\n\n' % len(changed))
    tags = Counter(c[5] for c in changed)
    for k, n in tags.most_common():
        f.write('- %s: %d\n' % (k, n))
    f.write('\n| name | road | expected | 227 | new | verdict |\n|---|---|---|---|---|---|\n')
    for c in changed:
        if not c[5].startswith('right'):
            f.write('| %s | %s | %s | %s | %s | %s |\n' % c)
print('DIRECT', dict(counts['DIRECT']))
print('LETTER', dict(counts['LETTER']))
print('changed', len(changed), 'non-right', sum(1 for c in changed if not c[5].startswith('right')))
