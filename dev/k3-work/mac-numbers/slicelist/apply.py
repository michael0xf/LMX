#!/usr/bin/env python3
# `a[0:2] := [7 8]` by a letter wrote the address of the list into the elements and said nothing (release 230: 200 200); the translator refuses the same store. The interpreter
# refuses it now in the translator's words (opus, 28 December, for 231); the form itself is slicestore's, for 232.
#   python3 -B apply.py TREE   (interpreter.lm2; over release 230)
import pathlib, shutil, sys

here = pathlib.Path(__file__).resolve().parent
tree = pathlib.Path(sys.argv[1])
p = tree / "lmx-dev/kernel-3/kernel/interpreter.lm2"
t = p.read_bytes().decode("utf-8")
ends = "\r\n" if "\r\n" in t else "\n"
t = t.replace("\r\n", "\n")
old = r'''                base :@byte (cast: (@byte) record\storage)
                given :@byte Interpreter\state_slot_to_ref_byte\arrayed(state value)
'''
new = r'''                base :@byte (cast: (@byte) record\storage)
                # a written list as the source (`:=` and `.:`) is not written here yet: it is refused in the translator's words, never written as the address of the list
                if: Printer\arena_place\field(arena value) = Printer\field\square
                    list_word :@KernelLmx Names\arena_slot\lookup(arena value)
                    if: list_word = 0 || length(list_word) < 2U
                        return: Interpreter\state_rule_to_int\refuse(state "A written list as the source of a store into a slice is not written yet.")
                given :@byte Interpreter\state_slot_to_ref_byte\arrayed(state value)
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
print("applied: a written list into a slice is refused by a letter")
