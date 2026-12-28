#!/usr/bin/env python3
# A POINTER TO AN ARRAY STAYS A POINTER UNDER A SIGN (mac-opus, 28 December): the signs over whole Arrays took the name of `@[]T` for the Array it points to, so
# `u = @a` and `u != 0` of the interpreter compared elements instead of addresses (row interpreter_array_forms, case 10). The translator already asks the TYPE
# that is written: a pointer is no Array operand. The interpreter now asks the same: only a name that itself names an Array gives the Array.
# Base: 231 (dev/k3-work/opus/base231). Usage: apply.py KERNELFOLDER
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


OWN = """            # the Array that the name at slot itself names; 0 for every other name, a pointer to an Array too: a sign takes such a name as the address it holds
            own:
                arena :@KernelArena state\\arena
                named :@KernelLmx Names\\arena_slot\\lookup(arena slot)
                if: named = 0 || (Printer\\arena_place\\field(arena slot) != Printer\\field\\atom && (Records\\value\\type_of((cast: (@byte) slot@)) != Types\\arena_to_ref_lmx\\name(arena)))
                    return: 0
                if: Interpreter\\state_name_to_int\\selected(state named) != Interpreter\\flows\\next
                    return: 0
                found :@@ Interpreter\\state_name_to_ref_ref\\visible(state named)
                if: found = 0
                    return: 0
                if: Interpreter\\state_type_to_ref_lmx\\element(state Records\\value\\type_of((cast: (@byte) found@))) = 0
                    return: 0
                return: (cast: (@byte) found@)
            arrayed:
                arena :@KernelArena state\\arena
                named :@KernelLmx Names\\arena_slot\\lookup(arena slot)
"""

lay_in("interpreter.lm2", [
    ("""            arrayed:
                arena :@KernelArena state\\arena
                named :@KernelLmx Names\\arena_slot\\lookup(arena slot)
""", OWN),
    ("""            # an operand of a sign over Arrays: the name of an Array gives the Array itself, not the address a sign over scalars would take
            evaluated:
                object :@byte Interpreter\\state_slot_to_ref_byte\\arrayed(state slot)
""", """            # an operand of a sign over Arrays: the name of an Array gives the Array itself, not the address a sign over scalars would take; the name of a pointer
            # to an Array gives the address it holds, as under every sign
            evaluated:
                object :@byte Interpreter\\state_slot_to_ref_byte\\own(state slot)
"""),
])
