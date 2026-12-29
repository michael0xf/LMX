"""`u@` of a pointer to a whole Array is that Array (233; WALK-NOTES 103, the way out of the ruling; opus, 29 December).

A step through a pointer is not a consumption of the pointer: `p := u@`, `q :[3]int u@`, `f(u@)`, `return: u@`, `p[0:3] := u@` copy the
Array that u points to. The translator refused it ("A suffix operator ... applied to a whole Array") and its writer would have added `[0]` to
the header's address: two places of walk.lm2. The interpreter took it in an assignment, a declaration, a result and a member, and refused it as
a store into a slice, in a group assignment and as an Array input: three places of interpreter.lm2, by its own `pointed`.

    python3 apply.py <tree>          (tree/lmx-dev/kernel-3/kernel)
"""

import pathlib
import shutil
import sys

root = pathlib.Path(sys.argv[1])
walk = root / "lmx-dev" / "kernel-3" / "kernel" / "walk.lm2"
text = walk.read_text()


def swap(old, new):
    global text
    assert text.count(old) == 1, (text.count(old), old)
    text = text.replace(old, new)


def lines(indent, *rows):
    return "".join(" " * indent + r + "\n" for r in rows)


# 1. the TYPE of `u@`: the Array that u points to
swap(
    lines(16, 'if: outcome = 0 && Walk\\arena_type_to_int\\array(arena held\\type) != 0')
    + lines(20, 'outcome := Walk\\state_form_to_int\\note(state "array" "A suffix operator (the dereference p@ or an increment) applied to a whole Array is not written yet.")'),
    lines(16, 'if: outcome = 0 && Walk\\arena_type_to_int\\array(arena held\\type) != 0')
    + lines(20,
        "# `u@` of a pointer to an Array is that Array (LMX_semantics 11.3: a pointer is not consumed as an Array value; the step through it is written)",
        "if: kind = Operations\\kinds\\address && Walk\\state_pointer_value_to_int\\written(state (cast: (@@) holder\\storage)) != 0",
        "    out\\sort := Operations\\sorts\\value",
        "    out\\type := held\\type",
        "    out\\open := 0",
        "    state\\top := state\\top - 1U",
        "    return: 0",
        'outcome := Walk\\state_form_to_int\\note(state "array" "A suffix operator (the dereference p@ or an increment) applied to a whole Array is not written yet.")'),
)

# 2. the text of `u@`: u itself, no `[0]` (the value of the pointer is the address of the Array's header already)
swap(
    lines(16, 'if: header = 0 && LowerOut\\text_word_to_int\\add(text "[0]") != 0'),
    lines(16,
        "if: header = 0 && Walk\\state_pointer_value_to_int\\written(state above) != 0",
        "    header := 1",
        'if: header = 0 && LowerOut\\text_word_to_int\\add(text "[0]") != 0'),
)
walk.write_text(text)

interpreter = root / "lmx-dev" / "kernel-3" / "kernel" / "interpreter.lm2"
text = interpreter.read_text()

# 3. an Array input by value
swap(
    lines(32,
        "if: passed = 0 && Interpreter\\state_group_position_to_ref_lmx\\input_array(state callee\\parent target) != 0",
        "    passed := Interpreter\\state_slot_to_ref_byte\\array_reached(state valued)"),
    lines(32,
        "if: passed = 0 && Interpreter\\state_group_position_to_ref_lmx\\input_array(state callee\\parent target) != 0",
        "    passed := Interpreter\\state_slot_to_ref_byte\\array_reached(state valued)",
        "# `u@` of a pointer to an Array is that Array",
        "if: passed = 0 && Interpreter\\state_group_position_to_ref_lmx\\input_array(state callee\\parent target) != 0",
        "    passed := Interpreter\\state_slot_to_ref_byte\\pointed(state valued)"),
)

# 4. a store into a slice
swap(
    lines(16, "given :@byte Interpreter\\state_slot_to_ref_byte\\arrayed(state value)", "if: given = 0"),
    lines(16, "given :@byte Interpreter\\state_slot_to_ref_byte\\arrayed(state value)",
        "if: given = 0",
        "    given := Interpreter\\state_slot_to_ref_byte\\pointed(state value)",
        "if: given = 0"),
)

# 5. a place of a group assignment
swap(
    lines(24, "array_of :@byte Interpreter\\state_slot_to_ref_byte\\arrayed(state right_cells + at)"),
    lines(24, "array_of :@byte Interpreter\\state_slot_to_ref_byte\\arrayed(state right_cells + at)",
        "if: array_of = 0",
        "    array_of := Interpreter\\state_slot_to_ref_byte\\pointed(state right_cells + at)"),
)
interpreter.write_text(text)
print("u@ of a whole Array: two places of the translator, three of the interpreter")

here = pathlib.Path(__file__).resolve().parent
if (here / "ACCEPTANCE-ROWS.tsv").exists() and (root / "lmx-dev/kernel-3/tests").is_dir():
    shutil.copytree(here / "tests", root / "lmx-dev/kernel-3/tests", dirs_exist_ok=True)
    table = root / "tools/lmx_dev/acceptance_cases.tsv"
    if table.exists():
        rows = table.read_bytes()
        for row in (here / "ACCEPTANCE-ROWS.tsv").read_bytes().splitlines(keepends=True):
            if b"\n" + row.split(b"\t")[0] + b"\t" not in rows:
                rows += row
        table.write_bytes(rows)
