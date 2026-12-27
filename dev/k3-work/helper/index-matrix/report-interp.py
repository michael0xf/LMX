#!/usr/bin/env python3
"""report-interp.py EXPECT INTERP OUT (helper, 27 December 2026): the interpreter road of the index matrix, by words (opus, 27 December).

EXPECT is one or more expectation files (name, holder, pointer, target, act, index, expected): expect-b1c.tsv (batch 1, all REFUSE) and the
expect.tsv of mkix2.py (batch 2). INTERP is the table the final job writes: name, reply, rc, words (the runner's first stdout line, its exit code
and its first stderr line, without the wrapper's `timeout:` text).

The same rule as the C road: REFUSE rows: words are a stop by words (right); a reply of 0 or 1 is a silent accept (WRONG); no reply and no words
(a fall) is WRONG. VALUE rows: a reply of 0 is right; words, another reply, or no reply are WRONG. OUT gets the counts and the WRONG rows."""
import re
import sys

EXPECTS, INTERP, OUT = sys.argv[1], sys.argv[2], sys.argv[3]

expected = {}
for path in EXPECTS.split(','):
    for line in open(path, encoding='utf-8'):
        cells = line.rstrip('\n').split('\t')
        if len(cells) == 7 and cells[0] != 'name':
            expected[cells[0]] = (cells[6], cells[1:6])

rows = {}
for line in open(INTERP, encoding='utf-8'):
    cells = line.rstrip('\n').split('\t')
    if len(cells) >= 4:
        rows[cells[0]] = {'reply': cells[1], 'rc': cells[2], 'words': cells[3]}


def verdict(kind, row):
    reply, words = row['reply'].strip(), row['words'].strip()
    numeric = re.fullmatch(r'-?\d+', reply) is not None
    if numeric:
        got = 'value ' + reply
    elif reply or words:
        # a reply that is text, or words on stderr: the runner's refusal words
        got = 'words'
        words = words or reply
    else:
        got = 'nothing'
    if kind == 'REFUSE':
        if got == 'words':
            return 'right', 'stopped by words'
        if got in ('value 0', 'value 1'):
            return 'WRONG', f'silent accept: the reply is {reply}'
        return 'WRONG', 'a fall without words'
    if got == 'value 0':
        return 'right', 'value right'
    if got == 'words':
        return 'WRONG', 'words where a value was expected: ' + words[:120]
    return 'WRONG', f'reply {reply or "none"}, rc {row["rc"]}'


counts = {}
wrong = []
for name, (kind, _) in expected.items():
    row = rows.get(name, {'reply': '', 'rc': 'none', 'words': 'no run'})
    verdict_kind, why = verdict(kind, row)
    counts[verdict_kind] = counts.get(verdict_kind, 0) + 1
    if verdict_kind == 'WRONG':
        wrong.append((name, kind, row, why))

lines = ['# Index matrix, the interpreter road (by words)', '',
         f'Rows: {len(expected)}; right: {counts.get("right", 0)}; WRONG: {counts.get("WRONG", 0)}.', '']
for name, kind, row, why in wrong:
    lines += [f'## {name}', '', f'Expected: {kind}. Reply: {row["reply"] or "none"}; rc {row["rc"]}; words: {row["words"] or "none"}.',
              f'Verdict: WRONG ({why}).', '']
with open(OUT, 'w', encoding='utf-8', newline='\n') as f:
    f.write('\n'.join(lines) + '\n')
print(f'{OUT}: rows {len(expected)}, WRONG {len(wrong)}, right {counts.get("right", 0)}')
