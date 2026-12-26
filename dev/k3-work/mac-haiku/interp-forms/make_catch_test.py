#!/usr/bin/env python3
"""Items 6 and 7 rows (opus, 26 December 2026) on the interpreter's road.

The rows of tests/interpreter_check.lm2 that wait for the words of today's refusals (rows 17, 58, 74, 158, 159) stay as they are:
an implicit failure that no catch takes ends with the same words as before (the root keeps them). The rows added here check
the behaviour with `catch: interpreter:` (LMX_semantics :1849, :1852): the null read, the null write, the division, the
compound division, the division inside a method, the index control, and the cloud-fable-3 letter's group catch
`int: code extra` (LMX_semantics :1834, :1859) with its control of two single declarations. The programs of the last two are
written as .lm2 files for the translator's road too.

Usage (from the repository root):
    python3 -B dev/k3-work/mac-haiku/interp-forms/make_catch_test.py KERNEL_TEST_FILE OUT.lm2 PROGRAMS_DIR
"""
import pathlib
import sys

M_GROUP = ("M:\n    v :int\n    return: int\n    check:\n        throws: Bad\n        if: v < 0\n            throw: Bad(v * 2, 3)\n        return: v\n")
ROWS = [
    ("one", "division by the integer zero, caught by catch: interpreter:",
     "x :int 0\n        r :int 0\n        r := 1 / x\n        catch:\n            interpreter:\n                r := 7\n        return: r - 7", 0),
    ("one", "division by zero in a compound assignment, caught",
     "x :int 1\n        r :int 0\n        x /= 0\n        catch:\n            interpreter:\n                r := 7\n        return: r - 7", 0),
    ("program", "a division by zero in a method called by main, caught in main",
     "r:\n    a :int\n    b :int a / 0\n    return: int\n    sub:\n        return: b\nmain:\n    return: int\n    run:\n        got :int 7\n        got := r\\sub(3)\n        catch:\n            interpreter:\n                got := 0\n        return: got\n", 0),
    ("one", "a read through a null pointer, caught by catch: interpreter: (LMX_semantics :1852)",
     "z :@int 0\n        r :int 0\n        r := z@\n        catch:\n            interpreter:\n                r := 7\n        return: r - 7", 0),
    ("one", "a write through a null pointer, caught",
     "z :@int 0\n        r :int 0\n        z@ := 1\n        catch:\n            interpreter:\n                r := 7\n        return: r - 7", 0),
    ("one", "control: an index past the end is the same implicit failure, caught (LMX_semantics :1852)",
     "xs :[3]int [1 2 3]\n        r :int 0\n        r := xs[5]\n        catch:\n            interpreter:\n                r := 7\n        return: r - 7", 0),
    ("program", "cloud-fable-3 letter, item 6: a catch with the group `int: code extra`, the payload of Bad(-8, 3): r is -77, so 0",
     M_GROUP + "main:\n    return: int\n    run:\n        r :int 0\n        r := M\\check(-4)\n        catch:\n            int: code extra\n            Bad:\n                r := code * 10 + extra\n        return: r + 77\n", 0),
    ("program", "control of item 6: the same catch with two single declarations (already right): 0",
     M_GROUP + "main:\n    return: int\n    run:\n        r :int 0\n        r := M\\check(-4)\n        catch:\n            code :int\n            extra :int\n            Bad:\n                r := code * 10 + extra\n        return: r + 77\n", 0),
]
programs_dir = pathlib.Path(sys.argv[3])
programs_dir.mkdir(parents=True, exist_ok=True)


def escaped(text):
    return text.replace("\\", "\\\\").replace("\n", "\\n")


text = open(sys.argv[1], encoding="utf-8").read()
anchor = "        failed :int 0\n"
if text.count(anchor) < 1:
    sys.exit("anchor not found")
out = []
n_program = 0
for kind, label, body, expected in ROWS:
    if kind == "one":
        out.append(f"        # items 6 and 7 (26 December 2026): {label}\n"
                   f"        failed := failed + InterpreterCheck\\text_value_rule_to_int\\one(\"{escaped(body)}\" {expected} \"\" \"\" 0 0)\n")
    else:
        out.append(f"        # items 6 and 7 (26 December 2026): {label}\n"
                   f"        failed := failed + InterpreterCheck\\text_expected_rule_to_int\\program(\"{escaped(body)}\" {expected} 0)\n")
        n_program += 1
        (programs_dir / f"catch-program-{n_program}.lm2").write_text("include: \"<stddef.h>\"\n\n" + body, encoding="utf-8")
i = text.index(anchor) + len(anchor)
pathlib.Path(sys.argv[2]).write_text(text[:i] + "".join(out) + text[i:], encoding="utf-8")
print("written", sys.argv[2], "with", len(ROWS), "added rows; the original rows stay; programs:", n_program)
