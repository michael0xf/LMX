#!/usr/bin/env python3
"""marks_from_verdicts.py (helper, 23 December 2026): writes the verdicts of the string-only rows into the mark column of the
265 table: one mark and the line for each row that is still `named only by a string literal` (CALL: kept, named by its spelling;
WORD: a word equal to the name, not a call; UNCLEAR: to decide). Reads removal/strings/verdicts-*.tsv (the header: file, line,
group, method, verdict, evidence, reason). Writes the table in place (the mark column only)."""
import csv
import glob
import os

HERE = os.path.dirname(os.path.abspath(__file__))
TABLE = os.path.join(HERE, '..', 'CALLERS-265-20261223.tsv')
PREFIX = 'named only by a string literal'


def main():
    verdicts = {}
    for path in sorted(glob.glob(os.path.join(HERE, 'strings', 'verdicts-*.tsv'))):
        with open(path, encoding='utf-8') as f:
            rows = list(csv.reader(f, delimiter='\t'))
        head = rows[0]
        idx = {name: i for i, name in enumerate(head)}
        for r in rows[1:]:
            if len(r) < len(head):
                continue
            verdicts[(r[idx['file']], r[idx['group']], r[idx['method']])] = (
                r[idx['verdict']], r[idx['evidence']], r[idx['reason']])
    with open(TABLE, encoding='utf-8', newline='') as f:
        table = list(csv.reader(f, delimiter='\t'))
    head = table[0]
    mc, fc, gc, mcol = head.index('mark'), head.index('file'), head.index('group'), head.index('method')
    changed = 0
    counts = {}
    for r in table[1:]:
        if len(r) <= mc or not r[mc].startswith(PREFIX):
            continue
        key = (r[fc], r[gc], r[mcol])
        if key not in verdicts:
            continue
        verdict, evidence, reason = verdicts[key]
        counts[verdict] = counts.get(verdict, 0) + 1
        if verdict == 'CALL':
            new = 'named by its spelling, kept (%s): %s' % (evidence, reason)
        elif verdict == 'WORD':
            new = 'a word equal to the name, not a call (%s): %s' % (evidence, reason)
        else:
            new = 'unclear, to decide (%s): %s' % (evidence, reason)
        if r[mc] != new:
            r[mc] = new
            changed += 1
    with open(TABLE, 'w', encoding='utf-8', newline='') as f:
        csv.writer(f, delimiter='\t', lineterminator='\n').writerows(table)
    print('marks changed %d; verdicts applied %s; verdict rows read %d' % (changed, counts, len(verdicts)))


if __name__ == '__main__':
    main()
