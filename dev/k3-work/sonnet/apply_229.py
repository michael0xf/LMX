#!/usr/bin/env python3
# sonnet's share of 229 in one script (opus, 27 December): a unit of sys.translate takes the kernel's base from its Thread's arena; the arena of a Thread made
# by arena_graph_limit create holds that address; the address of a unit method and a call through a `fnptr:` input. And the native row made_thread_kernel_cell.
# The four l1_* and turns_hold, mail_admit_takes cases of the census are right with them. usage: python3 -I apply_229.py TREE (over 228, 6a9eb0ed1)
import pathlib
import runpy
import sys

here = pathlib.Path(__file__).resolve().parent
tree = pathlib.Path(sys.argv[1])

for name in ("unit_program_graph", "thread_program_graph", "alias", "method"):
    runpy.run_path(str(here / ("apply_%s.py" % name)), run_name="__main__")

test = "made_thread_kernel_cell.lm2"
(tree / "lmx-dev/kernel-3/tests" / test).write_bytes((here / "rows-229" / test).read_bytes())
table = tree / "tools/lmx_dev/acceptance_cases.tsv"
b = table.read_bytes()
nl = b"\r\n" if b"\r\n" in b else b"\n"
row = b"\t".join([b"made_thread_kernel_cell", test.encode(), b"MadeThreadCell\\run", b"0", b""])
assert not any(line.startswith(b"made_thread_kernel_cell\t") for line in b.split(nl))
if not b.endswith(nl):
    b += nl
table.write_bytes(b + row + nl)
print("applied 229 (four shares and the row)")
