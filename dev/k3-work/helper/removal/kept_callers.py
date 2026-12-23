#!/usr/bin/env python3
"""kept_callers.py BASE REMOVAL_TXT TABLE OUT_TSV (helper, 23 December 2026).

For each target that the trial removal keeps (lines `kept` of REMOVAL_TXT): every reference to it outside the removal, the method
that holds each reference (file, group, method, line), and that method's mark in TABLE (the 265 table, column `mark`, as it stands).
Opus's rule (23 December): a method with a live caller is not left over; a caller that is itself `left over` goes with its callee,
in the portion of its component. So:
- a caller is `left over` when it is in TABLE with that mark and it is not itself decided `live caller` here;
- a kept target whose every caller is `left over` (or decided `portion`) gets decision `portion`: it and its callers are marked
  `left over: with ...` in TABLE (the portion of their component);
- otherwise decision `live caller`: its mark in TABLE becomes `has live caller`.
The decisions are taken to a fixpoint (a target whose caller turns live turns live too). Rewrites TABLE in place (the mark column
only) and writes OUT_TSV.
"""
import csv
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import removal_trial as rt  # noqa: E402


def main():
    base, removal_txt, table_path, out_tsv = sys.argv[1:5]
    files = rt.load_tree(base)
    blocks = {rel: rt.blocks_of(lines) for rel, lines in files.items() if rel.startswith(rt.KERNEL)}
    idx = rt.pair_index(files)
    kept = []
    with open(removal_txt, encoding='utf-8') as f:
        for line in f:
            if line.startswith('kept\t'):
                parts = line.rstrip('\n').split('\t')
                kept.append((parts[1], int(parts[2]), parts[3], parts[4]))
    with open(table_path, encoding='utf-8', newline='') as f:
        rows = list(csv.reader(f, delimiter='\t'))
    header = rows[0]
    mark_col = header.index('mark')
    fcol, gcol, mcol = header.index('file'), header.index('group'), header.index('method')
    key_row = {}
    for r in rows[1:]:
        if len(r) > mark_col:
            key_row.setdefault((r[fcol], r[gcol], r[mcol]), []).append(r)
    orig_mark = {k: [r[mark_col] for r in v] for k, v in key_row.items()}

    # the callers of each kept target, from the base tree: the method that holds each reference outside the target itself
    targets = []
    for rel, line_no, group, method in kept:
        tfile = os.path.basename(rel)
        target = None
        for b in blocks.get(rel, []):
            if b['name'] == method and b['parent'] is not None and b['parent']['name'] == group and b['start'] + 1 == line_no:
                target = b
        occ = [o for o in idx.get((group, method), [])
               if not (target and o[0] == rel and target['start'] <= o[1] < target['end'])]
        callers = []
        for orel, oline in occ:
            # the innermost leaf method holding the reference; where a reference sits in a sub-block of a method, the method is
            # the block at the method's indent (8) that holds it (its parent is the group)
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
                callers.append((os.path.basename(orel), oline + 1, '?', '?'))
                continue
            callers.append((os.path.basename(orel), oline + 1, holder['parent']['name'], holder['name']))
        targets.append({'file': tfile, 'line': line_no, 'group': group, 'method': method, 'callers': callers})

    def caller_mark(c):
        marks = orig_mark.get((c[0], c[2], c[3]), [])
        return marks[0] if marks else 'not in table'

    # the fixpoint: a target is `portion` only while every caller is left over or itself a portion
    status = {(t['file'], t['group'], t['method']): None for t in targets}
    keyof = {(t['file'], t['group'], t['method']): t for t in targets}
    for t in targets:
        k = (t['file'], t['group'], t['method'])
        ok = bool(t['callers']) and all(caller_mark(c) == 'left over' for c in t['callers'])
        status[k] = 'portion' if ok else 'live caller'
    changed = True
    while changed:
        changed = False
        for k, t in keyof.items():
            if status[k] != 'portion':
                continue
            for c in t['callers']:
                ck = (c[0], c[2], c[3])
                cs = status[ck] if ck in status else ('portion' if caller_mark(c) == 'left over' else 'live caller')
                if cs != 'portion':
                    status[k] = 'live caller'
                    changed = True
                    break
    decisions = []
    notes = {}
    for t in targets:
        k = (t['file'], t['group'], t['method'])
        dec = status[k]
        decisions.append((t['file'], t['line'], t['group'], t['method'], dec,
                          '; '.join('%s:%d %s\\%s [%s]' % (c[0], c[1], c[2], c[3],
                                                         ('portion' if status.get((c[0], c[2], c[3])) == 'portion' else
                                                          ('live caller' if (c[0], c[2], c[3]) in status else caller_mark(c))))
                                    for c in t['callers'])))
        if dec == 'portion':
            notes.setdefault(k, []).append('with its callers %s (portion of their component)' % ', '.join(
                '%s\\%s' % (c[2], c[3]) for c in t['callers']))
            for c in t['callers']:
                notes.setdefault((c[0], c[2], c[3]), []).append(
                    'with its callee %s\\%s (portion of its component)' % (t['group'], t['method']))
        else:
            for r in key_row.get(k, []):
                r[mark_col] = 'has live caller'
    # every link of a portion is written into its row (a method can be a caller and a callee at once)
    for nk, parts in notes.items():
        for r in key_row.get(nk, []):
            r[mark_col] = 'left over: ' + ' ; '.join(parts)
    with open(out_tsv, 'w', encoding='utf-8', newline='\n') as f:
        f.write('file\tline\tgroup\tmethod\tdecision\tcallers\n')
        for d in decisions:
            f.write('\t'.join(str(x) for x in d) + '\n')
    with open(table_path, 'w', encoding='utf-8', newline='') as f:
        csv.writer(f, delimiter='\t', lineterminator='\n').writerows(rows)
    for d in decisions:
        print('%s:%d %s\\%s -> %s | %s' % (d[0], d[1], d[2], d[3], d[4], d[5]))


if __name__ == '__main__':
    main()
