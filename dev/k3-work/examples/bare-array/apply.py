#!/usr/bin/env python3
# `p@` of a bare `@` where the place states `[]T` (opus, 27 December): the record's TYPE is asked at run, once an access; an Array of T (of the stated extent) is given, anything else stops by
# words. First the result of a method (join, cycle, padLeft, padRight of the library). Usage: apply.py KERNELFOLDER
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


# the kernel's side: the question of the record at run
lay("arrays.lm2", """        source_to_ref_lmx:
            source :@KernelLmx
            return: @KernelLmx
""", """        # THE ARRAY BEHIND A BARE `@` where a position states `[]T`: the record is asked once an access; an Array of one axis whose element TYPE is spelled `element`, of `extent` elements where
        # that is not 0, comes back; anything else stops by words that name the position
        record_element_extent_place_to_ref_lmx:
            record :@
            element :@char
            extent :size_t
            place :@char
            return: @KernelLmx
            admitted:
                arena :@KernelArena Thread\\item_to_ref_KernelArena\\arena(Thread\\ref_lmx\\current())
                found :@char "no record"
                spelled :@KernelLmx 0
                count :size_t 0U
                if: arena != 0 && record != 0 && Arena\\arena_address\\held_record(arena (cast: (@byte) record)) != 0
                    from :@KernelLmx Records\\value\\type_of((cast: (@byte) record))
                    found := "no Array"
                    if: from != 0
                        fields :@KernelTypeFields (cast: (@KernelTypeFields) from\\storage)
                        if: fields\\family = Types\\arena_to_ref_lmx\\characters(arena) && fields\\target != 0 && (fields\\target)@ != 0 && fields\\axes != 0 && (fields\\axes)@ != 0
                            found := "an Array of other axes"
                            if: length((cast: (@KernelLmx) (fields\\axes)@)) = 1U
                                found := "an Array of another element TYPE"
                                spelled := Types\\arena_type_to_ref_lmx\\system_name(arena (cast: (@KernelLmx) (fields\\target)@))
                                count := length((cast: (@KernelLmx) record))
                                if: spelled != 0 && length(spelled) = Memory\\text\\measure(element) && Memory\\left_right_count\\compare((cast: (@char) spelled\\storage) element length(spelled)) = 0
                                    if: extent = 0U || count = extent
                                        return: (cast: (@KernelLmx) record)
                                    found := "an Array of another length"
                c.fputs("lmx: `p@`: " c.stderr)
                c.fputs(place c.stderr)
                c.fputs(" takes an Array of " c.stderr)
                c.fputs(element c.stderr)
                c.fputs(", the record behind the pointer is " c.stderr)
                c.fputs(found c.stderr)
                Platform\\text\\abort("\\n")
                return: 0
        ---
        source_to_ref_lmx:
            source :@KernelLmx
            return: @KernelLmx
""")

# the walk's side: the dereference of a bare `@`, and the call written for it
lay("walk.lm2", """        state_array_of_to_ref_lmx:
""", """        # the operand of `p@` where p is a bare `@` (a declared place, or a call that answers one); 0 otherwise
        state_bare_deref_to_ref_ref:
            state :@WalkState
            slot :@@
            return: @@
            bare:
                arena :@KernelArena state\\arena
                if: Printer\\arena_place\\field(arena slot) != Printer\\field\\frame || Printer\\arena_name_word\\equals(arena Names\\arena_slot\\lookup(arena slot) "var@") = 0
                    return: 0
                over :@KernelLmx (cast: (@KernelLmx) slot@)
                if: length(over) != 1U
                    return: 0
                operand :@@ (cast: (@@) over\\storage)
                kept_wanted :@KernelLmx state\\wanted
                kept_found :@KernelLmx state\\found
                kept_form :@char state\\form
                kept_ruled :int state\\ruled
                bare_typed :int 0
                shown :@WalkType Walk\\state_to_ref_type\\cell(state)
                if: shown != 0 && Walk\\state_slot_out_to_int\\type(state operand shown) = 0 && shown\\type = Types\\arena_to_ref_lmx\\pointer(arena)
                    bare_typed := 1
                state\\wanted := kept_wanted
                state\\found := kept_found
                state\\form := kept_form
                state\\ruled := kept_ruled
                if: bare_typed != 0
                    return: operand
                return: 0
        # `p@` at a place stating the Array TYPE `wanted`: the call of the kernel's question, written into the text; 0 written, 1 refused, 2 no memory
        state_slot_type_text_to_int_admitted:
            state :@WalkState
            operand :@@
            wanted :@KernelLmx
            indent :size_t
            text :@LowerText
            place :@char
            return: int
            written:
                arena :@KernelArena state\\arena
                fields :@KernelTypeFields (cast: (@KernelTypeFields) wanted\\storage)
                element :@KernelLmx Types\\arena_type_to_ref_lmx\\system_name(arena (cast: (@KernelLmx) (fields\\target)@))
                size_t: product := 0U, unknown := 0U
                if: element = 0 || Arrays\\arena_description_product_unknown\\read(arena wanted @product @unknown) != 0
                    return: Walk\\state_form_to_int\\note(state "an Array of a bare `@` whose element is no system TYPE is not written yet" 0)
                if: unknown != 0U
                    product := 0U
                question :@KernelLmx Walk\\state_text_text_to_ref_lmx\\library(state "Arrays" "record_element_extent_place_to_ref_lmx")
                if: question = 0
                    return: Walk\\state_form_to_int\\note(state "an Array of a bare `@` without the kernel's question" 0)
                state\\callee := question
                if: Walk\\state_slot_text_to_int\\named_path(state 0 text) != 0 || LowerOut\\text_word_to_int\\add(text "((cast: (@) ") != 0
                    return: 2
                state\\callee := 0
                part :int Walk\\state_slot_indent_text_to_int\\expression(state operand indent text)
                if: part != 0
                    return: part
                if: LowerOut\\text_word_to_int\\add(text ") \\"") != 0 || LowerOut\\text_lmx_to_int\\add(text element) != 0 || LowerOut\\text_word_to_int\\add(text "\\" ") != 0 || LowerOut\\text_number_to_int\\write(text product) != 0 || LowerOut\\text_word_to_int\\add(text "U \\"") != 0 || LowerOut\\text_word_to_int\\add(text place) != 0 || LowerOut\\text_word_to_int\\add(text "\\")") != 0
                    return: 2
                return: 0
        ---
        # `p@` at a declaration or an actual stating the Array TYPE `wanted`: asked once, in a line before the statement, into a temporary that is written wherever the slot stands.
        # -1 where the slot is no such dereference, 0 where it is held, else the walk's code of the refusal
        state_slot_type_text_to_int_held:
            state :@WalkState
            slot :@@
            wanted :@KernelLmx
            place :@char
            statement_text :@LowerText
            statement_indent :size_t
            return: int
            hold:
                operand :@@ Walk\\state_bare_deref_to_ref_ref\\bare(state slot)
                if: operand = 0 || (state\\literal_indent = 0U && statement_text = 0)
                    return: -1
                into :@LowerText statement_text
                depth :size_t statement_indent
                if: state\\literal_indent != 0U
                    if: state\\literal_text = 0
                        state\\literal_text := LowerOut\\to_ref_text\\new()
                        if: state\\literal_text = 0
                            return: 2
                    into := state\\literal_text
                    depth := state\\literal_indent - 1U
                state\\array_serial := state\\array_serial + 1U
                serial :size_t state\\array_serial
                if: LowerOut\\text_count_to_int\\spaces(into depth) != 0 || LowerOut\\text_word_to_int\\add(into "lm_v") != 0 || LowerOut\\text_number_to_int\\write(into serial) != 0 || LowerOut\\text_word_to_int\\add(into " :@KernelLmx ") != 0
                    return: 2
                asked :int Walk\\state_slot_type_text_to_int_admitted\\written(state operand wanted depth into place)
                if: asked != 0
                    return: asked
                if: LowerOut\\text_char_to_int\\put(into '\\n') != 0 || Walk\\state_slot_serial_to_int\\hold(state slot serial) != 0
                    return: 2
                return: 0
        ---
        state_array_of_to_ref_lmx:
""")

lay("walk.lm2", """                                if: Walk\\state_array_of_to_ref_lmx\\of(state inner) = 0
                                    return: Walk\\state_form_to_int\\note(state "an Array result from a value that is no Array" 0)
""", """                                if: Walk\\state_array_of_to_ref_lmx\\of(state inner) = 0
                                    bare_operand :@@ Walk\\state_bare_deref_to_ref_ref\\bare(state inner)
                                    if: bare_operand = 0
                                        return: Walk\\state_form_to_int\\note(state "an Array result from a value that is no Array" 0)
                                    LowerOut\\text_count_to_int\\spaces(text indent)
                                    if: LowerOut\\text_word_to_int\\add(text "return: ") != 0
                                        return: 2
                                    asked_part :int Walk\\state_slot_type_text_to_int_admitted\\written(state bare_operand result_listed indent text "the result of this method")
                                    if: asked_part != 0
                                        return: asked_part
                                    if: LowerOut\\text_char_to_int\\put(text '\\n') != 0
                                        return: 2
                                    return: 0
""")

# a declaration from `p@`
lay("walk.lm2", """                                return: Walk\\state_form_to_int\\note(state "an Array source of other written axes or of another element TYPE" 0)
                    # a value that is a call or another name is not read above: said, never the zeros in its place
""", """                                return: Walk\\state_form_to_int\\note(state "an Array source of other written axes or of another element TYPE" 0)
                        if: given_array = 0 && named_text = 0
                            asked_held :int Walk\\state_slot_type_text_to_int_held\\hold(state given_last kind "this declaration" text indent)
                            if: asked_held > 0
                                LowerOut\\text_to_int\\release(element_text)
                                return: asked_held
                            if: asked_held = 0
                                source_cell := given_last
                    # a value that is a call or another name is not read above: said, never the zeros in its place
""")
# an actual, through a signature and through the method's own inputs
lay("walk.lm2", """                                if: given_array = 0
                                    made_literal :int Walk\\state_slot_literal_to_int\\actual(state target formal_array)
                                    if: made_literal > 0
                                        return: made_literal
                                    if: made_literal < 0
                                        state\\wanted := state\\want_name
                                        return: Walk\\state_form_to_int\\note(state "an Array actual that is no named Array" 0)
""", """                                if: given_array = 0
                                    asked_given :int Walk\\state_slot_type_text_to_int_held\\hold(state target formal_array "this actual" 0 0U)
                                    if: asked_given > 0
                                        return: asked_given
                                    if: asked_given < 0
                                        made_literal :int Walk\\state_slot_literal_to_int\\actual(state target formal_array)
                                        if: made_literal > 0
                                            return: made_literal
                                        if: made_literal < 0
                                            state\\wanted := state\\want_name
                                            return: Walk\\state_form_to_int\\note(state "an Array actual that is no named Array" 0)
""")
lay("walk.lm2", """                            if: had_array = 0
                                made_literal :int Walk\\state_slot_literal_to_int\\actual(state given_slot wanted_array)
                                if: made_literal > 0
                                    return: made_literal
                                if: made_literal < 0
                                    state\\wanted := formal_name
                                    return: Walk\\state_form_to_int\\note(state "an Array actual that is no named Array" 0)
                            admitted_given :int Walk\\state_array_lengths_to_int\\admits(state wanted_array had_array 0 0)
""", """                            if: had_array = 0
                                asked_actual :int Walk\\state_slot_type_text_to_int_held\\hold(state given_slot wanted_array "this actual" 0 0U)
                                if: asked_actual > 0
                                    return: asked_actual
                                if: asked_actual = 0
                                    had_array := wanted_array
                            if: had_array = 0
                                made_literal :int Walk\\state_slot_literal_to_int\\actual(state given_slot wanted_array)
                                if: made_literal > 0
                                    return: made_literal
                                if: made_literal < 0
                                    state\\wanted := formal_name
                                    return: Walk\\state_form_to_int\\note(state "an Array actual that is no named Array" 0)
                            admitted_given :int Walk\\state_array_lengths_to_int\\admits(state wanted_array had_array 0 0)
""")

# the indented writer types the slot first: a slot held in a temporary is written by its name, as the node writer does
lay("walk.lm2", """                wants_return :int (cast: (int) (state\\ret_word != 0))
                state\\ret_word := 0
""", """                wants_return :int (cast: (int) (state\\ret_word != 0))
                state\\ret_word := 0
                held_at :size_t 0U
                while: held_at < state\\held_count
                    if: state\\held_slots[held_at] = (cast: (@) slot)
                        if: wants_return != 0
                            state\\ret_done := 1
                            if: LowerOut\\text_word_to_int\\add(text "return: ") != 0
                                return: 2
                        if: LowerOut\\text_word_to_int\\add(text "lm_v") != 0 || LowerOut\\text_number_to_int\\write(text state\\held_serials[held_at]) != 0
                            return: 2
                        return: 0
                    held_at := held_at + 1U
""")

for name, text in texts.items():
    open(folder / name, "w", newline="").write(text)
