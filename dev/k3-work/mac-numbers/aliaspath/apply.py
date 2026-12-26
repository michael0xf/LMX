#!/usr/bin/env python3
# An alias of a signature given by a path, `NoArgs :: @(sigs\no_args)`, at the root of a program with a root call lost its typedef (`'NoArgs' undeclared`): the path's name is
# `\`, and the search among the siblings took the root call `Probe\run()` for the signature. A path is no sibling's name (opus, found by coder).
#   python3 -B apply.py TREE   (over the join of 224 or 223: kernel/walk.lm2, aliases)
import pathlib, shutil, sys

here = pathlib.Path(__file__).resolve().parent
tree = pathlib.Path(sys.argv[1])
p = tree / "lmx-dev/kernel-3/kernel/walk.lm2"
t = p.read_bytes().decode("utf-8")
ends = "\r\n" if "\r\n" in t else "\n"
t = t.replace("\r\n", "\n")
old = '''                                    while: shape_name != 0 && look < length(module) && shape = 0
                                        if: Printer\\arena_place\\field(arena cells + look) = Printer\\field\\frame && Names\\arena_slot\\lookup(arena cells + look) = shape_name
'''
assert t.count(old) == 1, t.count(old)
new = '''                                    # a path is no sibling's name: its `\\` would name a root call, `Probe\\run()`
                                    pathed :int 0
                                    if: shape_name != 0 && length(shape_name) = 1U && ((cast: (@char) shape_name\\storage))[0] = '\\\\'
                                        pathed := 1
                                    while: shape_name != 0 && pathed = 0 && look < length(module) && shape = 0
                                        if: Printer\\arena_place\\field(arena cells + look) = Printer\\field\\frame && Names\\arena_slot\\lookup(arena cells + look) = shape_name
'''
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
print("applied: a signature's path is no sibling's name")
