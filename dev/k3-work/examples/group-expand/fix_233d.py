#!/usr/bin/env python3
# Over base233 (233D), which holds apply_cells: A METHOD BETWEEN THE FIELDS IS NO FIELD of the group a Structure stands for (row assign_method_between, 136):
# it is neither a place nor a value, and nothing writes over it. Usage: fix_233d.py KERNELFOLDER
import pathlib, sys

p = pathlib.Path(sys.argv[1]) / "walk.lm2"
t = open(p, newline="").read()
crlf = "\r\n" in t
if crlf:
    t = t.replace("\r\n", "\n")
old = r'''                if: label = 0
                    return: 2
                out[0] := (cast: (@) label)
                return: 0
        ---
        state_structure_member_to_ref_lmx:'''
new = r'''                if: label = 0
                    return: 2
                # a method between the fields is no field: it is neither a place nor a value of the group, and nothing writes over it
                under :@KernelLmx Builder\arena_level_name_to_ref_lmx\only(arena structure label)
                if: under != 0
                    steps :@@ (cast: (@@) under\storage)
                    at :size_t 0U
                    while: at < length(under)
                        head :@KernelLmx Names\arena_slot\lookup(arena steps + at)
                        if: head != 0 && Printer\arena_name_word\equals(arena head "return") != 0
                            return: 1
                        at := at + 1U
                out[0] := (cast: (@) label)
                return: 0
        ---
        state_structure_member_to_ref_lmx:'''
assert t.count(old) == 1, t.count(old)
t = t.replace(old, new)
if crlf:
    t = t.replace("\n", "\r\n")
open(p, "w", newline="").write(t)
print("laid: a method between the fields is passed over")
