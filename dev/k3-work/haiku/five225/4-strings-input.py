# apply_input.py (haiku, f225, kernel 223, base commit b194e2387): a text as written given to an owned `[]char` input of a method keeps the length of its record
# (LMX_semantics 3.4 and 12.1: the length of a literal is the length of its record, never a measure to the first zero byte). In the binder of the actuals
# (state_callee_actuals_labels_to_int, `handed`) the record of the literal is taken from written_text only when no other route took the actual, and only when the
# input takes that length (the same check as the place's own, Arrays array_shape_count_to_int\takes); any other actual keeps its route as before.
# Anchored blocks in interpreter.lm2; each new text is checked before its old text is required once. A second run changes nothing.
# Usage: python -I -B apply_input.py KERNEL_DIR   (KERNEL_DIR holds interpreter.lm2: a copy of the base 223 or of the combined interpreter, never the base folder itself)
import os, sys

OLD = r"""                            if: flow = Interpreter\flows\next
                                if: passed != 0
                                    Interpreter\state_value_object_to_int\handed(state state\answer passed)
"""

NEW = r"""                                # a text as written given to a `[]char` input (LMX_semantics 3.4): the record of the literal is the Array the input takes, with the length the record has,
                                # so a zero byte inside it is a byte and not an end; only an input that is its own Array (not `@`) and takes that length. Any other actual keeps its route
                                if: passed = 0
                                    text_input :@KernelLmx Interpreter\state_group_position_to_ref_lmx\input_array(state callee\parent target)
                                    if: text_input != 0 && Interpreter\state_type_to_ref_lmx\behind(state text_input) = 0 && Interpreter\state_type_to_ref_lmx\element(state text_input) = Literal\arena_spelled\system(arena "char")
                                        passed := Interpreter\state_slot_to_ref_byte\written_text(state valued)
                                        if: passed != 0 && Arrays\array_shape_count_to_int\takes(arena Interpreter\state_type_to_ref_lmx\shape(state text_input) length((cast: (@KernelLmx) passed))) = 0
                                            passed := 0
                                        ---
                                    ---
                                ---
                            if: flow = Interpreter\flows\next
                                if: passed != 0
                                    Interpreter\state_value_object_to_int\handed(state state\answer passed)
"""

BLOCKS = [(OLD, NEW)]


def parentheses_balanced(block):
    # every code line of the block has as many ( as ) (a comment after # is not code)
    for line in block.split('\n'):
        code = line.split('#', 1)[0]
        if code.count('(') != code.count(')'):
            return False
    return True


if len(sys.argv) != 2:
    sys.exit('usage: python -I -B apply_input.py KERNEL_DIR')
path = os.path.join(sys.argv[1], 'interpreter.lm2')
text = open(path, encoding='utf-8', newline='').read()
changed = 0
for number, (old, new) in enumerate(BLOCKS, 1):
    assert parentheses_balanced(new), f'block {number}: unbalanced parentheses in a code line'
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
