#!/usr/bin/env python3
# A written list where an axis is computed, `a :[n]int [1 2]` (opus, 28 December; semantics :2766, a computed requirement gets a local description in the frame). The interpreter
# read it; the translator tried the computed TYPE only for a declaration with no value and gave «a square that is not an index». The count is checked as the program runs, before
# an element is written: another count is the failure `interpreter`, as of a written shape given another count.
#   python3 -B apply.py TREE   (walk.lm2, arrays.lm2; over release 228)
import pathlib, shutil, sys

here = pathlib.Path(__file__).resolve().parent
tree = pathlib.Path(sys.argv[1])
K = tree / "lmx-dev/kernel-3/kernel"


def edit(name, pairs):
    p = K / name
    t = p.read_bytes().decode("utf-8")
    ends = "\r\n" if "\r\n" in t else "\n"
    t = t.replace("\r\n", "\n")
    for old, new, count in pairs:
        assert t.count(old) == count, (name, old[:80], t.count(old))
        t = t.replace(old, new)
    p.write_bytes(t.replace("\n", ends).encode("utf-8"))


edit("arrays.lm2", [
    ('''        duplicate_fields_owner_to_ref_lmx:
''', '''        # an Array of a computed shape that takes a written list: the count of its elements is that of the list
        source_count_to_int_computed:
            source :@KernelLmx
            count :size_t
            return: int
            checked:
                if: source = 0 || length(source) != count
                    Thread\\raise_to_int\\failed("lmx: the failure interpreter: an Array of a computed shape takes exactly the count of its extents\\n", 1)
                return: 0
        ---
        duplicate_fields_owner_to_ref_lmx:
''', 1),
])

edit("walk.lm2", [
    ('''                if: array_type = 0 && array_status = 0 && body_cells = 2U
                    array_type := Walk\\state_computed_to_ref_lmx\\array(state head structure_node)
''', '''                if: array_type = 0 && array_status = 0 && (body_cells = 2U || (body_cells = 3U && Printer\\arena_place\\field(arena inner + 2U) = Printer\\field\\square))
                    array_type := Walk\\state_computed_to_ref_lmx\\array(state head structure_node)
''', 1),
    ('''                size_t: elements := 0U
''', '''                size_t: elements := 0U
                computed_made :int 0
''', 1),
    ('''                      if: computed_extent != 0
                        computed_call :@KernelLmx''', '''                      if: computed_extent != 0
                        computed_made := 1
                        computed_call :@KernelLmx''', 1),
    ('''                    checked_array :int Walk\\state_indent_size_name_to_int\\no_memory(state indent text 0U name)
                    if: checked_array != 0
                        LowerOut\\text_to_int\\release(element_text)
                        return: checked_array
''', '''                    checked_array :int Walk\\state_indent_size_name_to_int\\no_memory(state indent text 0U name)
                    if: checked_array != 0
                        LowerOut\\text_to_int\\release(element_text)
                        return: checked_array
                    # the written list of an Array of a computed shape: its count is asked before an element is written
                    if: computed_made != 0 && (square != 0 || elements != 0U)
                        count_call :@KernelLmx Walk\\state_text_text_text_to_ref_lmx\\library(state "Arrays" "source_count_to_int_computed" "checked")
                        if: count_call = 0 || LowerOut\\text_count_to_int\\spaces(text indent) != 0
                            LowerOut\\text_to_int\\release(element_text)
                            return: Walk\\state_form_to_int\\note(state "array_library_array" "An Array of a computed shape needs an Array routine that this tree has not.")
                        state\\callee := count_call
                        if: Walk\\state_slot_text_to_int\\named_path(state 0 text) != 0 || LowerOut\\text_char_to_int\\put(text '(') != 0 || LowerOut\\text_name_to_int\\add(text name) != 0 || LowerOut\\text_word_to_int\\add(text ", ") != 0 || LowerOut\\text_number_to_int\\write(text elements) != 0 || LowerOut\\text_word_to_int\\add(text "U)\\n") != 0
                            LowerOut\\text_to_int\\release(element_text)
                            return: 2
                        state\\callee := 0
''', 1),
])
if (here / "ACCEPTANCE-ROWS.tsv").exists():
    shutil.copytree(here / "tests", tree / "lmx-dev/kernel-3/tests", dirs_exist_ok=True)
    table = tree / "tools/lmx_dev/acceptance_cases.tsv"
    if table.exists():
        rows = table.read_bytes()
        for row in (here / "ACCEPTANCE-ROWS.tsv").read_bytes().splitlines(keepends=True):
            if b"\n" + row.split(b"\t")[0] + b"\t" not in rows:
                rows += row
        table.write_bytes(rows)
print("applied: a written list where an axis is computed")
