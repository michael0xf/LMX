# apply.py KERNELFOLDER, walk.lm2, over 217 (9685b27632). NOT PROVEN yet.
# `p :@[]T value` where value is no address: the conversion table is asked first, as at `p :@T` (bigint_into_pointer: «a view is taken of a Structure or an Array», a form
# not written, where the rule is that the table has no route from a bigint to a pointer). Only a value that has a route is the form not written.
import sys, os


def lay(name, old, new, count=1):
    path = os.path.join(sys.argv[1], name)
    text = open(path, encoding='utf-8', newline='').read()
    assert text.count(old) == count, (name, text.count(old), old[:140])
    open(path, 'w', encoding='utf-8', newline='').write(text.replace(old, new))


lay('walk.lm2', '''                if: Printer\\arena_place\\field(arena taken) != Printer\\field\\frame || sign = 0 || Printer\\arena_name_word\\equals(arena sign "@") = 0
                    return: Walk\\state_form_to_int\\note(state "a view is taken of a Structure or an Array" 0)''', '''                if: Printer\\arena_place\\field(arena taken) != Printer\\field\\frame || sign = 0 || Printer\\arena_name_word\\equals(arena sign "@") = 0
                    aimed :@KernelLmx Types\\arena_to_ref_lmx\\pointer(arena)
                    # a value with no route even to the universal pointer has none to any: `p :@ big` is refused so already
                    if: aimed != 0 && Walk\\state_route_into_to_int\\routed_into(state aimed taken) = 0
                        state\\wanted := declared
                        return: Walk\\state_rule_to_int\\refuse(state "the conversion table has no route from the TYPE of the initial value to the declared TYPE")
                    return: Walk\\state_form_to_int\\note(state "a view is taken of a Structure or an Array" 0)''')
print('bigint-view laid')
