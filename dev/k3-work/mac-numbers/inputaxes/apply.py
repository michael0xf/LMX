"""Another order of axes is another requirement (semantics ru :2158, :2167; opus, 29 December; found by mac from the book).

The translated road refused it where an Array is copied, and passed it silently where a POINTER to an Array takes the address: an input
`@[3][2]int` given a `@[2][3]int`, a place, an assignment, a declaration and a pointer result read the other shape. The rule of an
assignment of Arrays (walk.lm2 state_array_lengths_to_int admits) is now asked there too: what it refuses of two Arrays it refuses of two
pointers, by the same words. `[][2]int` given `[3][2]int` stays admitted.
The interpreter's Array input by value asked only the count of elements (`[3][2]int` took `[2][3]int`, `[][2]int` took `[2][3]int`):
it asks the axes by the rule of its own assignment.

    python3 apply.py <tree>          (tree/lmx-dev/kernel-3/kernel; with ../arrayreturn for `return:` of an Array result)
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


# 1. the comparison that the pointer receivers ask: a contradicting shape is unequal too
swap(
    lines(16, "return: (cast: (int) (Walk\\state_array_lengths_to_int\\admits(state into from) = 3))"),
    lines(16,
        "# 3 another TYPE of element, 1 a shape that contradicts the written extents (another order of axes among them)",
        "shape_said :int Walk\\state_array_lengths_to_int\\admits(state into from)",
        "return: (cast: (int) (shape_said = 3 || shape_said = 1))"),
)
# 2. its words
anchor = lines(16, "from :@KernelLmx Walk\\state_slot_to_ref_lmx_array\\typed(state value)", "state\\wanted := name",
    "said :@LowerText LowerOut\\to_ref_text\\new()")
swap(anchor,
    lines(16,
        "from :@KernelLmx Walk\\state_slot_to_ref_lmx_array\\typed(state value)",
        "state\\wanted := name",
        "if: into != 0 && from != 0 && Walk\\state_array_lengths_to_int\\admits(state into from) = 1",
        '    return: Walk\\state_rule_to_int\\refuse(state "the Array does not take that shape: its written extents and the source\'s differ")',
        "said :@LowerText LowerOut\\to_ref_text\\new()"),
)
# 3. a pointer result
swap(
    lines(28, "if: group_result != 0 && Walk\\state_route_into_to_int\\routed_into(state group_result inner) = 0"),
    lines(28,
        "if: group_result != 0 && Walk\\state_array_pointer_to_int\\is(state group_result) != 0 && Walk\\state_pointer_value_to_int\\written(state inner) != 0 && Walk\\state_type_value_to_int_elements\\unequal(state group_result inner) != 0",
        "    return: Walk\\state_type_value_name_to_int_elements\\refused(state group_result inner 0)",
        "if: group_result != 0 && Walk\\state_route_into_to_int\\routed_into(state group_result inner) = 0"),
)
# 3b. the other writer of a pointer result (`return: @a`), which takes any pointer value
swap(
    lines(28, "pointer_answer := Walk\\state_pointer_value_to_int\\written(state inner)"),
    lines(28,
        "pointer_answer := Walk\\state_pointer_value_to_int\\written(state inner)",
        "if: pointer_answer != 0 && Walk\\state_type_value_to_int_elements\\unequal(state described inner) != 0",
        "    return: Walk\\state_type_value_name_to_int_elements\\refused(state described inner 0)"),
)
# 3c. `return: @a` of a local Array is written by a writer of its own, before the two above: it asks the result's TYPE here too
address_anchor = lines(32, "if: array_here != 0",
    "    if: LowerOut\\text_count_to_int\\spaces(text indent) != 0 || LowerOut\\text_word_to_int\\add(text \"return: \") != 0")
swap(address_anchor, lines(32, "if: array_here != 0",
    "    if: state\\group != 0",
    "        stepped_whole :int state\\stepped",
    "        whole_result :@KernelLmx Walk\\state_group_to_ref_lmx\\result(state state\\group)",
    "        state\\stepped := stepped_whole",
    "        if: whole_result != 0 && Walk\\state_array_pointer_to_int\\is(state whole_result) != 0 && Walk\\state_type_value_to_int_elements\\unequal(state whole_result inner) != 0",
    "            return: Walk\\state_type_value_name_to_int_elements\\refused(state whole_result inner 0)",
    "    if: LowerOut\\text_count_to_int\\spaces(text indent) != 0 || LowerOut\\text_word_to_int\\add(text \"return: \") != 0"))
walk.write_text(text)
print("another order of axes is refused at a pointer to an Array")

# THE INTERPRETER: an Array input by value asked only the count; it now asks the axes as an assignment does, by one method
interpreter = root / "lmx-dev" / "kernel-3" / "kernel" / "interpreter.lm2"
text = interpreter.read_text()

# 4. the rule of an assignment becomes a method, and the assignment asks it
loop = lines(16,
    "if: length(given) > 1U && length(axes) > 1U && Records\\value\\type_of(source) != kind",
    "    agreed :int (cast: (int) (length(given) = length(axes)))",
    "    axis :size_t 0U",
    "    while: agreed != 0 && axis < length(axes)",
    "        ours :@byte (cast: (@byte) Records\\owner_index_to_ref\\read(axes axis))",
    "        theirs :@byte (cast: (@byte) Records\\owner_index_to_ref\\read(given axis))",
    "        if: ours != 0 && theirs != 0 && Records\\value\\type_of(ours) = Types\\arena_to_ref_lmx\\size(arena) && Records\\value\\type_of(theirs) = Types\\arena_to_ref_lmx\\size(arena) && (cast: (@size_t) ours)@ != (cast: (@size_t) theirs)@",
    "            agreed := 0",
    "        axis := axis + 1U",
    "    if: agreed = 0",
    "        return: Interpreter\\state_failure_to_int\\raised(state (cast: (@char) 0))")
swap(loop, lines(16,
    "if: Interpreter\\state_type_shape_to_int\\differs(state kind Records\\value\\type_of(source)) != 0",
    "    return: Interpreter\\state_failure_to_int\\raised(state (cast: (@char) 0))"))
method = lines(8,
    "# the order of axes is part of an Array's requirement (semantics ru :2158, :2167): where both TYPEs have several axes, their written extents agree",
    "state_type_shape_to_int:",
    "    state :@InterpreterState",
    "    type :@KernelLmx",
    "    given_type :@KernelLmx",
    "    return: int",
    "    differs:",
    "        arena :@KernelArena state\\arena",
    "        if: type = 0 || given_type = 0 || type = given_type",
    "            return: 0",
    "        if: Interpreter\\state_type_to_ref_lmx\\element(state type) = 0 || Interpreter\\state_type_to_ref_lmx\\element(state given_type) = 0",
    "            return: 0",
    "        axes :@KernelLmx Interpreter\\state_type_to_ref_lmx\\shape(state type)",
    "        given :@KernelLmx Interpreter\\state_type_to_ref_lmx\\shape(state given_type)",
    "        if: axes = 0 || given = 0 || length(given) <= 1U || length(axes) <= 1U",
    "            return: 0",
    "        if: length(given) != length(axes)",
    "            return: 1",
    "        axis :size_t 0U",
    "        while: axis < length(axes)",
    "            ours :@byte (cast: (@byte) Records\\owner_index_to_ref\\read(axes axis))",
    "            theirs :@byte (cast: (@byte) Records\\owner_index_to_ref\\read(given axis))",
    "            if: ours != 0 && theirs != 0 && Records\\value\\type_of(ours) = Types\\arena_to_ref_lmx\\size(arena) && Records\\value\\type_of(theirs) = Types\\arena_to_ref_lmx\\size(arena) && (cast: (@size_t) ours)@ != (cast: (@size_t) theirs)@",
    "                return: 1",
    "            axis := axis + 1U",
    "        return: 0") + "        ---\n"
swap("        state_type_to_ref_lmx:\n", method + "        state_type_to_ref_lmx:\n")

# 5. the copy an input takes asks it too (the callers below say the words first)
swap(lines(24, "if: Arrays\\array_shape_count_to_int\\takes(arena Interpreter\\state_type_to_ref_lmx\\shape(state type) length((cast: (@KernelLmx) object))) = 0", "    return: 0"),
    lines(24, "if: Arrays\\array_shape_count_to_int\\takes(arena Interpreter\\state_type_to_ref_lmx\\shape(state type) length((cast: (@KernelLmx) object))) = 0", "    return: 0",
        "if: Interpreter\\state_type_shape_to_int\\differs(state type value\\type) != 0", "    return: 0"))


# 6. the three places that bind an input say the words of the Array rule
def said(indent, wanted, given):
    return lines(indent,
        "if: %s != 0 && Interpreter\\state_type_shape_to_int\\differs(state %s %s) != 0" % (given, wanted, given),
        '    return: Interpreter\\state_rule_to_int\\refuse(state "the Array does not take that shape: its written extents and the source\'s differ")')


for anchor, wanted, given in (
        ("record := Interpreter\\state_type_value_to_ref_byte_handed\\place(state kind answer)", "kind", "answer\\type"),
        ("record :@byte Interpreter\\state_type_value_to_ref_byte_handed\\place(state type answer)", "type", "answer\\type"),
        ("made :@byte Interpreter\\state_type_value_to_ref_byte_handed\\place(state kind given)", "kind", "given\\type")):
    found = [l for l in text.splitlines(keepends=True) if l.strip() == anchor]
    assert len(found) == 1, (len(found), anchor)
    line = found[0]
    indent = len(line) - len(line.lstrip(" "))
    if anchor.startswith("record := "):
        # inside `if: element(kind) != 0`: the question stands before that test
        test = lines(indent - 4, "if: Interpreter\\state_type_to_ref_lmx\\element(state kind) != 0")
        swap(test + line, said(indent - 4, wanted, given) + test + line)
    else:
        swap(line, said(indent, wanted, given) + line)
interpreter.write_text(text)
print("an Array input asks the order of axes")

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
