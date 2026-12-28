#!/usr/bin/env python3
# `yield` in the body of `for:` and `until:` (mac-sonnet, 27 December 2026): `python3 -I apply.py KERNELFOLDER`. Lays over 227.
import sys, pathlib
K = pathlib.Path(sys.argv[1])

def lay(name, old, new, count=1):
    p = K / name
    s = p.read_text(encoding='utf-8')
    assert s.count(old) == count, (name, old[:100], s.count(old))
    p.write_text(s.replace(old, new), encoding='utf-8', newline='\n')

lay('layout.lm2', r'''            fault_holder :@KernelLmx, fault_answer :int
''', r'''            fault_holder :@KernelLmx, fault_answer :int
            # THE FLAGS OF THE LOOPS OPEN WHERE THE STATEMENT STANDS, `lm_f<N>` of a `for:` and `lm_u<N>` of an `until:` (2 * N, plus 1 for `lm_u`), with their methods: a `yield`
            # keeps them as it keeps the places
            loop_marks :@size_t, loop_mark_methods :@@, loop_mark_count :size_t
''')
# the writer of `for:` opens its mark over the body
lay('walk.lm2', r'''                    at :size_t 3U
                    while: at < length(body)
                        state\list := body
                        state\index := at
                        counted :int Walk\state_slot_indent_text_to_int\statement(state inner + at depth + 4U text)
                        if: counted != 0
                            return: counted
                        at := at + 1U
                    return: Walk\state_region_from_indent_text_to_int_label\ended(state body 3U depth + 4U text)
''', r'''                    for_marked :size_t state\loop_mark_count
                    if: Walk\state_size_to_int_loop_mark\opened(state count_serial + count_serial) != 0
                        return: 2
                    at :size_t 3U
                    while: at < length(body)
                        state\list := body
                        state\index := at
                        counted :int Walk\state_slot_indent_text_to_int\statement(state inner + at depth + 4U text)
                        if: counted != 0
                            return: counted
                        at := at + 1U
                    state\loop_mark_count := for_marked
                    return: Walk\state_region_from_indent_text_to_int_label\ended(state body 3U depth + 4U text)
''')
lay('walk.lm2', r'''                    at :size_t 0U
                    while: at < ends
                        state\list := repeated
                        state\index := at
                        state\looping := whole
                        looped :int Walk\state_slot_indent_text_to_int\statement(state repeated_cells + at indent + 4U text)
                        state\looping := 0
                        if: looped != 0
                            return: looped
''', r'''                    until_marked :size_t state\loop_mark_count
                    if: Walk\state_size_to_int_loop_mark\opened(state loop_serial + loop_serial + 1U) != 0
                        return: 2
                    at :size_t 0U
                    while: at < ends
                        state\list := repeated
                        state\index := at
                        state\looping := whole
                        looped :int Walk\state_slot_indent_text_to_int\statement(state repeated_cells + at indent + 4U text)
                        state\looping := 0
                        if: looped != 0
                            return: looped
''')
lay('walk.lm2', r'''        state_stage_to_ref_char_yield:
            state :@WalkState
''', r'''        state_size_to_int_loop_mark:
            state :@WalkState
            flag :size_t
            return: int
            # the flag of a loop of the method being written is open; 0, or 2 where memory is short. The writer of the loop puts the count back after its body
            opened:
                if: state\loop_marks = 0
                    state\loop_marks := (cast: (@size_t) Memory\count_size\allocate(32U sizeof(size_t)))
                    state\loop_mark_methods := (cast: (@@) Memory\count_size\allocate(32U sizeof(@)))
                if: state\loop_marks = 0 || state\loop_mark_methods = 0
                    return: 2
                if: state\loop_mark_count < 32U
                    state\loop_marks[state\loop_mark_count] := flag
                    state\loop_mark_methods[state\loop_mark_count] := (cast: (@) state\method)
                    state\loop_mark_count := state\loop_mark_count + 1U
                return: 0
            # the number of the flags open in the method being written
            counted:
                number :int 0
                at :size_t 0U
                while: at < state\loop_mark_count
                    if: (cast: (@byte) state\loop_mark_methods[at]) = (cast: (@byte) state\method)
                        number := number + 1
                    at := at + 1U
                return: number
        ---
        state_stage_to_ref_char_yield:
            state :@WalkState
''')
# the two refusals of a loop: only `each:` keeps one, whose Arrays are references that a suspended record does not keep yet
for name in ('walk.lm2',):
    p = K / name
    s = p.read_text(encoding='utf-8')
    old1 = r'''                        if: Walk\state_list_at_kind_to_int_restart\region(state above at 1) != 0 && (head = 0 || Printer\arena_name_word\equals(arena head "while") = 0)
                            return: "A `yield` in the body of `for:`, `each:` or `until:` is not written yet."
                        level := above
                    kept_list :@KernelLmx state\list
                    state\list := state\method
                    whole :int Walk\state_whole_to_int\loop(state)
                    state\list := kept_list
                    if: whole != 0
                        return: "A `yield` in the body of `for:`, `each:` or `until:` is not written yet."
                    return: 0
'''
    new1 = r'''                        if: Walk\state_list_at_kind_to_int_restart\region(state above at 1) != 0 && head != 0 && Printer\arena_name_word\equals(arena head "each") != 0
                            return: "A `yield` in the body of `each:` is not written yet."
                        level := above
                    return: 0
'''
    assert s.count(old1) == 1, ('unwritten', s.count(old1))
    s = s.replace(old1, new1)
    old2 = r'''                    if: Walk\state_list_at_kind_to_int_restart\region(state above at 1) != 0 && (head = 0 || Printer\arena_name_word\equals(arena head "while") = 0)
                        return: Walk\state_form_to_int\note(state "yield_loop" "A `yield` in the body of `for:`, `each:` or `until:` is not written yet.")
                    level := above
                kept_list :@KernelLmx state\list
                state\list := state\method
                whole :int Walk\state_whole_to_int\loop(state)
                state\list := kept_list
                if: whole != 0
                    return: Walk\state_form_to_int\note(state "yield_loop" "A `yield` in the body of `for:`, `each:` or `until:` is not written yet.")
'''
    new2 = r'''                    if: Walk\state_list_at_kind_to_int_restart\region(state above at 1) != 0 && head != 0 && Printer\arena_name_word\equals(arena head "each") != 0
                        return: Walk\state_form_to_int\note(state "yield_loop" "A `yield` in the body of `each:` is not written yet.")
                    level := above
'''
    assert s.count(old2) == 1, ('written', s.count(old2))
    s = s.replace(old2, new2)
    p.write_text(s, encoding='utf-8', newline='\n')
# the words of the record hold the flags after the places
lay('walk.lm2', r'''                if: LowerOut\text_word_to_int\add(text "lm_yn, ") != 0 || LowerOut\text_number_to_int\write(text 3U + 2U * count) != 0 || LowerOut\text_word_to_int\add(text "U, lm0_graph)\n") != 0
''', r'''                flags :int Walk\state_size_to_int_loop_mark\counted(state)
                if: LowerOut\text_word_to_int\add(text "lm_yn, ") != 0 || LowerOut\text_number_to_int\write(text 3U + 2U * (count + (cast: (size_t) flags))) != 0 || LowerOut\text_word_to_int\add(text "U, lm0_graph)\n") != 0
''')
lay('walk.lm2', r'''                    each := each + 1U
                Memory\address\free(found)
                state\wanted := kept_wanted
                state\found := kept_found
                state\rule := kept_rule
                if: outcome != 0
                    LowerOut\text_to_int\release(back)
''', r'''                    each := each + 1U
                # the flags of the loops around the statement, kept and given back as the places are
                taken :size_t 0U
                mark_at :size_t 0U
                while: outcome = 0 && mark_at < state\loop_mark_count
                    if: (cast: (@byte) state\loop_mark_methods[mark_at]) = (cast: (@byte) state\method)
                        flag :size_t state\loop_marks[mark_at]
                        outcome := Walk\state_size_size_size_size_indent_text_to_int_loop_mark\kept(state number taken flag count indent text back)
                        taken := taken + 1U
                    mark_at := mark_at + 1U
                Memory\address\free(found)
                state\wanted := kept_wanted
                state\found := kept_found
                state\rule := kept_rule
                if: outcome != 0
                    LowerOut\text_to_int\release(back)
''')
lay('walk.lm2', r'''        state_stage_to_ref_char_yield:
            state :@WalkState
''', r'''        state_size_size_size_size_indent_text_to_int_loop_mark:
            state :@WalkState
            number :size_t
            taken :size_t
            flag :size_t
            places :size_t
            indent :size_t
            text :@LowerText
            back :@LowerText
            return: int
            # the flag numbered `taken` of the `yield` numbered `number` goes to its word after the places, and back: written into text and into back; 0 or 2
            kept:
                word :size_t 3U + 2U * (places + taken)
                name :@char "lm_f"
                if: flag % 2U = 1U
                    name := "lm_u"
                LowerOut\text_count_to_int\spaces(text indent)
                if: LowerOut\text_word_to_int\add(text "lm_h") != 0 || LowerOut\text_number_to_int\write(text number) != 0 || LowerOut\text_char_to_int\put(text '_') != 0 || LowerOut\text_number_to_int\write(text taken) != 0 || LowerOut\text_word_to_int\add(text " :@int (cast: (@int) (lm_yw + ") != 0 || LowerOut\text_number_to_int\write(text word) != 0 || LowerOut\text_word_to_int\add(text "U))\n") != 0
                    return: 2
                LowerOut\text_count_to_int\spaces(text indent)
                if: LowerOut\text_word_to_int\add(text "lm_h") != 0 || LowerOut\text_number_to_int\write(text number) != 0 || LowerOut\text_char_to_int\put(text '_') != 0 || LowerOut\text_number_to_int\write(text taken) != 0 || LowerOut\text_word_to_int\add(text "@ := ") != 0 || LowerOut\text_word_to_int\add(text name) != 0 || LowerOut\text_number_to_int\write(text flag / 2U) != 0 || LowerOut\text_char_to_int\put(text '\n') != 0
                    return: 2
                LowerOut\text_count_to_int\spaces(back indent)
                if: LowerOut\text_word_to_int\add(back "lm_g") != 0 || LowerOut\text_number_to_int\write(back number) != 0 || LowerOut\text_char_to_int\put(back '_') != 0 || LowerOut\text_number_to_int\write(back taken) != 0 || LowerOut\text_word_to_int\add(back " :@int (cast: (@int) (lm_yw + ") != 0 || LowerOut\text_number_to_int\write(back word) != 0 || LowerOut\text_word_to_int\add(back "U))\n") != 0
                    return: 2
                LowerOut\text_count_to_int\spaces(back indent)
                if: LowerOut\text_word_to_int\add(back name) != 0 || LowerOut\text_number_to_int\write(back flag / 2U) != 0 || LowerOut\text_word_to_int\add(back " := lm_g") != 0 || LowerOut\text_number_to_int\write(back number) != 0 || LowerOut\text_char_to_int\put(back '_') != 0 || LowerOut\text_number_to_int\write(back taken) != 0 || LowerOut\text_word_to_int\add(back "@\n") != 0
                    return: 2
                return: 0
        ---
        state_stage_to_ref_char_yield:
            state :@WalkState
''')
# THE INTERPRETER: a `for:` goes on where it was suspended (no initial statement, no condition), and a suspension in the body of `for:` or `until:` leaves it
lay('interpreter.lm2', r'''                Interpreter\state_frame_to_int\entered_block(state)
                flow :int Interpreter\state_slot_to_int\statement(state opening)
                while: flow = Interpreter\flows\next
                    flow := Interpreter\state_slot_to_int\computed(state condition)
                    if: flow != Interpreter\flows\next
                        break
                    if: state\answer\floating = 3
                        flow := Interpreter\state_rule_to_int\refuse(state "a decimal as a condition of for: is not interpreted yet")
                        break
                    if: Interpreter\state_value_to_int\truth(state state\answer) = 0
                        break
                    flow := Interpreter\state_flow_mine_loop_to_int\taken(state Interpreter\state_slot_to_int\bodied(state cells + 3U) named_loop 1)
''', r'''                Interpreter\state_frame_to_int\entered_block(state)
                # on the way to the statement that a suspended activation goes on after, the loop is the one it was suspended in: neither the initial statement nor the condition
                flow :int Interpreter\flows\next
                if: state\seek_list = 0
                    flow := Interpreter\state_slot_to_int\statement(state opening)
                while: flow = Interpreter\flows\next
                    if: state\seek_list = 0
                        flow := Interpreter\state_slot_to_int\computed(state condition)
                        if: flow != Interpreter\flows\next
                            break
                        if: state\answer\floating = 3
                            flow := Interpreter\state_rule_to_int\refuse(state "a decimal as a condition of for: is not interpreted yet")
                            break
                        if: Interpreter\state_value_to_int\truth(state state\answer) = 0
                            break
                    flow := Interpreter\state_flow_mine_loop_to_int\taken(state Interpreter\state_slot_to_int\bodied(state cells + 3U) named_loop 1)
''')
lay('interpreter.lm2', r'''                    if: flow = Interpreter\flows\next
                        flow := Interpreter\state_slot_to_int\statement(state step)
                if: flow = Interpreter\flows\yielded
                    flow := Interpreter\state_rule_to_int\refuse(state "A `yield` in the body of `for:`, `each:` or `until:` is not written yet.")
                Interpreter\state_frame_to_int\left_block(state)
''', r'''                    if: flow = Interpreter\flows\next
                        flow := Interpreter\state_slot_to_int\statement(state step)
                Interpreter\state_frame_to_int\left_block(state)
''')
lay('interpreter.lm2', r'''                                if: round = Interpreter\flows\yielded
                                    return: Interpreter\state_rule_to_int\refuse(state "A `yield` in the body of `for:`, `each:` or `until:` is not written yet.")
                                if: round != Interpreter\flows\next && round != Interpreter\flows\continued
''', r'''                                if: round != Interpreter\flows\next && round != Interpreter\flows\continued
''')
lay('walk.lm2', r'''                        at := at + 1U
                    # a body whose head names its one field, a loop or a `retryable:` block: that region was written as a statement of the body, and the label after it stands here
''', r'''                        at := at + 1U
                    state\loop_mark_count := until_marked
                    # a body whose head names its one field, a loop or a `retryable:` block: that region was written as a statement of the body, and the label after it stands here
''')
print('yield in loops laid')
