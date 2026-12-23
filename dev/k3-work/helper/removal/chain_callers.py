#!/usr/bin/env python3
"""chain_callers.py BASE TABLE FILE GROUP METHOD (helper, 23 December 2026): every reference to GROUP\\METHOD in BASE outside its own
block, the method that holds each reference (file, group, method, line) and that method's mark in TABLE (column `mark`)."""
import csv
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import removal_trial as rt  # noqa: E402


def main():
    base, table_path, rel_name, group, method = sys.argv[1:6]
    rel = rt.KERNEL + rel_name
    files = rt.load_tree(base)
    blocks = {r: rt.blocks_of(lines) for r, lines in files.items() if r.startswith(rt.KERNEL)}
    idx = rt.pair_index(files)
    with open(table_path, encoding='utf-8', newline='') as f:
        rows = list(csv.reader(f, delimiter='\t'))
    h = rows[0]
    mc, fc, gc, mcol = h.index('mark'), h.index('file'), h.index('group'), h.index('method')
    marks = {}
    for r in rows[1:]:
        if len(r) > mc:
            marks.setdefault((r[fc], r[gc], r[mcol]), r[mc])
    target = None
    for b in blocks.get(rel, []):
        if b['name'] == method and b['parent'] is not None and b['parent']['name'] == group and not b['children']:
            target = b
    for orel, oline in idx.get((group, method), []):
        if target and orel == rel and target['start'] <= oline < target['end']:
            continue
        holder = None
        for b in blocks.get(orel, []):
            if not b['children'] and b['parent'] is not None and b['start'] <= oline < b['end']:
                if holder is None or b['start'] > holder['start']:
                    holder = b
        if holder is None:
            for b in blocks.get(orel, []):
                if b['parent'] is not None and b['indent'] == 8 and b['start'] <= oline < b['end']:
                    holder = b
        if holder is None:
            print('%s:%d no method' % (os.path.basename(orel), oline + 1))
            continue
        key = (os.path.basename(orel), holder['parent']['name'], holder['name'])
        print('%s:%d %s\\%s | %s' % (key[0], oline + 1, key[1], key[2], marks.get(key, 'not in table')[:60]))


if __name__ == '__main__':
    main()
