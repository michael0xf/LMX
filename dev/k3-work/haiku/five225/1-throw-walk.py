# apply_throw.py (throw-225, kernel 223): a written text given to the payload of a `throw:` is made an Array of its own length, as a written literal given to an Array actual of a call is made (state_slot_literal_to_int actual; LMX_semantics 10.3.2 and 10.3.3: the payload takes the argument mapping of an ordinary call). Before this change the expression writer wrote the text as bare C text into lm_f_<n>@, where the handler's []char place is a KernelLmx pointer.
# One anchored block in walk.lm2, in state_name_given_indent_text_to_int (the arguments of a `throw:`). The anchor occurs once in the base walk, in the len-share walk and in the combined walk. The new text is checked first; a second run changes nothing.
# Usage: python apply_throw.py PATH/TO/a/folder/that/holds/walk.lm2
import os, sys

OLD = r'''                    if: LowerOut\text_count_to_int\spaces(text indent) != 0 || LowerOut\text_word_to_int\add(text "lm_f_") != 0 || LowerOut\text_number_to_int\write(text into) != 0 || LowerOut\text_word_to_int\add(text "@ := ") != 0
'''

NEW = r'''                    # a written text given to a payload is an Array of its own length, made as a written literal given to an Array actual is made (state_slot_literal_to_int actual; LMX_semantics 10.3.2 and 10.3.3); the throw then writes the name of the local where the text stood, not the bare text
                    # only an Array TYPE reaches actual, as the call route tests it (arena_type_to_int array and not pointer): actual reads the element of its TYPE, and a number's TYPE has none
                    made_payload :int 0
                    if: type != 0 && Walk\arena_type_to_int\array(arena type) != 0 && Walk\arena_type_to_int\pointer(arena type) = 0 && (Printer\arena_place\field(arena cells + at) = Printer\field\literal || Printer\arena_place\field(arena cells + at) = Printer\field\record)
                        made_payload := Walk\state_slot_literal_to_int\actual(state cells + at type)
                    if: made_payload > 0
                        outcome := made_payload
                        break
''' + OLD

path = os.path.join(sys.argv[1], 'walk.lm2')
text = open(path, encoding='utf-8', newline='').read()
if text.count(NEW) >= 1:
    print('already applied; nothing changed')
else:
    count = text.count(OLD)
    assert count == 1, f'old text occurs {count} times, expected 1'
    text = text.replace(OLD, NEW)
    open(path, 'w', encoding='utf-8', newline='').write(text)
    print('applied 1 of 1 blocks to', path)
