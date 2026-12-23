# interpreter step 4: pointers to places
import io
def rd(p): return io.open(p,encoding='utf-8',newline='').read()
def wr(p,s): io.open(p,'w',encoding='utf-8',newline='').write(s)
F='dev/k3-work/fifth/kernel-3/'
s=rd(F+'kernel/interpreter.lm2')
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:100]); s=s.replace(a,b)

rep("""# continue, `return:`, calls by name and by path.""","""# continue, `return:`, calls by name and by path, pointers to places (`@x`, `p@`, a write through them; a pointer is the address of a record of an activation).""")

# the TYPE of a head, a read and a write of a record
a=s.index("    # value converted into the integer TYPE of a place and written there")
b=s.index("    state_slot_to_int:\n",a)
s=s[:a]+"""    state_type_to_int:
        state :@InterpreterState
        type :@KernelLmx
        return: int
        # 1 where the TYPE is a pointer
        pointered:
            if: type = 0
                return: 0
            fields :@KernelTypeFields (cast: (@KernelTypeFields) type\\storage)
            return: (cast: (int) (fields\\family = Types\\arena_to_ref_lmx\\pointer(state\\arena)))
    ---
    # the TYPE that a head word spells: a system TYPE, or pointers to one as often as the word has marks; 0 for any other
    state_word_to_ref_lmx:
        state :@InterpreterState
        word :@KernelLmx
        return: @KernelLmx
        typed:
            arena :@KernelArena state\\arena
            if: word = 0
                return: 0
            ats :size_t Builder\\word\\ats(word)
            if: ats = 0U
                return: Types\\arena_spelling\\system(arena word)
            if: ats >= length(word)
                return: 0
            named :@KernelLmx Names\\arena_bytes_count\\intern(arena, (cast: (@char) word\\storage) + ats, length(word) - ats)
            if: named = 0
                return: 0
            base :@KernelLmx Types\\arena_spelling\\system(arena named)
            if: base = 0
                return: 0
            return: Builder\\arena_type_count\\pointers(arena base ats 0)
    ---
    # the TYPE that the cell at slot spells: a word, or the Frame `@` over one (`return: @int`)
    state_slot_to_ref_lmx:
        state :@InterpreterState
        slot :@@
        return: @KernelLmx
        spelled:
            arena :@KernelArena state\\arena
            word :@KernelLmx Names\\arena_slot\\lookup(arena slot)
            if: Printer\\arena_place\\field(arena slot) != Printer\\field\\frame || Printer\\arena_name_word\\equals(arena word "@") = 0
                return: Interpreter\\state_word_to_ref_lmx\\typed(state word)
            holder :@KernelLmx (cast: (@KernelLmx) slot@)
            if: length(holder) != 1U
                return: 0
            inner :@KernelLmx Interpreter\\state_slot_to_ref_lmx\\spelled(state (cast: (@@) holder\\storage))
            if: inner = 0
                return: 0
            return: Builder\\arena_type_count\\pointers(arena inner 1U 0)
    ---
    # a record read and written: of an integer TYPE, or of a pointer one, whose number is the address
    state_record_value_to_int:
        state :@InterpreterState
        record :@byte
        value :@StaticValue
        return: int
        loaded:
            arena :@KernelArena state\\arena
            type :@KernelLmx Records\\value\\type_of(record)
            value\\floating := 0
            value\\exponent := 0
            if: Interpreter\\state_type_to_int\\pointered(state type) != 0
                value\\state := Static\\states\\known
                value\\negative := 0
                value\\type := type
                value\\magnitude := (cast: (ulonglong) ((cast: (@uintptr_t) record))@)
                return: Interpreter\\flows\\next
            Static\\arena_record_result_to_int\\literal(arena record value)
            if: value\\state != Static\\states\\known || value\\floating != 0
                return: Interpreter\\state_rule_to_int\\refuse(state "a value that is no integer is not interpreted yet")
            return: Interpreter\\flows\\next
        # value converted into the TYPE of the place and written there: an integer keeps the low bits (:209), a pointer place takes a pointer of its TYPE or 0
        stored:
            arena :@KernelArena state\\arena
            type :@KernelLmx Records\\value\\type_of(record)
            if: Interpreter\\state_type_to_int\\pointered(state type) != 0
                if: value\\type != type && (value\\type != 0 || value\\magnitude != 0ULL)
                    return: Interpreter\\state_rule_to_int\\refuse(state "a pointer place takes a pointer of its TYPE or 0")
                address :uintptr_t (cast: (uintptr_t) value\\magnitude)
                Memory\\destination_source_count\\copy(record, (cast: (@byte) @address), sizeof(@))
                return: Interpreter\\flows\\next
            if: Interpreter\\state_type_to_int\\pointered(state value\\type) != 0 || Static\\arena_type_to_int\\scalar(arena type) = 0
                return: Interpreter\\state_rule_to_int\\refuse(state "a write into a place of this TYPE is not interpreted yet")
            if: Types\\item_to_ref_lmx\\numeric(type) = Types\\arena_to_ref_lmx\\logical_class(arena) && value\\magnitude > 1ULL
                return: Interpreter\\state_rule_to_int\\refuse(state "a write into a place of this TYPE is not interpreted yet")
            width :size_t Types\\item\\bytes(type)
            ulonglong: bits := Static\\arena_type_negative_magnitude_to_ulonglong\\bits(arena type value\\negative value\\magnitude)
            byte_value :uchar (cast: (uchar) bits)
            short_value :ushort (cast: (ushort) bits)
            int_value :uint (cast: (uint) bits)
            source :@byte (cast: (@byte) @bits)
            if: width = sizeof(uchar)
                source := (cast: (@byte) @byte_value)
            if: width = sizeof(ushort)
                source := (cast: (@byte) @short_value)
            if: width = sizeof(uint)
                source := (cast: (@byte) @int_value)
            Memory\\destination_source_count\\copy(record source width)
            return: Interpreter\\flows\\next
    ---
    # a record of its own for a new place of the TYPE with the value converted into it; 0 where the TYPE does not take the value or memory is short
    state_type_value_to_ref_byte:
        state :@InterpreterState
        type :@KernelLmx
        value :@StaticValue
        return: @byte
        record:
            arena :@KernelArena state\\arena
            if: type = 0
                return: 0
            if: Interpreter\\state_type_to_int\\pointered(state type) != 0
                if: value\\type != type && (value\\type != 0 || value\\magnitude != 0ULL)
                    return: 0
                address :uintptr_t (cast: (uintptr_t) value\\magnitude)
                return: Records\\arena_description_source\\write(arena type @address)
            if: Interpreter\\state_type_to_int\\pointered(state value\\type) != 0 || Static\\arena_type_to_int\\scalar(arena type) = 0
                return: 0
            return: Types\\arena_type_negative_magnitude_to_ref_byte\\kept(arena type value\\negative value\\magnitude)
    ---
"""+s[b:]

# reading a name
rep("""                    # a place is a record that bears the declared name: its TYPE and its number (a numeral of the graph, which bears its digits, is read as the builder reads it)
                    answer\\floating := 0
                    answer\\exponent := 0
                    Static\\arena_record_result_to_int\\literal(arena (cast: (@byte) found@) answer)
                else:""","""                    # a place is a record that bears the declared name: its TYPE and its number (a numeral of the graph, which bears its digits, is read as the builder reads it)
                    return: Interpreter\\state_record_value_to_int\\loaded(state (cast: (@byte) found@) answer)
                else:""")

# operations: dereference, address, pointers as operands
rep("""            if: Printer\\arena_name_word\\equals(arena name "\\\\") != 0
                return: called()
            code :int""","""            if: Printer\\arena_name_word\\equals(arena name "\\\\") != 0
                return: called()
            if: Printer\\arena_name_word\\equals(arena name "var@") != 0
                flow :int targeted()
                if: flow != Interpreter\\flows\\next
                    return: flow
                return: Interpreter\\state_record_value_to_int\\loaded(state state\\target state\\answer)
            if: Printer\\arena_name_word\\equals(arena name "@") != 0
                return: addressed()
            code :int""")
rep("""                if: decided != 0
                    value :@StaticValue state\\answer""","""                if: decided != 0
                    value :@StaticValue state\\answer""")
rep("""                    if: flow = Interpreter\\flows\\next
                        other :@StaticValue 0
                        if: length(holder) = 2U
                            other := state\\values + at + 1U
                        if: Static\\arena_sign_left_right_result_to_int\\applied(arena sign state\\values + at, other, state\\answer) != Static\\outcomes\\known
                            flow := Interpreter\\state_rule_to_int\\refuse(state "an operation with no value")""","""                    if: flow = Interpreter\\flows\\next
                        other :@StaticValue 0
                        if: length(holder) = 2U
                            other := state\\values + at + 1U
                        points :int Interpreter\\state_type_to_int\\pointered(state (state\\values + at)\\type)
                        if: other != 0
                            points := (cast: (int) (points != 0 || Interpreter\\state_type_to_int\\pointered(state other\\type) != 0))
                        if: points != 0
                            flow := Interpreter\\state_code_left_right_to_int\\compared(state code state\\values + at, other)
                        else:
                            if: Static\\arena_sign_left_right_result_to_int\\applied(arena sign state\\values + at, other, state\\answer) != Static\\outcomes\\known
                                flow := Interpreter\\state_rule_to_int\\refuse(state "an operation with no value")""")

# the target of a write and the address of a place, beside `assigned`
rep("""        # `target := value` and `target op= value`: the target is a place of a frame that the activation sees
        assigned:""","""        # the record that the cell at slot names as a place to read or write, into state\\target: a name of a place that the activation sees, or `p@`, the record that the
        # pointer holds the address of, checked before anything is done with it (:1445 «an invalid write is found in the `test` phase»)
        targeted:
            arena :@KernelArena state\\arena
            state\\target := 0
            if: Printer\\arena_place\\field(arena slot) != Printer\\field\\frame
                found :@@ Interpreter\\state_name_to_ref_ref\\visible(state Names\\arena_slot\\lookup(arena slot))
                if: found = 0
                    return: Interpreter\\state_rule_to_int\\refuse(state "a write to what is no place of an activation is not interpreted yet")
                state\\target := (cast: (@byte) found@)
                return: Interpreter\\flows\\next
            holder :@KernelLmx (cast: (@KernelLmx) slot@)
            if: Printer\\arena_name_word\\equals(arena Names\\arena_slot\\lookup(arena slot) "var@") = 0 || length(holder) != 1U
                return: Interpreter\\state_rule_to_int\\refuse(state "a target of this form is not interpreted yet")
            flow :int Interpreter\\state_slot_to_int\\computed(state (cast: (@@) holder\\storage))
            if: flow != Interpreter\\flows\\next
                return: flow
            answer :@StaticValue state\\answer
            if: Interpreter\\state_type_to_int\\pointered(state answer\\type) = 0
                return: Interpreter\\state_rule_to_int\\refuse(state "a dereference of what is no pointer")
            if: answer\\magnitude = 0ULL
                return: Interpreter\\state_rule_to_int\\refuse(state "a dereference of a null pointer")
            pointee :@byte (cast: (@byte) (cast: (uintptr_t) answer\\magnitude))
            if: Arena\\arena_address\\owns_value(arena pointee) = 0
                return: Interpreter\\state_rule_to_int\\refuse(state "a pointer to what the interpreter holds no record of")
            state\\target := pointee
            return: Interpreter\\flows\\next
        # `@x`: the address of a place of an activation, a pointer to its TYPE
        addressed:
            arena :@KernelArena state\\arena
            holder :@KernelLmx (cast: (@KernelLmx) slot@)
            if: length(holder) != 1U || Printer\\arena_place\\field(arena (cast: (@@) holder\\storage)) = Printer\\field\\frame
                return: Interpreter\\state_rule_to_int\\refuse(state "an address of this form is not interpreted yet")
            found :@@ Interpreter\\state_name_to_ref_ref\\visible(state Names\\arena_slot\\lookup(arena (cast: (@@) holder\\storage)))
            if: found = 0
                return: Interpreter\\state_rule_to_int\\refuse(state "the address of what is no place of an activation is not interpreted yet")
            record :@byte (cast: (@byte) found@)
            type :@KernelLmx Builder\\arena_type_count\\pointers(arena Records\\value\\type_of(record) 1U 0)
            if: type = 0
                return: Interpreter\\flows\\memory
            answer :@StaticValue state\\answer
            answer\\state := Static\\states\\known
            answer\\negative := 0
            answer\\floating := 0
            answer\\exponent := 0
            answer\\type := type
            answer\\magnitude := (cast: (ulonglong) (cast: (uintptr_t) record))
            return: Interpreter\\flows\\next
        # `target := value` and `target op= value`
        assigned:""")

# assigned: use targeted()
a=s.index("            found :@@ Interpreter\\state_name_to_ref_ref\\visible(state Names\\arena_slot\\lookup(arena cells))\n")
b=s.index("            flow :int Interpreter\\state_slot_to_int\\computed(state cells + 1U)\n",a)
s=s[:a]+"""            aimed :int Interpreter\\state_slot_to_int\\targeted(state cells)
            if: aimed != Interpreter\\flows\\next
                return: aimed
            record :@byte state\\target
"""+s[b:]
rep("""                left :@StaticValue state\\values + at
                left\\floating := 0
                left\\exponent := 0
                Static\\arena_record_result_to_int\\literal(arena record left)""","""                left :@StaticValue state\\values + at
                if: Interpreter\\state_type_to_int\\pointered(state Records\\value\\type_of(record)) != 0
                    return: Interpreter\\state_rule_to_int\\refuse(state "arithmetic on a pointer is not interpreted yet")
                held :int Interpreter\\state_record_value_to_int\\loaded(state record left)
                if: held != Interpreter\\flows\\next
                    return: held""")

# stepped: use targeted()
a=s.index("            found :@@ Interpreter\\state_name_to_ref_ref\\visible(state Names\\arena_slot\\lookup(arena (cast: (@@) holder\\storage)))\n            if: found = 0\n                return: Interpreter\\state_rule_to_int\\refuse(state \"a write to what is no place")
b=s.index("            ulonglong: bits := Static\\arena_type_negative_magnitude_to_ulonglong\\bits(arena Records\\value\\type_of(record)",a)
s=s[:a]+"""            aimed :int Interpreter\\state_slot_to_int\\targeted(state (cast: (@@) holder\\storage))
            if: aimed != Interpreter\\flows\\next
                return: aimed
            record :@byte state\\target
            if: Interpreter\\state_type_to_int\\pointered(state Records\\value\\type_of(record)) != 0
                return: Interpreter\\state_rule_to_int\\refuse(state "arithmetic on a pointer is not interpreted yet")
            answer :@StaticValue state\\answer
            read :int Interpreter\\state_record_value_to_int\\loaded(state record answer)
            if: read != Interpreter\\flows\\next
                return: read
"""+s[b:]

# declarations
rep("""                type := Types\\arena_spelling\\system(arena head)
                flow := Interpreter\\state_slot_to_int\\computed(state (cast: (@@) holder\\storage) + 2U)""","""                type := Interpreter\\state_word_to_ref_lmx\\typed(state head)
                flow := Interpreter\\state_slot_to_int\\computed(state (cast: (@@) holder\\storage) + 2U)""")
rep("""                answer :@StaticValue state\\answer
                answer\\floating := 0
                answer\\exponent := 0
                Static\\arena_record_result_to_int\\literal(arena (cast: (@byte) slot@) answer)
                if: answer\\state != Static\\states\\known || answer\\floating != 0
                    return: Interpreter\\state_rule_to_int\\refuse(state "a place with no integer value is not interpreted yet")""","""                flow := Interpreter\\state_record_value_to_int\\loaded(state (cast: (@byte) slot@) state\\answer)""")

# return
rep("""            type :@KernelLmx state\\frame\\type
            result :@StaticValue state\\result
            Memory\\destination_source_count\\copy(result state\\answer sizeof(StaticValue))
            ulonglong:""","""            type :@KernelLmx state\\frame\\type
            result :@StaticValue state\\result
            Memory\\destination_source_count\\copy(result state\\answer sizeof(StaticValue))
            if: Interpreter\\state_type_to_int\\pointered(state type) != 0
                if: result\\type != type && (result\\type != 0 || result\\magnitude != 0ULL)
                    return: Interpreter\\state_rule_to_int\\refuse(state "a pointer place takes a pointer of its TYPE or 0")
                result\\type := type
                return: Interpreter\\flows\\returned
            if: Interpreter\\state_type_to_int\\pointered(state result\\type) != 0
                return: Interpreter\\state_rule_to_int\\refuse(state "a write into a place of this TYPE is not interpreted yet")
            ulonglong:""")

# the group's result TYPE and its inputs
rep("""                        state\\frame\\type := Types\\arena_spelling\\system(arena Names\\arena_slot\\lookup(arena (cast: (@@) holder\\storage)))""","""                        state\\frame\\type := Interpreter\\state_slot_to_ref_lmx\\spelled(state (cast: (@@) holder\\storage))""")
rep("""            if: state\\frame\\type = 0 || Static\\arena_type_to_int\\scalar(arena state\\frame\\type) = 0
                return: Interpreter\\state_rule_to_int\\refuse(state "a method whose group describes no integer result is not interpreted yet")""","""            if: state\\frame\\type = 0 || (Static\\arena_type_to_int\\scalar(arena state\\frame\\type) = 0 && Interpreter\\state_type_to_int\\pointered(state state\\frame\\type) = 0)
                return: Interpreter\\state_rule_to_int\\refuse(state "a method whose group describes no integer result is not interpreted yet")""")
rep("""                Static\\arena_record_result_to_int\\literal(arena source answer)
            if: answer\\state != Static\\states\\known || answer\\floating != 0
                return: Interpreter\\state_rule_to_int\\refuse(state "an input that is no integer is not interpreted yet")""","""                read :int Interpreter\\state_record_value_to_int\\loaded(state source answer)
                if: read != Interpreter\\flows\\next
                    return: read""")
wr(F+'kernel/interpreter.lm2',s)

s=rd(F+'kernel/layout.lm2')
a="""        taken :int
        margin :size_t
"""
assert s.count(a)==1
s=s.replace(a,a+"""        # the record that a write or a dereference found
        target :@byte
""")
wr(F+'kernel/layout.lm2',s)

# comparisons of pointers
s=rd(F+'kernel/interpreter.lm2')
a="    state_slot_to_int:\n        state :@InterpreterState\n        slot :@@\n"
assert s.count(a)==1
s=s.replace(a,"""    # an operation with a pointer operand: `=` and `!=` of two pointers of one TYPE or of a pointer and 0, and the logical signs; an int
    state_code_left_right_to_int:
        state :@InterpreterState
        code :int
        @StaticValue: left right
        return: int
        compared:
            said :int 0
            if: code = Static\\operators\\equal || code = Static\\operators\\not_equal
                if: right = 0 || (left\\type != right\\type && (left\\type != 0 || left\\magnitude != 0ULL) && (right\\type != 0 || right\\magnitude != 0ULL))
                    return: Interpreter\\state_rule_to_int\\refuse(state "a comparison of unlike pointers is not interpreted yet")
                said := (cast: (int) (left\\magnitude = right\\magnitude))
                if: code = Static\\operators\\not_equal
                    said := 1 - said
            else:
                if: code = Static\\operators\\logical_and && right != 0
                    said := (cast: (int) (left\\magnitude != 0ULL && right\\magnitude != 0ULL))
                else:
                    if: code = Static\\operators\\logical_or && right != 0
                        said := (cast: (int) (left\\magnitude != 0ULL || right\\magnitude != 0ULL))
                    else:
                        if: code = Static\\operators\\negation && right = 0
                            said := (cast: (int) (left\\magnitude = 0ULL))
                        else:
                            return: Interpreter\\state_rule_to_int\\refuse(state "arithmetic on a pointer is not interpreted yet")
            answer :@StaticValue state\\answer
            answer\\state := Static\\states\\known
            answer\\negative := 0
            answer\\floating := 0
            answer\\exponent := 0
            answer\\type := 0
            answer\\magnitude := (cast: (ulonglong) said)
            return: Interpreter\\flows\\next
    ---
"""+a)
# the entry reads its arguments by the same road
a=s.index("                        value :@StaticValue state\\values + state\\top\n                        value\\floating := 0")
b=s.index("                        state\\top := state\\top + 1U\n",a)
s=s[:a]+"""                        flow := Interpreter\\state_record_value_to_int\\loaded(state (cast: (@byte) given[at]) state\\values + state\\top)
"""+s[b:]
wr(F+'kernel/interpreter.lm2',s)

p=F+'tests/interpreter_check.lm2'; s=rd(p)
def case(body,value,rule='0'):
    return '        failed := failed + InterpreterCheck\\text_value_rule_to_int\\one("%s" %s %s "" 0 0)\n'%(body.replace('\n','\\n        '),value,rule)
def program(text,value,rule='0'):
    return '        failed := failed + InterpreterCheck\\text_expected_rule_to_int\\program("%s" %s %s)\n'%(text.replace('\\','\\\\').replace('\n','\\n'),value,rule)
new=''.join([
 case("x :int 5\np :@int @x\np@ := 7\nreturn: x",7),
 case("x :int 5\np :@int @x\np@ += 2\np@++\nreturn: p@",8),
 case("x :int 5\np :@int @x\nq :@@int @p\nq@@ := 9\nreturn: x + q@@",18),
 case("x :int 5\ny :int 6\np :@int @x\nif: p = @x\n    p := @y\nif: p != @x\n    p@ := 1\nreturn: x * 10 + y",51),
 case("z :@int 0\nif: z = 0\n    return: 1\nreturn: 2",1),
 case("z :@int 0\nreturn: z@",0,'"a dereference of a null pointer"'),
 case("z :@int 0\nz@ := 1\nreturn: 0",0,'"a dereference of a null pointer"'),
 case("x :int 5\np :@int @x\nreturn: p + 1",0,'"arithmetic on a pointer is not interpreted yet"'),
 case("x :int 5\np :@int @x\np++\nreturn: 0",0,'"arithmetic on a pointer is not interpreted yet"'),
 case("x :int 5\nu :uint 1U\np :@int @x\np := @u\nreturn: 0",0,'"a pointer place takes a pointer of its TYPE or 0"'),
 program("set:\n    p :@int\n    return: int\n    go:\n        p@ := 7\n        return: p@ + 1\nmain:\n    return: int\n    run:\n        x :int 5\n        y :int set\\go(@x)\n        return: x * 10 + y\n",78),
 program("mk:\n    return: @int\n    f:\n        y :int 3\n        return: @y\nmain:\n    return: int\n    run:\n        p :@int mk\\f()\n        q :@int mk\\f()\n        p@ := 4\n        return: p@ * 10 + q@\n",43),
])
a="""        Platform\\text_code\\line("interpreter check: failed " failed)
        if: failed != 0"""
assert s.count(a)==1
s=s.replace(a,new+a)
wr(p,s)
print('ok')
