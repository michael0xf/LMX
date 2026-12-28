#!/usr/bin/env python3
# The package `math` with `math.linear` (opus, fable_pc, 27 December): norm and cond by the books' public record, slogdet by the address of the matrix for now. Over release 227,
# after inputtype/, arrayq/, strides/ and autoarray/.   python3 -B apply.py TREE
import pathlib, shutil, sys

here = pathlib.Path(__file__).resolve().parent
tree = pathlib.Path(sys.argv[1])
package = tree / "lmx-dev/libraries/math"
package.mkdir(parents=True, exist_ok=True)
for name in ("math.lm2", "math.defines"):
    shutil.copy(here / name, package / name)
if (here / "ACCEPTANCE-ROWS.tsv").exists():
    shutil.copytree(here / "tests", tree / "lmx-dev/kernel-3/tests", dirs_exist_ok=True)
    table = tree / "tools/lmx_dev/acceptance_cases.tsv"
    if table.exists():
        rows = table.read_bytes()
        for row in (here / "ACCEPTANCE-ROWS.tsv").read_bytes().splitlines(keepends=True):
            if b"\n" + row.split(b"\t")[0] + b"\t" not in rows:
                rows += row
        table.write_bytes(rows)
print("applied: the package math (math.linear)")
