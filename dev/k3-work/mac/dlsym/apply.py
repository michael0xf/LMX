# `f :@S c.dlsym(...)`: a value of a call of C taken straight into a place of a signature TYPE (mac, 25 December 2026). apply.py KERNELFOLDER, over a kernel that has
# dev/k3-work/mac/signed216
import sys
P = sys.argv[1] + '/walk.lm2'
text = open(P, encoding='utf-8', newline='').read()
CALL = '                # a pointer to a Structure of the program, a signature among them (`f :@S c.dlsym(…)`): the thunk knows no such TYPE, it takes the call\'s value as a bare pointer\n                if: Walk\\state_type_text_to_int_structure\\pointed(state into) != 0\n                    if: LowerOut\\text_word_to_int\\add(spelled_as "@") != 0 || LowerOut\\text_char_to_int\\put(spelled_as \'\\0\') != 0\n                        made := -1\n                    else:\n                        if: Walk\\state_slot_char_char_to_int\\c_call(state value spelled_as\\bytes 0) != 0\n                            made := -1\n                    LowerOut\\text_to_int\\release(spelled_as)\n                    return: made\n'
METHOD = '        # 1 where the TYPE is a pointer to a Structure of the program, a signature among them\n        state_type_text_to_int_structure:\n            state :@WalkState\n            type :@KernelLmx\n            return: int\n            pointed:\n                arena :@KernelArena state\\arena\n                if: type = 0 || Walk\\arena_type_to_int\\pointer(arena type) = 0\n                    return: 0\n                target :@KernelLmx type\n                while: target != 0 && Walk\\arena_type_to_int\\pointer(arena target) != 0\n                    target := Walk\\arena_type_to_ref_lmx\\target(arena target)\n                if: target = 0\n                    return: 0\n                fields :@KernelTypeFields (cast: (@KernelTypeFields) target\\storage)\n                return: (cast: (int) (fields\\family = Types\\arena_to_ref_lmx\\structure(arena)))\n        ---\n'
ANCHOR = "                if: Walk\\state_model_text_to_int\\spelled(state into spelled_as) = 0 && spelled_as\\used != 0U\n                    spaced :int 0"
assert text.count(ANCHOR) == 1
text = text.replace(ANCHOR, CALL + ANCHOR)
ANCHOR = '        state_slot_text_to_int:\n            state :@WalkState\n            slot :@@\n'
assert text.count(ANCHOR) == 1
text = text.replace(ANCHOR, METHOD + ANCHOR)
open(P, 'w', encoding='utf-8', newline='').write(text)
