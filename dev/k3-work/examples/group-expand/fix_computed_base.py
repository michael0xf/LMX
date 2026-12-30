#!/usr/bin/env python3
# THE BASE OF A PLACE IN A GROUP ASSIGNMENT IS COMPUTED ONCE (opus, 29 December, for 234; html #group-assign: the places are resolved, then the values got and
# kept): `xs[next()] := A`, `(xs[next()] xs[next()]) := (...)`. An index that computes is computed before the values, in the order written: the translator keeps
# it in a local that every member path of the element then writes (the held cell), the interpreter puts the value it gave, as a literal, in its place.
# Over 233J (base233). Usage: fix_computed_base.py KERNELFOLDER
import pathlib, sys


def read(name):
    p = pathlib.Path(sys.argv[1]) / name
    t = open(p, newline="").read()
    crlf = "\r\n" in t
    return p, t.replace("\r\n", "\n"), crlf


def write(p, t, crlf):
    if crlf:
        t = t.replace("\n", "\r\n")
    open(p, "w", newline="").write(t)


def swap(t, old, new, times=1):
    assert t.count(old) == times, (old[:160], t.count(old))
    return t.replace(old, new)


# ------------------------------------------------------------------------------------------------------------ the translator
p, t, crlf = read("walk.lm2")

# an element of an Array of Structures stands for its group at any index; a path of names still asks names
t = swap(t, r'''                if: Walk\state_owner_slot_text_to_int\simple(state slot (cast: (@LowerText) 0)) = 0 || Printer\arena_place\field(state\arena slot) = Printer\field\atom
                    return: 0
                if: Printer\arena_name_word\equals(state\arena Names\arena_slot\lookup(state\arena slot) "\\") != 0
                    return: Walk\state_data_to_ref_lmx\node(state slot 0)
                return: Walk\state_element_to_ref_lmx\model(state slot)
''', r'''                if: Printer\arena_place\field(state\arena slot) = Printer\field\atom
                    return: 0
                if: Printer\arena_place\field(state\arena slot) = Printer\field\frame && Printer\arena_name_word\equals(state\arena Names\arena_slot\lookup(state\arena slot) "\\") != 0
                    if: Walk\state_owner_slot_text_to_int\simple(state slot (cast: (@LowerText) 0)) = 0
                        return: 0
                    return: Walk\state_data_to_ref_lmx\node(state slot 0)
                # an index that computes is held before the group (state_group_slot_indent_text_to_int\based)
                return: Walk\state_element_to_ref_lmx\model(state slot)
''')

BASED = r'''        state_group_slot_indent_text_to_int:
            state :@WalkState
            slot :@@
            indent :size_t
            text :@LowerText
            return: int
            # the base of every place of a side that computes is computed here, once, in the order written: the index of an element (alone or beginning a path) is
            # kept in a local, and the cell that wrote it is held, so that every member path of the element writes that local
            based:
                arena :@KernelArena state\arena
                if: Printer\arena_place\field(arena slot) = Printer\field\group
                    inner :@KernelLmx (cast: (@KernelLmx) slot@)
                    members :@@ (cast: (@@) inner\storage)
                    i :size_t 0U
                    while: i < length(inner)
                        one :int Walk\state_group_slot_indent_text_to_int\based(state members + i indent text)
                        if: one != 0
                            return: one
                        i := i + 1U
                    return: 0
                element :@@ slot
                if: Printer\arena_place\field(arena slot) = Printer\field\frame && Printer\arena_name_word\equals(arena Names\arena_slot\lookup(arena slot) "\\") != 0
                    element := (cast: (@@) ((cast: (@KernelLmx) slot@))\storage)
                kind :int Printer\arena_place\field(arena element)
                if: kind != Printer\field\square && kind != Printer\field\frame
                    return: 0
                word :@KernelLmx Names\arena_slot\lookup(arena element)
                if: word = 0 || Printer\arena_name\composite(arena word) != 0 || length(word) <= 1U || ((cast: (@char) word\storage))[length(word) - 1U] != '['
                    return: 0
                holder :@KernelLmx (cast: (@KernelLmx) element@)
                if: length(holder) != 1U
                    return: 0
                index :@@ (cast: (@@) holder\storage)
                of_index :int Printer\arena_place\field(arena index)
                if: of_index = Printer\field\atom || of_index = Printer\field\literal
                    return: 0
                at :size_t 0U
                while: at < state\held_count
                    if: state\held_slots[at] = (cast: (@) index)
                        return: 0
                    at := at + 1U
                state\array_serial := state\array_serial + 1U
                serial :size_t state\array_serial
                if: LowerOut\text_count_to_int\spaces(text indent) != 0 || LowerOut\text_word_to_int\add(text "lm_v") != 0 || LowerOut\text_number_to_int\write(text serial) != 0 || LowerOut\text_word_to_int\add(text " :size_t ") != 0
                    return: 2
                state\callee := 0
                said :int Walk\state_slot_indent_text_to_int\expression(state index indent text)
                if: said != 0
                    return: said
                if: LowerOut\text_char_to_int\put(text '\n') != 0
                    return: 2
                return: Walk\state_slot_serial_to_int\hold(state index serial)
        ---
'''
t = swap(t, "        state_many_text_to_int:\n            state :@WalkState\n", BASED + "        state_many_text_to_int:\n            state :@WalkState\n")
t = swap(t, r'''                size_t: places := 0U, values := 0U
                counted :int Walk\state_many_slot_to_int\unfolded(state cell (cast: (@@) 0) @places)
''', r'''                # the bases first, in the order written: the places', then those of the values (#group-assign)
                based_first :int Walk\state_group_slot_indent_text_to_int\based(state cell indent text)
                if: based_first = 0
                    based_first := Walk\state_group_slot_indent_text_to_int\based(state cell + 1U indent text)
                if: based_first != 0
                    return: based_first
                size_t: places := 0U, values := 0U
                counted :int Walk\state_many_slot_to_int\unfolded(state cell (cast: (@@) 0) @places)
''')

# a list's item whose index computes would be computed at every member: refused until a list holds its bases
t = swap(t, r'''                                    under := Walk\state_many_to_ref_lmx\denoted(state item)
                                    if: under != 0
''', r'''                                    under := Walk\state_many_to_ref_lmx\denoted(state item)
                                    if: under != 0 && Walk\state_owner_slot_text_to_int\simple(state item (cast: (@LowerText) 0)) = 0
                                        return: Walk\state_form_to_int\note(state "a Structure assigned whole by a path" 0)
                                    if: under != 0
''')
write(p, t, crlf)

# ------------------------------------------------------------------------------------------------------------ the interpreter
p, t, crlf = read("interpreter.lm2")

SETTLED = r'''        state_slot_out_to_int_settled:
            state :@InterpreterState
            slot :@@
            out :@@
            return: int
            # the side of a group assignment with every computing index computed once, in the order written: the slot itself where none computes, else a new cell
            # of the working arena that holds the same written form with the values as literals; a flow as of a computation
            once:
                arena :@KernelArena state\arena
                out[0] := (cast: (@) slot)
                kind :int Printer\arena_place\field(arena slot)
                if: kind = Printer\field\group || (kind = Printer\field\frame && Printer\arena_name_word\equals(arena Names\arena_slot\lookup(arena slot) "\\") != 0)
                    holder :@KernelLmx (cast: (@KernelLmx) slot@)
                    cells :@@ (cast: (@@) holder\storage)
                    made :@KernelLmx 0
                    last :size_t length(holder)
                    if: kind = Printer\field\frame && last > 1U
                        last := 1U
                    i :size_t 0U
                    while: i < last
                        one :@ 0
                        flow :int Interpreter\state_slot_out_to_int_settled\once(state cells + i (@one))
                        if: flow != Interpreter\flows\next
                            return: flow
                        if: one != (cast: (@) (cells + i))
                            if: made = 0
                                made := Graph\arena_parent_count\create(arena 0 length(holder))
                                if: made = 0
                                    return: Interpreter\flows\memory
                                Memory\destination_source_count\copy(made\storage cells length(holder) * sizeof(@))
                                head :@KernelLmx Names\arena_slot\lookup(arena slot)
                                if: head != 0 && Names\arena_address_record\bind(arena made head) != 0
                                    return: Interpreter\flows\memory
                            ((cast: (@@) made\storage))[i] := ((cast: (@@) one))@
                        i := i + 1U
                    if: made != 0
                        kept :@KernelLmx Graph\arena_parent_count\create(arena 0 1U)
                        if: kept = 0
                            return: Interpreter\flows\memory
                        ((cast: (@@) kept\storage))[0] := (cast: (@) made)
                        sys.changeParent(made kept)
                        out[0] := (cast: (@) kept\storage)
                    return: Interpreter\flows\next
                if: Interpreter\state_slot_to_int\subscript(state slot) = 0
                    return: Interpreter\flows\next
                element :@KernelLmx (cast: (@KernelLmx) slot@)
                if: length(element) != 1U
                    return: Interpreter\flows\next
                index :@@ (cast: (@@) element\storage)
                of_index :int Printer\arena_place\field(arena index)
                if: of_index = Printer\field\atom || of_index = Printer\field\literal
                    return: Interpreter\flows\next
                got :int Interpreter\state_slot_to_int\computed(state index)
                if: got != Interpreter\flows\next
                    return: got
                if: state\answer\floating != 0 || state\answer\negative != 0
                    return: Interpreter\state_rule_to_int\refuse(state "an assignment of this form is not interpreted yet")
                digits :@LowerText LowerOut\to_ref_text\new()
                if: digits = 0
                    return: Interpreter\flows\memory
                if: LowerOut\text_number_to_int\write(digits (cast: (size_t) state\answer\magnitude)) != 0
                    LowerOut\text_to_int\release(digits)
                    return: Interpreter\flows\memory
                word :@KernelLmx Names\arena_bytes_count\intern(arena digits\bytes digits\used)
                LowerOut\text_to_int\release(digits)
                address :@ word
                literal :@byte 0
                if: word != 0
                    literal := Records\arena_description_source\write(arena Types\arena_to_ref_lmx\literal_spelling(arena) @address)
                again :@KernelLmx Graph\arena_parent_count\create(arena 0 1U)
                place :@KernelLmx Graph\arena_parent_count\create(arena 0 1U)
                if: literal = 0 || again = 0 || place = 0 || Names\arena_address_record\bind(arena literal word) != 0 || Names\arena_address_record\bind(arena again Names\arena_slot\lookup(arena slot)) != 0
                    return: Interpreter\flows\memory
                ((cast: (@@) again\storage))[0] := (cast: (@) literal)
                ((cast: (@@) place\storage))[0] := (cast: (@) again)
                sys.changeParent(again place)
                out[0] := (cast: (@) place\storage)
                return: Interpreter\flows\next
        ---
'''
a = t.index("\n            grouped:\n")
s = t.rfind("\n        state_slot_to_int:\n", 0, a)
assert s > 0
t = t[:s + 1] + SETTLED + t[s + 1:]

t = swap(t, r'''                size_t: places := 0U, values := 0U, left_shape := 0U, right_shape := 0U
''', r'''                # the bases first, in the order written: the places', then those of the values (#group-assign)
                settled_left :@ 0
                settled_right :@ 0
                settled_flow :int Interpreter\state_slot_out_to_int_settled\once(state cells (@settled_left))
                if: settled_flow = Interpreter\flows\next
                    settled_flow := Interpreter\state_slot_out_to_int_settled\once(state right (@settled_right))
                if: settled_flow != Interpreter\flows\next
                    return: settled_flow
                cells := (cast: (@@) settled_left)
                right := (cast: (@@) settled_right)
                size_t: places := 0U, values := 0U, left_shape := 0U, right_shape := 0U
''')

# an element whose index computes, of an Array of Structures, is a group too: told from its Array, without computing the index
t = swap(t, r'''            stood_for:
''', r'''            computing:
                # 1 where the cell is an element of an Array of Structures at an index that computes (told by the Array's TYPE; the index is not computed here)
                if: Interpreter\state_slot_to_int\subscript(state slot) = 0
                    return: 0
                arena :@KernelArena state\arena
                element :@KernelLmx (cast: (@KernelLmx) slot@)
                if: length(element) != 1U
                    return: 0
                of_index :int Printer\arena_place\field(arena (cast: (@@) element\storage))
                if: of_index = Printer\field\atom || of_index = Printer\field\literal
                    return: 0
                word :@KernelLmx Names\arena_slot\lookup(arena slot)
                if: word = 0 || length(word) < 2U
                    return: 0
                named :@KernelLmx Names\arena_bytes_count\intern(arena (cast: (@char) word\storage) length(word) - 1U)
                found :@@ 0
                if: named != 0 && Interpreter\state_name_to_int\selected(state named) = Interpreter\flows\next
                    found := Interpreter\state_name_to_ref_ref\visible(state named)
                if: found = 0
                    return: 0
                # an Array of instances by value; `[]@Model` holds pointers and gives 0
                return: Interpreter\state_type_to_ref_lmx\instanced(state Records\value\type_of((cast: (@byte) found@)))
            stood_for:
''')
t = swap(t, r'''Interpreter\state_slot_to_ref_lmx\stood_for(state cells) != 0)''', r'''Interpreter\state_slot_to_ref_lmx\stood_for(state cells) != 0 || Interpreter\state_slot_to_ref_lmx\computing(state cells) != 0)''')
write(p, t, crlf)
print("laid: the base of a place of a group assignment is computed once, in the order written")
