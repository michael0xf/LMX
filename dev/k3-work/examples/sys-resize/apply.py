#!/usr/bin/env python3
# Lays on the kernel of 233 or later. The refusal under `immutable` needs nothing here: the body of `sys.resize` asks its place itself (sys.lm2, with the
# immutable parts of 234), and both roads refuse (opus, 2 January: no special case by a method's name).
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


# an input written `@KernelLmx` or `lmx` takes a node; its TYPE cannot be asked (`typed` knows no `@KernelLmx`), its written word can
swap(r'''            pointer_input:
                arena :@KernelArena state\arena
''', r'''            node_input:
                arena :@KernelArena state\arena
                cells :@@ (cast: (@@) group\storage)
                seen :size_t 0U
                at :size_t 0U
                while: at < length(group)
                    if: Builder\list_place_to_int\cell(state\list cells + at) = Builder\cells\declaration
                        if: Interpreter\state_group_label_marker_to_int\is_type(state group Names\arena_slot\lookup(arena cells + at)) = 0
                            if: seen = position
                                declared :@KernelLmx 0
                                head :@KernelLmx Builder\arena_place_declared_to_ref_lmx\head(arena cells + at @declared)
                                if: head = 0
                                    return: 0
                                return: (cast: (int) (Printer\arena_name_word\equals(arena head "@KernelLmx") != 0 || Printer\arena_name_word\equals(arena head "lmx") != 0))
                            seen := seen + 1U
                        ---
                    at := at + 1U
                return: 0
            pointer_input:
                arena :@KernelArena state\arena
''')

# the input is declared `@KernelLmx` and takes the address handed without a TYPE of its own (an Array by its node, a written group)
swap(r'''                if: type = 0
                    return: 0
                if: value\type = Types\arena_to_ref_lmx\expression_size(arena)
''', r'''                if: type = 0
                    return: 0
                if: value\type = Types\arena_to_ref_lmx\pointer(arena) && Interpreter\state_type_to_int\header(state type) != 0
                    node_at :uintptr_t (cast: (uintptr_t) value\magnitude)
                    return: Records\arena_description_source\write(arena type @node_at)
                if: value\type = Types\arena_to_ref_lmx\expression_size(arena)
''')

swap(r'''                            if: flow = Interpreter\flows\next
                                # a written group given to an input is data:''', r'''                            # an input that takes a node is given an Array, named or reached by a path, as the address of its node
                            as_node :int 0
                            if: flow = Interpreter\flows\next && Interpreter\state_group_position_to_int\node_input(state callee\parent target) != 0
                                if: passed = 0
                                    passed := Interpreter\state_slot_to_ref_byte\array_reached(state valued)
                                if: passed != 0 && Interpreter\state_type_to_ref_lmx\element(state Records\value\type_of(passed)) != 0
                                    as_node := 1
                            if: flow = Interpreter\flows\next
                                # a written group given to an input is data:''')

swap(r'''                                if: passed != 0
                                    Interpreter\state_value_object_to_int\handed(state state\answer passed)
''', r'''                                if: passed != 0
                                    if: as_node != 0
                                        node_address :@StaticValue state\answer
                                        node_address\state := Static\states\known
                                        node_address\negative := 0
                                        node_address\floating := 0
                                        node_address\exponent := 0
                                        node_address\type := Types\arena_to_ref_lmx\pointer(arena)
                                        node_address\magnitude := (cast: (ulonglong) (cast: (uintptr_t) passed))
                                    else:
                                        Interpreter\state_value_object_to_int\handed(state state\answer passed)
''')

if crlf:
    t = t.replace("\n", "\r\n")
open(p, "w", newline="").write(t)
print("laid: an Array given to a node input is the address of its node")
