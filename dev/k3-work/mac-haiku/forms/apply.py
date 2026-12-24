# apply.py KERNELFOLDER (mac-haiku, 24 December 2026): the sizeof of an expression, by words of interpreter.lm2 (the group state_slot_to_int).
# An expression that calls nothing and walks no path (a number, a sign of such, a name of a place, a group of one) is computed for its TYPE, and the
# size of that TYPE is the answer (C99 6.5.3.4: the value is not needed); a call or a path inside it is refused in words. An untyped number takes the
# TYPE its magnitude gives, as conditioned does for `c ? a : b`. Every old text must occur exactly as often as stated, or nothing is written.
# Only interpreter.lm2 is changed; the rest of the folder is not touched.
import sys, os

def laid(name, pairs):
    p = os.path.join(sys.argv[1], name)
    t = open(p, encoding='utf-8').read()
    for o, n, c in pairs:
        assert t.count(o) == c, (name, t.count(o), o[:100])
        t = t.replace(o, n)
    open(p, 'w', encoding='utf-8').write(t)
    print(name, len(pairs))

OLD_REFUSAL = r'''                if: width = 0U
                    return: Interpreter\state_rule_to_int\refuse(state "a sizeof of what is no system TYPE and no pointer is not interpreted yet")
'''

NEW_REFUSAL = r'''                # an expression (a number, a sign, a name of a place) has no TYPE spelled: its size is that of the TYPE its value has
                if: width = 0U && arrayed_type = 0
                    return: sized_expression()
                if: width = 0U
                    return: Interpreter\state_rule_to_int\refuse(state "a sizeof of what is no system TYPE and no pointer is not interpreted yet")
'''

NEW_METHODS = r'''            # 1 where the expression at slot calls nothing and walks no path: a number or a name of a place, a sign of such, or a group of one. The walk has the
            # cases of computed (Builder\cells); a call, a path and a form it does not know give 0, and the sizeof of such an expression is refused in words
            calls_free:
                arena :@KernelArena state\arena
                what :int Builder\list_place_to_int\cell(state\list slot)
                if: what = Builder\cells\value
                    return: 1
                if: what = Builder\cells\block
                    group :@KernelLmx (cast: (@KernelLmx) slot@)
                    if: length(group) != 1U
                        return: 0
                    return: Interpreter\state_slot_to_int\calls_free(state (cast: (@@) group\storage))
                if: what = Builder\cells\operation
                    holder :@KernelLmx (cast: (@KernelLmx) slot@)
                    name :@KernelLmx Names\arena_address\lookup(arena (cast: (@) holder))
                    if: Printer\arena_name_word\equals(arena name "\\") != 0 || Printer\arena_name_word\equals(arena name "var@") != 0
                        return: 0
                    cells :@@ (cast: (@@) holder\storage)
                    at :size_t 0U
                    while: at < length(holder)
                        item :@@ cells + at
                        if: Interpreter\state_slot_to_int\calls_free(state item) = 0
                            return: 0
                        at := at + 1U
                    return: 1
                return: 0
            # `sizeof(expression)` where calls_free holds: C99 6.5.3.4 takes the size of the TYPE the expression has, and the value is not needed. The value is
            # computed for its TYPE only (nothing of it changes), and the size of that TYPE is the answer; a call or a path in the expression is refused in words
            sized_expression:
                arena :@KernelArena state\arena
                holder :@KernelLmx (cast: (@KernelLmx) slot@)
                cells :@@ (cast: (@@) holder\storage)
                if: Interpreter\state_slot_to_int\calls_free(state cells) = 0
                    return: Interpreter\state_rule_to_int\refuse(state "a sizeof of an expression with a call or a path is not interpreted yet")
                flow :int Interpreter\state_slot_to_int\computed(state cells)
                if: flow != Interpreter\flows\next
                    return: flow
                answer :@StaticValue state\answer
                taken :@KernelLmx answer\type
                if: taken = 0
                    # an untyped number has the TYPE its magnitude gives (conditioned takes it the same way)
                    if: answer\floating != 0
                        return: Interpreter\state_rule_to_int\refuse(state "a sizeof of a written number with a fraction is not interpreted yet")
                    taken := Static\arena_negative_magnitude_to_ref_lmx\holding(arena answer\negative answer\magnitude)
                if: taken = 0
                    return: Interpreter\state_rule_to_int\refuse(state "a sizeof of a value whose TYPE is not told is not interpreted yet")
                width :size_t 0U
                if: Static\arena_type_to_int\scalar(arena taken) != 0
                    width := Types\item\bytes(taken)
                else:
                    if: Interpreter\state_type_to_int\pointered(state taken) != 0
                        width := sizeof(@)
                if: width = 0U
                    return: Interpreter\state_rule_to_int\refuse(state "a sizeof of what is no system TYPE and no pointer is not interpreted yet")
                answer\state := Static\states\known
                answer\negative := 0
                answer\floating := 0
                answer\exponent := 0
                answer\magnitude := (cast: (ulonglong) width)
                answer\type := Interpreter\state_word_to_ref_lmx\typed(state Names\arena_bytes_count\intern(arena "size_t" 6U))
                return: Interpreter\flows\next
'''

laid('interpreter.lm2', [
    (OLD_REFUSAL, NEW_REFUSAL, 1),
    ('            casted:\n', NEW_METHODS + '            casted:\n', 1),
])
