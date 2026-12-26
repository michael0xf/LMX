#!/usr/bin/env python3
# slices, step 2 (examples, 26 December 2026; opus): a slice given as the value of an open Array of one axis is a new Array of the selected elements (LMX_semantics :752-758, :2736; TERNARY_AND_SLICES,
# slice values): start inclusive, stop exclusive, in the order of traversal; an omitted bound leaves its side unrestricted; a negative bound counts from the last element; a step of zero and a bound
# outside the Array end the program by words. Each bound is computed once. Lays over apply.py (the refusal). Usage: copy.py KERNELFOLDER
import pathlib, sys

folder = pathlib.Path(sys.argv[1])
texts = {}


def lay(name, old, new):
    if name not in texts:
        texts[name] = open(folder / name, newline="").read()
    text = texts[name]
    if "\r\n" in text:
        old, new = old.replace("\n", "\r\n"), new.replace("\n", "\r\n")
    assert text.count(old) == 1, (name, old[:90], text.count(old))
    texts[name] = text.replace(old, new)


# the refusal stays for what is no slice; a slice of a plain Array variable goes on as a declaration from another Array
lay("walk.lm2", """                if: square != 0
                    # `values[1:4]` is a square that bears the word's name (`values[`, or `var[]` behind a complete item); a written list bears `[`
                    indexing :@KernelLmx Names\\arena_slot\\lookup(arena square)
                    if: indexing != 0 && length(indexing) > 1U && (((cast: (@char) indexing\\storage))[length(indexing) - 1U] = '[' || Walk\\lmx_text_to_int\\among(indexing "var[]") != 0)
                        LowerOut\\text_to_int\\release(element_text)
                        return: Walk\\state_form_to_int\\note(state "slice_value" "An index or a slice given as the value of an Array is not written yet.")
""", """                sliced :int 0
                slice_square :@@ 0
                slice_source :@KernelLmx 0
                slice_serial :size_t 0U
                slice_flags :int 0
                if: square != 0
                    # `values[1:4]` is a square that bears the word's name (`values[`, or `var[]` behind a complete item); a written list bears `[`
                    indexing :@KernelLmx Names\\arena_slot\\lookup(arena square)
                    if: indexing != 0 && length(indexing) > 1U && (((cast: (@char) indexing\\storage))[length(indexing) - 1U] = '[' || Walk\\lmx_text_to_int\\among(indexing "var[]") != 0)
                        parts :@KernelLmx (cast: (@KernelLmx) square@)
                        part_cells :@@ (cast: (@@) parts\\storage)
                        # start, stop and step: the cell of each, or none; `:` parts them and `::` is two of it
                        @@: bound_start := 0, bound_stop := 0, bound_step := 0
                        separators :int 0
                        crowded :int 0
                        part_at :size_t 0U
                        while: part_at < length(parts)
                            part_field :int Printer\\arena_place\\field(arena part_cells + part_at)
                            if: part_field != Printer\\field\\string_mark && part_field != Printer\\field\\comment
                                part_word :@KernelLmx Names\\arena_slot\\lookup(arena part_cells + part_at)
                                if: part_field = Printer\\field\\atom && part_word != 0 && Walk\\lmx_text_to_int\\among(part_word ":") != 0
                                    separators := separators + 1
                                else:
                                    if: part_field = Printer\\field\\atom && part_word != 0 && Walk\\lmx_text_to_int\\among(part_word "::") != 0
                                        separators := separators + 2
                                    else:
                                        if: separators = 0
                                            if: bound_start != 0
                                                crowded := 1
                                            bound_start := part_cells + part_at
                                        if: separators = 1
                                            if: bound_stop != 0
                                                crowded := 1
                                            bound_stop := part_cells + part_at
                                        if: separators = 2
                                            if: bound_step != 0
                                                crowded := 1
                                            bound_step := part_cells + part_at
                            part_at := part_at + 1U
                        source_array :int 0
                        if: separators >= 1 && separators <= 2 && crowded = 0 && Walk\\lmx_text_to_int\\among(indexing "var[]") = 0 && structure_base = 0
                            state\\wanted := Names\\arena_bytes_count\\intern(arena (cast: (@char) indexing\\storage) length(indexing) - 1U)
                            state\\found := 0
                            if: state\\wanted != 0 && Walk\\state_to_int\\find(state) = 1 && state\\found != 0 && Walk\\arena_type_to_int\\array(arena state\\found) != 0 && Walk\\arena_type_to_int\\pointer(arena state\\found) = 0
                                source_fields :@KernelTypeFields (cast: (@KernelTypeFields) state\\found\\storage)
                                if: (cast: (@KernelLmx) (source_fields\\target)@) = element && length((cast: (@KernelLmx) (source_fields\\axes)@)) = 1U && length(shape) = 1U
                                    source_array := 1
                                    slice_source := state\\wanted
                        if: source_array = 0
                            LowerOut\\text_to_int\\release(element_text)
                            return: Walk\\state_form_to_int\\note(state "slice_value" "An index or a slice given as the value of an Array is not written yet.")
                        sliced := 1
                        slice_square := square
                        square := 0
                        if: bound_start != 0
                            slice_flags := slice_flags + 1
                        if: bound_stop != 0
                            slice_flags := slice_flags + 2
                        state\\array_serial := state\\array_serial + 1U
                        slice_serial := state\\array_serial
                        bound_at :int 0
                        while: bound_at < 3
                            bound_cell :@@ bound_start
                            bound_letter :char 'a'
                            if: bound_at = 1
                                bound_cell := bound_stop
                                bound_letter := 'b'
                            if: bound_at = 2
                                bound_cell := bound_step
                                bound_letter := 'k'
                            if: LowerOut\\text_count_to_int\\spaces(text indent) != 0 || LowerOut\\text_word_to_int\\add(text "lm_sl") != 0 || LowerOut\\text_number_to_int\\write(text slice_serial) != 0 || LowerOut\\text_char_to_int\\put(text bound_letter) != 0 || LowerOut\\text_word_to_int\\add(text " :longlong ") != 0
                                LowerOut\\text_to_int\\release(element_text)
                                return: 2
                            if: bound_cell != 0
                                bound_said :int Walk\\state_slot_text_to_int\\node(state bound_cell text)
                                if: bound_said != 0
                                    LowerOut\\text_to_int\\release(element_text)
                                    return: bound_said
                            else:
                                # a step not written is 1, a bound not written is read as 0 and not used (the flags say so)
                                absent :char '0'
                                if: bound_at = 2
                                    absent := '1'
                                if: LowerOut\\text_char_to_int\\put(text absent) != 0
                                    LowerOut\\text_to_int\\release(element_text)
                                    return: 2
                            if: LowerOut\\text_char_to_int\\put(text '\\n') != 0
                                LowerOut\\text_to_int\\release(element_text)
                                return: 2
                            bound_at := bound_at + 1
                        counting :@KernelLmx Walk\\state_text_text_text_to_ref_lmx\\library(state "Arrays" "slice_source_flags_bounds_to_size_t" "count")
                        if: counting = 0
                            LowerOut\\text_to_int\\release(element_text)
                            return: Walk\\state_form_to_int\\note(state "array_library_array" "Copying or building this Array needs an Array routine that the translator does not yet write for this shape (the copy of the elements, LMX_semantics 12.1.3).")
                        if: LowerOut\\text_count_to_int\\spaces(text indent) != 0 || LowerOut\\text_word_to_int\\add(text "lm_sl") != 0 || LowerOut\\text_number_to_int\\write(text slice_serial) != 0 || LowerOut\\text_word_to_int\\add(text "n :size_t ") != 0
                            LowerOut\\text_to_int\\release(element_text)
                            return: 2
                        state\\callee := counting
                        if: Walk\\state_slot_text_to_int\\named_path(state 0 text) != 0 || LowerOut\\text_char_to_int\\put(text '(') != 0 || LowerOut\\text_name_to_int\\add(text slice_source) != 0 || LowerOut\\text_word_to_int\\add(text ", ") != 0 || LowerOut\\text_number_to_int\\write(text (cast: (size_t) slice_flags)) != 0
                            LowerOut\\text_to_int\\release(element_text)
                            return: 2
                        state\\callee := 0
                        count_letter :int 0
                        while: count_letter < 3
                            if: LowerOut\\text_word_to_int\\add(text ", lm_sl") != 0 || LowerOut\\text_number_to_int\\write(text slice_serial) != 0 || LowerOut\\text_char_to_int\\put(text (count_letter = 0 ? 'a' : (count_letter = 1 ? 'b' : 'k'))) != 0
                                LowerOut\\text_to_int\\release(element_text)
                                return: 2
                            count_letter := count_letter + 1
                        if: LowerOut\\text_word_to_int\\add(text ")\\n") != 0
                            LowerOut\\text_to_int\\release(element_text)
                            return: 2
                # the written list that follows is read only where the square is still one
                if: square != 0
""")

# a slice is no written text and no plain source: the two readings of the declaration's third part are passed over
lay("walk.lm2", """                if: square = 0 && element = Types\\arena_to_ref_lmx\\character(arena) && Printer\\arena_place\\field(arena slot) = Printer\\field\\declaration
                    text_holder""", """                if: sliced = 0 && square = 0 && element = Types\\arena_to_ref_lmx\\character(arena) && Printer\\arena_place\\field(arena slot) = Printer\\field\\declaration
                    text_holder""")
lay("walk.lm2", """                source_cell :@@ 0
                if: square = 0 && Printer\\arena_place\\field(arena slot) = Printer\\field\\declaration
""", """                source_cell :@@ 0
                if: sliced != 0
                    source_cell := slice_square
                if: sliced = 0 && square = 0 && Printer\\arena_place\\field(arena slot) = Printer\\field\\declaration
""")

# a slice goes only into an open Array
lay("walk.lm2", """                state\\array_serial := state\\array_serial + 1U
                serial :size_t state\\array_serial
                # the axes, then the Array
""", """                if: sliced != 0 && (count != 0U || unknown = 0U)
                    LowerOut\\text_to_int\\release(element_text)
                    return: Walk\\state_form_to_int\\note(state "slice_value" "A slice given to an Array of a written extent is not written yet.")
                state\\array_serial := state\\array_serial + 1U
                serial :size_t state\\array_serial
                # the axes, then the Array
""")

# the count the Array is made with: the temporary of the slice, else the written number
lay("walk.lm2", """LowerOut\\text_number_to_int\\write(text count) != 0 || LowerOut\\text_word_to_int\\add(text "U)\\n") != 0""", """Walk\\state_slice_count_text_to_int\\written(state slice_serial count text) != 0""")

lay("walk.lm2", """        state_element_text_to_int:
            state :@WalkState
""", """        state_slice_count_text_to_int:
            state :@WalkState
            slice :size_t
            count :size_t
            text :@LowerText
            return: int
            written:
                if: slice != 0U
                    if: LowerOut\\text_word_to_int\\add(text "lm_sl") != 0 || LowerOut\\text_number_to_int\\write(text slice) != 0 || LowerOut\\text_word_to_int\\add(text "n)\\n") != 0
                        return: 2
                    return: 0
                if: LowerOut\\text_number_to_int\\write(text count) != 0 || LowerOut\\text_word_to_int\\add(text "U)\\n") != 0
                    return: 2
                return: 0
        ---
        state_element_text_to_int:
            state :@WalkState
""")

# the elements: the selected ones, in the order of traversal
lay("walk.lm2", """                if: source_cell != 0
                    elements_call :@KernelLmx Walk\\state_text_text_to_ref_lmx\\library(state "Arrays" "elements_destination_source_to_int")
""", """                if: sliced != 0
                    copying :@KernelLmx Walk\\state_text_text_text_to_ref_lmx\\library(state "Arrays" "slice_destination_source_width_flags_bounds_to_int" "copied")
                    if: copying = 0
                        LowerOut\\text_to_int\\release(element_text)
                        return: Walk\\state_form_to_int\\note(state "array_library_array" "Copying or building this Array needs an Array routine that the translator does not yet write for this shape (the copy of the elements, LMX_semantics 12.1.3).")
                    if: LowerOut\\text_count_to_int\\spaces(text indent) != 0
                        LowerOut\\text_to_int\\release(element_text)
                        return: 2
                    state\\callee := copying
                    if: Walk\\state_slot_text_to_int\\named_path(state 0 text) != 0 || LowerOut\\text_char_to_int\\put(text '(') != 0 || LowerOut\\text_name_to_int\\add(text name) != 0 || LowerOut\\text_word_to_int\\add(text ", ") != 0 || LowerOut\\text_name_to_int\\add(text slice_source) != 0 || LowerOut\\text_word_to_int\\add(text ", sizeof(") != 0 || LowerOut\\text_bytes_count_to_int\\add(text (cast: (@char) element_text\\bytes) element_text\\used) != 0 || LowerOut\\text_word_to_int\\add(text "), ") != 0 || LowerOut\\text_number_to_int\\write(text (cast: (size_t) slice_flags)) != 0
                        LowerOut\\text_to_int\\release(element_text)
                        return: 2
                    state\\callee := 0
                    copy_letter :int 0
                    while: copy_letter < 3
                        if: LowerOut\\text_word_to_int\\add(text ", lm_sl") != 0 || LowerOut\\text_number_to_int\\write(text slice_serial) != 0 || LowerOut\\text_char_to_int\\put(text (copy_letter = 0 ? 'a' : (copy_letter = 1 ? 'b' : 'k'))) != 0
                            LowerOut\\text_to_int\\release(element_text)
                            return: 2
                        copy_letter := copy_letter + 1
                    if: LowerOut\\text_word_to_int\\add(text ")\\n") != 0
                        LowerOut\\text_to_int\\release(element_text)
                        return: 2
                if: sliced = 0 && source_cell != 0
                    elements_call :@KernelLmx Walk\\state_text_text_to_ref_lmx\\library(state "Arrays" "elements_destination_source_to_int")
""")

# the selection and the copy, in the kernel's library of Arrays
lay("arrays.lm2", """        duplicate_fields_owner_to_ref_lmx:
            source :@KernelLmx
            owner :@KernelLmx
""", """        # the elements a slice selects of an Array (LMX_semantics :752-758): flags 1 a start is written, 2 a stop; a bound below zero counts from the last element; a forward start and a stop may be the
        # length, a reverse start is an element
        slice_source_flags_bounds_to_size_t:
            source :@KernelLmx
            flags :int
            start :longlong
            stop :longlong
            step :longlong
            return: size_t
            first:
                have :longlong (cast: (longlong) length(source))
                if: step = 0LL
                    Platform\\text\\abort("lmx: a slice step of zero\\n")
                from :longlong 0LL
                if: step < 0LL
                    from := have - 1LL
                if: flags % 2 != 0
                    from := start
                    if: from < 0LL
                        from := from + have
                    if: from < 0LL || from > have || (step < 0LL && from = have)
                        Platform\\text\\abort("lmx: a slice bound is outside the Array\\n")
                return: (cast: (size_t) from)
            ---
            count:
                have :longlong (cast: (longlong) length(source))
                from :longlong (cast: (longlong) Arrays\\slice_source_flags_bounds_to_size_t\\first(source flags start stop step))
                to :longlong have
                if: step < 0LL
                    to := -1LL
                if: flags >= 2
                    to := stop
                    if: to < 0LL
                        to := to + have
                    if: to < 0LL || to > have
                        Platform\\text\\abort("lmx: a slice bound is outside the Array\\n")
                selected :longlong 0LL
                if: step > 0LL && to > from
                    selected := (to - from + step - 1LL) / step
                if: step < 0LL && from > to
                    selected := (from - to - step - 1LL) / (0LL - step)
                return: (cast: (size_t) selected)
        ---
        slice_destination_source_width_flags_bounds_to_int:
            destination :@KernelLmx
            source :@KernelLmx
            width :size_t
            flags :int
            start :longlong
            stop :longlong
            step :longlong
            return: int
            copied:
                taken :size_t Arrays\\slice_source_flags_bounds_to_size_t\\count(source flags start stop step)
                from :longlong (cast: (longlong) Arrays\\slice_source_flags_bounds_to_size_t\\first(source flags start stop step))
                into :@byte (cast: (@byte) destination\\storage)
                of :@byte (cast: (@byte) source\\storage)
                done :size_t 0U
                while: done < taken
                    Memory\\destination_source_count\\copy(into + done * width, of + (cast: (size_t) from) * width, width)
                    from := from + step
                    done := done + 1U
                return: 0
        ---
        duplicate_fields_owner_to_ref_lmx:
            source :@KernelLmx
            owner :@KernelLmx
""")

# the declaration of a slice holds no written record of values, and no written list of a char Array
lay("walk.lm2", """                by_record :int (cast: (int) (square = 0 && written_literal = 0""", """                by_record :int (cast: (int) (sliced = 0 && square = 0 && written_literal = 0""")
lay("walk.lm2", """                if: square = 0 && written_literal != 0 && element = Types\\arena_to_ref_lmx\\character(arena)""", """                if: sliced = 0 && square = 0 && written_literal != 0 && element = Types\\arena_to_ref_lmx\\character(arena)""")

for name, text in texts.items():
    open(folder / name, "w", newline="").write(text)
