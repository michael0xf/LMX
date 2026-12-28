"""Slice B, step 1 (mac): a letter's call goes by the row of its method, with no interpreter, where it can; where it cannot, the
interpreter's road as today - never a refusal in place of an answer. Stands on coder's pieces in calls.lm2: `placed` and `read`
(apply_rowcall.py) and `filled` (to come).

Usage: python3 -I apply.py KERNELFOLDER
"""
import pathlib
import sys

p = pathlib.Path(sys.argv[1]) / 'exchange.lm2'
b = p.read_bytes()
s = b.decode('utf-8').replace('\r\n', '\n')


def edit(old, new):
    global s
    assert s.count(old) == 1, (s.count(old), old[:120])
    s = s.replace(old, new)


edit('''# A CALL CARRIED BY A LETTER''', '''include: "<setjmp.h>"
# A CALL CARRIED BY A LETTER''')

GROUP = '''        arena_method_group_inputs_value_words:
            arena :@KernelArena
            @KernelLmx: method group inputs
            value :@StaticValue
            words :@@char
            return: int
            # A LETTER'S CALL BY THE ROW OF ITS METHOD, with no interpreter: a `served` code, or -1 where the method is not called so and the interpreter takes it as today
            by_row:
                held :@KernelLmx Tables\\arena_key\\native(arena method)
                if: held = 0 || Records\\value\\type_of((cast: (@byte) held)) != Types\\arena_to_ref_lmx\\structure(arena) || length(held) != 1U
                    return: -1
                held_cells :@@ (cast: (@@) held\\storage)
                if: Names\\arena_slot\\lookup(arena held_cells) = 0 || Printer\\arena_name_word\\equals(arena Names\\arena_slot\\lookup(arena held_cells) "row") = 0
                    return: -1
                number :size_t ((cast: (@size_t) held_cells[0]))@
                kernel_count :size_t ((cast: (@size_t) c.lm_native_row_count))@
                rows :@KernelNativeRow (cast: (@KernelNativeRow) c.lm_native_rows)
                thunks :@@ (cast: (@@) c.lm_native_thunks)
                thunk_count :size_t ((cast: (@size_t) c.lm_native_thunk_count))@
                if: number >= kernel_count
                    number := number - kernel_count
                    if: number >= ((cast: (@size_t) c.lm_program_row_count))@
                        return: -1
                    rows := (cast: (@KernelNativeRow) c.lm_program_rows)
                    thunks := (cast: (@@) c.lm_program_thunks)
                    thunk_count := ((cast: (@size_t) c.lm_program_thunk_count))@
                row :@KernelNativeRow rows + number
                # a row with hidden places or declared failures goes the interpreter's road
                if: (row\\takes & 6U) != 0U || Thread\\item_to_int\\running(Thread\\ref_lmx\\current()) = 0
                    return: -1
                # the result is read back by its TYPE: a system TYPE; another one goes the interpreter's road
                type :@KernelLmx 0
                cells :@@ (cast: (@@) group\\storage)
                at :size_t 0U
                while: at < length(group)
                    name :@KernelLmx Names\\arena_slot\\lookup(arena cells + at)
                    if: name != 0 && Printer\\arena_place\\field(arena cells + at) = Printer\\field\\frame && Printer\\arena_name_word\\equals(arena name "return") != 0
                        described :@KernelLmx (cast: (@KernelLmx) cells[at])
                        if: length(described) != 1U
                            return: -1
                        inner :@@ (cast: (@@) described\\storage)
                        word :@KernelLmx Names\\arena_slot\\lookup(arena inner)
                        if: word = 0 || Printer\\arena_place\\field(arena inner) = Printer\\field\\frame
                            return: -1
                        type := Types\\arena_bytes_description\\get(arena (cast: (@char) word\\storage) length(word))
                        if: type = 0
                            return: -1
                        # a library's number read back by coder's `read` came wrong from a made Thread (interpreter_decimal, `made`): it goes the old road
                        if: InterpreterNumbers\\arena_type_to_ref_char\\module(arena type) != 0
                            return: -1
                    at := at + 1U
                room :size_t length(group) + 2U
                places :@@ (cast: (@@) Memory\\count_size\\allocate(room sizeof(@)))
                actuals :@@ (cast: (@@) Memory\\count_size\\allocate(room sizeof(@)))
                codes :@@ (cast: (@@) Memory\\count_size\\allocate(room sizeof(@)))
                answered :@byte (cast: (@byte) Memory\\count_size\\allocate(64U 1U))
                failed :@byte (cast: (@byte) Memory\\count_size\\allocate(64U 1U))
                served :int -1
                why :@char 0
                if: places = 0 || actuals = 0 || codes = 0 || answered = 0 || failed = 0
                    served := Exchange\\served\\memory
                else:
                    prepared :int Calls\\arena_group_actuals_places_words_to_int\\filled(arena group inputs places @why)
                    if: prepared = 2
                        served := Exchange\\served\\memory
                    if: prepared = 0
                        count :size_t 0U
                        while: places[count] != 0
                            count := count + 1U
                        # a library's number filled into a made Thread came wrong (interpreter_decimal, `made`): such inputs go the old road
                        numbers :int 0
                        each :size_t 0U
                        while: each < count
                            if: InterpreterNumbers\\arena_type_to_ref_char\\module(arena Records\\value\\type_of((cast: (@byte) places[each]))) != 0
                                numbers := 1
                            each := each + 1U
                        if: numbers = 0 && Calls\\arena_formals_count_actuals_codes_to_int\\placed(arena places count actuals codes) = 0
                            # `sys.endturn()` in native code leaves by a long jump to a landing of this call's own
                            turn :@ThreadFields Thread\\item_to_ref_ThreadFields\\fields(Thread\\ref_lmx\\current())
                            outer :@ 0
                            guarding :@ 0
                            if: turn != 0
                                outer := (turn\\landing)@
                                guarding := (turn\\catching)@
                            left :int 0
                            called :int -1
                            point :c.jmp_buf
                            if: outer != 0
                                (turn\\landing)@ := (cast: (@) @point)
                                left := c.setjmp((cast: (@) @point))
                            if: left = 0
                                called := Calls\\row_thunks_count_actuals_result_failure_graph\\call(row thunks thunk_count actuals (cast: (@) answered) (cast: (@) failed) (cast: (@) method\\parent))
                            if: outer != 0
                                (turn\\landing)@ := outer
                            if: left != 0 && turn != 0
                                (turn\\catching)@ := guarding
                            if: left != 0
                                arena\\turn_ended := 1
                                served := Exchange\\served\\done
                            if: left = 0 && called = 0
                                served := Exchange\\served\\done
                                if: type != 0
                                    read :int Calls\\arena_type_answered_value_to_int\\read(arena type answered value)
                                    if: read = 2
                                        served := Exchange\\served\\memory
                                    if: read = 1
                                        words@ := "its result is not a value a letter carries"
                                        served := Exchange\\served\\refused
                Memory\\address\\free(places)
                Memory\\address\\free(actuals)
                Memory\\address\\free(codes)
                Memory\\address\\free(answered)
                Memory\\address\\free(failed)
                return: served
        ---
'''

edit('''        arena_method_inputs_value_words_thrown:
''', GROUP + '''        arena_method_inputs_value_words_thrown:
''')

edit('''                rule :@char 0
                flow :int Interpreter\\arena_group_method_arguments_result_rule_to_int\\run(arena group method inputs value @rule 1 thrown 1)
''', '''                by_machine :int Exchange\\arena_method_group_inputs_value_words\\by_row(arena method group inputs value words)
                if: by_machine >= 0
                    return: by_machine
                rule :@char 0
                flow :int Interpreter\\arena_group_method_arguments_result_rule_to_int\\run(arena group method inputs value @rule 1 thrown 1)
''')
p.write_bytes(s.replace('\n', '\r\n' if b'\r\n' in b else '\n').encode('utf-8'))
