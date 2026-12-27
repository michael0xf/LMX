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
                if: LowerOut\\text_word_to_int\\add(text ") \\"") != 0 || LowerOut\\text_lmx_to_int\\add(text element) != 0 || LowerOut\\text_word_to_int\\add(text "\\" ") != 0 || LowerOut\\text_number_to_int\\write(text product) != 0 || LowerOut\\text_word_to_int\\add(text "U \\"the result of this method\\")") != 0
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
                                    asked_part :int Walk\\state_slot_type_text_to_int_admitted\\written(state bare_operand result_listed indent text)
                                    if: asked_part != 0
                                        return: asked_part
                                    if: LowerOut\\text_char_to_int\\put(text '\\n') != 0
                                        return: 2
                                    return: 0
""")

for name, text in texts.items():
    open(folder / name, "w", newline="").write(text)
