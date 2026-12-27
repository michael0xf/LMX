"""A compiled method called by its row, the pieces that ask no interpreter (opus, plan A; mac's letters stand on them):
the addresses the thunk reads for the formals, and the value of its answer by TYPE. The interpreter calls the same.

Usage: python3 -I apply_rowcall.py TREE
"""
import pathlib
import sys

tree = pathlib.Path(sys.argv[1])
kernel = tree / 'lmx-dev/kernel-3/kernel'


def edit(name, pairs):
    p = kernel / name
    b = p.read_bytes()
    s = b.decode('utf-8').replace('\r\n', '\n')
    for old, new in pairs:
        assert s.count(old) == 1, (name, s.count(old), old[:120])
        s = s.replace(old, new)
    p.write_bytes(s.replace('\n', '\r\n' if b'\r\n' in b else '\n').encode('utf-8'))


GROUPS = '''        # THE PIECES OF A CALL BY A ROW, with no interpreter: a letter and a call by an address use them, and so does the interpreter.
        # 1 where the TYPE is a pointer that aims at a signature, a Structure with inputs and a `return:`
        arena_type_to_int_signature:
            arena :@KernelArena
            type :@KernelLmx
            return: int
            aimed:
                if: type = 0
                    return: 0
                fields :@KernelTypeFields (cast: (@KernelTypeFields) type\\storage)
                if: fields\\family != Types\\arena_to_ref_lmx\\pointer(arena) || Types\\arena_type_to_int\\bigint_cell(arena type) != 0
                    return: 0
                over :@KernelLmx (cast: (@KernelLmx) (fields\\target)@)
                if: over = 0 || over = Types\\arena_to_ref_lmx\\structure(arena)
                    return: 0
                of :@KernelTypeFields (cast: (@KernelTypeFields) over\\storage)
                if: of\\family != Types\\arena_to_ref_lmx\\structure(arena) || of\\target = 0
                    return: 0
                shape :@KernelLmx (cast: (@KernelLmx) (of\\target)@)
                cells :@@ (cast: (@@) shape\\storage)
                at :size_t 0U
                while: at < length(shape)
                    word :@KernelLmx Names\\arena_slot\\lookup(arena cells + at)
                    if: word != 0 && Printer\\arena_place\\field(arena cells + at) = Printer\\field\\frame && Printer\\arena_name_word\\equals(arena word "return") != 0
                        return: 1
                    at := at + 1U
                return: 0
        ---
        # what the thunk of a row reads for each formal, by the places of the formals (records): the record; an Array by the address of the pointer to it; an input of a signature by
        # the machine code of the method whose address it holds, kept in codes. 0 done; 1 where such a method has no machine code
        arena_formals_count_actuals_codes_to_int:
            arena :@KernelArena
            formals :@@
            count :size_t
            actuals :@@
            codes :@@
            return: int
            placed:
                at :size_t 0U
                while: at < count
                    record :@byte (cast: (@byte) formals[at])
                    actuals[at] := (cast: (@) record)
                    type :@KernelLmx Records\\value\\type_of(record)
                    if: Calls\\arena_type_to_int_signature\\aimed(arena type) != 0
                        named_method :@byte (cast: (@byte) ((cast: (@@) record))[0])
                        if: named_method != 0 && Arena\\arena_address\\held_record(arena named_method) != 0
                            codes[at] := Interpreter\\arena_method_to_ref\\coded(arena (cast: (@KernelLmx) named_method))
                            if: codes[at] = 0
                                return: 1
                            actuals[at] := (cast: (@) (codes + at))
                    if: ((cast: (@KernelTypeFields) type\\storage))\\family = Types\\arena_to_ref_lmx\\characters(arena)
                        actuals[at] := (cast: (@) (formals + at))
                    at := at + 1U
                return: 0
        ---
        # the value of what machine code answered in bytes of TYPE type: 0 done, 1 a value that is no integer of a TYPE read so, 2 memory
        arena_type_answered_value_to_int:
            arena :@KernelArena
            type :@KernelLmx
            answered :@byte
            value :@StaticValue
            return: int
            read:
                value\\floating := 0
                value\\exponent := 0
                holding :@KernelTypeFields (cast: (@KernelTypeFields) type\\storage)
                # a string is its characters, and its value the address of the first of them, a pointer to their TYPE, as in C
                if: holding\\family = Types\\arena_to_ref_lmx\\characters(arena)
                    text :@KernelLmx (cast: (@KernelLmx) answered)
                    of_one :@KernelLmx Builder\\arena_type_count\\pointers(arena (cast: (@KernelLmx) (holding\\target)@) 1U 0)
                    if: of_one = 0
                        return: 2
                    value\\state := Static\\states\\known
                    value\\negative := 0
                    value\\type := of_one
                    value\\magnitude := (cast: (ulonglong) (cast: (uintptr_t) text\\storage))
                    # an empty string has no storage, and its address is not 0
                    if: text\\storage = 0
                        empty :@char ""
                        value\\magnitude := (cast: (ulonglong) (cast: (uintptr_t) empty))
                    return: 0
                if: holding\\family = Types\\arena_to_ref_lmx\\pointer(arena) && Types\\arena_type_to_int\\bigint_cell(arena type) = 0
                    value\\state := Static\\states\\known
                    value\\negative := 0
                    value\\type := type
                    value\\magnitude := (cast: (ulonglong) ((cast: (@uintptr_t) answered))@)
                    return: 0
                if: InterpreterNumbers\\arena_type_to_ref_char\\module(arena type) != 0
                    if: InterpreterNumbers\\type_cell_value_to_int\\held(type answered value) != Interpreter\\flows\\next
                        return: 2
                    return: 0
                if: Types\\item_to_ref_lmx\\numeric(type) = Types\\arena_to_ref_lmx\\floating_class(arena)
                    value\\state := Static\\states\\known
                    value\\negative := 0
                    value\\magnitude := 0ULL
                    value\\type := type
                    value\\floating := 2
                    value\\slot := 0
                    if: type = Literal\\arena_spelled\\system(arena "float")
                        value\\floated := (cast: (ldouble) ((cast: (@float) answered))@)
                        return: 0
                    if: type = Literal\\arena_spelled\\system(arena "double")
                        value\\floated := (cast: (ldouble) ((cast: (@double) answered))@)
                        return: 0
                    value\\floated := ((cast: (@ldouble) answered))@
                    return: 0
                # an integer: asked of a record of this method's own, the TYPE and then its bytes
                shelf :@@ (cast: (@@) Memory\\count_size\\allocate(5U sizeof(@)))
                if: shelf = 0
                    return: 2
                shelf[0] := (cast: (@) type)
                Memory\\destination_source_count\\copy((cast: (@byte) (shelf + 1)) answered Types\\item\\bytes(type))
                exact :int Numbers\\arena_record_to_int\\exact(arena (cast: (@byte) (shelf + 1)) @(value\\negative) @(value\\magnitude) @(value\\exponent))
                if: exact != 0
                    value\\state := Static\\states\\known
                    value\\floating := 1
                    value\\type := 0
                else:
                    Static\\arena_record_result_to_int\\literal(arena (cast: (@byte) (shelf + 1)) value)
                Memory\\address\\free(shelf)
                if: exact != 0
                    return: 0
                if: value\\state != Static\\states\\known || value\\floating != 0
                    return: 1
                return: 0
        ---
'''

edit('calls.lm2', [
    ('''        arena_graph_body:
            arena :@KernelArena
''', GROUPS + '''        arena_graph_body:
            arena :@KernelArena
'''),
])

edit('interpreter.lm2', [
    # by_row: the addresses the thunk reads, by the shared piece
    ('''                    # an input of a signature holds the address of a method, which is a node of the graph: machine code calls it, so it is given the method's own machine
                    # code; where there is none, the callee is interpreted
                    if: Interpreter\\state_type_to_ref_lmx_record\\signature(state Records\\value\\type_of(record)) != 0
                        named_method :@byte (cast: (@byte) ((cast: (@@) record))[0])
                        if: named_method != 0 && Arena\\arena_address\\held_record(arena named_method) != 0
                            codes[at] := Interpreter\\arena_method_to_ref\\coded(arena (cast: (@KernelLmx) named_method))
                            if: codes[at] = 0
                                Memory\\address\\free(actuals)
                                Memory\\address\\free(codes)
                                Memory\\address\\free(answered)
                                Memory\\address\\free(failed)
                                return: Interpreter\\flows\\next
                            actuals[at] := (cast: (@) (codes + at))
                    # an Array is passed by the address of a pointer to it
                    if: ((cast: (@KernelTypeFields) Records\\value\\type_of(record)\\storage))\\family = Types\\arena_to_ref_lmx\\characters(arena)
                        actuals[at] := (cast: (@) (formals + at))
                    at := at + 1U
''', '''                    at := at + 1U
                # an input of a signature whose method has no machine code: the callee is interpreted
                if: Calls\\arena_formals_count_actuals_codes_to_int\\placed(arena formals count actuals codes) != 0
                    Memory\\address\\free(actuals)
                    Memory\\address\\free(codes)
                    Memory\\address\\free(answered)
                    Memory\\address\\free(failed)
                    return: Interpreter\\flows\\next
'''),
    # loaded: a value of a TYPE that is given, by the shared piece
    ('''                if: holding\\family = Types\\arena_to_ref_lmx\\absent_size(state\\arena)
                    return: Interpreter\\state_rule_to_int\\refuse(state "a read of a place that holds no value")
''', '''                if: holding\\family = Types\\arena_to_ref_lmx\\absent_size(state\\arena)
                    return: Interpreter\\state_rule_to_int\\refuse(state "a read of a place that holds no value")
                if: worded = 0
                    got :int Calls\\arena_type_answered_value_to_int\\read(state\\arena type record value)
                    if: got = 2
                        return: Interpreter\\flows\\memory
                    if: got = 1
                        return: Interpreter\\state_rule_to_int\\refuse(state "a value that is no integer is not interpreted yet")
                    return: Interpreter\\flows\\next
'''),
])
print('applied rowcall')
