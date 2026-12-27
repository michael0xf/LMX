#!/usr/bin/env python3
# A variable of TYPE `lmx` under an operator is its target (WALK-NOTES «Section 67, a variable of TYPE lmx under an operator»): `x + 1` with `x :lmx @S` answers as `S + 1`; a block of
# declarations only has no value, as bare `Box`. THE INTERPRETER's part (the translator's waits for 227: the proof of the target is bare-local's). `= !=` against the literal 0 or a
# pointer keep the pointer; `x@ + 1` is `x + 1`; `x@\a` is `x\a`. Usage: apply.py KERNELFOLDER
import pathlib, sys

p = pathlib.Path(sys.argv[1]) / "interpreter.lm2"
t = open(p, newline="").read()
crlf = "\r\n" in t
if crlf:
    t = t.replace("\r\n", "\n")


def lay(old, new):
    global t
    assert t.count(old) == 1, (old[:90], t.count(old))
    t = t.replace(old, new)


# the path `x@\a` of a link
lay("""                if: Interpreter\\state_type_to_ref_lmx_record\\described(state kind) = 0
                    return: 0
                return: name
        ---
        state_holder_to_size_t:
""", """                if: kind = Types\\arena_to_ref_lmx\\lmx_pointer(arena)
                    return: name
                if: Interpreter\\state_type_to_ref_lmx_record\\described(state kind) = 0
                    return: 0
                return: name
        ---
        state_holder_to_size_t:
""")

# the three groups
lay("""        state_named_block_to_int:
""", """        state_slot_to_ref_ref_link:
            state :@InterpreterState
            slot :@@
            return: @@
            # `x@` of a link is the link under an operator: the atom inside, else the slot itself
            read:
                arena :@KernelArena state\\arena
                if: Printer\\arena_place\\field(arena slot) != Printer\\field\\frame || Printer\\arena_name_word\\equals(arena Names\\arena_slot\\lookup(arena slot) "var@") = 0
                    return: slot
                over :@KernelLmx (cast: (@KernelLmx) slot@)
                if: length(over) != 1U
                    return: slot
                inner :@@ (cast: (@@) over\\storage)
                if: Printer\\arena_place\\field(arena inner) != Printer\\field\\atom
                    return: slot
                named :@KernelLmx Names\\arena_slot\\lookup(arena inner)
                if: named = 0 || Interpreter\\state_name_to_int\\selected(state named) != Interpreter\\flows\\next
                    return: slot
                found :@@ Interpreter\\state_name_to_ref_ref\\visible(state named)
                if: found = 0
                    return: slot
                if: Records\\value\\type_of((cast: (@byte) found@)) != Types\\arena_to_ref_lmx\\lmx_pointer(arena)
                    return: slot
                return: inner
        ---
        state_link_to_int:
            state :@InterpreterState
            return: int
            unfolded:
                arena :@KernelArena state\\arena
                answer :@StaticValue state\\answer
                if: answer\\type != Types\\arena_to_ref_lmx\\lmx_pointer(arena)
                    return: Interpreter\\flows\\next
                if: answer\\magnitude = 0ULL
                    return: Interpreter\\state_failure_to_int\\raised(state "a dereference of a null pointer")
                block :@KernelLmx (cast: (@KernelLmx) (cast: (uintptr_t) answer\\magnitude))
                if: Records\\value\\type_of((cast: (@byte) block)) != Types\\arena_to_ref_lmx\\structure(arena) || Interpreter\\state_named_block_to_int\\acts(state block) != 0
                    return: Interpreter\\state_rule_to_int\\refuse(state "an operation over a link to what is no block of values is not interpreted yet")
                return: Interpreter\\state_named_block_to_int\\valued(state block)
        ---
        state_slot_code_to_int:
            state :@InterpreterState
            slot :@@
            code :int
            return: int
            # an operand of an operator; `= !=` decide with both sides (state_cells_at_to_int_links)
            operand:
                read :@@ slot
                if: code != Static\\operators\\equal && code != Static\\operators\\not_equal
                    read := Interpreter\\state_slot_to_ref_ref_link\\read(state slot)
                flow :int Interpreter\\state_slot_to_int\\computed(state read)
                if: flow != Interpreter\\flows\\next || code = Static\\operators\\equal || code = Static\\operators\\not_equal
                    return: flow
                return: Interpreter\\state_link_to_int\\unfolded(state)
        ---
        state_cells_at_to_int_links:
            state :@InterpreterState
            cells :@@
            at :size_t
            return: int
            # `=` and `!=`: a link stays a pointer against the literal 0 or a pointer, and is its target against a number
            compared:
                arena :@KernelArena state\\arena
                side :size_t 0U
                while: side < 2U
                    one :@StaticValue state\\values + at + side
                    two :@StaticValue state\\values + at + 1U - side
                    two_slot :@@ cells + 1U - side
                    if: one\\type = Types\\arena_to_ref_lmx\\lmx_pointer(arena) && Interpreter\\state_type_to_int\\pointered(state two\\type) = 0 && !(Printer\\arena_place\\field(arena two_slot) = Printer\\field\\literal && two\\magnitude = 0ULL && two\\floating = 0)
                        Memory\\destination_source_count\\copy(state\\answer, one, sizeof(StaticValue))
                        flow :int Interpreter\\state_link_to_int\\unfolded(state)
                        if: flow != Interpreter\\flows\\next
                            return: flow
                        Memory\\destination_source_count\\copy(one, state\\answer, sizeof(StaticValue))
                    side := side + 1U
                return: Interpreter\\flows\\next
        ---
        state_named_block_to_int:
""")

# the two operands of an operator, and `= !=` after both
lay("""                flow :int Interpreter\\state_slot_to_int\\computed(state cells)
                if: flow = Interpreter\\flows\\next
                    Memory\\destination_source_count\\copy(state\\values + at, state\\answer, sizeof(StaticValue))
""", """                flow :int Interpreter\\state_slot_code_to_int\\operand(state cells code)
                if: flow = Interpreter\\flows\\next
                    Memory\\destination_source_count\\copy(state\\values + at, state\\answer, sizeof(StaticValue))
""")
lay("""                            flow := Interpreter\\state_slot_to_int\\computed(state cells + 1U)
                            if: flow = Interpreter\\flows\\next
                                Memory\\destination_source_count\\copy(state\\values + at + 1U, state\\answer, sizeof(StaticValue))
""", """                            flow := Interpreter\\state_slot_code_to_int\\operand(state cells + 1U code)
                            if: flow = Interpreter\\flows\\next
                                Memory\\destination_source_count\\copy(state\\values + at + 1U, state\\answer, sizeof(StaticValue))
                            if: flow = Interpreter\\flows\\next && (code = Static\\operators\\equal || code = Static\\operators\\not_equal)
                                flow := Interpreter\\state_cells_at_to_int_links\\compared(state cells at)
""")

# the tested operand of a conditional
lay("""            conditioned:
                arena :@KernelArena state\\arena
                holder :@KernelLmx (cast: (@KernelLmx) slot@)
                cells :@@ (cast: (@@) holder\\storage)
                flow :int Interpreter\\state_slot_to_int\\computed(state cells)
""", """            conditioned:
                arena :@KernelArena state\\arena
                holder :@KernelLmx (cast: (@KernelLmx) slot@)
                cells :@@ (cast: (@@) holder\\storage)
                flow :int Interpreter\\state_slot_code_to_int\\operand(state cells Static\\operators\\logical_and)
""")

if crlf:
    t = t.replace("\n", "\r\n")
open(p, "w", newline="").write(t)

# THE TRANSLATOR (walk.lm2, layout.lm2): where the method's text proves what a local `lmx` holds (bare-local's proof, state_cell_model_to_int_told\unsure), the operand `x`, `x@` of a
# numeric operator is translated as the atom of `@Name` that x's declaration writes, so the block is grouped there; else the refusal stands, as before
pl = pathlib.Path(sys.argv[1]) / "layout.lm2"
pw = pathlib.Path(sys.argv[1]) / "walk.lm2"


def lay_in(path, pairs):
    s = open(path, newline="").read()
    r = "\r\n" in s
    if r:
        s = s.replace("\r\n", "\n")
    for old, new in pairs:
        assert s.count(old) == 1, (path.name, old[:90], s.count(old))
        s = s.replace(old, new)
    if r:
        s = s.replace("\n", "\r\n")
    open(path, "w", newline="").write(s)


lay_in(pl, [("""            held_count :size_t, held_room :size_t, held_serial :size_t
""", """            held_count :size_t, held_room :size_t, held_serial :size_t
            # the operands of `lmx` that stand for the block they point at: the slot written, and the cell translated in its place
            unfold_from :@@, unfold_to :@@
            unfold_count :size_t, unfold_room :size_t
""")])

lay_in(pw, [
("""                        side := side + 1U
                outcome :int Walk\\state_slot_out_to_int\\type(state operands left)
                if: outcome = 0
                    outcome := Walk\\state_slot_out_to_int\\type(state operands + 1U right)
""", """                        side := side + 1U
                first_at :@@ operands
                second_at :@@ operands + 1U
                if: length(holder) = 2U && kind != Operations\\kinds\\assignment
                    if: kind != Operations\\kinds\\comparison || Walk\\lmx_text_to_int\\among(name "= !=") = 0
                        first_at := Walk\\state_slot_to_ref_ref_unfolded\\of(state operands)
                        second_at := Walk\\state_slot_to_ref_ref_unfolded\\of(state operands + 1U)
                    else:
                        # `=` and `!=` keep a pointer against 0 or a pointer; against a written number other than 0 the link is its target
                        if: Printer\\arena_place\\field(arena operands + 1U) = Printer\\field\\literal && Walk\\state_slot_to_int\\written_zero(state operands + 1U) = 0
                            first_at := Walk\\state_slot_to_ref_ref_unfolded\\of(state operands)
                        if: Printer\\arena_place\\field(arena operands) = Printer\\field\\literal && Walk\\state_slot_to_int\\written_zero(state operands) = 0
                            second_at := Walk\\state_slot_to_ref_ref_unfolded\\of(state operands + 1U)
                outcome :int Walk\\state_slot_out_to_int\\type(state first_at left)
                if: outcome = 0
                    outcome := Walk\\state_slot_out_to_int\\type(state second_at right)
"""),
("""                held :@WalkType Walk\\state_to_ref_type\\cell(state)
                outcome :int Walk\\state_slot_out_to_int\\type(state (cast: (@@) holder\\storage) held)
                if: outcome = 0 && (kind = Operations\\kinds\\arithmetic""", """                held :@WalkType Walk\\state_to_ref_type\\cell(state)
                only_at :@@ (cast: (@@) holder\\storage)
                if: kind = Operations\\kinds\\arithmetic || kind = Operations\\kinds\\bitwise || kind = Operations\\kinds\\logical
                    only_at := Walk\\state_slot_to_ref_ref_unfolded\\of(state only_at)
                outcome :int Walk\\state_slot_out_to_int\\type(state only_at held)
                if: outcome = 0 && (kind = Operations\\kinds\\arithmetic"""),
("""                outcome :int Walk\\state_slot_out_to_int\\type(state operands tested)
""", """                outcome :int Walk\\state_slot_out_to_int\\type(state Walk\\state_slot_to_ref_ref_unfolded\\of(state operands) tested)
"""),
("""            node:
                # a call that was taken out before the statement: its value is held in a local
                taken :size_t 0U
""", """            node:
                unfolded_at :size_t 0U
                while: unfolded_at < state\\unfold_count
                    if: state\\unfold_from[unfolded_at] = (cast: (@) slot)
                        slot := (cast: (@@) state\\unfold_to[unfolded_at])
                        break
                    unfolded_at := unfolded_at + 1U
                # a call that was taken out before the statement: its value is held in a local
                taken :size_t 0U
"""),
("""                if: Walk\\state_into_to_int\\find(state @met) = 1 && met\\cell != 0
                    answer := Walk\\state_bare_step_to_int\\kind(state met\\cell)
                state\\wanted := kept_wanted
""", """                if: Walk\\state_into_to_int\\find(state @met) = 1 && met\\cell != 0
                    answer := Walk\\state_bare_step_to_int\\kind(state met\\cell)
                # a step through a link (TYPE lmx): the field is found by name while the program runs, whatever the link holds
                if: answer = 0
                    state\\wanted := Names\\arena_slot\\lookup(arena cell)
                    state\\found := 0
                    if: Walk\\state_to_int\\find(state) = 1 && state\\found = Types\\arena_to_ref_lmx\\lmx_pointer(arena)
                        answer := 1
                state\\wanted := kept_wanted
"""),
("""                headed :int Walk\\state_slot_to_int_entry\\indexed(state operands)
                at :size_t 0U
                if: headed != 0
                    at := 1U
                while: at < length(holder)
                    if: Printer\\arena_place\\field(arena operands + at) != Printer\\field\\atom
                        return: 0
                    at := at + 1U
                if: headed != 0
                    return: 1
""", """                headed :int Walk\\state_slot_to_int_entry\\indexed(state operands)
                at :size_t 0U
                if: headed != 0
                    at := 1U
                # `x@\\a` of a link is `x\\a`: its atom stands for the head, and it is written so
                if: headed = 0 && Printer\\arena_place\\field(arena operands) = Printer\\field\\frame && Printer\\arena_name_word\\equals(arena Names\\arena_slot\\lookup(arena operands) "var@") != 0
                    over :@KernelLmx (cast: (@KernelLmx) operands@)
                    if: length(over) = 1U && Printer\\arena_place\\field(arena (cast: (@@) over\\storage)) = Printer\\field\\atom && Walk\\state_bare_step_to_int\\of_step(state (cast: (@@) over\\storage)) != 0
                        if: Walk\\state_slot_slot_to_int\\mapped(state operands (cast: (@@) over\\storage)) != 0
                            return: 0
                        operands := (cast: (@@) over\\storage)
                        at := 1U
                while: at < length(holder)
                    if: Printer\\arena_place\\field(arena ((cast: (@@) holder\\storage) + at)) != Printer\\field\\atom
                        return: 0
                    at := at + 1U
                if: headed != 0
                    return: 1
"""),
("""        state_slot_text_to_int:
""", """        state_slot_to_ref_ref_unfolded:
            state :@WalkState
            slot :@@
            return: @@
            # an operand of a numeric operator: the atom of `@Name` that the declaration of the local `lmx` x writes, for `x` or `x@` whose target the text of the method proves; else slot
            of:
                arena :@KernelArena state\\arena
                read :@@ slot
                if: Printer\\arena_place\\field(arena read) = Printer\\field\\frame && Printer\\arena_name_word\\equals(arena Names\\arena_slot\\lookup(arena read) "var@") != 0
                    over :@KernelLmx (cast: (@KernelLmx) read@)
                    if: length(over) != 1U
                        return: slot
                    read := (cast: (@@) over\\storage)
                if: Printer\\arena_place\\field(arena read) != Printer\\field\\atom
                    return: slot
                name :@KernelLmx Names\\arena_slot\\lookup(arena read)
                kept_wanted :@KernelLmx state\\wanted
                kept_found :@KernelLmx state\\found
                state\\wanted := name
                state\\found := 0
                met :c.NameHit sys.c\\zero(c.NameHit)
                met\\level := 2
                atom :@@ 0
                if: name != 0 && Walk\\state_to_int\\find(state) = 1 && state\\found = Types\\arena_to_ref_lmx\\lmx_pointer(arena)
                    state\\found := 0
                    declared_at :@@ 0
                    if: Walk\\state_into_to_int\\find(state @met) = 1
                        declared_at := met\\cell
                    if: declared_at != 0 && Printer\\arena_place\\field(arena declared_at) = Printer\\field\\declaration
                        declaration :@KernelLmx (cast: (@KernelLmx) declared_at@)
                        if: length(declaration) >= 3U
                            value :@@ (cast: (@@) declaration\\storage) + 2U
                            if: Printer\\arena_place\\field(arena value) = Printer\\field\\frame && Printer\\arena_name_word\\equals(arena Names\\arena_slot\\lookup(arena value) "@") != 0
                                aimed :@KernelLmx (cast: (@KernelLmx) value@)
                                model :@KernelLmx Walk\\state_written_value_to_ref_lmx\\of(state declaration value 0U)
                                if: length(aimed) = 1U && model != 0 && Walk\\state_cell_model_to_int_told\\unsure(state declared_at model) = 0
                                    atom := (cast: (@@) aimed\\storage)
                state\\wanted := kept_wanted
                state\\found := kept_found
                if: atom = 0 || Printer\\arena_place\\field(arena atom) != Printer\\field\\atom
                    return: slot
                if: Walk\\state_slot_slot_to_int\\mapped(state slot atom) != 0
                    return: slot
                return: atom
        ---
        state_slot_slot_to_int:
            state :@WalkState
            from :@@
            to :@@
            return: int
            # the cell at from is translated as the cell at to; 0, or 2 where memory is short
            mapped:
                at :size_t 0U
                while: at < state\\unfold_count
                    if: state\\unfold_from[at] = (cast: (@) from)
                        return: 0
                    at := at + 1U
                if: state\\unfold_count = state\\unfold_room
                    wider :size_t state\\unfold_room * 2U + 8U
                    froms :@@ (cast: (@@) Memory\\count_size\\allocate(wider sizeof(@)))
                    tos :@@ (cast: (@@) Memory\\count_size\\allocate(wider sizeof(@)))
                    if: froms = 0 || tos = 0
                        Memory\\address\\free(froms)
                        Memory\\address\\free(tos)
                        return: 2
                    at := 0U
                    while: at < state\\unfold_count
                        froms[at] := state\\unfold_from[at]
                        tos[at] := state\\unfold_to[at]
                        at := at + 1U
                    Memory\\address\\free(state\\unfold_from)
                    Memory\\address\\free(state\\unfold_to)
                    state\\unfold_from := froms
                    state\\unfold_to := tos
                    state\\unfold_room := wider
                state\\unfold_from[state\\unfold_count] := (cast: (@) from)
                state\\unfold_to[state\\unfold_count] := (cast: (@) to)
                state\\unfold_count := state\\unfold_count + 1U
                return: 0
        ---
        state_slot_text_to_int:
"""),
])

# the refusal names the way out: the field by its step (WALK-NOTES Section 67)
s = open(pw, newline="").read()
old_words = 'Walk\\state_form_to_int\\note(state "lmx" "The TYPE `lmx` (a link) in this operation is not written yet.")'
assert s.count(old_words) == 3, s.count(old_words)
s = s.replace(old_words, 'Walk\\state_form_to_int\\note(state "lmx" "The TYPE `lmx` (a link) in this operation is not written yet: name the field by its step, as `x\\\\a + 1`.")')
open(pw, "w", newline="").write(s)
