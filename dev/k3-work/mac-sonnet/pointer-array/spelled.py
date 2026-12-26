# spelled.py KERNELFOLDER (mac-sonnet, 26 December 2026; over opus's join224 kernel, 1c7256c40). walk.lm2.
# an element that points to an Array: the storage is cast to `@@KernelLmx`, not `@@@KernelLmx`; in C the pointer to an Array is the Array's record (as
# sonnet's sigarray writes a signature's input)
import sys, os


def lay(name, old, new, count=1):
    path = os.path.join(sys.argv[1], name)
    text = open(path, encoding='utf-8', newline='').read()
    assert text.count(old) == count, (name, text.count(old), old[:140])
    open(path, 'w', encoding='utf-8', newline='').write(text.replace(old, new))


lay('walk.lm2', '                    held_spelled :int Walk\\state_model_text_to_int\\spelled(state held_pointer text)\n', '                    held_spelled :int 0\n                    if: Walk\\state_array_pointer_to_int\\is(state held_element) != 0\n                        # a pointer to an Array is that Array\'s record in C: one level\n                        held_spelled := LowerOut\\text_word_to_int\\add(text "@@KernelLmx")\n                    else:\n                        held_spelled := Walk\\state_model_text_to_int\\spelled(state held_pointer text)\n')
lay('walk.lm2', '                if: LowerOut\\text_word_to_int\\add(text "((cast: (") != 0 || Walk\\state_model_text_to_int\\spelled(state pointer text) != 0 || LowerOut\\text_word_to_int\\add(text ") ") != 0 || LowerOut\\text_name_to_int\\add(text base) != 0 || LowerOut\\text_word_to_int\\add(text "\\\\storage))[(") != 0\n                    return: 2\n', '                if: LowerOut\\text_word_to_int\\add(text "((cast: (") != 0\n                    return: 2\n                pointer_spelled :int 0\n                if: Walk\\state_array_pointer_to_int\\is(state element) != 0\n                    pointer_spelled := LowerOut\\text_word_to_int\\add(text "@@KernelLmx")\n                else:\n                    pointer_spelled := Walk\\state_model_text_to_int\\spelled(state pointer text)\n                if: pointer_spelled != 0 || LowerOut\\text_word_to_int\\add(text ") ") != 0 || LowerOut\\text_name_to_int\\add(text base) != 0 || LowerOut\\text_word_to_int\\add(text "\\\\storage))[(") != 0\n                    return: 2\n')
print('pointer-array spelling laid')
