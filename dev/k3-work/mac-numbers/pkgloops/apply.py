#!/usr/bin/env python3
# The loops of a PACKAGE are the program's to stop (opus, 27 December): the question of the check of `running` and of the pieces is «is the method the kernel's»
# (KernelArena kernel_end), not «does it stand on the system's side» (system_end). Over release 225 (or 226).   python3 -B apply.py TREE   (walk.lm2)
import pathlib, shutil, sys

here = pathlib.Path(__file__).resolve().parent
tree = pathlib.Path(sys.argv[1])
K = tree / "lmx-dev/kernel-3/kernel"


def edit(name, pairs):
    p = K / name
    t = p.read_bytes().decode("utf-8")
    ends = "\r\n" if "\r\n" in t else "\n"
    t = t.replace("\r\n", "\n")
    for old, new, count in pairs:
        assert t.count(old) == count, (name, old[:90], t.count(old))
        t = t.replace(old, new)
    p.write_bytes(t.replace("\n", ends).encode("utf-8"))


edit("walk.lm2", [(
    '''            # the row of the methods looked into has room for one more: 1 where no place could be had for it
            reads_place:
''', '''            # 1 where the method whose text is written is the KERNEL's: its cell of the root is one of those `components` alone gave (KernelArena kernel_end), the packages of the recipe
            # not among them. Where nobody told where the system ends, it is taken for the kernel's, as system_method takes it for the system's
            kernel_method:
                if: state\\arena\\system_end = 0U
                    return: 1
                top :@KernelLmx state\\method
                if: top = 0 || top\\parent = 0
                    return: 0
                while: top\\parent\\parent != 0
                    top := top\\parent
                root :@KernelLmx top\\parent
                cells :@@ (cast: (@@) root\\storage)
                at :size_t 0U
                while: at < state\\arena\\kernel_end && at < length(root)
                    if: (cast: (@byte) cells[at]) = (cast: (@byte) top)
                        return: 1
                    at := at + 1U
                return: 0
            # the row of the methods looked into has room for one more: 1 where no place could be had for it
            reads_place:
''', 1), (
    # a loop of a package may run in pieces
    '''                if: Walk\\state_to_int\\system_method(state) != 0 || state\\method = 0
                    return: 0
''', '''                if: Walk\\state_to_int\\kernel_method(state) != 0 || state\\method = 0
                    return: 0
''', 1), (
    # and carries the check of `running`
    '''                if: Walk\\state_to_int\\system_method(state) != 0 && (state\\protos = 0 || Unit\\state_node_to_int\\selected(state state\\method) = 0)
''', '''                if: Walk\\state_to_int\\kernel_method(state) != 0 && (state\\protos = 0 || Unit\\state_node_to_int\\selected(state state\\method) = 0)
''', 1)])

if (here / "ACCEPTANCE-ROWS.tsv").exists():
    shutil.copytree(here / "tests", tree / "lmx-dev/kernel-3/tests", dirs_exist_ok=True)
    table = tree / "tools/lmx_dev/acceptance_cases.tsv"
    if table.exists():
        rows = table.read_bytes()
        for row in (here / "ACCEPTANCE-ROWS.tsv").read_bytes().splitlines(keepends=True):
            if b"\n" + row.split(b"\t")[0] + b"\t" not in rows:
                rows += row
        table.write_bytes(rows)
print("applied: a loop of a package is checked for `running` and runs in pieces")
