#!/usr/bin/env python3
"""strict_classify.py BASE OUT TABLE (helper, 23 December 2026): classifies the result of the stricter search over the `left over`
rows of the 265 table. For each target of OUT/removal.txt: removed, or kept with its references of kind `code` (a pair group\\method,
or a short name inside its group, in kernel, tests or tools) or `string` (only a string literal equal to its name). Rewrites the
mark of each such row of TABLE in place (the mark column only) and writes OUT/strict-classes.tsv."""
import collections
import csv
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import removal_trial as rt  # noqa: E402


def main():
    base, out, table_path = sys.argv[1:4]
    files = rt.load_tree(base)
    blocks = {rel: rt.blocks_of(lines) for rel, lines in files.items() if rel.startswith(rt.KERNEL)}
    idx = rt.pair_index(files)
    lit = collections.defaultdict(list)
    strlit = re.compile(r'"((?:[^"\\]|\\.)*)"')
    for rel, lines in files.items():
        for i, line in enumerate(lines):
            if '"' not in line or rt.is_comment(line):
                continue
            for m in strlit.finditer(line):
                lit[m.group(1)].append((rel, i))
    status = {}
    kept_rows = []
    removed_rows = []
    for line in open(os.path.join(out, 'removal.txt'), encoding='utf-8'):
        p = line.rstrip('\n').split('\t')
        if p[0] == 'method':
            removed_rows.append((p[1], int(p[2]), p[3], p[4]))
        elif p[0] == 'kept':
            kept_rows.append((p[1], int(p[2]), p[3], p[4]))
    rows = []
    for kind_status, items in (('removed', removed_rows), ('kept', kept_rows)):
        for rel, line_no, parent, name in items:
            b = None
            for c in blocks.get(rel, []):
                if c['name'] == name and c['parent'] is not None and c['parent']['name'] == parent and c['start'] + 1 == line_no:
                    b = c
            own = (lambda o: b is not None and o[0] == rel and b['start'] <= o[1] < b['end'])
            pairs = [o for o in idx.get((parent, name), []) if not own(o)]
            bare = []
            if b is not None and b['parent'] is not None:
                pat = re.compile(r'(?<![A-Za-z0-9_\\])' + re.escape(name) + r'(?![A-Za-z0-9_])')
                lines = files[rel]
                for i in range(b['parent']['start'] + 1, b['parent']['end']):
                    if b['start'] <= i < b['end'] or not rt.is_code(lines[i]) or rt.is_comment(lines[i]):
                        continue
                    if pat.search(lines[i]):
                        bare.append((rel, i))
            literal = [o for o in lit.get(name, []) if not own(o)]
            if kind_status == 'removed':
                kind = 'none'
            elif pairs or bare:
                kind = 'code'
            elif literal:
                kind = 'string'
            else:
                kind = 'none'
            status[(os.path.basename(rel), parent, name)] = (kind_status, kind)
            rows.append((rel, line_no, parent, name, kind_status, kind, len(pairs), len(bare), len(literal)))
    with open(table_path, encoding='utf-8', newline='') as f:
        trows = list(csv.reader(f, delimiter='\t'))
    h = trows[0]
    mc, fc, gc, mcol = h.index('mark'), h.index('file'), h.index('group'), h.index('method')
    changed = 0
    for r in trows[1:]:
        if len(r) <= mc or not r[mc].startswith('left over'):
            continue
        key = (r[fc], r[gc], r[mcol])
        if key not in status:
            continue
        kind_status, kind = status[key]
        if kind_status == 'removed':
            new = 'left over: removable by the stricter search (23 Dec, 6 proven in trial, this row in the list of 234)'
        elif kind == 'code':
            new = 'has live caller (stricter search: code or test reference)'
        else:
            new = 'named only by a string literal equal to its name (stricter search: to check)'
        if r[mc] != new:
            r[mc] = new
            changed += 1
    with open(table_path, 'w', encoding='utf-8', newline='') as f:
        csv.writer(f, delimiter='\t', lineterminator='\n').writerows(trows)
    with open(os.path.join(out, 'strict-classes.tsv'), 'w', encoding='utf-8', newline='\n') as f:
        f.write('file\tline\tgroup\tmethod\tstatus\tkind\tpairs\tbare\tstrings\n')
        for rel, line_no, parent, name, st, kind, np_, nb, nl in rows:
            f.write('%s\t%d\t%s\t%s\t%s\t%s\t%d\t%d\t%d\n' % (os.path.basename(rel), line_no, parent, name, st, kind, np_, nb, nl))
    counts = collections.Counter((st, kind) for _, _, _, _, st, kind, _, _, _ in rows)
    print('rows classified %d, table marks changed %d' % (len(rows), changed))
    print(dict(counts))


if __name__ == '__main__':
    main()
