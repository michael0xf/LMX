#!/usr/bin/env python3
"""apply_limits_dead_rows.py (helper, 23 December 2026; Opus's order: the limits, the dead and the new rows in one commit, with an apply script).

Changes to the acceptance table (tools/lmx_dev/acceptance_cases.tsv), and nothing else:
  1. appends the nine rows of the limits (limits_rows.tsv): the values of arrays declared with axes and extents at the limit, over it, and
     with zero extents; they need the two patches (walk_limits_on_main.patch, types_limits.patch) and their test files (tests/*.lm2);
  2. appends the seven rows of the files without a row (new_rows.tsv): b4, c4, conversion_memory, orphan_carry, orphan_print_after_adopt,
     p6_address_dump (exit 0), immutable_frame_copy (exit 83, the program's own value);
  3. marks four existing rows for one platform, as Opus decided: float_midpoint (its measure is the C library's strtof), zeroed_object,
     prototype_result and layout_scalar (they need POSIX headers or libatomic, or a host's off_t). The note of each row begins with
     `only: default mac;`; the drivers of the other platforms count such a row apart, as «not for this platform», never as passed.

The 5 dead files are not table rows: they are removed from tests/ by the lead (dead_remove.txt); test_file.lm2 stays (platform_file reads it).

It asserts that each new name is absent before, that each marked name is present once, and that no name is repeated after.

usage: apply_limits_dead_rows.py <table in> <table out>
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
MARK = 'only: default mac;'
MARKED = ['float_midpoint', 'zeroed_object', 'prototype_result', 'layout_scalar']


def rows_of(path):
    return [l for l in open(path, encoding='utf-8').read().split('\n') if l.strip() and not l.startswith('#')]


def main(table_in, table_out):
    raw = [l.rstrip('\r') for l in open(table_in, encoding='utf-8').read().split('\n')]
    while raw and raw[-1] == '':
        raw.pop()
    new = rows_of(os.path.join(HERE, 'limits_rows.tsv')) + rows_of(os.path.join(HERE, 'new_rows.tsv'))
    new_names = [r.split('\t')[0] for r in new]
    assert len(set(new_names)) == len(new_names), 'a new name is repeated'
    present = {}
    for l in raw:
        if l.strip() and not l.startswith('#'):
            n = l.split('\t')[0]
            present[n] = present.get(n, 0) + 1
    clash = [n for n in new_names if n in present]
    assert not clash, 'new names already in the table: %s' % clash
    for n in MARKED:
        assert present.get(n, 0) == 1, 'marked row is not once in the table: %s (%d)' % (n, present.get(n, 0))
    out, marked_now = [], 0
    for l in raw:
        if l.strip() and not l.startswith('#'):
            p = l.split('\t')
            if p[0] in MARKED:
                note = p[4] if len(p) > 4 else ''
                if not note.startswith(MARK):
                    note = (MARK + ' ' + note).rstrip()
                    marked_now += 1
                p = p[:4] + [note]
                l = '\t'.join(p)
        out.append(l)
    out.extend(new)
    names = [l.split('\t')[0] for l in out if l.strip() and not l.startswith('#')]
    seen = {}
    for n in names:
        seen[n] = seen.get(n, 0) + 1
    dup = sorted(n for n, c in seen.items() if c > 1)
    assert not dup, 'names repeated after the change: %s' % dup[:10]
    open(table_out, 'w', encoding='utf-8', newline='\n').write('\n'.join(out) + '\n')
    print('rows before: %d | marked now: %d | new rows: %d | rows after: %d'
          % (len(names) - len(new), marked_now, len(new), len(names)))


if __name__ == '__main__':
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2])
