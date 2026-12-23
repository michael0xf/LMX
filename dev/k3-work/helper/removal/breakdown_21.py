#!/usr/bin/env python3
"""breakdown_21.py (helper, 23 December 2026): why each `not found (left over)` row of BREAKDOWN-265-20261223.tsv is not a target of
the removal tool. The tool takes a target only when the base has exactly one leaf block named method whose parent is named group.
For each row this prints every block named method in the base 88cadc805 (its parent, its line, and whether it has children), so the
reason is one of: no block (stale row), a block with children (not a leaf), or a block under another parent (a different group).
Read only; uses removal_trial.py's parser."""
import csv
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import removal_trial as rt  # noqa: E402

HELPER = os.path.normpath(os.path.join(HERE, '..'))
BASE = os.path.join(HELPER, 'run', 'proof', 'base88')
SRC = os.path.join(HERE, 'BREAKDOWN-265-20261223.tsv')
OUT = os.path.join(HERE, 'BREAKDOWN-21-20261223.tsv')


def main():
    files = rt.load_tree(BASE)
    blocks = {rel: rt.blocks_of(lines) for rel, lines in files.items() if rel.startswith(rt.KERNEL)}
    rows = []
    with open(SRC, encoding='utf-8', newline='') as f:
        for r in csv.DictReader(f, delimiter='\t'):
            if r['category'] == 'not found (left over)':
                rows.append(r)
    reasons = {}
    with open(OUT, 'w', encoding='utf-8', newline='') as f:
        w = csv.writer(f, delimiter='\t', lineterminator='\n')
        w.writerow(['group', 'method', 'table file:line', 'reason', 'base blocks named method (file:line parent children)'])
        for r in rows:
            group, method = r['group'], r['method']
            cands = []
            for rel, bl in blocks.items():
                for b in bl:
                    if b['name'] == method:
                        parent = b['parent']['name'] if b['parent'] else '(top)'
                        cands.append((rel, b['start'] + 1, parent, len(b['children'])))
            same_group = [c for c in cands if c[2] == group]
            if not cands:
                reason = 'stale row: no block named %s in base88' % method
            elif same_group and all(c[3] for c in same_group):
                reason = 'not a leaf: %s has children under %s' % (method, group)
            elif same_group:
                reason = 'leaf under %s but the tool found %d' % (group, len(same_group))
            else:
                reason = 'parent differs: %s is under %s' % (method, ', '.join(sorted({c[2] for c in cands})))
            reasons[reason.split(':')[0]] = reasons.get(reason.split(':')[0], 0) + 1
            detail = '; '.join('%s:%d %s %d' % (c[0].split('/')[-1], c[1], c[2], c[3]) for c in cands)
            w.writerow([group, method, r['file'] + ':' + r['line'], reason, detail])
    for k, v in sorted(reasons.items()):
        print('%3d  %s' % (v, k))
    print('rows %d ; written %s' % (len(rows), OUT))


if __name__ == '__main__':
    main()
