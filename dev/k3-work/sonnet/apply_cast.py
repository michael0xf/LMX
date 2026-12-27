#!/usr/bin/env python3
# DO NOT LAY (27 December): the census with it: graph_tool_types right, interpreter_parent and interpreter_stopped answer otherwise than C. The casts are right; behind
# the refusal stands that `@Held` of a unit is a node of the text's graph, where the kernel's `layout` is not seen, so the interpreter called inside refuses a cast.
# Item 36, sys.translate: a pointer turned into an integer of the pointer's width (`(cast: (uintptr_t) p)`) is the value as it is, as C gives it. The emitter refused
# every pointer turned into a number. A narrower integer stays refused. usage: python3 -I apply_cast.py TREE
import sys, pathlib

p = pathlib.Path(sys.argv[1]) / "lmx-dev/kernel-3/tests/sljit_emit.lm2"
b = p.read_bytes()
nl = "\r\n" if b"\r\n" in b else "\n"
s = b.decode("utf-8").replace("\r\n", "\n")
old = '''            if: held = 3 || held = 8
                return: 15
            if: wanted = 4 || wanted = 5
'''
new = '''            # a pointer as an integer of its own width is the value as it is
            if: held = 3 && wanted = 2 && sizeof(@) = 8U
                return: 0
            if: held = 3 || held = 8
                return: 15
            if: wanted = 4 || wanted = 5
'''
assert s.count(old) == 1, s.count(old)
p.write_bytes(s.replace(old, new).replace("\n", nl).encode("utf-8"))
print("applied cast")
