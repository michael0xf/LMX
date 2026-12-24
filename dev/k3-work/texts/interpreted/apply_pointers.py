# apply_pointers.py KERNELFOLDER: `p[i]`, `p + n`, `n + p`, `p - n`, `p - q`, `p += n`, `p++`, `p < q` of pointers to system TYPEs and to pointers, in the interpreter; and an address the arena does not hold is followed by the program's own CODE and by no other text. interpreter.lm2, layout.lm2; over join188
import sys,os
def lay(name,prs):
    p=os.path.join(sys.argv[1],name); t=open(p,encoding='utf-8').read()
    for o,n in prs:
        assert t.count(o)==1,(name,t.count(o),o[:120]); t=t.replace(o,n)
    open(p,'w',encoding='utf-8').write(t); print(name,len(prs))
lay('layout.lm2',[('''            # 1 where the group of the method describes no result: a procedure
            procedure :int
''','''            # 1 where the group of the method describes no result: a procedure
            procedure :int
            # whose text the group is, asked once and only where an address the arena does not hold is met: 0 not asked, 1 the program's own, 2 another (Interpreter owned)
            own :int
''')])
R='                    return: Interpreter\\state_rule_to_int\\refuse(state "arithmetic on a pointer is not interpreted yet")\n'
lay('interpreter.lm2',[
('''                frame\\procedure := 0
''','''                frame\\procedure := 0
                frame\\own := 0
'''),
# the one question of an address
('''                if: Arena\\arena_address\\held_value(arena pointee) = 0
                    return: Interpreter\\state_rule_to_int\\refuse(state "a pointer to what the interpreter holds no record of")
                state\\target := pointee
                # an element of an Array has no TYPE of its own: the pointer's says it
                of_pointer :@KernelTypeFields (cast: (@KernelTypeFields) answer\\type\\storage)
                pointed_type :@KernelLmx (cast: (@KernelLmx) (of_pointer\\target)@)
''','''                # an element of an Array has no TYPE of its own: the pointer's says it
                of_pointer :@KernelTypeFields (cast: (@KernelTypeFields) answer\\type\\storage)
                pointed_type :@KernelLmx (cast: (@KernelLmx) (of_pointer\\target)@)
                following :int Interpreter\\state_address_type_to_int\\followed(state pointee pointed_type)
                if: following != Interpreter\\flows\\next
                    return: following
                state\\target := pointee
'''),
('''        # an operation with a pointer operand: `=` and `!=` of two pointers''','''        # AN ADDRESS IS FOLLOWED where the arena holds it. One that the arena does not hold is followed by the program's own CODE only, as the compiled program follows it (what `Memory count_size allocate` gave), and as a
        # system TYPE or a pointer, for no record stands there; the text of an agent, or any text that is no cell of the program's graph, never follows one (opus, 24 December 2026)
        state_address_type_to_int:
            state :@InterpreterState
            address :@byte
            type :@KernelLmx
            return: int
            followed:
                if: Arena\\arena_address\\held_value(state\\arena address) != 0
                    return: Interpreter\\flows\\next
                if: Interpreter\\state_type_to_int\\stepping(state type) != 0 && Interpreter\\frame_to_int\\owned(state\\frame) != 0
                    return: Interpreter\\flows\\next
                return: Interpreter\\state_rule_to_int\\refuse(state "a pointer to what the interpreter holds no record of")
        ---
        frame_to_int:
            frame :@InterpreterFrame
            return: int
            # 1 where the group of the frame is of the program's own text: from it up to the top of the graph of the current Thread every Structure is a cell of the one it stands in. A text that came from outside is given its
            # parent (kernel/door.lm2) and is no cell of it
            owned:
                if: frame = 0
                    return: 0
                if: frame\\own != 0
                    return: (cast: (int) (frame\\own = 1))
                frame\\own := 2
                thread :@KernelLmx Thread\\ref_lmx\\current()
                top :@KernelLmx 0
                if: thread != 0
                    top := Thread\\item_to_ref_lmx\\graph(thread)
                while: top != 0 && top\\parent != 0
                    top := top\\parent
                at :@KernelLmx frame\\group
                while: at != 0 && at\\parent != 0
                    owner :@KernelLmx at\\parent
                    cells :@@ (cast: (@@) owner\\storage)
                    i :size_t 0U
                    while: i < length(owner) && cells[i] != (cast: (@) at)
                        i := i + 1U
                    if: i = length(owner)
                        return: 0
                    at := owner
                if: at = 0 || at != top
                    return: 0
                frame\\own := 1
                return: 1
        ---
        # an operation with a pointer operand: `=` and `!=` of two pointers'''),
('''                return: (cast: (int) (fields\\family = Types\\arena_to_ref_lmx\\pointer(state\\arena)))
        ---
        # THE NAMES ARE ASKED''','''                return: (cast: (int) (fields\\family = Types\\arena_to_ref_lmx\\pointer(state\\arena)))
            # 1 where a pointer to the TYPE steps from one to the next by its bytes: a system TYPE of some size or a pointer
            stepping:
                if: type = 0
                    return: 0
                if: pointered() != 0
                    return: 1
                return: (cast: (int) (Static\\arena_type_to_int\\scalar(state\\arena type) != 0 && Types\\item\\bytes(type) != 0U))
        ---
        # THE NAMES ARE ASKED'''),
('''            compared:
                said :int 0
''','''            # `p + n`, `n + p`, `p - n`: the pointer moved by n of what it points to; `p - q`: how many of them stand between, a ptrdiff_t (Operations infixed, C99 6.5.6)
            moved:
                if: right = 0 || (code != Static\\operators\\add && code != Static\\operators\\subtract)
                    return: Interpreter\\state_rule_to_int\\refuse(state "arithmetic on a pointer is not interpreted yet")
                pointer :@StaticValue left
                number :@StaticValue right
                if: Interpreter\\state_type_to_int\\pointered(state left\\type) = 0 && code = Static\\operators\\add
                    pointer := right
                    number := left
                if: Interpreter\\state_type_to_int\\pointered(state pointer\\type) = 0 || number\\floating != 0
                    return: Interpreter\\state_rule_to_int\\refuse(state "arithmetic on a pointer is not interpreted yet")
                of_pointer :@KernelTypeFields (cast: (@KernelTypeFields) pointer\\type\\storage)
                target :@KernelLmx (cast: (@KernelLmx) (of_pointer\\target)@)
                if: Interpreter\\state_type_to_int\\stepping(state target) = 0
                    return: Interpreter\\state_rule_to_int\\refuse(state "arithmetic on a pointer is not interpreted yet")
                width :ulonglong (cast: (ulonglong) Types\\item\\bytes(target))
                answer :@StaticValue state\\answer
                if: Interpreter\\state_type_to_int\\pointered(state number\\type) != 0
                    if: code != Static\\operators\\subtract || pointer\\type != number\\type
                        return: Interpreter\\state_rule_to_int\\refuse(state "arithmetic on a pointer is not interpreted yet")
                    back :int (cast: (int) (pointer\\magnitude < number\\magnitude))
                    apart :ulonglong pointer\\magnitude - number\\magnitude
                    if: back != 0
                        apart := number\\magnitude - pointer\\magnitude
                    answer\\magnitude := apart / width
                    answer\\negative := back
                    answer\\type := Interpreter\\state_word_to_ref_lmx\\typed(state Names\\arena_bytes_count\\intern(state\\arena "ptrdiff_t" 9U))
                else:
                    steps :ulonglong number\\magnitude * width
                    if: (cast: (int) (number\\negative != 0)) != (cast: (int) (code = Static\\operators\\subtract))
                        steps := 0ULL - steps
                    of_type :@KernelLmx pointer\\type
                    answer\\magnitude := (cast: (ulonglong) (cast: (uintptr_t) (pointer\\magnitude + steps)))
                    answer\\negative := 0
                    answer\\type := of_type
                answer\\state := Static\\states\\known
                answer\\floating := 0
                answer\\exponent := 0
                return: Interpreter\\flows\\next
            compared:
                said :int 0
                if: right != 0 && (code = Static\\operators\\add || code = Static\\operators\\subtract)
                    return: moved()
                if: right != 0 && code >= Static\\operators\\less && code <= Static\\operators\\greater_equal
                    if: left\\type = 0 || left\\type != right\\type
                        return: Interpreter\\state_rule_to_int\\refuse(state "a comparison of unlike pointers is not interpreted yet")
                    ordered :@StaticValue state\\answer
                    holds :int (cast: (int) (left\\magnitude < right\\magnitude))
                    if: code = Static\\operators\\less_equal
                        holds := (cast: (int) (left\\magnitude <= right\\magnitude))
                    if: code = Static\\operators\\greater
                        holds := (cast: (int) (left\\magnitude > right\\magnitude))
                    if: code = Static\\operators\\greater_equal
                        holds := (cast: (int) (left\\magnitude >= right\\magnitude))
                    ordered\\state := Static\\states\\known
                    ordered\\negative := 0
                    ordered\\floating := 0
                    ordered\\exponent := 0
                    ordered\\type := 0
                    ordered\\magnitude := (cast: (ulonglong) holds)
                    return: Interpreter\\flows\\next
'''),
# p[i]
('''                if: kind = 0
                    return: Interpreter\\state_rule_to_int\\refuse(state "an index of what is no Array of a system TYPE or of pointers is not interpreted yet")
''','''                if: kind = 0 && more = 0U && Interpreter\\state_type_to_int\\pointered(state Records\\value\\type_of(record)) != 0
                    # `p[i]` is what stands i of its TYPE after p
                    pointing :int Interpreter\\state_from_found_to_int\\needed(state state\\frame found)
                    if: pointing != Interpreter\\flows\\next
                        return: pointing
                    counted :int Interpreter\\state_slot_to_int\\computed(state (cast: (@@) holder\\storage))
                    if: counted != Interpreter\\flows\\next
                        return: counted
                    if: Interpreter\\state_type_to_int\\pointered(state state\\answer\\type) != 0
                        return: Interpreter\\state_rule_to_int\\refuse(state "an index that is no integer is not interpreted yet")
                    if: Interpreter\\state_to_int\\widened(state) != 0
                        return: Interpreter\\flows\\memory
                    here :@StaticValue (state\\values + state\\top)
                    Memory\\destination_source_count\\copy(here + 1U, state\\answer, sizeof(StaticValue))
                    held :int Interpreter\\state_record_value_to_int\\loaded(state record here)
                    if: held != Interpreter\\flows\\next
                        return: held
                    if: here\\magnitude = 0ULL
                        return: Interpreter\\state_rule_to_int\\refuse(state "a dereference of a null pointer")
                    walked :int Interpreter\\state_code_left_right_to_int\\moved(state Static\\operators\\add here, here + 1U)
                    if: walked != Interpreter\\flows\\next
                        return: walked
                    stands :@byte (cast: (@byte) (cast: (uintptr_t) state\\answer\\magnitude))
                    of_place :@KernelTypeFields (cast: (@KernelTypeFields) state\\answer\\type\\storage)
                    placed_type :@KernelLmx (cast: (@KernelLmx) (of_place\\target)@)
                    following :int Interpreter\\state_address_type_to_int\\followed(state stands placed_type)
                    if: following != Interpreter\\flows\\next
                        return: following
                    state\\target := stands
                    state\\aimed_type := placed_type
                    state\\aimed_at := 0
                    return: Interpreter\\flows\\next
                if: kind = 0
                    return: Interpreter\\state_rule_to_int\\refuse(state "an index of what is no Array of a system TYPE or of pointers is not interpreted yet")
'''),
# p += n
('''                    if: Interpreter\\state_type_to_int\\pointered(state of_record) != 0
                        return: Interpreter\\state_rule_to_int\\refuse(state "arithmetic on a pointer is not interpreted yet")
                    held :int Interpreter\\state_type_record_value_to_int\\loaded(state of_record record left)
''','''                    held :int Interpreter\\state_type_record_value_to_int\\loaded(state of_record record left)
'''),
('''                    applying :int Interpreter\\state_sign_left_right_result_to_int\\applied(state sign left state\\values + at + 1U state\\answer)
''','''                    applying :int Interpreter\\flows\\next
                    if: Interpreter\\state_type_to_int\\pointered(state of_record) != 0
                        applying := Interpreter\\state_code_left_right_to_int\\moved(state Static\\arena_name_to_int\\operator(arena base) left, state\\values + at + 1U)
                    else:
                        applying := Interpreter\\state_sign_left_right_result_to_int\\applied(state sign left state\\values + at + 1U state\\answer)
'''),
# p++
('''                if: Interpreter\\state_type_to_int\\pointered(state of_record) != 0
                    return: Interpreter\\state_rule_to_int\\refuse(state "arithmetic on a pointer is not interpreted yet")
                answer :@StaticValue state\\answer
                read :int Interpreter\\state_type_record_value_to_int\\loaded(state of_record record answer)
''','''                if: Interpreter\\state_type_to_int\\pointered(state of_record) != 0
                    if: Interpreter\\state_to_int\\widened(state) != 0
                        return: Interpreter\\flows\\memory
                    stands :@StaticValue (state\\values + state\\top)
                    holding :int Interpreter\\state_type_record_value_to_int\\loaded(state of_record record stands)
                    if: holding != Interpreter\\flows\\next
                        return: holding
                    one :@StaticValue (stands + 1U)
                    Memory\\destination_value_count\\fill(one 0 sizeof(StaticValue))
                    one\\state := Static\\states\\known
                    one\\magnitude := 1ULL
                    way :int Static\\operators\\subtract
                    if: Printer\\arena_name_word\\equals(arena word "var++") != 0 || Printer\\arena_name_word\\equals(arena word "++var") != 0
                        way := Static\\operators\\add
                    stepping :int Interpreter\\state_code_left_right_to_int\\moved(state way stands one)
                    if: stepping != Interpreter\\flows\\next
                        return: stepping
                    return: Interpreter\\state_type_record_value_to_int\\stored(state of_record record state\\answer)
                answer :@StaticValue state\\answer
                read :int Interpreter\\state_type_record_value_to_int\\loaded(state of_record record answer)
'''),
])
