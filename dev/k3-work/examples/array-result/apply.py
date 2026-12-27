#!/usr/bin/env python3
# `return: a@` for `[]T` where `a :@[]T` (examples, 26 December 2026; mac-opus): the dereference of a pointer to an Array is that Array, and `return: a` was already taken on both roads; `a@` was
# refused («an Array result from a value that is no Array»). Over 224 (a705e6c4e). Usage: apply.py KERNELFOLDER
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


lay("walk.lm2", """                        if: result_listed != 0
                            state\\ret_done := 1
                            returned_name :@KernelLmx 0
""", """                        if: result_listed != 0
                            state\\ret_done := 1
                            # `a@` of a pointer to an Array is that Array: it is read and written as the name is
                            if: Printer\\arena_place\\field(arena inner) = Printer\\field\\frame && Printer\\arena_name_word\\equals(arena Names\\arena_slot\\lookup(arena inner) "var@") != 0
                                signed_over :@KernelLmx (cast: (@KernelLmx) inner@)
                                if: length(signed_over) = 1U && Walk\\state_array_name_to_int\\declared(state (cast: (@@) signed_over\\storage)) = 2
                                    inner := (cast: (@@) signed_over\\storage)
                            returned_name :@KernelLmx 0
""")

lay("interpreter.lm2", """                source :@byte Interpreter\\state_slot_to_ref_byte\\arrayed(state slot)
                if: source = 0 && Printer\\arena_place\\field(arena slot) = Printer\\field\\frame && Printer\\arena_name_word\\equals(arena Names\\arena_slot\\lookup(arena slot) "\\\\") != 0
""", """                source :@byte Interpreter\\state_slot_to_ref_byte\\arrayed(state slot)
                if: source = 0
                    source := Interpreter\\state_slot_to_ref_byte\\pointed(state slot)
                if: source = 0 && Printer\\arena_place\\field(arena slot) = Printer\\field\\frame && Printer\\arena_name_word\\equals(arena Names\\arena_slot\\lookup(arena slot) "\\\\") != 0
""")

lay("interpreter.lm2", """            arrayed:
                arena :@KernelArena state\\arena
""", """            # `a@` where the name is a pointer to an Array: that Array; 0 otherwise
            pointed:
                arena :@KernelArena state\\arena
                if: Printer\\arena_place\\field(arena slot) != Printer\\field\\frame || Printer\\arena_name_word\\equals(arena Names\\arena_slot\\lookup(arena slot) "var@") = 0
                    return: 0
                over :@KernelLmx (cast: (@KernelLmx) slot@)
                if: length(over) != 1U
                    return: 0
                operand :@@ (cast: (@@) over\\storage)
                named :@KernelLmx Names\\arena_slot\\lookup(arena operand)
                if: named = 0 || Printer\\arena_place\\field(arena operand) != Printer\\field\\atom
                    return: 0
                if: Interpreter\\state_name_to_int\\selected(state named) != Interpreter\\flows\\next
                    return: 0
                found :@@ Interpreter\\state_name_to_ref_ref\\visible(state named)
                if: found = 0
                    return: 0
                pointee :@KernelLmx Interpreter\\state_type_to_ref_lmx\\behind(state Records\\value\\type_of((cast: (@byte) found@)))
                if: pointee = 0 || Interpreter\\state_type_to_ref_lmx\\element(state pointee) = 0
                    return: 0
                return: (cast: (@byte) ((cast: (@@) found@))[0])
            arrayed:
                arena :@KernelArena state\\arena
""")

for name, text in texts.items():
    open(folder / name, "w", newline="").write(text)
