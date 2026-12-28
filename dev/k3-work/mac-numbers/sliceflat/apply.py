#!/usr/bin/env python3
# `p :[]int a[1:4]` of an Array of several axes: one suffix selects the flat sequence by the total length (TERNARY_AND_SLICES.en.md :99-101). The declaration asked one axis.
#   python3 -B apply.py TREE   (walk.lm2; over release 230)
import pathlib, shutil, sys

here = pathlib.Path(__file__).resolve().parent
tree = pathlib.Path(sys.argv[1])
p = tree / "lmx-dev/kernel-3/kernel/walk.lm2"
t = p.read_bytes().decode("utf-8")
ends = "\r\n" if "\r\n" in t else "\n"
t = t.replace("\r\n", "\n")
old = '''                                if: (cast: (@KernelLmx) (source_fields\\target)@) = element && length((cast: (@KernelLmx) (source_fields\\axes)@)) = 1U && length(shape) = 1U
'''
new = '''                                # one suffix of an Array of several axes is the flat sequence over its whole length, one axis
                                if: (cast: (@KernelLmx) (source_fields\\target)@) = element && length((cast: (@KernelLmx) (source_fields\\axes)@)) >= 1U && length(shape) = 1U
'''
assert t.count(old) == 1, t.count(old)
p.write_bytes(t.replace(old, new).replace("\n", ends).encode("utf-8"))
if (here / "ACCEPTANCE-ROWS.tsv").exists():
    shutil.copytree(here / "tests", tree / "lmx-dev/kernel-3/tests", dirs_exist_ok=True)
    table = tree / "tools/lmx_dev/acceptance_cases.tsv"
    if table.exists():
        rows = table.read_bytes()
        for row in (here / "ACCEPTANCE-ROWS.tsv").read_bytes().splitlines(keepends=True):
            if b"\n" + row.split(b"\t")[0] + b"\t" not in rows:
                rows += row
        table.write_bytes(rows)
print("applied: a single suffix of an Array of several axes is its flat sequence")
