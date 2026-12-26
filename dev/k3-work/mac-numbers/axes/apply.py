#!/usr/bin/env python3
# The interpreter: `x :int a[i][j]` (a declaration whose first value is an element of several axes) was taken for a call of a method `var[]`.
#   python3 -B apply.py TREE   (a checkout; stops if the block is not there); tests and rows
import pathlib, shutil, sys

here = pathlib.Path(__file__).resolve().parent
tree = pathlib.Path(sys.argv[1])
p = tree / "lmx-dev/kernel-3/kernel/interpreter.lm2"
t = p.read_bytes().decode("utf-8")
old = """            calling:
                arena :@KernelArena state\\arena
                if: Builder\\list_place_to_int\\cell(state\\list slot) = Builder\\cells\\call
                    return: 1
"""
assert t.count(old) == 1, t.count(old)
new = """            calling:
                arena :@KernelArena state\\arena
                # an index is no call, of one axis or of several (`x[i][j]` is the Frame var[] around `x[`)
                if: Interpreter\\state_slot_to_int\\subscript(state slot) != 0
                    return: 0
                if: Builder\\list_place_to_int\\cell(state\\list slot) = Builder\\cells\\call
                    return: 1
"""
p.write_bytes(t.replace(old, new).encode("utf-8"))
shutil.copytree(here / "tests", tree / "lmx-dev/kernel-3/tests", dirs_exist_ok=True)
table = tree / "tools/lmx_dev/acceptance_cases.tsv"
rows = table.read_bytes()
for row in (here / "ACCEPTANCE-ROWS.tsv").read_bytes().splitlines(keepends=True):
    if b"\n" + row.split(b"\t")[0] + b"\t" not in rows:
        rows += row
table.write_bytes(rows)
print("applied: an element of several axes as a first value, interpreted")
