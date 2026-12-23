#!/usr/bin/env python3
"""groups_19.py (helper, 23 December 2026): the 19 `not a leaf` rows of BREAKDOWN-21-20261223.tsv are groups with blocks under them.
For each one, the blocks under it in the base 88cadc805 and whether each of them is gone after the portions: the 31 removed by the
stricter search (run/strict88/out4/removal.txt) and the next portion (select_owned, owned_match, the group that holds select_owned).
A child is gone when its (parent, name) pair is in that set. A group is marked `all children gone` when every child is gone, and
`children remain` with the names otherwise. Writes BREAKDOWN-19-GROUPS-20261223.tsv. Read only (uses removal_trial.py's parser)."""
import csv
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import removal_trial as rt  # noqa: E402

HELPER = os.path.normpath(os.path.join(HERE, '..'))
BASE = os.path.join(HELPER, 'run', 'proof', 'base88')
OUT4 = os.path.join(HELPER, 'run', 'strict88', 'out4', 'removal.txt')
SRC = os.path.join(HERE, 'BREAKDOWN-21-20261223.tsv')
OUT = os.path.join(HERE, 'BREAKDOWN-19-GROUPS-20261223.tsv')
NEXT_PORTION = {('Post', 'owned_match'), ('arena_box_model_match_result', 'select_owned'),
                ('Post', 'arena_box_model_match_result')}


def removed_set():
    names = set(NEXT_PORTION)
    with open(OUT4, encoding='utf-8') as f:
        for line in f:
            parts = line.rstrip('\r\n').split('\t')
            if parts and parts[0] == 'method' and len(parts) >= 5:
                names.add((parts[3], parts[4]))
    return names


def main():
    gone = removed_set()
    files = rt.load_tree(BASE)
    blocks = {rel: rt.blocks_of(lines) for rel, lines in files.items() if rel.startswith(rt.KERNEL)}
    rows = []
    with open(SRC, encoding='utf-8', newline='') as f:
        for r in csv.DictReader(f, delimiter='\t'):
            if r['reason'].startswith('not a leaf'):
                rows.append(r)
    summary = {'all children gone': 0, 'children remain': 0}
    with open(OUT, 'w', encoding='utf-8', newline='') as f:
        w = csv.writer(f, delimiter='\t', lineterminator='\n')
        w.writerow(['group', 'method (the group)', 'file', 'line', 'children', 'children gone', 'mark'])
        for r in rows:
            group, name = r['group'], r['method']
            hits = []
            for rel, bl in blocks.items():
                for b in bl:
                    if b['name'] == name and b['parent'] is not None and b['parent']['name'] == group and b['children']:
                        hits.append((rel, b))
            if not hits:
                w.writerow([group, name, '', '', '', '', 'no group block with children (check by hand)'])
                continue
            for rel, b in hits:
                kids = [c['name'] for c in b['children']]
                done = [c['name'] for c in b['children'] if (name, c['name']) in gone]
                mark = 'all children gone' if len(done) == len(kids) else 'children remain: ' + ', '.join(
                    k for k in kids if k not in done)
                summary['all children gone' if len(done) == len(kids) else 'children remain'] += 1
                w.writerow([group, name, rel.split('/')[-1], b['start'] + 1, ', '.join(kids), len(done), mark])
    print('groups %d ; %s' % (len(rows), summary))
    print('written', OUT)


if __name__ == '__main__':
    main()
