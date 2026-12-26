#!/usr/bin/env python3
"""Block-form rows of an implicit failure caught by catch: interpreter: (26 December 2026, mac-haiku).

The same failures as make_catch_test.py, but the failing statement and its catch stand in one block (`---`), as in
kernel-3/tests/catch_after_call.lm2: the catch is taken to belong to the block it stands in. Expected 0 for each row.
Usage (from the repository root):  python3 -B G.py KERNEL_TEST_FILE OUT.lm2
"""
import pathlib
import sys

ROWS = [
    ("index past the end, in a block", "xs :[3]int [1 2 3]\n        r :int 0\n        ---\n            r := xs[5]\n            catch:\n                interpreter:\n                    r := 7\n        ---\n        return: r - 7"),
    ("division by the integer zero, in a block", "x :int 0\n        r :int 0\n        ---\n            r := 1 / x\n            catch:\n                interpreter:\n                    r := 7\n        ---\n        return: r - 7"),
    ("null read, in a block", "z :@int 0\n        r :int 0\n        ---\n            r := z@\n            catch:\n                interpreter:\n                    r := 7\n        ---\n        return: r - 7"),
    ("null write, in a block", "z :@int 0\n        r :int 0\n        ---\n            z@ := 1\n            catch:\n                interpreter:\n                    r := 7\n        ---\n        return: r - 7"),
]
text = pathlib.Path(sys.argv[1]).read_text(encoding="utf-8")
anchor = "        failed :int 0\n"
assert text.count(anchor) >= 1
def escaped(t):
    return t.replace("\\", "\\\\").replace("\n", "\\n")
out = []
for label, body in ROWS:
    out.append(f"        # block form (26 December 2026): {label}\n"
               f"        failed := failed + InterpreterCheck\\text_value_rule_to_int\\one(\"{escaped(body)}\" 0 \"\" \"\" 0 0)\n")
i = text.index(anchor) + len(anchor)
pathlib.Path(sys.argv[2]).write_text(text[:i] + "".join(out) + text[i:], encoding="utf-8")
print("written", sys.argv[2], "rows:", len(ROWS))
