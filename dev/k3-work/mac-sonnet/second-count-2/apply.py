# apply.py KERNELFOLDER, interpreter.lm2, over 213 with ../second-count. NOT PROVEN yet; goes with the next share.
# A declaration takes a floating value into an integer TYPE as a store does: `third :int Identity\\identity(x)` with x 2.5 is 2.
# (`return: @(E)` is mac's, dev/k3-work/mac/interp213.)
import sys, os


def lay(name, old, new, count=1):
    path = os.path.join(sys.argv[1], name)
    text = open(path, encoding='utf-8', newline='').read()
    assert text.count(old) == count, (name, text.count(old), old[:140])
    open(path, 'w', encoding='utf-8', newline='').write(text.replace(old, new))


# a declaration takes a floating value into an integer TYPE as a store does (../second-count): `third :int Identity\\identity(2.5)` is 2
lay('interpreter.lm2', '''                if: value\\floating != 0 && Interpreter\\state_value_type_to_int\\whole(state value type) = 0
                    return: 0
                return: Types\\arena_type_negative_magnitude_to_ref_byte\\kept(arena type value\\negative value\\magnitude)''', '''                if: value\\floating != 0 && Interpreter\\state_value_type_to_int\\whole(state value type) = 0
                    if: value\\floating = 3 || (value\\type != 0 && ConversionTable\\admits\\allowed(arena value\\type type) = 0)
                        return: 0
                    if: Types\\item_to_ref_lmx\\numeric(type) = Types\\arena_to_ref_lmx\\logical_class(arena)
                        Interpreter\\state_value_to_int\\logical(state value)
                    else:
                        Interpreter\\state_value_type_to_int\\truncated(state value type)
                    ---
                return: Types\\arena_type_negative_magnitude_to_ref_byte\\kept(arena type value\\negative value\\magnitude)''')
print('second-count-2 laid')
