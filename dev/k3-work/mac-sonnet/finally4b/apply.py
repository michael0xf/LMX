#!/usr/bin/env python3
# finally, slices 4b and 4c: a stop (mac-sonnet, 27 December 2026): `python3 -I apply.py KERNELFOLDER`. Lays over finally4a and finally4a-records.
import sys, pathlib
K = pathlib.Path(sys.argv[1])

def lay(name, old, new, count=1):
    p = K / name
    s = p.read_text(encoding='utf-8')
    assert s.count(old) == count, (name, old[:100], s.count(old))
    p.write_text(s.replace(old, new), encoding='utf-8', newline='\n')

def cut(name, start, stop, new):
    p = K / name
    s = p.read_text(encoding='utf-8')
    a = s.index(start)
    b = s.index(stop, a)
    assert s.count(start) == 1, (name, start[:80], s.count(start))
    p.write_text(s[:a] + new + s[b:], encoding='utf-8', newline='\n')

# THE RECORD OF THE THREAD: whether the leap that runs is a stop, and whether the actions after one run now
lay('layout.lm2', r'''            leap_words :@@, leap_aborts :@int
''', r'''            leap_words :@@, leap_aborts :@int
            # 1 where the leap that runs is a stop (LMX_semantics 14); and, while the actions after a stop run, the guard that was innermost, 0 where none runs
            leap_stop :@int, held_guard :@@
''')
lay('message.lm2', r'''                    thread\leap_aborts := RuntimeRecords\arena_value_to_ref_int\make(arena 0)
''', r'''                    thread\leap_aborts := RuntimeRecords\arena_value_to_ref_int\make(arena 0)
                    thread\leap_stop := RuntimeRecords\arena_value_to_ref_int\make(arena 0)
                    thread\held_guard := RuntimeRecords\arena_value_to_ref_ref\make(arena 0)
''')

# THE THREAD
lay('thread.lm2', r'''            # the words the leap carries
            words:
''', r'''            # a scope with `finally:` is where a stop leaps to as well: the landing of the turn as it was
            landed_at:
                if: fields = 0
                    return: 0
                before :@ (fields\landing)@
                (fields\landing)@ := point
                return: before
            # while the actions after a stop run the stop is not asked again; the guard that is innermost now is kept, so that a failure that leaves them ends that
            held:
                if: fields = 0
                    return: 0
                before :@ (fields\held_guard)@
                (fields\held_guard)@ := (fields\catching)@
                if: (fields\held_guard)@ = 0
                    (fields\held_guard)@ := (cast: (@) fields)
                return: before
            # the words the leap carries
            words:
''')
lay('thread.lm2', r'''            aborts:
                if: fields = 0
                    return: 0
                return: (fields\leap_aborts)@
''', r'''            aborts:
                if: fields = 0
                    return: 0
                return: (fields\leap_aborts)@
            back_landing:
                if: fields != 0
                    (fields\landing)@ := before
                return: 0
            released:
                if: fields != 0
                    (fields\held_guard)@ := before
                return: 0
            stopped:
                if: fields = 0
                    return: 0
                return: (fields\leap_stop)@
''')
lay('thread.lm2', r'''                    (fields\leap_words)@ := (cast: (@) words)
''', r'''                    if: (fields\held_guard)@ = (fields\catching)@
                        (fields\held_guard)@ := 0
                    (fields\leap_stop)@ := 0
                    (fields\leap_words)@ := (cast: (@) words)
''')
lay('thread.lm2', r'''                point :@c.jmp_buf (cast: (@c.jmp_buf) (fields\landing)@)
                c.longjmp(point@, 1)
                return: status\ok
''', r'''                point :@c.jmp_buf (cast: (@c.jmp_buf) (fields\landing)@)
                (fields\leap_stop)@ := 1
                c.longjmp(point@, 1)
                return: status\ok
''')
lay('thread.lm2', r'''                if: fields = 0 || (fields\landing)@ = 0 || Memory\flag\load(fields\running) != 0
                    return: poll\work
''', r'''                if: fields = 0 || (fields\landing)@ = 0 || (fields\held_guard)@ != 0 || Memory\flag\load(fields\running) != 0
                    return: poll\work
''')
lay('thread.lm2', r'''                (fields\landing)@ := 0
                # sys.endturn leaps over the guards of the turn: none of their landings lives on
''', r'''                (fields\landing)@ := 0
                (fields\leap_stop)@ := 0
                (fields\held_guard)@ := 0
                # sys.endturn leaps over the guards of the turn: none of their landings lives on
''')

# THE TRANSLATOR: the refusals of a stop are gone; the guard of a scope is a landing too
lay('walk.lm2', r'''                arena :@KernelArena state\arena
                if: state\fin_count > 0U && Walk\state_to_int\kernel_method(state) = 0
                    return: Walk\state_rule_to_int\refuse(state "a stop in a method with `finally:` is not written yet")
''', r'''                arena :@KernelArena state\arena
''')
p = K / 'walk.lm2'
s = p.read_text(encoding='utf-8')
a = s.index('                # a stop leaps past the scopes, also one that a method called from here makes: until slice 4')
b = s.index('                if: Walk\\state_slot_words_to_int_finally\\word(state slot "catch") != 0', a)
s = s[:a] + s[b:]
for start, stop in (('        state_slot_names_to_int_finally:\n', '        state_name_number_to_int_finally:\n'),):
    a = s.index(start)
    b = s.index(stop, a)
    s = s[:a] + s[b:]
p.write_text(s, encoding='utf-8', newline='\n')

writers = r'''        serial_text_text_to_int_finally:
            serial :size_t
            line :@char
            text :@LowerText
            return: int
            # a line of a guard, `#` standing for the number of its scope; 0 written
            spelled:
                at :size_t 0U
                while: line[at] != '\0'
                    if: line[at] = '#'
                        if: LowerOut\text_number_to_int\write(text serial) != 0
                            return: 2
                    else:
                        if: LowerOut\text_char_to_int\put(text line[at]) != 0
                            return: 2
                    at := at + 1U
                return: 0
        ---
        state_text_text_text_text_serial_indent_text_to_int_finally:
            state :@WalkState
            head :@char
            group :@char
            method :@char
            args :@char
            serial :size_t
            indent :size_t
            text :@LowerText
            return: int
            # a line of a guard at indent: head, then, where group is not 0, a call of the Thread's method with args; 0 written, 1 refused, 2 short of memory
            line:
                LowerOut\text_count_to_int\spaces(text indent)
                if: Walk\serial_text_text_to_int_finally\spelled(serial head text) != 0
                    return: 2
                if: group != 0
                    way :@KernelLmx Walk\state_text_text_text_to_ref_lmx\library(state "Thread" group method)
                    if: way = 0
                        return: Walk\state_form_to_int\note(state "finally: the tree has no guard of the Thread" 0)
                    kept :@KernelLmx state\callee
                    state\callee := way
                    written :int Walk\state_slot_text_to_int\named_path(state 0 text)
                    state\callee := kept
                    if: written != 0
                        return: written
                    if: LowerOut\text_char_to_int\put(text '(') != 0 || Walk\serial_text_text_to_int_finally\spelled(serial args text) != 0 || LowerOut\text_char_to_int\put(text ')') != 0
                        return: 2
                return: LowerOut\text_char_to_int\put(text '\n')
        ---
        state_serial_indent_text_to_int_finally:
            state :@WalkState
            serial :size_t
            indent :size_t
            text :@LowerText
            return: int
            # the guard of the scope is put back: the first lines of its action
            put_back:
                made :int Walk\state_text_text_text_text_serial_indent_text_to_int_finally\line(state "" "catching_to_int" "back" "lm_fh#, lm_fb#" serial indent text)
                if: made != 0
                    return: made
                return: Walk\state_text_text_text_text_serial_indent_text_to_int_finally\line(state "" "catching_to_int" "back_landing" "lm_fh#, lm_fl#" serial indent text)
            # the guard is linked where the statement stands, as the place a failure and a stop leap to; what follows the statement is written under the `if`
            set_up:
                made :int Walk\state_text_text_text_text_serial_indent_text_to_int_finally\line(state "lm_fh# :@ThreadFields " "current_to_ref_ThreadFields" "found" "" serial indent text)
                if: made != 0
                    return: made
                made := Walk\state_text_text_text_text_serial_indent_text_to_int_finally\line(state "lm_fo# :@ " "owners_to_ref" "top" "lm_fh#" serial indent text)
                if: made != 0
                    return: made
                made := Walk\state_text_text_text_text_serial_indent_text_to_int_finally\line(state "lm_fp# :c.jmp_buf" 0 0 0 serial indent text)
                if: made != 0
                    return: made
                made := Walk\state_text_text_text_text_serial_indent_text_to_int_finally\line(state "lm_fb# :@ " "catching_to_ref" "linked" "lm_fh#, (cast: (@) @lm_fp#)" serial indent text)
                if: made != 0
                    return: made
                made := Walk\state_text_text_text_text_serial_indent_text_to_int_finally\line(state "lm_fl# :@ " "catching_to_ref" "landed_at" "lm_fh#, (cast: (@) @lm_fp#)" serial indent text)
                if: made != 0
                    return: made
                return: Walk\state_text_text_text_text_serial_indent_text_to_int_finally\line(state "if: c.setjmp((cast: (@) @lm_fp#)) = 0" 0 0 0 serial indent text)
        ---
        state_number_number_indent_text_to_int_finally:
            state :@WalkState
            number :size_t
            serial :size_t
            indent :size_t
            text :@LowerText
            return: int
            # a leap came to the guard of the scope `number`: the action runs and the same leap goes on, a failure with its words, a stop with no stop asked in between
            land:
                inner :size_t indent + 4U
                deeper :size_t indent + 8U
                made :int Walk\state_text_text_text_text_serial_indent_text_to_int_finally\line(state "else:" 0 0 0 serial indent text)
                if: made != 0
                    return: made
                made := Walk\state_text_text_text_text_serial_indent_text_to_int_finally\line(state "lm_fw# :@ " "catching_to_ref" "words" "lm_fh#, 0" serial inner text)
                if: made != 0
                    return: made
                made := Walk\state_text_text_text_text_serial_indent_text_to_int_finally\line(state "lm_fa# :int " "catching_to_int" "aborts" "lm_fh#, 0" serial inner text)
                if: made != 0
                    return: made
                made := Walk\state_text_text_text_text_serial_indent_text_to_int_finally\line(state "" "owners_to_int" "back" "lm_fh#, lm_fo#" serial inner text)
                if: made != 0
                    return: made
                made := Walk\state_text_text_text_text_serial_indent_text_to_int_finally\line(state "lm_fs# :int " "catching_to_int" "stopped" "lm_fh#, 0" serial inner text)
                if: made != 0
                    return: made
                made := Walk\state_text_text_text_text_serial_indent_text_to_int_finally\line(state "if: lm_fs# != 0" 0 0 0 serial inner text)
                if: made != 0
                    return: made
                made := Walk\state_serial_indent_text_to_int_finally\put_back(state serial deeper text)
                if: made != 0
                    return: made
                made := Walk\state_text_text_text_text_serial_indent_text_to_int_finally\line(state "lm_fg# :@ " "catching_to_ref" "held" "lm_fh#, 0" serial deeper text)
                if: made != 0
                    return: made
                if: Walk\state_number_indent_text_to_int_finally\paste(state number deeper text) != 0
                    return: 2
                made := Walk\state_text_text_text_text_serial_indent_text_to_int_finally\line(state "" "catching_to_int" "released" "lm_fh#, lm_fg#" serial deeper text)
                if: made != 0
                    return: made
                made := Walk\state_text_text_text_text_serial_indent_text_to_int_finally\line(state "" "turn_to_int" "end" "" serial deeper text)
                if: made != 0
                    return: made
                made := Walk\state_text_text_text_text_serial_indent_text_to_int_finally\line(state "else:" 0 0 0 serial inner text)
                if: made != 0
                    return: made
                if: Walk\state_number_indent_text_to_int_finally\paste(state number deeper text) != 0
                    return: 2
                made := Walk\state_text_text_text_text_serial_indent_text_to_int_finally\line(state "" "raise_to_int" "failed" "(cast: (@char) lm_fw#), lm_fa#" serial deeper text)
                if: made != 0
                    return: made
                # neither leap comes back; C asks a method with a result for one all the same
                stepped_kept :int state\stepped
                result :@KernelLmx Walk\state_group_to_ref_lmx\result(state state\group)
                state\stepped := stepped_kept
                if: result = 0
                    return: Walk\state_text_text_text_text_serial_indent_text_to_int_finally\line(state "return" 0 0 0 serial inner text)
                LowerOut\text_count_to_int\spaces(text inner)
                if: Walk\serial_text_text_to_int_finally\spelled(serial "lm_fz# :" text) != 0 || Walk\state_model_text_to_int\spelled(state result text) != 0 || LowerOut\text_char_to_int\put(text '\n') != 0
                    return: 2
                made := Walk\state_text_text_text_text_serial_indent_text_to_int_finally\line(state "c.memset((cast: (@) @lm_fz#) 0 sizeof(lm_fz#))" 0 0 0 serial inner text)
                if: made != 0
                    return: made
                return: Walk\state_text_text_text_text_serial_indent_text_to_int_finally\line(state "return: lm_fz#" 0 0 0 serial inner text)
        ---
'''
cut('walk.lm2', '        state_text_text_text_to_int_finally:\n', '        state_indent_text_to_int_finally:\n', writers)

# THE INTERPRETER: a stop leaves a scope with its action, and is not asked again while the action runs
lay('layout.lm2', r'''            failure_rule :@char
''', r'''            failure_rule :@char
            # more than 0 while the actions after a stop run: the walk does not ask again whether its Thread runs
            holding :int
''')
lay('interpreter.lm2', r'''                    if: state\began != 0 && Thread\item_to_int\running(state\began) = 0
''', r'''                    if: state\began != 0 && state\holding = 0 && Thread\item_to_int\running(state\began) = 0
''')
lay('interpreter.lm2', r'''                if: flow = Interpreter\flows\ended
                    return: Interpreter\state_rule_to_int\refuse(state "a stop in a scope with `finally:` is not written yet")
                kept :@StaticValue (cast: (@StaticValue) Memory\count_size\allocate(2U sizeof(StaticValue)))
''', r'''                # after a stop the action runs with no stop asked again, here and in compiled code that it calls
                stopped :int (cast: (int) (flow = Interpreter\flows\ended))
                fields :@ThreadFields 0
                before :@ 0
                kept :@StaticValue (cast: (@StaticValue) Memory\count_size\allocate(2U sizeof(StaticValue)))
''')
lay('interpreter.lm2', r'''                done :int Interpreter\state_structure_to_int\walked(state action)
                if: done != Interpreter\flows\next
''', r'''                if: stopped != 0
                    state\holding := state\holding + 1
                    fields := Thread\current_to_ref_ThreadFields\found()
                    before := Thread\catching_to_ref\held(fields 0)
                done :int Interpreter\state_structure_to_int\walked(state action)
                if: stopped != 0
                    state\holding := state\holding - 1
                    Thread\catching_to_int\released(fields before)
                if: done != Interpreter\flows\next
''')
lay('interpreter.lm2', r'''                state\asked_calls := 0
''', r'''                state\asked_calls := 0
                state\holding := 0
''')

# an exit that the action makes itself, after a stop, gives the hold up before it leaves (the stop is replaced; it is asked again from there)
lay('layout.lm2', r'''            fin_returns :size_t
''', r'''            fin_returns :size_t
            # the line that gives the hold up, while the action of a scope is pasted on the way of a stop; 0 otherwise
            fin_release :@LowerText
''')
lay('walk.lm2', r'''                if: LowerOut\text_count_to_int\spaces(text indent) != 0 || LowerOut\text_word_to_int\add(text "if: 1\n") != 0
                    return: 2
                at :size_t 0U
                while: at < buffer\used
                    ends :size_t at
                    while: ends < buffer\used && buffer\bytes[ends] != '\n'
                        ends := ends + 1U
                    if: ends > at
                        if: LowerOut\text_count_to_int\spaces(text indent) != 0 || LowerOut\text_bytes_count_to_int\add(text (cast: (@char) buffer\bytes) + at ends - at) != 0 || LowerOut\text_char_to_int\put(text '\n') != 0
                            return: 2
                        first :size_t at
                        while: first < ends && buffer\bytes[first] = ' '
                            first := first + 1U
                        if: first + 6U <= ends && Memory\left_right_count\compare(buffer\bytes + first "return" 6U) = 0
                            state\fin_returns := state\fin_returns + 1U
                    at := ends + 1U
                return: 0
''', r'''                if: LowerOut\text_count_to_int\spaces(text indent) != 0 || LowerOut\text_word_to_int\add(text "if: 1\n") != 0
                    return: 2
                # where a loop of the action is open, the indent of its head: a `break` or `continue` under it stays in the action
                loop_at :int -1
                at :size_t 0U
                while: at < buffer\used
                    ends :size_t at
                    while: ends < buffer\used && buffer\bytes[ends] != '\n'
                        ends := ends + 1U
                    if: ends > at
                        first :size_t at
                        while: first < ends && buffer\bytes[first] = ' '
                            first := first + 1U
                        deep :int (cast: (int) (first - at))
                        if: loop_at >= 0 && deep <= loop_at
                            loop_at := -1
                        line :@char (cast: (@char) buffer\bytes) + first
                        size :size_t ends - first
                        if: state\fin_release != 0 && (Walk\bytes_count_text_to_int_finally\begins(line size "return") != 0 || Walk\bytes_count_text_to_int_finally\begins(line size "l1_jump") != 0 || Walk\bytes_count_text_to_int_finally\begins(line size "goto") != 0 || (loop_at < 0 && (Walk\bytes_count_text_to_int_finally\begins(line size "break") != 0 || Walk\bytes_count_text_to_int_finally\begins(line size "continue") != 0)))
                            if: LowerOut\text_count_to_int\spaces(text indent + (cast: (size_t) deep)) != 0 || LowerOut\text_bytes_count_to_int\add(text (cast: (@char) state\fin_release\bytes) state\fin_release\used) != 0
                                return: 2
                        if: LowerOut\text_count_to_int\spaces(text indent) != 0 || LowerOut\text_bytes_count_to_int\add(text (cast: (@char) buffer\bytes) + at ends - at) != 0 || LowerOut\text_char_to_int\put(text '\n') != 0
                            return: 2
                        if: loop_at < 0 && Walk\bytes_count_text_to_int_finally\begins(line size "while") != 0
                            loop_at := deep
                        if: first + 6U <= ends && Memory\left_right_count\compare(buffer\bytes + first "return" 6U) = 0
                            state\fin_returns := state\fin_returns + 1U
                    at := ends + 1U
                return: 0
''')
lay('walk.lm2', r'''        serial_text_text_to_int_finally:
''', r'''        bytes_count_text_to_int_finally:
            line :@char
            size :size_t
            word :@char
            return: int
            # 1 where the line begins with the word, and the word ends there
            begins:
                length :size_t Memory\text\measure(word)
                if: size < length || Memory\left_right_count\compare(line word length) != 0
                    return: 0
                if: size = length
                    return: 1
                return: (cast: (int) (line[length] = ':' || line[length] = ' ' || line[length] = '('))
        ---
        serial_text_text_to_int_finally:
''')
lay('walk.lm2', r'''                if: Walk\state_number_indent_text_to_int_finally\paste(state number deeper text) != 0
                    return: 2
                made := Walk\state_text_text_text_text_serial_indent_text_to_int_finally\line(state "" "catching_to_int" "released" "lm_fh#, lm_fg#" serial deeper text)
                if: made != 0
                    return: made
''', r'''                release :@LowerText LowerOut\to_ref_text\new()
                if: release = 0
                    return: 2
                made := Walk\state_text_text_text_text_serial_indent_text_to_int_finally\line(state "" "catching_to_int" "released" "lm_fh#, lm_fg#" serial 0U release)
                if: made != 0
                    LowerOut\text_to_int\release(release)
                    return: made
                state\fin_release := release
                pasted :int Walk\state_number_indent_text_to_int_finally\paste(state number deeper text)
                state\fin_release := 0
                LowerOut\text_to_int\release(release)
                if: pasted != 0
                    return: pasted
                made := Walk\state_text_text_text_text_serial_indent_text_to_int_finally\line(state "" "catching_to_int" "released" "lm_fh#, lm_fg#" serial deeper text)
                if: made != 0
                    return: made
''')

# the stop itself is a method of the Thread that the text of a program now names: it joins the list of the kernel's modules a program may call
import re
p = K / 'walk.lm2'
s = p.read_text(encoding='utf-8')
a = s.index('size_t_to_ref_char_group:')
m = re.compile(r'                if: at = (\d+)U\n                    return: "[^\n]*"\n(?=                return: 0\n)').search(s, a)
assert m and 'return: "Thread\\\\turn_to_int"' not in s
s = s[:m.end()] + '                if: at = %dU\n                    return: "Thread\\\\turn_to_int"\n' % (int(m.group(1)) + 1) + s[m.end():]
p.write_text(s, encoding='utf-8', newline='\n')

# the interpreter's road: the actions after `sys.endturn()` run innermost first; an action that returns takes the place of the stop, so the answer shows them
t = K.parent / 'tests' / 'interpreter_check.lm2'
s = t.read_text(encoding='utf-8')
mark = r'''        # array 1: b :[3]int, b[0] := 6, b[1] := 4, returns b[0] * 10 + b[1] = 64.
'''
assert s.count(mark) == 1
s = s.replace(mark, r'''        # finally at a stop (1): two scopes of one method: the inner action, then the outer, whose `return:` takes the place of the stop
        failed := failed + InterpreterCheck\text_expected_rule_to_int\program("main:\n    return: int\n    run:\n        n :int 0\n        finally:\n            return: n * 10 + 1\n        ---\n            finally:\n                n := n + 1\n            sys.endturn()\n            n := 9\n        ---\n        return: 0\n" 11 0)
        # finally at a stop (2): the turn is ended in a callee that has a scope of its own: its action, then the caller's
        failed := failed + InterpreterCheck\text_expected_rule_to_int\program("main:\n    n :int 0\n    return: int\n    leave:\n        finally:\n            main\\n := main\\n * 10 + 1\n        sys.endturn()\n        return: 0\n    run:\n        finally:\n            return: main\\n * 10 + 2\n        main\\leave()\n        return: 0\n" 12 0)
''' + mark)
t.write_text(s, encoding='utf-8', newline='\n')
print('finally4b laid')
