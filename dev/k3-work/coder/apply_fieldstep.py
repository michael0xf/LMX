# apply_fieldstep.py TREE (over refs/opus/232d): an index of what a call gives, where the call answers a pointer to an Array (`face(@arr)[0]` with face a field that
# holds a method, and the same after a direct call). The call is a call as any other and its result has its TYPE (opus, 28 December; found by mac-haiku): the index
# takes an element of the Array the pointer names, as `got[0]` does where the result is bound first; the translator writes `((cast: (@E) ((cast: (@KernelLmx) call))\storage))[i]`
import io, os, sys

tree = sys.argv[1]
path = os.path.join(tree, "lmx-dev", "kernel-3", "kernel", "walk.lm2")
s = io.open(path, "r", encoding="utf-8", newline="").read()
assert "\r" not in s


def swap(old, new, where):
    global s
    assert s.count(old) == 1, (where, s.count(old))
    s = s.replace(old, new)


# the TYPE: before the rule of a pointer, which gives its whole target (here the Array itself)
swap(r'''                if: Walk\arena_type_to_int\pointer(arena held) != 0
                    out\type := Walk\arena_type_to_ref_lmx\target(arena held)
                    state\rule := "an element of what a pointer points to is of the TYPE it points to (C99 6.5.2.1)"
                    return: 0
                if: Walk\arena_type_to_int\array(arena held) != 0
''', r'''                if: Walk\state_array_pointer_to_int\is(state held) != 0 && Walk\state_slot_to_int_given\called(state cells) != 0
                    pointed_array :@KernelLmx Walk\arena_type_to_ref_lmx\target(arena held)
                    pointed_fields :@KernelTypeFields (cast: (@KernelTypeFields) pointed_array\storage)
                    out\type := (cast: (@KernelLmx) (pointed_fields\target)@)
                    state\rule := "an index of what a call gives takes an element of the Array its pointer names"
                    return: 0
                if: Walk\arena_type_to_int\pointer(arena held) != 0
                    out\type := Walk\arena_type_to_ref_lmx\target(arena held)
                    state\rule := "an element of what a pointer points to is of the TYPE it points to (C99 6.5.2.1)"
                    return: 0
                if: Walk\arena_type_to_int\array(arena held) != 0
''', "indexed type")

# the text
swap(r'''                two :int two_axes()
                if: two != -1
                    return: two
                state\cast_call := state\flat
                outcome :int Walk\state_slot_text_to_int\node(state cells text)
                state\cast_call := 0
                if: outcome != 0
''', r'''                returned :@WalkType Walk\state_to_ref_type\cell(state)
                returned_outcome :int Walk\state_slot_out_to_int\type(state cells returned)
                state\top := state\top - 1U
                if: returned_outcome != 0
                    return: returned_outcome
                if: Walk\state_array_pointer_to_int\is(state returned\type) != 0 && Walk\state_slot_to_int_given\called(state cells) != 0
                    of_array :@KernelLmx Walk\arena_type_to_ref_lmx\target(arena returned\type)
                    of_fields :@KernelTypeFields (cast: (@KernelTypeFields) of_array\storage)
                    if: LowerOut\text_word_to_int\add(text "((cast: (") != 0
                        return: 2
                    spelled_element :int Walk\state_name_type_text_to_int_still\pointer_type(state 0 (cast: (@KernelLmx) (of_fields\target)@) text)
                    if: spelled_element != 0
                        return: spelled_element
                    if: LowerOut\text_word_to_int\add(text ") ((cast: (@KernelLmx) ") != 0
                        return: 2
                    # the call is wrapped here: a cast that an operator around the index asks of its operand is not asked of the call
                    state\cast_call := 0
                    called_one :int Walk\state_slot_text_to_int\node(state cells text)
                    if: called_one != 0
                        return: called_one
                    if: LowerOut\text_word_to_int\add(text "))\\storage))[") != 0
                        return: 2
                    at_one :int Walk\state_slot_text_to_int\node(state cells + 1U text)
                    if: at_one != 0
                        return: at_one
                    if: LowerOut\text_char_to_int\put(text ']') != 0
                        return: 2
                    return: 0
                two :int two_axes()
                if: two != -1
                    return: two
                state\cast_call := state\flat
                outcome :int Walk\state_slot_text_to_int\node(state cells text)
                state\cast_call := 0
                if: outcome != 0
''', "indexed text")
io.open(path, "w", encoding="utf-8", newline="").write(s)
print("ok index of what a call gives")
