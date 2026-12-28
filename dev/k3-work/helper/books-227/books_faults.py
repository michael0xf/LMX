#!/usr/bin/env python3
# books_faults.py BASE.tsv CAND.tsv STATEMENTS.tsv REPORT.md (helper, 28 December 2026; finder: "11 rows of 01a read Tool timeout on both roads and the report
# does not show them, because they match 227; opus's 229 needs every row that is not right on both trees, not only the differences").
# Every row of the table of statements (program column 6, expected column 8) is classed on each tree and each road against its expected value:
#   right    - a value equal to the expected value, or a refusal where a refusal is expected;
#   wrong    - a value other than the expected one, a value where a refusal is expected, or no value where a value is expected;
#   timeout  - the answer "Tool timeout" (the books check ran out of time: see the report for the limit the check uses);
#   other    - any other answer (built without running, a crash, a tool error) against an expected value;
#   text     - the expected column is a sentence, not a value: not judged here, listed for a hand check.
# The report lists every row where at least one tree is not right, in three groups: wrong on both trees; wrong only on the candidate (a regression
# against 227); wrong only on 227 (fixed on the candidate). A value in the first token is the value; a refusal is an answer that starts "Tool 9", "Tool 11",
# "Tool 15" or "нет ответа"; a timeout is "Tool timeout". The two answers of a row are DIRECT (the translator) and LETTER (the interpreter).
import csv
import re
import sys
from collections import Counter

BASE, CAND, TABLE, REPORT = sys.argv[1:5]

REFUSAL_TOOL = ('Tool 9', 'Tool 11', 'Tool 15')


def answer_class(text):
    s = text.strip()
    # a row that waits for the library beside it and the list by its path (229; opus, 28 December): neither right nor wrong
    if s.startswith('needs the library beside it'):
        return ('pending', None)
    if s.startswith('Tool timeout'):
        return ('timeout', None)
    # the DIRECT road of a refusal row: the translator accepted it, the C build worked, the binary was not run (books/check.py line 95):
    # a status of the build, not a verdict; for an interpreter-only refusal it is right (compiled code does not check an index, 16.1)
    if s.startswith('собран без запуска'):
        return ('built', None)
    # a run-time refusal of the interpreter: the thread stops with its message after the value 0 (LMX_semantics: a thread that stops)
    if 'Thread stops' in s:
        return ('refusal', 'Thread stops')
    m = re.match(r'^(-?\d+)(\s|$|\u00b7)', s)
    if m:
        return ('value', int(m.group(1)))
    for prefix in REFUSAL_TOOL:
        if s.startswith(prefix):
            return ('refusal', s[:40])
    if s.startswith('нет ответа'):
        return ('refusal', 'нет ответа')
    return ('other', s[:60])


def expected_class(text):
    t = text.strip()
    if re.match(r'^-?\d+$', t):
        return ('value', int(t))
    if t.startswith('отказ'):
        return ('refusal', None)
    return ('text', t)


def judge(exp, got):
    # right | wrong-value (a value that is not the expected one, or a value where a refusal is expected) |
    # refused (a refusal where a value is expected: the tool does not write the form yet) | timeout | other | text
    if exp[0] == 'text':
        return 'text'
    if exp[0] == 'refusal' and got[0] == 'built':
        return 'built'
    if exp[0] == 'value':
        if got[0] == 'value':
            return 'right' if got[1] == exp[1] else 'wrong-value'
        if got[0] == 'refusal':
            return 'refused'
        return got[0]
    if got[0] == 'refusal':
        return 'right'
    if got[0] == 'value':
        return 'wrong-value'
    return got[0]


table = list(csv.reader(open(TABLE, encoding='utf-8'), delimiter='\t'))
rows = [r for r in table[1:] if len(r) > 11 and r[5] not in ('', '-')]
base = [l.rstrip('\n').split('\t') for l in open(BASE, encoding='utf-8') if l.strip()]
cand = [l.rstrip('\n').split('\t') for l in open(CAND, encoding='utf-8') if l.strip()]
if not (len(base) == len(cand) == len(rows)):
    print('row counts differ: base %d, cand %d, table %d' % (len(base), len(cand), len(rows)), file=sys.stderr)
    sys.exit(2)
for b, c, r in zip(base, cand, rows):
    if not (b[0] == c[0] == r[5]):
        print('names differ at %s / %s / %s' % (b[0], c[0], r[5]), file=sys.stderr)
        sys.exit(2)

tally = Counter()
both, cand_only, base_only, text_rows, pending = [], [], [], [], []
for b, c, r in zip(base, cand, rows):
    exp = expected_class(r[7])
    if exp[0] == 'text':
        text_rows.append((r[5], r[7].strip()))
        continue
    verdicts = {}
    for road, bi, ci in (('DIRECT', 1, 1), ('LETTER', 2, 2)):
        bv = judge(exp, answer_class(b[bi]))
        cv = judge(exp, answer_class(c[ci]))
        verdicts[road] = (bv, cv, b[bi].strip(), c[ci].strip())
        tally[('base', road, bv)] += 1
        tally[('cand', road, cv)] += 1
    bad_base = any(v[0] not in ('right', 'pending') for v in verdicts.values())
    bad_cand = any(v[1] not in ('right', 'pending') for v in verdicts.values())
    if bad_base and bad_cand:
        both.append((r[5], r[7].strip(), verdicts))
    elif bad_cand:
        cand_only.append((r[5], r[7].strip(), verdicts))
    elif bad_base:
        base_only.append((r[5], r[7].strip(), verdicts))
    elif any(v[0] == 'pending' or v[1] == 'pending' for v in verdicts.values()):
        pending.append((r[5], r[7].strip(), verdicts))

def cell(text):
    return text.replace('|', '/')[:90]

with open(REPORT, 'w', encoding='utf-8', newline='\n') as f:
    f.write('# Books: rows that are not right on the tree of 227 or on the candidate (helper, 28 December 2026)\n\n')
    f.write('Expected values are the column `expected` of STATEMENTS.tsv; a row with a sentence as its expected value is not judged here (%d rows). '
            'Answers of each road: DIRECT (translator) and LETTER (interpreter). `timeout` is the answer «Tool timeout» of the check.\n\n' % len(text_rows))
    f.write('Counts per tree and road (rows judged: %d):\n\n' % (len(rows) - len(text_rows)))
    f.write('| tree | road | right | wrong value | refused (not written yet) | timeout | built, not run (refusal row) | other | pending 229 |\n|---|---|---|---|---|---|---|---|---|\n')
    for tree in ('base', 'cand'):
        for road in ('DIRECT', 'LETTER'):
            f.write('| %s | %s | %d | %d | %d | %d | %d | %d | %d |\n' % (
                '227' if tree == 'base' else 'candidate', road,
                tally[(tree, road, 'right')], tally[(tree, road, 'wrong-value')],
                tally[(tree, road, 'refused')], tally[(tree, road, 'timeout')], tally[(tree, road, 'built')], tally[(tree, road, 'other')], tally[(tree, road, 'pending')]))
    f.write('\nRows not right on both trees: %d; only on the candidate: %d; only on 227: %d.\n\n' % (len(both), len(cand_only), len(base_only)))
    for title, group in (('Not right on both trees', both), ('Not right only on the candidate (against 227)', cand_only),
                         ('Not right only on 227 (right on the candidate)', base_only),
                         ('Pending 229: the library beside it and the list by its path (neither right nor wrong)', pending)):
        f.write('## %s\n\n' % title)
        if not group:
            f.write('none\n\n')
            continue
        f.write('| name | expected | 227 DIRECT | 227 LETTER | candidate DIRECT | candidate LETTER |\n|---|---|---|---|---|---|\n')
        for name, expected, v in group:
            f.write('| %s | %s | %s | %s | %s | %s |\n' % (
                name, cell(expected),
                cell(v['DIRECT'][2]), cell(v['LETTER'][2]),
                cell(v['DIRECT'][3]), cell(v['LETTER'][3])))
        f.write('\n')
    f.write('## Sentences as expected values (not judged here)\n\n')
    for name, expected in text_rows:
        f.write('- %s: %s\n' % (name, cell(expected)))

print('both %d, candidate only %d, 227 only %d, text %d' % (len(both), len(cand_only), len(base_only), len(text_rows)))
for tree in ('base', 'cand'):
    print(tree, {road: (tally[(tree, road, 'right')], tally[(tree, road, 'wrong-value')], tally[(tree, road, 'refused')], tally[(tree, road, 'timeout')], tally[(tree, road, 'other')]) for road in ('DIRECT', 'LETTER')})
