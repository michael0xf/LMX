# ORACLE-PATH-CALLS-20261222.txt: portion 2 of the oracle for paths, the paths that hold a call. No record of any
# reference has such a source, so the cases are new, in the format of tests/reader-own-reference.txt
# (`== name source-bytes tree-bytes mode`, the source with every backslash doubled, the tree). By hand, from the
# sentences of html/LMX_grammar.en.md; nothing of the Reader was read or run.
import sys, io
sys.path.insert(0, "dev/k3-actors/fable/oracle")
from oracle_lib import *
x, y, i = A("x"), A("y"), A("i")
N = lambda t: A(str(t))
P = lambda *steps: F("\\", *steps)
SLOT = "«`S\\field\\method(args)` is retained as one LMX Structure headed `\\`. Ordinary slots of its `storage` contain pointers. A computation Structure in a slot is evaluated to obtain the pointer for the next transition» (:1083): the call is the last slot of the path, a Frame of its own"
SAME = "the same graph as the line above: «whether a body was written in parentheses, in short form or as a block is a spelling and is not retained» (:987)"
CASES = [
 ("path_call_last", "S\\f(x)\n", S(P(A("S"), F("f", x))), SLOT),
 ("path_call_last_colon", "S\\f: x\n", S(P(A("S"), F("f", x))), SAME + "; record 820 of the set has it so for `stack\\items[i]: x`"),
 ("path_call_after_two_steps", "S\\f\\g(x)\n", S(P(A("S"), A("f"), F("g", x))), SLOT + "; the steps before it are plain slots"),
 ("path_call_after_two_steps_colon", "S\\f\\g: x\n", S(P(A("S"), A("f"), F("g", x))), SAME),
 ("path_call_then_call", "S\\f(x)\\g(y)\n", S(P(A("S"), F("f", x), F("g", y))), SLOT + "; a call in the middle is the «computation Structure in a slot» whose result gives the next transition"),
 ("path_call_then_call_colon", "S\\f(x)\\g: y\n", S(P(A("S"), F("f", x), F("g", y))), SAME),
 ("path_call_indexed", "S\\f(x)[i]\n", S(P(A("S"), F("var[]", F("f", x), i))), SLOT + "; an index after a call is the operation `var[]` over the call and the index (the accepted index_on_call), and it stands in the step, as the accepted index_path_step has `s\\m[i][j]`"),
 ("path_call_from_scope", "\\f(x)\n", S(P(F("f", x))), "«Leading `\\` selects lexical scope, as in `\\state`» (:1085): the Structure headed `\\` with one slot (the accepted backslash_scope_prefix), here the call"),
 ("path_call_from_scope_colon", "\\f: x\n", S(P(F("f", x))), SAME),
 ("path_call_occurrence", "S\\(1)f(x)\n", S(P(A("S"), C(S(N(1)), F("f", x)))), "«`S\\(number)field`. The whole `(number)field` head is retained, with the number expression and name or call inside» (:1095): one composite step of two parts, the group of the number and the call. D for the place of the call INSIDE the composite; the other reading is a Frame whose head is the composite `(1)f`"),
 ("path_call_occurrence_colon", "S\\(1)f: x\n", S(P(A("S"), C(S(N(1)), F("f", x)))), SAME),
 ("dotted_name_call", "math.cos(x)\n", S(F("math.cos", x)), "«One dot between an initial identifier and its first member is accepted for any identifier root» (:1091) and «A dot inside a word remains part of the name» (:150): `math.cos` is one name, so this is an ordinary call and no path"),
 ("dotted_name_call_colon", "math.cos: x\n", S(F("math.cos", x)), SAME),
 ("dotted_root_path_call", "math.cephes\\sqrt(x)\n", S(P(A("math.cephes"), F("sqrt", x))), "«Every kernel package separates its first field with one dot and later steps with `\\`: `math.cephes\\sqrt`» (:1087): the first slot is the dotted name, the last the call"),
 ("dotted_root_path_call_colon", "math.cephes\\sqrt: x\n", S(P(A("math.cephes"), F("sqrt", x))), SAME),
 ("path_call_empty", "S\\f()\n", S(P(A("S"), F("f"))), SLOT + "; a call with no argument is the Frame with an empty body (the grammar's own `light\\(choose(type(pixel)))\\white()`, :1111)"),
 ("path_call_empty_colon", "S\\f:\n", S(P(A("S"), F("f"))), SAME + "; a short form with nothing after its colon has an empty body"),
 ("call_then_path_step", "f(x)\\g\n", S(P(F("f", x), A("g"))), SLOT + ": here the FIRST slot is the computation, «A computation in a path … must yield a pointer when its result continues navigation» (:1120)"),
]
out = []; rows = []
for name, src, tree, why in CASES:
    s = src.replace("\\", "\\\\").encode("utf-8"); t = text(tree).encode("utf-8")
    out.append(f"== {name} {len(s)} {len(t)} 0\n".encode() + s + t)
    rows.append(f"| {name} | `{src.strip()}` | {why} |")
io.open("dev/k3-actors/fable/ORACLE-PATH-CALLS-20261222.txt", "wb").write(b"".join(out))
io.open("dev/k3-actors/fable/oracle/path_calls_rows.md", "w", encoding="utf-8", newline="\n").write("\n".join(rows) + "\n")
print(len(CASES))
