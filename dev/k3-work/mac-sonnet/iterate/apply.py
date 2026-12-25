# apply.py KERNELFOLDER (layout.lm2, interpreter.lm2), over 208 (167b64bda) with ../lists-groups and ../group-count: code handed to an input, `cycles\iterate: item :int numbers\next()` and its body
# (LMX_semantics 7.7.1). The actual is not computed: the input holds the address of an entry, the cell of the code and the caller's frame; calling the input runs the cell in that
# frame, so it sees and keeps the caller's names (`item` is declared there once and updated), and a break, a return or a throw goes on as from the callee's own statement.
import sys, os

kernel = sys.argv[1]


def lay(name, old, new):
    path = os.path.join(kernel, name)
    text = open(path, encoding='utf-8').read()
    assert text.count(old) == 1, (name, text.count(old), old[:140])
    open(path, 'w', encoding='utf-8', newline='\n').write(text.replace(old, new))


lay('layout.lm2', '''            structured_count :size_t, structured_room :size_t
''', '''            structured_count :size_t, structured_room :size_t
            # the code handed to inputs: an entry a pair, the cell and the frame it was written in; one for each pair
            codes :@@
            codes_count :size_t, codes_room :size_t
''')
lay('interpreter.lm2', '''                state\\structured := 0
''', '''                state\\structured := 0
                state\\codes := 0
                state\\codes_count := 0U
                state\\codes_room := 0U
''')
# the call: an actual that is code is kept, not computed
lay('interpreter.lm2', '''                            listed_as :@KernelLmx 0
''', '''                            if: Interpreter\\state_code_group_to_int\\bare_inputs(state callee\\parent) != 0 && Interpreter\\state_slot_to_int\\code_like(state valued) != 0
                                entry :@@ Interpreter\\state_code_slot_to_ref_ref\\kept(state valued)
                                if: entry = 0
                                    flow := Interpreter\\flows\\memory
                                else:
                                    handed_code :@StaticValue state\\answer
                                    handed_code\\state := Static\\states\\known
                                    handed_code\\negative := 0
                                    handed_code\\floating := 0
                                    handed_code\\exponent := 0
                                    handed_code\\type := Types\\arena_to_ref_lmx\\pointer(state\\arena)
                                    handed_code\\magnitude := (cast: (ulonglong) (cast: (uintptr_t) entry))
                                    Memory\\destination_source_count\\copy(state\\values + from + target, state\\answer, sizeof(StaticValue))
                                    present[target] := 1
                                    next := target + 1U
                                ---
                                at := at + 1U
                                continue
                            listed_as :@KernelLmx 0
''')
# the call of an input that holds code
lay('interpreter.lm2', '''                    if: held_at != 0 && held_at@ != 0
                        labels := Interpreter\\state_type_to_ref_lmx_record\\signature(state Records\\value\\type_of((cast: (@byte) held_at@)))
''', '''                    if: held_at != 0 && held_at@ != 0 && length(holder) = 0U && state\\codes_count != 0U
                        entry :@@ Interpreter\\state_record_to_ref_ref\\coded(state (cast: (@byte) held_at@))
                        if: entry != 0
                            caller_frame :@InterpreterFrame state\\frame
                            state\\frame := (cast: (@InterpreterFrame) entry[1])
                            ran :int Interpreter\\state_slot_to_int\\performed(state (cast: (@@) entry[0]))
                            state\\frame := caller_frame
                            if: ran = Interpreter\\flows\\next
                                state\\answer\\state := Static\\states\\none
                            return: ran
                    if: held_at != 0 && held_at@ != 0
                        labels := Interpreter\\state_type_to_ref_lmx_record\\signature(state Records\\value\\type_of((cast: (@byte) held_at@)))
''')
lay('interpreter.lm2', '''            # whether the cell at slot is a call, `f(x)` or a path whose last step is one, `a\\f(x)`
            calling:
''', '''            # whether the actual is code and no value: a declaration, or a group or a square holding a declaration or an assignment
            code_like:
                arena :@KernelArena state\\arena
                what :int Builder\\list_place_to_int\\cell(state\\list slot)
                if: what = Builder\\cells\\declaration
                    return: 1
                field :int Printer\\arena_place\\field(arena slot)
                if: what != Builder\\cells\\block && field != Printer\\field\\square
                    return: 0
                items :@KernelLmx (cast: (@KernelLmx) slot@)
                at :size_t 0U
                while: at < length(items)
                    item :@@ (cast: (@@) items\\storage) + at
                    kind :int Builder\\list_place_to_int\\cell(state\\list item)
                    # `[total := total + item]` alone: a square inside the body's group
                    if: (kind = Builder\\cells\\block || Printer\\arena_place\\field(arena item) = Printer\\field\\square) && Interpreter\\state_slot_to_int\\code_like(state item) != 0
                        return: 1
                    if: kind = Builder\\cells\\declaration
                        return: 1
                    if: kind = Builder\\cells\\operation
                        sign :@KernelLmx Names\\arena_slot\\lookup(arena item)
                        if: sign != 0 && length(sign) > 1U && ((cast: (@char) sign\\storage))[length(sign) - 1U] = '=' && Printer\\arena_name_word\\equals(arena sign "!=") = 0 && Printer\\arena_name_word\\equals(arena sign "==") = 0 && Printer\\arena_name_word\\equals(arena sign "<=") = 0 && Printer\\arena_name_word\\equals(arena sign ">=") = 0
                            return: 1
                    at := at + 1U
                return: 0
            # the statements of the code at slot, in the frame that now stands
            performed:
                arena :@KernelArena state\\arena
                what :int Builder\\list_place_to_int\\cell(state\\list slot)
                field :int Printer\\arena_place\\field(arena slot)
                if: what = Builder\\cells\\declaration || (what != Builder\\cells\\block && field != Printer\\field\\square)
                    return: Interpreter\\state_slot_to_int\\statement(state slot)
                items :@KernelLmx (cast: (@KernelLmx) slot@)
                at :size_t 0U
                while: at < length(items)
                    item :@@ (cast: (@@) items\\storage) + at
                    flow :int Interpreter\\flows\\next
                    if: Builder\\list_place_to_int\\cell(state\\list item) = Builder\\cells\\block || Printer\\arena_place\\field(arena item) = Printer\\field\\square
                        flow := Interpreter\\state_slot_to_int\\performed(state item)
                    else:
                        flow := Interpreter\\state_slot_to_int\\statement(state item)
                    if: flow != Interpreter\\flows\\next
                        return: flow
                    at := at + 1U
                return: Interpreter\\flows\\next
            # whether the cell at slot is a call, `f(x)` or a path whose last step is one, `a\\f(x)`
            calling:
''')
lay('interpreter.lm2', '''        # AN INPUT THAT IS ANOTHER INPUT'S TYPE''', '''        state_code_slot_to_ref_ref:
            state :@InterpreterState
            slot :@@
            return: @@
            # the entry of the code at slot written in the frame that now stands, made once
            kept:
                at :size_t 0U
                while: at < state\\codes_count
                    one :@@ (cast: (@@) state\\codes[at])
                    if: one[0] = (cast: (@) slot) && one[1] = (cast: (@) state\\frame)
                        return: one
                    at := at + 1U
                if: state\\codes_count = state\\codes_room
                    room :size_t state\\codes_room * 2U + 4U
                    wider :@@ (cast: (@@) Memory\\count_size\\allocate(room sizeof(@)))
                    if: wider = 0
                        return: 0
                    if: state\\codes_count != 0U
                        Memory\\destination_source_count\\copy(wider state\\codes state\\codes_count * sizeof(@))
                    Memory\\address\\free(state\\codes)
                    state\\codes := wider
                    state\\codes_room := room
                made :@@ (cast: (@@) Memory\\count_size\\allocate(2U sizeof(@)))
                if: made = 0
                    return: 0
                made[0] := (cast: (@) slot)
                made[1] := (cast: (@) state\\frame)
                state\\codes[state\\codes_count] := (cast: (@) made)
                state\\codes_count := state\\codes_count + 1U
                return: made
        ---
        state_code_group_to_int:
            state :@InterpreterState
            group :@KernelLmx
            return: int
            # whether the group declares inputs under `@:`, which alone take code
            bare_inputs:
                arena :@KernelArena state\\arena
                cells :@@ (cast: (@@) group\\storage)
                at :size_t 0U
                while: at < length(group)
                    if: Printer\\arena_place\\field(arena cells + at) = Printer\\field\\frame
                        word :@KernelLmx Names\\arena_slot\\lookup(arena cells + at)
                        if: word != 0 && Printer\\arena_name_word\\equals(arena word "@") != 0
                            return: 1
                        ---
                    at := at + 1U
                return: 0
        ---
        state_record_to_ref_ref:
            state :@InterpreterState
            record :@byte
            return: @@
            # the entry of code that the place at record holds, 0 where it holds none
            coded:
                if: Interpreter\\state_type_to_int\\pointered(state Records\\value\\type_of(record)) = 0
                    return: 0
                if: Interpreter\\state_record_value_to_int\\loaded(state record state\\answer) != Interpreter\\flows\\next
                    return: 0
                at :size_t 0U
                while: at < state\\codes_count
                    if: (cast: (ulonglong) (cast: (uintptr_t) state\\codes[at])) = state\\answer\\magnitude
                        return: (cast: (@@) state\\codes[at])
                    at := at + 1U
                return: 0
        ---
        # AN INPUT THAT IS ANOTHER INPUT'S TYPE''')
print('iterate laid')
