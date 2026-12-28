#!/usr/bin/env python3
# The compiled half of the bracket slice (opus, 28 December; TERNARY_AND_SLICES sections 3, 4, 7, 8), beside fifth's interpreter half and clipping (dev/k3-work/fifth/slice):
# (a) a step of zero is the failure `SequenceStep` of the statement: the handler that takes it, or the method's own `throws:`; where neither is written the library ends the
#     program by words, as before;
# (b) a store into a slice, `nums[1:3] := src`, `nums[::-1] := nums`, `nums[4:] := 3`, `.:`: the source is copied first, the destination keeps its length.
#   python3 -B apply.py TREE   (walk.lm2, arrays.lm2; over release 228, after fifth/slice)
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
''', '''        # the store into a slice (TERNARY_AND_SLICES section 4): the source stands whole before the first write, so overlapping selections read what was there; a source of one
        # element fills where spread is 1 (a scalar, or `.:`), and `:=` of an Array takes exactly the selected count
        slice_destination_flags_bounds_from_count_to_int:
            destination :@KernelLmx
            flags :int
            start :longlong
            stop :longlong
            step :longlong
            from :@byte
            given :size_t
            width :size_t
            spread :int
            return: int
            stored:
                taken :size_t Arrays\\slice_source_flags_bounds_to_size_t\\count(destination flags start stop step)
                at :longlong (cast: (longlong) Arrays\\slice_source_flags_bounds_to_size_t\\first(destination flags start stop step))
                if: given != taken && (spread = 0 || given != 1U)
                    Thread\\raise_to_int\\failed("lmx: the failure interpreter: a slice and its source do not have the same count of elements\\n", 1)
                held :@byte (cast: (@byte) Memory\\count_size\\allocate(given * width + 1U 1U))
                if: held = 0
                    Platform\\no_local_memory\\end()
                Memory\\destination_source_count\\copy(held from given * width)
                into :@byte (cast: (@byte) destination\\storage)
                done :size_t 0U
                while: done < taken
                    one :size_t done
                    if: given = 1U
                        one := 0U
                    Memory\\destination_source_count\\copy(into + (cast: (size_t) at) * width, held + one * width, width)
                    done := done + 1U
                    if: done < taken
                        at := at + step
                Memory\\address\\free(held)
                return: 0
        ---
        duplicate_fields_owner_to_ref_lmx:
''', 1),
])

edit("walk.lm2", [
    # (a) the read of a slice: the step is asked before the count
    ('''                        counting :@KernelLmx Walk\\state_text_text_text_to_ref_lmx\\library(state "Arrays" "slice_source_flags_bounds_to_size_t" "count")
''', '''                        if: bound_step != 0
                            step_said :int Walk\\state_serial_indent_text_to_int_step\\asked(state slice_serial indent text)
                            if: step_said != 0
                                LowerOut\\text_to_int\\release(element_text)
                                return: step_said
                        counting :@KernelLmx Walk\\state_text_text_text_to_ref_lmx\\library(state "Arrays" "slice_source_flags_bounds_to_size_t" "count")
''', 1),
    # (b) the store
    ('''                # a group at the left, or the bare name of a Structure there: the group assignment (state_many_text_to_int)
''', '''                # a store into a slice, `name[start:stop:step] := value` and `.:`
                if: Walk\\lmx_text_to_int\\among(word ":= .:") != 0 && length(body) = 2U
                    sliced_store :int Walk\\state_slot_indent_text_to_int_sliced\\stored(state inner indent text (cast: (int) (Walk\\lmx_text_to_int\\among(word ".:") != 0)))
                    if: sliced_store != -1
                        return: sliced_store
                # a group at the left, or the bare name of a Structure there: the group assignment (state_many_text_to_int)
''', 1),
    ('''        state_array_of_to_ref_lmx:
''', '''        state_serial_indent_text_to_int_step:
            state :@WalkState
            serial :size_t
            indent :size_t
            text :@LowerText
            return: int
            # a step of zero of the slice number serial is the failure `SequenceStep` of the statement: the handler that takes it, else the method's own list; where neither is
            # written nothing is written here, and the library ends the program by words
            asked:
                arena :@KernelArena state\\arena
                if: state\\method = 0 || state\\piece_catches != 0
                    return: 0
                name :@KernelLmx Names\\arena_bytes_count\\intern(arena "SequenceStep" 12U)
                if: name = 0
                    return: 2
                taker :@KernelLmx Walk\\state_name_list_to_ref_lmx\\handler(state name state\\list)
                own :c.FailureList sys.c\\zero(c.FailureList)
                outward :int 0
                if: state\\group != 0
                    listed_said :int Walk\\state_method_faults_to_int\\listed(state state\\method @own)
                    if: listed_said != 0
                        return: listed_said
                    outward := Walk\\state_faults_name_to_int\\number(state @own name)
                    Memory\\address\\free(own\\names)
                if: taker = 0 && outward = 0
                    return: 0
                if: LowerOut\\text_count_to_int\\spaces(text indent) != 0 || LowerOut\\text_word_to_int\\add(text "if: lm_sl") != 0 || LowerOut\\text_number_to_int\\write(text serial) != 0 || LowerOut\\text_word_to_int\\add(text "k = 0LL\\n") != 0
                    return: 2
                if: taker = 0
                    return: Walk\\state_number_indent_text_to_int\\leaves(state outward indent + 4U text)
                if: state\\fin_count > 0U && Walk\\state_taker_indent_text_to_int_finally\\passed(state taker indent + 4U text) != 0
                    return: 2
                ordinal :size_t 0U
                Walk\\state_list_target_count_to_int\\met(state state\\method taker @ordinal)
                if: LowerOut\\text_count_to_int\\spaces(text indent + 4U) != 0 || LowerOut\\text_word_to_int\\add(text "l1_jump(lm_catch_") != 0 || LowerOut\\text_number_to_int\\write(text ordinal) != 0 || LowerOut\\text_word_to_int\\add(text ")\\n") != 0
                    return: 2
                return: 0
        ---
        state_slot_indent_text_to_int_sliced:
            state :@WalkState
            target :@@
            indent :size_t
            text :@LowerText
            # 1 for `.:`
            spread :int
            return: int
            # the store into a slice of an Array of one axis held by its name; -1 where the target is no such slice
            stored:
                arena :@KernelArena state\\arena
                # `nums[1:3]` stands as a square that bears the word's name, or as a frame
                kind :int Printer\\arena_place\\field(arena target)
                if: kind != Printer\\field\\frame && kind != Printer\\field\\square
                    return: -1
                indexing :@KernelLmx Names\\arena_slot\\lookup(arena target)
                if: indexing = 0 || length(indexing) < 2U || ((cast: (@char) indexing\\storage))[length(indexing) - 1U] != '['
                    return: -1
                parts :@KernelLmx (cast: (@KernelLmx) target@)
                part_cells :@@ (cast: (@@) parts\\storage)
                @@: start := 0, stop := 0, step := 0
                separators :int 0
                crowded :int 0
                at :size_t 0U
                while: at < length(parts)
                    part_field :int Printer\\arena_place\\field(arena part_cells + at)
                    if: part_field != Printer\\field\\string_mark && part_field != Printer\\field\\comment
                        part_word :@KernelLmx Names\\arena_slot\\lookup(arena part_cells + at)
                        if: part_field = Printer\\field\\atom && part_word != 0 && Walk\\lmx_text_to_int\\among(part_word ":") != 0
                            separators := separators + 1
                        else:
                            if: part_field = Printer\\field\\atom && part_word != 0 && Walk\\lmx_text_to_int\\among(part_word "::") != 0
                                separators := separators + 2
                            else:
                                if: separators = 0
                                    if: start != 0
                                        crowded := 1
                                    start := part_cells + at
                                if: separators = 1
                                    if: stop != 0
                                        crowded := 1
                                    stop := part_cells + at
                                if: separators = 2
                                    if: step != 0
                                        crowded := 1
                                    step := part_cells + at
                    at := at + 1U
                if: separators = 0
                    return: -1
                if: separators > 2 || crowded != 0
                    return: Walk\\state_form_to_int\\note(state "slice_value" "A slice of this form as the target of a store is not written yet.")
                name :@KernelLmx Names\\arena_bytes_count\\intern(arena (cast: (@char) indexing\\storage) length(indexing) - 1U)
                state\\wanted := name
                state\\found := 0
                if: name = 0 || Walk\\state_to_int\\find(state) != 1 || state\\found = 0 || Walk\\arena_type_to_int\\array(arena state\\found) = 0 || Walk\\arena_type_to_int\\pointer(arena state\\found) != 0
                    return: -1
                fields :@KernelTypeFields (cast: (@KernelTypeFields) state\\found\\storage)
                element :@KernelLmx (cast: (@KernelLmx) (fields\\target)@)
                if: length((cast: (@KernelLmx) (fields\\axes)@)) != 1U
                    return: -1
                value :@@ target + 1U
                value_kind :int Printer\\arena_place\\field(arena value)
                if: value_kind = Printer\\field\\square || value_kind = Printer\\field\\frame
                    of_value :@KernelLmx Names\\arena_slot\\lookup(arena value)
                    # a written list bears `[`; `values[0:1]` bears the word's name: an element by its index is a value, a slice is not written yet here
                    if: value_kind = Printer\\field\\square && (of_value = 0 || length(of_value) < 2U)
                        return: Walk\\state_form_to_int\\note(state "slice_value" "A written list as the source of a store into a slice is not written yet.")
                    if: of_value != 0 && length(of_value) > 1U && ((cast: (@char) of_value\\storage))[length(of_value) - 1U] = '['
                        inner_parts :@KernelLmx (cast: (@KernelLmx) value@)
                        inner_cells :@@ (cast: (@@) inner_parts\\storage)
                        look :size_t 0U
                        while: look < length(inner_parts)
                            look_word :@KernelLmx Names\\arena_slot\\lookup(arena inner_cells + look)
                            if: Printer\\arena_place\\field(arena inner_cells + look) = Printer\\field\\atom && look_word != 0 && Walk\\lmx_text_to_int\\among(look_word ": ::") != 0
                                return: Walk\\state_form_to_int\\note(state "slice_value" "A slice as the source of a store into a slice is not written yet.")
                            look := look + 1U
                source :@KernelLmx Walk\\state_array_of_to_ref_lmx\\of(state value)
                listed :int 0
                if: source != 0 && Walk\\arena_type_to_int\\array(arena source) != 0 && Walk\\arena_type_to_int\\pointer(arena source) = 0
                    listed := 1
                    source_fields :@KernelTypeFields (cast: (@KernelTypeFields) source\\storage)
                    if: (cast: (@KernelLmx) (source_fields\\target)@) != element || length((cast: (@KernelLmx) (source_fields\\axes)@)) != 1U
                        return: Walk\\state_form_to_int\\note(state "slice_value" "An Array of another element TYPE or of several axes as the source of a store into a slice is not written yet.")
                state\\array_serial := state\\array_serial + 1U
                serial :size_t state\\array_serial
                which :int 0
                while: which < 3
                    bound :@@ start
                    letter :char 'a'
                    if: which = 1
                        bound := stop
                        letter := 'b'
                    if: which = 2
                        bound := step
                        letter := 'k'
                    if: LowerOut\\text_count_to_int\\spaces(text indent) != 0 || LowerOut\\text_word_to_int\\add(text "lm_sl") != 0 || LowerOut\\text_number_to_int\\write(text serial) != 0 || LowerOut\\text_char_to_int\\put(text letter) != 0 || LowerOut\\text_word_to_int\\add(text " :longlong ") != 0
                        return: 2
                    if: bound != 0
                        said :int Walk\\state_slot_text_to_int\\node(state bound text)
                        if: said != 0
                            return: said
                    else:
                        absent :char '0'
                        if: which = 2
                            absent := '1'
                        if: LowerOut\\text_char_to_int\\put(text absent) != 0
                            return: 2
                    if: LowerOut\\text_char_to_int\\put(text '\\n') != 0
                        return: 2
                    which := which + 1
                if: step != 0
                    step_said :int Walk\\state_serial_indent_text_to_int_step\\asked(state serial indent text)
                    if: step_said != 0
                        return: step_said
                # the source: the Array itself, or the one value that fills
                if: LowerOut\\text_count_to_int\\spaces(text indent) != 0 || LowerOut\\text_word_to_int\\add(text "lm_sl") != 0 || LowerOut\\text_number_to_int\\write(text serial) != 0
                    return: 2
                if: listed != 0
                    if: LowerOut\\text_word_to_int\\add(text "s :@KernelLmx ") != 0
                        return: 2
                else:
                    if: LowerOut\\text_word_to_int\\add(text "v :") != 0
                        return: 2
                    if: Walk\\state_model_text_to_int\\spelled(state element text) != 0
                        return: Walk\\state_form_to_int\\note(state "slice_value" "A store into a slice: its element TYPE has no spelling.")
                    if: LowerOut\\text_char_to_int\\put(text ' ') != 0
                        return: 2
                value_said :int Walk\\state_slot_text_to_int\\node(state value text)
                if: value_said != 0
                    return: value_said
                if: LowerOut\\text_char_to_int\\put(text '\\n') != 0
                    return: 2
                storing :@KernelLmx Walk\\state_text_text_text_to_ref_lmx\\library(state "Arrays" "slice_destination_flags_bounds_from_count_to_int" "stored")
                if: storing = 0
                    return: Walk\\state_form_to_int\\note(state "slice_value" "A store into a slice needs an Array routine that this tree has not.")
                if: LowerOut\\text_count_to_int\\spaces(text indent) != 0
                    return: 2
                state\\callee := storing
                named_said :int Walk\\state_slot_text_to_int\\named_path(state 0 text)
                state\\callee := 0
                if: named_said != 0 || LowerOut\\text_char_to_int\\put(text '(') != 0 || LowerOut\\text_name_to_int\\add(text name) != 0 || LowerOut\\text_word_to_int\\add(text ", ") != 0
                    return: 2
                flags :size_t 0U
                if: start != 0
                    flags := flags + 1U
                if: stop != 0
                    flags := flags + 2U
                if: LowerOut\\text_number_to_int\\write(text flags) != 0 || Walk\\state_serial_text_to_int_bounds\\passed(state serial text) != 0
                    return: 2
                if: listed != 0
                    if: LowerOut\\text_word_to_int\\add(text ", (cast: (@byte) lm_sl") != 0 || LowerOut\\text_number_to_int\\write(text serial) != 0 || LowerOut\\text_word_to_int\\add(text "s\\\\storage), lm_sl") != 0 || LowerOut\\text_number_to_int\\write(text serial) != 0 || LowerOut\\text_word_to_int\\add(text "s\\\\length") != 0
                        return: 2
                else:
                    if: LowerOut\\text_word_to_int\\add(text ", (cast: (@byte) @lm_sl") != 0 || LowerOut\\text_number_to_int\\write(text serial) != 0 || LowerOut\\text_word_to_int\\add(text "v), 1U") != 0
                        return: 2
                if: LowerOut\\text_word_to_int\\add(text ", sizeof(") != 0 || Walk\\state_model_text_to_int\\spelled(state element text) != 0
                    return: 2
                if: listed != 0 && spread = 0
                    if: LowerOut\\text_word_to_int\\add(text "), 0)\\n") != 0
                        return: 2
                else:
                    if: LowerOut\\text_word_to_int\\add(text "), 1)\\n") != 0
                        return: 2
                return: 0
        ---
        state_serial_text_to_int_bounds:
            state :@WalkState
            serial :size_t
            text :@LowerText
            return: int
            # `, lm_slNa, lm_slNb, lm_slNk` of the slice number serial
            passed:
                which :int 0
                while: which < 3
                    letter :char 'a'
                    if: which = 1
                        letter := 'b'
                    if: which = 2
                        letter := 'k'
                    if: LowerOut\\text_word_to_int\\add(text ", lm_sl") != 0 || LowerOut\\text_number_to_int\\write(text serial) != 0 || LowerOut\\text_char_to_int\\put(text letter) != 0
                        return: 2
                    which := which + 1
                return: 0
        ---
        state_array_of_to_ref_lmx:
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
print("applied: the compiled half of the slice: a step of zero is SequenceStep, and a store into a slice is written")
