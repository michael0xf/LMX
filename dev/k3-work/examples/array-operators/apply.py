#!/usr/bin/env python3
# OPERATORS OVER WHOLE ARRAYS, the fast case (fable_pc, ARRAY-OPERATORS-20261228, slices 1 and 3; opus, 28 December): machine TYPEs and written shapes. A declaration
# whose value is an elementwise sign over Arrays, or `[*]` of two Arrays, writes its loop straight into the fresh Array: no call for an element, no other storage.
# The shapes are compared where they are written; what is not covered is refused by words. Base: 230 (be5e0b91d). Usage: apply.py KERNELFOLDER
import pathlib, sys


def lay_in(name, pairs):
    p = pathlib.Path(sys.argv[1]) / name
    t = open(p, newline="").read()
    crlf = "\r\n" in t
    if crlf:
        t = t.replace("\r\n", "\n")
    for old, new in pairs:
        assert t.count(old) == 1, (name, old[:90], t.count(old))
        t = t.replace(old, new)
    if crlf:
        t = t.replace("\n", "\r\n")
    open(p, "w", newline="").write(t)


GROUPS = r'''        state_array_axis_to_size_t:
            state :@WalkState
            type :@KernelLmx
            axis :size_t
            return: size_t
            # the written extent of the axis of an Array TYPE, 0 where it is not written
            extent:
                arena :@KernelArena state\arena
                fields :@KernelTypeFields (cast: (@KernelTypeFields) type\storage)
                shape :@KernelLmx (cast: (@KernelLmx) (fields\axes)@)
                if: shape = 0 || axis >= length(shape)
                    return: 0U
                taken :@byte (cast: (@byte) Records\owner_index_to_ref\read(shape axis))
                if: taken = 0 || Records\value\type_of(taken) != Types\arena_to_ref_lmx\size(arena)
                    return: 0U
                return: (cast: (@size_t) taken)@
            # the count of the axes
            rank:
                fields :@KernelTypeFields (cast: (@KernelTypeFields) type\storage)
                shape :@KernelLmx (cast: (@KernelLmx) (fields\axes)@)
                if: shape = 0
                    return: 0U
                return: length(shape)
        ---
        state_mapped_to_int:
            state :@WalkState
            slot :@@
            return: int
            # 1 where the value at slot is an operation over whole Arrays: an elementwise sign or `[*]` with an Array operand, or such an operation itself
            met:
                arena :@KernelArena state\arena
                if: Walk\state_mapped_depth_to_int\written(state slot) >= 0
                    return: Walk\state_mapped_to_int\met(state Walk\state_mapped_body_to_ref_ref\bare(state slot))
                if: Printer\arena_place\field(arena slot) != Printer\field\frame
                    return: 0
                word :@KernelLmx Names\arena_slot\lookup(arena slot)
                holder :@KernelLmx (cast: (@KernelLmx) slot@)
                if: word = 0 || holder = 0 || Walk\lmx_text_to_int\among(word "+ - * / % = != < <= > >= [*]") = 0
                    return: 0
                if: length(holder) != 2U
                    return: 0
                cells :@@ (cast: (@@) holder\storage)
                if: Walk\state_array_of_to_ref_lmx\of(state cells) != 0 || Walk\state_array_of_to_ref_lmx\of(state cells + 1U) != 0
                    return: 1
                if: Walk\state_mapped_to_int\met(state cells) != 0 || Walk\state_mapped_to_int\met(state cells + 1U) != 0
                    return: 1
                return: 0
        ---
        state_mapped_depth_to_int:
            state :@WalkState
            slot :@@
            return: int
            # `.(n)op` is one Structure headed `.` of the depth group and the operation (LMX_grammar 3): the written number n, -1 where slot is no such node
            written:
                arena :@KernelArena state\arena
                # the node headed `.` is no frame of a call: its cell has a field of its own
                if: Printer\arena_place\field(arena slot) = Printer\field\atom || Printer\arena_place\field(arena slot) = Printer\field\literal || Printer\arena_name_word\equals(arena Names\arena_slot\lookup(arena slot) ".") = 0
                    return: -1
                holder :@KernelLmx (cast: (@KernelLmx) slot@)
                if: length(holder) != 2U
                    return: -1
                cells :@@ (cast: (@@) holder\storage)
                if: Printer\arena_place\field(arena cells + 1U) != Printer\field\frame
                    return: -1
                said :@@ cells
                while: Printer\arena_place\field(arena said) = Printer\field\group && length((cast: (@KernelLmx) said@)) = 1U
                    said := (cast: (@@) ((cast: (@KernelLmx) said@))\storage)
                number :@KernelLmx Names\arena_slot\lookup(arena said)
                if: number = 0 || length(number) != 1U
                    return: -1
                digit :char ((cast: (@char) number\storage))[0]
                if: digit < '0' || digit > '9'
                    return: -1
                return: (cast: (int) (digit - '0'))
        ---
        state_mapped_body_to_ref_ref:
            state :@WalkState
            slot :@@
            return: @@
            # the operation under a depth node, slot itself where it is no depth node
            bare:
                if: Walk\state_mapped_depth_to_int\written(state slot) < 0
                    return: slot
                holder :@KernelLmx (cast: (@KernelLmx) slot@)
                return: (cast: (@@) holder\storage) + 1U
        ---
        state_mapped_operand_to_ref_lmx:
            state :@WalkState
            slot :@@
            return: @KernelLmx
            # the element TYPE of the first Array operand of the operation at slot
            element:
                arena :@KernelArena state\arena
                slot := Walk\state_mapped_body_to_ref_ref\bare(state slot)
                own :@KernelLmx Walk\state_array_of_to_ref_lmx\of(state slot)
                if: own != 0
                    fields :@KernelTypeFields (cast: (@KernelTypeFields) own\storage)
                    return: (cast: (@KernelLmx) (fields\target)@)
                if: Walk\state_mapped_to_int\met(state slot) = 0
                    return: 0
                holder :@KernelLmx (cast: (@KernelLmx) slot@)
                cells :@@ (cast: (@@) holder\storage)
                first :@KernelLmx Walk\state_mapped_operand_to_ref_lmx\element(state cells)
                if: first != 0
                    return: first
                return: Walk\state_mapped_operand_to_ref_lmx\element(state cells + 1U)
        ---
        state_mapped_element_text_to_int:
            state :@WalkState
            slot :@@
            word :@KernelLmx
            index :@LowerText
            text :@LowerText
            return: int
            # one element of an elementwise value at the flat index: the element of each Array operand, a scalar operand as it is written, the sign between them
            written:
                arena :@KernelArena state\arena
                slot := Walk\state_mapped_body_to_ref_ref\bare(state slot)
                if: Walk\state_array_of_to_ref_lmx\of(state slot) != 0
                    if: LowerOut\text_word_to_int\add(text "((cast: (@") != 0 || LowerOut\text_lmx_to_int\add(text word) != 0 || LowerOut\text_word_to_int\add(text ") ") != 0
                        return: 2
                    said :int Walk\state_slot_text_to_int\node(state slot text)
                    if: said != 0
                        return: said
                    if: LowerOut\text_word_to_int\add(text "\\storage))[") != 0 || LowerOut\text_bytes_count_to_int\add(text index\bytes index\used) != 0 || LowerOut\text_char_to_int\put(text ']') != 0
                        return: 2
                    return: 0
                if: Walk\state_mapped_to_int\met(state slot) != 0
                    holder :@KernelLmx (cast: (@KernelLmx) slot@)
                    cells :@@ (cast: (@@) holder\storage)
                    if: LowerOut\text_char_to_int\put(text '(') != 0
                        return: 2
                    left :int Walk\state_mapped_element_text_to_int\written(state cells word index text)
                    if: left != 0
                        return: left
                    if: LowerOut\text_char_to_int\put(text ' ') != 0 || LowerOut\text_lmx_to_int\add(text Names\arena_slot\lookup(arena slot)) != 0 || LowerOut\text_char_to_int\put(text ' ') != 0
                        return: 2
                    right :int Walk\state_mapped_element_text_to_int\written(state cells + 1U word index text)
                    if: right != 0
                        return: right
                    return: LowerOut\text_char_to_int\put(text ')')
                return: Walk\state_slot_text_to_int\node(state slot text)
        ---
        state_mapped_checked_to_int:
            state :@WalkState
            slot :@@
            shape :@KernelLmx
            element :@KernelLmx
            return: int
            # every Array operand of an elementwise value has the written shape and the element TYPE of the receiving Array; refused by words where one does not
            checked:
                arena :@KernelArena state\arena
                said_depth :int Walk\state_mapped_depth_to_int\written(state slot)
                if: said_depth > 0 && (cast: (size_t) said_depth) != Walk\state_array_axis_to_size_t\rank(state shape 0U)
                    state\form := 0
                    return: Walk\state_form_to_int\note(state "array_form" "A depth that leaves cells of the Arrays whole is not written yet.")
                slot := Walk\state_mapped_body_to_ref_ref\bare(state slot)
                own :@KernelLmx Walk\state_array_of_to_ref_lmx\of(state slot)
                if: own != 0
                    rank :size_t Walk\state_array_axis_to_size_t\rank(state shape 0U)
                    if: Walk\state_array_axis_to_size_t\rank(state own 0U) != rank
                        state\form := 0
                        return: Walk\state_rule_to_int\refuse(state "the sizes of the axes of the traversal do not agree")
                    axis :size_t 0U
                    while: axis < rank
                        extent :size_t Walk\state_array_axis_to_size_t\extent(state own axis)
                        if: extent = 0U
                            return: Walk\state_form_to_int\note(state "array_form" "An operation over an Array of a computed length is not written yet.")
                        if: extent != Walk\state_array_axis_to_size_t\extent(state shape axis)
                            state\form := 0
                            return: Walk\state_rule_to_int\refuse(state "the sizes of the axes of the traversal do not agree")
                        axis := axis + 1U
                    fields :@KernelTypeFields (cast: (@KernelTypeFields) own\storage)
                    if: (cast: (@KernelLmx) (fields\target)@) != element
                        return: Walk\state_form_to_int\note(state "array_form" "An operation over Arrays of another element TYPE than the receiving Array is not written yet.")
                    return: 0
                if: Walk\state_mapped_to_int\met(state slot) != 0
                    if: Printer\arena_name_word\equals(arena Names\arena_slot\lookup(arena slot) "[*]") != 0
                        return: Walk\state_form_to_int\note(state "array_form" "`[*]` inside another operation is not written yet.")
                    holder :@KernelLmx (cast: (@KernelLmx) slot@)
                    cells :@@ (cast: (@@) holder\storage)
                    first :int Walk\state_mapped_checked_to_int\checked(state cells shape element)
                    if: first != 0
                        return: first
                    return: Walk\state_mapped_checked_to_int\checked(state cells + 1U shape element)
                return: 0
        ---
        state_mapped_text_to_int:
            state :@WalkState
            slot :@@
            name :@KernelLmx
            kind :@KernelLmx
            text :@LowerText
            indent :size_t
            dest :@@
            return: int
            # the value at slot, an operation over Arrays, written into the Array of TYPE kind: the fresh Array name, or the Array at dest of an assignment
            written:
                arena :@KernelArena state\arena
                fields :@KernelTypeFields (cast: (@KernelTypeFields) kind\storage)
                element :@KernelLmx (cast: (@KernelLmx) (fields\target)@)
                word :@KernelLmx Types\arena_type_to_ref_lmx\system_name(arena element)
                if: word = 0 || Walk\state_array_axis_to_size_t\rank(state kind 0U) = 0U
                    return: Walk\state_form_to_int\note(state "array_form" "An operation over Arrays of this element TYPE or shape is not written yet.")
                said_depth :int Walk\state_mapped_depth_to_int\written(state slot)
                if: said_depth >= 0
                    slot := Walk\state_mapped_body_to_ref_ref\bare(state slot)
                    if: Printer\arena_name_word\equals(arena Names\arena_slot\lookup(arena slot) "[*]") != 0
                        state\form := 0
                        return: Walk\state_form_to_int\note(state "array_form" "`[*]` with a depth is not written yet.")
                    if: said_depth != 0 && (cast: (size_t) said_depth) != Walk\state_array_axis_to_size_t\rank(state kind 0U)
                        state\form := 0
                        return: Walk\state_form_to_int\note(state "array_form" "A depth that leaves cells of the Arrays whole is not written yet.")
                if: Printer\arena_name_word\equals(arena Names\arena_slot\lookup(arena slot) "[*]") != 0
                    return: Walk\state_mapped_product_text_to_int\written(state slot name kind text indent dest)
                # a comparison gives a flag for the elements of the operands' own TYPE
                operand_element :@KernelLmx element
                if: Walk\lmx_text_to_int\among(Names\arena_slot\lookup(arena slot) "= != < <= > >=") != 0
                    operand_element := Walk\state_mapped_operand_to_ref_lmx\element(state slot)
                    if: word = 0 || Walk\lmx_text_to_int\among(word "bool") = 0
                        state\form := 0
                        return: Walk\state_form_to_int\note(state "array_form" "An Array of other elements than bool does not receive a comparison of Arrays.")
                    word := Types\arena_type_to_ref_lmx\system_name(arena operand_element)
                    if: word = 0
                        state\form := 0
                        return: Walk\state_form_to_int\note(state "array_form" "An operation over Arrays of this element TYPE or shape is not written yet.")
                checked :int Walk\state_mapped_checked_to_int\checked(state slot kind operand_element)
                if: checked != 0
                    return: checked
                count :size_t 1U
                axis :size_t 0U
                while: axis < Walk\state_array_axis_to_size_t\rank(state kind 0U)
                    count := count * Walk\state_array_axis_to_size_t\extent(state kind axis)
                    axis := axis + 1U
                if: count = 0U
                    return: Walk\state_form_to_int\note(state "array_form" "An operation over an Array of a computed length is not written yet.")
                state\array_serial := state\array_serial + 1U
                serial :size_t state\array_serial
                index :@LowerText LowerOut\to_ref_text\new()
                if: index = 0 || LowerOut\text_word_to_int\add(index "lm_mi") != 0 || LowerOut\text_number_to_int\write(index serial) != 0
                    return: 2
                if: Walk\state_text_number_text_to_int\line(text indent "lm_mi" serial " :size_t 0U\n") != 0 || LowerOut\text_count_to_int\spaces(text indent) != 0 || LowerOut\text_word_to_int\add(text "while: lm_mi") != 0 || LowerOut\text_number_to_int\write(text serial) != 0 || LowerOut\text_word_to_int\add(text " < ") != 0 || LowerOut\text_number_to_int\write(text count) != 0 || LowerOut\text_word_to_int\add(text "U\n") != 0
                    return: 2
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
                said :int Walk\state_mapped_element_text_to_int\written(state slot word index text)
                LowerOut\text_to_int\release(index)
                if: said != 0
                    return: said
                if: LowerOut\text_char_to_int\put(text '\n') != 0 || Walk\state_text_number_text_to_int\line(text indent + 4U "lm_mi" serial " := lm_mi") != 0 || LowerOut\text_number_to_int\write(text serial) != 0 || LowerOut\text_word_to_int\add(text " + 1U\n") != 0
                    return: 2
                return: 0
        ---
'''
GROUPS += r'''        state_mapped_assign_to_int:
            state :@WalkState
            slot :@@
            indent :size_t
            text :@LowerText
            return: int
            # `a := <operation over Arrays>` for a local Array of written shape: elementwise in place (each element of a depends on the same element alone), `[*]` through
            # a temporary; -1 where the value is no such operation
            # slot is the statement's cells: the place, then the value
            assigned:
                arena :@KernelArena state\arena
                if: Walk\state_mapped_to_int\met(state slot + 1U) = 0
                    return: -1
                kind :@KernelLmx Walk\state_array_of_to_ref_lmx\of(state slot)
                if: kind = 0 || Printer\arena_place\field(arena slot) != Printer\field\atom
                    state\form := 0
                    return: Walk\state_form_to_int\note(state "array_form" "An operation over Arrays assigned to what is no local Array is not written yet.")
                return: Walk\state_mapped_text_to_int\written(state slot + 1U 0 kind text indent slot)
        ---
        state_text_number_text_to_int:
            text :@LowerText
            at :size_t
            head :@char
            number :size_t
            rest :@char
            return: int
            # a line that starts with a name of a serial: indent, name, serial, rest
            line:
                if: LowerOut\text_count_to_int\spaces(text at) != 0 || LowerOut\text_word_to_int\add(text head) != 0 || LowerOut\text_number_to_int\write(text number) != 0 || LowerOut\text_word_to_int\add(text rest) != 0
                    return: 2
                return: 0
        ---
        state_mapped_product_text_to_int:
            state :@WalkState
            slot :@@
            name :@KernelLmx
            kind :@KernelLmx
            text :@LowerText
            indent :size_t
            dest :@@
            return: int
            # `a [*] b` of two Arrays of a machine element TYPE with written shapes, into the fresh Array name: the sum of the products along the last axis of a and the
            # first of b (ARRAY_EXPRESSIONS 4.2: a vector counts as a row on the left and a column on the right, and only the lent axes are removed)
            written:
                arena :@KernelArena state\arena
                holder :@KernelLmx (cast: (@KernelLmx) slot@)
                cells :@@ (cast: (@@) holder\storage)
                left :@KernelLmx Walk\state_array_of_to_ref_lmx\of(state cells)
                right :@KernelLmx Walk\state_array_of_to_ref_lmx\of(state cells + 1U)
                if: left = 0 || right = 0
                    return: Walk\state_form_to_int\note(state "array_form" "`[*]` of an operand that is no Array is not written yet.")
                kind_fields :@KernelTypeFields (cast: (@KernelTypeFields) kind\storage)
                element :@KernelLmx (cast: (@KernelLmx) (kind_fields\target)@)
                word :@KernelLmx Types\arena_type_to_ref_lmx\system_name(arena element)
                left_fields :@KernelTypeFields (cast: (@KernelTypeFields) left\storage)
                right_fields :@KernelTypeFields (cast: (@KernelTypeFields) right\storage)
                if: word = 0 || (cast: (@KernelLmx) (left_fields\target)@) != element || (cast: (@KernelLmx) (right_fields\target)@) != element
                    return: Walk\state_form_to_int\note(state "array_form" "`[*]` of Arrays of another element TYPE than the receiving Array is not written yet.")
                left_rank :size_t Walk\state_array_axis_to_size_t\rank(state left 0U)
                right_rank :size_t Walk\state_array_axis_to_size_t\rank(state right 0U)
                if: left_rank = 0U || left_rank > 2U || right_rank = 0U || right_rank > 2U || (left_rank = 1U && right_rank = 1U)
                    return: Walk\state_form_to_int\note(state "array_form" "`[*]` of these ranks is not written yet.")
                rows :size_t 1U
                if: left_rank = 2U
                    rows := Walk\state_array_axis_to_size_t\extent(state left 0U)
                inner :size_t Walk\state_array_axis_to_size_t\extent(state left left_rank - 1U)
                other :size_t Walk\state_array_axis_to_size_t\extent(state right 0U)
                columns :size_t 1U
                if: right_rank = 2U
                    columns := Walk\state_array_axis_to_size_t\extent(state right 1U)
                if: rows = 0U || inner = 0U || other = 0U || columns = 0U
                    return: Walk\state_form_to_int\note(state "array_form" "An operation over an Array of a computed length is not written yet.")
                if: inner != other
                    state\form := 0
                    return: Walk\state_rule_to_int\refuse(state "the sizes of the axes of the matrix product do not agree")
                wanted :size_t 0U
                if: left_rank = 2U
                    wanted := wanted + 1U
                if: right_rank = 2U
                    wanted := wanted + 1U
                if: Walk\state_array_axis_to_size_t\rank(state kind 0U) != wanted || (left_rank = 2U && Walk\state_array_axis_to_size_t\extent(state kind 0U) != rows) || (right_rank = 2U && Walk\state_array_axis_to_size_t\extent(state kind wanted - 1U) != columns)
                    return: Walk\state_rule_to_int\refuse(state "the Array does not take that shape: its written extents and the source's differ")
                state\array_serial := state\array_serial + 1U
                serial :size_t state\array_serial
                operand :size_t 0U
                while: operand < 2U
                    letter :@char "lm_pa"
                    if: operand = 1U
                        letter := "lm_pb"
                    if: Walk\state_text_number_text_to_int\line(text indent letter serial " :@") != 0 || LowerOut\text_lmx_to_int\add(text word) != 0 || LowerOut\text_word_to_int\add(text " (cast: (@") != 0 || LowerOut\text_lmx_to_int\add(text word) != 0 || LowerOut\text_word_to_int\add(text ") ") != 0
                        return: 2
                    said :int Walk\state_slot_text_to_int\node(state cells + operand text)
                    if: said != 0
                        return: said
                    if: LowerOut\text_word_to_int\add(text "\\storage)\n") != 0
                        return: 2
                    operand := operand + 1U
                # an assignment takes a temporary: the value is completed before the first write
                if: dest != 0
                    if: Walk\state_text_number_text_to_int\line(text indent "lm_pt" serial " :[") != 0 || LowerOut\text_number_to_int\write(text rows * columns) != 0 || LowerOut\text_char_to_int\put(text ']') != 0 || LowerOut\text_lmx_to_int\add(text word) != 0 || LowerOut\text_char_to_int\put(text '\n') != 0
                        return: 2
                if: Walk\state_text_number_text_to_int\line(text indent "lm_pd" serial " :@") != 0 || LowerOut\text_lmx_to_int\add(text word) != 0 || LowerOut\text_word_to_int\add(text " (cast: (@") != 0 || LowerOut\text_lmx_to_int\add(text word) != 0 || LowerOut\text_word_to_int\add(text ") ") != 0
                    return: 2
                if: dest != 0
                    if: Walk\state_text_number_text_to_int\line(text 0U "lm_pt" serial ")\n") != 0
                        return: 2
                else:
                    if: LowerOut\text_name_to_int\add(text name) != 0 || LowerOut\text_word_to_int\add(text "\\storage)\n") != 0
                        return: 2
                if: Walk\state_text_number_text_to_int\line(text indent "lm_mi" serial " :size_t 0U\n") != 0 || Walk\state_text_number_text_to_int\line(text indent "while: lm_mi" serial " < ") != 0 || LowerOut\text_number_to_int\write(text rows) != 0 || LowerOut\text_word_to_int\add(text "U\n") != 0
                    return: 2
                if: Walk\state_text_number_text_to_int\line(text indent + 4U "lm_mj" serial " :size_t 0U\n") != 0 || Walk\state_text_number_text_to_int\line(text indent + 4U "while: lm_mj" serial " < ") != 0 || LowerOut\text_number_to_int\write(text columns) != 0 || LowerOut\text_word_to_int\add(text "U\n") != 0
                    return: 2
                if: Walk\state_text_number_text_to_int\line(text indent + 8U "lm_ms" serial " :") != 0 || LowerOut\text_lmx_to_int\add(text word) != 0 || LowerOut\text_word_to_int\add(text " 0\n") != 0
                    return: 2
                if: Walk\state_text_number_text_to_int\line(text indent + 8U "lm_mk" serial " :size_t 0U\n") != 0 || Walk\state_text_number_text_to_int\line(text indent + 8U "while: lm_mk" serial " < ") != 0 || LowerOut\text_number_to_int\write(text inner) != 0 || LowerOut\text_word_to_int\add(text "U\n") != 0
                    return: 2
                # lm_ms := lm_ms + lm_pa[lm_mi * inner + lm_mk] * lm_pb[lm_mk * columns + lm_mj]
                if: Walk\state_text_number_text_to_int\line(text indent + 12U "lm_ms" serial " := lm_ms") != 0 || LowerOut\text_number_to_int\write(text serial) != 0 || Walk\state_text_number_text_to_int\line(text 0U " + lm_pa" serial "[lm_mi") != 0 || LowerOut\text_number_to_int\write(text serial) != 0 || LowerOut\text_word_to_int\add(text " * ") != 0 || LowerOut\text_number_to_int\write(text inner) != 0 || Walk\state_text_number_text_to_int\line(text 0U "U + lm_mk" serial "] * lm_pb") != 0 || LowerOut\text_number_to_int\write(text serial) != 0 || Walk\state_text_number_text_to_int\line(text 0U "[lm_mk" serial " * ") != 0 || LowerOut\text_number_to_int\write(text columns) != 0 || Walk\state_text_number_text_to_int\line(text 0U "U + lm_mj" serial "]\n") != 0
                    return: 2
                if: Walk\state_text_number_text_to_int\line(text indent + 12U "lm_mk" serial " := lm_mk") != 0 || LowerOut\text_number_to_int\write(text serial) != 0 || LowerOut\text_word_to_int\add(text " + 1U\n") != 0
                    return: 2
                if: Walk\state_text_number_text_to_int\line(text indent + 8U "lm_pd" serial "[lm_mi") != 0 || LowerOut\text_number_to_int\write(text serial) != 0 || LowerOut\text_word_to_int\add(text " * ") != 0 || LowerOut\text_number_to_int\write(text columns) != 0 || Walk\state_text_number_text_to_int\line(text 0U "U + lm_mj" serial "] := lm_ms") != 0 || LowerOut\text_number_to_int\write(text serial) != 0 || LowerOut\text_char_to_int\put(text '\n') != 0
                    return: 2
                if: Walk\state_text_number_text_to_int\line(text indent + 8U "lm_mj" serial " := lm_mj") != 0 || LowerOut\text_number_to_int\write(text serial) != 0 || LowerOut\text_word_to_int\add(text " + 1U\n") != 0
                    return: 2
                if: Walk\state_text_number_text_to_int\line(text indent + 4U "lm_mi" serial " := lm_mi") != 0 || LowerOut\text_number_to_int\write(text serial) != 0 || LowerOut\text_word_to_int\add(text " + 1U\n") != 0
                    return: 2
                if: dest != 0
                    if: Walk\state_text_number_text_to_int\line(text indent "lm_mc" serial " :size_t 0U\n") != 0 || Walk\state_text_number_text_to_int\line(text indent "while: lm_mc" serial " < ") != 0 || LowerOut\text_number_to_int\write(text rows * columns) != 0 || LowerOut\text_word_to_int\add(text "U\n") != 0
                        return: 2
                    if: LowerOut\text_count_to_int\spaces(text indent + 4U) != 0 || LowerOut\text_word_to_int\add(text "((cast: (@") != 0 || LowerOut\text_lmx_to_int\add(text word) != 0 || LowerOut\text_word_to_int\add(text ") ") != 0
                        return: 2
                    said_target :int Walk\state_slot_text_to_int\node(state dest text)
                    if: said_target != 0
                        return: said_target
                    if: Walk\state_text_number_text_to_int\line(text 0U "\\storage))[lm_mc" serial "] := lm_pd") != 0 || LowerOut\text_number_to_int\write(text serial) != 0 || Walk\state_text_number_text_to_int\line(text 0U "[lm_mc" serial "]\n") != 0
                        return: 2
                    if: Walk\state_text_number_text_to_int\line(text indent + 4U "lm_mc" serial " := lm_mc") != 0 || LowerOut\text_number_to_int\write(text serial) != 0 || LowerOut\text_word_to_int\add(text " + 1U\n") != 0
                        return: 2
                return: 0
        ---
'''

lay_in("walk.lm2", [
    ("        state_array_of_to_ref_lmx:\n", GROUPS + "        state_array_of_to_ref_lmx:\n"),
    ("""                source_cell :@@ 0
                if: sliced != 0
                    source_cell := slice_square
""", """                source_cell :@@ 0
                # 1 where the value is an operation over whole Arrays, written as its loop into the fresh Array
                mapped :int 0
                if: sliced != 0
                    source_cell := slice_square
"""),
    ("""                    if: given_parts = 3U && given_last != 0 && (Printer\\arena_place\\field(arena given_last) = Printer\\field\\atom || Printer\\arena_place\\field(arena given_last) = Printer\\field\\frame)
""", """                    if: given_parts = 3U && given_last != 0 && Walk\\state_mapped_to_int\\met(state given_last) != 0
                        mapped := 1
                        source_cell := given_last
                    if: mapped = 0 && given_parts = 3U && given_last != 0 && (Printer\\arena_place\\field(arena given_last) = Printer\\field\\atom || Printer\\arena_place\\field(arena given_last) = Printer\\field\\frame)
"""),
    ("""                if: Walk\\lmx_text_to_int\\among(word ":=") != 0 && length(body) = 2U
                    element_copy :int Walk\\state_element_text_to_int\\copied(state inner indent text)
""", """                if: Walk\\lmx_text_to_int\\among(word ":=") != 0 && length(body) = 2U
                    mapped_assigned :int Walk\\state_mapped_assign_to_int\\assigned(state inner indent text)
                    if: mapped_assigned != -1
                        return: mapped_assigned
                    element_copy :int Walk\\state_element_text_to_int\\copied(state inner indent text)
"""),
    ("""                if: sliced = 0 && source_cell != 0
                    elements_call""", """                if: mapped != 0
                    mapped_said :int Walk\\state_mapped_text_to_int\\written(state source_cell name kind text indent 0)
                    if: mapped_said != 0
                        LowerOut\\text_to_int\\release(element_text)
                        return: mapped_said
                if: sliced = 0 && source_cell != 0 && mapped = 0
                    elements_call"""),
])

GROUPS_I = r'''        state_holder_depth_to_int:
            state :@InterpreterState
            slot :@@
            return: int
            # `.(n)op` is one Structure headed `.` of the depth group and the operation: the written number n, -1 where slot is no such node
            written:
                arena :@KernelArena state\arena
                holder :@KernelLmx (cast: (@KernelLmx) slot@)
                if: length(holder) != 2U
                    return: -1
                cells :@@ (cast: (@@) holder\storage)
                if: Printer\arena_place\field(arena cells + 1U) != Printer\field\frame
                    return: -1
                # the depth is an expression (grammar 3): in the graph of a running program the written number is no text any more, so it is computed as any value
                flow :int Interpreter\state_slot_to_int\computed(state cells)
                if: flow != Interpreter\flows\next
                    return: -1
                answer :@StaticValue state\answer
                if: answer\floating != 0 || answer\negative != 0 || answer\magnitude > 9ULL
                    return: -1
                return: (cast: (int) answer\magnitude)
        ---
        state_array_operand_to_int:
            state :@InterpreterState
            slot :@@
            code :int
            return: int
            # an operand of a sign over Arrays: the name of an Array gives the Array itself, not the address a sign over scalars would take
            evaluated:
                object :@byte Interpreter\state_slot_to_ref_byte\arrayed(state slot)
                if: object != 0
                    Interpreter\state_value_object_to_int\handed(state state\answer object)
                    return: Interpreter\flows\next
                return: Interpreter\state_slot_code_to_int\operand(state slot code)
        ---
        state_array_value_to_ref_lmx:
            state :@InterpreterState
            value :@StaticValue
            return: @KernelLmx
            # the element TYPE of a value that is an Array, 0 for every other value
            element:
                if: value\type = 0
                    return: 0
                return: Interpreter\state_type_to_ref_lmx\element(state value\type)
        ---
        state_array_axis_to_size_t:
            state :@InterpreterState
            type :@KernelLmx
            axis :size_t
            return: size_t
            rank:
                shape :@KernelLmx Interpreter\state_type_to_ref_lmx\shape(state type)
                if: shape = 0
                    return: 0U
                return: length(shape)
            extent:
                arena :@KernelArena state\arena
                axes :@KernelLmx Interpreter\state_type_to_ref_lmx\shape(state type)
                cell :@byte (cast: (@byte) Records\owner_index_to_ref\read(axes axis))
                if: cell = 0 || Records\value\type_of(cell) != Types\arena_to_ref_lmx\size(arena)
                    return: 0U
                return: (cast: (@size_t) cell)@
        ---
        state_array_element_to_int:
            state :@InterpreterState
            element :@KernelLmx
            object :@KernelLmx
            index :size_t
            value :@StaticValue
            return: int
            loaded:
                base :@byte (cast: (@byte) object\storage)
                return: Interpreter\state_type_record_value_to_int\loaded(state element base + index * Types\item\bytes(element) value)
            stored:
                base :@byte (cast: (@byte) object\storage)
                return: Interpreter\state_type_record_value_to_int\stored(state element base + index * Types\item\bytes(element) value)
        ---
        state_array_sign_left_right_to_int:
            state :@InterpreterState
            name :@KernelLmx
            sign :@ExpressionSign
            @StaticValue: left right
            depth :int
            return: int
            # an operation of a sign over Arrays, the same rule as the translator's: a Map over the elements, a scalar operand into every one; `[*]` the product
            # of matrices and vectors. The value is a fresh Array
            applied:
                arena :@KernelArena state\arena
                first :@KernelLmx Interpreter\state_array_value_to_ref_lmx\element(state left)
                second :@KernelLmx 0
                if: right != 0
                    second := Interpreter\state_array_value_to_ref_lmx\element(state right)
                if: first != 0 && second != 0 && first != second
                    return: Interpreter\state_rule_to_int\refuse(state "an Array of other elements is not interpreted yet")
                element :@KernelLmx first
                if: element = 0
                    element := second
                if: Types\arena_type_to_ref_lmx\system_name(arena element) = 0
                    return: Interpreter\state_rule_to_int\refuse(state "an operation over Arrays of this element TYPE is not interpreted yet")
                if: Printer\arena_name_word\equals(arena name "[*]") != 0
                    if: depth >= 0
                        return: Interpreter\state_rule_to_int\refuse(state "`[*]` with a depth is not interpreted yet")
                    return: multiplied()
                if: right = 0 || Operations\list_name_to_ref_sign\row(state\list name) = 0
                    return: Interpreter\state_rule_to_int\refuse(state "an operation of this sign is not interpreted yet")
                one :@KernelLmx 0
                two :@KernelLmx 0
                shaped :@KernelLmx left\type
                if: first != 0
                    one := (cast: (@KernelLmx) (cast: (uintptr_t) left\magnitude))
                else:
                    shaped := right\type
                if: second != 0
                    two := (cast: (@KernelLmx) (cast: (uintptr_t) right\magnitude))
                rank :size_t Interpreter\state_array_axis_to_size_t\rank(state shaped 0U)
                if: depth > 0 && (cast: (size_t) depth) != rank
                    return: Interpreter\state_rule_to_int\refuse(state "a depth that leaves cells of the Arrays whole is not interpreted yet")
                if: first != 0 && second != 0
                    differ :int 0
                    if: Interpreter\state_array_axis_to_size_t\rank(state right\type 0U) != rank || length(one) != length(two)
                        differ := 1
                    axis :size_t 0U
                    while: differ = 0 && axis < rank
                        if: Interpreter\state_array_axis_to_size_t\extent(state left\type axis) != Interpreter\state_array_axis_to_size_t\extent(state right\type axis)
                            differ := 1
                        axis := axis + 1U
                    if: differ != 0
                        return: Interpreter\state_rule_to_int\refuse(state "the sizes of the axes of the traversal do not agree")
                source :@KernelLmx one
                if: source = 0
                    source := two
                flags :@KernelLmx element
                if: Printer\arena_name_word\equals(arena name "=") != 0 || Printer\arena_name_word\equals(arena name "!=") != 0 || Printer\arena_name_word\equals(arena name "<") != 0 || Printer\arena_name_word\equals(arena name "<=") != 0 || Printer\arena_name_word\equals(arena name ">") != 0 || Printer\arena_name_word\equals(arena name ">=") != 0
                    flags := Literal\arena_spelled\system(arena "bool")
                described :@KernelLmx Types\arena_element_axes\intern(arena flags Interpreter\state_type_to_ref_lmx\shape(state shaped))
                if: described = 0
                    return: Interpreter\flows\memory
                made :@KernelLmx Arrays\arena_description_parent_count_source\create(arena described 0 length(source) 0)
                if: made = 0
                    return: Interpreter\flows\memory
                kept :@StaticValue (cast: (@StaticValue) Memory\count_size\allocate(3U sizeof(StaticValue)))
                if: kept = 0
                    return: Interpreter\flows\memory
                flow :int Interpreter\flows\next
                i :size_t 0U
                while: flow = Interpreter\flows\next && i < length(made)
                    if: first != 0
                        flow := Interpreter\state_array_element_to_int\loaded(state element one i kept)
                    else:
                        Memory\destination_source_count\copy((cast: (@byte) kept) (cast: (@byte) left) sizeof(StaticValue))
                    if: flow = Interpreter\flows\next
                        if: second != 0
                            flow := Interpreter\state_array_element_to_int\loaded(state element two i kept + 1U)
                        else:
                            Memory\destination_source_count\copy((cast: (@byte) (kept + 1U)) (cast: (@byte) right) sizeof(StaticValue))
                    if: flow = Interpreter\flows\next
                        flow := Interpreter\state_sign_left_right_result_to_int\applied(state sign kept kept + 1U kept + 2U)
                    if: flow = Interpreter\flows\next
                        flow := Interpreter\state_array_element_to_int\stored(state flags made i kept + 2U)
                    i := i + 1U
                Memory\address\free(kept)
                if: flow != Interpreter\flows\next
                    return: flow
                answer :@StaticValue state\answer
                answer\state := Static\states\known
                answer\negative := 0
                answer\floating := 0
                answer\exponent := 0
                answer\type := Records\value\type_of((cast: (@byte) made))
                answer\magnitude := (cast: (ulonglong) (cast: (uintptr_t) made))
                return: Interpreter\flows\next
            multiplied:
                arena :@KernelArena state\arena
                first :@KernelLmx Interpreter\state_array_value_to_ref_lmx\element(state left)
                second :@KernelLmx 0
                if: right != 0
                    second := Interpreter\state_array_value_to_ref_lmx\element(state right)
                if: first = 0 || second = 0
                    return: Interpreter\state_rule_to_int\refuse(state "`[*]` takes two Arrays")
                rank_one :size_t Interpreter\state_array_axis_to_size_t\rank(state left\type 0U)
                rank_two :size_t Interpreter\state_array_axis_to_size_t\rank(state right\type 0U)
                if: rank_one = 0U || rank_one > 2U || rank_two = 0U || rank_two > 2U || (rank_one = 1U && rank_two = 1U)
                    return: Interpreter\state_rule_to_int\refuse(state "`[*]` of these ranks is not interpreted yet")
                rows :size_t 1U
                inner :size_t Interpreter\state_array_axis_to_size_t\extent(state left\type 0U)
                if: rank_one = 2U
                    rows := inner
                    inner := Interpreter\state_array_axis_to_size_t\extent(state left\type 1U)
                columns :size_t 1U
                if: rank_two = 2U
                    columns := Interpreter\state_array_axis_to_size_t\extent(state right\type 1U)
                if: inner != Interpreter\state_array_axis_to_size_t\extent(state right\type 0U)
                    return: Interpreter\state_rule_to_int\refuse(state "the sizes of the axes of the matrix product do not agree")
                rank :size_t 0U
                if: rank_one = 2U
                    rank := rank + 1U
                if: rank_two = 2U
                    rank := rank + 1U
                narrow :@KernelLmx Arrays\rank_to_ref_lmx\axes(rank)
                if: narrow = 0
                    return: Interpreter\flows\memory
                slots :@@ (cast: (@@) narrow\storage)
                at :size_t 0U
                if: rank_one = 2U
                    slots[at] := Arrays\extent_to_ref_byte\known(rows)
                    at := at + 1U
                if: rank_two = 2U
                    slots[at] := Arrays\extent_to_ref_byte\known(columns)
                described :@KernelLmx Types\arena_element_axes\intern(arena first narrow)
                if: described = 0
                    return: Interpreter\flows\memory
                made :@KernelLmx Arrays\arena_description_parent_count_source\create(arena described 0 rows * columns 0)
                if: made = 0
                    return: Interpreter\flows\memory
                star :@KernelLmx Names\arena_bytes_count\intern(arena "*" 1U)
                plus :@KernelLmx Names\arena_bytes_count\intern(arena "+" 1U)
                if: star = 0 || plus = 0
                    return: Interpreter\flows\memory
                times :@ExpressionSign Operations\list_name_to_ref_sign\row(state\list star)
                add :@ExpressionSign Operations\list_name_to_ref_sign\row(state\list plus)
                one :@KernelLmx (cast: (@KernelLmx) (cast: (uintptr_t) left\magnitude))
                two :@KernelLmx (cast: (@KernelLmx) (cast: (uintptr_t) right\magnitude))
                kept :@StaticValue (cast: (@StaticValue) Memory\count_size\allocate(5U sizeof(StaticValue)))
                if: kept = 0
                    return: Interpreter\flows\memory
                flow :int Interpreter\flows\next
                i :size_t 0U
                while: flow = Interpreter\flows\next && i < rows
                    j :size_t 0U
                    while: flow = Interpreter\flows\next && j < columns
                        # the sum starts as the number 0
                        sum :@StaticValue kept + 3U
                        sum\state := Static\states\known
                        sum\negative := 0
                        sum\floating := 0
                        sum\exponent := 0
                        sum\type := 0
                        sum\magnitude := 0ULL
                        step :size_t 0U
                        while: flow = Interpreter\flows\next && step < inner
                            flow := Interpreter\state_array_element_to_int\loaded(state first one i * inner + step kept)
                            if: flow = Interpreter\flows\next
                                flow := Interpreter\state_array_element_to_int\loaded(state first two step * columns + j kept + 1U)
                            if: flow = Interpreter\flows\next
                                flow := Interpreter\state_sign_left_right_result_to_int\applied(state times kept kept + 1U kept + 2U)
                            if: flow = Interpreter\flows\next
                                Memory\destination_source_count\copy((cast: (@byte) (kept + 4U)) (cast: (@byte) (kept + 3U)) sizeof(StaticValue))
                                flow := Interpreter\state_sign_left_right_result_to_int\applied(state add kept + 4U kept + 2U kept + 3U)
                            step := step + 1U
                        if: flow = Interpreter\flows\next
                            flow := Interpreter\state_array_element_to_int\stored(state first made i * columns + j kept + 3U)
                        j := j + 1U
                    i := i + 1U
                Memory\address\free(kept)
                if: flow != Interpreter\flows\next
                    return: flow
                answer :@StaticValue state\answer
                answer\state := Static\states\known
                answer\negative := 0
                answer\floating := 0
                answer\exponent := 0
                answer\type := Records\value\type_of((cast: (@byte) made))
                answer\magnitude := (cast: (ulonglong) (cast: (uintptr_t) made))
                return: Interpreter\flows\next
        ---
'''

lay_in("interpreter.lm2", [
    ("        state_cells_at_to_int_links:\n", GROUPS_I + "        state_cells_at_to_int_links:\n"),
    ("""                code :int Static\\arena_name_to_int\\operator(arena name)
                if: code = Static\\operators\\none || length(holder) > 2U
""", """                code :int Static\\arena_name_to_int\\operator(arena name)
                if: (code = Static\\operators\\none && Printer\\arena_name_word\\equals(arena name "[*]") = 0) || length(holder) > 2U
"""),
    ("""                        if: length(holder) = 2U
                            flow := Interpreter\\state_slot_code_to_int\\operand(state cells + 1U code)
""", """                        if: length(holder) = 2U
                            if: code = Static\\operators\\logical_and || code = Static\\operators\\logical_or
                                flow := Interpreter\\state_slot_code_to_int\\operand(state cells + 1U code)
                            else:
                                flow := Interpreter\\state_array_operand_to_int\\evaluated(state cells + 1U code)
"""),
    ("""                flow :int Interpreter\\state_slot_code_to_int\\operand(state cells code)
""", """                flow :int Interpreter\\flows\\next
                if: code = Static\\operators\\logical_and || code = Static\\operators\\logical_or
                    flow := Interpreter\\state_slot_code_to_int\\operand(state cells code)
                else:
                    flow := Interpreter\\state_array_operand_to_int\\evaluated(state cells code)
"""),
    ("""                name :@KernelLmx Names\\arena_address\\lookup(arena (cast: (@) holder))
                if: Printer\\arena_name_word\\equals(arena name "\\\\") != 0
                    return: called_for_value()
""", """                name :@KernelLmx Names\\arena_address\\lookup(arena (cast: (@) holder))
                # `.(n)op`: the sign under the depth node, over the whole Arrays or those axes
                depth :int -1
                if: Printer\\arena_name_word\\equals(arena name ".") != 0
                    depth := Interpreter\\state_holder_depth_to_int\\written(state slot)
                    if: depth >= 0
                        slot := cells + 1U
                        holder := (cast: (@KernelLmx) slot@)
                        cells := (cast: (@@) holder\\storage)
                        name := Names\\arena_address\\lookup(arena (cast: (@) holder))
                if: Printer\\arena_name_word\\equals(arena name "\\\\") != 0
                    return: called_for_value()
"""),
    ("""                            if: length(holder) = 2U
                                other := state\\values + at + 1U
                            points :int Interpreter\\state_type_to_int\\pointered(state (state\\values + at)\\type)
""", """                            if: length(holder) = 2U
                                other := state\\values + at + 1U
                            arrays :int (cast: (int) (Interpreter\\state_array_value_to_ref_lmx\\element(state state\\values + at) != 0))
                            if: other != 0
                                arrays := (cast: (int) (arrays != 0 || Interpreter\\state_array_value_to_ref_lmx\\element(state other) != 0))
                            if: arrays != 0
                                flow := Interpreter\\state_array_sign_left_right_to_int\\applied(state name sign state\\values + at other depth)
                                state\\top := at
                                return: flow
                            if: depth >= 0 || code = Static\\operators\\none
                                state\\top := at
                                return: Interpreter\\state_rule_to_int\\refuse(state "an operation of this sign is not interpreted yet")
                            points :int Interpreter\\state_type_to_int\\pointered(state (state\\values + at)\\type)
"""),
])
