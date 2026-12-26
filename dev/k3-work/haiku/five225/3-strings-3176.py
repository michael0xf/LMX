# apply.py (coder, 26 December 2026): the length of a written text that is the record of a literal (LMX_semantics 3.4, 12.1) is the record's own length
# where `given` (interpreter.lm2, state_type_slot_object_to_int) fills an Array of char from a text: a declaration `k :[]char "a\0b"` or a return of a text.
# The cell at slot holds the record whose storage is the text's address; then the length is length(record), a zero byte inside is a byte. A C text
# with no record is measured to its first zero byte as before. The place of a text handed to an input (state_type_value_to_ref_byte_handed) is NOT changed:
# it holds only the address of the text (StaticValue), so no record length is there to take.
# Anchored blocks: each new text is checked before its old text is required once. A second run changes nothing.
# Usage: python apply.py PATH/TO/lmx-dev/kernel-3/kernel
import os, sys

OLD = r"""                            text :@char (cast: (@char) (cast: (uintptr_t) answer\magnitude))
                            object@ := Interpreter\state_type_source_count_to_ref_byte\filled(state type (cast: (@byte) text) Memory\text\measure(text))
"""

NEW = r"""                            text :@char (cast: (@char) (cast: (uintptr_t) answer\magnitude))
                            # the length of a literal is the length of its record (LMX_semantics 3.4 and 12.1): where the cell at slot holds the record whose storage is this text,
                            # a zero byte inside it is a byte, not an end; a C text has no record and is measured to its first zero byte, as before
                            count :size_t 0U
                            recorded :int 0
                            if: slot@ != 0
                                literal :@KernelLmx (cast: (@KernelLmx) slot@)
                                if: (cast: (ulonglong) (cast: (uintptr_t) literal\storage)) = answer\magnitude
                                    count := length(literal)
                                    recorded := 1
                            if: recorded = 0
                                count := Memory\text\measure(text)
                            object@ := Interpreter\state_type_source_count_to_ref_byte\filled(state type (cast: (@byte) text) count)
"""

BLOCKS = [(OLD, NEW)]


def parentheses_balanced(block):
    # every code line of the block has as many ( as ) (a comment after # is not code)
    for line in block.split('\n'):
        code = line.split('#', 1)[0]
        if code.count('(') != code.count(')'):
            return False
    return True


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
