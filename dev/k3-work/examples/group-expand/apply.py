#!/usr/bin/env python3
# PLAN 65: A BARE NAME OF A DECLARED STRUCTURE STANDS FOR THE GROUP OF ITS CONTENTS, AND THE ASSIGNMENT HAS NO BRANCH OF ITS OWN FOR STRUCTURES (the author, 29
# December: «Группировщик это должен делать автоматически»; LMX_semantics 11.1, #group-assign). One expansion for both roads (which members, their names, the
# nesting and the shape of a side: walk.lm2); a path and an element that is an instance stand for their group too. The translator writes the members as the
# expressions `owner\label`, the interpreter takes their cells. `First := Second`, `Pair\left := Pair\right` and `xs[0] := xs[1]` are then the ordinary group
# assignment: all values got and kept, count and shape checked before the first store. The whole-Structure branches of both roads leave. Over 232x (laid by text).
# Usage: apply.py KERNELFOLDER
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


def cut(t, start, stop, new):
    # the text from the unique mark `start` to the next mark `stop` (kept) is replaced by `new`
    assert t.count(start) == 1, (start[:160], t.count(start))
    a = t.index(start)
    b = t.index(stop, a + len(start))
    return t[:a] + new + t[b:]


# ---------------------------------------------------------------- the translator and the shared expansion
p, t, crlf = read("walk.lm2")

SHARED = r'''                return: Walk\state_name_to_ref_lmx\structure(state name)
            # the Structure that the cell denotes, which stands for its group (LMX_semantics 11.1): a declared Structure by its bare name or by a path of names, or
            # an element of an Array of Structures held by value; 0 else
            denoted:
                bare :@KernelLmx Walk\state_many_to_ref_lmx\structure(state slot)
                if: bare != 0
                    return: bare
                if: Walk\state_owner_slot_text_to_int\simple(state slot (cast: (@LowerText) 0)) = 0 || Printer\arena_place\field(state\arena slot) = Printer\field\atom
                    return: 0
                if: Printer\arena_name_word\equals(state\arena Names\arena_slot\lookup(state\arena slot) "\\") != 0
                    return: Walk\state_data_to_ref_lmx\node(state slot 0)
                return: Walk\state_element_to_ref_lmx\model(state slot)
        ---
        state_owner_slot_text_to_int:
            state :@WalkState
            slot :@@
            text :@LowerText
            return: int
            # 1 where the source text of the cell can be written again: a name, a path of names, an element `xs[i]` whose index is a name or a literal
            simple:
                arena :@KernelArena state\arena
                kind :int Printer\arena_place\field(arena slot)
                if: kind != Printer\field\atom && kind != Printer\field\frame && kind != Printer\field\square
                    return: 0
                word :@KernelLmx Names\arena_slot\lookup(arena slot)
                if: word = 0
                    return: 0
                if: kind = Printer\field\atom
                    return: 1
                holder :@KernelLmx (cast: (@KernelLmx) slot@)
                cells :@@ (cast: (@@) holder\storage)
                if: Printer\arena_name_word\equals(arena word "\\") != 0
                    at :size_t 0U
                    while: at < length(holder)
                        if: Printer\arena_place\field(arena cells + at) != Printer\field\atom || Names\arena_slot\lookup(arena cells + at) = 0
                            return: 0
                        at := at + 1U
                    return: (cast: (int) (length(holder) >= 2U))
                if: Printer\arena_name\composite(arena word) != 0 || length(word) <= 1U || ((cast: (@char) word\storage))[length(word) - 1U] != '[' || length(holder) != 1U
                    return: 0
                index :int Printer\arena_place\field(arena cells)
                return: (cast: (int) ((index = Printer\field\atom || index = Printer\field\literal) && Names\arena_slot\lookup(arena cells) != 0))
            written:
                if: Walk\state_owner_slot_text_to_int\simple(state slot text) = 0
                    return: 1
                arena :@KernelArena state\arena
                word :@KernelLmx Names\arena_slot\lookup(arena slot)
                if: Printer\arena_place\field(arena slot) = Printer\field\atom
                    return: LowerOut\text_lmx_to_int\add(text word)
                holder :@KernelLmx (cast: (@KernelLmx) slot@)
                cells :@@ (cast: (@@) holder\storage)
                if: Printer\arena_name_word\equals(arena word "\\") != 0
                    at :size_t 0U
                    while: at < length(holder)
                        if: at != 0U && LowerOut\text_char_to_int\put(text '\\') != 0
                            return: 1
                        if: LowerOut\text_lmx_to_int\add(text Names\arena_slot\lookup(arena cells + at)) != 0
                            return: 1
                        at := at + 1U
                    return: 0
                if: LowerOut\text_lmx_to_int\add(text word) != 0 || LowerOut\text_lmx_to_int\add(text Names\arena_slot\lookup(arena cells)) != 0
                    return: 1
                return: LowerOut\text_char_to_int\put(text ']')
        ---
        state_structure_member_to_int:
            state :@WalkState
            structure :@KernelLmx
            k :size_t
            out :@@
            return: int
            # the member of a Structure at k as its group holds it: 0 and its label in out, 1 where the cell is no member, 2 where it has no label
            labelled:
                arena :@KernelArena state\arena
                member :@@ (cast: (@@) structure\storage) + k
                kind :int Printer\arena_place\field(arena member)
                if: kind = Printer\field\comment || kind = Printer\field\skip || Walk\state_slot_to_int\disabled(state member) != 0
                    return: 1
                label :@KernelLmx Walk\state_member_to_ref_lmx\declared(state structure k)
                if: label = 0
                    asked :c.CellAsked sys.c\zero(c.CellAsked)
                    Graph\cell_asked\fill(arena member @asked)
                    label := asked\name
                if: label = 0
                    return: 2
                out[0] := (cast: (@) label)
                return: 0
        ---
        state_structure_member_to_ref_lmx:
            state :@WalkState
            structure :@KernelLmx
            label :@KernelLmx
            return: @KernelLmx
            # the Structure that a member holds by its own block, whose group stays a group of its own; 0 for a value, a pointer, an Array or a method
            nested:
                arena :@KernelArena state\arena
                under :@KernelLmx Builder\arena_level_name_to_ref_lmx\only(arena structure label)
                if: under = 0
                    return: 0
                cells :@@ (cast: (@@) under\storage)
                at :size_t 0U
                while: at < length(under)
                    head :@KernelLmx Names\arena_slot\lookup(arena cells + at)
                    if: head != 0 && Printer\arena_name_word\equals(arena head "return") != 0
                        return: 0
                    at := at + 1U
                return: under
        ---
        state_structure_to_size_t:
            state :@WalkState
            structure :@KernelLmx
            return: size_t
            # the form of the group of a Structure: a member is a leaf or a group of its own; a group of one is its member (the grouper takes single wrappers off)
            shaped:
                whole :size_t 1U
                last :size_t 2U
                count :size_t 0U
                k :size_t 0U
                while: k < length(structure)
                    held :@ 0
                    kind :int Walk\state_structure_member_to_int\labelled(state structure k (@held))
                    k := k + 1U
                    if: kind = 1
                        continue
                    one :size_t 2U
                    if: kind = 0
                        under :@KernelLmx Walk\state_structure_member_to_ref_lmx\nested(state structure (cast: (@KernelLmx) held))
                        if: under != 0
                            one := Walk\state_structure_to_size_t\shaped(state under)
                    whole := whole * 131U + one
                    last := one
                    count := count + 1U
                if: count = 1U
                    return: last
                return: whole * 131U + 3U
        ---
        state_many_slot_to_size_t:
            state :@WalkState
            slot :@@
            return: size_t
            # the form of one side of a group assignment: written groups and the Structures names stand for, nested as they are written
            shaped:
                arena :@KernelArena state\arena
                if: Printer\arena_place\field(arena slot) = Printer\field\group
                    inner :@KernelLmx (cast: (@KernelLmx) slot@)
                    members :@@ (cast: (@@) inner\storage)
                    if: length(inner) = 1U
                        return: Walk\state_many_slot_to_size_t\shaped(state members)
                    whole :size_t 1U
                    i :size_t 0U
                    while: i < length(inner)
                        whole := whole * 131U + Walk\state_many_slot_to_size_t\shaped(state members + i)
                        i := i + 1U
                    return: whole * 131U + 3U
                structure :@KernelLmx Walk\state_many_to_ref_lmx\denoted(state slot)
                if: structure != 0
                    return: Walk\state_structure_to_size_t\shaped(state structure)
                return: 2U
        ---
        state_structure_prefix_out_to_int:
            state :@WalkState
            structure :@KernelLmx
            prefix :@LowerText
            out :@@
            used :@size_t
            return: int
            # the members of the group a Structure stands for, as the expressions `owner\label`, a nested Structure member by member; counted into used and kept in out
            expanded:
                arena :@KernelArena state\arena
                k :size_t 0U
                while: k < length(structure)
                    held :@ 0
                    kind :int Walk\state_structure_member_to_int\labelled(state structure k (@held))
                    k := k + 1U
                    if: kind = 1
                        continue
                    if: kind != 0
                        return: Walk\state_form_to_int\note(state "group_member" "A member of a group written without a label is not written yet.")
                    label :@KernelLmx (cast: (@KernelLmx) held)
                    path :@LowerText LowerOut\to_ref_text\new()
                    if: path = 0
                        return: 2
                    if: LowerOut\text_bytes_count_to_int\add(path prefix\bytes prefix\used) != 0 || LowerOut\text_char_to_int\put(path '\\') != 0 || LowerOut\text_lmx_to_int\add(path label) != 0
                        LowerOut\text_to_int\release(path)
                        return: 2
                    under :@KernelLmx Walk\state_structure_member_to_ref_lmx\nested(state structure label)
                    if: under != 0
                        inner :int Walk\state_structure_prefix_out_to_int\expanded(state under path out used)
                        LowerOut\text_to_int\release(path)
                        if: inner != 0
                            return: inner
                        continue
                    graph :@KernelLmx 0
                    detail :@char 0
                    if: LowerOut\text_char_to_int\put(path '\n') = 0
                        if: Translator\arena_bytes_count_name_out_out_to_int\read(arena path\bytes path\used "group" @graph @detail) != 0
                            graph := 0
                        Memory\address\free(detail)
                    LowerOut\text_to_int\release(path)
                    if: graph = 0 || length(graph) = 0U
                        return: 2
                    if: out != 0
                        out[used@] := (cast: (@) (cast: (@@) graph\storage))
                    used@ := used@ + 1U
                return: 0
        ---
'''
t = swap(t, r'''                return: Walk\state_name_to_ref_lmx\structure(state name)
        ---
        state_many_left_right_to_ref:
''', SHARED + "        state_many_left_right_to_ref:\n")

# the unfolding: every Structure the cell denotes, by the one expansion
t = cut(t, r'''                structure :@KernelLmx Walk\state_many_to_ref_lmx\structure(state slot)
                if: structure != 0
                    cells :@@ (cast: (@@) structure\storage)
                    owner :@KernelLmx Names\arena_slot\lookup(arena slot)
''', r'''                if: out != 0
                    out[used@] := (cast: (@) slot)
''', r'''                structure :@KernelLmx Walk\state_many_to_ref_lmx\denoted(state slot)
                if: structure != 0
                    prefix :@LowerText LowerOut\to_ref_text\new()
                    if: prefix = 0
                        return: 2
                    if: Walk\state_owner_slot_text_to_int\written(state slot prefix) != 0
                        LowerOut\text_to_int\release(prefix)
                        return: Walk\state_form_to_int\note(state "a Structure assigned whole by a path" 0)
                    outcome :int Walk\state_structure_prefix_out_to_int\expanded(state structure prefix out used)
                    LowerOut\text_to_int\release(prefix)
                    return: outcome
''')

# a path or an element that denotes a Structure enters the group assignment too
t = swap(t, r'''                if: Printer\arena_place\field(arena cell) != Printer\field\group && Walk\state_many_to_ref_lmx\structure(state cell) = 0
                    return: -1
''', r'''                if: Printer\arena_place\field(arena cell) != Printer\field\group && Walk\state_many_to_ref_lmx\structure(state cell) = 0
                    # a path or an element that denotes a Structure stands for its group too, taken whole by a Structure or a group
                    if: Walk\state_many_to_ref_lmx\denoted(state cell) = 0
                        return: -1
                    taken :@@ cell + 1U
                    while: Printer\arena_place\field(arena taken) = Printer\field\group && length((cast: (@KernelLmx) taken@)) = 1U
                        taken := (cast: (@@) ((cast: (@KernelLmx) taken@))\storage)
                    if: Printer\arena_place\field(arena taken) != Printer\field\group && Walk\state_many_to_ref_lmx\denoted(state taken) = 0
                        return: -1
''')

# the shape, before the first store
t = swap(t, r'''                if: places = 0U
                    return: 0
                # the places, the values, and the numbers of the locals of the fields found by name
''', r'''                if: places = 0U
                    return: 0
                if: Walk\state_many_slot_to_size_t\shaped(state cell) != Walk\state_many_slot_to_size_t\shaped(state cell + 1U)
                    return: Walk\state_rule_to_int\refuse(state "the two sides of a group assignment have different shapes (html #group-assign: shape is checked before the first store)")
                # the places, the values, and the numbers of the locals of the fields found by name
''')

# the branch of its own for a Structure assigned whole leaves
t = swap(t, r'''                            return: Walk\state_structure_whole_to_int\assigned(state inner indent text)
''', r'''                            return: Walk\state_form_to_int\note(state "a Structure assigned whole by a path" 0)
''')
a = t.index("        state_structure_whole_to_int:\n")
b = t.index("\n        ---\n", a)
t = t[:a] + t[b + len("\n        ---\n"):]
write(p, t, crlf)

# ---------------------------------------------------------------- the interpreter
p, t, crlf = read("interpreter.lm2")

HELPERS = r'''        state_leaves_slot_to_int:
            state :@InterpreterState
            slot :@@
            slots :@@
            flags :@char
            owners :@@
            used :@size_t
            shape :@size_t
            return: int
            # the leaves of one side of a group assignment, left to right: a written group gives those of its members, a name, a path or an element that denotes a
            # Structure the cells of its members (flag 1), every other expression is a leaf itself (flag 0); shape takes the form of the side. Counted where slots is 0
            flattened:
                arena :@KernelArena state\arena
                if: Printer\arena_place\field(arena slot) = Printer\field\group
                    inner :@KernelLmx (cast: (@KernelLmx) slot@)
                    members :@@ (cast: (@@) inner\storage)
                    if: length(inner) = 1U
                        return: Interpreter\state_leaves_slot_to_int\flattened(state members slots flags owners used shape)
                    whole :size_t 1U
                    i :size_t 0U
                    while: i < length(inner)
                        one :size_t 0U
                        flow :int Interpreter\state_leaves_slot_to_int\flattened(state members + i slots flags owners used (@one))
                        if: flow != Interpreter\flows\next
                            return: flow
                        whole := whole * 131U + one
                        i := i + 1U
                    shape@ := whole * 131U + 3U
                    return: Interpreter\flows\next
                structure :@KernelLmx Interpreter\state_slot_to_ref_lmx\stood_for(state slot)
                if: structure != 0
                    walking :@WalkState Interpreter\state_to_ref_WalkState\asked(state)
                    if: walking = 0
                        return: Interpreter\flows\memory
                    shape@ := Walk\state_structure_to_size_t\shaped(walking structure)
                    return: Interpreter\state_leaves_structure_to_int\held(state structure slots flags owners used)
                if: slots != 0
                    slots[used@] := (cast: (@) slot)
                    flags[used@] := 0
                    owners[used@] := 0
                used@ := used@ + 1U
                shape@ := 2U
                return: Interpreter\flows\next
        ---
        state_leaves_structure_to_int:
            state :@InterpreterState
            structure :@KernelLmx
            slots :@@
            flags :@char
            owners :@@
            used :@size_t
            return: int
            # the cells of the members of a Structure, a nested one member by member
            held:
                walking :@WalkState Interpreter\state_to_ref_WalkState\asked(state)
                if: walking = 0
                    return: Interpreter\flows\memory
                cells :@@ (cast: (@@) structure\storage)
                k :size_t 0U
                while: k < length(structure)
                    named :@ 0
                    kind :int Walk\state_structure_member_to_int\labelled(walking structure k (@named))
                    k := k + 1U
                    if: kind = 1
                        continue
                    if: kind != 0
                        return: Interpreter\state_rule_to_int\refuse(state "an assignment of this form is not interpreted yet")
                    under :@KernelLmx Walk\state_structure_member_to_ref_lmx\nested(walking structure (cast: (@KernelLmx) named))
                    if: under != 0
                        inner :int Interpreter\state_leaves_structure_to_int\held(state under slots flags owners used)
                        if: inner != Interpreter\flows\next
                            return: inner
                        continue
                    if: slots != 0
                        slots[used@] := (cast: (@) (cells + (k - 1U)))
                        flags[used@] := 1
                        owners[used@] := (cast: (@) structure)
                    used@ := used@ + 1U
                return: Interpreter\flows\next
        ---
'''

# where the method `grouped` and `assigned` stand: the helpers go before that group
a = t.index("\n            grouped:\n")
s = t.rfind("\n        state_slot_to_int:\n", 0, a)
assert s > 0
t = t[:s + 1] + HELPERS + t[s + 1:]

# the Structure a cell stands for
t = swap(t, r'''            instance_at:
                arena :@KernelArena state\arena
''', r'''            stood_for:
                # the Structure a cell of a group assignment denotes: a name or a path of a declared Structure, or an element that is an instance, at an index
                # that asks nothing (a name or a literal); 0 else
                if: Interpreter\state_slot_to_int\subscript(state slot) != 0
                    walking :@WalkState Interpreter\state_to_ref_WalkState\asked(state)
                    if: walking = 0 || Walk\state_owner_slot_text_to_int\simple(walking slot (cast: (@LowerText) 0)) = 0
                        return: 0
                    return: Interpreter\state_slot_to_ref_lmx\instance_at(state slot)
                return: Interpreter\state_slot_to_ref_lmx\structured(state slot)
            instance_at:
                arena :@KernelArena state\arena
''')

# the group assignment over leaves: no branch for a Structure
GROUPED = r'''            grouped:
                arena :@KernelArena state\arena
                holder :@KernelLmx (cast: (@KernelLmx) slot@)
                cells :@@ (cast: (@@) holder\storage)
                right :@@ cells + 1U
                # single wrappers go, the group of the values stays: `(((y x)))` is `(y x)`
                while: Printer\arena_place\field(arena right) = Printer\field\group && length((cast: (@KernelLmx) right@)) = 1U
                    right := (cast: (@@) ((cast: (@KernelLmx) right@))\storage)
                size_t: places := 0U, values := 0U, left_shape := 0U, right_shape := 0U
                flow :int Interpreter\state_leaves_slot_to_int\flattened(state cells (cast: (@@) 0) (cast: (@char) 0) (cast: (@@) 0) (@places) (@left_shape))
                if: flow != Interpreter\flows\next
                    return: flow
                # the Structure that an expression on the right gives, `(p q r) := f()`, `A := copy(@B)`: its cells are the values, by position
                given :@KernelLmx 0
                if: Printer\arena_place\field(arena right) = Printer\field\group || Interpreter\state_slot_to_ref_lmx\stood_for(state right) != 0
                    flow := Interpreter\state_leaves_slot_to_int\flattened(state right (cast: (@@) 0) (cast: (@char) 0) (cast: (@@) 0) (@values) (@right_shape))
                    if: flow != Interpreter\flows\next
                        return: flow
                else:
                    flow := Interpreter\state_slot_to_int\computed(state right)
                    if: flow != Interpreter\flows\next
                        return: flow
                    if: Interpreter\state_type_to_int\pointered(state state\answer\type) != 0 && state\answer\magnitude != 0ULL
                        given := (cast: (@KernelLmx) (cast: (uintptr_t) state\answer\magnitude))
                    if: given = 0 || Records\value\type_of((cast: (@byte) given)) != Types\arena_to_ref_lmx\structure(arena)
                        if: places != 1U
                            return: Interpreter\state_rule_to_int\refuse(state "the two sides of a group assignment have different numbers of places (html #group-assign: count is checked before the first store)")
                        return: Interpreter\state_rule_to_int\refuse(state "an assignment of this form is not interpreted yet")
                    values := length(given)
                if: places != values
                    return: Interpreter\state_rule_to_int\refuse(state "the two sides of a group assignment have different numbers of places (html #group-assign: count is checked before the first store)")
                if: places = 0U
                    return: Interpreter\state_rule_to_int\refuse(state "an assignment of this form is not interpreted yet")
                if: given = 0 && left_shape != right_shape
                    return: Interpreter\state_rule_to_int\refuse(state "the two sides of a group assignment have different shapes (html #group-assign: shape is checked before the first store)")
                left_slots :@@ (cast: (@@) Memory\count_size\allocate(places sizeof(@)))
                left_flags :@char (cast: (@char) Memory\count_size\allocate(places 1U))
                owners :@@ (cast: (@@) Memory\count_size\allocate(places sizeof(@)))
                right_slots :@@ (cast: (@@) Memory\count_size\allocate(places sizeof(@)))
                right_flags :@char (cast: (@char) Memory\count_size\allocate(places 1U))
                right_owners :@@ (cast: (@@) Memory\count_size\allocate(places sizeof(@)))
                held :@StaticValue (cast: (@StaticValue) Memory\count_size\allocate(places sizeof(StaticValue)))
                if: left_slots = 0 || left_flags = 0 || owners = 0 || right_slots = 0 || right_flags = 0 || right_owners = 0 || held = 0
                    flow := Interpreter\flows\memory
                size_t: at := 0U, told := 0U, form := 0U
                if: flow = Interpreter\flows\next
                    flow := Interpreter\state_leaves_slot_to_int\flattened(state cells left_slots left_flags owners (@told) (@form))
                if: flow = Interpreter\flows\next
                    if: given = 0
                        told := 0U
                        flow := Interpreter\state_leaves_slot_to_int\flattened(state right right_slots right_flags right_owners (@told) (@form))
                    else:
                        given_cells :@@ (cast: (@@) given\storage)
                        while: at < places
                            right_slots[at] := (cast: (@) (given_cells + at))
                            right_flags[at] := 1
                            at := at + 1U
                # every value is got and kept before the first store
                at := 0U
                while: flow = Interpreter\flows\next && at < places
                    one_slot :@@ (cast: (@@) right_slots[at])
                    if: right_flags[at] != 0
                        cell_record :@byte (cast: (@byte) one_slot@)
                        if: Interpreter\state_type_to_ref_lmx\element(state Records\value\type_of(cell_record)) != 0
                            taken_cell :@byte Interpreter\state_type_source_count_to_ref_byte\filled(state Records\value\type_of(cell_record) 0 length((cast: (@KernelLmx) cell_record)))
                            if: taken_cell = 0
                                flow := Interpreter\flows\memory
                            else:
                                flow := Interpreter\state_destination_source_to_int\assigned(state taken_cell cell_record)
                                Interpreter\state_value_object_to_int\handed(state held + at taken_cell)
                            ---
                        else:
                            flow := Interpreter\state_record_value_to_int\loaded(state cell_record held + at)
                    else:
                        array_of :@byte Interpreter\state_slot_to_ref_byte\arrayed(state one_slot)
                        if: array_of != 0
                            taken :@byte Interpreter\state_type_source_count_to_ref_byte\filled(state Records\value\type_of(array_of) 0 length((cast: (@KernelLmx) array_of)))
                            if: taken = 0
                                flow := Interpreter\flows\memory
                            else:
                                flow := Interpreter\state_destination_source_to_int\assigned(state taken array_of)
                                Interpreter\state_value_object_to_int\handed(state held + at taken)
                            ---
                        else:
                            flow := Interpreter\state_slot_to_int\computed(state one_slot)
                            if: flow = Interpreter\flows\next
                                Memory\destination_source_count\copy(held + at state\answer sizeof(StaticValue))
                            ---
                        ---
                    at := at + 1U
                # admission of every member before the first store
                at := 0U
                while: flow = Interpreter\flows\next && at < places
                    if: left_flags[at] != 0
                        member_cell :@@ (cast: (@@) left_slots[at])
                        if: Interpreter\state_type_value_to_int_route\none(state Records\value\type_of((cast: (@byte) member_cell@)) held + at) != 0
                            flow := Interpreter\state_rule_to_int\refuse(state "the conversion table has no route from the TYPE of the value to the TYPE of the place")
                    at := at + 1U
                at := 0U
                while: flow = Interpreter\flows\next && at < places
                    place_slot :@@ (cast: (@@) left_slots[at])
                    record :@byte 0
                    of_record :@KernelLmx 0
                    placed :@@ 0
                    if: left_flags[at] != 0
                        if: Interpreter\state_cell_to_int_const\bound(state place_slot) != 0
                            flow := Interpreter\state_rule_to_int\refuse(state "the binding is const: nothing writes it by name (LMX_semantics :1648)")
                        if: flow = Interpreter\flows\next && Modifiers\arena_node_to_int\frozen(state\arena (cast: (@KernelLmx) owners[at])) != 0
                            flow := Interpreter\state_rule_to_int\refuse(state "the place is immutable: nothing writes it (LMX_semantics :1548)")
                        if: flow = Interpreter\flows\next
                            record := (cast: (@byte) place_slot@)
                            of_record := Records\value\type_of(record)
                            placed := place_slot
                        ---
                    else:
                        state\entered_at := 0
                        flow := Interpreter\state_slot_to_int\targeted(state place_slot)
                        if: flow = Interpreter\flows\next && state\entered_at != 0 && state\entered_at = state\target && Interpreter\state_slot_value_to_int_entry\numbered(state (cast: (@@) right_slots[at]) held + at) != 0
                            flow := Interpreter\state_rule_to_int\refuse(state "the conversion table has no route from the TYPE of the value to the TYPE of the place")
                        if: flow = Interpreter\flows\next && Interpreter\state_cell_to_int_const\bound(state place_slot) != 0
                            flow := Interpreter\state_rule_to_int\refuse(state "the binding is const: nothing writes it by name (LMX_semantics :1648)")
                        if: flow = Interpreter\flows\next && state\stored_into != 0 && Modifiers\arena_node_to_int\frozen(state\arena state\stored_into) != 0
                            flow := Interpreter\state_rule_to_int\refuse(state "the place is immutable: nothing writes it (LMX_semantics :1548)")
                        if: flow = Interpreter\flows\next
                            record := state\target
                            of_record := state\aimed_type
                            if: of_record = 0
                                of_record := Records\value\type_of(record)
                            placed := state\aimed_at
                        ---
                    if: flow = Interpreter\flows\next
                        # the place is written: it holds a value from here on
                        if: placed != 0
                            Interpreter\state_from_found_to_int\written(state state\frame placed)
                        if: Interpreter\state_type_to_ref_lmx\element(state of_record) != 0 && Interpreter\state_type_to_ref_lmx\element(state (held + at)\type) != 0
                            flow := Interpreter\state_destination_source_to_int\assigned(state record (cast: (@byte) (cast: (uintptr_t) (held + at)\magnitude)))
                        else:
                            if: Interpreter\state_type_to_ref_lmx\element(state of_record) != 0
                                filled :@KernelLmx (cast: (@KernelLmx) record)
                                each :@KernelLmx Interpreter\state_type_to_ref_lmx\element(state of_record)
                                base :@byte (cast: (@byte) filled\storage)
                                width :size_t Types\item\bytes(each)
                                i :size_t 0U
                                if: Interpreter\state_type_to_int\pointered(state (held + at)\type) != 0 && Interpreter\state_type_to_int\pointered(state each) = 0
                                    flow := Interpreter\state_rule_to_int\refuse(state "an address is not written into the elements of an Array")
                                while: i < length(filled) && flow = Interpreter\flows\next
                                    flow := Interpreter\state_type_record_value_to_int\stored(state each base + i * width held + at)
                                    i := i + 1U
                            else:
                                flow := Interpreter\state_type_record_value_to_int\stored(state of_record record held + at)
                        ---
                    at := at + 1U
                Memory\address\free(left_slots)
                Memory\address\free(left_flags)
                Memory\address\free(owners)
                Memory\address\free(right_slots)
                Memory\address\free(right_flags)
                Memory\address\free(right_owners)
                Memory\address\free(held)
                return: flow
'''
a = t.index("\n            grouped:\n") + 1
b = t.index("\n            # -1 where the assignment gives no input of a call being made", a) + 1
t = t[:a] + GROUPED + t[b:]

# a name, a path or an element that stands for a group enters the group assignment; the branch of its own for a Structure leaves
t = cut(t, r'''                if: Printer\arena_place\field(arena cells) = Printer\field\group && Printer\arena_name_word\equals(arena word ":=") != 0
                    return: grouped()
''', r'''                if: Interpreter\state_cell_to_int_const\bound(state cells) != 0
''', r'''                # a written group, or a cell that denotes a Structure and so stands for its group (LMX_semantics 11.1): the group assignment
                if: Printer\arena_name_word\equals(arena word ":=") != 0 && (Printer\arena_place\field(arena cells) = Printer\field\group || Interpreter\state_slot_to_ref_lmx\stood_for(state cells) != 0)
                    return: grouped()
''')
t = cut(t, r'''                if: of_record = Types\arena_to_ref_lmx\structure(arena) && Interpreter\state_slot_to_int\subscript(state cells) != 0
                    if: Printer\arena_name_word\equals(arena word ":=") = 0
''', r'''                copied_over :int 0
''', r'''                if: of_record = Types\arena_to_ref_lmx\structure(arena) && Interpreter\state_slot_to_int\subscript(state cells) != 0
                    return: Interpreter\state_rule_to_int\refuse(state "an assignment to a Structure of this form is not interpreted yet")
''')
write(p, t, crlf)
print("laid: a Structure's name stands for its group on both roads; the whole-Structure branches left")
