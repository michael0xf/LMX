"""A field behind an element taken by two indexes from an Array of pointers: `v[0][1]\\n`, `v[0][1]\\inner\\n` (233; opus, 29 December: the tool
accepted it and wrote C that no compiler takes, «field not found: n»).

A path whose first step is `name[` was written by the one branch of the path writer (walk.lm2, `pointed_field`): the element as
`((cast: (@@KernelLmx) name\\storage))[i]` behind the cast of the field. With two indexes the first step is the Frame `var[]` and took no
branch. Now it takes the same one, the place counted row by row, `[(i) * inner + (j)]`; the inner extent is that of the TYPE, and an open
one is refused in the words of the same form over numbers. A longer path that the branch cannot follow is refused, not written wrong.

    python3 apply.py <tree>          (tree/lmx-dev/kernel-3/kernel; over 232N, with or without rowstore)
"""

import pathlib
import shutil
import sys

root = pathlib.Path(sys.argv[1])
walk = root / "lmx-dev" / "kernel-3" / "kernel" / "walk.lm2"
text = walk.read_text()


def lines(indent, *rows):
    return "".join(" " * indent + r + "\n" for r in rows)


def swap(old, new):
    global text
    assert text.count(old) == 1, (text.count(old), old)
    text = text.replace(old, new)


# 1. the path whose first step is `var[]` over `name[`
swap(lines(16, "group_worded :int 0"),
     lines(16,
           "# `v[i][j]\\n`, `v[i][j]\\inner\\n`: a field behind an element of an Array of pointers to Structures, taken by two indexes",
           "chain_word :@KernelLmx Names\\arena_slot\\lookup(arena operands)",
           'if: state\\flat != 0 && chain_word != 0 && Printer\\arena_place\\field(arena operands) = Printer\\field\\frame && Printer\\arena_name_word\\equals(arena chain_word "var[]") != 0 && Printer\\arena_place\\field(arena operands + length(holder) - 1U) = Printer\\field\\atom',
           "    chain_body :@KernelLmx (cast: (@KernelLmx) operands@)",
           "    if: length(chain_body) = 2U",
           "        chain_first :@@ (cast: (@@) chain_body\\storage)",
           "        chain_label :@KernelLmx Names\\arena_slot\\lookup(arena chain_first)",
           "        if: chain_label != 0 && Printer\\arena_name\\composite(arena chain_label) = 0 && length(chain_label) > 1U && ((cast: (@char) chain_label\\storage))[length(chain_label) - 1U] = '['",
           "            state\\wanted := Names\\arena_bytes_count\\intern(arena (cast: (@char) chain_label\\storage) length(chain_label) - 1U)",
           "            state\\found := 0",
           "            if: state\\wanted != 0 && Walk\\state_to_int\\find(state) = 1 && state\\found != 0 && Walk\\arena_type_to_int\\array(arena state\\found) != 0",
           "                chain_fields :@KernelTypeFields (cast: (@KernelTypeFields) state\\found\\storage)",
           "                chain_element :@KernelLmx (cast: (@KernelLmx) (chain_fields\\target)@)",
           "                chain_model :@KernelLmx Walk\\state_model_to_ref_lmx\\of_type(state chain_element 0)",
           "                if: chain_model = 0 && chain_element != 0 && Walk\\arena_type_to_int\\structure(arena chain_element) != 0 && Walk\\arena_type_to_int\\pointer(arena chain_element) = 0",
           "                    chain_of :@KernelTypeFields (cast: (@KernelTypeFields) chain_element\\storage)",
           "                    chain_model := (cast: (@KernelLmx) (chain_of\\target)@)",
           "                chain_axes :@KernelLmx (cast: (@KernelLmx) (chain_fields\\axes)@)",
           "                if: chain_model != 0 && chain_axes != 0 && length(chain_axes) = 2U",
           "                    chain_axis :@byte (cast: (@byte) Records\\owner_index_to_ref\\read(chain_axes 1U))",
           "                    if: chain_axis = 0 || Records\\value\\type_of(chain_axis) != Types\\arena_to_ref_lmx\\size(arena)",
           '                        return: Walk\\state_form_to_int\\note(state "square" "An index of this Array needs an extent that its TYPE does not write, and its length cannot tell it: write the extent, or take the Array by a pointer (@[][]T), whose strides are the target\'s (LMX_semantics :2189).")',
           "                    if: length(holder) > 2U && Walk\\state_model_path_to_ref_lmx\\blocks(state chain_model holder) = 0",
           '                        return: Walk\\state_form_to_int\\note(state "square" "A path of several steps behind an element taken by two indexes is not written yet.")',
           "                    state\\held_elements := 2",
           "                    return: Walk\\state_slot_owner_text_to_int\\pointed_field(state slot chain_model text)",
           "group_worded :int 0"))

# 2. the place of the element: one index as before, or two counted by the inner extent of the TYPE
swap(lines(16, "if: state\\held_elements != 0",
           "    state\\held_elements := 0",
           "    element_name :@KernelLmx Names\\arena_slot\\lookup(arena operands)",
           "    index_body :@KernelLmx (cast: (@KernelLmx) operands@)",
           '    if: LowerOut\\text_word_to_int\\add(text "((cast: (@@KernelLmx) ") != 0 || LowerOut\\text_name_bytes_to_int\\add(text (cast: (@char) element_name\\storage) length(element_name) - 1U) != 0 || LowerOut\\text_word_to_int\\add(text "\\\\storage))[") != 0',
           "        return: 2",
           "    index_written :int Walk\\state_slot_text_to_int\\node(state (cast: (@@) index_body\\storage) text)",
           "    if: index_written != 0",
           "        return: index_written",
           "    if: LowerOut\\text_char_to_int\\put(text ']') != 0",
           "        return: 2"),
     lines(16, "if: state\\held_elements != 0",
           "    taken :int state\\held_elements",
           "    state\\held_elements := 0",
           "    element_cells :@@ operands",
           "    second_index :@@ 0",
           "    inner_extent :size_t 0U",
           "    if: taken = 2",
           "        chain_pair :@KernelLmx (cast: (@KernelLmx) operands@)",
           "        element_cells := (cast: (@@) chain_pair\\storage)",
           "        second_index := element_cells + 1U",
           "    element_name :@KernelLmx Names\\arena_slot\\lookup(arena element_cells)",
           "    index_body :@KernelLmx (cast: (@KernelLmx) element_cells@)",
           "    if: taken = 2",
           "        state\\wanted := Names\\arena_bytes_count\\intern(arena (cast: (@char) element_name\\storage) length(element_name) - 1U)",
           "        state\\found := 0",
           "        if: state\\wanted = 0 || Walk\\state_to_int\\find(state) != 1 || state\\found = 0",
           "            return: 2",
           "        over_fields :@KernelTypeFields (cast: (@KernelTypeFields) state\\found\\storage)",
           "        over_axis :@byte (cast: (@byte) Records\\owner_index_to_ref\\read((cast: (@KernelLmx) (over_fields\\axes)@) 1U))",
           "        inner_extent := ((cast: (@size_t) over_axis))@",
           "        state\\wanted := member",
           '    if: LowerOut\\text_word_to_int\\add(text "((cast: (@@KernelLmx) ") != 0 || LowerOut\\text_name_bytes_to_int\\add(text (cast: (@char) element_name\\storage) length(element_name) - 1U) != 0 || LowerOut\\text_word_to_int\\add(text "\\\\storage))[") != 0',
           "        return: 2",
           "    if: taken = 2 && LowerOut\\text_char_to_int\\put(text '(') != 0",
           "        return: 2",
           "    index_written :int Walk\\state_slot_text_to_int\\node(state (cast: (@@) index_body\\storage) text)",
           "    if: index_written != 0",
           "        return: index_written",
           "    if: taken = 2",
           '        if: LowerOut\\text_word_to_int\\add(text ") * ") != 0 || LowerOut\\text_number_to_int\\write(text inner_extent) != 0 || LowerOut\\text_word_to_int\\add(text "U + (") != 0',
           "            return: 2",
           "        place_written :int Walk\\state_slot_text_to_int\\node(state second_index text)",
           "        if: place_written != 0",
           "            return: place_written",
           "        if: LowerOut\\text_char_to_int\\put(text ')') != 0",
           "            return: 2",
           "    if: LowerOut\\text_char_to_int\\put(text ']') != 0",
           "        return: 2"))
walk.write_text(text)
print("a field behind an element taken by two indexes is written")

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
