#!/usr/bin/env python3
# `u@` OF A POINTER TO AN ARRAY IS THAT ARRAY UNDER A SIGN (opus, 28 December, for 232): `ptr@` is the dereference (LMX_semantics :2287) and an Array reached by an
# explicit pointer takes part by its element TYPE (OPERATOR_DEPTH :109). The translator refused `u@` as "a suffix operator applied to a whole Array"; the interpreter
# evaluated it as a value of no Array TYPE. The translator writes the pointer's name for it, as it does in `return: u@`; an extent that is not written is refused as
# for every Array of a computed length. Over 231 with array-mend-231 (and mac-numbers' sliceops). Usage: apply.py KERNELFOLDER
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


lay_in("walk.lm2", [
    # the Array TYPE behind `u@`: the TYPE that the pointer place points to
    ("""                field :int Printer\\arena_place\\field(arena slot)
                if: field = Printer\\field\\atom
                    state\\wanted := Names\\arena_slot\\lookup(arena slot)
                    state\\found := 0
                    if: state\\wanted != 0 && Walk\\state_to_int\\find(state) = 1
                        made := state\\found
                if: field = Printer\\field\\frame
                    shown :@WalkType Walk\\state_to_ref_type\\cell(state)
""", """                field :int Printer\\arena_place\\field(arena slot)
                if: field = Printer\\field\\atom
                    state\\wanted := Names\\arena_slot\\lookup(arena slot)
                    state\\found := 0
                    if: state\\wanted != 0 && Walk\\state_to_int\\find(state) = 1
                        made := state\\found
                # `u@` of a name declared as a pointer place to an Array: the Array TYPE behind the declared one (the value of such a name is typed as the Array's already)
                pointed_at :@@ Walk\\state_mapped_body_to_ref_ref\\dereferenced(state slot)
                behind :int 0
                if: pointed_at != slot && Walk\\state_array_name_to_int\\declared(state pointed_at) = 2
                    behind := 1
                    state\\wanted := Names\\arena_slot\\lookup(arena pointed_at)
                    state\\found := 0
                    if: state\\wanted != 0 && Walk\\state_to_int\\find(state) = 1 && state\\found != 0
                        made := state\\found
                        if: Walk\\arena_type_to_int\\pointer(arena made) != 0
                            made := Walk\\arena_type_to_ref_lmx\\target(arena made)
                if: field = Printer\\field\\frame && behind = 0
                    shown :@WalkType Walk\\state_to_ref_type\\cell(state)
"""),
    ("""        state_mapped_body_to_ref_ref:
            state :@WalkState
            slot :@@
            return: @@
""", """        state_mapped_body_to_ref_ref:
            state :@WalkState
            slot :@@
            return: @@
            # the operand under `@` after it, slot itself where it is no dereference: an Array operand that is `u@` is written by the name of the pointer, which
            # is the Array in C
            dereferenced:
                arena :@KernelArena state\\arena
                if: Printer\\arena_place\\field(arena slot) != Printer\\field\\frame || Printer\\arena_name_word\\equals(arena Names\\arena_slot\\lookup(arena slot) "var@") = 0
                    return: slot
                over :@KernelLmx (cast: (@KernelLmx) slot@)
                if: over = 0 || length(over) != 1U
                    return: slot
                return: (cast: (@@) over\\storage)
"""),
    # the element text of an Array operand: the pointer's name for `u@`
    ("""                    said :int Walk\\state_slot_text_to_int\\node(state slot text)
                    if: said != 0
                        return: said
                    if: LowerOut\\text_word_to_int\\add(text "\\\\storage))[") != 0 || LowerOut\\text_bytes_count_to_int\\add(text index\\bytes index\\used) != 0 || LowerOut\\text_char_to_int\\put(text ']') != 0
""", """                    said :int Walk\\state_slot_text_to_int\\node(state Walk\\state_mapped_body_to_ref_ref\\dereferenced(state slot) text)
                    if: said != 0
                        return: said
                    if: LowerOut\\text_word_to_int\\add(text "\\\\storage))[") != 0 || LowerOut\\text_bytes_count_to_int\\add(text index\\bytes index\\used) != 0 || LowerOut\\text_char_to_int\\put(text ']') != 0
"""),
    # the operands of the matrix product
    ("""                    said :int Walk\\state_slot_text_to_int\\node(state cells + operand text)
                    if: said != 0
                        return: said
                    if: LowerOut\\text_word_to_int\\add(text "\\\\storage)\\n") != 0
""", """                    said :int Walk\\state_slot_text_to_int\\node(state Walk\\state_mapped_body_to_ref_ref\\dereferenced(state cells + operand) text)
                    if: said != 0
                        return: said
                    if: LowerOut\\text_word_to_int\\add(text "\\\\storage)\\n") != 0
"""),
])

lay_in("interpreter.lm2", [
    ("""            # to an Array gives the address it holds, as under every sign
            evaluated:
                object :@byte Interpreter\\state_slot_to_ref_byte\\own(state slot)
""", """            # to an Array gives the address it holds, as under every sign; `u@` of that name gives the Array it points to (OPERATOR_DEPTH :109)
            evaluated:
                object :@byte Interpreter\\state_slot_to_ref_byte\\own(state slot)
                if: object = 0
                    object := Interpreter\\state_slot_to_ref_byte\\pointed(state slot)
                # `S\\field@` of a field that points to an Array
                arena :@KernelArena state\\arena
                if: object = 0 && Printer\\arena_place\\field(arena slot) = Printer\\field\\frame && Printer\\arena_name_word\\equals(arena Names\\arena_slot\\lookup(arena slot) "\\\\") != 0
                    whole :@KernelLmx (cast: (@KernelLmx) slot@)
                    if: length(whole) >= 2U
                        last :@@ (cast: (@@) whole\\storage) + (length(whole) - 1U)
                        if: Printer\\arena_place\\field(arena last) = Printer\\field\\frame && Printer\\arena_name_word\\equals(arena Names\\arena_slot\\lookup(arena last) "var@") != 0
                            object := Interpreter\\state_slot_to_ref_byte\\array_reached(state slot)
"""),
])
