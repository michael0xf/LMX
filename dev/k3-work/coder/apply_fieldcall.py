# apply_fieldcall.py TREE (over refs/opus/232d): the interpreter's half of the call through a place that holds the address of a method (opus, 28 December): a `:@`
# place whose declaration writes no method (a program that is interpreted has no native row of it) takes the callee by the value of the place, the one search that a
# call with no arguments already makes (state_record_to_ref_lmx_target\targeted), and not a second one
import io, os, sys

tree = sys.argv[1]
path = os.path.join(tree, "lmx-dev", "kernel-3", "kernel", "interpreter.lm2")
s = io.open(path, "r", encoding="utf-8", newline="").read()
assert "\r" not in s
old = r'''                            if: callee = 0 || callee\parent = 0
                                return: Interpreter\state_rule_to_int\refuse(state "a call through a field of machine code that is no method of this program is not interpreted yet")
                            return: Interpreter\state_callee_actuals_labels_to_int\handed(state callee actuals bare_declared\parent)
                    if: labels != 0
'''
new = r'''                            if: callee = 0 || callee\parent = 0
                                return: Interpreter\state_rule_to_int\refuse(state "a call through a field of machine code that is no method of this program is not interpreted yet")
                            return: Interpreter\state_callee_actuals_labels_to_int\handed(state callee actuals bare_declared\parent)
                        # no native row of the declaration (the program is interpreted): the value of the place says the callee, as for a call with no arguments
                        valued_ready :int Interpreter\state_from_found_to_int\needed(state state\frame held_at)
                        if: valued_ready != Interpreter\flows\next
                            return: valued_ready
                        if: ((cast: (@@) held_at@))[0] = 0
                            return: Interpreter\state_rule_to_int\refuse(state "a call through a null pointer")
                        valued_target :@KernelLmx Interpreter\state_record_to_ref_lmx_target\targeted(state (cast: (@byte) held_at@))
                        if: valued_target != 0 && valued_target\parent != 0
                            return: Interpreter\state_callee_actuals_labels_to_int\handed(state valued_target actuals 0)
                    if: labels != 0
'''
assert s.count(old) == 1, s.count(old)
s = s.replace(old, new)


def swap(old, new, where):
    global s
    assert s.count(old) == 1, (where, s.count(old))
    s = s.replace(old, new)


# `var[]` over a call is an index of an expression, as `( … )[i]` is: behind_group says so where what stands under the var[] is a call (before the test of the length of
# the word: a method's name may be one letter)
swap(r'''                    word := Names\arena_slot\lookup(arena under)
                if: word = 0 || length(word) < 2U
                    return: 0
                return: (cast: (int) (((cast: (@char) word\storage))[length(word) - 1U] = '['))
''', r'''                    word := Names\arena_slot\lookup(arena under)
                if: under != slot && Interpreter\state_slot_to_int\behind_group(state slot) != 0
                    return: 1
                if: word = 0 || length(word) < 2U
                    return: 0
                return: (cast: (int) (((cast: (@char) word\storage))[length(word) - 1U] = '['))
''', "subscript")
swap(r'''                both :@KernelLmx (cast: (@KernelLmx) slot@)
                return: (cast: (int) (length(both) = 2U && Printer\arena_place\field(arena (cast: (@@) both\storage)) = Printer\field\group))
''', r'''                both :@KernelLmx (cast: (@KernelLmx) slot@)
                if: length(both) != 2U
                    return: 0
                first :@@ (cast: (@@) both\storage)
                if: Printer\arena_place\field(arena first) = Printer\field\group
                    return: 1
                if: Printer\arena_place\field(arena first) != Printer\field\frame
                    return: 0
                word :@KernelLmx Names\arena_slot\lookup(arena first)
                if: word = 0 || length(word) = 0U || Printer\arena_name_word\equals(arena word "var[]") != 0 || ((cast: (@char) word\storage))[length(word) - 1U] = '['
                    return: 0
                return: Interpreter\state_slot_to_int\calling(state first)
''', "behind_group")
# an index of a pointer to an Array takes an element of the Array, bounded as by the Array's name
swap(r'''                of_pointer :@KernelTypeFields (cast: (@KernelTypeFields) stands_as\storage)
                one :@KernelLmx (cast: (@KernelLmx) (of_pointer\target)@)
                width :size_t Interpreter\state_type_to_size_t\spanned(state one)
''', r'''                of_pointer :@KernelTypeFields (cast: (@KernelTypeFields) stands_as\storage)
                one :@KernelLmx (cast: (@KernelLmx) (of_pointer\target)@)
                if: Interpreter\state_type_to_ref_lmx\element(state one) != 0
                    items :@KernelLmx (cast: (@KernelLmx) (cast: (uintptr_t) stands_at))
                    if: (state\answer\negative != 0 && state\answer\magnitude != 0ULL) || state\answer\magnitude >= (cast: (ulonglong) length(items))
                        return: Interpreter\state_failure_to_int\raised(state (cast: (@char) 0))
                    one := Interpreter\state_type_to_ref_lmx\element(state one)
                    stands_at := (cast: (ulonglong) (cast: (uintptr_t) items\storage))
                width :size_t Interpreter\state_type_to_size_t\spanned(state one)
''', "after_group element")
# what an index of a call will give, told before it is computed (the declaration asks this): the element of the Array the result points to
swap(r'''                if: slot@ != 0 && Interpreter\state_slot_to_int\subscript(state slot) != 0 && Interpreter\state_slot_to_int\behind_group(state slot) = 0
                    return: Interpreter\state_slot_to_ref_lmx\of_element(state slot)
''', r'''                if: slot@ != 0 && Interpreter\state_slot_to_int\subscript(state slot) != 0 && Interpreter\state_slot_to_int\behind_group(state slot) = 0
                    return: Interpreter\state_slot_to_ref_lmx\of_element(state slot)
                if: slot@ != 0 && what = Printer\field\frame && Interpreter\state_slot_to_int\behind_group(state slot) != 0
                    index_both :@@ (cast: (@@) ((cast: (@KernelLmx) slot@))\storage)
                    if: Printer\arena_place\field(arena index_both) = Printer\field\frame
                        of_result :@KernelLmx Interpreter\state_slot_to_ref_lmx\told(state index_both)
                        if: of_result = 0 || Interpreter\state_type_to_int\pointered(state of_result) = 0
                            return: 0
                        result_fields :@KernelTypeFields (cast: (@KernelTypeFields) of_result\storage)
                        of_target :@KernelLmx (cast: (@KernelLmx) (result_fields\target)@)
                        if: Interpreter\state_type_to_ref_lmx\element(state of_target) != 0
                            return: Interpreter\state_type_to_ref_lmx\element(state of_target)
                        return: of_target
''', "told")
# an index of a call is no call, though the reader lists its var[] as one: a declaration asks this before it computes its value
swap(r'''                if: Builder\list_place_to_int\cell(state\list slot) = Builder\cells\call
                    return: 1
                named :@KernelLmx Names\arena_slot\lookup(arena slot)
''', r'''                if: Interpreter\state_slot_to_int\behind_group(state slot) != 0
                    over_both :@@ (cast: (@@) ((cast: (@KernelLmx) slot@))\storage)
                    if: Printer\arena_place\field(arena over_both) = Printer\field\frame
                        return: 0
                if: Builder\list_place_to_int\cell(state\list slot) = Builder\cells\call
                    return: 1
                named :@KernelLmx Names\arena_slot\lookup(arena slot)
''', "calling")
io.open(path, "w", encoding="utf-8", newline="").write(s)
print("ok the interpreter calls through a bare place by its value")
