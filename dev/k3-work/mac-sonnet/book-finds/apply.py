# apply.py KERNELFOLDER, interpreter.lm2, over 217 (9685b27632). NOT PROVEN yet. Two silent faults of the interpreter found by the check of the books:
# 1. A store into a place asks the conversion table, as the translator does: an address goes into a place that takes no pointer only by a route of the table
#    (books/s0115/04b.lm2: `x := @Box` put a piece of the address into an int).
# 2. A `required:` input is asked at the call, before the body (books/s2823/06a.lm2 and s0115/03b.lm2: the body ran).
import sys, os


def lay(name, old, new, count=1):
    path = os.path.join(sys.argv[1], name)
    text = open(path, encoding='utf-8', newline='').read()
    assert text.count(old) == count, (name, text.count(old), old[:140])
    open(path, 'w', encoding='utf-8', newline='').write(text.replace(old, new))


lay('interpreter.lm2', '''        # the names of a block whose head is an Array TYPE, each with its written list, with another Array, or with nothing
        state_holder_type_to_int:''', '''        # 1 where the value is an address and the place takes no pointer and the conversion table gives it no route there (the translator's question)
        state_type_value_to_int_route:
            state :@InterpreterState
            type :@KernelLmx
            value :@StaticValue
            return: int
            none:
                arena :@KernelArena state\\arena
                if: type = 0 || value\\type = 0 || Interpreter\\state_type_to_int\\pointered(state value\\type) = 0 || Interpreter\\state_type_to_int\\pointered(state type) != 0
                    return: 0
                if: Interpreter\\state_type_to_ref_lmx\\element(state type) != 0 || Types\\item_to_ref_lmx\\numeric(type) = Types\\arena_to_ref_lmx\\logical_class(arena)
                    return: 0
                return: (cast: (int) (ConversionTable\\admits\\allowed(arena value\\type type) = 0))
        ---
        # `required:` in the DATA of a group: an actual of this call supplied each input of the block, asked at the call, before the body
        state_holder_to_int_required:
            state :@InterpreterState
            holder :@KernelLmx
            return: int
            supplied:
                arena :@KernelArena state\\arena
                frame :@InterpreterFrame state\\frame
                cells :@@ (cast: (@@) holder\\storage)
                position :size_t 0U
                while: position < frame\\used
                    declarer :@@ (cast: (@@) frame\\declarers[position])
                    if: declarer >= cells && declarer < cells + length(holder)
                        if: position > 63U
                            return: Interpreter\\state_rule_to_int\\refuse(state "a required input past the sixty-fourth is not interpreted yet")
                        if: ((frame\\supplied >> position) & 1ULL) = 0ULL
                            return: Interpreter\\state_rule_to_int\\refuse(state "the call does not supply a required input")
                    position := position + 1U
                # `required: int: x y`: the names stand in the block of the TYPE
                at :size_t 0U
                while: at < length(holder)
                    if: Printer\\arena_place\\field(arena cells + at) = Printer\\field\\frame && Records\\value\\type_of((cast: (@byte) cells[at])) = Types\\arena_to_ref_lmx\\structure(arena)
                        inside :int Interpreter\\state_holder_to_int_required\\supplied(state (cast: (@KernelLmx) cells[at]))
                        if: inside != Interpreter\\flows\\next
                            return: inside
                        ---
                    at := at + 1U
                return: Interpreter\\flows\\next
        ---
        # the names of a block whose head is an Array TYPE, each with its written list, with another Array, or with nothing
        state_holder_type_to_int:''')
lay('interpreter.lm2', '''                        if: inside = Interpreter\\flows\\next && Interpreter\\arena_slot_to_int_context\\block(arena cells + at) != 0
                            inside := Interpreter\\state_holder_to_int_context\\supplied(state modified)
''', '''                        if: inside = Interpreter\\flows\\next && Interpreter\\arena_slot_to_int_context\\block(arena cells + at) != 0
                            inside := Interpreter\\state_holder_to_int_context\\supplied(state modified)
                        if: inside = Interpreter\\flows\\next && Printer\\arena_name_word\\equals(arena Names\\arena_slot\\lookup(arena cells + at) "required") != 0
                            inside := Interpreter\\state_holder_to_int_required\\supplied(state modified)
''')
# the stores
lay('interpreter.lm2', '''                    Memory\\destination_source_count\\copy(record, (cast: (@byte) @address), sizeof(@))
                    return: Interpreter\\flows\\next
                if: InterpreterNumbers\\arena_type_to_ref_char\\module(arena type) != 0''', '''                    Memory\\destination_source_count\\copy(record, (cast: (@byte) @address), sizeof(@))
                    return: Interpreter\\flows\\next
                if: Interpreter\\state_type_value_to_int_route\\none(state type value) != 0
                    return: Interpreter\\state_rule_to_int\\refuse(state "the conversion table has no route from the TYPE of the value to the TYPE of the place")
                if: InterpreterNumbers\\arena_type_to_ref_char\\module(arena type) != 0''')
# the declaration with a value
lay('interpreter.lm2', '''                    flow := Interpreter\\state_record_value_to_int\\loaded(state (cast: (@byte) slot@) state\\answer)
                if: flow != Interpreter\\flows\\next
                    return: flow
                record :@byte Interpreter\\state_type_value_to_ref_byte\\record(state type state\\answer)
''', '''                    flow := Interpreter\\state_record_value_to_int\\loaded(state (cast: (@byte) slot@) state\\answer)
                if: flow != Interpreter\\flows\\next
                    return: flow
                if: Interpreter\\state_type_value_to_int_route\\none(state type state\\answer) != 0
                    return: Interpreter\\state_rule_to_int\\refuse(state "the conversion table has no route from the TYPE of the initial value to the declared TYPE")
                record :@byte Interpreter\\state_type_value_to_ref_byte\\record(state type state\\answer)
''')
# the actual of an input
lay('interpreter.lm2', '''                record :@byte Interpreter\\state_type_value_to_ref_byte_handed\\place(state type answer)
                if: record = 0''', '''                if: Interpreter\\state_type_value_to_int_route\\none(state type answer) != 0
                    return: Interpreter\\state_rule_to_int\\refuse(state "the conversion table has no route from the TYPE of the actual to the TYPE of the input")
                record :@byte Interpreter\\state_type_value_to_ref_byte_handed\\place(state type answer)
                if: record = 0''')
lay('interpreter.lm2', '''                made :@byte Interpreter\\state_type_value_to_ref_byte_handed\\place(state kind given)
''', '''                if: Interpreter\\state_type_value_to_int_route\\none(state kind given) != 0
                    return: Interpreter\\state_rule_to_int\\refuse(state "the conversion table has no route from the TYPE of the actual to the TYPE of the input")
                made :@byte Interpreter\\state_type_value_to_ref_byte_handed\\place(state kind given)
''')
lay('interpreter.lm2', '''                record :@byte Interpreter\\state_type_value_to_ref_byte\\record(state kind answer)
                if: record = 0
                    return: Interpreter\\state_rule_to_int\\refuse(state "a place of this TYPE is not interpreted yet")
                return: Interpreter\\state_slot_name_record_to_int\\declare(state slot name record)''', '''                if: Interpreter\\state_type_value_to_int_route\\none(state kind answer) != 0
                    return: Interpreter\\state_rule_to_int\\refuse(state "the conversion table has no route from the TYPE of the actual to the TYPE of the input")
                record :@byte Interpreter\\state_type_value_to_ref_byte\\record(state kind answer)
                if: record = 0
                    return: Interpreter\\state_rule_to_int\\refuse(state "a place of this TYPE is not interpreted yet")
                return: Interpreter\\state_slot_name_record_to_int\\declare(state slot name record)''')
print('book-finds laid')
