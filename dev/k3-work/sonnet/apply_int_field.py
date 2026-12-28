#!/usr/bin/env python3
# sonnet's share of 230 for a field named by a TYPE word (opus, 28 December; g1138): a branch under `case:` is a Structure whatever word names it (Builder, its
# twins of the walk and the unit, the interpreter's path), the writer holds the record of a typed assignment, and two rows. usage: python3 -I apply_int_field.py TREE
import pathlib
import runpy
import sys

here = pathlib.Path(__file__).resolve().parent
tree = pathlib.Path(sys.argv[1])

for name in ("case_branch", "writer_int"):
    runpy.run_path(str(here / ("apply_%s.py" % name)), run_name="__main__")

rows = [(b"int_field_named", b"int_field_named.lm2", b"IntFieldNamed\\run", b"0"), (b"g1138_01a", b"g1138_01a.lm2", b"Probe\\run", b"8")]
table = tree / "tools/lmx_dev/acceptance_cases.tsv"
b = table.read_bytes()
nl = b"\r\n" if b"\r\n" in b else b"\n"
if not b.endswith(nl):
    b += nl
for name, source, entry, code in rows:
    assert not any(line.startswith(name + b"\t") for line in b.split(nl)), name
    (tree / "lmx-dev/kernel-3/tests" / source.decode()).write_bytes((here / "rows-230" / source.decode()).read_bytes())
    b += b"\t".join([name, source, entry, code, b""]) + nl
table.write_bytes(b)
print("applied int field (two shares and two rows)")
