#!/usr/bin/env python3
# What kernel 221 (18faae8e54) needs before wwm can stand as separate files (wwm/apply.py): python3 -B apply.py TREE   (a checkout; stops at the first block that
# is not there). It edits TREE/lmx-dev/kernel-3/kernel by anchors, and writes the tests, the two packages and the rows:
#  - header-type: a local `p :@A\B` with a path TYPE is a pointer to its Model (`@KernelLmx`); (the mend of a group header's TYPE word is gone: wwm translates without it)
#  - include-side: what a PACKAGE includes is laid on the system's side; the modules of laid files are read (their aliases' typedefs).
# (The row of a method two groups deep is kept: kernel 221 binds it already, by NativeRows `joined`.)
import pathlib, shutil, subprocess, sys

here = pathlib.Path(__file__).resolve().parent
tree = pathlib.Path(sys.argv[1])
kernel = tree / "lmx-dev/kernel-3"
for name in ("header-type", "include-side"):
    subprocess.run([sys.executable, "-B", str(here.parent / name / "apply.py"), str(kernel / "kernel")], check=True)
shutil.copytree(here / "tests", kernel / "tests", dirs_exist_ok=True)
shutil.copytree(here / "packages", tree / "lmx-dev/libraries", dirs_exist_ok=True)
table = tree / "tools/lmx_dev/acceptance_cases.tsv"
rows = table.read_bytes()
for row in (here / "ACCEPTANCE-ROWS.tsv").read_bytes().splitlines(keepends=True):
    if b"\n" + row.split(b"\t")[0] + b"\t" not in rows:
        rows += row
table.write_bytes(rows)
print("applied: the kernel, 4 tests, 2 packages, the rows")
