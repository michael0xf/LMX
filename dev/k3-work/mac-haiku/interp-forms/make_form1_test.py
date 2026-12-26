#!/usr/bin/env python3
"""Form 1 rows (opus, 26 December 2026): assignment inside an actual expression, `(x := n)`.

Each program is written twice from one text: as an interpreter row (the harness of tests/interpreter_check.lm2, the
program's root `main:`, with its expected value) and as a .lm2 file for the translator's road (the entry `main\\run`),
which is the reference: the same answer, the same rule. Programs that check their own values return 0 when every check holds.

Usage (from the repository root):
    git show 80b4601155:lmx-dev/kernel-3/tests/interpreter_check.lm2 | python3 -B dev/k3-work/mac-haiku/interp-forms/make_form1_test.py - OUT.lm2 PROGRAMS_DIR
"""
import pathlib
import sys

PROGRAMS = [
    ("s2402-02a", "book list s2402/02a: y :int (x := 7); 10 * x + y is 77",
     "main:\n    return: int\n    run:\n        x :int 3\n        y :int (x := 7)\n        return: 10 * x + y\n", 77),
    ("s2402-02b", "book list s2402/02b: y :int (x := 0); 10 * x + y is 0",
     "main:\n    return: int\n    run:\n        x :int 3\n        y :int (x := 0)\n        return: 10 * x + y\n", 0),
    ("s0115-02b", "book list s0115/02b: result :int 1 && (x := 8); return x is 8",
     "main:\n    return: int\n    run:\n        x :int 2\n        result :int 1 && (x := 8)\n        return: x\n", 8),
    ("neighbour-book-1215", "book LMX_semantics :1215: 1 + (v := 2) + 3 is 6 and writes 2; t * 10 + v is 62",
     "main:\n    return: int\n    run:\n        v :int 0\n        t :int 1 + (v := 2) + 3\n        return: t * 10 + v\n", 62),
    ("nested-in-source", "an embedded assignment inside the source of another: x := (y0 := 2) + 5 gives 7 for both",
     "main:\n    return: int\n    run:\n        x :int 0\n        y0 :int 0\n        t :int (x := (y0 := 2) + 5)\n"
     "        if: t != 7\n            return: 1\n        if: x != 7\n            return: 2\n        if: y0 != 2\n            return: 3\n        return: 0\n", 0),
    ("and-demand", "0 && (x := 9) writes nothing (LMX_semantics :1208): x stays 5, the result is 0",
     "main:\n    return: int\n    run:\n        x :int 5\n        r :int 0 && (x := 9)\n"
     "        if: r != 0\n            return: 1\n        if: x != 5\n            return: 2\n        return: 0\n", 0),
    ("or-demand", "1 || (x := 9) writes nothing: x stays 5, the result is 1",
     "main:\n    return: int\n    run:\n        x :int 5\n        r :int 1 || (x := 9)\n"
     "        if: r != 1\n            return: 1\n        if: x != 5\n            return: 2\n        return: 0\n", 0),
    ("call-in-source", "an embedded assignment whose source is a method call: x := Helper\\get() gives 8",
     "Helper:\n    return: int\n    get:\n        return: 4 * 2\n\nmain:\n    return: int\n    run:\n        x :int 0\n"
     "        t :int (x := Helper\\get())\n        if: t != 8\n            return: 1\n        if: x != 8\n            return: 2\n        return: 0\n", 0),
    ("while-condition", "while: (c := c - 1) > 0 runs its condition with the write each time: n is 2 and c is 0",
     "main:\n    return: int\n    run:\n        n :int 0\n        c :int 3\n        while: (c := c - 1) > 0\n            n := n + 1\n"
     "        if: n != 2\n            return: 1\n        if: c != 0\n            return: 2\n        return: 0\n", 0),
    ("if-condition", "if: (x := 3) = 3 takes its branch, and x is 3",
     "main:\n    return: int\n    run:\n        x :int 0\n        if: (x := 3) = 3\n            if: x != 3\n                return: 2\n            return: 0\n        return: 1\n", 0),
]

def escaped(program):
    """A program inside an LMX string literal: a backslash is written twice, a line break as \\n (the rows of tests/interpreter_check.lm2)."""
    return program.replace("\\", "\\\\").replace("\n", "\\n")

src_path, out_path, programs_dir = sys.argv[1], sys.argv[2], pathlib.Path(sys.argv[3])
text = sys.stdin.read() if src_path == "-" else open(src_path, encoding="utf-8").read()
anchor = "        failed :int 0\n"
if text.count(anchor) < 1:
    sys.exit("anchor 'failed :int 0' not found")
# the first occurrence is the run method of group InterpreterCheck (its own first line of cases)
rows = []
programs_dir.mkdir(parents=True, exist_ok=True)
for name, label, program, expected in PROGRAMS:
    rows.append(f"        # form 1 (26 December 2026): {label}\n"
                f"        failed := failed + InterpreterCheck\\text_expected_rule_to_int\\program(\"{escaped(program)}\" {expected} 0)\n")
    (programs_dir / f"form1-{name}.lm2").write_text("include: \"<stddef.h>\"\n\n" + program, encoding="utf-8")
i = text.index(anchor) + len(anchor)
pathlib.Path(out_path).write_text(text[:i] + "".join(rows) + text[i:], encoding="utf-8")
print("written", out_path, "with", len(PROGRAMS), "form 1 rows;", len(PROGRAMS), "programs in", programs_dir)
