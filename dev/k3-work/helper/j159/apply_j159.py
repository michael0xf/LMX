#!/usr/bin/env python3
"""apply_j159.py (helper, 23 December 2026): the change of the acceptance table for j159, for the lead to apply on the tree after j158.

What it does to the table (tools/lmx_dev/acceptance_cases.tsv), and nothing else:
  1. removes the rows of the hundred names in names_to_remove.txt (refused rows that sys.translate answers as the tool does, number
     and words both; their sources stay in tests/);
  2. replaces the rows of the coder's names that the table already has, and appends the coder's names that it lacks (coder_rows.tsv,
     the seventeen rows of dev/k3-work/coder/ACCEPTANCE-ROWS.tsv, which replace a row of the same name, as the coder's file says);
  3. appends the seven rows of the programs (rows_to_add.tsv: refused_rows_a..g, expected exit 0).
It asserts that every name to remove is in the table once, that every coder name is in the result once, and that no name is in the
result twice. The 21 refused rows that do not agree stay as they are.

usage: apply_j159.py <table in> <table out>
       (the lead runs it on the table of the current main (ff6642667, kernel cd3ae8d89), then copies the tests/ files into lmx-dev/kernel-3/tests/)
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def data_rows(lines):
    return [l for l in lines if l.strip() and not l.startswith('#')]


def read_rows(path):
    return [l.rstrip('\r\n') for l in open(path, encoding='utf-8').read().split('\n') if l.strip() and not l.startswith('#')]


def main(table_in, table_out):
    raw = [l.rstrip('\r') for l in open(table_in, encoding='utf-8').read().split('\n')]
    if raw and raw[-1] == '':
        raw.pop()
    remove = [l.strip() for l in open(os.path.join(HERE, 'names_to_remove.txt'), encoding='utf-8') if l.strip()]
    coder = read_rows(os.path.join(HERE, 'coder_rows.tsv'))
    add = read_rows(os.path.join(HERE, 'rows_to_add.tsv'))
    coder_by_name = {r.split('\t')[0]: r for r in coder}
    assert len(coder_by_name) == len(coder), 'a coder name is repeated in coder_rows.tsv'
    names_in_table = [r.split('\t')[0] for r in data_rows(raw)]
    counts = {}
    for n in names_in_table:
        counts[n] = counts.get(n, 0) + 1
    for n in remove:
        assert counts.get(n, 0) == 1, 'name to remove is not once in the table: %s (%d)' % (n, counts.get(n, 0))
    replaced, dropped, out = set(), 0, []
    for l in raw:
        if l.strip() == '' or l.startswith('#'):
            out.append(l)
            continue
        name = l.split('\t')[0]
        if name in remove:
            dropped += 1
            continue
        if name in coder_by_name:
            out.append(coder_by_name[name])
            replaced.add(name)
            continue
        out.append(l)
    new_coder = [coder_by_name[n] for n in coder_by_name if n not in replaced]
    out.extend(new_coder)
    out.extend(add)
    final_names = [r.split('\t')[0] for r in data_rows(out)]
    seen = {}
    for n in final_names:
        seen[n] = seen.get(n, 0) + 1
    dup = sorted(n for n, c in seen.items() if c > 1)
    assert not dup, 'names repeated after the change: %s' % dup[:10]
    for n in coder_by_name:
        assert seen.get(n, 0) == 1, 'coder name missing after the change: %s' % n
    open(table_out, 'w', encoding='utf-8', newline='\n').write('\n'.join(out) + '\n')
    before = len(data_rows(raw))
    print('rows before: %d | removed: %d | coder rows replaced: %d | coder rows new: %d | added programs: %d | rows after: %d'
          % (before, dropped, len(replaced), len(new_coder), len(add), len(final_names)))


if __name__ == '__main__':
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2])
