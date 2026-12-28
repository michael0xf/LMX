#!/usr/bin/env python3
# `a[i][s:e]` a row and `a[s:e][j]` a column of an Array of two axes, as the value of an Array (opus, 28 December, the slice forms). TERNARY_AND_SLICES.en.md:99-109: a scalar
# removes its axis, a slice keeps what it selects. The chain is read by both roads; a chain of two slices (two axes of result) and a store into a chain are not written yet.
#   python3 -B apply.py TREE   (arrays.lm2, walk.lm2, interpreter.lm2; over release 230 with slicefixed and sliceflat laid)
import pathlib, shutil, sys

here = pathlib.Path(__file__).resolve().parent
tree = pathlib.Path(sys.argv[1])
K = tree / "lmx-dev/kernel-3/kernel"


def load(name):
    p = K / name
    t = p.read_bytes().decode("utf-8")
    ends = "\r\n" if "\r\n" in t else "\n"
    return p, t.replace("\r\n", "\n"), ends


def save(p, t, ends):
    p.write_bytes(t.replace("\n", ends).encode("utf-8"))


def once(t, old, new):
    assert t.count(old) == 1, (old[:100], t.count(old))
    return t.replace(old, new)


# the count and the first index of a slice are asked of a length, not of an Array: an axis of an Array of two axes is no Array of its own
p, t, ends = load("arrays.lm2")
head = t.index("        slice_source_flags_bounds_to_size_t:\n")
tail = t.index("        slice_destination_source_width_flags_bounds_to_int:\n")
block = t[head:tail]
by_length = block.replace("        slice_source_flags_bounds_to_size_t:\n", "        slice_length_flags_bounds_to_size_t:\n")
by_length = once(by_length, "            source :@KernelLmx\n", "            have :longlong\n")
assert by_length.count("                have :longlong (cast: (longlong) length(source))\n") == 2
by_length = by_length.replace("                have :longlong (cast: (longlong) length(source))\n", "")
by_length = once(by_length, r"Arrays\slice_source_flags_bounds_to_size_t\first(source flags start stop step)",
                 r"Arrays\slice_length_flags_bounds_to_size_t\first(have flags start stop step)")
by_source = r'''        slice_source_flags_bounds_to_size_t:
            source :@KernelLmx
            flags :int
            start :longlong
            stop :longlong
            step :longlong
            return: size_t
            first:
                return: Arrays\slice_length_flags_bounds_to_size_t\first((cast: (longlong) length(source)) flags start stop step)
            ---
            count:
                return: Arrays\slice_length_flags_bounds_to_size_t\count((cast: (longlong) length(source)) flags start stop step)
        ---
        # `a[i][s:e]` a row and `a[s:e][j]` a column of an Array of two axes: `inner` is the extent of the second axis, `rowed` is 1 where the second suffix is the slice. The scalar
        # may not be negative, and only the row-major index of an element is checked, as for a chain of scalars (TERNARY_AND_SLICES.en.md:114-119)
        chain_source_inner_scalar_flags_bounds_to_longlong:
            source :@KernelLmx
            inner :size_t
            rowed :int
            scalar :longlong
            flags :int
            start :longlong
            stop :longlong
            step :longlong
            return: longlong
            over:
                if: scalar < 0LL || scalar > (cast: (longlong) length(source))
                    Thread\raise_to_int\failed("lmx: the failure interpreter: an index outside the Array\n", 1)
                if: rowed != 0
                    return: (cast: (longlong) inner)
                if: inner = 0U
                    return: 0LL
                return: (cast: (longlong) (length(source) / inner))
            ---
            offset:
                axis :longlong Arrays\chain_source_inner_scalar_flags_bounds_to_longlong\over(source inner rowed scalar flags start stop step)
                first :longlong (cast: (longlong) Arrays\slice_length_flags_bounds_to_size_t\first(axis flags start stop step))
                if: rowed != 0
                    return: scalar * (cast: (longlong) inner) + first
                return: first * (cast: (longlong) inner) + scalar
            ---
            count:
                axis :longlong Arrays\chain_source_inner_scalar_flags_bounds_to_longlong\over(source inner rowed scalar flags start stop step)
                return: (cast: (longlong) Arrays\slice_length_flags_bounds_to_size_t\count(axis flags start stop step))
        ---
        chain_destination_source_width_count_offset_stride_to_int:
            destination :@KernelLmx
            source :@KernelLmx
            width :size_t
            count :size_t
            offset :longlong
            stride :longlong
            return: int
            copied:
                into :@byte (cast: (@byte) destination\storage)
                of :@byte (cast: (@byte) source\storage)
                done :size_t 0U
                while: done < count
                    at :longlong offset + (cast: (longlong) done) * stride
                    if: at < 0LL || at >= (cast: (longlong) length(source))
                        Thread\raise_to_int\failed("lmx: the failure interpreter: an index outside the Array\n", 1)
                    Memory\destination_source_count\copy(into + done * width, of + (cast: (size_t) at) * width, width)
                    done := done + 1U
                return: 0
        ---
'''
save(p, t[:head] + by_length + by_source + t[tail:], ends)

p, t, ends = load("walk.lm2")
t = once(t, r'''        state_holder_to_int_entry:
''', r'''        # the count of `:` and `::` among the cells of holder from the one numbered from
        state_holder_from_to_int_marks:
            state :@WalkState
            holder :@KernelLmx
            from :size_t
            return: int
            counted:
                arena :@KernelArena state\arena
                cells :@@ (cast: (@@) holder\storage)
                at :size_t from
                marks :int 0
                while: at < length(holder)
                    word :@KernelLmx Names\arena_slot\lookup(arena cells + at)
                    if: Printer\arena_place\field(arena cells + at) = Printer\field\atom && word != 0 && Walk\lmx_text_to_int\among(word ": ::") != 0
                        marks := marks + 1
                    at := at + 1U
                return: marks
        ---
        state_holder_to_int_entry:
''')
t = once(t, r'''                slice_flags :int 0
                if: square != 0
''', r'''                slice_flags :int 0
                chained :int 0
                chain_rowed :int 0
                chain_scalar :@@ 0
                chain_inner :size_t 0U
                if: square != 0
''')
t = once(t, r'''                        crowded :int 0
                        part_at :size_t 0U
                        while: part_at < length(parts)
                            part_field :int Printer\arena_place\field(arena part_cells + part_at)
''', r'''                        crowded :int 0
                        base_word :@KernelLmx indexing
                        part_from :size_t 0U
                        # `a[i][s:e]`: a var[] holds the square `a[` of the first suffix and, after it, the cells of the second; one of the two is a slice and the other one index
                        if: Walk\lmx_text_to_int\among(indexing "var[]") != 0 && length(parts) >= 2U && Printer\arena_place\field(arena part_cells) = Printer\field\square
                            first_word :@KernelLmx Names\arena_slot\lookup(arena part_cells)
                            if: first_word != 0 && length(first_word) > 1U && ((cast: (@char) first_word\storage))[length(first_word) - 1U] = '[' && Walk\lmx_text_to_int\among(first_word "var[]") = 0
                                first_square :@KernelLmx (cast: (@KernelLmx) part_cells[0])
                                first_marks :int Walk\state_holder_from_to_int_marks\counted(state first_square 0U)
                                later_marks :int Walk\state_holder_from_to_int_marks\counted(state parts 1U)
                                if: first_marks = 0 && later_marks != 0 && length(first_square) = 1U
                                    chained := 1
                                    chain_rowed := 1
                                    chain_scalar := (cast: (@@) first_square\storage)
                                    part_from := 1U
                                if: first_marks != 0 && later_marks = 0 && length(parts) = 2U
                                    chained := 1
                                    chain_scalar := part_cells + 1U
                                    parts := first_square
                                    part_cells := (cast: (@@) first_square\storage)
                                if: chained != 0
                                    base_word := first_word
                        part_at :size_t part_from
                        while: part_at < length(parts)
                            part_field :int Printer\arena_place\field(arena part_cells + part_at)
''')
t = once(t, r'''                        if: separators >= 1 && separators <= 2 && crowded = 0 && Walk\lmx_text_to_int\among(indexing "var[]") = 0 && structure_base = 0
                            state\wanted := Names\arena_bytes_count\intern(arena (cast: (@char) indexing\storage) length(indexing) - 1U)
''', r'''                        if: separators >= 1 && separators <= 2 && crowded = 0 && Walk\lmx_text_to_int\among(base_word "var[]") = 0 && structure_base = 0
                            state\wanted := Names\arena_bytes_count\intern(arena (cast: (@char) base_word\storage) length(base_word) - 1U)
''')
t = once(t, r'''                                if: (cast: (@KernelLmx) (source_fields\target)@) = element && length((cast: (@KernelLmx) (source_fields\axes)@)) >= 1U && length(shape) = 1U
                                    source_array := 1
                                    slice_source := state\wanted
''', r'''                                if: chained = 0 && (cast: (@KernelLmx) (source_fields\target)@) = element && length((cast: (@KernelLmx) (source_fields\axes)@)) >= 1U && length(shape) = 1U
                                    source_array := 1
                                    slice_source := state\wanted
                                if: chained != 0 && (cast: (@KernelLmx) (source_fields\target)@) = element && length((cast: (@KernelLmx) (source_fields\axes)@)) = 2U && length(shape) = 1U
                                    second_axis :@byte (cast: (@byte) Records\owner_index_to_ref\read((cast: (@KernelLmx) (source_fields\axes)@) 1U))
                                    if: second_axis != 0 && Records\value\type_of(second_axis) = Types\arena_to_ref_lmx\size(arena)
                                        chain_inner := ((cast: (@size_t) second_axis))@
                                        source_array := 1
                                        slice_source := state\wanted
''')
# the count of a chain: the scalar, then the offset, the count and the stride, each asked of the library
t = once(t, r'''                        counting :@KernelLmx Walk\state_text_text_text_to_ref_lmx\library(state "Arrays" "slice_source_flags_bounds_to_size_t" "count")
''', r'''                        if: chained != 0
                            if: LowerOut\text_count_to_int\spaces(text indent) != 0 || LowerOut\text_word_to_int\add(text "lm_sl") != 0 || LowerOut\text_number_to_int\write(text slice_serial) != 0 || LowerOut\text_word_to_int\add(text "i :longlong ") != 0
                                LowerOut\text_to_int\release(element_text)
                                return: 2
                            scalar_said :int Walk\state_slot_text_to_int\node(state chain_scalar text)
                            if: scalar_said != 0
                                LowerOut\text_to_int\release(element_text)
                                return: scalar_said
                            if: LowerOut\text_char_to_int\put(text '\n') != 0
                                LowerOut\text_to_int\release(element_text)
                                return: 2
                            asked :int 0
                            while: asked < 2
                                asked_method :@char "offset"
                                asked_letter :@char "f :longlong "
                                if: asked = 1
                                    asked_method := "count"
                                    asked_letter := "n :size_t (cast: (size_t) "
                                chain_call :@KernelLmx Walk\state_text_text_text_to_ref_lmx\library(state "Arrays" "chain_source_inner_scalar_flags_bounds_to_longlong" asked_method)
                                if: chain_call = 0 || LowerOut\text_count_to_int\spaces(text indent) != 0 || LowerOut\text_word_to_int\add(text "lm_sl") != 0 || LowerOut\text_number_to_int\write(text slice_serial) != 0 || LowerOut\text_word_to_int\add(text asked_letter) != 0
                                    LowerOut\text_to_int\release(element_text)
                                    return: Walk\state_form_to_int\note(state "array_library_array" "A row or a column of an Array needs an Array routine that this tree has not.")
                                state\callee := chain_call
                                if: Walk\state_slot_text_to_int\named_path(state 0 text) != 0 || LowerOut\text_char_to_int\put(text '(') != 0 || LowerOut\text_name_to_int\add(text slice_source) != 0 || LowerOut\text_word_to_int\add(text ", ") != 0 || LowerOut\text_number_to_int\write(text chain_inner) != 0 || LowerOut\text_word_to_int\add(text "U, ") != 0 || LowerOut\text_number_to_int\write(text (cast: (size_t) chain_rowed)) != 0 || LowerOut\text_word_to_int\add(text ", lm_sl") != 0 || LowerOut\text_number_to_int\write(text slice_serial) != 0 || LowerOut\text_word_to_int\add(text "i, ") != 0 || LowerOut\text_number_to_int\write(text (cast: (size_t) slice_flags)) != 0
                                    LowerOut\text_to_int\release(element_text)
                                    return: 2
                                state\callee := 0
                                asked_bound :int 0
                                while: asked_bound < 3
                                    if: LowerOut\text_word_to_int\add(text ", lm_sl") != 0 || LowerOut\text_number_to_int\write(text slice_serial) != 0 || LowerOut\text_char_to_int\put(text (asked_bound = 0 ? 'a' : (asked_bound = 1 ? 'b' : 'k'))) != 0
                                        LowerOut\text_to_int\release(element_text)
                                        return: 2
                                    asked_bound := asked_bound + 1
                                closing :@char ")\n"
                                if: asked = 1
                                    closing := "))\n"
                                if: LowerOut\text_word_to_int\add(text closing) != 0
                                    LowerOut\text_to_int\release(element_text)
                                    return: 2
                                asked := asked + 1
                            if: LowerOut\text_count_to_int\spaces(text indent) != 0 || LowerOut\text_word_to_int\add(text "lm_sl") != 0 || LowerOut\text_number_to_int\write(text slice_serial) != 0 || LowerOut\text_word_to_int\add(text "d :longlong lm_sl") != 0 || LowerOut\text_number_to_int\write(text slice_serial) != 0 || LowerOut\text_word_to_int\add(text "k") != 0
                                LowerOut\text_to_int\release(element_text)
                                return: 2
                            if: chain_rowed = 0
                                if: LowerOut\text_word_to_int\add(text " * ") != 0 || LowerOut\text_number_to_int\write(text chain_inner) != 0 || LowerOut\text_word_to_int\add(text "LL") != 0
                                    LowerOut\text_to_int\release(element_text)
                                    return: 2
                            if: LowerOut\text_char_to_int\put(text '\n') != 0
                                LowerOut\text_to_int\release(element_text)
                                return: 2
                        counting :@KernelLmx Walk\state_text_text_text_to_ref_lmx\library(state "Arrays" "slice_source_flags_bounds_to_size_t" "count")
''')
# the flat count is written only where the slice is no chain
old_counting = t[t.index('                        counting :@KernelLmx Walk\\state_text_text_text_to_ref_lmx\\library(state "Arrays" "slice_source_flags_bounds_to_size_t" "count")\n'):]
old_counting = old_counting[:old_counting.index("                # the written list that follows is read only where the square is still one\n")]
new_counting = "                        if: chained = 0\n" + "".join("    " + line if line.strip() else line for line in old_counting.splitlines(True))
t = once(t, old_counting, new_counting)
t = once(t, r'''                if: sliced != 0
                    copying :@KernelLmx Walk\state_text_text_text_to_ref_lmx\library(state "Arrays" "slice_destination_source_width_flags_bounds_to_int" "copied")
''', r'''                if: sliced != 0 && chained != 0
                    chain_copy :@KernelLmx Walk\state_text_text_text_to_ref_lmx\library(state "Arrays" "chain_destination_source_width_count_offset_stride_to_int" "copied")
                    if: chain_copy = 0 || LowerOut\text_count_to_int\spaces(text indent) != 0
                        LowerOut\text_to_int\release(element_text)
                        return: Walk\state_form_to_int\note(state "array_library_array" "A row or a column of an Array needs an Array routine that this tree has not.")
                    state\callee := chain_copy
                    if: Walk\state_slot_text_to_int\named_path(state 0 text) != 0 || LowerOut\text_char_to_int\put(text '(') != 0 || LowerOut\text_name_to_int\add(text name) != 0 || LowerOut\text_word_to_int\add(text ", ") != 0 || LowerOut\text_name_to_int\add(text slice_source) != 0 || LowerOut\text_word_to_int\add(text ", sizeof(") != 0 || LowerOut\text_bytes_count_to_int\add(text (cast: (@char) element_text\bytes) element_text\used) != 0 || LowerOut\text_word_to_int\add(text "), lm_sl") != 0 || LowerOut\text_number_to_int\write(text slice_serial) != 0 || LowerOut\text_word_to_int\add(text "n, lm_sl") != 0 || LowerOut\text_number_to_int\write(text slice_serial) != 0 || LowerOut\text_word_to_int\add(text "f, lm_sl") != 0 || LowerOut\text_number_to_int\write(text slice_serial) != 0 || LowerOut\text_word_to_int\add(text "d)\n") != 0
                        LowerOut\text_to_int\release(element_text)
                        return: 2
                    state\callee := 0
                if: sliced != 0 && chained = 0
                    copying :@KernelLmx Walk\state_text_text_text_to_ref_lmx\library(state "Arrays" "slice_destination_source_width_flags_bounds_to_int" "copied")
''')
t = once(t, r'''                        if: Printer\arena_place\field(arena declared_cells + declared_at) = Printer\field\square
                            square := declared_cells + declared_at
''', r'''                        if: Printer\arena_place\field(arena declared_cells + declared_at) = Printer\field\square
                            square := declared_cells + declared_at
                        # the value `a[i][s:e]` is a var[] around the square `a[`, a square of the slices too
                        if: Walk\state_slot_to_int_chain_value\sliced(state declared_cells + declared_at) != 0
                            square := declared_cells + declared_at
''')
t = once(t, r'''        state_holder_to_int_entry:
''', r'''        # 1 where the cell is `a[i][s:e]`: a var[] that holds the square `a[` first, with a `:` or `::` in one of the two suffixes
        state_slot_to_int_chain_value:
            state :@WalkState
            slot :@@
            return: int
            sliced:
                arena :@KernelArena state\arena
                word :@KernelLmx Names\arena_slot\lookup(arena slot)
                if: word = 0 || Walk\lmx_text_to_int\among(word "var[]") = 0
                    return: 0
                holder :@KernelLmx (cast: (@KernelLmx) slot@)
                if: holder = 0 || length(holder) < 2U
                    return: 0
                cells :@@ (cast: (@@) holder\storage)
                if: Printer\arena_place\field(arena cells) != Printer\field\square
                    return: 0
                first_word :@KernelLmx Names\arena_slot\lookup(arena cells)
                if: first_word = 0 || length(first_word) < 2U || ((cast: (@char) first_word\storage))[length(first_word) - 1U] != '['
                    return: 0
                first_square :@KernelLmx (cast: (@KernelLmx) cells[0])
                return: (cast: (int) (Walk\state_holder_from_to_int_marks\counted(state first_square 0U) + Walk\state_holder_from_to_int_marks\counted(state holder 1U) > 0))
        ---
        state_holder_to_int_entry:
''')
save(p, t, ends)

p, t, ends = load("interpreter.lm2")
# the bounds of one suffix are read by one method, for a slice and for the slice of a chain
head = t.index("        state_slot_source_from_count_step_to_int_slice:\n")
inner_head = t.index("                holder :@KernelLmx (cast: (@KernelLmx) slot@)\n", head)
inner_tail = t.index("                if: bound_step = 0LL\n", head)
t = t[:inner_head] + r'''                holder :@KernelLmx (cast: (@KernelLmx) slot@)
                bound_start :longlong 0LL
                bound_stop :longlong 0LL
                bound_step :longlong 1LL
                flags :int 0
                bounded :int Interpreter\state_holder_from_start_stop_step_flags_to_int_bounds\taken(state holder 0U @bound_start @bound_stop @bound_step @flags)
                if: bounded != Interpreter\flows\next
                    return: bounded
''' + t[inner_tail:]
t = once(t, r'''                arena :@KernelArena state\arena
                label :@KernelLmx Names\arena_slot\lookup(arena slot)
                named :@KernelLmx Names\arena_bytes_count\intern(arena (cast: (@char) label\storage) length(label) - 1U)
                if: named = 0
                    return: Interpreter\flows\memory
                holder :@KernelLmx (cast: (@KernelLmx) slot@)
                bound_start :longlong 0LL
''', r'''                arena :@KernelArena state\arena
                label :@KernelLmx Names\arena_slot\lookup(arena slot)
                if: label != 0 && Printer\arena_name_word\equals(arena label "var[]") != 0
                    return: Interpreter\state_slot_source_from_count_step_to_int_slice\chain(state slot source from count step)
                named :@KernelLmx Names\arena_bytes_count\intern(arena (cast: (@char) label\storage) length(label) - 1U)
                if: named = 0
                    return: Interpreter\flows\memory
                holder :@KernelLmx (cast: (@KernelLmx) slot@)
                bound_start :longlong 0LL
''')
t = once(t, r'''                step@ := bound_step
                return: Interpreter\flows\next
        ---
        state_target_value_broadcast_to_int_slice:
''', r'''                step@ := bound_step
                return: Interpreter\flows\next
            ---
            # `a[i][s:e]` and `a[s:e][j]` over an Array of two axes: the scalar first, then the bounds of the slice, then the Array read
            chain:
                arena :@KernelArena state\arena
                holder :@KernelLmx (cast: (@KernelLmx) slot@)
                cells :@@ (cast: (@@) holder\storage)
                first_word :@KernelLmx Names\arena_slot\lookup(arena cells)
                named :@KernelLmx Names\arena_bytes_count\intern(arena (cast: (@char) first_word\storage) length(first_word) - 1U)
                if: named = 0
                    return: Interpreter\flows\memory
                first_square :@KernelLmx (cast: (@KernelLmx) cells[0])
                rowed :int (cast: (int) (Interpreter\state_holder_from_to_int_marks\counted(state first_square 0U) = 0))
                scalar_cell :@@ cells + 1U
                suffix :@KernelLmx first_square
                suffix_from :size_t 0U
                if: rowed != 0
                    scalar_cell := (cast: (@@) first_square\storage)
                    suffix := holder
                    suffix_from := 1U
                flow :int Interpreter\state_slot_to_int\computed(state scalar_cell)
                if: flow != Interpreter\flows\next
                    return: flow
                answer :@StaticValue state\answer
                if: answer\state = Static\states\none || answer\floating != 0 || Interpreter\state_type_to_int\pointered(state answer\type) != 0
                    return: Interpreter\state_rule_to_int\refuse(state "an index that is no integer is not interpreted yet")
                if: answer\negative != 0 && answer\magnitude != 0ULL
                    return: Interpreter\state_failure_to_int\raised(state (cast: (@char) 0))
                said :ulonglong answer\magnitude
                bound_start :longlong 0LL
                bound_stop :longlong 0LL
                bound_step :longlong 1LL
                flags :int 0
                bounded :int Interpreter\state_holder_from_start_stop_step_flags_to_int_bounds\taken(state suffix suffix_from @bound_start @bound_stop @bound_step @flags)
                if: bounded != Interpreter\flows\next
                    return: bounded
                if: bound_step = 0LL
                    return: Interpreter\state_rule_to_int\refuse(state "a slice step of zero in a row or a column is not interpreted yet")
                found :@@ Interpreter\state_name_to_ref_ref\visible(state named)
                if: found = 0 || found@ = 0 || Interpreter\state_type_to_ref_lmx\element(state Records\value\type_of((cast: (@byte) found@))) = 0
                    return: Interpreter\state_rule_to_int\refuse(state "a slice of what is no Array is not interpreted yet")
                record :@KernelLmx (cast: (@KernelLmx) found@)
                axes :@KernelLmx Interpreter\state_type_to_ref_lmx\shape(state Records\value\type_of((cast: (@byte) record)))
                if: axes = 0 || length(axes) != 2U
                    return: Interpreter\state_rule_to_int\refuse(state "a chain of suffixes over an Array of another count of axes is not interpreted yet")
                second :@byte (cast: (@byte) Records\owner_index_to_ref\read(axes 1U))
                if: second = 0 || Records\value\type_of(second) != Types\arena_to_ref_lmx\size(arena)
                    return: Interpreter\state_rule_to_int\refuse(state "an index of an Array whose inner extent is open is not interpreted yet")
                inner :size_t ((cast: (@size_t) second))@
                if: said > (cast: (ulonglong) length(record))
                    return: Interpreter\state_failure_to_int\raised(state (cast: (@char) 0))
                scalar :longlong (cast: (longlong) said)
                axis :longlong (cast: (longlong) inner)
                if: rowed = 0
                    axis := 0LL
                    if: inner != 0U
                        axis := (cast: (longlong) (length(record) / inner))
                first :longlong (cast: (longlong) Arrays\slice_length_flags_bounds_to_size_t\first(axis flags bound_start bound_stop bound_step))
                taken_count :size_t Arrays\slice_length_flags_bounds_to_size_t\count(axis flags bound_start bound_stop bound_step)
                offset :longlong scalar * (cast: (longlong) inner) + first
                stride :longlong bound_step
                if: rowed = 0
                    offset := first * (cast: (longlong) inner) + scalar
                    stride := bound_step * (cast: (longlong) inner)
                each :size_t 0U
                while: each < taken_count
                    at :longlong offset + (cast: (longlong) each) * stride
                    if: at < 0LL || at >= (cast: (longlong) length(record))
                        return: Interpreter\state_failure_to_int\raised(state (cast: (@char) 0))
                    each := each + 1U
                source@ := (cast: (@byte) record)
                from@ := offset
                count@ := taken_count
                step@ := stride
                return: Interpreter\flows\next
        ---
        # the count of `:` and `::` among the cells of holder from the one numbered from
        state_holder_from_to_int_marks:
            state :@InterpreterState
            holder :@KernelLmx
            from :size_t
            return: int
            counted:
                arena :@KernelArena state\arena
                cells :@@ (cast: (@@) holder\storage)
                at :size_t from
                marks :int 0
                while: at < length(holder)
                    word :@KernelLmx Names\arena_slot\lookup(arena cells + at)
                    if: Printer\arena_place\field(arena cells + at) = Printer\field\atom && word != 0 && (Printer\arena_name_word\equals(arena word ":") != 0 || Printer\arena_name_word\equals(arena word "::") != 0)
                        marks := marks + 1
                    at := at + 1U
                return: marks
        ---
        # the bounds of one suffix, the cells of holder from the one numbered from: start, stop and step each obtained once; flags 1 a start is written, 2 a stop
        state_holder_from_start_stop_step_flags_to_int_bounds:
            state :@InterpreterState
            holder :@KernelLmx
            from :size_t
            start :@longlong
            stop :@longlong
            step :@longlong
            flags :@int
            return: int
            taken:
                arena :@KernelArena state\arena
                cells :@@ (cast: (@@) holder\storage)
                part_of :int 0
                at :size_t from
                while: at < length(holder)
                    field :int Printer\arena_place\field(arena cells + at)
                    if: field != Printer\field\comment && field != Printer\field\string_mark
                        part :@KernelLmx Names\arena_slot\lookup(arena cells + at)
                        if: field = Printer\field\atom && part != 0 && Printer\arena_name_word\equals(arena part ":") != 0
                            part_of := part_of + 1
                        else:
                            if: field = Printer\field\atom && part != 0 && Printer\arena_name_word\equals(arena part "::") != 0
                                part_of := part_of + 2
                            else:
                                if: part_of > 2
                                    return: Interpreter\state_rule_to_int\refuse(state "a slice has three bounds at most")
                                flow :int Interpreter\state_slot_to_int\computed(state cells + at)
                                if: flow != Interpreter\flows\next
                                    return: flow
                                answer :@StaticValue state\answer
                                if: answer\state = Static\states\none || answer\floating != 0 || Interpreter\state_type_to_int\pointered(state answer\type) != 0
                                    return: Interpreter\state_rule_to_int\refuse(state "a slice bound that is no integer is not interpreted yet")
                                magnitude :ulonglong answer\magnitude
                                if: magnitude > 9223372036854775807ULL
                                    magnitude := 9223372036854775807ULL
                                said :longlong (cast: (longlong) magnitude)
                                if: answer\negative != 0
                                    said := 0LL - said
                                if: part_of = 0
                                    start@ := said
                                    flags@ := flags@ + 1
                                if: part_of = 1
                                    stop@ := said
                                    flags@ := flags@ + 2
                                if: part_of = 2
                                    step@ := said
                    at := at + 1U
                return: Interpreter\flows\next
        ---
        state_target_value_broadcast_to_int_slice:
''')
# a var[] that holds `a[` first, one suffix a slice and the other one index, is a slice too
t = once(t, r'''                arena :@KernelArena state\arena
                if: Interpreter\state_slot_to_int\subscript(state slot) = 0
                    return: 0
                word :@KernelLmx Names\arena_slot\lookup(arena slot)
                if: word = 0 || Printer\arena_name_word\equals(arena word "var[]") != 0
                    return: 0
''', r'''                arena :@KernelArena state\arena
                marked :@KernelLmx Names\arena_slot\lookup(arena slot)
                if: marked != 0 && Printer\arena_name_word\equals(arena marked "var[]") != 0 && Printer\arena_place\field(arena slot) != Printer\field\literal
                    return: Interpreter\state_slot_to_int_slice\chained(state slot)
                if: Interpreter\state_slot_to_int\subscript(state slot) = 0
                    return: 0
                word :@KernelLmx Names\arena_slot\lookup(arena slot)
                if: word = 0 || Printer\arena_name_word\equals(arena word "var[]") != 0
                    return: 0
''')
t = once(t, r'''            # the value of a slice: a new Array of the selected elements, the elements' own TYPE and an extent left open, into state answer
            value:
''', r'''            # whether the var[] is `a[i][s:e]` or `a[s:e][j]`: the square `a[` first, one of the two suffixes a slice and the other one index
            chained:
                arena :@KernelArena state\arena
                holder :@KernelLmx (cast: (@KernelLmx) slot@)
                if: holder = 0 || length(holder) < 2U
                    return: 0
                cells :@@ (cast: (@@) holder\storage)
                first_word :@KernelLmx Names\arena_slot\lookup(arena cells)
                if: first_word = 0 || Printer\arena_name_word\equals(arena first_word "var[]") != 0 || length(first_word) < 2U || ((cast: (@char) first_word\storage))[length(first_word) - 1U] != '['
                    return: 0
                first_square :@KernelLmx (cast: (@KernelLmx) cells[0])
                first_marks :int Interpreter\state_holder_from_to_int_marks\counted(state first_square 0U)
                later_marks :int Interpreter\state_holder_from_to_int_marks\counted(state holder 1U)
                if: first_marks = 0 && later_marks != 0 && length(first_square) = 1U
                    return: 1
                if: first_marks != 0 && later_marks = 0 && length(holder) = 2U
                    return: 1
                return: 0
            ---
            # the value of a slice: a new Array of the selected elements, the elements' own TYPE and an extent left open, into state answer
            value:
''')
save(p, t, ends)

if (here / "ACCEPTANCE-ROWS.tsv").exists():
    shutil.copytree(here / "tests", tree / "lmx-dev/kernel-3/tests", dirs_exist_ok=True)
    table = tree / "tools/lmx_dev/acceptance_cases.tsv"
    if table.exists():
        rows = table.read_bytes()
        for row in (here / "ACCEPTANCE-ROWS.tsv").read_bytes().splitlines(keepends=True):
            if b"\n" + row.split(b"\t")[0] + b"\t" not in rows:
                rows += row
        table.write_bytes(rows)
print("applied: a row and a column of an Array of two axes")
