#!/usr/bin/env python3
# `finally:` in the root of a file on the compiled road (mac-sonnet, 28 December 2026; opus): `python3 -I apply.py KERNELFOLDER`. Over 229 (96304a03b).
import sys, pathlib, shutil
K = pathlib.Path(sys.argv[1])

def lay(name, old, new, count=1):
    p = K / name
    s = p.read_text(encoding='utf-8')
    assert s.count(old) == count, (name, old[:120], s.count(old))
    p.write_text(s.replace(old, new), encoding='utf-8', newline='\n')

# the number of the place that holds the value of the root while the actions of its scopes wait; 0 where there is none
lay('layout.lm2', r'''            ret_word :int, ret_done :int, ret_block :int''', r'''            ret_word :int, ret_done :int, ret_block :int, root_rv :size_t''')
# the root's value is put into that place instead of being returned, so that the actions run between
lay('walk.lm2', r'''                        if: wants_return != 0
                            state\ret_done := 1
                            if: LowerOut\text_word_to_int\add(text "return: ") != 0
                                return: 2
                        if: LowerOut\text_word_to_int\add(text "lm_v")''', r'''                        if: wants_return != 0
                            state\ret_done := 1
                            if: state\root_rv != 0U && state\method = state\code_root
                                if: LowerOut\text_word_to_int\add(text "lm_rv") != 0 || LowerOut\text_number_to_int\write(text state\root_rv) != 0 || LowerOut\text_word_to_int\add(text " := ") != 0
                                    return: 2
                            else:
                                if: LowerOut\text_word_to_int\add(text "return: ") != 0
                                    return: 2
                        if: LowerOut\text_word_to_int\add(text "lm_v")''')
lay('walk.lm2', r'''                    state\ret_done := 1
                    if: LowerOut\text_word_to_int\add(text "return: ") != 0
                        return: 2
                state\form := 0''', r'''                    state\ret_done := 1
                    if: state\root_rv != 0U && state\method = state\code_root
                        if: LowerOut\text_word_to_int\add(text "lm_rv") != 0 || LowerOut\text_number_to_int\write(text state\root_rv) != 0 || LowerOut\text_word_to_int\add(text " := ") != 0
                            return: 2
                    else:
                        if: LowerOut\text_word_to_int\add(text "return: ") != 0
                            return: 2
                state\form := 0''')
# the refusal goes; the root holds the definitions of the file too, so the search for `until` looks at its statements from the `finally:` on
lay('walk.lm2', r'''                if: state\method = state\code_root
                    return: Walk\state_rule_to_int\refuse(state "a `finally:` in the root of a file is not written yet")
''', '')
lay('walk.lm2', r'''                over :size_t 0U
                while: over < length(state\method)''', r'''                over :size_t 0U
                if: state\r0 != 0 && state\method = state\code_root && code = state\method
                    over := at
                while: over < length(state\method)''')
# the outermost scope of the root makes the place of the value; the statements behind the `finally:` ask what is the value of the root as the root's own writer does
lay('walk.lm2', r'''                next_at :size_t at + 1U
                while: next_at < length(code)
                    state\list := code
                    state\index := next_at
                    made :int Walk\state_slot_indent_text_to_int_piece\statement(state cells + next_at inner text)
                    if: made != 0
''', r'''                of_root :int (cast: (int) (state\r0 != 0 && state\method = state\code_root))
                outermost :int (cast: (int) (of_root != 0 && state\root_rv = 0U))
                if: outermost != 0
                    state\root_rv := flag
                    if: LowerOut\text_word_to_int\add(state\heads "    lm_rv") != 0 || LowerOut\text_number_to_int\write(state\heads flag) != 0 || LowerOut\text_word_to_int\add(state\heads " :int 0\n") != 0
                        return: 2
                next_at :size_t at + 1U
                while: next_at < length(code)
                    state\list := code
                    state\index := next_at
                    block_value :int 0
                    if: of_root != 0 && code = state\method
                        block_value := Walk\state_last_ret_to_int\mark(state cells next_at length(code) 1)
                    state\ret_block := block_value
                    made :int Walk\state_slot_indent_text_to_int_piece\statement(state cells + next_at inner text)
                    state\ret_block := 0
                    state\ret_word := 0
                    if: made != 0
                        if: outermost != 0
                            state\root_rv := 0U
''')
lay('walk.lm2', r'''                if: leapt = 0
                    if: Walk\state_number_indent_text_to_int_finally\paste(state number inner text) != 0
                        return: 2
''', r'''                if: leapt = 0
                    if: Walk\state_number_indent_text_to_int_finally\paste(state number inner text) != 0
                        return: 2
                    if: outermost != 0
                        if: LowerOut\text_count_to_int\spaces(text inner) != 0 || LowerOut\text_word_to_int\add(text "return: lm_rv") != 0 || LowerOut\text_number_to_int\write(text state\root_rv) != 0 || LowerOut\text_char_to_int\put(text '\n') != 0
                            return: 2
                if: outermost != 0
                    state\root_rv := 0U
''')
# an explicit `return:` in the root past the scope: the value is an int, though the root's group describes no result
lay('walk.lm2', r'''                    stepped_kept :int state\stepped
                    result :@KernelLmx Walk\state_group_to_ref_lmx\result(state state\group)
                    state\stepped := stepped_kept
                    if: result = 0
                        LowerOut\text_to_int\release(kept)
                        return: Walk\state_rule_to_int\refuse(state "a `return:` of this form past a `finally:` is not written yet")
''', r'''                    root_value :int (cast: (int) (state\r0 != 0 && state\method = state\code_root))
                    result :@KernelLmx 0
                    if: root_value = 0
                        stepped_kept :int state\stepped
                        result := Walk\state_group_to_ref_lmx\result(state state\group)
                        state\stepped := stepped_kept
                        if: result = 0
                            LowerOut\text_to_int\release(kept)
                            return: Walk\state_rule_to_int\refuse(state "a `return:` of this form past a `finally:` is not written yet")
''')
lay('walk.lm2', r'''                    if: Walk\state_model_text_to_int\spelled(state result text) != 0 || LowerOut\text_char_to_int\put(text ' ') != 0''', r'''                    if: root_value != 0
                        if: LowerOut\text_word_to_int\add(text "int") != 0
                            return: 2
                    else:
                        if: Walk\state_model_text_to_int\spelled(state result text) != 0
                            return: 2
                    if: LowerOut\text_char_to_int\put(text ' ') != 0''')
# the way out after a landing gives 0 in the root
lay('walk.lm2', r'''                if: result = 0
                    return: Walk\state_text_text_text_text_serial_indent_text_to_int_finally\line(state "return" 0 0 0 serial inner text)
''', r'''                if: result = 0
                    if: state\r0 != 0 && state\method = state\code_root
                        return: Walk\state_text_text_text_text_serial_indent_text_to_int_finally\line(state "return: 0" 0 0 0 serial inner text)
                    return: Walk\state_text_text_text_text_serial_indent_text_to_int_finally\line(state "return" 0 0 0 serial inner text)
''')
print('root finally laid')
here = pathlib.Path(__file__).resolve().parent
for f in sorted((here / 'kernel-3' / 'tests').glob('*.lm2')):
    shutil.copyfile(f, K.parent / 'tests' / f.name)
