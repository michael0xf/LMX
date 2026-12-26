#!/usr/bin/env python3
# an Array declared from a value in parentheses, `p :[2][2]int (a * b)` (examples, 26 December 2026): the group was neither a written list nor the name of an Array, and nothing said so: the Array
# stayed zeros and the program answered 0 (astra s0710, hidden before by the refusal of the root's call). It is refused by words as every other such value is. Usage: apply_group.py KERNELFOLDER
import pathlib, sys

folder = pathlib.Path(sys.argv[1])
p = folder / "walk.lm2"
text = open(p, newline="").read()
old = """                    if: source_cell = 0 && chars_text = 0 && given_parts = 3U && given_last != 0 && (Printer\\arena_place\\field(arena given_last) = Printer\\field\\frame || Printer\\arena_place\\field(arena given_last) = Printer\\field\\atom)
"""
new = """                    if: source_cell = 0 && chars_text = 0 && given_parts = 3U && given_last != 0 && (Printer\\arena_place\\field(arena given_last) = Printer\\field\\frame || Printer\\arena_place\\field(arena given_last) = Printer\\field\\atom || (Printer\\arena_place\\field(arena given_last) = Printer\\field\\group && length((cast: (@KernelLmx) given_last@)) != 0U))
"""
if "\r\n" in text:
    old, new = old.replace("\n", "\r\n"), new.replace("\n", "\r\n")
assert text.count(old) == 1, text.count(old)
open(p, "w", newline="").write(text.replace(old, new))
