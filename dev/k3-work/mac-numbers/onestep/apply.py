"""The address of a path of one step, `@(\\b)`, on the interpreter road (234; opus, 29 December: «a small debt, yours»).

A read `\\b` finds the name the Structure declares and then, where it declares none, the member above it; the address of such a path went to
the walk of a longer path, which refused: «a path of one step is not interpreted yet» (pathbelow, c_pointer_letter). The address now finds
the same record the read finds. A name that neither road finds keeps the old words.

    python3 apply.py <tree>          (tree/lmx-dev/kernel-3/kernel; over 233M)
"""

import pathlib
import sys

kernel = pathlib.Path(sys.argv[1]) / "lmx-dev" / "kernel-3" / "kernel"


def lines(indent, *rows):
    return "".join(" " * indent + r + "\n" for r in rows)


interp = kernel / "interpreter.lm2"
text = interp.read_text()
before = "met :int Interpreter\\state_holder_to_int\\based(state path)\n"
assert text.count(before) == 1, text.count(before)
at = text.rfind("\n", 0, text.index(before)) + 1
indent = text.index(before) - at
text = text[:at] + lines(indent,
    'if: length(path) = 1U && Printer\\arena_place\\field(arena (cast: (@@) path\\storage)) = Printer\\field\\atom',
    '    one_name :@KernelLmx Names\\arena_slot\\lookup(arena (cast: (@@) path\\storage))',
    '    one_at :@@ Interpreter\\state_name_to_ref_ref\\declared_in_graph(state one_name)',
    '    if: one_at = 0',
    '        one_at := Interpreter\\state_name_to_ref_ref\\member_above(state one_name)',
    '    if: one_at != 0',
    '        one_record :@byte (cast: (@byte) one_at@)',
    '        one_type :@KernelLmx Builder\\arena_type_count\\pointers(arena Records\\value\\type_of(one_record) 1U 0)',
    '        if: one_type = 0',
    '            return: Interpreter\\flows\\memory',
    '        one_answer :@StaticValue state\\answer',
    '        one_answer\\state := Static\\states\\known',
    '        one_answer\\negative := 0',
    '        one_answer\\floating := 0',
    '        one_answer\\exponent := 0',
    '        one_answer\\type := one_type',
    '        one_answer\\magnitude := (cast: (ulonglong) (cast: (uintptr_t) one_record))',
    '        return: Interpreter\\flows\\next') + text[at:]
interp.write_text(text)
print("the address of a path of one step is interpreted")
