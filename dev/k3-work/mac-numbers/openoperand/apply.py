#!/usr/bin/env python3
# AN OPEN `[]T` BY NAME AS AN OPERAND (opus, 28 December, for 232: Astra's math passes its Arrays so): an input or a local `xs :[]double` of one axis under a sign or `[*]`.
# The interpreter computes it by the length it has; the translator refused by words. It is read in place, its length compared as the program runs, with the words the
# interpreter says: "of the traversal" between operands, "does not take that shape" against the receiving Array, "of the matrix product" for `[*]`. The slice operands
# of sliceoperand compare with the same words. Over sliceoperand.
#   python3 -B apply.py TREE   (walk.lm2, arrays.lm2)
import pathlib, shutil, sys

here = pathlib.Path(__file__).resolve().parent
tree = pathlib.Path(sys.argv[1])
K = tree / "lmx-dev/kernel-3/kernel"


def read(name):
    p = K / name
    t = p.read_bytes().decode("utf-8")
    return t.replace("\r\n", "\n"), "\r\n" if "\r\n" in t else "\n"


def write(name, t, ends):
    (K / name).write_bytes(t.replace("\n", ends).encode("utf-8"))


def swap(t, old, new, times=1):
    assert t.count(old) == times, (old[:110], t.count(old))
    return t.replace(old, new)


lib, ends = read("arrays.lm2")
lib = swap(lib, r'''        source_count_to_int_computed:
            source :@KernelLmx
''', r'''        # the same comparisons of an operand of an operation over Arrays whose length is known as the program runs, with the interpreter's words
        source_count_to_int_traversed:
            source :@KernelLmx
            count :size_t
            return: int
            checked:
                if: source = 0 || length(source) != count
                    Thread\raise_to_int\failed("lmx: the failure interpreter: the sizes of the axes of the traversal do not agree\n", 1)
                return: 0
        ---
        sources_to_int_traversed:
            source :@KernelLmx
            other :@KernelLmx
            return: int
            checked:
                if: source = 0 || other = 0 || length(source) != length(other)
                    Thread\raise_to_int\failed("lmx: the failure interpreter: the sizes of the axes of the traversal do not agree\n", 1)
                return: 0
        ---
        source_count_to_int_multiplied:
            source :@KernelLmx
            count :size_t
            return: int
            checked:
                if: source = 0 || length(source) != count
                    Thread\raise_to_int\failed("lmx: the failure interpreter: the sizes of the axes of the matrix product do not agree\n", 1)
                return: 0
        ---
        source_count_to_int_computed:
            source :@KernelLmx
''')
write("arrays.lm2", lib, ends)

walk, ends = read("walk.lm2")

# 1 where an operand of the operation is an Array by its name with a written shape: the computed ones are compared with it
walk = swap(walk, r'''        state_operand_slot_to_int:
            state :@WalkState
            slot :@@
            return: int
''', r'''        state_operand_slot_to_int:
            state :@WalkState
            slot :@@
            return: int
            anchored:
                arena :@KernelArena state\arena
                slot := Walk\state_mapped_body_to_ref_ref\bare(state slot)
                own :@KernelLmx Walk\state_array_of_to_ref_lmx\of(state slot)
                if: own != 0
                    return: (cast: (int) (Walk\state_array_axis_to_size_t\extent(state own 0U) != 0U))
                if: Walk\state_mapped_to_int\met(state slot) = 0
                    return: 0
                holder :@KernelLmx (cast: (@KernelLmx) slot@)
                cells :@@ (cast: (@@) holder\storage)
                if: Walk\state_operand_slot_to_int\anchored(state cells) != 0
                    return: 1
                return: Walk\state_operand_slot_to_int\anchored(state cells + 1U)
''')

# an open Array of one axis by its name is read in place: entered with no temporary, so that its length is compared
walk = swap(walk, r'''                if: Walk\state_mapped_to_int\met(state slot) = 0
                    return: 0
                holder :@KernelLmx (cast: (@KernelLmx) slot@)
                cells :@@ (cast: (@@) holder\storage)
                first :int Walk\state_operand_slot_indent_text_to_int\opened(state cells indent text)
''', r'''                if: Printer\arena_place\field(arena slot) = Printer\field\atom
                    own :@KernelLmx Walk\state_array_of_to_ref_lmx\of(state slot)
                    if: own != 0 && Walk\state_array_axis_to_size_t\rank(state own 0U) = 1U && Walk\state_array_axis_to_size_t\extent(state own 0U) = 0U
                        if: state\operand_count >= 8U
                            return: Walk\state_form_to_int\note(state "array_form" "An operation over more than eight slices is not written yet.")
                        if: state\operand_table = 0
                            state\operand_table := (cast: (@@) Memory\count_size\allocate(24U sizeof(size_t)))
                            if: state\operand_table = 0
                                return: 2
                        placed :size_t state\operand_count * 3U
                        state\operand_table[placed] := (cast: (@) slot)
                        state\operand_table[placed + 1U] := 0
                        state\operand_table[placed + 2U] := (cast: (@) own)
                        state\operand_count := state\operand_count + 1U
                    return: 0
                if: Walk\state_mapped_to_int\met(state slot) = 0
                    return: 0
                holder :@KernelLmx (cast: (@KernelLmx) slot@)
                cells :@@ (cast: (@@) holder\storage)
                first :int Walk\state_operand_slot_indent_text_to_int\opened(state cells indent text)
''')

# the writer: a temporary by its name, else the operand as it is written
walk = swap(walk, r'''                at :int Walk\state_operand_slot_to_int\held(state slot)
                if: at >= 0
                    return: LowerOut\text_name_to_int\add(text (cast: (@KernelLmx) state\operand_table[(cast: (size_t) at) * 3U + 1U]))
                return: Walk\state_slot_text_to_int\node(state Walk\state_mapped_body_to_ref_ref\dereferenced(state slot) text)
''', r'''                at :int Walk\state_operand_slot_to_int\held(state slot)
                if: at >= 0 && state\operand_table[(cast: (size_t) at) * 3U + 1U] != 0
                    return: LowerOut\text_name_to_int\add(text (cast: (@KernelLmx) state\operand_table[(cast: (size_t) at) * 3U + 1U]))
                return: Walk\state_slot_text_to_int\node(state Walk\state_mapped_body_to_ref_ref\dereferenced(state slot) text)
''')

# the check: the library method said, the operand `which`, then a number or the operand `other`
start = walk.index("        state_operand_indent_text_to_int:\n")
stop = walk.index("        state_mapped_operand_to_ref_lmx:\n")
walk = walk[:start] + r'''        state_operand_table_text_to_int:
            state :@WalkState
            which :size_t
            text :@LowerText
            return: int
            # the operand `which` of the table: its temporary, else the name as it is written
            named:
                if: state\operand_table[which * 3U + 1U] != 0
                    return: LowerOut\text_name_to_int\add(text (cast: (@KernelLmx) state\operand_table[which * 3U + 1U]))
                return: Walk\state_slot_text_to_int\node(state (cast: (@@) state\operand_table[which * 3U]) text)
        ---
        state_operand_indent_text_to_int:
            state :@WalkState
            said :@char
            which :size_t
            other :size_t
            count :size_t
            indent :size_t
            text :@LowerText
            return: int
            # the length of the operand `which` compared as the program runs by the library method said: with the number count, or, where other is one of the table,
            # with the length of that operand
            counted:
                checking :@KernelLmx Walk\state_text_text_text_to_ref_lmx\library(state "Arrays" said "checked")
                if: checking = 0
                    return: Walk\state_form_to_int\note(state "array_library_array" "An Array of a computed length as an operand needs an Array routine that this tree has not.")
                if: LowerOut\text_count_to_int\spaces(text indent) != 0
                    return: 2
                state\callee := checking
                named :int Walk\state_slot_text_to_int\named_path(state 0 text)
                state\callee := 0
                if: named != 0 || LowerOut\text_char_to_int\put(text '(') != 0
                    return: 2
                first_said :int Walk\state_operand_table_text_to_int\named(state which text)
                if: first_said != 0
                    return: first_said
                if: LowerOut\text_word_to_int\add(text ", ") != 0
                    return: 2
                if: other < state\operand_count
                    other_said :int Walk\state_operand_table_text_to_int\named(state other text)
                    if: other_said != 0
                        return: other_said
                else:
                    if: LowerOut\text_number_to_int\write(text count) != 0 || LowerOut\text_char_to_int\put(text 'U') != 0
                        return: 2
                if: LowerOut\text_word_to_int\add(text ")\n") != 0
                    return: 2
                return: 0
        ---
''' + walk[stop:]

# the elementwise checks: with a written operand each computed one against it, else against the first, and the first against the receiving Array
walk = swap(walk, r'''                copied_at :size_t 0U
                while: copied_at < state\operand_count
                    compared :int Walk\state_operand_indent_text_to_int\counted(state copied_at count indent text)
                    if: compared != 0
                        return: compared
                    copied_at := copied_at + 1U
''', r'''                if: state\operand_count != 0U
                    anchor :int Walk\state_operand_slot_to_int\anchored(state slot)
                    copied_at :size_t 0U
                    if: anchor = 0
                        copied_at := 1U
                    while: copied_at < state\operand_count
                        compared :int 0
                        if: anchor != 0
                            compared := Walk\state_operand_indent_text_to_int\counted(state "source_count_to_int_traversed" copied_at state\operand_count count indent text)
                        else:
                            compared := Walk\state_operand_indent_text_to_int\counted(state "sources_to_int_traversed" copied_at 0U 0U indent text)
                        if: compared != 0
                            return: compared
                        copied_at := copied_at + 1U
                    if: anchor = 0
                        shaped_said :int Walk\state_operand_indent_text_to_int\counted(state "source_count_to_int_written" 0U state\operand_count count indent text)
                        if: shaped_said != 0
                            return: shaped_said
''')
walk = swap(walk, r'''                    left_compared :int Walk\state_operand_indent_text_to_int\counted(state (cast: (size_t) left_copied) inner indent text)
''', r'''                    left_compared :int Walk\state_operand_indent_text_to_int\counted(state "source_count_to_int_multiplied" (cast: (size_t) left_copied) state\operand_count inner indent text)
''')
walk = swap(walk, r'''                    right_compared :int Walk\state_operand_indent_text_to_int\counted(state (cast: (size_t) right_copied) other indent text)
''', r'''                    right_compared :int Walk\state_operand_indent_text_to_int\counted(state "source_count_to_int_multiplied" (cast: (size_t) right_copied) state\operand_count other indent text)
''')
write("walk.lm2", walk, ends)

if (here / "ACCEPTANCE-ROWS.tsv").exists():
    shutil.copytree(here / "tests", tree / "lmx-dev/kernel-3/tests", dirs_exist_ok=True)
    table = tree / "tools/lmx_dev/acceptance_cases.tsv"
    if table.exists():
        rows = table.read_bytes()
        for row in (here / "ACCEPTANCE-ROWS.tsv").read_bytes().splitlines(keepends=True):
            if b"\n" + row.split(b"\t")[0] + b"\t" not in rows:
                rows += row
        table.write_bytes(rows)
print("applied: an open Array by name as an operand, its length compared as the program runs")
