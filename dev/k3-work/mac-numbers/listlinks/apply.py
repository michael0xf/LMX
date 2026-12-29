"""A written list assigned to a whole Array of LINKS, `v := [@A @B @C]` (233; opus, 29 December: point 2 of helper's table).

The writer of an assigned list (walk.lm2, `state_array_list_to_int`) took elements of a system TYPE only. It now takes links too: each
`@X` is held to the layout of the element's Model, as in the declaration, the address of a local of the method is refused in the words of
the declaration, the values are all held first and then written, as for numbers. The words shown before were not of this writer at all:
the test «is the right side one scalar» typed the written list and left its sentence behind; a list is no scalar and is not typed there.

    python3 apply.py <tree>          (tree/lmx-dev/kernel-3/kernel; over 233D)
"""

import pathlib
import shutil
import sys

root = pathlib.Path(sys.argv[1])
walk = root / "lmx-dev" / "kernel-3" / "kernel" / "walk.lm2"
text = walk.read_text()


def lines(indent, *rows):
    return "".join(" " * indent + r + "\n" for r in rows)


def swap(within, old, new):
    """the one `old` of the method group that starts at `within` (a header of eight spaces), up to its closing `---`"""
    global text
    assert text.count(within) == 1, (text.count(within), within)
    a = text.index(within)
    b = text.index("\n        ---\n", a)
    part = text[a:b]
    assert part.count(old) == 1, (part.count(old), old)
    text = text[:a] + part.replace(old, new) + text[b:]


LIST = "        state_array_list_to_int:\n"

# 1. a written list is no scalar
swap("        state_array_scalar_to_int:\n",
     lines(12, "valued:") + lines(16, "arena :@KernelArena state\\arena"),
     lines(12, "valued:") + lines(16, "arena :@KernelArena state\\arena",
                                  "if: Printer\\arena_place\\field(arena cell) = Printer\\field\\square",
                                  "    return: 0"))

# 2. which elements the writer takes
swap(LIST,
     lines(16, "if: element = 0 || shape = 0 || Walk\\arena_type_to_int\\pointer(arena element) != 0 || Walk\\arena_type_to_int\\structure(arena element) != 0 || Types\\arena_type_to_ref_lmx\\system_name(arena element) = 0"),
     lines(16, "# a link: `@` or `@Model`",
           "linked :int (cast: (int) (element != 0 && (element = Types\\arena_to_ref_lmx\\lmx_pointer(arena) || Walk\\arena_type_to_int\\pointer(arena element) != 0)))",
           "if: element = 0 || shape = 0 || (linked = 0 && (Walk\\arena_type_to_int\\structure(arena element) != 0 || Types\\arena_type_to_ref_lmx\\system_name(arena element) = 0))"))
swap(LIST,
     lines(16, "value := Walk\\state_list_slot_to_ref_ref\\flat(state value shape 1)",
           "if: value = 0",
           "    return: 1"),
     lines(16, "if: linked = 0",
           "    value := Walk\\state_list_slot_to_ref_ref\\flat(state value shape 1)",
           "    if: value = 0",
           "        return: 1"))

# 3. each value: the route of a number, the layout and the life of what a link points at
swap(LIST,
     lines(24, "if: Walk\\state_route_into_to_int\\routed_into(state element cells + at) = 0"),
     lines(24, "if: linked != 0",
           "    model_of :@KernelLmx 0",
           "    if: Walk\\arena_type_to_int\\pointer(arena element) != 0",
           "        model_of := Walk\\state_model_to_ref_lmx\\of_type(state element 0)",
           "    if: model_of != 0 && Walk\\state_admission_to_int\\admits(state model_of cells + at) = 0",
           "        state\\form := 0",
           "        state\\form_sentence := 0",
           '        return: Walk\\state_form_to_int\\note(state "array_element" "an element of an Array takes a target of its Model\'s own layout: this one is not told to be one")',
           "    aimed :@KernelLmx 0",
           "    if: kind = Printer\\field\\atom && listed_word != 0 && length(listed_word) > 1U && ((cast: (@char) listed_word\\storage))[0U] = '@' && ((cast: (@char) listed_word\\storage))[1U] != '@'",
           "        aimed := Names\\arena_bytes_count\\intern(arena (cast: (@char) listed_word\\storage) + 1U length(listed_word) - 1U)",
           "    if: kind = Printer\\field\\frame && listed_word != 0 && Printer\\arena_name_word\\equals(arena listed_word \"@\") != 0 && length((cast: (@KernelLmx) (cells + at)@)) = 1U",
           "        aimed_cell :@@ (cast: (@@) ((cast: (@KernelLmx) (cells + at)@))\\storage)",
           "        if: Printer\\arena_place\\field(arena aimed_cell) = Printer\\field\\atom",
           "            aimed := Names\\arena_slot\\lookup(arena aimed_cell)",
           "    if: aimed != 0 && (element = Types\\arena_to_ref_lmx\\lmx_pointer(arena) || Walk\\arena_type_to_ref_lmx\\target(arena element) = Types\\arena_to_ref_lmx\\structure(arena))",
           "        aimed_met :c.NameHit sys.c\\zero(c.NameHit)",
           "        aimed_met\\level := 2",
           "        state\\wanted := aimed",
           "        state\\found := 0",
           "        if: Walk\\state_into_to_int\\find(state @aimed_met) = 1 && aimed_met\\place = 1 && state\\found != 0 && Walk\\arena_type_to_int\\pointer(arena state\\found) = 0 && Walk\\arena_type_to_int\\array(arena state\\found) = 0 && state\\found != Types\\arena_to_ref_lmx\\structure(arena) && Walk\\state_model_to_ref_lmx\\of_type(state state\\found 0) = 0",
           "            state\\form := 0",
           '            return: Walk\\state_rule_to_int\\refuse(state "an element of an Array of lmx must address a value of the arena; this is the address of a local of the method")',
           "if: linked = 0 && Walk\\state_route_into_to_int\\routed_into(state element cells + at) = 0"))

# 4. the temporary that holds a value
swap(LIST,
     'if: LowerOut\\text_word_to_int\\add(text "lm_g") != 0 || LowerOut\\text_number_to_int\\write(text base + count) != 0 || LowerOut\\text_word_to_int\\add(text " :") != 0 || LowerOut\\text_lmx_to_int\\add(text Types\\arena_type_to_ref_lmx\\system_name(arena element)) != 0 || LowerOut\\text_char_to_int\\put(text \' \') != 0\n'
     + lines(28, "return: 2"),
     'if: LowerOut\\text_word_to_int\\add(text "lm_g") != 0 || LowerOut\\text_number_to_int\\write(text base + count) != 0 || LowerOut\\text_word_to_int\\add(text " :") != 0\n'
     + lines(28, "return: 2")
     + lines(24, "if: linked != 0",
             '    if: LowerOut\\text_word_to_int\\add(text "@KernelLmx ") != 0',
             "        return: 2",
             "else:",
             "    if: LowerOut\\text_lmx_to_int\\add(text Types\\arena_type_to_ref_lmx\\system_name(arena element)) != 0 || LowerOut\\text_char_to_int\\put(text ' ') != 0",
             "        return: 2"))

# 5. the store into the cell
swap(LIST,
     lines(20, 'if: LowerOut\\text_word_to_int\\add(text "((cast: (@") != 0 || LowerOut\\text_lmx_to_int\\add(text Types\\arena_type_to_ref_lmx\\system_name(arena element)) != 0 || LowerOut\\text_word_to_int\\add(text ") ") != 0',
           "    return: 2"),
     lines(20, "if: linked != 0",
           '    if: LowerOut\\text_word_to_int\\add(text "((cast: (@@KernelLmx) ") != 0',
           "        return: 2",
           "else:",
           '    if: LowerOut\\text_word_to_int\\add(text "((cast: (@") != 0 || LowerOut\\text_lmx_to_int\\add(text Types\\arena_type_to_ref_lmx\\system_name(arena element)) != 0 || LowerOut\\text_word_to_int\\add(text ") ") != 0',
           "        return: 2"))
# 6. `v[1] := […]` of an Array of several axes: one index is one element (opus, 29 December: words that name the row)
chain = lines(16, 'if: Walk\\lmx_text_to_int\\among(word ":=") != 0 && length(body) = 2U') + lines(20, "mapped_assigned :int Walk\\state_mapped_assign_to_int\\assigned(state inner indent text)")
assert text.count(chain) == 1, text.count(chain)
text = text.replace(chain, chain.split("\n")[0] + "\n" + lines(20,
    "one_word :@KernelLmx Names\\arena_slot\\lookup(arena inner)",
    "value_head :@KernelLmx Names\\arena_slot\\lookup(arena inner + 1U)",
    "if: Printer\\arena_place\\field(arena inner + 1U) = Printer\\field\\square && (value_head = 0 || length(value_head) < 2U) && (Printer\\arena_place\\field(arena inner) = Printer\\field\\frame || Printer\\arena_place\\field(arena inner) = Printer\\field\\square) && one_word != 0 && Printer\\arena_name\\composite(arena one_word) = 0 && length(one_word) > 1U && ((cast: (@char) one_word\\storage))[length(one_word) - 1U] = '[' && length((cast: (@KernelLmx) inner@)) = 1U",
    "    one_base :@KernelLmx Names\\arena_bytes_count\\intern(arena (cast: (@char) one_word\\storage) length(one_word) - 1U)",
    "    kept_name :@KernelLmx state\\wanted",
    "    kept_type :@KernelLmx state\\found",
    "    state\\wanted := one_base",
    "    state\\found := 0",
    "    several :int 0",
    "    if: one_base != 0 && Walk\\state_to_int\\find(state) = 1 && state\\found != 0 && Walk\\arena_type_to_int\\array(arena state\\found) != 0 && Walk\\arena_type_to_int\\pointer(arena state\\found) = 0",
    "        one_fields :@KernelTypeFields (cast: (@KernelTypeFields) state\\found\\storage)",
    "        several := (cast: (int) (length((cast: (@KernelLmx) (one_fields\\axes)@)) > 1U))",
    "    state\\wanted := kept_name",
    "    state\\found := kept_type",
    "    if: several != 0",
    '        return: Walk\\state_rule_to_int\\refuse(state "one index of an Array is one element, and a written list is not one element: a row of a matrix is written `x[i][:] := [...]`")') + chain.split("\n", 1)[1])
walk.write_text(text)

# 7. the interpreter took such a list into the one element in silence (232 too): the same words
interp = root / "lmx-dev" / "kernel-3" / "kernel" / "interpreter.lm2"
text = interp.read_text()
before = lines(16, "copied_over :int 0",
               "pointee_of :@KernelLmx Interpreter\\state_type_to_ref_lmx\\behind(state of_record)")
assert text.count(before) == 1, text.count(before)
text = text.replace(before, lines(16,
    'given_head :@KernelLmx Names\\arena_slot\\lookup(arena cells + 1U)',
    'if: Printer\\arena_name_word\\equals(arena word ":=") != 0 && Printer\\arena_place\\field(arena cells + 1U) = Printer\\field\\square && (given_head = 0 || length(given_head) < 2U) && Interpreter\\state_slot_to_int\\subscript(state cells) != 0 && Interpreter\\state_type_to_ref_lmx\\element(state of_record) = 0 && Interpreter\\state_type_to_int\\pointered(state of_record) = 0',
    '    return: Interpreter\\state_rule_to_int\\refuse(state "one index of an Array is one element, and a written list is not one element: a row of a matrix is written `x[i][:] := [...]`")') + before)
interp.write_text(text)
print("a written list is assigned to a whole Array of links")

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
