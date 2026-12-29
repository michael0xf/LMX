#!/usr/bin/env python3
# A REFERENCE ADMITS A STRUCTURE BY ONE CHECK (opus, 29 December, for 232; LMX_semantics 9.1.2): the interpreter asked the Model route (`modeled`) at a
# declaration only, so `p := @Other` and an element of a written list refused what the declaration took. Every consumer of a pointer value now asks the route the
# declaration asks: a store into a place or an element, a pointer result. What the reader of the place does not find in the Structure
# is refused where it is read, as for a declaration (the fields are matched by name at the reads). Over opus/base232. Usage: apply.py KERNELFOLDER
import pathlib, sys


def lay_in(name, pairs):
    p = pathlib.Path(sys.argv[1]) / name
    t = open(p, newline="").read()
    crlf = "\r\n" in t
    if crlf:
        t = t.replace("\r\n", "\n")
    for old, new, times in pairs:
        assert t.count(old) == times, (name, old[:120], t.count(old))
        t = t.replace(old, new)
    if crlf:
        t = t.replace("\n", "\r\n")
    open(p, "w", newline="").write(t)


lay_in("interpreter.lm2", [
    # a store into a place or an element. The first test of a record keeps refusing: it stands on the way of an input of a method that a letter calls, where a
    # Structure the input's admission refused must not be taken, so that the asker hears `undelivered` (row model_input)
    ("""Interpreter\\state_type_type_to_int\\passes(state type value\\type) = 0 && value\\magnitude != 0ULL)
                        return: Interpreter\\state_rule_to_int\\refuse(""",
     """Interpreter\\state_type_type_to_int\\passes(state type value\\type) = 0 && Interpreter\\state_type_value_to_int_route\\modeled(state type value) = 0 && value\\magnitude != 0ULL)
                        return: Interpreter\\state_rule_to_int\\refuse(""", 1),
    # a pointer result
    ("""Interpreter\\state_type_type_to_int\\passes(state type result\\type) = 0 && result\\magnitude != 0ULL""",
     """Interpreter\\state_type_type_to_int\\passes(state type result\\type) = 0 && Interpreter\\state_type_value_to_int_route\\modeled(state type result) = 0 && result\\magnitude != 0ULL""", 1),
])
print("laid: one admission of a compatible Structure at every consumer of a pointer value")
