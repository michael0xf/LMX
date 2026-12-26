# apply.py (f225, kernel 223, base commit b194e2387): the key of a name operation (the `[]char` operand of a sys operator, LMX_semantics 3.4)
# keeps the length it has as written (never a measure to the first zero byte), and a key with a zero byte is refused before the operator
# looks it up or registers it, with the words of sys.priority (sys.lm2:172). Ordinary data are not touched.
# Anchored blocks in interpreter.lm2; each new text is checked before its old text is required once. A second run changes nothing.
# Usage: python -I -B apply.py KERNEL_DIR   (KERNEL_DIR holds interpreter.lm2; the base 223 folder is never given here)
import os, sys

BLOCKS = [
    # 1. the binder of the actuals (state_callee_actuals_labels_to_int, the `else:` of a `[]char` input): a name key takes its written bytes at their length;
    #    a zero byte in a name key refuses the call; a key computed as an Array is checked the same way
    (r"""                                if: passed = 0 && Interpreter\state_group_position_to_int\typed_by_input(state callee\parent target) != 0
                                    passed := Interpreter\state_slot_to_ref_byte\written_text(state valued)
                                ---
                            if: flow = Interpreter\flows\next
                                if: passed != 0
                                    Interpreter\state_value_object_to_int\handed(state state\answer passed)
                                else:
                                    flow := Interpreter\state_slot_to_int\computed(state valued)
                                ---
""",
     r"""                                if: passed = 0 && Interpreter\state_group_position_to_int\typed_by_input(state callee\parent target) != 0
                                    passed := Interpreter\state_slot_to_ref_byte\written_text(state valued)
                                ---
                                # a name key (LMX_semantics 3.4): the `[]char` operand of a sys operator is the key whole, with the bytes it has as written; a key with a zero byte is refused before the operator looks it up or registers it
                                if: passed = 0 && of_sys != 0 && Interpreter\state_group_position_to_int\char_array(state callee\parent target) != 0
                                    keytype :@KernelLmx Interpreter\state_group_position_to_ref_lmx\input_array(state callee\parent target)
                                    passed := Interpreter\state_name_key_to_ref_byte\text_as_written(state valued keytype)
                                ---
                                if: passed != 0 && of_sys != 0 && Interpreter\state_group_position_to_int\char_array(state callee\parent target) != 0 && Interpreter\state_key_bytes_to_int\holds_zero(state (cast: (@KernelLmx) passed)) != 0
                                    flow := Interpreter\state_rule_to_int\refuse(state "sys.priority: no operation of two arguments is spelled so (LMX_semantics, expression priority)")
                                ---
                            if: flow = Interpreter\flows\next
                                if: passed != 0
                                    Interpreter\state_value_object_to_int\handed(state state\answer passed)
                                else:
                                    flow := Interpreter\state_slot_to_int\computed(state valued)
                                    # a key given as a computed Array (a call's answer) is refused by its bytes as a written key is
                                    if: flow = Interpreter\flows\next && of_sys != 0 && state\answer\type != 0 && state\answer\magnitude != 0ULL && Interpreter\state_group_position_to_int\char_array(state callee\parent target) != 0 && Interpreter\state_type_to_ref_lmx\element(state state\answer\type) = Literal\arena_spelled\system(arena "char") && Interpreter\state_key_bytes_to_int\holds_zero(state (cast: (@KernelLmx) (cast: (uintptr_t) state\answer\magnitude))) != 0
                                        flow := Interpreter\state_rule_to_int\refuse(state "sys.priority: no operation of two arguments is spelled so (LMX_semantics, expression priority)")
                                    ---
                                ---
"""),
    # 2. the predicate of a `[]char` input, beside typed_by_input (state_group_position_to_int)
    (r"""                return: 0
        ---
        state_group_position_to_ref_lmx:
""",
     r"""                return: 0
            # 1 where the input at position of group is an Array of char: its operand is then a name key of a sys operator (LMX_semantics 3.4)
            char_array:
                arena :@KernelArena state\arena
                type :@KernelLmx Interpreter\state_group_position_to_ref_lmx\input_array(state group position)
                if: type = 0 || Interpreter\state_type_to_ref_lmx\element(state type) != Literal\arena_spelled\system(arena "char")
                    return: 0
                return: 1
        ---
        state_group_position_to_ref_lmx:
"""),
    # 3. the two helpers of a name key, before state_code_slot_to_ref_ref
    (r"""        state_code_slot_to_ref_ref:
""",
     r"""        # A NAME KEY written as a text (LMX_semantics 3.4): an Array of keytype, the TYPE of the operand, that holds the bytes of the text at slot with the length the text has
        # (not a measure to its first zero byte). 0 where the cell at slot holds no text as written
        state_name_key_to_ref_byte:
            state :@InterpreterState
            slot :@@
            keytype :@KernelLmx
            return: @byte
            text_as_written:
                arena :@KernelArena state\arena
                if: keytype = 0 || Printer\arena_place\field(arena slot) = Printer\field\atom || slot@ = 0
                    return: 0
                held :@byte (cast: (@byte) slot@)
                holding :@KernelTypeFields (cast: (@KernelTypeFields) (Records\value\type_of(held))\storage)
                if: holding\family != Types\arena_to_ref_lmx\characters(arena)
                    return: 0
                text :@KernelLmx (cast: (@KernelLmx) held)
                return: Interpreter\state_type_source_count_to_ref_byte\filled(state keytype (cast: (@byte) text\storage) length(text))
        ---
        # the bytes of a name key (LMX_semantics 3.4): 1 where one of them is 0, which no key holds; the key's own length is counted, never a measure to its first zero byte
        state_key_bytes_to_int:
            state :@InterpreterState
            key :@KernelLmx
            return: int
            holds_zero:
                bytes :@char (cast: (@char) key\storage)
                count :size_t length(key)
                at :size_t 0U
                while: at < count
                    if: bytes[at] = 0
                        return: 1
                    at := at + 1U
                return: 0
        ---
        state_code_slot_to_ref_ref:
"""),
]

path = os.path.join(sys.argv[1], 'interpreter.lm2')
text = open(path, encoding='utf-8', newline='').read()
changed = 0
for number, (old, new) in enumerate(BLOCKS, 1):
    if text.count(new) >= 1:
        continue
    count = text.count(old)
    assert count == 1, f'block {number}: old text occurs {count} times, expected 1'
    text = text.replace(old, new)
    changed += 1
if changed == 0:
    print('already applied; nothing changed')
else:
    open(path, 'w', encoding='utf-8', newline='').write(text)
    print('applied', changed, 'of', len(BLOCKS), 'blocks to', path)
