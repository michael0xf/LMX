#!/usr/bin/env python3
# The first of two halves (lays on the kernel of 233 or later; the refusal under `immutable` is apply_immutable.py):
# `sys.resize(Free\items, 3)` and `sys.reserve(Free\items, 8U)` by a letter (mac-opus, 29 December): an Array given to an input that takes a node (`@KernelLmx`,
# `lmx`) was refused («a place of this TYPE is not interpreted yet»); it is passed as its node, as the compiled program passes it. No method is named.
# Usage: apply.py KERNELFOLDER/kernel
import pathlib, sys

p = pathlib.Path(sys.argv[1]) / "interpreter.lm2"
t = open(p, newline="").read()
crlf = "\r\n" in t
t = t.replace("\r\n", "\n")


def swap(old, new):
    global t
    assert t.count(old) == 1, (old[:160], t.count(old))
    t = t.replace(old, new)


swap(r'''                    if: Interpreter\state_type_to_int\pointered(state type) != 0
                        wanted_record :@KernelTypeFields (cast: (@KernelTypeFields) type\storage)
''', r'''                    if: Interpreter\state_type_to_int\pointered(state type) != 0
                        # an Array given where a node is taken (`@KernelLmx`, `lmx`: `sys.resize`, `sys.reserve`) is its node
                        if: Interpreter\state_type_to_int\header(state type) != 0
                            node_at :uintptr_t (cast: (uintptr_t) value\magnitude)
                            return: Records\arena_description_source\write(arena type @node_at)
                        wanted_record :@KernelTypeFields (cast: (@KernelTypeFields) type\storage)
''')

swap(r'''                                if: passed = 0 && Interpreter\state_group_position_to_ref_lmx\input_array(state callee\parent target) != 0
                                    passed := Interpreter\state_slot_to_ref_byte\array_reached(state valued)
''', r'''                                # an input that takes a node takes an Array reached by a path too: a name is taken above by `arrayed`
                                if: passed = 0 && (Interpreter\state_group_position_to_ref_lmx\input_array(state callee\parent target) != 0 || Interpreter\state_type_to_int\header(state Interpreter\state_group_position_to_ref_lmx\input_type(state callee\parent target)) != 0)
                                    passed := Interpreter\state_slot_to_ref_byte\array_reached(state valued)
''')

if crlf:
    t = t.replace("\n", "\r\n")
open(p, "w", newline="").write(t)
print("laid: an Array given to a node input is its node")
