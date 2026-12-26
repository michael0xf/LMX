#!/usr/bin/env python3
# The exit value of a root, in the interpreter (html/LMX_semantics 17.1; the rule of 26 December): the value of the last statement that the root executed, where it is an expression whose value
# nobody took and the conversion table has a route from it into `int`; 0 otherwise. One place of the run, `state\left_value`: every statement of the root empties it, an expression fills it. What
# a called method does inside is no statement of the root. Lays over 222 and 223, and over apply_signature.py. The translator's half is a script of its own. usage: python3 -I apply_exit_interpreter.py TREE
import sys, pathlib
K = pathlib.Path(sys.argv[1]) / 'lmx-dev/kernel-3/kernel'
def load(name):
    b = (K / name).read_bytes(); return b.decode('utf-8').replace('\r\n', '\n'), ('\r\n' if b'\r\n' in b else '\n')
def save(name, s, nl): (K / name).write_bytes(s.replace('\n', nl).encode('utf-8'))
def sub(s, old, new):
    assert s.count(old) == 1, (s.count(old), old[:90]); return s.replace(old, new)

s, nl = load('layout.lm2')
s = sub(s, '''            supplied :@StaticValue
            # a `throw:` written in a piece''', '''            supplied :@StaticValue
            # the value of the last statement that the root executed, `none` where it gives none (html/LMX_semantics 17.1); made with the first statement of a root
            left_value :@StaticValue
            # a `throw:` written in a piece''')
save('layout.lm2', s, nl)

s, nl = load('interpreter.lm2')
s = sub(s, '''            # one cell of CODE
            statement:
                arena :@KernelArena state\\arena
''', '''            # one cell of CODE. A statement of the root empties the place of the exit value before it runs: only an expression fills it again, in `acted`
            statement:
                if: state\\frame != 0 && state\\frame\\rooted != 0
                    kind_of :int Printer\\arena_place\\field(state\\arena slot)
                    if: kind_of != Printer\\field\\comment && kind_of != Printer\\field\\skip && kind_of != Printer\\field\\mark && kind_of != Printer\\field\\string_mark
                        if: state\\left_value = 0
                            state\\left_value := (cast: (@StaticValue) Memory\\count_size\\allocate(1U sizeof(StaticValue)))
                            if: state\\left_value = 0
                                return: Interpreter\\flows\\memory
                            ---
                        Memory\\destination_value_count\\fill(state\\left_value 0 sizeof(StaticValue))
                    ---
                return: acted()
            # the statement of the root was an expression: its value, in the state's answer, is what the root would leave with
            left:
                if: state\\frame != 0 && state\\frame\\rooted != 0 && state\\left_value != 0 && state\\answer\\state != Static\\states\\none
                    Memory\\destination_source_count\\copy(state\\left_value state\\answer sizeof(StaticValue))
                return: Interpreter\\flows\\next
            acted:
                arena :@KernelArena state\\arena
''')
s = sub(s, '''                # the last evaluated expression of a root gives the file its exit value (html/LMX_semantics 17.1): a call written there keeps its answer as the root's result
                if: (what = Builder\\cells\\call || (what = Builder\\cells\\operation && Printer\\arena_name_word\\equals(arena word "\\\\") != 0)) && state\\frame != 0 && state\\frame\\rooted != 0
                    said :int called()
                    if: said = Interpreter\\flows\\next && state\\answer\\state != Static\\states\\none
                        Memory\\destination_source_count\\copy(state\\result state\\answer sizeof(StaticValue))
                    return: said
''', '''                # a call that is a statement of a root: its value is the exit value until the next statement (html/LMX_semantics 17.1)
                if: (what = Builder\\cells\\call || (what = Builder\\cells\\operation && Printer\\arena_name_word\\equals(arena word "\\\\") != 0)) && state\\frame != 0 && state\\frame\\rooted != 0
                    said :int called()
                    if: said != Interpreter\\flows\\next
                        return: said
                    return: left()
''')
s = sub(s, '''                        return: assigned()
                return: Interpreter\\state_rule_to_int\\refuse(state "a statement of this form is not interpreted yet")
''', '''                        return: assigned()
                    # an expression whose value nobody takes, `x + 1`: it is computed, and a root leaves with it
                    worked :int computed()
                    if: worked != Interpreter\\flows\\next
                        return: worked
                    return: left()
                # a name alone is an expression too
                if: what = Builder\\cells\\value && word != 0 && Printer\\arena_place\\field(arena slot) = Printer\\field\\atom
                    named :int computed()
                    if: named != Interpreter\\flows\\next
                        return: named
                    return: left()
                return: Interpreter\\state_rule_to_int\\refuse(state "a statement of this form is not interpreted yet")
''')
s = sub(s, '''                            # a root keeps the answer of its last evaluated expression: it is the file's exit value
                            if: frame\\rooted = 0
                                Memory\\destination_value_count\\fill(state\\result 0 sizeof(StaticValue))
                            flow := Interpreter\\flows\\returned
''', '''                            Memory\\destination_value_count\\fill(state\\result 0 sizeof(StaticValue))
                            # the exit value of the file: what the last statement of the root gave, where the conversion table takes it into an `int`
                            if: frame\\rooted != 0 && state\\left_value != 0 && state\\left_value\\state != Static\\states\\none
                                # a pointer, an Array, a Structure and a decimal have no route into an integer
                                exit_type :@KernelLmx Literal\\arena_spelled\\system(state\\arena "int")
                                if: state\\left_value\\floating != 3 && (state\\left_value\\type = 0 || Static\\arena_type_to_int\\scalar(state\\arena state\\left_value\\type) != 0) && Interpreter\\state_type_value_to_int_route\\none(state exit_type state\\left_value) = 0
                                    exit_of :int 0
                                    flow := Interpreter\\state_type_record_value_to_int\\stored(state exit_type (cast: (@byte) @exit_of) state\\left_value)
                                    if: flow = Interpreter\\flows\\next
                                        state\\result\\state := Static\\states\\known
                                        state\\result\\type := exit_type
                                        state\\result\\negative := (cast: (int) (exit_of < 0))
                                        state\\result\\magnitude := (cast: (ulonglong) (cast: (longlong) exit_of))
                                        if: exit_of < 0
                                            state\\result\\magnitude := (cast: (ulonglong) (0LL - (cast: (longlong) exit_of)))
                            if: flow = Interpreter\\flows\\next
                                flow := Interpreter\\flows\\returned
''')
s = sub(s, '''                state\\supplied := 0
                state\\skip_to := 0
''', '''                state\\supplied := 0
                state\\left_value := 0
                state\\skip_to := 0
''')
s = sub(s, '''                Memory\\address\\free(state\\supplied)
''', '''                Memory\\address\\free(state\\supplied)
                Memory\\address\\free(state\\left_value)
''')
s = sub(s, '''                    return: NativeRows\\state_slot_char_char_to_int\\c_made(state slot "void" 0)
''', '''                    of_door :int NativeRows\\state_slot_char_char_to_int\\c_made(state slot "void" 0)
                    if: of_door != Interpreter\\flows\\next
                        return: of_door
                    return: left()
''')
save('interpreter.lm2', s, nl)

# a function of C called by a statement of the root: its value is the exit value, so a row that gives one goes before the row that drops it
s, nl = load('native_rows.lm2')
s = sub(s, '''                taken_by :@KernelCRow 0
                number :size_t 0U
''', '''                taken_by :@KernelCRow 0
                # a statement of a root: its value is the exit value until the next statement (html/LMX_semantics 17.1), and a row of the same actuals that gives a value is taken before the one that drops it
                valued :int (cast: (int) (result[0] = 'v' && state\\frame != 0 && state\\frame\\rooted != 0))
                number :size_t 0U
''')
s = sub(s, '''                        if: Memory\\text\\measure(one\\key) = key\\used - 1U && Memory\\left_right_count\\compare(one\\key key\\bytes key\\used - 1U) = 0
                            found := one
                        continue
''', '''                        if: Memory\\text\\measure(one\\key) = key\\used - 1U && Memory\\left_right_count\\compare(one\\key key\\bytes key\\used - 1U) = 0
                            if: valued = 0
                                found := one
                            else:
                                if: taken_by = 0
                                    taken_by := one
                            continue
                        if: valued = 0
                            continue
                        whole_key :size_t Memory\\text\\measure(one\\key)
                        first_word :size_t 0U
                        while: first_word < whole_key && one\\key[first_word] != ' '
                            first_word := first_word + 1U
                        if: whole_key - first_word = key\\used - 5U && Memory\\left_right_count\\compare(one\\key + first_word key\\bytes + 4U key\\used - 5U) = 0
                            found := one
                        continue
''')
s = sub(s, '''                if: flow = Interpreter\\flows\\next && result[0] = '*'
                    found := taken_by
''', '''                if: flow = Interpreter\\flows\\next && (result[0] = '*' || (valued != 0 && found = 0))
                    found := taken_by
''')
s = sub(s, '''                            if: result[0] = '*'
                                flow := NativeRows''', '''                            if: result[0] = '*' || (valued != 0 && Memory\\left_right_count\\compare(found\\key "void" 4U) != 0)
                                flow := NativeRows''')
save('native_rows.lm2', s, nl); print('applied exit of a root in the interpreter')
