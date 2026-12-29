#!/usr/bin/env python3
# A SLICE AS AN OPERAND OF THE SIGNS OVER ARRAYS, the translator's road (opus, 28 December, for 232; the interpreter computes these already): `a[0:2] * b[2:4]`, a slice
# with a number or an Array, `m[0][:]`, `a[0:2] [*] m`, `m [*] a[0:2]`, `c[0:2] := (a * b)`. A slice VALUE is a new Array (LMX_semantics :759), so each sliced operand is
# first copied into a temporary Array by the code that already makes one (slicestore), and the operation reads it by its name; its count is compared as the program
# runs, with the words of a written list. An operation stored into a slice is computed into a plain temporary of the written shape of its operands.
# Over 231 with the slice parts, sliceops and examples' array-deref-operand and array-product-depth.
#   python3 -B apply.py TREE   (walk.lm2, layout.lm2)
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


lay, ends = read("layout.lm2")
lay = swap(lay, r'''            array_serial :size_t
''', r'''            array_serial :size_t
            # the operands of an operation over Arrays that select from an Array (a slice, a row): each is first copied into a temporary Array, which the operation
            # reads by its name; the slot of the operand, the temporary's name and its TYPE, three cells an operand, eight operands at most
            operand_count :size_t
            operand_table :@@
            # 1 while the elements of an operation are written into a plain temporary of C (the source of a store into a slice)
            operand_raw :int
''')
write("layout.lm2", lay, ends)

walk, ends = read("walk.lm2")
walk = swap(walk, r'''                Memory\address\free(state\answer)
                Memory\address\free(state\reads_ring)
''', r'''                Memory\address\free(state\answer)
                Memory\address\free((cast: (@) state\operand_table))
                Memory\address\free(state\reads_ring)
''')

# the Array TYPE of a copied operand is its temporary's
walk = swap(walk, r'''        state_array_of_to_ref_lmx:
            state :@WalkState
            slot :@@
            return: @KernelLmx
            of:
''', r'''        state_array_of_to_ref_lmx:
            state :@WalkState
            slot :@@
            return: @KernelLmx
            of:
                # a sliced operand that is copied already: its temporary
                held_at :int Walk\state_operand_slot_to_int\held(state slot)
                if: held_at >= 0
                    return: (cast: (@KernelLmx) state\operand_table[(cast: (size_t) held_at) * 3U + 2U])
''')

# a sliced operand makes an operation over Arrays
walk = swap(walk, r'''                if: Walk\state_array_of_to_ref_lmx\of(state cells) != 0 || Walk\state_array_of_to_ref_lmx\of(state cells + 1U) != 0
                    return: 1
''', r'''                if: Walk\state_array_of_to_ref_lmx\of(state cells) != 0 || Walk\state_array_of_to_ref_lmx\of(state cells + 1U) != 0
                    return: 1
                if: Walk\state_operand_slot_to_int\sliced(state cells) != 0 || Walk\state_operand_slot_to_int\sliced(state cells + 1U) != 0
                    return: 1
''')

# the methods of a sliced operand
walk = swap(walk, r'''        state_mapped_operand_to_ref_lmx:
            state :@WalkState
''', r'''        state_operand_to_ref_lmx:
            state :@WalkState
            slot :@@
            return: @KernelLmx
            # the element TYPE of the Array that a slice or a row selects from, 0 where its name is no Array
            element:
                arena :@KernelArena state\arena
                word :@KernelLmx Names\arena_slot\lookup(arena slot)
                if: Walk\state_slot_to_int_chain_value\sliced(state slot) != 0
                    holder :@KernelLmx (cast: (@KernelLmx) slot@)
                    cells :@@ (cast: (@@) holder\storage)
                    word := Names\arena_slot\lookup(arena cells)
                if: word = 0 || length(word) < 2U
                    return: 0
                name :@KernelLmx Names\arena_bytes_count\intern(arena (cast: (@char) word\storage) length(word) - 1U)
                kept_wanted :@KernelLmx state\wanted
                kept_found :@KernelLmx state\found
                state\wanted := name
                state\found := 0
                made :@KernelLmx 0
                if: name != 0 && Walk\state_to_int\find(state) = 1
                    made := state\found
                state\wanted := kept_wanted
                state\found := kept_found
                if: made = 0 || Walk\arena_type_to_int\array(arena made) = 0 || Walk\arena_type_to_int\pointer(arena made) != 0
                    return: 0
                fields :@KernelTypeFields (cast: (@KernelTypeFields) made\storage)
                return: (cast: (@KernelLmx) (fields\target)@)
            # the TYPE of the first operand of an operation that is an Array by its name with a written shape, 0 where none writes one
            shaped:
                arena :@KernelArena state\arena
                slot := Walk\state_mapped_body_to_ref_ref\bare(state slot)
                own :@KernelLmx Walk\state_array_of_to_ref_lmx\of(state slot)
                if: own != 0 && Walk\state_array_axis_to_size_t\extent(state own 0U) != 0U
                    return: own
                if: own != 0 || Walk\state_mapped_to_int\met(state slot) = 0
                    return: 0
                holder :@KernelLmx (cast: (@KernelLmx) slot@)
                cells :@@ (cast: (@@) holder\storage)
                first :@KernelLmx Walk\state_operand_to_ref_lmx\shaped(state cells)
                if: first != 0
                    return: first
                return: Walk\state_operand_to_ref_lmx\shaped(state cells + 1U)
        ---
        state_operand_slot_to_int:
            state :@WalkState
            slot :@@
            return: int
            # where the operand at slot is copied already, -1 where it is not
            held:
                at :size_t 0U
                while: at < state\operand_count
                    if: state\operand_table[at * 3U] = (cast: (@) slot)
                        return: (cast: (int) at)
                    at := at + 1U
                return: -1
            # 1 where the operand at slot is a slice (`a[0:2]`) or a row (`m[0][:]`) of an Array held by its name
            sliced:
                arena :@KernelArena state\arena
                if: Walk\state_slot_to_int_chain_value\sliced(state slot) = 0
                    field :int Printer\arena_place\field(arena slot)
                    if: field != Printer\field\square && field != Printer\field\frame
                        return: 0
                    word :@KernelLmx Names\arena_slot\lookup(arena slot)
                    if: word = 0 || length(word) < 2U || ((cast: (@char) word\storage))[length(word) - 1U] != '['
                        return: 0
                    if: Walk\state_holder_from_to_int_marks\counted(state (cast: (@KernelLmx) slot@) 0U) = 0
                        return: 0
                return: (cast: (int) (Walk\state_operand_to_ref_lmx\element(state slot) != 0))
        ---
        state_operand_slot_indent_text_to_int:
            state :@WalkState
            slot :@@
            indent :size_t
            text :@LowerText
            return: int
            # every sliced operand of the operation at slot copied into a temporary Array before the first element is written
            opened:
                arena :@KernelArena state\arena
                slot := Walk\state_mapped_body_to_ref_ref\bare(state slot)
                if: Walk\state_operand_slot_to_int\sliced(state slot) != 0
                    if: Walk\state_operand_slot_to_int\held(state slot) >= 0
                        return: 0
                    if: state\operand_count >= 8U
                        return: Walk\state_form_to_int\note(state "array_form" "An operation over more than eight slices is not written yet.")
                    if: state\operand_table = 0
                        state\operand_table := (cast: (@@) Memory\count_size\allocate(24U sizeof(size_t)))
                        if: state\operand_table = 0
                            return: 2
                    element :@KernelLmx Walk\state_operand_to_ref_lmx\element(state slot)
                    open_type :@KernelLmx Builder\arena_element_count_to_ref_lmx\array(arena element 1U 0)
                    name_text :@LowerText LowerOut\to_ref_text\new()
                    if: open_type = 0 || name_text = 0
                        return: 2
                    state\array_serial := state\array_serial + 1U
                    if: LowerOut\text_word_to_int\add(name_text "lm_v") != 0 || LowerOut\text_number_to_int\write(name_text state\array_serial) != 0
                        LowerOut\text_to_int\release(name_text)
                        return: 2
                    temporary :@KernelLmx Names\arena_bytes_count\intern(arena name_text\bytes name_text\used)
                    LowerOut\text_to_int\release(name_text)
                    if: temporary = 0
                        return: 2
                    state\array_kind := open_type
                    state\array_name := temporary
                    state\array_square := slot
                    filled :int Walk\state_slot_indent_text_to_int\array_local(state slot indent text)
                    if: filled != 0
                        return: filled
                    at :size_t state\operand_count * 3U
                    state\operand_table[at] := (cast: (@) slot)
                    state\operand_table[at + 1U] := (cast: (@) temporary)
                    state\operand_table[at + 2U] := (cast: (@) open_type)
                    state\operand_count := state\operand_count + 1U
                    return: 0
                if: Walk\state_mapped_to_int\met(state slot) = 0
                    return: 0
                holder :@KernelLmx (cast: (@KernelLmx) slot@)
                cells :@@ (cast: (@@) holder\storage)
                first :int Walk\state_operand_slot_indent_text_to_int\opened(state cells indent text)
                if: first != 0
                    return: first
                return: Walk\state_operand_slot_indent_text_to_int\opened(state cells + 1U indent text)
        ---
        state_operand_slot_text_to_int:
            state :@WalkState
            slot :@@
            text :@LowerText
            return: int
            # an Array operand as its name: the temporary of a copied one, else the written operand (`u@` by the name of the pointer)
            written:
                at :int Walk\state_operand_slot_to_int\held(state slot)
                if: at >= 0
                    return: LowerOut\text_name_to_int\add(text (cast: (@KernelLmx) state\operand_table[(cast: (size_t) at) * 3U + 1U]))
                return: Walk\state_slot_text_to_int\node(state Walk\state_mapped_body_to_ref_ref\dereferenced(state slot) text)
        ---
        state_operand_indent_text_to_int:
            state :@WalkState
            which :size_t
            count :size_t
            indent :size_t
            text :@LowerText
            return: int
            # the count of a copied operand compared as the program runs, with the words of a written list
            counted:
                checking :@KernelLmx Walk\state_text_text_text_to_ref_lmx\library(state "Arrays" "source_count_to_int_written" "checked")
                if: checking = 0
                    return: Walk\state_form_to_int\note(state "array_library_array" "A slice as an operand needs an Array routine that this tree has not.")
                if: LowerOut\text_count_to_int\spaces(text indent) != 0
                    return: 2
                state\callee := checking
                named :int Walk\state_slot_text_to_int\named_path(state 0 text)
                state\callee := 0
                if: named != 0 || LowerOut\text_char_to_int\put(text '(') != 0 || LowerOut\text_name_to_int\add(text (cast: (@KernelLmx) state\operand_table[which * 3U + 1U])) != 0
                    return: 2
                if: LowerOut\text_word_to_int\add(text ", ") != 0 || LowerOut\text_number_to_int\write(text count) != 0 || LowerOut\text_word_to_int\add(text "U)\n") != 0
                    return: 2
                return: 0
        ---
        state_mapped_operand_to_ref_lmx:
            state :@WalkState
''')

# the writers name an operand through the one method
walk = swap(walk, r'''                    said :int Walk\state_slot_text_to_int\node(state Walk\state_mapped_body_to_ref_ref\dereferenced(state slot) text)
''', r'''                    said :int Walk\state_operand_slot_text_to_int\written(state slot text)
''')
walk = swap(walk, r'''                    said :int Walk\state_slot_text_to_int\node(state Walk\state_mapped_body_to_ref_ref\dereferenced(state cells + operand) text)
''', r'''                    said :int Walk\state_operand_slot_text_to_int\written(state cells + operand text)
''')

# a copied operand's extent is not written: it is compared as the program runs
walk = swap(walk, r'''                        if: extent = 0U
                            return: Walk\state_form_to_int\note(state "array_form" "An operation over an Array of a computed length is not written yet.")
                        if: extent != Walk\state_array_axis_to_size_t\extent(state shape axis)
''', r'''                        copied_operand :int (cast: (int) (Walk\state_operand_slot_to_int\held(state slot) >= 0))
                        if: extent = 0U && copied_operand = 0
                            return: Walk\state_form_to_int\note(state "array_form" "An operation over an Array of a computed length is not written yet.")
                        if: extent != 0U && extent != Walk\state_array_axis_to_size_t\extent(state shape axis)
''')

# the operands are copied before anything of the value is written
walk = swap(walk, r'''                    return: Walk\state_mapped_product_text_to_int\written(state slot name kind text indent dest said_depth)
''', r'''                    if: state\operand_raw != 0
                        return: Walk\state_form_to_int\note(state "array_form" "`[*]` stored into a slice is not written yet.")
                    produced :int Walk\state_mapped_product_text_to_int\written(state slot name kind text indent dest said_depth)
                    state\operand_count := 0U
                    return: produced
''')
walk = swap(walk, r'''                if: Printer\arena_name_word\equals(arena Names\arena_slot\lookup(arena slot) "[*]") != 0
                    if: state\operand_raw != 0
''', r'''                state\operand_count := 0U
                opening :int Walk\state_operand_slot_indent_text_to_int\opened(state slot indent text)
                if: opening != 0
                    return: opening
                if: Printer\arena_name_word\equals(arena Names\arena_slot\lookup(arena slot) "[*]") != 0
                    if: state\operand_raw != 0
''')
walk = swap(walk, r'''                if: count = 0U
                    return: Walk\state_form_to_int\note(state "array_form" "An operation over an Array of a computed length is not written yet.")
                state\array_serial := state\array_serial + 1U
                serial :size_t state\array_serial
                index :@LowerText LowerOut\to_ref_text\new()
''', r'''                if: count = 0U
                    return: Walk\state_form_to_int\note(state "array_form" "An operation over an Array of a computed length is not written yet.")
                copied_at :size_t 0U
                while: copied_at < state\operand_count
                    compared :int Walk\state_operand_indent_text_to_int\counted(state copied_at count indent text)
                    if: compared != 0
                        return: compared
                    copied_at := copied_at + 1U
                state\array_serial := state\array_serial + 1U
                serial :size_t state\array_serial
                index :@LowerText LowerOut\to_ref_text\new()
''')
walk = swap(walk, r'''                if: LowerOut\text_count_to_int\spaces(text indent + 4U) != 0 || LowerOut\text_word_to_int\add(text "((cast: (@") != 0 || LowerOut\text_lmx_to_int\add(text Types\arena_type_to_ref_lmx\system_name(arena element)) != 0 || LowerOut\text_word_to_int\add(text ") ") != 0
                    return: 2
                if: dest != 0
                    said_dest :int Walk\state_slot_text_to_int\node(state dest text)
                    if: said_dest != 0
                        return: said_dest
                else:
                    if: LowerOut\text_name_to_int\add(text name) != 0
                        return: 2
                if: LowerOut\text_word_to_int\add(text "\\storage))[") != 0 || LowerOut\text_bytes_count_to_int\add(text index\bytes index\used) != 0 || LowerOut\text_word_to_int\add(text "] := ") != 0
                    return: 2
''', r'''                if: state\operand_raw != 0
                    if: LowerOut\text_count_to_int\spaces(text indent + 4U) != 0 || LowerOut\text_name_to_int\add(text name) != 0 || LowerOut\text_char_to_int\put(text '[') != 0 || LowerOut\text_bytes_count_to_int\add(text index\bytes index\used) != 0 || LowerOut\text_word_to_int\add(text "] := ") != 0
                        return: 2
                else:
                    if: LowerOut\text_count_to_int\spaces(text indent + 4U) != 0 || LowerOut\text_word_to_int\add(text "((cast: (@") != 0 || LowerOut\text_lmx_to_int\add(text Types\arena_type_to_ref_lmx\system_name(arena element)) != 0 || LowerOut\text_word_to_int\add(text ") ") != 0
                        return: 2
                    if: dest != 0
                        said_dest :int Walk\state_slot_text_to_int\node(state dest text)
                        if: said_dest != 0
                            return: said_dest
                    else:
                        if: LowerOut\text_name_to_int\add(text name) != 0
                            return: 2
                    if: LowerOut\text_word_to_int\add(text "\\storage))[") != 0 || LowerOut\text_bytes_count_to_int\add(text index\bytes index\used) != 0 || LowerOut\text_word_to_int\add(text "] := ") != 0
                        return: 2
''')
walk = swap(walk, r'''                if: LowerOut\text_char_to_int\put(text '\n') != 0 || Walk\state_text_number_text_to_int\line(text indent + 4U "lm_mi" serial " := lm_mi") != 0 || LowerOut\text_number_to_int\write(text serial) != 0 || LowerOut\text_word_to_int\add(text " + 1U\n") != 0
                    return: 2
                return: 0
''', r'''                if: LowerOut\text_char_to_int\put(text '\n') != 0 || Walk\state_text_number_text_to_int\line(text indent + 4U "lm_mi" serial " := lm_mi") != 0 || LowerOut\text_number_to_int\write(text serial) != 0 || LowerOut\text_word_to_int\add(text " + 1U\n") != 0
                    return: 2
                state\operand_count := 0U
                return: 0
''')

# `[*]`: a copied vector takes the other side's extent, compared as the program runs
walk = swap(walk, r'''                columns :size_t 1U
                if: cell_right = 2U
                    columns := Walk\state_array_axis_to_size_t\extent(state right walked + 1U)
''', r'''                columns :size_t 1U
                if: cell_right = 2U
                    columns := Walk\state_array_axis_to_size_t\extent(state right walked + 1U)
                left_copied :int Walk\state_operand_slot_to_int\held(state cells)
                right_copied :int Walk\state_operand_slot_to_int\held(state cells + 1U)
                if: left_copied >= 0 && left_rank = 1U
                    inner := other
                if: right_copied >= 0 && right_rank = 1U
                    other := inner
''')
walk = swap(walk, r'''                if: taken = 0
                    return: Walk\state_rule_to_int\refuse(state "the Array does not take that shape: its written extents and the source's differ")
                state\array_serial := state\array_serial + 1U
''', r'''                if: taken = 0
                    return: Walk\state_rule_to_int\refuse(state "the Array does not take that shape: its written extents and the source's differ")
                if: left_copied >= 0
                    left_compared :int Walk\state_operand_indent_text_to_int\counted(state (cast: (size_t) left_copied) inner indent text)
                    if: left_compared != 0
                        return: left_compared
                if: right_copied >= 0
                    right_compared :int Walk\state_operand_indent_text_to_int\counted(state (cast: (size_t) right_copied) other indent text)
                    if: right_compared != 0
                        return: right_compared
                state\array_serial := state\array_serial + 1U
''')

# `c[0:2] := (a * b)`: the operation is computed into a plain temporary, then stored as a value of that count
walk = swap(walk, r'''                value_kind :int Printer\arena_place\field(arena value)
                # a written list (its square bears `[`), a slice (`b[1:3]`) or a row (`b[i][:]`) is first made an Array of its own
''', r'''                value_kind :int Printer\arena_place\field(arena value)
                # an operation over Arrays as the source: computed into a plain temporary of the written shape of its operands
                computed_value :@@ Walk\state_grouped_to_ref_ref\left(state value)
                operated :int Walk\state_mapped_to_int\met(state computed_value)
                raw_count :size_t 0U
                computed_kind :@KernelLmx 0
                # a written list (its square bears `[`), a slice (`b[1:3]`) or a row (`b[i][:]`) is first made an Array of its own
''')
walk = swap(walk, r'''                source :@KernelLmx 0
                if: made_of = 0
                    source := Walk\state_array_of_to_ref_lmx\of(state value)
                listed :int made_of
''', r'''                if: operated != 0
                    shaped :@KernelLmx Walk\state_operand_to_ref_lmx\shaped(state computed_value)
                    if: shaped = 0
                        return: Walk\state_form_to_int\note(state "slice_value" "An operation over an Array of a computed length is not written yet.")
                    shaped_fields :@KernelTypeFields (cast: (@KernelTypeFields) shaped\storage)
                    shaped_axes :@KernelLmx (cast: (@KernelLmx) (shaped_fields\axes)@)
                    if: length(shaped_axes) != 1U
                        return: Walk\state_form_to_int\note(state "slice_value" "An operation over Arrays of several axes as the source of a store into a slice is not written yet.")
                    raw_count := Walk\state_array_axis_to_size_t\extent(state shaped 0U)
                    computed_kind := Types\arena_element_axes\intern(arena element shaped_axes)
                    raw_text :@LowerText LowerOut\to_ref_text\new()
                    if: computed_kind = 0 || raw_text = 0
                        return: 2
                    state\array_serial := state\array_serial + 1U
                    if: LowerOut\text_word_to_int\add(raw_text "lm_mt") != 0 || LowerOut\text_number_to_int\write(raw_text state\array_serial) != 0
                        LowerOut\text_to_int\release(raw_text)
                        return: 2
                    temporary := Names\arena_bytes_count\intern(arena raw_text\bytes raw_text\used)
                    LowerOut\text_to_int\release(raw_text)
                    if: temporary = 0
                        return: 2
                source :@KernelLmx 0
                if: made_of = 0 && operated = 0
                    source := Walk\state_array_of_to_ref_lmx\of(state value)
                listed :int made_of
                if: operated != 0
                    listed := 2
''')
start = walk.index("                # the source: the Array itself, or the one value that fills\n")
stop = walk.index('                storing :@KernelLmx Walk\\state_text_text_text_to_ref_lmx\\library(state "Arrays" "slice_destination_flags_bounds_from_count_to_int" "stored")\n')
assert walk.count("                # the source: the Array itself, or the one value that fills\n") == 1
block = "".join(("    " + line if line.strip() else line) + "\n" for line in walk[start:stop].rstrip("\n").split("\n"))
wrapped = r'''                if: operated = 0
''' + block + r'''                else:
                    if: LowerOut\text_count_to_int\spaces(text indent) != 0 || LowerOut\text_name_to_int\add(text temporary) != 0 || LowerOut\text_word_to_int\add(text " :[") != 0 || LowerOut\text_number_to_int\write(text raw_count) != 0 || LowerOut\text_char_to_int\put(text ']') != 0
                        return: 2
                    if: LowerOut\text_lmx_to_int\add(text Types\arena_type_to_ref_lmx\system_name(arena element)) != 0 || LowerOut\text_char_to_int\put(text '\n') != 0
                        return: 2
                    state\operand_raw := 1
                    written_raw :int Walk\state_mapped_text_to_int\written(state computed_value temporary computed_kind text indent 0)
                    state\operand_raw := 0
                    if: written_raw != 0
                        return: written_raw
'''
walk = walk[:start] + wrapped + walk[stop:]
walk = swap(walk, r'''                if: listed != 0
                    if: LowerOut\text_word_to_int\add(text ", (cast: (@byte) lm_sl") != 0''', r'''                if: listed = 2
                    if: LowerOut\text_word_to_int\add(text ", (cast: (@byte) ") != 0 || LowerOut\text_name_to_int\add(text temporary) != 0 || LowerOut\text_word_to_int\add(text "), ") != 0
                        return: 2
                    if: LowerOut\text_number_to_int\write(text raw_count) != 0 || LowerOut\text_char_to_int\put(text 'U') != 0
                        return: 2
                if: listed = 1
                    if: LowerOut\text_word_to_int\add(text ", (cast: (@byte) lm_sl") != 0''')
walk = swap(walk, r'''                else:
                    if: LowerOut\text_word_to_int\add(text ", (cast: (@byte) @lm_sl") != 0''', r'''                if: listed = 0
                    if: LowerOut\text_word_to_int\add(text ", (cast: (@byte) @lm_sl") != 0''')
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
print("applied: a slice as an operand of the signs over Arrays, the translator")
