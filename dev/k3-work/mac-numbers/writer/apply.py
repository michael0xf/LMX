#!/usr/bin/env python3
# A block of names under a head that is no plain name is written before a colon (opus, for 225): `[]int(a, b)` reads back as a value of `[]int` (a TYPE glued to a bracket), so
# `[]int: a, b` is written; the same for `[2]int`, `[]a`, `[][]int` (the head begins with a square) and `@int`, `@[]@` (with `@`). mac-sonnet's two rules are in these two.
#   python3 -B apply.py TREE   (over the join of 224 or 223: kernel/writer.lm2, colon_headed)
import pathlib, shutil, sys

here = pathlib.Path(__file__).resolve().parent

p = pathlib.Path(sys.argv[1]) / "lmx-dev/kernel-3/kernel/writer.lm2"
t = p.read_bytes().decode("utf-8")
ends = "\r\n" if "\r\n" in t else "\n"
t = t.replace("\r\n", "\n")
old = '''                if: Printer\\arena_place\\field(arena parts) = Printer\\field\\group
                    return: 1
                # a word with its suffix before a colon, `char@: x`
'''
assert t.count(old) == 1, t.count(old)
new = '''                if: Printer\\arena_place\\field(arena parts) = Printer\\field\\group
                    return: 1
                # a TYPE glued to a bracket is a value of it (`[]int (1 2 3)`): a block of names under a head that begins with a square or with `@` stands before a colon
                if: Printer\\arena_place\\field(arena parts) = Printer\\field\\square
                    return: 1
                if: length(name) > 1U && Printer\\arena_place\\field(arena parts) = Printer\\field\\atom
                    first_word :@KernelLmx Names\\arena_slot\\lookup(arena parts)
                    if: first_word != 0 && length(first_word) != 0U && ((cast: (@char) first_word\\storage))[0] = '@'
                        return: 1
                # a word with its suffix before a colon, `char@: x`
'''
p.write_bytes(t.replace(old, new).replace("\n", ends).encode("utf-8"))
if (here / "ACCEPTANCE-ROWS.tsv").exists():
    shutil.copytree(here / "tests", pathlib.Path(sys.argv[1]) / "lmx-dev/kernel-3/tests", dirs_exist_ok=True)
    table = pathlib.Path(sys.argv[1]) / "tools/lmx_dev/acceptance_cases.tsv"
    if table.exists():
        rows = table.read_bytes()
        for row in (here / "ACCEPTANCE-ROWS.tsv").read_bytes().splitlines(keepends=True):
            if b"\n" + row.split(b"\t")[0] + b"\t" not in rows:
                rows += row
        table.write_bytes(rows)
print("applied: a block under a TYPE head stands before a colon")
