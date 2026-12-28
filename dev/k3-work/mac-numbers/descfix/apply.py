#!/usr/bin/env python3
# The mend of descriptor/ (opus, 28 December): the field `parent` of LmxDescriptor was `@@KernelLmx`, which the translator does not read («a field with no value behind a
# pointer parent»); it is `@@lmx`, the books' `Lmx **`. Nothing else changes.   python3 -B apply.py TREE   (arrays.lm2; over descriptor/)
import pathlib, shutil, sys

here = pathlib.Path(__file__).resolve().parent
tree = pathlib.Path(sys.argv[1])
p = tree / "lmx-dev/kernel-3/kernel/arrays.lm2"
t = p.read_bytes()
old = b"    parent :@@KernelLmx 0"
assert t.count(old) == 1, t.count(old)
p.write_bytes(t.replace(old, b"    parent :@@lmx 0"))
if (here / "ACCEPTANCE-ROWS.tsv").exists():
    shutil.copytree(here / "tests", tree / "lmx-dev/kernel-3/tests", dirs_exist_ok=True)
    table = tree / "tools/lmx_dev/acceptance_cases.tsv"
    if table.exists():
        rows = table.read_bytes()
        for row in (here / "ACCEPTANCE-ROWS.tsv").read_bytes().splitlines(keepends=True):
            if b"\n" + row.split(b"\t")[0] + b"\t" not in rows:
                rows += row
        table.write_bytes(rows)
print("applied: the parent address of sys.descriptor is read")
