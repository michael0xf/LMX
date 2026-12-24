#!/usr/bin/env python3
"""make_rows.py (helper, 23 December 2026): the rows for the test files that the acceptance table does not name, from the output of the
run driver (run_list: one line per file: case, verdict, expected, translate, build, run, the tool's words).

A file that translates gets a row with its exit as it is:
  0          translated, built, and the product exits 0;
  run:R      translated and built, and the product exits R (a named failure of the run);
  refused:N  the translator refuses it with N (11 a rule, 15 a form not written yet);
  xlate:0    translated, but no product (not built, or no C file): translation only.
A file with no entry and no root code (the preparation exits 20) or that cannot be prepared (exit 2) goes to the dead list with the reason.

usage: make_rows.py <run_list output> <uncovered list> <rows out> <dead out> <component info out>
"""
import re
import sys

out_path, list_path, rows_path, dead_path = sys.argv[1:5]
entries = {}
with open(list_path, encoding='utf-8') as f:
    next(f)
    for line in f:
        case, fname, entry = line.rstrip('\n').split('\t')[:3]
        entries[case] = (fname, entry)

LINE = re.compile(r'^(\S+) (MATCH|MISMATCH|PREPARE-FAILED|GATE-SKIPPED)\b(.*)$')
FIELD = lambda text, key: (re.search(r'\b%s=(\S+)' % key, text) or [None, None])[1]
rows, dead = [], []
seen = set()
for line in open(out_path, encoding='utf-8', errors='replace', newline=''):
    line = line.rstrip('\n')
    line = line[:-1] if line.endswith('\r') else line  # CRLF ends a line; a lone CR stays in its line, it is never dropped
    m = LINE.match(line)
    if not m:
        continue
    case, verdict, rest = m.group(1), m.group(2), m.group(3)
    seen.add(case)
    fname, entry = entries.get(case, (case + '.lm2', ''))
    if verdict == 'PREPARE-FAILED':
        reason = 'nothing to translate: no entry and no root code' if 'nothing to translate' in rest else 'cannot be prepared: ' + rest.strip()[:120]
        dead.append((case, fname, reason))
        continue
    if verdict == 'GATE-SKIPPED':
        dead.append((case, fname, 'not run: the gate was not free for two hours'))
        continue
    tr, bd, rn = FIELD(rest, 'translate'), FIELD(rest, 'build'), FIELD(rest, 'run')
    words = rest.split('words:', 1)[1].strip()[:110] if 'words:' in rest else ''
    if tr == '0':
        if bd == '0' and rn is not None and rn.isdigit():
            expected = '0' if rn == '0' else 'run:%s' % rn
        else:
            expected = 'xlate:0'
    else:
        expected = 'refused:%s' % tr
    rows.append((case, fname, entry, expected, 'uncovered row: entry guessed from its root group; ' + words))

with open(rows_path, 'w', encoding='utf-8', newline='\n') as f:
    f.write('case\ttest file\tentry\texpected exit\tnote\n')
    for r in rows:
        f.write('\t'.join(r) + '\n')
with open(dead_path, 'w', encoding='utf-8', newline='\n') as f:
    f.write('case\ttest file\treason\n')
    for d in dead:
        f.write('\t'.join(d) + '\n')
missing = sorted(set(entries) - seen)
print('rows:', len(rows), '| dead:', len(dead), '| not in the output:', missing)
for r in rows:
    print('  ROW', r[0], r[3], '|', r[4][:70])
for d in dead:
    print('  DEAD', d[0], '|', d[2][:70])
