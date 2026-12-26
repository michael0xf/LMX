#!/usr/bin/env python3
"""Program rows for the interpreter road (26 December 2026, mac-haiku): each program of this folder, as one
text_expected_rule_to_int\\program row with expected 0 (the same shape as the rows of tests/interpreter_check.lm2).
The include line of a program is for the translator's C and is left out of the row.
Usage (from the repository root):  python3 -B G.py KERNEL_TEST_FILE OUT.lm2
"""
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
text = pathlib.Path(sys.argv[1]).read_text(encoding="utf-8")
anchor = "        failed :int 0\n"
assert text.count(anchor) >= 1
rows = []
for f in sorted(HERE.glob("p*.lm2")):
    body = f.read_text(encoding="utf-8")
    body = body.split("\n", 2)[2] if body.startswith("include:") else body   # drop the include line and the blank line
    esc = body.replace("\\", "\\\\").replace("\n", "\\n")
    rows.append(f"        # program road (26 December 2026): {f.stem}\n"
                f"        failed := failed + InterpreterCheck\\text_expected_rule_to_int\\program(\"{esc}\" 0 0)\n")
i = text.index(anchor) + len(anchor)
pathlib.Path(sys.argv[2]).write_text(text[:i] + "".join(rows) + text[i:], encoding="utf-8")
print("rows:", len(rows))
