#!/usr/bin/env python3
"""string_worksheet.py BASE CLASSES OUT (helper, 23 December 2026): for each target kept by the stricter search only by a string
literal (kind `string` in CLASSES), every occurrence of a string literal equal to the method's name outside its own block:
file, line, the line's text. One row per target, for the subagents that judge each one (a call by its spelling, or a word)."""
import collections
import csv
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import removal_trial as rt  # noqa: E402


def main():
    base, classes, out = sys.argv[1:4]
    files = rt.load_tree(base)
    blocks = {rel: rt.blocks_of(lines) for rel, lines in files.items() if rel.startswith(rt.KERNEL)}
    strlit = re.compile(r'"((?:[^"\\]|\\.)*)"')
    lit = collections.defaultdict(list)
    for rel, lines in files.items():
        for i, line in enumerate(lines):
            if '"' not in line or rt.is_comment(line):
                continue
            for m in strlit.finditer(line):
                lit[m.group(1)].append((rel, i))
    with open(classes, encoding='utf-8') as f:
        rows = list(csv.reader(f, delimiter='\t'))[1:]
    out_rows = []
    for r in rows:
        if len(r) < 6 or r[4] != 'kept' or r[5] != 'string':
            continue
        fname, line_no, parent, name = r[0], int(r[1]), r[2], r[3]
        rel = None
        target = None
        for cand in blocks:
            if os.path.basename(cand) != fname:
                continue
            for b in blocks[cand]:
                if b['name'] == name and b['parent'] is not None and b['parent']['name'] == parent and b['start'] + 1 == line_no:
                    rel, target = cand, b
        if target is None:
            continue
        occ = []
        for o in lit.get(name, []):
            if o[0] == rel and target['start'] <= o[1] < target['end']:
                continue
            occ.append('%s:%d: %s' % (os.path.basename(o[0]), o[1] + 1, files[o[0]][o[1]].strip()[:170]))
        out_rows.append((fname, line_no, parent, name, len(occ), ' || '.join(occ)))
    with open(out, 'w', encoding='utf-8', newline='\n') as f:
        f.write('file\tline\tgroup\tmethod\tn_occ\toccurrences\n')
        for row in out_rows:
            f.write('\t'.join(str(x) for x in row) + '\n')
    print('rows %d' % len(out_rows))


if __name__ == '__main__':
    main()
