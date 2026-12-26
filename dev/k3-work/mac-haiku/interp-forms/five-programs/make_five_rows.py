#!/usr/bin/env python3
"""Rows of the five probe programs of cloud-fable-3, taken as they are (26 December 2026, mac-haiku), for the interpreter road.
Each file's text is one text_expected_rule_to_int\\program row with the expected value of RULES.tsv (0 for all five; s1834_01a
has no row there and is expected 0 by its own checks). Usage (from the repository root):  python3 -B G.py KERNEL_TEST_FILE OUT.lm2
"""
import pathlib
import sys

PROGRAMS = ["s1852_01a", "s1852_01b", "s1852_01c", "s1834_01a", "s1834_02a"]
SRC = pathlib.Path("dev/k3-work/cloud-fable-3/programs")
text = pathlib.Path(sys.argv[1]).read_text(encoding="utf-8")
anchor = "        failed :int 0\n"
assert text.count(anchor) >= 1
rows = []
for name in PROGRAMS:
    body = (SRC / f"{name}.lm2").read_text(encoding="utf-8")
    assert '"' not in body
    esc = body.replace("\\", "\\\\").replace("\n", "\\n")
    rows.append(f"        # five programs as they are (26 December 2026): {name}\n"
                f"        failed := failed + InterpreterCheck\\text_expected_rule_to_int\\program(\"{esc}\" 0 0)\n")
i = text.index(anchor) + len(anchor)
pathlib.Path(sys.argv[2]).write_text(text[:i] + "".join(rows) + text[i:], encoding="utf-8")
print("rows:", len(rows))
