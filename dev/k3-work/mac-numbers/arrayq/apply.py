#!/usr/bin/env python3
# The five queries of an Array in the kernel's own library (fable_pc, 27 December, D; opus, 228): the two helpers go into the group Arrays (kernel/arrays.lm2), the models and the
# queries after it. Over release 227.   python3 -B apply.py TREE
import pathlib, shutil, sys

here = pathlib.Path(__file__).resolve().parent
tree = pathlib.Path(sys.argv[1])
p = tree / "lmx-dev/kernel-3/kernel/arrays.lm2"
t = p.read_bytes().decode("utf-8")
ends = "\r\n" if "\r\n" in t else "\n"
t = t.replace("\r\n", "\n")
mark = "immutable:\n    Arrays:\n        import: @layout\n"
assert t.count(mark) == 1, t.count(mark)
t = t.replace(mark, mark + (here / "helpers.lm2").read_text(encoding="utf-8"))
t = t.rstrip("\n") + "\n" + (here / "queries.lm2").read_text(encoding="utf-8")
p.write_bytes(t.replace("\n", ends).encode("utf-8"))

if (here / "ACCEPTANCE-ROWS.tsv").exists():
    shutil.copytree(here / "tests", tree / "lmx-dev/kernel-3/tests", dirs_exist_ok=True)
    table = tree / "tools/lmx_dev/acceptance_cases.tsv"
    if table.exists():
        rows = table.read_bytes()
        for row in (here / "ACCEPTANCE-ROWS.tsv").read_bytes().splitlines(keepends=True):
            if b"\n" + row.split(b"\t")[0] + b"\t" not in rows:
                rows += row
        table.write_bytes(rows)
print("applied: the five queries of an Array")
