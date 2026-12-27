#!/usr/bin/env python3
# finally, slices 1 and 3 (mac-sonnet, 27 December 2026): `python3 -I apply.py KERNELFOLDER`. Lays on 226 (d52cb02c7) after lift.
import sys, pathlib
K = pathlib.Path(sys.argv[1])

def lay(name, old, new, count=1):
    p = K / name
    s = p.read_text(encoding='utf-8')
    n = s.count(old)
    assert n == count, (name, old[:90], n)
    p.write_text(s.replace(old, new), encoding='utf-8', newline='\n')

# ---- the interpreter: the statements after a `finally:` are the rest of its scope, run one level down; the action runs when they are left
lay('layout.lm2', '            seek_at :size_t\n', '            seek_at :size_t\n            # the block that is run as the rest of a scope after a `finally:`: it does not handle the leaps of a loop itself\n            tail_list :@KernelLmx\n')

lay('interpreter.lm2', '            postcondition:\n', '''            cleanup:
                return: (cast: (int) (Printer\\arena_place\\field(state\\arena slot) = Printer\\field\\frame && Printer\\arena_name_word\\equals(state\\arena Names\\arena_slot\\lookup(state\\arena slot) "finally") != 0))
            postcondition:
''')

lay('interpreter.lm2', '                whole :int Interpreter\\state_structure_to_int\\until_whole(state code)\n', '''                whole :int Interpreter\\state_structure_to_int\\until_whole(state code)
                if: state\\tail_list = code
                    state\\tail_list := 0
                    whole := 0
''')

lay('interpreter.lm2', '                    what :int Builder\\list_place_to_int\\cell(state\\list cells + at)\n                    flow :int Interpreter\\flows\\next\n', '''                    # `finally:` registers its action in this scope (html LMX_semantics, 10.2): what follows it is run first, then the action, however the scope is left
                    if: Interpreter\\state_slot_to_int\\cleanup(state cells + at) != 0
                        if: whole != 0
                            return: Interpreter\\state_rule_to_int\\refuse(state "a `finally:` in the body of this form of `until:` is not written yet")
                        state\\tail_list := code
                        state\\seek_list := code
                        state\\seek_at := at
                        rest :int Interpreter\\state_structure_to_int\\statements(state code)
                        return: Interpreter\\state_action_flow_to_int\\left_by(state (cast: (@KernelLmx) cells[at]) rest)
                    what :int Builder\\list_place_to_int\\cell(state\\list cells + at)
                    flow :int Interpreter\\flows\\next
''')

lay('interpreter.lm2', '        state_type_slot_object_to_int:\n', '''        state_action_flow_to_int:
            state :@InterpreterState
            action :@KernelLmx
            flow :int
            return: int
            # the scope is left by `flow`: the action runs, and what the exit carries (a result, a failure with its values, a label) is kept across it. An exit
            # that the action makes itself takes the place of that of the scope
            left_by:
                if: flow = Interpreter\\flows\\refused || flow = Interpreter\\flows\\memory
                    return: flow
                if: flow = Interpreter\\flows\\yielded
                    return: Interpreter\\state_rule_to_int\\refuse(state "a `yield` in a scope with `finally:` is not written yet")
                if: flow = Interpreter\\flows\\ended
                    return: Interpreter\\state_rule_to_int\\refuse(state "a stop in a scope with `finally:` is not written yet")
                kept :@StaticValue (cast: (@StaticValue) Memory\\count_size\\allocate(2U sizeof(StaticValue)))
                if: kept = 0
                    return: Interpreter\\flows\\memory
                Memory\\destination_source_count\\copy((cast: (@byte) kept) (cast: (@byte) state\\answer) sizeof(StaticValue))
                Memory\\destination_source_count\\copy((cast: (@byte) (kept + 1)) (cast: (@byte) state\\result) sizeof(StaticValue))
                name :@KernelLmx state\\thrown
                label :@KernelLmx state\\flow_label
                carried :@StaticValue state\\payload
                carried_count :size_t state\\payload_count
                state\\payload := 0
                state\\payload_count := 0U
                done :int Interpreter\\state_structure_to_int\\walked(state action)
                if: done != Interpreter\\flows\\next
                    Memory\\address\\free(carried)
                    Memory\\address\\free(kept)
                    return: done
                Memory\\destination_source_count\\copy((cast: (@byte) state\\answer) (cast: (@byte) kept) sizeof(StaticValue))
                Memory\\destination_source_count\\copy((cast: (@byte) state\\result) (cast: (@byte) (kept + 1)) sizeof(StaticValue))
                state\\thrown := name
                state\\flow_label := label
                Memory\\address\\free(state\\payload)
                state\\payload := carried
                state\\payload_count := carried_count
                Memory\\address\\free(kept)
                return: flow
        state_type_slot_object_to_int:
''')
# ---- the translator: the statement writer that meets `finally:` writes the rest of its block and then the action; a leap writes the actions of the scopes it leaves
lay('layout.lm2', '            array_serial :size_t\n', '            array_serial :size_t\n            # `finally:`: the scopes with an action that are open where the statements are written, innermost last; the block whose statements after `done_after` are written already\n            fin_count :size_t\n            fin_lists :@@\n            fin_actions :@@\n            done_list :@KernelLmx\n            done_after :size_t\n')

lay('walk.lm2', '                Memory\\address\\free(state\\unset_count)\n', '                Memory\\address\\free(state\\unset_count)\n                Memory\\address\\free((cast: (@) state\\fin_lists))\n                Memory\\address\\free((cast: (@) state\\fin_actions))\n')

lay('walk.lm2', """            statement:
                mark :size_t 0U
                if: state\\literal_text != 0
""", """            statement:
                scoped_at :int Walk\\state_slot_indent_text_to_int_finally\\met(state slot indent text)
                if: scoped_at >= 0
                    return: scoped_at
                mark :size_t 0U
                if: state\\literal_text != 0
""")

# the check of `running` is a leap: none is written inside a scope with an action (until slice 4)
lay('walk.lm2', """            polled:
                arena :@KernelArena state\\arena
""", """            polled:
                arena :@KernelArena state\\arena
                if: state\\fin_count > 0U && Walk\\state_to_int\\kernel_method(state) = 0
                    return: Walk\\state_rule_to_int\\refuse(state "a stop in a method with `finally:` is not written yet")
""")

# a loop that holds a `finally:`, or stands inside one, is not cut into pieces: the pieces have no scope of their own
lay('walk.lm2', """                        if: unsteady = 0
                            in_pieces := Walk\\state_slot_indent_text_to_int_pieces\\counted(state slot 0U 0)
""", """                        if: unsteady = 0 && state\\fin_count = 0U && Walk\\state_slot_words_to_int_finally\\word(state slot "finally") = 0
                            in_pieces := Walk\\state_slot_indent_text_to_int_pieces\\counted(state slot 0U 0)
""")

lay('walk.lm2', '        state_slot_indent_text_to_int_piece:\n', """        state_slot_words_to_int_finally:
            state :@WalkState
            slot :@@
            words :@char
            return: int
            # 1 where a head or a word of `words` stands anywhere inside the slot
            word:
                arena :@KernelArena state\\arena
                field :int Printer\\arena_place\\field(arena slot)
                name :@KernelLmx Names\\arena_slot\\lookup(arena slot)
                if: name != 0 && (field = Printer\\field\\atom || field = Printer\\field\\frame) && Printer\\arena_name\\composite(arena name) = 0 && Walk\\lmx_text_to_int\\among(name words) != 0
                    return: 1
                if: name != 0 && (field = Printer\\field\\atom || field = Printer\\field\\frame) && Printer\\arena_name_word\\equals(arena name words) != 0
                    return: 1
                if: field != Printer\\field\\frame && field != Printer\\field\\group && field != Printer\\field\\square
                    return: 0
                holder :@KernelLmx (cast: (@KernelLmx) slot@)
                cells :@@ (cast: (@@) holder\\storage)
                at :size_t 0U
                while: at < length(holder)
                    if: Walk\\state_slot_words_to_int_finally\\word(state cells + at words) != 0
                        return: 1
                    at := at + 1U
                return: 0
        state_slot_names_to_int_finally:
            state :@WalkState
            slot :@@
            names :@@
            count :@size_t
            return: int
            # 1 where a loop, a `retry` or an `until:` stands inside the slot, or more names are met than are kept. The heads that may be calls of the
            # program are added to the names
            gathered:
                arena :@KernelArena state\\arena
                field :int Printer\\arena_place\\field(arena slot)
                if: field != Printer\\field\\frame && field != Printer\\field\\group && field != Printer\\field\\square && field != Printer\\field\\atom
                    return: 0
                name :@KernelLmx Names\\arena_slot\\lookup(arena slot)
                if: name != 0 && (field = Printer\\field\\atom || field = Printer\\field\\frame) && Printer\\arena_name\\composite(arena name) = 0
                    if: Walk\\lmx_text_to_int\\among(name "while retry until") != 0
                        return: 1
                    if: field = Printer\\field\\frame && length(name) != 0U
                        first :char ((cast: (@char) name\\storage))[0]
                        if: ((first >= 'a' && first <= 'z') || (first >= 'A' && first <= 'Z') || first = '_') && Walk\\lmx_text_to_int\\among(name "if else for each retryable finally catch throw throws return break continue redo int size_t char double float bool void") = 0
                            at :size_t 0U
                            while: at < count@ && (cast: (@byte) names[at]) != (cast: (@byte) name)
                                at := at + 1U
                            if: at = count@
                                if: count@ >= 256U
                                    return: 1
                                names[at] := (cast: (@) name)
                                count@ := at + 1U
                if: field = Printer\\field\\atom
                    return: 0
                holder :@KernelLmx (cast: (@KernelLmx) slot@)
                cells :@@ (cast: (@@) holder\\storage)
                step :size_t 0U
                while: step < length(holder)
                    if: Walk\\state_slot_names_to_int_finally\\gathered(state cells + step names count) != 0
                        return: 1
                    step := step + 1U
                return: 0
        state_slot_wanted_to_int_finally:
            state :@WalkState
            slot :@@
            wanted :@KernelLmx
            names :@@
            count :@size_t
            return: int
            # what stands under the head `wanted` anywhere inside the slot is gathered
            found:
                arena :@KernelArena state\\arena
                field :int Printer\\arena_place\\field(arena slot)
                if: field != Printer\\field\\frame && field != Printer\\field\\group && field != Printer\\field\\square
                    return: 0
                if: field = Printer\\field\\frame && Names\\arena_slot\\lookup(arena slot) = wanted
                    return: Walk\\state_slot_names_to_int_finally\\gathered(state slot names count)
                holder :@KernelLmx (cast: (@KernelLmx) slot@)
                cells :@@ (cast: (@@) holder\\storage)
                step :size_t 0U
                while: step < length(holder)
                    if: Walk\\state_slot_wanted_to_int_finally\\found(state cells + step wanted names count) != 0
                        return: 1
                    step := step + 1U
                return: 0
        state_slot_calls_to_int_finally:
            state :@WalkState
            slot :@@
            return: int
            # 1 where what the slot runs may ask `running`: a loop inside it, or in a method of the program that it calls, by name and through calls
            reaches:
                names :@@ (cast: (@@) Memory\\count_size\\allocate(256U sizeof(@)))
                if: names = 0
                    return: 1
                count :size_t 0U
                met :int Walk\\state_slot_names_to_int_finally\\gathered(state slot names @count)
                whole :@KernelLmx state\\method
                while: whole\\parent != 0
                    whole := whole\\parent
                all_cells :@@ (cast: (@@) whole\\storage)
                i :size_t 0U
                while: met = 0 && i < count
                    c :size_t state\\arena\\kernel_end
                    while: met = 0 && c < length(whole)
                        met := Walk\\state_slot_wanted_to_int_finally\\found(state all_cells + c (cast: (@KernelLmx) names[i]) names @count)
                        c := c + 1U
                    i := i + 1U
                Memory\\address\\free((cast: (@) names))
                return: met
        state_name_number_to_int_finally:
            state :@WalkState
            name :@KernelLmx
            k :size_t
            return: int
            # 1 where the scope `k` is left by a leap named `name` from the block being written: walking outward from that block meets the block of the scope
            # before it meets what the leap stops at
            left:
                arena :@KernelArena state\\arena
                block :@KernelLmx (cast: (@KernelLmx) state\\fin_lists[k])
                stop :@char "while for each"
                if: Printer\\arena_name_word\\equals(arena name "retry") != 0
                    stop := "retryable"
                p :@KernelLmx state\\list
                while: p != 0
                    if: p = block
                        return: 1
                    called :@KernelLmx Names\\arena_address\\lookup(arena (cast: (@) p))
                    if: called != 0 && Printer\\arena_name\\composite(arena called) = 0 && Walk\\lmx_text_to_int\\among(called stop) != 0
                        return: 0
                    p := p\\parent
                return: 0
        state_number_indent_text_to_int_finally:
            state :@WalkState
            number :size_t
            indent :size_t
            text :@LowerText
            return: int
            # the action of the scope `number`, in a block of its own; while it is written only the scopes outside it are open (LMX_semantics, 10.2)
            action:
                arena :@KernelArena state\\arena
                holder_at :@@ (cast: (@@) state\\fin_actions[number])
                holder :@KernelLmx (cast: (@KernelLmx) holder_at@)
                cells :@@ (cast: (@@) holder\\storage)
                kept_count :size_t state\\fin_count
                kept_list :@KernelLmx state\\list
                kept_at :size_t state\\index
                kept_done :@KernelLmx state\\done_list
                kept_after :size_t state\\done_after
                if: LowerOut\\text_count_to_int\\spaces(text indent) != 0 || LowerOut\\text_word_to_int\\add(text "if: 1\\n") != 0
                    return: 2
                state\\fin_count := number
                state\\done_list := 0
                at :size_t 0U
                while: at < length(holder)
                    state\\list := holder
                    state\\index := at
                    made :int Walk\\state_slot_indent_text_to_int_piece\\statement(state cells + at indent + 4U text)
                    if: made != 0
                        return: made
                    at := at + 1U
                state\\fin_count := kept_count
                state\\list := kept_list
                state\\index := kept_at
                state\\done_list := kept_done
                state\\done_after := kept_after
                return: 0
        state_slot_indent_text_to_int_finally:
            state :@WalkState
            slot :@@
            indent :size_t
            text :@LowerText
            return: int
            # -1: an ordinary statement, or a leap whose actions are written and which is written as usual after them
            met:
                arena :@KernelArena state\\arena
                if: state\\done_list != 0 && state\\list = state\\done_list && state\\index > state\\done_after && (cast: (@@) state\\list\\storage) + state\\index = slot
                    return: 0
                field :int Printer\\arena_place\\field(arena slot)
                name :@KernelLmx Names\\arena_slot\\lookup(arena slot)
                if: name = 0 || (field != Printer\\field\\atom && field != Printer\\field\\frame) || Printer\\arena_name\\composite(arena name) != 0
                    return: -1
                if: field = Printer\\field\\frame && Printer\\arena_name_word\\equals(arena name "finally") != 0
                    return: Walk\\state_slot_indent_text_to_int_finally\\scoped(state slot indent text)
                if: state\\fin_count = 0U || Walk\\lmx_text_to_int\\among(name "break continue redo retry return yield") = 0
                    return: -1
                if: Printer\\arena_name_word\\equals(arena name "yield") != 0
                    return: Walk\\state_rule_to_int\\refuse(state "a `yield` in a scope with `finally:` is not written yet")
                if: Printer\\arena_name_word\\equals(arena name "return") != 0
                    return: Walk\\state_slot_indent_text_to_int_finally\\returning(state slot indent text)
                if: field = Printer\\field\\frame
                    return: Walk\\state_rule_to_int\\refuse(state "a leap to a label past a `finally:` is not written yet")
                k :size_t state\\fin_count
                while: k > 0U && Walk\\state_name_number_to_int_finally\\left(state name k - 1U) != 0
                    k := k - 1U
                    run :int Walk\\state_number_indent_text_to_int_finally\\action(state k indent text)
                    if: run != 0
                        return: run
                return: -1
            scoped:
                arena :@KernelArena state\\arena
                if: state\\list = 0 || (cast: (@@) state\\list\\storage) + state\\index != slot
                    return: Walk\\state_rule_to_int\\refuse(state "a `finally:` of this form is not written yet")
                if: state\\method = state\\code_root
                    return: Walk\\state_rule_to_int\\refuse(state "a `finally:` in the root of a file is not written yet")
                code :@KernelLmx state\\list
                at :size_t state\\index
                cells :@@ (cast: (@@) code\\storage)
                whole_cells :@@ (cast: (@@) state\\method\\storage)
                over :size_t 0U
                while: over < length(state\\method)
                    if: Walk\\state_slot_words_to_int_finally\\word(state whole_cells + over "until") != 0
                        return: Walk\\state_rule_to_int\\refuse(state "a `finally:` in a method with `until:` is not written yet")
                    over := over + 1U
                # a stop leaps past the scopes, also one that a method called from here makes: until slice 4 no program that ends its turn has a `finally:`
                # the program's own cells of the root stand behind the kernel's, packages among them (kernel_method)
                whole :@KernelLmx state\\method
                while: whole\\parent != 0
                    whole := whole\\parent
                all_cells :@@ (cast: (@@) whole\\storage)
                over := state\\arena\\kernel_end
                while: over < length(whole)
                    if: Walk\\state_slot_words_to_int_finally\\word(state all_cells + over "sys.endturn") != 0
                        return: Walk\\state_rule_to_int\\refuse(state "a stop in a program with `finally:` is not written yet")
                    over := over + 1U
                over := at
                while: over < length(code)
                    if: Walk\\state_slot_to_int_fails\\inside(state cells + over) != 0 || Walk\\state_slot_words_to_int_finally\\word(state cells + over "throw catch") != 0
                        return: Walk\\state_rule_to_int\\refuse(state "a failure in a scope with `finally:` is not written yet")
                    if: Walk\\state_slot_calls_to_int_finally\\reaches(state cells + over) != 0
                        return: Walk\\state_rule_to_int\\refuse(state "a stop in a method with `finally:` is not written yet")
                    over := over + 1U
                if: Walk\\state_slot_calls_to_int_finally\\reaches(state slot) != 0
                    return: Walk\\state_rule_to_int\\refuse(state "a stop in a method with `finally:` is not written yet")
                if: state\\fin_count >= 32U
                    return: Walk\\state_rule_to_int\\refuse(state "more than 32 scopes with `finally:` one inside another are not written yet")
                if: state\\fin_lists = 0
                    state\\fin_lists := (cast: (@@) Memory\\count_size\\allocate(32U sizeof(@)))
                    state\\fin_actions := (cast: (@@) Memory\\count_size\\allocate(32U sizeof(@)))
                if: state\\fin_lists = 0 || state\\fin_actions = 0
                    return: 2
                number :size_t state\\fin_count
                state\\fin_lists[number] := (cast: (@) code)
                state\\fin_actions[number] := (cast: (@) slot)
                state\\fin_count := number + 1U
                state\\done_list := 0
                next_at :size_t at + 1U
                while: next_at < length(code)
                    state\\list := code
                    state\\index := next_at
                    made :int Walk\\state_slot_indent_text_to_int_piece\\statement(state cells + next_at indent text)
                    if: made != 0
                        state\\fin_count := number
                        state\\done_list := code
                        state\\done_after := at
                        return: made
                    next_at := next_at + 1U
                last :@KernelLmx Names\\arena_slot\\lookup(arena cells + (length(code) - 1U))
                leapt :int 0
                if: last != 0 && at + 1U < length(code) && Printer\\arena_name\\composite(arena last) = 0 && Walk\\lmx_text_to_int\\among(last "return break continue redo retry") != 0
                    leapt := 1
                if: leapt = 0
                    run :int Walk\\state_number_indent_text_to_int_finally\\action(state number indent text)
                    if: run != 0
                        state\\fin_count := number
                        state\\done_list := code
                        state\\done_after := at
                        return: run
                state\\fin_count := number
                state\\list := code
                state\\index := at
                state\\done_list := code
                state\\done_after := at
                return: 0
            # the value is computed and kept before the actions: the statement as written usually, its `return:` turned into a temporary of the result's TYPE
            returning:
                from :size_t text\\used
                open_count :size_t state\\fin_count
                state\\fin_count := 0U
                made :int Walk\\state_slot_indent_text_to_int\\statement(state slot indent text)
                state\\fin_count := open_count
                if: made != 0
                    return: made
                if: text\\used <= from
                    return: 0
                start :size_t text\\used - 1U
                while: start > from && text\\bytes[start - 1U] != '\\n'
                    start := start - 1U
                seen :size_t 0U
                over :size_t from
                while: over + 6U <= text\\used
                    if: (over = from || text\\bytes[over - 1U] = ' ' || text\\bytes[over - 1U] = '\\n') && Memory\\left_right_count\\compare(text\\bytes + over "return" 6U) = 0
                        seen := seen + 1U
                    over := over + 1U
                head :size_t start
                while: head < text\\used && text\\bytes[head] = ' '
                    head := head + 1U
                if: seen != 1U || head + 7U > text\\used || Memory\\left_right_count\\compare(text\\bytes + head "return" 6U) != 0
                    return: Walk\\state_rule_to_int\\refuse(state "a `return:` of this form past a `finally:` is not written yet")
                valued :int (cast: (int) (text\\bytes[head + 6U] = ':'))
                kept :@LowerText LowerOut\\to_ref_text\\new()
                if: kept = 0
                    return: 2
                serial :size_t 0U
                if: valued != 0
                    value_at :size_t head + 8U
                    value_end :size_t text\\used
                    while: value_end > value_at && text\\bytes[value_end - 1U] = '\\n'
                        value_end := value_end - 1U
                    if: LowerOut\\text_bytes_count_to_int\\add(kept (cast: (@char) text\\bytes) + value_at value_end - value_at) != 0
                        return: 2
                text\\used := start
                if: valued != 0
                    stepped_kept :int state\\stepped
                    result :@KernelLmx Walk\\state_group_to_ref_lmx\\result(state state\\group)
                    state\\stepped := stepped_kept
                    if: result = 0
                        LowerOut\\text_to_int\\release(kept)
                        return: Walk\\state_rule_to_int\\refuse(state "a `return:` of this form past a `finally:` is not written yet")
                    state\\array_serial := state\\array_serial + 1U
                    serial := state\\array_serial
                    if: LowerOut\\text_count_to_int\\spaces(text indent) != 0 || LowerOut\\text_word_to_int\\add(text "lm_v") != 0 || LowerOut\\text_number_to_int\\write(text serial) != 0 || LowerOut\\text_word_to_int\\add(text " :") != 0
                        return: 2
                    if: Walk\\state_model_text_to_int\\spelled(state result text) != 0 || LowerOut\\text_char_to_int\\put(text ' ') != 0 || LowerOut\\text_bytes_count_to_int\\add(text (cast: (@char) kept\\bytes) kept\\used) != 0 || LowerOut\\text_char_to_int\\put(text '\\n') != 0
                        return: 2
                LowerOut\\text_to_int\\release(kept)
                k :size_t open_count
                while: k > 0U
                    k := k - 1U
                    run :int Walk\\state_number_indent_text_to_int_finally\\action(state k indent text)
                    if: run != 0
                        return: run
                if: LowerOut\\text_count_to_int\\spaces(text indent) != 0 || LowerOut\\text_word_to_int\\add(text "return") != 0
                    return: 2
                if: valued != 0
                    if: LowerOut\\text_word_to_int\\add(text ": lm_v") != 0 || LowerOut\\text_number_to_int\\write(text serial) != 0
                        return: 2
                if: LowerOut\\text_char_to_int\\put(text '\\n') != 0
                    return: 2
                return: 0
        state_slot_indent_text_to_int_piece:
""")
print('finally laid')
