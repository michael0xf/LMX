#!/usr/bin/env python3
"""breakdown_265.py (helper, 23 December 2026): what the 265-candidate table says after the 31-method removal.

Reads CALLERS-265-20261223.tsv (the mark column), run/strict88/out4/removal.txt (the 31 methods removed by the stricter search) and
the base 88cadc805 (run/proof/base88): for each row, the category by its mark; for the `left over` rows (not found), whether the
method still has a definition in the base (a stale row or a method that is there with no reference). Writes BREAKDOWN-265-20261223.tsv
next to this file and prints the counts. Read only."""
import csv
import glob
import os
import re
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
HELPER = os.path.normpath(os.path.join(HERE, '..'))
TABLE = os.path.join(HELPER, 'CALLERS-265-20261223.tsv')
OUT4 = os.path.join(HELPER, 'run', 'strict88', 'out4', 'removal.txt')
BASE = os.path.join(HELPER, 'run', 'proof', 'base88', 'lmx-dev', 'kernel-3', 'kernel')
RESULT = os.path.join(HERE, 'BREAKDOWN-265-20261223.tsv')


def removed_31():
    names = set()
    with open(OUT4, encoding='utf-8') as f:
        for line in f:
            parts = line.rstrip('\r\n').split('\t')
            if parts and parts[0] == 'method' and len(parts) >= 5:
                names.add((parts[3], parts[4]))
    return names


def category(mark, key, removed):
    if mark.startswith('left over: removable by the stricter search'):
        return 'removed by the 31 (proof accepted)' if key in removed else 'removable, held out of the 31'
    if mark == 'left over':
        return 'not found (left over)'
    if mark.startswith('has live caller'):
        return 'live: code or test reference'
    if mark.startswith('has caller'):
        return 'live: caller (leaves the list)'
    if mark.startswith('"named by its spelling') or mark.startswith('named by its spelling'):
        return 'string only: named by its spelling (CALL)'
    if mark.startswith('"a word equal') or mark.startswith('a word equal'):
        return 'string only: a word equal to the name (WORD)'
    if mark.startswith('kept: the C door'):
        return 'string only: C door offered to programs'
    if mark.startswith('mail and Thread'):
        return 'other: mail and Thread'
    if mark.startswith('waits for a slice'):
        return 'other: waits for a slice'
    return 'other: ' + mark[:60]


def defined_in_base(group, method):
    """Return the defining files and lines of method (a block `method:` line) in the base kernel, and whether group: is there."""
    pat = re.compile(r'^\s*' + re.escape(method) + r':\s*$')
    gpat = re.compile(r'^\s*' + re.escape(group) + r':\s*$')
    hits, group_hits = [], []
    for path in sorted(glob.glob(os.path.join(BASE, '*.lm2'))):
        with open(path, encoding='utf-8', errors='replace') as f:
            for n, line in enumerate(f, 1):
                if pat.match(line.rstrip('\r\n')):
                    hits.append('%s:%d' % (os.path.basename(path), n))
                if gpat.match(line.rstrip('\r\n')):
                    group_hits.append(os.path.basename(path))
    return hits, group_hits


def main():
    removed = removed_31()
    with open(TABLE, encoding='utf-8', newline='') as f:
        rows = list(csv.reader(f, delimiter='\t'))
    head = rows[0]
    fc, gc, mc, mm, lc = (head.index('file'), head.index('group'), head.index('mark'), head.index('method'), head.index('line'))
    out = []
    counts = Counter()
    for r in rows[1:]:
        if len(r) <= mc:
            continue
        key = (r[gc], r[mm])
        cat = category(r[mc], key, removed)
        counts[cat] += 1
        extra = ''
        if cat == 'not found (left over)':
            hits, group_hits = defined_in_base(r[gc], r[mm])
            extra = 'defined in base88 at %s' % ', '.join(hits) if hits else 'not defined in base88'
            extra += '; group line in: %s' % (', '.join(sorted(set(group_hits))) or 'none')
        out.append([cat, r[fc], r[lc], r[gc], r[mm], extra])
    with open(RESULT, 'w', encoding='utf-8', newline='') as f:
        w = csv.writer(f, delimiter='\t', lineterminator='\n')
        w.writerow(['category', 'file', 'line', 'group', 'method', 'base88 check'])
        w.writerows(out)
    total = sum(counts.values())
    print('rows %d (table) ; categories sum %d' % (len(rows) - 1, total))
    for cat, n in sorted(counts.items(), key=lambda kv: (-kv[1], kv[0])):
        print('%4d  %s' % (n, cat))
    removed_rows = [o for o in out if o[0].startswith('removed by')]
    print('31 removed in the list: %d ; removed rows matched in the table: %d' % (len(removed), len(removed_rows)))
    unmatched = removed - {(o[3], o[4]) for o in out}
    print('removed names not found in the table: %d %s' % (len(unmatched), sorted(unmatched)[:5]))


if __name__ == '__main__':
    main()
