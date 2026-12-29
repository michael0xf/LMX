#!/usr/bin/env python3
# `v [*] w` OF TWO VECTORS IS A NUMBER (opus, 28 December, for 233, the first of the rest of the operations over Arrays): a vector counts as a row on the left and a
# column on the right and those axes are removed (ARRAY_EXPRESSIONS :183), so nothing of an Array is left. The translator writes the sum of the products into a local
# before the statement that names it, the road a call with failures takes; lengths written are compared where they are written, else as the program runs, with the words
# of the matrix product. A condition of a loop has no place before it: refused by words. The interpreter computes the sum in one cell and reads it back.
# Over opus/base232. Usage: apply.py KERNELFOLDER
import pathlib, sys


def lay_in(name, pairs):
    p = pathlib.Path(sys.argv[1]) / name
    t = open(p, newline="").read()
    crlf = "\r\n" in t
    if crlf:
        t = t.replace("\r\n", "\n")
    for old, new in pairs:
        assert t.count(old) == 1, (name, old[:120], t.count(old))
        t = t.replace(old, new)
    if crlf:
        t = t.replace("\n", "\r\n")
    open(p, "w", newline="").write(t)


GROUPS = r'''        state_dot_to_ref_lmx:
            state :@WalkState
            slot :@@
            return: @KernelLmx
            # the element TYPE where the node at slot is `v [*] w` of two vectors, whose value is a number (ARRAY_EXPRESSIONS :183); 0 for every other node
            element:
                arena :@KernelArena state\arena
                if: Printer\arena_place\field(arena slot) != Printer\field\frame
                    return: 0
                word :@KernelLmx Names\arena_slot\lookup(arena slot)
                if: word = 0 || Printer\arena_name_word\equals(arena word "[*]") = 0
                    return: 0
                holder :@KernelLmx (cast: (@KernelLmx) slot@)
                if: holder = 0 || length(holder) != 2U
                    return: 0
                cells :@@ (cast: (@@) holder\storage)
                # each side a vector: an Array of one axis, or a slice or a row, which an operand of a sign copies into one
                element :@KernelLmx 0
                side :size_t 0U
                while: side < 2U
                    own :@KernelLmx Walk\state_array_of_to_ref_lmx\of(state cells + side)
                    one :@KernelLmx 0
                    if: own != 0
                        if: Walk\state_array_axis_to_size_t\rank(state own 0U) != 1U
                            return: 0
                        fields :@KernelTypeFields (cast: (@KernelTypeFields) own\storage)
                        one := (cast: (@KernelLmx) (fields\target)@)
                    else: if: Walk\state_operand_slot_to_int\sliced(state cells + side) != 0
                        one := Walk\state_operand_to_ref_lmx\element(state cells + side)
                    if: one = 0 || (side = 1U && one != element)
                        return: 0
                    element := one
                    side := side + 1U
                if: Types\arena_type_to_ref_lmx\system_name(arena element) = 0
                    return: 0
                return: element
        ---
        state_dot_indent_text_to_int:
            state :@WalkState
            slot :@@
            element :@KernelLmx
            indent :size_t
            text :@LowerText
            return: int
            # `v [*] w` of two vectors written before the statement that holds it: the sum of the products into the local lm_v<serial>, which the statement then names
            lifted:
                arena :@KernelArena state\arena
                holder :@KernelLmx (cast: (@KernelLmx) slot@)
                cells :@@ (cast: (@@) holder\storage)
                left :@KernelLmx Walk\state_array_of_to_ref_lmx\of(state cells)
                right :@KernelLmx Walk\state_array_of_to_ref_lmx\of(state cells + 1U)
                # the written count of a side, 0 where it is not written (an open Array, a slice)
                count :size_t 0U
                if: left != 0
                    count := Walk\state_array_axis_to_size_t\extent(state left 0U)
                other :size_t 0U
                if: right != 0
                    other := Walk\state_array_axis_to_size_t\extent(state right 0U)
                if: count != 0U && other != 0U && count != other
                    state\form := 0
                    return: Walk\state_rule_to_int\refuse(state "the sizes of the axes of the matrix product do not agree")
                word :@KernelLmx Types\arena_type_to_ref_lmx\system_name(arena element)
                state\operand_count := 0U
                opening :int Walk\state_operand_slot_indent_text_to_int\opened(state cells indent text)
                if: opening = 0
                    opening := Walk\state_operand_slot_indent_text_to_int\opened(state cells + 1U indent text)
                if: opening != 0
                    return: opening
                state\array_serial := state\array_serial + 1U
                serial :size_t state\array_serial
                side :size_t 0U
                while: side < 2U
                    letter :@char "lm_pa"
                    if: side = 1U
                        letter := "lm_pb"
                    if: Walk\state_text_number_text_to_int\line(text indent letter serial " :@") != 0 || LowerOut\text_lmx_to_int\add(text word) != 0 || LowerOut\text_word_to_int\add(text " (cast: (@") != 0 || LowerOut\text_lmx_to_int\add(text word) != 0 || LowerOut\text_word_to_int\add(text ") ") != 0
                        return: 2
                    said :int Walk\state_operand_slot_text_to_int\written(state cells + side text)
                    if: said != 0
                        return: said
                    if: LowerOut\text_word_to_int\add(text "\\storage)\n") != 0
                        return: 2
                    side := side + 1U
                # the count: the written one, else the length the vector has; a length not written is compared as the program runs
                measured :int (cast: (int) (count = 0U && other = 0U))
                if: measured != 0
                    if: Walk\state_text_number_text_to_int\line(text indent "lm_mn" serial " :size_t ") != 0
                        return: 2
                    named :int Walk\state_operand_slot_text_to_int\written(state cells text)
                    if: named != 0
                        return: named
                    if: LowerOut\text_word_to_int\add(text "\\length\n") != 0
                        return: 2
                if: count = 0U || other = 0U
                    open_side :size_t 0U
                    if: count != 0U || measured != 0
                        open_side := 1U
                    checking :@KernelLmx Walk\state_text_text_text_to_ref_lmx\library(state "Arrays" "source_count_to_int_multiplied" "checked")
                    if: checking = 0
                        return: Walk\state_form_to_int\note(state "array_library_array" "An Array of a computed length as an operand needs an Array routine that this tree has not.")
                    if: LowerOut\text_count_to_int\spaces(text indent) != 0
                        return: 2
                    state\callee := checking
                    path :int Walk\state_slot_text_to_int\named_path(state 0 text)
                    state\callee := 0
                    if: path != 0 || LowerOut\text_char_to_int\put(text '(') != 0
                        return: 2
                    checked :int Walk\state_operand_slot_text_to_int\written(state cells + open_side text)
                    if: checked != 0
                        return: checked
                    if: LowerOut\text_word_to_int\add(text ", ") != 0
                        return: 2
                    if: measured != 0
                        if: Walk\state_text_number_text_to_int\line(text 0U "lm_mn" serial ")\n") != 0
                            return: 2
                    else:
                        if: LowerOut\text_number_to_int\write(text count + other) != 0 || LowerOut\text_word_to_int\add(text "U)\n") != 0
                            return: 2
                if: Walk\state_text_number_text_to_int\line(text indent "lm_v" serial " :") != 0 || LowerOut\text_lmx_to_int\add(text word) != 0 || LowerOut\text_word_to_int\add(text " 0\n") != 0
                    return: 2
                if: Walk\state_text_number_text_to_int\line(text indent "lm_mk" serial " :size_t 0U\n") != 0 || Walk\state_text_number_text_to_int\line(text indent "while: lm_mk" serial " < ") != 0
                    return: 2
                if: measured != 0
                    if: Walk\state_text_number_text_to_int\line(text 0U "lm_mn" serial "\n") != 0
                        return: 2
                else:
                    if: LowerOut\text_number_to_int\write(text count + other * (cast: (size_t) (count = 0U))) != 0 || LowerOut\text_word_to_int\add(text "U\n") != 0
                        return: 2
                if: Walk\state_text_number_text_to_int\line(text indent + 4U "lm_v" serial " := lm_v") != 0 || LowerOut\text_number_to_int\write(text serial) != 0 || Walk\state_text_number_text_to_int\line(text 0U " + lm_pa" serial "[lm_mk") != 0 || LowerOut\text_number_to_int\write(text serial) != 0 || Walk\state_text_number_text_to_int\line(text 0U "] * lm_pb" serial "[lm_mk") != 0 || LowerOut\text_number_to_int\write(text serial) != 0 || LowerOut\text_word_to_int\add(text "]\n") != 0
                    return: 2
                if: Walk\state_text_number_text_to_int\line(text indent + 4U "lm_mk" serial " := lm_mk") != 0 || LowerOut\text_number_to_int\write(text serial) != 0 || LowerOut\text_word_to_int\add(text " + 1U\n") != 0
                    return: 2
                state\operand_count := 0U
                return: Walk\state_slot_serial_to_int\hold(state slot serial)
        ---
'''

lay_in("walk.lm2", [
    # the TYPE of `v [*] w` of two vectors, asked before the sign's row: `[*]` has none
    ("""                row :@ExpressionSign Operations\\list_name_to_ref_sign\\row(state\\ops name)
                kind :int row\\kind
                if: kind = 0 || kind = Operations\\kinds\\step""", """                dot_element :@KernelLmx Walk\\state_dot_to_ref_lmx\\element(state slot)
                if: dot_element != 0
                    out\\sort := Operations\\sorts\\value
                    out\\type := dot_element
                    return: 0
                row :@ExpressionSign Operations\\list_name_to_ref_sign\\row(state\\ops name)
                kind :int row\\kind
                if: kind = 0 || kind = Operations\\kinds\\step"""),
    ("""        state_mapped_to_int:
""", GROUPS + """        state_mapped_to_int:
"""),
    # a dot is a number, no operation over whole Arrays; under a depth it keeps the mapped road and its refusals
    ("""                if: Walk\\state_mapped_depth_to_int\\written(state slot) >= 0
                    return: Walk\\state_mapped_to_int\\met(state Walk\\state_mapped_body_to_ref_ref\\bare(state slot))
""", """                if: Walk\\state_mapped_depth_to_int\\written(state slot) >= 0
                    under_depth :@@ Walk\\state_mapped_body_to_ref_ref\\bare(state slot)
                    if: Printer\\arena_name_word\\equals(arena Names\\arena_slot\\lookup(arena under_depth) "[*]") != 0
                        return: 1
                    return: Walk\\state_mapped_to_int\\met(state under_depth)
                if: Walk\\state_dot_to_ref_lmx\\element(state slot) != 0
                    return: 0
"""),
    # the road of a call with failures: the dot is written before the statement
    ("""            taken_out:
                arena :@KernelArena state\\arena
                field :int Printer\\arena_place\\field(arena slot)
                if: field != Printer\\field\\frame && field != Printer\\field\\group && field != Printer\\field\\square
                    return: 0
""", """            taken_out:
                arena :@KernelArena state\\arena
                field :int Printer\\arena_place\\field(arena slot)
                if: field != Printer\\field\\frame && field != Printer\\field\\group && field != Printer\\field\\square
                    return: 0
                dot_of :@KernelLmx Walk\\state_dot_to_ref_lmx\\element(state slot)
                if: dot_of != 0
                    if: unsure != 0
                        return: Walk\\state_form_to_int\\note(state "array_form" "A product of two vectors where the expression may leave it uncomputed is not written yet.")
                    return: Walk\\state_dot_indent_text_to_int\\lifted(state slot dot_of indent text)
"""),
    ("""            inside:
                arena :@KernelArena state\\arena
                field :int Printer\\arena_place\\field(arena slot)
                if: field != Printer\\field\\frame && field != Printer\\field\\group && field != Printer\\field\\square
                    return: 0
""", """            inside:
                arena :@KernelArena state\\arena
                field :int Printer\\arena_place\\field(arena slot)
                if: field != Printer\\field\\frame && field != Printer\\field\\group && field != Printer\\field\\square
                    return: 0
                # a dot is written before its statement as such a call is: a lazy side of `&&`, `||` or `?:` takes it into its own `if`
                if: Walk\\state_dot_to_ref_lmx\\element(state slot) != 0
                    return: 1
"""),
    # the writer of a node: a dot not yet taken out asks for the road above
    ("""                        return: 0
                    taken := taken + 1U
                arena :@KernelArena state\\arena
                field :int Printer\\arena_place\\field(arena slot)
                type_word :int""", """                        return: 0
                    taken := taken + 1U
                if: Walk\\state_dot_to_ref_lmx\\element(state slot) != 0
                    state\\fault_inner := 1
                    state\\form := 0
                    return: Walk\\state_form_to_int\\note(state "array_form" "A product of two vectors is not written in this place yet.")
                arena :@KernelArena state\\arena
                field :int Printer\\arena_place\\field(arena slot)
                type_word :int"""),
])

lay_in("interpreter.lm2", [
    # the Array that a field at the end of a path holds itself
    ("""            # `a@` where the name is a pointer to an Array: that Array; 0 otherwise
            pointed:
""", """            # the Array that a field at the end of a path holds itself (`S\\\\xs`, no pointer and no `@`); 0 for every other path
            held_field:
                arena :@KernelArena state\\arena
                if: Printer\\arena_place\\field(arena slot) != Printer\\field\\frame || Printer\\arena_name_word\\equals(arena Names\\arena_slot\\lookup(arena slot) "\\\\") = 0
                    return: 0
                whole :@KernelLmx (cast: (@KernelLmx) slot@)
                if: length(whole) < 2U
                    return: 0
                steps :@@ (cast: (@@) whole\\storage)
                at :size_t 0U
                while: at < length(whole)
                    if: Printer\\arena_place\\field(arena steps + at) != Printer\\field\\atom
                        return: 0
                    at := at + 1U
                if: Interpreter\\state_holder_to_int\\based(state whole) != Interpreter\\flows\\next
                    return: 0
                base :@KernelLmx (cast: (@KernelLmx) state\\target)
                name :@KernelLmx Names\\arena_slot\\lookup(arena steps + (length(whole) - 1U))
                cells :@@ (cast: (@@) base\\storage)
                found :@@ 0
                at := 0U
                while: at < length(base)
                    if: Names\\arena_slot\\lookup(arena cells + at) = name && Printer\\arena_place\\field(arena cells + at) = Printer\\field\\record
                        if: found != 0
                            return: 0
                        found := cells + at
                    at := at + 1U
                if: found = 0 || Interpreter\\state_type_to_ref_lmx\\behind(state Records\\value\\type_of((cast: (@byte) found@))) != 0
                    return: 0
                if: Interpreter\\state_type_to_ref_lmx\\element(state Records\\value\\type_of((cast: (@byte) found@))) = 0
                    return: 0
                return: (cast: (@byte) found@)
            # `a@` where the name is a pointer to an Array: that Array; 0 otherwise
            pointed:
"""),
    ("""                            object := Interpreter\\state_slot_to_ref_byte\\array_reached(state slot)
                if: object != 0
                    Interpreter\\state_value_object_to_int\\handed(state state\\answer object)
""", """                            object := Interpreter\\state_slot_to_ref_byte\\array_reached(state slot)
                if: object = 0
                    object := Interpreter\\state_slot_to_ref_byte\\held_field(state slot)
                if: object != 0
                    Interpreter\\state_value_object_to_int\\handed(state state\\answer object)
"""),
    ("""                if: cell_one = 0U || cell_one > 2U || cell_two = 0U || cell_two > 2U || (depth < 0 && cell_one = 1U && cell_two = 1U)
""", """                if: cell_one = 0U || cell_one > 2U || cell_two = 0U || cell_two > 2U
"""),
    ("""                narrow :@KernelLmx Arrays\\rank_to_ref_lmx\\axes(rank)
                if: narrow = 0
""", """                # two vectors without a depth give a number (ARRAY_EXPRESSIONS :183): it is summed into one cell of its own and read back
                alone :int (cast: (int) (depth < 0 && cell_one = 1U && cell_two = 1U))
                if: alone != 0
                    rank := 1U
                narrow :@KernelLmx Arrays\\rank_to_ref_lmx\\axes(rank)
                if: narrow = 0
"""),
    ("""                if: cell_two = 2U
                    slots[at] := Arrays\\extent_to_ref_byte\\known(columns)
                described :@KernelLmx""", """                if: cell_two = 2U
                    slots[at] := Arrays\\extent_to_ref_byte\\known(columns)
                if: alone != 0
                    slots[0] := Arrays\\extent_to_ref_byte\\known(1U)
                described :@KernelLmx"""),
])
# the answer of the product, within `multiplied` alone
ip = pathlib.Path(sys.argv[1]) / "interpreter.lm2"
text = open(ip, newline="").read()
crlf = "\r\n" in text
if crlf:
    text = text.replace("\r\n", "\n")
start = text.index("            multiplied:\n")
stop = text.index("\n        ---\n", start)
part = text[start:stop + 1]
old = """                answer\\magnitude := (cast: (ulonglong) (cast: (uintptr_t) made))
                return: Interpreter\\flows\\next
"""
assert part.count(old) == 1, part.count(old)
part = part.replace(old, """                answer\\magnitude := (cast: (ulonglong) (cast: (uintptr_t) made))
                if: alone != 0
                    return: Interpreter\\state_array_element_to_int\\loaded(state first made 0U state\\answer)
                return: Interpreter\\flows\\next
""")
text = text[:start] + part + text[stop + 1:]
open(ip, "w", newline="").write(text.replace("\n", "\r\n") if crlf else text)
print("laid: `v [*] w` of two vectors, a number, on both roads")
