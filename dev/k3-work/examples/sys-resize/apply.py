#!/usr/bin/env python3
# The first of two halves (lays on the kernel of 233 or later; the refusal under `immutable` is apply_immutable.py):
# `sys.resize(Free\items, 3)` and `sys.reserve(Free\items, 8U)` by a letter (mac-opus, 29 December). An input that takes a node (`@KernelLmx`, `lmx`) is given an
# Array by the address of its node, as a pointer — as the compiled program passes it and as a written group is already handed. Before, the Array went as a value,
# which such an input cannot hold (a name: «a place of this TYPE is not interpreted yet»), and a path was computed as an ordinary value. No method is named.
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


# the TYPE of an input as its declaration's record holds it, `@` and all: `input_type` reads it by the head word, which for `operand :@KernelLmx` is `KernelLmx`
swap(r'''            input_array:
                arena :@KernelArena state\arena
''', r'''            input_written:
                arena :@KernelArena state\arena
                cells :@@ (cast: (@@) group\storage)
                seen :size_t 0U
                at :size_t 0U
                while: at < length(group)
                    if: Builder\list_place_to_int\cell(state\list cells + at) = Builder\cells\declaration
                        if: Interpreter\state_group_label_marker_to_int\is_type(state group Names\arena_slot\lookup(arena cells + at)) = 0
                            if: seen = position
                                of_record :@KernelLmx Records\value\type_of((cast: (@byte) (cells + at)@))
                                if: of_record = 0
                                    return: 0
                                written_as :@KernelTypeFields (cast: (@KernelTypeFields) of_record\storage)
                                if: written_as\family = Types\arena_to_ref_lmx\absent_size(arena)
                                    return: (cast: (@KernelLmx) (written_as\target)@)
                                return: of_record
                            seen := seen + 1U
                        ---
                    at := at + 1U
                return: 0
            input_array:
                arena :@KernelArena state\arena
''')

swap(r'''                            if: flow = Interpreter\flows\next
                                # a written group given to an input is data:''', r'''                            # an input that takes a node is given an Array, named or reached by a path, as the address of its node
                            as_node :int 0
                            if: flow = Interpreter\flows\next && Interpreter\state_type_to_int\header(state Interpreter\state_group_position_to_ref_lmx\input_written(state callee\parent target)) != 0
                                if: passed = 0
                                    passed := Interpreter\state_slot_to_ref_byte\array_reached(state valued)
                                if: passed != 0 && Interpreter\state_type_to_ref_lmx\element(state Records\value\type_of(passed)) != 0
                                    as_node := 1
                            if: flow = Interpreter\flows\next
                                # a written group given to an input is data:''')

swap(r'''                                if: passed != 0
                                    Interpreter\state_value_object_to_int\handed(state state\answer passed)
''', r'''                                if: passed != 0 && as_node != 0
                                    node_address :@StaticValue state\answer
                                    node_address\state := Static\states\known
                                    node_address\negative := 0
                                    node_address\floating := 0
                                    node_address\exponent := 0
                                    node_address\type := Types\arena_to_ref_lmx\pointer(arena)
                                    node_address\magnitude := (cast: (ulonglong) (cast: (uintptr_t) passed))
                                if: passed != 0 && as_node = 0
                                    Interpreter\state_value_object_to_int\handed(state state\answer passed)
''')

if crlf:
    t = t.replace("\n", "\r\n")
open(p, "w", newline="").write(t)
print("laid: an Array given to a node input is the address of its node")
