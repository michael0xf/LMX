#!/usr/bin/env python3
# The mend of 225 (at_limit_declared): an Array with no written value was decided a constant and had no table (`&lm_tab1` undeclared). A constant is only a written,
# finished value of a size the table takes (at most 1048576 elements), with a TYPE L1 spells in C; else the Array is made as before (or in the frame).
# usage: python3 -I apply_value.py TREE (over apply_readonly and apply_framed laid)
import sys, pathlib
p = pathlib.Path(sys.argv[1]) / "lmx-dev/kernel-3/kernel/walk.lm2"; b = p.read_bytes(); nl = "\r\n" if b"\r\n" in b else "\n"
s = b.decode("utf-8").replace("\r\n", "\n")
old = '''                if: system = 0 || (Walk\\arena_type_to_int\\integral(arena element) = 0 && (class = 0 || class != Types\\arena_to_ref_lmx\\floating_class(arena)))
                    return: -1
                if: listed != 0 && spelled = 0 && cells = 0 && record = 0
'''
new = '''                if: system = 0 || (Walk\\arena_type_to_int\\integral(arena element) = 0 && (class = 0 || class != Types\\arena_to_ref_lmx\\floating_class(arena)))
                    return: -1
                if: L1Text\\ctype\\of((cast: (@char) system\\storage), length(system)) = 0
                    return: -1
                # a constant is a written, finished value of a size the table takes: a local with no written value has nothing to lay down (zeros, made as
                # before, or in the frame); so a decided constant always has its table
                if: framing = 0 && ((listed = 0 && spelled = 0) || count > 1048576U)
                    return: -1
                if: listed != 0 && spelled = 0 && cells = 0 && record = 0
'''
assert s.count(old) == 1, s.count(old)
p.write_bytes(s.replace(old, new).replace("\n", nl).encode("utf-8"))
print("applied value")
