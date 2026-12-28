#!/usr/bin/env python3
# The flat alias of an Array at the interpreter (opus, 28 December; mac-haiku's f6_c234a): `alias :@[]int @target` with `target :[2][2]int` is compiled, and the interpreter
# refused «a place of this TYPE is not interpreted yet»: it asked the place for as many axes as the Array has. A place `@[]T`, one axis with no written count, takes the address of
# an Array of the same element of any axes: the elements stand flat in row order (TERNARY_AND_SLICES section 4, a single index is the flat element).
#   python3 -B apply.py TREE   (interpreter.lm2; over release 228)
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
        assert t.count(old) == count, (name, old[:80], t.count(old))
        t = t.replace(old, new)
    p.write_bytes(t.replace("\n", ends).encode("utf-8"))


edit("interpreter.lm2", [
    ('''                    agreed :int (cast: (int) (length(ours) = length(theirs)))
                    axis :size_t 0U
''', '''                    # a place of one axis with no written count takes the Array flat, whatever its axes
                    if: length(ours) = 1U && length(theirs) > 1U
                        only :@byte (cast: (@byte) Records\\owner_index_to_ref\\read(ours 0U))
                        if: only = 0 || Records\\value\\type_of(only) != Types\\arena_to_ref_lmx\\size(state\\arena)
                            return: 1
                    agreed :int (cast: (int) (length(ours) = length(theirs)))
                    axis :size_t 0U
''', 1),
])
if (here / "ACCEPTANCE-ROWS.tsv").exists():
    shutil.copytree(here / "tests", tree / "lmx-dev/kernel-3/tests", dirs_exist_ok=True)
    table = tree / "tools/lmx_dev/acceptance_cases.tsv"
    if table.exists():
        rows = table.read_bytes()
        for row in (here / "ACCEPTANCE-ROWS.tsv").read_bytes().splitlines(keepends=True):
            if b"\n" + row.split(b"\t")[0] + b"\t" not in rows:
                rows += row
        table.write_bytes(rows)
print("applied: a place `@[]T` takes an Array of several axes flat, at the interpreter")
