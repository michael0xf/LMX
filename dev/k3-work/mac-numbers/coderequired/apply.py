#!/usr/bin/env python3
# «In CODE, `required: a` checks the visible input `a` of this call only when execution reaches the line» (LMX_semantics :3885): the line is no read for the static
# check of an input left out (it was: `if: 0: required: a` refused the call at translation). The line asks when it runs; `required` in DATA stays as it is.
#   python3 -B apply.py TREE   (a checkout; stops if a block is not there); tests and rows
import pathlib, shutil, sys

here = pathlib.Path(__file__).resolve().parent
tree = pathlib.Path(sys.argv[1])
p = tree / "lmx-dev/kernel-3/kernel/walk.lm2"
t = p.read_bytes().decode("utf-8")
assert '"sizeof type sys.alignof satisfies required"' not in t, "applied already"
for old, new in (
    ('''                if: label != 0 && Walk\\lmx_text_to_int\\among(label "sizeof type sys.alignof satisfies") != 0
                    return: 0
''', '''                # a CODE line `required: a` asks when it runs (LMX_semantics :3885): it reads nothing before
                if: label != 0 && Walk\\lmx_text_to_int\\among(label "sizeof type sys.alignof satisfies required") != 0
                    return: 0
'''),
    ('''                if: label != 0 && Walk\\lmx_text_to_int\\among(label "sizeof type sys.alignof satisfies @ choose") != 0
''', '''                if: label != 0 && Walk\\lmx_text_to_int\\among(label "sizeof type sys.alignof satisfies @ choose required") != 0
'''),
):
    assert t.count(old) == 1, (old, t.count(old))
    t = t.replace(old, new)
p.write_bytes(t.encode("utf-8"))
shutil.copytree(here / "tests", tree / "lmx-dev/kernel-3/tests", dirs_exist_ok=True)
table = tree / "tools/lmx_dev/acceptance_cases.tsv"
rows = table.read_bytes()
for row in (here / "ACCEPTANCE-ROWS.tsv").read_bytes().splitlines(keepends=True):
    if b"\n" + row.split(b"\t")[0] + b"\t" not in rows:
        rows += row
table.write_bytes(rows)
print("applied: a CODE line required: is no read of the input")
