# apply.py KERNELFOLDER (mac-haiku, 24 December 2026): the sizeof of an expression, by words of interpreter.lm2 (the group state_slot_to_int).
# An expression that calls nothing, walks no path, assigns and steps nothing, and divides only by a written number that is not zero, is computed for its TYPE;
# the size of that TYPE is the answer (C99 6.5.3.4: the operand is not evaluated, so none of its effects happen). Every other expression is refused in words:
# a call or a path, an assignment or an increment, a division by what is not a written nonzero number. An untyped number takes the TYPE its magnitude gives,
# as conditioned does for `c ? a : b`. The script works on the base (own over f9373e0f9) and on the first version of this patch: each old text must occur
# exactly as often as stated, or nothing is written. Only interpreter.lm2 is changed.
import sys, os

def laid(name, pairs):
    p = os.path.join(sys.argv[1], name)
    t = open(p, encoding="utf-8", newline="").read()
    for o, n, c in pairs:
        assert t.count(o) == c, (name, t.count(o), o[:100])
        t = t.replace(o, n)
    open(p, "w", encoding="utf-8", newline="").write(t)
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

OLD_BLOCK = r'''            # 1 where the expression at slot calls nothing and walks no path: a number or a name of a place, a sign of such, or a group of one. The walk has the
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

NEW_BLOCK = r'''            # 1 where the expression at slot may be computed for its TYPE: it calls nothing, walks no path, assigns and steps nothing, and divides only by a
            # written number that is not zero. A sizeof does not evaluate its operand, so none of these may happen in it. Otherwise the reason: 0 a call or a path
            # or a form the walk does not know, 2 an assignment or an increment, 3 a division or a remainder by what is not a written number other than zero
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
                    if: name = 0
                        return: 0
                    if: Printer\arena_name_word\equals(arena name "\\") != 0 || Printer\arena_name_word\equals(arena name "var@") != 0
                        return: 0
                    # an assignment is a sign of more than one character that ends in `=`, other than the comparisons `!=`, `<=`, `>=`; `.:` is the elementwise one
                    size :size_t length(name)
                    if: size > 1U && ((cast: (@char) name\storage))[size - 1U] = '=' && Printer\arena_name_word\equals(arena name "!=") = 0 && Printer\arena_name_word\equals(arena name "<=") = 0 && Printer\arena_name_word\equals(arena name ">=") = 0
                        return: 2
                    if: Printer\arena_name_word\equals(arena name ".:") != 0 || Printer\arena_name_word\equals(arena name "var++") != 0 || Printer\arena_name_word\equals(arena name "++var") != 0 || Printer\arena_name_word\equals(arena name "var--") != 0 || Printer\arena_name_word\equals(arena name "--var") != 0
                        return: 2
                    cells :@@ (cast: (@@) holder\storage)
                    if: Printer\arena_name_word\equals(arena name "/") != 0 || Printer\arena_name_word\equals(arena name "%") != 0
                        if: length(holder) != 2U
                            return: 3
                        divisor :@@ cells + 1U
                        if: Interpreter\state_slot_to_int\written_divisor(state divisor) = 0
                            return: 3
                    at :size_t 0U
                    while: at < length(holder)
                        item :@@ cells + at
                        reason :int Interpreter\state_slot_to_int\calls_free(state item)
                        if: reason != 1
                            return: reason
                        at := at + 1U
                    return: 1
                return: 0
            # 1 where the operand at slot is a number written in the text (a literal, not a name) and is not zero: the right operand of `/` or `%` in a sizeof.
            # Its value is computed here only, which changes nothing, since a literal has no effect; a name, a group or anything else is 0
            written_divisor:
                arena :@KernelArena state\arena
                what :int Builder\list_place_to_int\cell(state\list slot)
                if: what != Builder\cells\value
                    return: 0
                held :@byte (cast: (@byte) slot@)
                if: Records\value\type_of(held) = Types\arena_to_ref_lmx\name(arena)
                    return: 0
                flow :int Interpreter\state_slot_to_int\computed(state slot)
                if: flow != Interpreter\flows\next
                    return: 0
                answer :@StaticValue state\answer
                if: answer\floating != 0
                    return: (cast: (int) (answer\real != (cast: (ldouble) 0)))
                return: (cast: (int) (answer\magnitude != 0ULL))
            # `sizeof(expression)` where calls_free gives 1: C99 6.5.3.4 takes the size of the TYPE the expression has, and the operand is not evaluated. The value is
            # computed for its TYPE only (nothing of it changes), and the size of that TYPE is the answer; any other reason is refused in its own words
            sized_expression:
                arena :@KernelArena state\arena
                holder :@KernelLmx (cast: (@KernelLmx) slot@)
                cells :@@ (cast: (@@) holder\storage)
                reason :int Interpreter\state_slot_to_int\calls_free(state cells)
                if: reason = 2
                    return: Interpreter\state_rule_to_int\refuse(state "a sizeof of an assignment or an increment is not interpreted yet")
                if: reason = 3
                    return: Interpreter\state_rule_to_int\refuse(state "a sizeof of a division or a remainder by what is not a written number other than zero is not interpreted yet")
                if: reason != 1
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

p = os.path.join(sys.argv[1], 'interpreter.lm2')
t = open(p, encoding='utf-8', newline='').read()
if t.count(OLD_REFUSAL) == 1:
    assert t.count(NEW_REFUSAL) == 0
    t = t.replace(OLD_REFUSAL, NEW_REFUSAL)
    print('refusal changed')
else:
    assert t.count(NEW_REFUSAL) == 1, t.count(NEW_REFUSAL)
    print('refusal already changed')
if t.count(OLD_BLOCK) == 1:
    t = t.replace(OLD_BLOCK, NEW_BLOCK)
    print('block replaced (first version)')
else:
    assert t.count('            calls_free:\n') == 0, 'a block of an unknown version'
    assert t.count('            casted:\n') == 1
    t = t.replace('            casted:\n', NEW_BLOCK + '            casted:\n', 1)
    print('block inserted (base)')
open(p, 'w', encoding='utf-8', newline='').write(t)
print('interpreter.lm2 done')
