#!/usr/bin/env python3
# books_diff.py BASE.tsv NEW.tsv STATEMENTS.tsv REPORT.md (helper, 28 December 2026; opus: "take as the base a run of the books by the tool of 227, not the column
# of STATEMENTS.tsv; only the DIFFERENCES between the two runs matter"). BASE: out.tsv of the tool of 227 (/home/mtk/k3-tool); NEW: out.tsv of the candidate.
# For each program and road (DIRECT = the translator, LETTER = the interpreter) whose answer differs between the two runs, the report lists the two answers
# and the expected value (STATEMENTS.tsv column 7), so that the reader sees whether the difference is the new exit value (right: the new answer equals
# expected) or a fault (the new answer differs from expected while the base equals it, or both differ). The expected values of the table are read as they
# stand; the rows named by opus as old (g0596/01b, g0690/01a: length counts every cell) are marked by hand in the report.
import csv
import re
import sys
from collections import Counter

BASE, NEW, TABLE, REPORT = sys.argv[1:5]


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
    return ('other', s[:60])


def expected_of(text):
    t = text.strip()
    if t.startswith('отказ'):
        return ('refusal', None)
    if t.lstrip('-').isdigit():
        return ('value', int(t))
    return ('text', t)


def right(exp, got):
    if exp[0] == 'value':
        return got[0] == 'value' and got[1] == exp[1]
    if exp[0] == 'refusal':
        return got[0] in ('refused', 'no-answer')
    return None


table = list(csv.reader(open(TABLE, encoding='utf-8'), delimiter='\t'))
rows = [r for r in table[1:] if len(r) > 9 and r[5] != '-']
base = [l.rstrip('\n').split('\t') for l in open(BASE, encoding='utf-8') if l.strip()]
new = [l.rstrip('\n').split('\t') for l in open(NEW, encoding='utf-8') if l.strip()]
if not (len(base) == len(new) == len(rows)):
    print('row counts differ: base %d, new %d, table %d' % (len(base), len(new), len(rows)), file=sys.stderr)
    sys.exit(2)
if any(b[0] != n[0] or n[0] != r[5] for b, n, r in zip(base, new, rows)):
    print('the names of the three lists differ', file=sys.stderr)
    sys.exit(2)

diff = []
tally = Counter()
for b, n, r in zip(base, new, rows):
    exp = expected_of(r[7])
    for road, ba, na in (('DIRECT', b[1], n[1]), ('LETTER', b[2], n[2])):
        if parse(ba) == parse(na):
            continue
        rb, rn = right(exp, parse(ba)), right(exp, parse(na))
        if rn is True and rb is not True:
            verdict = 'new is right (equals expected; the base did not)'
        elif rn is True and rb is True:
            verdict = 'both right (the answers differ in form)'
        elif rb is True and rn is not True:
            verdict = 'FAULT: the base was right, the new is not'
        elif rn is None:
            verdict = 'by hand: text expectation'
        else:
            verdict = 'both not right (check by hand)'
        tally[verdict] += 1
        diff.append((r[5], road, r[7].strip(), ba.strip()[:60], na.strip()[:60], verdict))

with open(REPORT, 'w', encoding='utf-8', newline='\n') as f:
    f.write('# Books: the differences between the tool of 227 and the candidate (helper, 28 December 2026)\n\n')
    f.write('BASE = the tool of 227 (/home/mtk/k3-tool), NEW = the candidate. Rows whose answer is the same on both roads are not listed.\n\n')
    f.write('Rows that differ: %d (of %d road answers)\n\n' % (len(diff), 2 * len(rows)))
    for k, n in tally.most_common():
        f.write('- %s: %d\n' % (k, n))
    f.write('\n| name | road | expected | base 227 | new | verdict |\n|---|---|---|---|---|---|\n')
    for d in diff:
        f.write('| %s | %s | %s | %s | %s | %s |\n' % d)
print('differences:', len(diff), dict(tally))
