#!/usr/bin/env python3
# A read through a pointer of a field that the Model states without a value (`x :int`; s1414/01a,01b, s1419/01a,01b): the translator refused «a field with no value behind a pointer»
# though only the TYPE is wanted; the interpreter answers. The value is now found by name while the program runs, with the Model's TYPE (the way of bare-local), for a numeric field
# that is read, not written. Base: join227. Usage: apply.py KERNELFOLDER
import pathlib, sys

p = pathlib.Path(sys.argv[1]) / "walk.lm2"
t = open(p, newline="").read()
crlf = "\r\n" in t
if crlf:
    t = t.replace("\r\n", "\n")
old = """                Walk\\state_container_limit_into_to_int\\scan(state model (cast: (size_t) -1) @met)
                if: met\\hits != 1 || met\\unknown != 0 || met\\type = 0 || Walk\\arena_place_to_int\\unwritable(arena met\\cell) != 0
                    state\\wanted := member
                    return: Walk\\state_form_to_int\\note(state "a field with no value behind a pointer" 0)
"""
new = """                Walk\\state_container_limit_into_to_int\\scan(state model (cast: (size_t) -1) @met)
                # the Model states the field without a value: a read finds it by name in what the pointer holds, with the Model's TYPE (LMX_semantics :1416, what `satisfies` checks)
                if: met\\hits = 1 && met\\unknown = 0 && met\\type != 0 && slot != state\\left_slot && Walk\\arena_place_to_int\\unwritable(arena met\\cell) != 0
                    if: Walk\\state_type_number_to_int\\number_kind(state met\\type) != 0
                        state\\wanted := member
                        return: Walk\\state_holder_type_text_to_int_stated\\written(state holder met\\type text)
                if: met\\hits != 1 || met\\unknown != 0 || met\\type = 0 || Walk\\arena_place_to_int\\unwritable(arena met\\cell) != 0
                    state\\wanted := member
                    return: Walk\\state_form_to_int\\note(state "a field with no value behind a pointer" 0)
"""
assert t.count(old) == 1, t.count(old)
t = t.replace(old, new)
if crlf:
    t = t.replace("\n", "\r\n")
open(p, "w", newline="").write(t)
