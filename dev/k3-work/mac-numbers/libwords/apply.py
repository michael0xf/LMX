#!/usr/bin/env python3
# `splice`, `replaceRange`, `foldl`, `hasPrefix` … are on the walk's list of words of the language that are not written; the tool reads the connected library only when a call
# is marked, and only a call refused as «no method of this name» was marked. So the library of the author's operations was never read for them (opus, 28 December: «it is not
# written a second time in the kernel»). Both sentences mark the call.
#   python3 -B apply.py TREE   (unit.lm2; over release 229)
import pathlib, sys

tree = pathlib.Path(sys.argv[1])
p = tree / "lmx-dev/kernel-3/kernel/unit.lm2"
t = p.read_bytes().decode("utf-8")
ends = "\r\n" if "\r\n" in t else "\n"
t = t.replace("\r\n", "\n")
old = '''                    if: Memory\\text\\measure(whys) = 39U && Memory\\left_right_count\\compare(whys "The program has no method of this name." 39U) = 0
'''
new = '''                    if: (Memory\\text\\measure(whys) = 39U && Memory\\left_right_count\\compare(whys "The program has no method of this name." 39U) = 0) || (Memory\\text\\measure(whys) = 45U && Memory\\left_right_count\\compare(whys "This word of the language is not written yet." 45U) = 0)
'''
assert t.count(old) == 1, t.count(old)
p.write_bytes(t.replace(old, new).replace("\n", ends).encode("utf-8"))
print("applied: the listed words of the library mark the call too")
