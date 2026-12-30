#!/usr/bin/env python3
# `sys.resize(Free\items, 3)` and `sys.reserve(Free\items, 8U)` by a letter (mac-opus, 29 December): an Array given to an input that takes a node (`@KernelLmx`,
# `lmx`) was refused («a place of this TYPE is not interpreted yet»); it is passed as its node, as the compiled program passes it. And `sys.resize` of an Array
# under `immutable` is refused in the words of 9.3.2 before the method runs (its body would end the program by c.abort); `sys.reserve` changes neither the length
# nor the values and takes it. Over the parts of 234 over 233M (ORDER-234, tree f49). Usage: apply.py KERNELFOLDER/kernel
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

swap(r'''                state\received_count := kept_received
                if: flow = Interpreter\flows\next
                    if: holds_code != 0
                        Interpreter\state_frame_to_int\entered_block(state)
''', r'''                state\received_count := kept_received
                # `sys.resize` of an immutable Array refuses in words before the method runs (LMX_semantics 9.3.2)
                if: flow = Interpreter\flows\next && of_sys != 0 && sys_group != 0 && Printer\arena_name_word\equals(arena sys_group "resize") != 0
                    operand_at :size_t (cast: (size_t) (arena_first != 0))
                    if: operand_at < inputs && present[operand_at] != 0
                        operand_given :@StaticValue state\values + from + operand_at
                        operand_node :@KernelLmx (cast: (@KernelLmx) (cast: (uintptr_t) operand_given\magnitude))
                        if: operand_node != 0 && ModifierMarks\arena_word_node_to_int\under(arena ModifierMarks\words\immutable_word operand_node) != 0
                            flow := Interpreter\state_rule_to_int\refuse(state "the place is immutable: nothing writes it (LMX_semantics 9.3.2)")
                if: flow = Interpreter\flows\next
                    if: holds_code != 0
                        Interpreter\state_frame_to_int\entered_block(state)
''')

if crlf:
    t = t.replace("\n", "\r\n")
open(p, "w", newline="").write(t)
print("laid: an Array given to a node input is its node; sys.resize of an immutable Array is refused in words")
