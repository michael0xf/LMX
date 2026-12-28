#!/usr/bin/env python3
"""names_from_table.py TREE (helper, 28 December 2026; sonnet's task: the census of sys.translate over EVERY row of the acceptance table whose
file is in ../programs/ and whose expected answer is a number; not refused, abort or n-a rows).

Prints one name per line, in the table's order: a row is taken when its file starts with ../programs/, its expected cell is an integer, and its
entry is `Module\\method` (the same tests run_whole.py makes before it writes a harness). Rows that fail these tests are not printed; the number of
them is said on stderr, so the list is never silently short.
"""
import re
import sys

tree = sys.argv[1]
table = tree + "/tools/lmx_dev/acceptance_cases.tsv"
taken, left_out = [], {}
for line in open(table, encoding="utf-8"):
    if line.startswith("#") or not line.strip():
        continue
    cells = line.rstrip("\n").split("\t")
    if len(cells) < 4:
        continue
    name, file, entry, expected = cells[0], cells[1], cells[2], cells[3]
    if not file.startswith("../programs/"):
        why = "file not in ../programs/"
    elif not re.match(r"^-?\d+$", expected):
        why = "expected is not a number"
    elif not re.match(r"^[A-Za-z_]\w*(\\[A-Za-z_]\w*)+$", entry):
        why = "entry is not Module\\method"
    else:
        taken.append(name)
        continue
    left_out[why] = left_out.get(why, 0) + 1
sys.stdout.write("".join(name + "\n" for name in taken))
sys.stderr.write("names_from_table: %d names taken; left out: %s\n" % (len(taken), left_out))
