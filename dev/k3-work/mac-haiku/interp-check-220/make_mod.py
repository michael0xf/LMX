"""The interpreter check of the kernel tests with three cases changed (mac-haiku, for opus, 26 December 2026): the three written counts that
the rule refuses where they are resolved (array 7 (4), (5), (6)) expect the words of the Array's shape and the flow refused, instead of
the uncaught failure at run. Every other line stays as it is. Reads the test of the kernel tests, writes a copy into this folder."""
import sys
from pathlib import Path

SRC = Path("lmx-dev/kernel-3/tests/interpreter_check.lm2")
OUT = Path("dev/k3-work/mac-haiku/interp-check-220/interpreter_check_mod.lm2")
SENTENCE = "the Array does not take that shape: its written extents and the source's differ"
UNCAUGHT = "a failure that no caller handles left the method that was started"

text = SRC.read_text(encoding="utf-8")
lines = text.split("\n")

def replace_once(lines, old, new):
    hits = [i for i, line in enumerate(lines) if line == old]
    if len(hits) != 1:
        sys.exit(f"expected one line, found {len(hits)}: {old[:90]}")
    lines[hits[0]] = new
    return hits[0] + 1

changed = []
changed.append(replace_once(lines,
    "        # array 7 (4): a declaration of [3]int with a shorter value fills nothing: the uncaught failure",
    "        # array 7 (4): a declaration of [3]int with a shorter list (2 of 3) is invalid: when every extent is written, a flat list holds exactly as many elements as the extents give (LMX_semantics :2066); refused where it is resolved, flow refused, with the words of the Array's shape"))
changed.append(replace_once(lines,
    '        failed := failed + InterpreterCheck\\text_expected_rule_to_int\\program("main:\\n    return: int\\n    run:\\n        u :[3]int [1 2]\\n        return: 0\\n" 0 "' + UNCAUGHT + '")',
    '        failed := failed + InterpreterCheck\\text_expected_rule_to_int\\program("main:\\n    return: int\\n    run:\\n        u :[3]int [1 2]\\n        return: 0\\n" 0 "' + SENTENCE + '")'))
changed.append(replace_once(lines,
    "        # array 7 (5): [2][3]int := six flat elements is taken, the length is 6; five flat elements is the uncaught failure; m[i][j] is not read by the interpreter yet and is not checked",
    "        # array 7 (5): [2][3]int := six flat elements is taken, the length is 6; five flat elements is invalid for [2][3]int, and an assigned flat Array follows the same rule (LMX_semantics :2066): refused where the assignment is resolved, flow refused; m[i][j] is not read by the interpreter yet and is not checked"))
changed.append(replace_once(lines,
    '        failed := failed + InterpreterCheck\\text_expected_rule_to_int\\program("main:\\n    return: int\\n    run:\\n        m :[2][3]int\\n        m := [1 2 3 4 5]\\n        return: 0\\n" 0 "' + UNCAUGHT + '")',
    '        failed := failed + InterpreterCheck\\text_expected_rule_to_int\\program("main:\\n    return: int\\n    run:\\n        m :[2][3]int\\n        m := [1 2 3 4 5]\\n        return: 0\\n" 0 "' + SENTENCE + '")'))
changed.append(replace_once(lines,
    "        # array 7 (6): [][3]int := six flat elements is taken, the length is 6; five flat elements is the uncaught failure",
    "        # array 7 (6): [][3]int := six flat elements is taken, the length is 6; five flat elements cannot be repaired by padding or truncation (LMX_semantics :2064: `[][3]int: [1 2 3 4 5]`): refused where the assignment is resolved, flow refused"))
changed.append(replace_once(lines,
    '        failed := failed + InterpreterCheck\\text_expected_rule_to_int\\program("main:\\n    return: int\\n    run:\\n        m :[][3]int\\n        m := [1 2 3 4 5]\\n        return: 0\\n" 0 "' + UNCAUGHT + '")',
    '        failed := failed + InterpreterCheck\\text_expected_rule_to_int\\program("main:\\n    return: int\\n    run:\\n        m :[][3]int\\n        m := [1 2 3 4 5]\\n        return: 0\\n" 0 "' + SENTENCE + '")'))
OUT.write_text("\n".join(lines), encoding="utf-8", newline="\n")
print("changed lines (new numbering as in the source):", changed)
