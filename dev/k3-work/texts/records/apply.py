# apply.py KERNELFOLDER: `p\field` where p points to a record of the registry of C (`layout:`), in the interpreter: read, written, its address taken, and gone through (`p\a\b`). interpreter.lm2; over 4bc257d23
import sys,os
p=os.path.join(sys.argv[1],'interpreter.lm2'); t=open(p,encoding='utf-8').read(); k=0
def lay(o,n):
    global t,k
    assert t.count(o)==1,(t.count(o),o[:110]); t=t.replace(o,n); k+=1
R='''        # THE FIELD A PATH OF NAMES REACHES, into state\\target'''
lay(R,'''        # A RECORD OF THE REGISTRY OF C (`layout:` of the kernel), as the C that the unit prints lays it out: the declaration that a pointer TYPE aims at, and where a field of it stands
        state_type_to_ref_lmx_registered:
            state :@InterpreterState
            type :@KernelLmx
            return: @KernelLmx
            # the Structure of the registry whose record a pointer of TYPE type points to; 0 where it points to anything else, and where the record is one that a header of C declares (`foreign:`), whose layout is not told here
            record:
                arena :@KernelArena state\\arena
                if: Interpreter\\state_type_to_int\\pointered(state type) = 0
                    return: 0
                pointing :@KernelTypeFields (cast: (@KernelTypeFields) type\\storage)
                of :@KernelLmx (cast: (@KernelLmx) (pointing\\target)@)
                if: of = 0 || of = Types\\arena_to_ref_lmx\\structure(arena)
                    return: 0
                described :@KernelTypeFields (cast: (@KernelTypeFields) of\\storage)
                if: described\\family != Types\\arena_to_ref_lmx\\structure(arena) || described\\target = 0
                    return: 0
                owner :@KernelLmx (cast: (@KernelLmx) (described\\target)@)
                if: owner = 0 || owner\\parent = 0 || length(owner) = 0U
                    return: 0
                above :@KernelLmx Names\\arena_address\\lookup(arena (cast: (@) owner\\parent))
                if: above = 0 || Printer\\arena_name_word\\equals(arena above "layout") = 0
                    return: 0
                word :@KernelLmx Names\\arena_slot\\lookup(arena (cast: (@@) owner\\storage))
                if: word != 0 && (Printer\\arena_name_word\\equals(arena word "foreign") != 0 || Printer\\arena_name_word\\equals(arena word "scalar") != 0)
                    return: 0
                return: owner
        ---
        state_owner_name_offset_type_to_int:
            state :@InterpreterState
            owner :@KernelLmx
            name :@KernelLmx
            offset :@size_t
            type :@@KernelLmx
            return: int
            # the field name of the record that owner declares: its offset and its TYPE. 0; 1 where the record has none of the name, 2 where a TYPE before it has no size that is known here
            field:
                arena :@KernelArena state\\arena
                walking :@WalkState Interpreter\\state_to_ref_WalkState\\asked(state)
                if: walking = 0
                    return: 2
                list :@PlaceList Walk\\state_places_ensure\\ensure(walking owner)
                if: list = 0
                    return: 2
                from :size_t 0U
                at :size_t 0U
                while: at < list\\count
                    entry :@PlaceEntry (list\\entries + at)
                    if: entry\\name = 0
                        return: 1
                    kind :@KernelLmx Interpreter\\state_entry_to_ref_lmx\\typed(state entry)
                    size_t: bytes := sizeof(@), alignment := sys.alignof(@)
                    if: kind = 0
                        # a word that names no TYPE by itself is a function TYPE of the registry, a pointer in C; anything else has no size here
                        if: entry\\head = 0 || Walk\\state_name_to_ref_lmx\\aliased(walking entry\\head) = 0
                            return: 2
                        kind := Types\\arena_to_ref_lmx\\pointer(arena)
                    if: Interpreter\\state_type_to_int\\pointered(state kind) = 0
                        if: Interpreter\\state_type_to_int\\stepping(state kind) = 0
                            return: 2
                        bytes := Types\\item\\bytes(kind)
                        alignment := Types\\item\\alignment(kind)
                    from := (from + alignment - 1U) & (0U - alignment)
                    if: entry\\name = name
                        offset@ := from
                        type@ := kind
                        return: 0
                    from := from + bytes
                    at := at + 1U
                return: 1
        ---
        state_entry_to_ref_lmx:
            state :@InterpreterState
            entry :@PlaceEntry
            return: @KernelLmx
            # the TYPE of a place of a Structure, by its head with the levels of its block, or by the record that stands for it
            typed:
                arena :@KernelArena state\\arena
                if: entry\\head != 0
                    kind :@KernelLmx Interpreter\\state_word_to_ref_lmx\\typed(state entry\\head)
                    if: kind = 0 || entry\\member_flag = 0 || entry\\levels = 0U
                        return: kind
                    return: Builder\\arena_type_count\\pointers(arena kind entry\\levels 0)
                if: entry\\cell = 0 || (entry\\cell)@ = 0
                    return: 0
                if: Printer\\arena_place\\field(arena entry\\cell) = Printer\\field\\declaration
                    declared :@KernelLmx 0
                    head :@KernelLmx Builder\\arena_place_declared_to_ref_lmx\\head(arena entry\\cell @declared)
                    if: head = 0
                        return: 0
                    said :@KernelLmx Interpreter\\state_word_to_ref_lmx\\typed(state head)
                    if: said = 0
                        # a function TYPE of the registry, `entry :Callback_Entry`: a pointer in C
                        walking :@WalkState Interpreter\\state_to_ref_WalkState\\asked(state)
                        if: walking != 0 && Walk\\state_name_to_ref_lmx\\aliased(walking head) != 0
                            return: Types\\arena_to_ref_lmx\\pointer(arena)
                    return: said
                written :@KernelLmx Records\\value\\type_of((cast: (@byte) (entry\\cell)@))
                of_written :@KernelTypeFields (cast: (@KernelTypeFields) written\\storage)
                if: of_written\\family = Types\\arena_to_ref_lmx\\absent_size(arena)
                    return: (cast: (@KernelLmx) (of_written\\target)@)
                return: written
        ---
'''+R)
t=t.replace('state_type_to_ref_lmx_registered','state_type_to_ref_lmx_record').replace('''            record:
                arena :@KernelArena state\\arena
                if: Interpreter\\state_type_to_int\\pointered(state type) = 0''','''            registered:
                arena :@KernelArena state\\arena
                if: Interpreter\\state_type_to_int\\pointered(state type) = 0''')
lay('''            # the Structure a path goes through, the last step not taken, into state\\target
            based:
''','''            # a path that begins at a place holding a pointer to a record of the registry of C: the place of its last field into state\\target, its TYPE into state\\aimed_type. `apart` where the path is no such one
            recorded:
                arena :@KernelArena state\\arena
                steps :@@ (cast: (@@) holder\\storage)
                apart :int -1
                if: length(holder) < 2U || Interpreter\\state_slot_to_int\\fronted(state steps) != 0 || Printer\\arena_place\\field(arena steps) != Printer\\field\\atom
                    return: apart
                start :@KernelLmx Names\\arena_slot\\lookup(arena steps)
                if: Interpreter\\state_name_to_int\\selected(state start) != Interpreter\\flows\\next
                    return: apart
                placed :@@ Interpreter\\state_name_to_ref_ref\\visible(state start)
                if: placed = 0 || placed@ = 0
                    return: apart
                kind :@KernelLmx Records\\value\\type_of((cast: (@byte) placed@))
                owner :@KernelLmx Interpreter\\state_type_to_ref_lmx_record\\registered(state kind)
                if: owner = 0
                    return: apart
                ready :int Interpreter\\state_from_found_to_int\\needed(state state\\frame placed)
                if: ready != Interpreter\\flows\\next
                    return: ready
                place :@byte (cast: (@byte) placed@)
                i :size_t 1U
                while: i < length(holder)
                    if: owner = 0 || Printer\\arena_place\\field(arena steps + i) != Printer\\field\\atom
                        return: Interpreter\\state_rule_to_int\\refuse(state "a path through a pointer to no Structure is not interpreted yet")
                    address :@byte (cast: (@byte) ((cast: (@@) place))[0])
                    if: address = 0
                        return: Interpreter\\state_rule_to_int\\refuse(state "a dereference of a null pointer")
                    offset :size_t 0U
                    met :int Interpreter\\state_owner_name_offset_type_to_int\\field(state owner Names\\arena_slot\\lookup(arena steps + i) @offset @kind)
                    if: met = 1
                        return: Interpreter\\state_rule_to_int\\refuse(state "the record that the pointer aims at has no field of this name")
                    if: met != 0
                        return: Interpreter\\state_rule_to_int\\refuse(state "a field of a record whose layout is not known is not interpreted yet")
                    place := address + offset
                    following :int Interpreter\\state_address_type_to_int\\followed(state place kind)
                    if: following != Interpreter\\flows\\next
                        return: following
                    owner := Interpreter\\state_type_to_ref_lmx_record\\registered(state kind)
                    i := i + 1U
                state\\target := place
                state\\aimed_type := kind
                state\\aimed_at := 0
                return: Interpreter\\flows\\next
            # the Structure a path goes through, the last step not taken, into state\\target
            based:
''')
lay('''            reached:
                under_way :int based()
''','''            reached:
                in_record :int recorded()
                if: in_record != -1
                    return: in_record
                under_way :int based()
''')
lay('''                        met :int Interpreter\\state_holder_to_int\\reached(state holder)
                        if: met != Interpreter\\flows\\next
                            return: met
                        return: Interpreter\\state_record_value_to_int\\loaded(state state\\target state\\answer)
''','''                        met :int Interpreter\\state_holder_to_int\\reached(state holder)
                        if: met != Interpreter\\flows\\next
                            return: met
                        if: state\\aimed_type != 0
                            return: Interpreter\\state_type_record_value_to_int\\loaded(state state\\aimed_type state\\target state\\answer)
                        return: Interpreter\\state_record_value_to_int\\loaded(state state\\target state\\answer)
''')
lay('''                        met :int Interpreter\\state_holder_to_int\\reached(state holder)
                        if: met != Interpreter\\flows\\next
                            return: met
                        if: Interpreter\\state_type_to_ref_lmx\\element(''','''                        met :int Interpreter\\state_holder_to_int\\reached(state holder)
                        if: met != Interpreter\\flows\\next
                            return: met
                        if: state\\aimed_type = 0 && Interpreter\\state_type_to_ref_lmx\\element(''')
lay('''                path :@KernelLmx (cast: (@KernelLmx) slot@)
                met :int Interpreter\\state_holder_to_int\\based(state path)
''','''                path :@KernelLmx (cast: (@KernelLmx) slot@)
                in_record :int Interpreter\\state_holder_to_int\\recorded(state path)
                if: in_record != -1
                    if: in_record != Interpreter\\flows\\next
                        return: in_record
                    to_field :@KernelLmx Builder\\arena_type_count\\pointers(arena state\\aimed_type 1U 0)
                    if: to_field = 0
                        return: Interpreter\\flows\\memory
                    of_field :@StaticValue state\\answer
                    of_field\\state := Static\\states\\known
                    of_field\\negative := 0
                    of_field\\floating := 0
                    of_field\\exponent := 0
                    of_field\\type := to_field
                    of_field\\magnitude := (cast: (ulonglong) (cast: (uintptr_t) state\\target))
                    return: Interpreter\\flows\\next
                met :int Interpreter\\state_holder_to_int\\based(state path)
''')
open(p,'w',encoding='utf-8').write(t); print('interpreter.lm2',k)
