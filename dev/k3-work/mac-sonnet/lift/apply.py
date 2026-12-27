# apply.py KERNELFOLDER (27 December 2026, mac-sonnet; over kernel 225, 677f60eed). walk.lm2.
# The second slice of lifting a call that can fail (opus): the lazy sides of `&&`, `||`, `? :` and the condition of a `while`.
# - `&&`, `||`, `? :` whose later operand holds such a call: a local, and an `if` that holds the calls of that side and gives the local its value; the whole
#   sign then stands as that local, as a lifted call does;
# - `while:` whose condition holds such a call: `while: 1`, the calls, `if: !(condition) break`, the body — `continue` comes to the condition again, `redo`
#   does not; such a loop is not cut into pieces (`polled` counts it as any other).
# `else if` needs nothing: it is an `if:` statement inside the `else`.
import sys, os


def lay(name, old, new, count=1):
    path = os.path.join(sys.argv[1], name)
    text = open(path, encoding='utf-8', newline='').read()
    assert text.count(old) == count, (name, text.count(old), old[:140])
    open(path, 'w', encoding='utf-8', newline='').write(text.replace(old, new))


# the lazy sides: before the operands are walked as they stand
lay('walk.lm2', '''                called_name :@KernelLmx name
                at :size_t 0U
                while: at < length(holder)
                    later :int unsure
''', '''                # a later operand of `&&`, `||` or `? :` that holds a call that can fail is computed in an `if` of its own (a call that is the whole of a
                # branch of a conditional that is itself the whole value needs none: it is tested after the statement)
                if: (shorts != 0 || chooses != 0) && unsure = 0 && length(holder) >= 2U
                    lazy :int 0
                    side :size_t 1U
                    while: side < length(holder)
                        if: Walk\\state_slot_to_int_fails\\inside(state cells + side) != 0 && (chooses = 0 || root = 0 || Walk\\state_value_call_to_int\\whole(state root slot) = 0 || Walk\\state_slot_to_int_fails\\alone(state cells + side) = 0)
                            lazy := 1
                        side := side + 1U
                    if: lazy != 0 && (shorts != 0 || length(holder) = 3U)
                        return: Walk\\state_slot_indent_text_to_int_lazy\\lifted(state slot indent text)
                called_name :@KernelLmx name
                at :size_t 0U
                while: at < length(holder)
                    later :int unsure
''')
# whether a value holds a call that can fail: the walk of taken_out, writing nothing
lay('walk.lm2', '''        state_root_slot_unsure_indent_text_to_int:
''', '''        state_slot_to_int_fails:
            state :@WalkState
            slot :@@
            return: int
            inside:
                arena :@KernelArena state\\arena
                field :int Printer\\arena_place\\field(arena slot)
                if: field != Printer\\field\\frame && field != Printer\\field\\group && field != Printer\\field\\square
                    return: 0
                name :@KernelLmx Names\\arena_slot\\lookup(arena slot)
                if: field = Printer\\field\\frame && name != 0 && Walk\\lmx_text_to_int\\among(name "sizeof type length sys.alignof satisfies") != 0
                    return: 0
                holder :@KernelLmx (cast: (@KernelLmx) slot@)
                cells :@@ (cast: (@@) holder\\storage)
                is_path :int 0
                if: field = Printer\\field\\frame && name != 0
                    is_path := Printer\\arena_name_word\\equals(arena name "\\\\")
                at :size_t 0U
                while: at < length(holder)
                    if: is_path != 0 && at + 1U = length(holder)
                        if: Printer\\arena_place\\field(arena cells + at) = Printer\\field\\frame
                            step :@KernelLmx (cast: (@KernelLmx) (cells + at)@)
                            given :@@ (cast: (@@) step\\storage)
                            i :size_t 0U
                            while: i < length(step)
                                if: Walk\\state_slot_to_int_fails\\inside(state given + i) != 0
                                    return: 1
                                i := i + 1U
                    else:
                        if: Walk\\state_slot_to_int_fails\\inside(state cells + at) != 0
                            return: 1
                    at := at + 1U
                return: Walk\\state_slot_to_int_fails\\alone(state slot)
            # whether the value is itself such a call, within brackets or not
            alone:
                arena :@KernelArena state\\arena
                place :@@ slot
                while: Printer\\arena_place\\field(arena place) = Printer\\field\\group && length((cast: (@KernelLmx) place@)) = 1U
                    place := (cast: (@@) (cast: (@KernelLmx) place@)\\storage)
                if: Printer\\arena_place\\field(arena place) != Printer\\field\\frame
                    return: 0
                word :@KernelLmx Names\\arena_slot\\lookup(arena place)
                if: word = 0
                    return: 0
                called :@KernelLmx word
                if: Printer\\arena_name_word\\equals(arena word "\\\\") != 0
                    steps :@KernelLmx (cast: (@KernelLmx) place@)
                    called := Names\\arena_slot\\lookup(arena (cast: (@@) steps\\storage) + (length(steps) - 1U))
                else:
                    if: Operations\\list_name_to_ref_sign\\row(state\\ops word) != 0
                        return: 0
                callee :@KernelLmx 0
                Walk\\state_slot_method_to_ref_lmx\\asked(state place @callee)
                if: callee = 0 || Names\\arena_address\\lookup(arena (cast: (@) callee)) != called
                    return: 0
                return: (cast: (int) (Walk\\state_holder_to_int_faults\\declares(state callee) != 0 || Walk\\state_callee_to_int\\guarded(state callee) != 0))
        ---
        # the local of a sign whose later operands are computed only on some ways: the calls of each operand stand in the branch that computes it
        state_slot_indent_text_to_int_lazy:
            state :@WalkState
            slot :@@
            indent :size_t
            text :@LowerText
            return: int
            lifted:
                arena :@KernelArena state\\arena
                name :@KernelLmx Names\\arena_slot\\lookup(arena slot)
                holder :@KernelLmx (cast: (@KernelLmx) slot@)
                cells :@@ (cast: (@@) holder\\storage)
                chooses :int Printer\\arena_name_word\\equals(arena name "?:")
                either :int Printer\\arena_name_word\\equals(arena name "||")
                type :@KernelLmx Literal\\arena_spelled\\system(arena "int")
                if: chooses != 0
                    if: Walk\\state_size_to_int\\grown(state 1U) != 0
                        return: Walk\\state_form_to_int\\note(state "depth" "Internal limit: the translator's table for depth has no room here (not a form of the language).")
                    at_sign :@WalkType Walk\\state_to_ref_type\\cell(state)
                    sign_callee :@KernelLmx state\\callee
                    typed :int Walk\\state_slot_out_to_int\\type(state slot at_sign)
                    type := at_sign\\type
                    state\\top := state\\top - 1U
                    state\\callee := sign_callee
                    if: typed != 0
                        return: typed
                    if: type = 0 || Walk\\arena_type_to_int\\structure(arena type) != 0 || (Walk\\arena_type_to_int\\array(arena type) != 0 && Walk\\arena_type_to_int\\pointer(arena type) = 0)
                        return: Walk\\state_form_to_int\\note(state "throws expression (a call that can fail where the expression may leave it uncomputed)" 0)
                state\\array_serial := state\\array_serial + 1U
                serial :size_t state\\array_serial
                if: LowerOut\\text_count_to_int\\spaces(text indent) != 0 || LowerOut\\text_word_to_int\\add(text "lm_v") != 0 || LowerOut\\text_number_to_int\\write(text serial) != 0 || LowerOut\\text_word_to_int\\add(text " :") != 0
                    return: 2
                if: Walk\\state_model_text_to_int\\spelled(state type text) != 0
                    return: 2
                if: either != 0
                    if: LowerOut\\text_word_to_int\\add(text " 1\\n") != 0
                        return: 2
                else:
                    if: LowerOut\\text_word_to_int\\add(text " 0\\n") != 0
                        return: 2
                first :int Walk\\state_root_slot_unsure_indent_text_to_int\\taken_out(state 0 cells 0 indent text)
                if: first != 0
                    return: first
                depth :size_t indent
                side :size_t 1U
                while: side < length(holder)
                    if: chooses = 0 || side = 1U
                        if: LowerOut\\text_count_to_int\\spaces(text depth) != 0 || LowerOut\\text_word_to_int\\add(text "if: (") != 0
                            return: 2
                        tested :int Walk\\state_slot_text_to_int\\node(state cells + (side - 1U) text)
                        if: tested != 0
                            return: tested
                        if: either != 0
                            if: LowerOut\\text_word_to_int\\add(text ") = 0\\n") != 0
                                return: 2
                        else:
                            if: LowerOut\\text_word_to_int\\add(text ") != 0\\n") != 0
                                return: 2
                        depth := depth + 4U
                    else:
                        if: LowerOut\\text_count_to_int\\spaces(text indent) != 0 || LowerOut\\text_word_to_int\\add(text "else:\\n") != 0
                            return: 2
                    inner_calls :int Walk\\state_root_slot_unsure_indent_text_to_int\\taken_out(state 0 cells + side 0 depth text)
                    if: inner_calls != 0
                        return: inner_calls
                    if: chooses != 0 || side + 1U = length(holder)
                        if: LowerOut\\text_count_to_int\\spaces(text depth) != 0 || LowerOut\\text_word_to_int\\add(text "lm_v") != 0 || LowerOut\\text_number_to_int\\write(text serial) != 0 || LowerOut\\text_word_to_int\\add(text " := (") != 0
                            return: 2
                        given :int Walk\\state_slot_text_to_int\\node(state cells + side text)
                        if: given != 0
                            return: given
                        if: chooses != 0
                            if: LowerOut\\text_word_to_int\\add(text ")\\n") != 0
                                return: 2
                        else:
                            if: LowerOut\\text_word_to_int\\add(text ") != 0\\n") != 0
                                return: 2
                    side := side + 1U
                return: Walk\\state_slot_serial_to_int\\hold(state slot serial)
        ---
        state_root_slot_unsure_indent_text_to_int:
''')
# a `while:` whose condition can fail is written by the loop itself: no refusal before it
lay('walk.lm2', '''                if: said != 0
                    state\\wanted := name
                    return: Walk\\state_form_to_int\\note(state "throws expression (a call that can fail in the condition of a loop)" 0)
''', '''                if: said = Builder\\cells\\word_while && length(holder) != 0U && Walk\\state_slot_to_int_fails\\inside(state cells) != 0
                    return: 0
                if: said != 0
                    state\\wanted := name
                    return: Walk\\state_form_to_int\\note(state "throws expression (a call that can fail in the condition of a loop)" 0)
''')
lay('walk.lm2', '''                    condition :int Walk\\state_slot_indent_text_to_int\\expression(state inner indent text)
                    if: condition != 0
                        return: condition
                    if: LowerOut\\text_char_to_int\\put(text '\\n') != 0
                        return: 2
                    in_pieces :int 0
''', '''                    # a `while:` whose condition holds a call that can fail: the calls and the test stand at the head of the body
                    unsteady :int 0
                    if: said = Builder\\cells\\word_while
                        unsteady := Walk\\state_slot_to_int_fails\\inside(state inner)
                    condition :int 0
                    if: unsteady = 0
                        condition := Walk\\state_slot_indent_text_to_int\\expression(state inner indent text)
                    else:
                        condition := (cast: (int) (LowerOut\\text_char_to_int\\put(text '1') != 0)) * 2
                    if: condition != 0
                        return: condition
                    if: LowerOut\\text_char_to_int\\put(text '\\n') != 0
                        return: 2
                    if: unsteady != 0
                        kept_list :@KernelLmx state\\list
                        kept_at :size_t state\\index
                        lifted :int Walk\\state_root_slot_unsure_indent_text_to_int\\taken_out(state 0 inner 0 indent + 4U text)
                        if: lifted != 0
                            return: lifted
                        if: LowerOut\\text_count_to_int\\spaces(text indent + 4U) != 0 || LowerOut\\text_word_to_int\\add(text "if: (") != 0
                            return: 2
                        last_test :int Walk\\state_slot_text_to_int\\node(state inner text)
                        if: last_test != 0
                            return: last_test
                        if: LowerOut\\text_word_to_int\\add(text ") = 0\\n") != 0 || LowerOut\\text_count_to_int\\spaces(text indent + 8U) != 0 || LowerOut\\text_word_to_int\\add(text "break\\n") != 0
                            return: 2
                        state\\list := kept_list
                        state\\index := kept_at
                    in_pieces :int 0
''')
lay('walk.lm2', '''                        in_pieces := Walk\\state_slot_indent_text_to_int_pieces\\counted(state slot 0U 0)
''', '''                        if: unsteady = 0
                            in_pieces := Walk\\state_slot_indent_text_to_int_pieces\\counted(state slot 0U 0)
''')
print('lift laid')
