#!/usr/bin/env python3
# Over 232x (which holds admit-compatible 85e5dc626): the first test of a record is on the way of an input of a method that a letter calls, and there an
# incompatible Structure must be refused at the entry, so that the asker hears `undelivered` (row model_input). That one place asks `passes` alone again;
# the store into a place or an element and the pointer result keep asking `modeled`. Usage: fix_232x.py KERNELFOLDER
import pathlib, sys

p = pathlib.Path(sys.argv[1]) / "interpreter.lm2"
t = open(p, newline="").read()
crlf = "\r\n" in t
if crlf:
    t = t.replace("\r\n", "\n")
old = """passes(state type value\\type) = 0 && Interpreter\\state_type_value_to_int_route\\modeled(state type value) = 0 && value\\magnitude != 0ULL)
                        return: 0
"""
new = """passes(state type value\\type) = 0 && value\\magnitude != 0ULL)
                        return: 0
"""
assert t.count(old) == 1, t.count(old)
t = t.replace(old, new)
if crlf:
    t = t.replace("\n", "\r\n")
open(p, "w", newline="").write(t)
print("laid: the first test of a record refuses an incompatible Structure again")
