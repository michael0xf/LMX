# apply.py KERNELFOLDER (layout.lm2, interpreter.lm2), over 211 (0e2ced3a1): how a piece handed to an input ends (the author, 24 December; dev/k3-actors/fable/ITERATE-SUPPLIED-CODE,
# «How a piece ends»). A `return` in it, bare or with a value, leaves the method in which the piece is WRITTEN, with that value; a `throw` goes to the receiver first; break and
# continue as before. Only an input declared under `@:` takes code (a lone `total += start`, `return: 7` or several statements too); a piece's own declarations are its own, but a
# piece that is one declaration declares in the writer's place (`item :int next()` of iterate).
import sys, os

kernel = sys.argv[1]


def lay(name, old, new):
    path = os.path.join(kernel, name)
    text = open(path, encoding='utf-8', newline='').read()
    assert text.count(old) == 1, (name, text.count(old), old[:140])
    open(path, 'w', encoding='utf-8', newline='').write(text.replace(old, new))


def replace_block(name, first, after, new):
    # the text from the line `first` up to the line `after` (not included) is replaced
    path = os.path.join(kernel, name)
    text = open(path, encoding='utf-8', newline='').read()
    assert text.count(first) == 1 and text.count(after) == 1, (name, text.count(first), text.count(after), first[:80])
    a, b = text.index(first), text.index(after)
    assert a < b
    open(path, 'w', encoding='utf-8', newline='').write(text[:a] + new + text[b:])


lay('layout.lm2', '''            codes_count :size_t, codes_room :size_t
''', '''            codes_count :size_t, codes_room :size_t
            # a `return` in a piece: the frame of the method it is written in, and the value it leaves with, carried out to that frame
            supplied_to :@InterpreterFrame
            supplied :@StaticValue
            # a `throw:` written in a piece that the receiver does not take: the frame the piece is written in, past whose handlers the failure leaves
            skip_to :@InterpreterFrame
''')
lay('interpreter.lm2', '''            uncaught :int 9
''', '''            uncaught :int 9
            # a `return` in a piece handed to an input, on its way out to the method in which the piece is written; no `catch` meets it
            supplied :int 10
''')
lay('interpreter.lm2', '''                state\\codes_room := 0U
''', '''                state\\codes_room := 0U
                state\\supplied_to := 0
                state\\supplied := 0
                state\\skip_to := 0
''')
# only an input declared under `@:` takes code
lay('interpreter.lm2', '''if: Interpreter\\state_code_group_to_int\\bare_inputs(state callee\\parent) != 0 && Interpreter\\state_slot_to_int\\code_like(state valued) != 0''',
    '''if: Interpreter\\state_group_position_to_int\\piece_input(state callee\\parent target) != 0 && (Interpreter\\state_slot_to_int\\code_like(state valued) != 0 || (Interpreter\\state_group_position_to_int\\piece_input(state callee\\parent target) = 2 && Interpreter\\state_slot_to_int\\calls_alone(state valued) != 0))''')
replace_block('interpreter.lm2', '''        state_code_group_to_int:''', '''        state_record_to_ref_ref:''', '')
lay('interpreter.lm2', '''        # AN INPUT THAT IS ANOTHER INPUT'S TYPE''', '''        state_group_holder_position_seen_to_int:
            state :@InterpreterState
            group :@KernelLmx
            holder :@KernelLmx
            position :size_t
            seen :@size_t
            return: int
            # whether the input at position is declared under `@:`, as the inputs are counted (state_group_holder_label_seen_to_int met): -1 not met, 0 no, 1 or 2 yes
            bare:
                arena :@KernelArena state\\arena
                places :@@ (cast: (@@) holder\\storage)
                over :size_t 0U
                while: over < length(holder)
                    modified :@KernelLmx Interpreter\\state_block_to_ref_lmx\\modified(state places + over)
                    if: modified != 0
                        inside :int Interpreter\\state_group_holder_position_seen_to_int\\bare(state group modified position seen)
                        if: inside != -1
                            return: inside
                        ---
                    else:
                        if: Builder\\list_place_to_int\\cell(state\\list places + over) = Builder\\cells\\declaration
                            if: Interpreter\\state_group_label_marker_to_int\\is_type(state group Names\\arena_slot\\lookup(arena places + over)) = 0
                                if: seen@ = position
                                    return: 0
                                seen@ := seen@ + 1U
                            ---
                        else:
                            body :@KernelLmx Interpreter\\state_block_to_ref_lmx\\body(state places + over)
                            if: body != 0
                                head :@KernelLmx Names\\arena_slot\\lookup(arena places + over)
                                names_of :@@ (cast: (@@) body\\storage)
                                in_it :size_t 0U
                                while: in_it < length(body)
                                    if: Interpreter\\state_block_to_ref_lmx\\named(state names_of + in_it) != 0
                                        if: seen@ = position
                                            if: head = 0 || Printer\\arena_name_word\\equals(arena head "@") = 0
                                                return: 0
                                            # 2 where the code of the method calls that input: then a call given to it is a piece too
                                            used :int Interpreter\\state_group_label_marker_to_int\\called_in(state group Interpreter\\state_block_to_ref_lmx\\named(state names_of + in_it))
                                            return: 1 + used
                                        seen@ := seen@ + 1U
                                    in_it := in_it + 1U
                                ---
                            ---
                        ---
                    over := over + 1U
                return: -1
        ---
        # AN INPUT THAT IS ANOTHER INPUT'S TYPE''')
lay('interpreter.lm2', '''            typed_by_input:''', '''            piece_input:
                seen :size_t 0U
                found :int Interpreter\\state_group_holder_position_seen_to_int\\bare(state group group position @seen)
                if: found < 0
                    return: 0
                return: found
            typed_by_input:''')
replace_block('interpreter.lm2', '''            # whether the actual is code and no value''', '''            # whether the cell at slot is a call, `f(x)` or a path whose last step is one''',
'''            # whether the actual of an input under `@:` is code and no value: a declaration, a step or an assignment, a statement, or a group or a square that holds one
            code_like:
                arena :@KernelArena state\\arena
                what :int Builder\\list_place_to_int\\cell(state\\list slot)
                if: what = Builder\\cells\\declaration
                    return: 1
                if: what = Builder\\cells\\word_return || what = Builder\\cells\\word_if || what = Builder\\cells\\word_while
                    return: 1
                sign :@KernelLmx Names\\arena_slot\\lookup(arena slot)
                if: sign != 0 && (Printer\\arena_name_word\\equals(arena sign "throw") != 0 || Printer\\arena_name_word\\equals(arena sign "return") != 0 || Printer\\arena_name_word\\equals(arena sign "break") != 0 || Printer\\arena_name_word\\equals(arena sign "continue") != 0 || Printer\\arena_name_word\\equals(arena sign "for") != 0 || Printer\\arena_name_word\\equals(arena sign "each") != 0)
                    return: 1
                if: what = Builder\\cells\\operation
                    if: sign = 0 || length(sign) < 2U
                        return: 0
                    if: Printer\\arena_name_word\\equals(arena sign "var++") != 0 || Printer\\arena_name_word\\equals(arena sign "++var") != 0 || Printer\\arena_name_word\\equals(arena sign "var--") != 0 || Printer\\arena_name_word\\equals(arena sign "--var") != 0
                        return: 1
                    return: (cast: (int) (((cast: (@char) sign\\storage))[length(sign) - 1U] = '=' && Printer\\arena_name_word\\equals(arena sign "!=") = 0 && Printer\\arena_name_word\\equals(arena sign "==") = 0 && Printer\\arena_name_word\\equals(arena sign "<=") = 0 && Printer\\arena_name_word\\equals(arena sign ">=") = 0))
                field :int Printer\\arena_place\\field(arena slot)
                if: what != Builder\\cells\\block && field != Printer\\field\\square
                    return: 0
                items :@KernelLmx (cast: (@KernelLmx) slot@)
                # a written list of literals is a value; a group of several statements is code
                if: length(items) > 1U && Interpreter\\state_slot_to_int\\literal_list(state slot) = 0
                    return: 1
                at :size_t 0U
                while: at < length(items)
                    if: Interpreter\\state_slot_to_int\\code_like(state (cast: (@@) items\\storage) + at) != 0
                        return: 1
                    at := at + 1U
                return: 0
            # a call, or a group of one line that is one
            calls_alone:
                arena :@KernelArena state\\arena
                if: Interpreter\\state_slot_to_int\\calling(state slot) != 0
                    return: 1
                if: Builder\\list_place_to_int\\cell(state\\list slot) != Builder\\cells\\block && Printer\\arena_place\\field(arena slot) != Printer\\field\\group
                    return: 0
                one :@KernelLmx (cast: (@KernelLmx) slot@)
                if: length(one) != 1U
                    return: 0
                return: Interpreter\\state_slot_to_int\\calls_alone(state (cast: (@@) one\\storage))
            # the statements of the code at slot, in the frame that now stands. A piece that is one declaration declares in that frame, so what it declares stays
            # (`item :int next()`); any other piece has a block of its own for what it declares
            performed:
                arena :@KernelArena state\\arena
                what :int Builder\\list_place_to_int\\cell(state\\list slot)
                field :int Printer\\arena_place\\field(arena slot)
                if: what = Builder\\cells\\declaration || (what != Builder\\cells\\block && field != Printer\\field\\square)
                    return: Interpreter\\state_slot_to_int\\statement(state slot)
                items :@KernelLmx (cast: (@KernelLmx) slot@)
                cells :@@ (cast: (@@) items\\storage)
                if: length(items) = 1U
                    return: Interpreter\\state_slot_to_int\\performed(state cells)
                Interpreter\\state_frame_to_int\\entered_block(state)
                flow :int Interpreter\\flows\\next
                at :size_t 0U
                while: flow = Interpreter\\flows\\next && at < length(items)
                    item :@@ cells + at
                    if: Builder\\list_place_to_int\\cell(state\\list item) = Builder\\cells\\block || Printer\\arena_place\\field(arena item) = Printer\\field\\square
                        flow := Interpreter\\state_slot_to_int\\performed(state item)
                    else:
                        flow := Interpreter\\state_slot_to_int\\statement(state item)
                    ---
                    at := at + 1U
                Interpreter\\state_frame_to_int\\left_block(state)
                return: flow
''')
# `at@ := at@ * 3` alone, handed to an input under `@:`, is a statement of the piece: what stands left of `:=` is no name
lay('interpreter.lm2', '''                            flow := Interpreter\\state_rule_to_int\\refuse(state "a named argument of this form is not interpreted yet")
''', '''                            if: length(pair) != 2U || Interpreter\\state_group_position_to_int\\piece_input(state callee\\parent next) = 0
                                flow := Interpreter\\state_rule_to_int\\refuse(state "a named argument of this form is not interpreted yet")
                            ---
''')
# what a piece that is one declaration declares (`item :int next()`) lives for the call that was given it: the writer's block round that call
lay('interpreter.lm2', '''                stated :@KernelLmx 0
                while: flow = Interpreter\\flows\\next && at < count
''', '''                stated :@KernelLmx 0
                holds_code :int 0
                while: flow = Interpreter\\flows\\next && at < count
''')
lay('interpreter.lm2', '''                                    present[target] := 1
                                    next := target + 1U
                                ---
                                at := at + 1U
                                continue
''', '''                                    present[target] := 1
                                    next := target + 1U
                                    holds_code := 1
                                ---
                                at := at + 1U
                                continue
''')
lay('interpreter.lm2', '''                    flow := Interpreter\\state_group_method_from_count_to_int\\entered(state callee\\parent callee from inputs present)
                    if: flow = Interpreter\\flows\\returned
''', '''                    if: holds_code != 0
                        Interpreter\\state_frame_to_int\\entered_block(state)
                    flow := Interpreter\\state_group_method_from_count_to_int\\entered(state callee\\parent callee from inputs present)
                    if: holds_code != 0
                        Interpreter\\state_frame_to_int\\left_block(state)
                    if: flow = Interpreter\\flows\\returned
''')
# a round group of one assignment is the named actual, `((x := 7))` as `(x := 7)` (piece_call); a square group stays one argument
lay('interpreter.lm2', '''                    valued :@@ cells + at
                    label :@KernelLmx 0
                    given :@KernelLmx Names\\arena_slot\\lookup(arena cells + at)
''', '''                    stands :@@ cells + at
                    inner :@@ cells + at
                    while: Printer\\arena_place\\field(arena inner) = Printer\\field\\group && length((cast: (@KernelLmx) inner@)) = 1U
                        inner := (cast: (@@) ((cast: (@KernelLmx) inner@))\\storage)
                    if: inner != stands
                        inside :@KernelLmx Names\\arena_slot\\lookup(arena inner)
                        if: inside != 0 && Printer\\arena_name_word\\equals(arena inside ":=") != 0 && length((cast: (@KernelLmx) inner@)) = 2U
                            if: Printer\\arena_place\\field(arena (cast: (@@) ((cast: (@KernelLmx) inner@))\\storage)) = Printer\\field\\atom
                                stands := inner
                            ---
                        ---
                    valued :@@ stands
                    label :@KernelLmx 0
                    given :@KernelLmx Names\\arena_slot\\lookup(arena stands)
''')
lay('interpreter.lm2', '''                        pair :@KernelLmx (cast: (@KernelLmx) (cells + at)@)
''', '''                        pair :@KernelLmx (cast: (@KernelLmx) stands@)
''')
# a written list of expressions, `[total + 1, total + 2]`, handed to an Array input is filled in the caller's frame, as one with calls is
lay('interpreter.lm2', '''                    if: Interpreter\\state_slot_to_int\\calling(state (cast: (@@) items\\storage) + at) != 0
                        return: 1
                    at := at + 1U
                return: 0
            # whether the cell is `until: c`''', '''                    if: Printer\\arena_place\\field(arena (cast: (@@) items\\storage) + at) != Printer\\field\\literal
                        return: 1
                    at := at + 1U
                return: 0
            # whether the cell is `until: c`''')
# the call of an input that holds code: a return in it goes out to the frame the piece is written in, a throw: is the receiver's failure first
lay('interpreter.lm2', '''                            ran :int Interpreter\\state_slot_to_int\\performed(state (cast: (@@) entry[0]))
                            state\\frame := caller_frame
''', '''                            ran :int Interpreter\\state_slot_to_int\\performed(state (cast: (@@) entry[0]))
                            state\\frame := caller_frame
                            if: ran = Interpreter\\flows\\leaving
                                state\\skip_to := (cast: (@InterpreterFrame) entry[1])
                                ran := Interpreter\\flows\\thrown
                            if: ran = Interpreter\\flows\\returned
                                if: state\\supplied = 0
                                    state\\supplied := (cast: (@StaticValue) Memory\\count_size\\allocate(1U sizeof(StaticValue)))
                                    if: state\\supplied = 0
                                        return: Interpreter\\flows\\memory
                                    ---
                                Memory\\destination_source_count\\copy(state\\supplied state\\result sizeof(StaticValue))
                                state\\supplied_to := (cast: (@InterpreterFrame) entry[1])
                                ran := Interpreter\\flows\\supplied
''')
lay('interpreter.lm2', '''                        if: flow = Interpreter\\flows\\leaving
                            flow := Interpreter\\flows\\thrown
''', '''                        if: flow = Interpreter\\flows\\leaving
                            flow := Interpreter\\flows\\thrown
                        # a `throw:` of a piece that left its receiver: it is the writer's own `throw:`, past the writer's handlers
                        if: flow = Interpreter\\flows\\thrown && state\\skip_to != 0 && frame\\caller = state\\skip_to
                            state\\skip_to := 0
                            flow := Interpreter\\flows\\leaving
                        # a `return` written in this method's piece: this is the method it leaves, with its value
                        if: flow = Interpreter\\flows\\supplied && frame = state\\supplied_to
                            Memory\\destination_source_count\\copy(state\\result state\\supplied sizeof(StaticValue))
                            state\\supplied_to := 0
                            flow := Interpreter\\flows\\returned
''')
lay('interpreter.lm2', '''flow != Interpreter\\flows\\memory && flow != Interpreter\\flows\\thrown && ''', '''flow != Interpreter\\flows\\memory && flow != Interpreter\\flows\\thrown && flow != Interpreter\\flows\\supplied && flow != Interpreter\\flows\\leaving && ''')
# rows of interpreter_check: how a piece ends, with the receivers read from the text so that they are interpreted
receivers = ('R:\n    thrice:\n        out :@int\n        @: body\n        run:\n            k :int 0\n            ticks :int 0\n            while: k < 3\n                k += 1\n'
             '                body()\n                ticks += 1\n            out@ := ticks * 10 + k\n    ---\n    twice:\n        @: piece\n        run:\n            piece()\n            piece()\n---\n')


def row(main, expected):
    escaped = (receivers + main).replace('\\', '\\\\').replace('"', '\\"').replace('\n', '\\n')
    return '        failed := failed + InterpreterCheck\\text_expected_rule_to_int\\program("%s" %d 0)' % (escaped, expected)


def body(lines):
    return 'main:\n    return: int\n    run:\n' + ''.join('        ' + line + '\n' for line in lines)


rows = ['        # a piece handed to an input ends as the block it is (the author, 24 December): a return leaves the method it is written in, break and continue take the',
        '        # loop of the receiver',
        row(body(['k :int 0', 'm :int 0', 'R\\thrice\\run: @k', '    m += 1', '    return: 5', 'return: m * 10 + k']), 5),
        row('S:\n    out :@int\n    run:\n        out@ := 1\n        k :int 0\n        R\\thrice\\run: @k\n            return\n        out@ := 2\n---\n' + body(['seen :int 0', 'S\\run(@seen)', 'return: seen']), 1),
        row(body(['got :int 0', 'm :int 0', 'R\\thrice\\run: @got', '    m += 1', '    if: m = 2', '        break', 'return: m * 100 + got']), 212),
        row(body(['got :int 0', 'm :int 0', 'R\\thrice\\run: @got', '    m += 1', '    if: m = 2', '        continue', 'return: m * 100 + got']), 323),
        # a piece written in a piece: the return of the inner one leaves the method it is written in, through both receivers
        row(body(['k :int 0', 'm :int 0', 'R\\thrice\\run: @k', '    R\\twice\\run((m += 1, if: m = 3 (return: 100 + m)))', 'return: m']), 103),
        # a throw: of a piece goes to the receiver first, and past the handlers of the method it is written in
        row('F:\n    go:\n        run:\n            throws: Other\n            n :int 0\n            R\\thrice\\run: @n\n                throw: Other()\n            catch:\n                Other:\n                    return\n---\nmain:\n    return: int\n    run:\n        F\\go\\run()\n        catch:\n            Other:\n                return: 1\n        ---\n        return: 0\n', 1)]
lay('interpreter.lm2', '''            # 1 where label names a `lmx` input of group that another declaration of the group names as its TYPE
            is_type:''', '''            # 1 where a call of label stands anywhere in the code of group
            called_in:
                if: label = 0
                    return: 0
                arena :@KernelArena state\\arena
                cells :@@ (cast: (@@) group\\storage)
                at :size_t 0U
                while: at < length(group)
                    cell :@@ cells + at
                    if: Printer\\arena_place\\field(arena cell) = Printer\\field\\frame && Names\\arena_slot\\lookup(arena cell) = label
                        return: 1
                    if: cell@ != 0 && Records\\value\\type_of((cast: (@byte) cell@)) = Types\\arena_to_ref_lmx\\structure(arena)
                        if: Interpreter\\state_group_label_marker_to_int\\called_in(state (cast: (@KernelLmx) cell@) label) != 0
                            return: 1
                        ---
                    at := at + 1U
                return: 0
            # 1 where label names a `lmx` input of group that another declaration of the group names as its TYPE
            is_type:''')
# a handler that takes a failure, a new failure and a method's own `throw:` end the marking
lay('interpreter.lm2', '''                        if: handler = 0
                            return: flow
                        # the places of the catch container''', '''                        if: handler = 0
                            return: flow
                        state\\skip_to := 0
                        # the places of the catch container''')
lay('interpreter.lm2', '''                    state\\thrown := Names\\arena_slot\\lookup(arena failure)
                    return: Interpreter\\flows\\leaving
''', '''                    state\\thrown := Names\\arena_slot\\lookup(arena failure)
                    state\\skip_to := 0
                    return: Interpreter\\flows\\leaving
''')
lay('interpreter.lm2', '''                named :@KernelLmx Names\\arena_bytes_count\\intern(state\\arena "interpreter" 11U)
                if: named = 0
                    return: Interpreter\\flows\\memory
''', '''                named :@KernelLmx Names\\arena_bytes_count\\intern(state\\arena "interpreter" 11U)
                if: named = 0
                    return: Interpreter\\flows\\memory
                state\\skip_to := 0
''')
path = os.path.join(kernel, '..', 'tests', 'interpreter_check.lm2')
text = open(path, encoding='utf-8', newline='').read().split('\n')
last = max(i for i, line in enumerate(text) if 'InterpreterCheck\\text_expected_rule_to_int\\program(' in line)
text[last + 1:last + 1] = rows
open(path, 'w', encoding='utf-8', newline='').write('\n'.join(text))
print('iterate-return laid')
