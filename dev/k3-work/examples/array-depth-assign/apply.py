#!/usr/bin/env python3
# AN ASSIGNMENT INTO AN ARRAY OF A SIGN WITH A WRITTEN DEPTH, `p := a .(0)* b`, IN THE INTERPRETER (opus, 28 December, for 231): the value was copied into the
# Array only where the value's node is a frame of a call; a node `.(n)op` is of another kind, so it fell to "one value fills every element": the address of the
# Array that the sign answered was stored into every element, silently. The value is now computed once and judged by what it answers: an Array is copied, one value
# fills. Over 231 with array-mend-231 (refs/opus/graph5). Usage: apply.py KERNELFOLDER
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


lay_in("interpreter.lm2", [
    # the assignment of a group fills the elements of an Array with one value too: an address is refused there by the same words
    ("""                                    i :size_t 0U
                                    while: i < length(filled) && flow = Interpreter\\flows\\next
""", """                                    i :size_t 0U
                                    if: Interpreter\\state_type_to_int\\pointered(state (held + at)\\type) != 0 && Interpreter\\state_type_to_int\\pointered(state each) = 0
                                        flow := Interpreter\\state_rule_to_int\\refuse(state "an address is not written into the elements of an Array")
                                    while: i < length(filled) && flow = Interpreter\\flows\\next
"""),
    # `p := u@`, the Array that a pointer points to: found by the name under `@`, never filled with its address
    ("""                    source :@byte Interpreter\\state_slot_to_ref_byte\\arrayed(state cells + 1U)
                    if: source = 0
                        source := Interpreter\\state_slot_to_ref_byte\\array_reached(state cells + 1U)
                    if: source != 0
""", """                    source :@byte Interpreter\\state_slot_to_ref_byte\\arrayed(state cells + 1U)
                    if: source = 0
                        source := Interpreter\\state_slot_to_ref_byte\\array_reached(state cells + 1U)
                    if: source = 0
                        source := Interpreter\\state_slot_to_ref_byte\\pointed(state cells + 1U)
                    if: source != 0
"""),
    ("""                    # the Array a call answers
                    if: Printer\\arena_place\\field(arena cells + 1U) = Printer\\field\\frame
                        outcome :int Interpreter\\state_slot_to_int\\computed(state cells + 1U)
                        if: outcome != Interpreter\\flows\\next
                            return: outcome
                        came :@StaticValue state\\answer
                        if: Interpreter\\state_type_to_ref_lmx\\element(state came\\type) != 0
                            return: Interpreter\\state_destination_source_to_int\\assigned(state record (cast: (@byte) (cast: (uintptr_t) came\\magnitude)))
                        ---
                    # one value: it fills every element that exists
                    valued :int Interpreter\\state_slot_to_int\\computed(state cells + 1U)
                    if: valued != Interpreter\\flows\\next
                        return: valued
""", """                    # the value is computed once, whatever node it is (a call, a sign, a sign with a depth `.(n)op`), and judged by what it answers: an Array is copied
                    # into the elements, one value fills every element that exists
                    valued :int Interpreter\\state_slot_to_int\\computed(state cells + 1U)
                    if: valued != Interpreter\\flows\\next
                        return: valued
                    came :@StaticValue state\\answer
                    pointee :@KernelLmx Interpreter\\state_type_to_ref_lmx\\behind(state came\\type)
                    if: pointee != 0 && Interpreter\\state_type_to_ref_lmx\\element(state pointee) != 0
                        if: came\\magnitude = 0ULL
                            return: Interpreter\\state_failure_to_int\\raised(state "a dereference of a null pointer")
                        return: Interpreter\\state_destination_source_to_int\\assigned(state record (cast: (@byte) (cast: (uintptr_t) came\\magnitude)))
                    if: Interpreter\\state_type_to_ref_lmx\\element(state came\\type) != 0
                        return: Interpreter\\state_destination_source_to_int\\assigned(state record (cast: (@byte) (cast: (uintptr_t) came\\magnitude)))
                    if: Interpreter\\state_type_to_int\\pointered(state came\\type) != 0 && Interpreter\\state_type_to_int\\pointered(state Interpreter\\state_type_to_ref_lmx\\element(state of_record)) = 0 && Interpreter\\state_type_to_int_library\\is(state came\\type) = 0
                        return: Interpreter\\state_rule_to_int\\refuse(state "an address is not written into the elements of an Array")
"""),
])
