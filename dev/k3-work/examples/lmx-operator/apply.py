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
