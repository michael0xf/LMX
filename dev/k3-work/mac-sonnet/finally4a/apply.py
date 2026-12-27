#!/usr/bin/env python3
# finally, slice 4a: a leaping failure (mac-sonnet, 27 December 2026): `python3 -I apply.py KERNELFOLDER`. Lays over finally2 and finally-flag.
import sys, pathlib
K = pathlib.Path(sys.argv[1])
def lay(name, old, new):
    p = K / name
    s = p.read_text(encoding='utf-8')
    assert s.count(old) == 1, (name, old[:100], s.count(old))
    p.write_text(s.replace(old, new), encoding='utf-8', newline='\n')

# the record of the Thread keeps the words of a leaping failure for the scope that stops it on the way
lay('layout.lm2', r'''            catching :@@, raised :@int
''', r'''            catching :@@, raised :@int
            # the words of the implicit failure that leaps now and whether it aborts: a scope with `finally:` it passes raises it again after its action
            leap_words :@@, leap_aborts :@int
''')
lay('message.lm2', r'''                    thread\raised := RuntimeRecords\arena_value_to_ref_int\make(arena 0)
''', r'''                    thread\raised := RuntimeRecords\arena_value_to_ref_int\make(arena 0)
                    thread\leap_words := RuntimeRecords\arena_value_to_ref_ref\make(arena 0)
                    thread\leap_aborts := RuntimeRecords\arena_value_to_ref_int\make(arena 0)
''')
lay('thread.lm2', r'''                before :@ (fields\catching)@
                (fields\catching)@ := point
                return: before
''', r'''                before :@ (fields\catching)@
                (fields\catching)@ := point
                return: before
            # the words the leap carries
            words:
                if: fields = 0
                    return: 0
                return: (fields\leap_words)@
''')
lay('thread.lm2', r'''                (fields\catching)@ := before
                (fields\raised)@ := 1
                return: 0
''', r'''                (fields\catching)@ := before
                (fields\raised)@ := 1
                return: 0
            # a scope with `finally:` is left: its guard is put back, what is raised stays as it is
            back:
                if: fields != 0
                    (fields\catching)@ := before
                return: 0
            aborts:
                if: fields = 0
                    return: 0
                return: (fields\leap_aborts)@
''')
lay('thread.lm2', r'''                    point :@c.jmp_buf (cast: (@c.jmp_buf) (fields\catching)@)
                    c.longjmp(point@, 1)
''', r'''                    point :@c.jmp_buf (cast: (@c.jmp_buf) (fields\catching)@)
                    (fields\leap_words)@ := (cast: (@) words)
                    (fields\leap_aborts)@ := aborts
                    c.longjmp(point@, 1)
''')

# the translator: a scope of a program method stops a leaping failure, runs its action and lets it leap on
lay('walk.lm2', r'''LowerOut\text_word_to_int\add(buffer " := 0\n") != 0
                    return: 2
                holder :@KernelLmx (cast: (@KernelLmx) slot@)
''', r'''LowerOut\text_word_to_int\add(buffer " := 0\n") != 0
                    return: 2
                # a failure of the system that leaps from below would pass the lines of the action: a method of the program links a guard of its own for the scope
                lands :int 0
                if: Walk\state_node_root_to_int\kernel_cell(state state\method) = 0 && at + 1U < length(code)
                    lands := 1
                if: lands != 0
                    given :int Walk\state_serial_indent_text_to_int_finally\put_back(state flag 8U buffer)
                    if: given != 0
                        LowerOut\text_to_int\release(buffer)
                        return: given
                holder :@KernelLmx (cast: (@KernelLmx) slot@)
''')
lay('walk.lm2', r'''                next_at :size_t at + 1U
                while: next_at < length(code)
                    state\list := code
                    state\index := next_at
                    made :int Walk\state_slot_indent_text_to_int_piece\statement(state cells + next_at indent text)
''', r'''                inner :size_t indent
                if: lands != 0
                    set :int Walk\state_serial_indent_text_to_int_finally\set_up(state flag indent text)
                    if: set != 0
                        return: set
                    inner := indent + 4U
                next_at :size_t at + 1U
                while: next_at < length(code)
                    state\list := code
                    state\index := next_at
                    made :int Walk\state_slot_indent_text_to_int_piece\statement(state cells + next_at inner text)
''')
lay('walk.lm2', r'''                if: leapt = 0
                    if: Walk\state_number_indent_text_to_int_finally\paste(state number indent text) != 0
                        return: 2
''', r'''                if: leapt = 0
                    if: Walk\state_number_indent_text_to_int_finally\paste(state number inner text) != 0
                        return: 2
                if: lands != 0
                    landed :int Walk\state_number_number_indent_text_to_int_finally\land(state number flag indent text)
                    if: landed != 0
                        return: landed
''')

# the writers of the guard of a scope
lay('walk.lm2', r'''        state_indent_text_to_int_finally:
            state :@WalkState
''', r'''        state_text_text_text_to_int_finally:
            state :@WalkState
            group :@char
            method :@char
            text :@LowerText
            return: int
            # the name of a method of the Thread's guard, as a call writes it; 0 written
            called:
                way :@KernelLmx Walk\state_text_text_text_to_ref_lmx\library(state "Thread" group method)
                if: way = 0
                    return: Walk\state_form_to_int\note(state "finally: the tree has no guard of the Thread" 0)
                kept :@KernelLmx state\callee
                state\callee := way
                written :int Walk\state_slot_text_to_int\named_path(state 0 text)
                state\callee := kept
                return: written
        ---
        state_serial_indent_text_to_int_finally:
            state :@WalkState
            serial :size_t
            indent :size_t
            text :@LowerText
            return: int
            # the guard of the scope is put back: the first line of its action
            put_back:
                LowerOut\text_count_to_int\spaces(text indent)
                if: Walk\state_text_text_text_to_int_finally\called(state "catching_to_int" "back" text) != 0
                    return: 1
                if: LowerOut\text_word_to_int\add(text "(lm_fh") != 0 || LowerOut\text_number_to_int\write(text serial) != 0 || LowerOut\text_word_to_int\add(text ", lm_fb") != 0 || LowerOut\text_number_to_int\write(text serial) != 0 || LowerOut\text_word_to_int\add(text ")\n") != 0
                    return: 2
                return: 0
            # the guard is linked where the statement stands; what follows it is written under the `if`
            set_up:
                LowerOut\text_count_to_int\spaces(text indent)
                if: LowerOut\text_word_to_int\add(text "lm_fh") != 0 || LowerOut\text_number_to_int\write(text serial) != 0 || LowerOut\text_word_to_int\add(text " :@ThreadFields ") != 0
                    return: 2
                if: Walk\state_text_text_text_to_int_finally\called(state "current_to_ref_ThreadFields" "found" text) != 0
                    return: 1
                if: LowerOut\text_word_to_int\add(text "()\n") != 0
                    return: 2
                LowerOut\text_count_to_int\spaces(text indent)
                if: LowerOut\text_word_to_int\add(text "lm_fp") != 0 || LowerOut\text_number_to_int\write(text serial) != 0 || LowerOut\text_word_to_int\add(text " :c.jmp_buf\n") != 0
                    return: 2
                LowerOut\text_count_to_int\spaces(text indent)
                if: LowerOut\text_word_to_int\add(text "lm_fb") != 0 || LowerOut\text_number_to_int\write(text serial) != 0 || LowerOut\text_word_to_int\add(text " :@ ") != 0
                    return: 2
                if: Walk\state_text_text_text_to_int_finally\called(state "catching_to_ref" "linked" text) != 0
                    return: 1
                if: LowerOut\text_word_to_int\add(text "(lm_fh") != 0 || LowerOut\text_number_to_int\write(text serial) != 0 || LowerOut\text_word_to_int\add(text ", (cast: (@) @lm_fp") != 0 || LowerOut\text_number_to_int\write(text serial) != 0 || LowerOut\text_word_to_int\add(text "))\n") != 0
                    return: 2
                LowerOut\text_count_to_int\spaces(text indent)
                if: LowerOut\text_word_to_int\add(text "if: c.setjmp((cast: (@) @lm_fp") != 0 || LowerOut\text_number_to_int\write(text serial) != 0 || LowerOut\text_word_to_int\add(text ")) = 0\n") != 0
                    return: 2
                return: 0
        ---
        state_number_number_indent_text_to_int_finally:
            state :@WalkState
            number :size_t
            serial :size_t
            indent :size_t
            text :@LowerText
            return: int
            # a failure leapt to the guard of the scope `number`: its words are kept, the action runs and the failure leaps on
            land:
                LowerOut\text_count_to_int\spaces(text indent)
                if: LowerOut\text_word_to_int\add(text "else:\n") != 0
                    return: 2
                inner :size_t indent + 4U
                LowerOut\text_count_to_int\spaces(text inner)
                if: LowerOut\text_word_to_int\add(text "lm_fw") != 0 || LowerOut\text_number_to_int\write(text serial) != 0 || LowerOut\text_word_to_int\add(text " :@ ") != 0
                    return: 2
                if: Walk\state_text_text_text_to_int_finally\called(state "catching_to_ref" "words" text) != 0
                    return: 1
                if: LowerOut\text_word_to_int\add(text "(lm_fh") != 0 || LowerOut\text_number_to_int\write(text serial) != 0 || LowerOut\text_word_to_int\add(text ", 0)\n") != 0
                    return: 2
                LowerOut\text_count_to_int\spaces(text inner)
                if: LowerOut\text_word_to_int\add(text "lm_fa") != 0 || LowerOut\text_number_to_int\write(text serial) != 0 || LowerOut\text_word_to_int\add(text " :int ") != 0
                    return: 2
                if: Walk\state_text_text_text_to_int_finally\called(state "catching_to_int" "aborts" text) != 0
                    return: 1
                if: LowerOut\text_word_to_int\add(text "(lm_fh") != 0 || LowerOut\text_number_to_int\write(text serial) != 0 || LowerOut\text_word_to_int\add(text ", 0)\n") != 0
                    return: 2
                if: Walk\state_number_indent_text_to_int_finally\paste(state number inner text) != 0
                    return: 2
                LowerOut\text_count_to_int\spaces(text inner)
                if: Walk\state_text_text_text_to_int_finally\called(state "raise_to_int" "failed" text) != 0
                    return: 1
                if: LowerOut\text_word_to_int\add(text "((cast: (@char) lm_fw") != 0 || LowerOut\text_number_to_int\write(text serial) != 0 || LowerOut\text_word_to_int\add(text "), lm_fa") != 0 || LowerOut\text_number_to_int\write(text serial) != 0 || LowerOut\text_word_to_int\add(text ")\n") != 0
                    return: 2
                # the raise does not come back; C asks a method with a result for one all the same
                stepped_kept :int state\stepped
                result :@KernelLmx Walk\state_group_to_ref_lmx\result(state state\group)
                state\stepped := stepped_kept
                LowerOut\text_count_to_int\spaces(text inner)
                if: result = 0
                    return: LowerOut\text_word_to_int\add(text "return\n")
                if: LowerOut\text_word_to_int\add(text "lm_fz") != 0 || LowerOut\text_number_to_int\write(text serial) != 0 || LowerOut\text_word_to_int\add(text " :") != 0 || Walk\state_model_text_to_int\spelled(state result text) != 0 || LowerOut\text_char_to_int\put(text '\n') != 0
                    return: 2
                LowerOut\text_count_to_int\spaces(text inner)
                if: LowerOut\text_word_to_int\add(text "c.memset((cast: (@) @lm_fz") != 0 || LowerOut\text_number_to_int\write(text serial) != 0 || LowerOut\text_word_to_int\add(text ") 0 sizeof(lm_fz") != 0 || LowerOut\text_number_to_int\write(text serial) != 0 || LowerOut\text_word_to_int\add(text "))\n") != 0
                    return: 2
                LowerOut\text_count_to_int\spaces(text inner)
                if: LowerOut\text_word_to_int\add(text "return: lm_fz") != 0 || LowerOut\text_number_to_int\write(text serial) != 0 || LowerOut\text_char_to_int\put(text '\n') != 0
                    return: 2
                return: 0
        ---
        state_indent_text_to_int_finally:
            state :@WalkState
''')

print('finally4a laid')
