#!/usr/bin/env python3
# nine/group-pointer (examples, 25 December 2026; over 211). `S :@ (field :int 10 ...)` is a pointer to the written anonymous Structure: the place is given
# the address of that group and the pointer TYPE of its description, as `@Model` gives for a Structure with a name. Usage: apply.py KERNELFOLDER
import pathlib, sys

where = pathlib.Path(sys.argv[1]) / "interpreter.lm2"
text = open(where, newline="").read()

old = "                    flow := Interpreter\\state_slot_to_int\\computed(state (cast: (@@) holder\\storage) + 2U)\n                else:\n"
new = """                    value_at :@@ (cast: (@@) holder\\storage) + 2U
                    if: Builder\\list_place_to_int\\cell(state\\list value_at) = Builder\\cells\\block && length((cast: (@KernelLmx) value_at@)) > 1U && Printer\\arena_name_word\\equals(arena head "@") != 0
                        walking :@WalkState Interpreter\\state_to_ref_WalkState\\asked(state)
                        if: walking = 0
                            return: Interpreter\\flows\\memory
                        aimed :@KernelLmx Builder\\arena_type_count\\pointers(arena Walk\\state_owner_to_ref_lmx\\described(walking (cast: (@KernelLmx) value_at@)) 1U 0)
                        if: aimed = 0
                            return: Interpreter\\flows\\memory
                        written_at :@StaticValue state\\answer
                        written_at\\state := Static\\states\\known
                        written_at\\negative := 0
                        written_at\\floating := 0
                        written_at\\exponent := 0
                        written_at\\type := aimed
                        written_at\\magnitude := (cast: (ulonglong) (cast: (uintptr_t) value_at@))
                        type := aimed
                        flow := Interpreter\\flows\\next
                    else:
                        flow := Interpreter\\state_slot_to_int\\computed(state value_at)
                else:
"""
assert text.count(old) == 1, text.count(old)
text = text.replace(old, new)
open(where, "w", newline="").write(text)
