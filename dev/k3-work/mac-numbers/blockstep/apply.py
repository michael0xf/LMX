#!/usr/bin/env python3
# A step by name through a bare `@` declared by a `@:` block (`@:` / `    info := Get\\run()`), which `info :@ Get\\run()` takes: the block's cell is the frame `:=`, not
# a declaration, so the path was not read by name (the library's `slice`, plan item 37; LMX_semantics after :93).
#   python3 -B apply.py TREE   (walk.lm2; over release 229)
import pathlib, shutil, sys

here = pathlib.Path(__file__).resolve().parent
tree = pathlib.Path(sys.argv[1])
p = tree / "lmx-dev/kernel-3/kernel/walk.lm2"
t = p.read_bytes().decode("utf-8")
ends = "\r\n" if "\r\n" in t else "\n"
t = t.replace("\r\n", "\n")
old = '''                    if: Walk\\state_to_int\\find(state) = 1 && state\\found = Types\\arena_to_ref_lmx\\lmx_pointer(arena)
                        answer := 1
                state\\wanted := kept_wanted
'''
new = '''                    if: Walk\\state_to_int\\find(state) = 1 && state\\found = Types\\arena_to_ref_lmx\\lmx_pointer(arena)
                        answer := 1
                # `info := value` of a `@:` block declares a bare `@` too, and its cell is the frame `:=`
                if: answer = 0 && met\\cell != 0 && met\\type = Types\\arena_to_ref_lmx\\pointer(arena)
                    # `@: a b`, the inputs: a name of the block stands as an atom; `info := value`: the frame `:=`
                    cell_field :int Printer\\arena_place\\field(arena met\\cell)
                    if: cell_field = Printer\\field\\atom || (cell_field = Printer\\field\\frame && Printer\\arena_name_word\\equals(arena Names\\arena_slot\\lookup(arena met\\cell) ":=") != 0)
                        answer := 1
                state\\wanted := kept_wanted
'''
assert t.count(old) == 1, t.count(old)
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
print("applied: a step by name through a bare place of a `@:` block")
