# apply_entry.py (225, kernel 225 base): the entry wrapper of a method that a pointer to a signature calls names an Array formal by its header name, lm_in_<name>.
# Before, the call of the method and the lexical graph root of the entry wrote the LMX name, which the wrapper does not declare (TinyCC: 's' undeclared).
# Three anchored blocks in walk.lm2: the argument list of the entry call (state_entry_text_to_int, block), the lexical part (the root of the graph), its line.
# Usage: python apply_entry.py PATH/TO/a/folder/that/holds/walk.lm2
import os, sys

A_OLD = r'''                    if: LowerOut\text_name_to_int\add(call place_entry\name) != 0
                        return: 2
                    count := count + 1U
'''
A_NEW = r'''                    # an Array formal is given by its header name, lm_in_<name> (the header writes it so; the method takes the given Array)
                    array_formal :@KernelLmx 0
                    if: place_entry\head = 0
                        array_formal := Walk\state_formal_to_ref_lmx\declared(state place_entry\cell)
                    if: array_formal != 0 && Walk\arena_type_to_int\array(arena array_formal) != 0 && Walk\arena_type_to_int\pointer(arena array_formal) = 0 && LowerOut\text_word_to_int\add(call "lm_in_") != 0
                        return: 2
                    if: LowerOut\text_name_to_int\add(call place_entry\name) != 0
                        return: 2
                    count := count + 1U
'''

C_OLD = r'''                    # the entry is written from the root (`state\group` is 0 in it): its reads and the mark of its call go from there, and the mark hands the method its owner
'''
C_NEW = r'''                    # the given Array of the lexical input is named by its header, lm_in_<name>, as the call above names it (the place was restored at its index: the state holds its cell)
                    lexical_prefix :int 0
                    lexical_array :@KernelLmx 0
                    if: state\want_head = 0
                        lexical_array := Walk\state_formal_to_ref_lmx\declared(state state\want_cell)
                    if: lexical_array != 0 && Walk\arena_type_to_int\array(arena lexical_array) != 0 && Walk\arena_type_to_int\pointer(arena lexical_array) = 0
                        lexical_prefix := 1
''' + C_OLD

L_OLD = r'''                    if: LowerOut\text_word_to_int\add(made "    lm0_graph :@KernelLmx ") != 0 || Walk\state_slot_text_to_int\named_path(state 0 made) != 0 || LowerOut\text_char_to_int\put(made '(') != 0 || LowerOut\text_lmx_to_int\add(made lexical_name) != 0 || LowerOut\text_word_to_int\add(made ")\n") != 0
'''
L_NEW = r'''                    if: LowerOut\text_word_to_int\add(made "    lm0_graph :@KernelLmx ") != 0 || Walk\state_slot_text_to_int\named_path(state 0 made) != 0 || LowerOut\text_char_to_int\put(made '(') != 0 || (lexical_prefix != 0 && LowerOut\text_word_to_int\add(made "lm_in_") != 0) || LowerOut\text_lmx_to_int\add(made lexical_name) != 0 || LowerOut\text_word_to_int\add(made ")\n") != 0
'''

path = os.path.join(sys.argv[1], 'walk.lm2')
text = open(path, encoding='utf-8', newline='').read()
if A_NEW in text and C_NEW in text and L_NEW in text:
    print('already applied; nothing changed')
    sys.exit(0)
for name, old, new in (('args', A_OLD, A_NEW), ('lexical root', C_OLD, C_NEW), ('lexical line', L_OLD, L_NEW)):
    count = text.count(old)
    assert count == 1, f'{name}: old text occurs {count} times, expected 1'
    text = text.replace(old, new)
open(path, 'w', encoding='utf-8', newline='').write(text)
print('applied 3 of 3 blocks to ' + sys.argv[1])
