"""Lays the rows of the parts released in 233 (rows233) into a tree: the programs of tests/ into lmx-dev/kernel-3/tests, the rows of
ACCEPTANCE-ROWS.tsv into the table; a row whose name the table has is replaced.

    python3 apply.py <tree>
"""

import pathlib
import shutil
import sys

tree = pathlib.Path(sys.argv[1])
here = pathlib.Path(__file__).resolve().parent
shutil.copytree(here / "tests", tree / "lmx-dev/kernel-3/tests", dirs_exist_ok=True)
table = tree / "tools/lmx_dev/acceptance_cases.tsv"
new = {line.split("\t")[0]: line for line in (here / "ACCEPTANCE-ROWS.tsv").read_text().splitlines()}
kept = [new.pop(line.split("\t")[0], line) for line in table.read_text().rstrip("\n").split("\n")]
table.write_text("\n".join(kept + list(new.values())) + "\n")
print("rows laid:", len(kept), "kept or replaced,", len(new), "new")
