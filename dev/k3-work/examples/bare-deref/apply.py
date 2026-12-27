#!/usr/bin/env python3
# The interpreter read the TYPE «behind» what a bare `@` points at without asking whether a record lies there: `p@` of an Array passed as `@` (the pointer holds its bytes) read the word
# before the bytes and died with signal 11 (opus, 27 December: a crash is worse than a missing form). Only a record that the arena holds is read; else said by words. The right answer
# (3, as compiled) is 228: on this road the bare `@` of an Array holds its bytes, not its record. Usage: apply.py KERNELFOLDER
import pathlib, sys

p = pathlib.Path(sys.argv[1]) / "interpreter.lm2"
t = open(p, newline="").read()
crlf = "\r\n" in t
if crlf:
    t = t.replace("\r\n", "\n")
old = """                state\\target := pointee
                if: pointed_type != 0 && (Static\\arena_type_to_int\\scalar(arena pointed_type) != 0 || Interpreter\\state_type_to_int\\pointered(state pointed_type) != 0)
                    state\\aimed_type := pointed_type
                return: Interpreter\\flows\\next
"""
new = """                state\\target := pointee
                if: pointed_type != 0 && (Static\\arena_type_to_int\\scalar(arena pointed_type) != 0 || Interpreter\\state_type_to_int\\pointered(state pointed_type) != 0)
                    state\\aimed_type := pointed_type
                # a bare `@` tells no TYPE of what lies behind: only a record the arena holds can be read
                if: state\\aimed_type = 0 && answer\\type = Types\\arena_to_ref_lmx\\pointer(arena) && Arena\\arena_address\\held_record(arena, pointee) = 0
                    return: Interpreter\\state_rule_to_int\\refuse(state "a value behind a bare `@` that is no record of the arena is not interpreted yet")
                return: Interpreter\\flows\\next
"""
assert t.count(old) == 1, t.count(old)
t = t.replace(old, new)
if crlf:
    t = t.replace("\n", "\r\n")
open(p, "w", newline="").write(t)
