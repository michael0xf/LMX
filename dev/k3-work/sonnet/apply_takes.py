#!/usr/bin/env python3
# Item 36, sys.translate: a compiled method whose row takes only the graph (takes bit 1) is called: the helper of the unit already hands the Thread's graph to the
# row's thunk (Calls row_thunks_count_actuals_result_failure_graph), which refuses only the owner places and the places of a failure (bits 2 and 4). The emitter
# refused every bit. usage: python3 -I apply_takes.py TREE
import sys, pathlib
p = pathlib.Path(sys.argv[1]) / "lmx-dev/kernel-3/tests/sljit_emit.lm2"; b = p.read_bytes(); nl = "\r\n" if b"\r\n" in b else "\n"
s = b.decode("utf-8").replace("\r\n", "\n")
old = '''            if: row\\takes != 0U
                return: SljitRefusal\\reason\\told(s n "a call of a compiled method that takes an owner")
'''
new = '''            # a row that takes the graph alone is called: the helper hands the Thread's graph to its thunk
            if: (row\\takes & 6U) != 0U
                return: SljitRefusal\\reason\\told(s n "a call of a compiled method that takes an owner")
'''
assert s.count(old) == 1, s.count(old)
p.write_bytes(s.replace(old, new).replace("\n", nl).encode("utf-8"))
print("applied takes")
