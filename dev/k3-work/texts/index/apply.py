# apply.py KERNELFOLDER: an index after an expression, `(cast: (@T) x)[i]`, alone and in front of a path; `parent(p)`; `sys.alignof(T)`. interpreter.lm2; over ../steps
import sys,os
p=os.path.join(sys.argv[1],'interpreter.lm2'); t=open(p,encoding='utf-8').read(); k=0
def lay(o,n,c=1):
    global t,k
    assert t.count(o)==c,(t.count(o),o[:110]); t=t.replace(o,n); k+=1
# whether a cell is `( … )[i]`
lay('''            # whether the cell at slot is `(i)name`: the number in a group, then the name
''','''            # whether the cell at slot is `( … )[i]`, an index after an expression in a group: the Frame var[] of the group and the index
            behind_group:
                arena :@KernelArena state\\arena
                if: Printer\\arena_place\\field(arena slot) != Printer\\field\\frame
                    return: 0
                marked :@KernelLmx Names\\arena_slot\\lookup(arena slot)
                if: marked = 0 || Printer\\arena_name_word\\equals(arena marked "var[]") = 0
                    return: 0
                both :@KernelLmx (cast: (@KernelLmx) slot@)
                return: (cast: (int) (length(both) = 2U && Printer\\arena_place\\field(arena (cast: (@@) both\\storage)) = Printer\\field\\group))
            # whether the cell at slot is `(i)name`: the number in a group, then the name
''')
lay('''                    under := (cast: (@@) wrapped\\storage)
                    if: Printer\\arena_place\\field(arena under) != Printer\\field\\square && Printer\\arena_place\\field(arena under) != Printer\\field\\frame
                        return: 0
''','''                    under := (cast: (@@) wrapped\\storage)
                    if: Printer\\arena_place\\field(arena under) = Printer\\field\\group
                        return: Interpreter\\state_slot_to_int\\behind_group(state slot)
                    if: Printer\\arena_place\\field(arena under) != Printer\\field\\square && Printer\\arena_place\\field(arena under) != Printer\\field\\frame
                        return: 0
''')
lay('''            element:
                arena :@KernelArena state\\arena
                word :@KernelLmx Names\\arena_slot\\lookup(arena slot)
''','''            # `(p)[i]`, p an expression that gives a pointer: what stands i of its TYPE after it
            after_group:
                arena :@KernelArena state\\arena
                both :@@ (cast: (@@) ((cast: (@KernelLmx) slot@))\\storage)
                first :int Interpreter\\state_slot_to_int\\computed(state both)
                if: first != Interpreter\\flows\\next
                    return: first
                stands_at :ulonglong state\\answer\\magnitude
                stands_as :@KernelLmx state\\answer\\type
                if: Interpreter\\state_type_to_int\\pointered(state stands_as) = 0
                    return: Interpreter\\state_rule_to_int\\refuse(state "an index of an expression that gives no pointer is not interpreted yet")
                if: stands_at = 0ULL
                    return: Interpreter\\state_rule_to_int\\refuse(state "a dereference of a null pointer")
                second :int Interpreter\\state_slot_to_int\\computed(state both + 1U)
                if: second != Interpreter\\flows\\next
                    return: second
                if: state\\answer\\floating != 0 || Interpreter\\state_type_to_int\\pointered(state state\\answer\\type) != 0
                    return: Interpreter\\state_rule_to_int\\refuse(state "an index that is no integer is not interpreted yet")
                of_pointer :@KernelTypeFields (cast: (@KernelTypeFields) stands_as\\storage)
                one :@KernelLmx (cast: (@KernelLmx) (of_pointer\\target)@)
                width :size_t Interpreter\\state_type_to_size_t\\spanned(state one)
                if: width = 0U
                    return: Interpreter\\state_rule_to_int\\refuse(state "arithmetic on a pointer is not interpreted yet")
                apart :size_t (cast: (size_t) state\\answer\\magnitude) * width
                if: state\\answer\\negative != 0
                    apart := 0U - apart
                there :@byte (cast: (@byte) ((cast: (uintptr_t) stands_at) + apart))
                reached :int Interpreter\\state_address_type_to_int\\followed(state there one)
                if: reached != Interpreter\\flows\\next
                    return: reached
                state\\target := there
                state\\aimed_type := one
                state\\aimed_at := 0
                return: Interpreter\\flows\\next
            element:
                if: Interpreter\\state_slot_to_int\\behind_group(state slot) != 0
                    return: Interpreter\\state_slot_to_int\\after_group(state slot)
                arena :@KernelArena state\\arena
                word :@KernelLmx Names\\arena_slot\\lookup(arena slot)
''')
# in front of a path
lay('''                bracketed :@KernelLmx Names\\arena_slot\\lookup(arena steps)
                if: bracketed = 0 || length(bracketed) < 2U || Printer\\arena_place\\field(arena steps) != Printer\\field\\square
                    return: -1
                based :@KernelLmx Names\\arena_bytes_count\\intern(arena (cast: (@char) bracketed\\storage) length(bracketed) - 1U)
                found :@@ Interpreter\\state_name_to_ref_ref\\visible(state based)
                if: found = 0 || found@ = 0 || Interpreter\\state_type_to_int\\pointered(state Records\\value\\type_of((cast: (@byte) found@))) = 0
                    return: -1
''','''                if: Interpreter\\state_slot_to_int\\behind_group(state steps) = 0
                    bracketed :@KernelLmx Names\\arena_slot\\lookup(arena steps)
                    if: bracketed = 0 || length(bracketed) < 2U || Printer\\arena_place\\field(arena steps) != Printer\\field\\square
                        return: -1
                    based :@KernelLmx Names\\arena_bytes_count\\intern(arena (cast: (@char) bracketed\\storage) length(bracketed) - 1U)
                    found :@@ Interpreter\\state_name_to_ref_ref\\visible(state based)
                    if: found = 0 || found@ = 0 || Interpreter\\state_type_to_int\\pointered(state Records\\value\\type_of((cast: (@byte) found@))) = 0
                        return: -1
''')
# parent(p) and sys.alignof(T)
lay('''                if: Printer\\arena_name_word\\equals(arena word "sizeof") != 0
                    return: sized()
''','''                if: Printer\\arena_name_word\\equals(arena word "sizeof") != 0
                    return: sized()
                if: Printer\\arena_name_word\\equals(arena word "sys.alignof") != 0 && length(holder) = 1U
                    return: Interpreter\\state_slot_to_int\\aligned(state (cast: (@@) holder\\storage))
                if: Printer\\arena_name_word\\equals(arena word "parent") != 0 && length(holder) = 1U
                    return: Interpreter\\state_slot_to_int\\above(state (cast: (@@) holder\\storage))
''')
lay('''            # `(p)[i]`, p an expression that gives a pointer: what stands i of its TYPE after it
''','''            # `parent(p)`: the Structure that the one p points to stands in, as a pointer of the TYPE of p where that is `@KernelLmx` or `lmx`, else `lmx`
            above:
                arena :@KernelArena state\\arena
                came :int Interpreter\\state_slot_to_int\\computed(state slot)
                if: came != Interpreter\\flows\\next
                    return: came
                child :@StaticValue state\\answer
                if: Interpreter\\state_type_to_int\\header(state child\\type) = 0 && Interpreter\\state_type_to_ref_lmx_record\\described(state child\\type) = 0
                    return: Interpreter\\state_rule_to_int\\refuse(state "a parent of what is no pointer to a Structure is not interpreted yet")
                if: child\\magnitude = 0ULL
                    return: Interpreter\\state_rule_to_int\\refuse(state "a dereference of a null pointer")
                node :@KernelLmx (cast: (@KernelLmx) (cast: (uintptr_t) child\\magnitude))
                if: Arena\\arena_address\\held_value(arena (cast: (@byte) node)) = 0 && Interpreter\\frame_top_to_int\\owned(state\\frame state\\own_top) = 0
                    return: Interpreter\\state_rule_to_int\\refuse(state "a pointer to what the interpreter holds no record of")
                if: Interpreter\\state_type_to_int\\header(state child\\type) = 0
                    child\\type := Interpreter\\state_word_to_ref_lmx\\typed(state Names\\arena_bytes_count\\intern(arena "lmx" 3U))
                child\\magnitude := (cast: (ulonglong) (cast: (uintptr_t) node\\parent))
                return: Interpreter\\flows\\next
            # `sys.alignof(T)`: of a pointer, a system TYPE, a record of the registry of C, that of its strictest field
            aligned:
                arena :@KernelArena state\\arena
                kind :@KernelLmx Interpreter\\state_slot_to_ref_lmx\\spelled(state slot)
                if: kind = 0
                    kind := Interpreter\\state_word_to_ref_lmx\\typed(state Names\\arena_slot\\lookup(arena slot))
                strict :size_t Interpreter\\state_type_to_size_t\\alignment(state kind)
                if: strict = 0U
                    return: Interpreter\\state_rule_to_int\\refuse(state "an alignment of this TYPE is not interpreted yet")
                answer :@StaticValue state\\answer
                answer\\state := Static\\states\\known
                answer\\negative := 0
                answer\\floating := 0
                answer\\exponent := 0
                answer\\magnitude := (cast: (ulonglong) strict)
                answer\\type := Interpreter\\state_word_to_ref_lmx\\typed(state Names\\arena_bytes_count\\intern(arena "size_t" 6U))
                return: Interpreter\\flows\\next
            # `(p)[i]`, p an expression that gives a pointer: what stands i of its TYPE after it
''')
lay('''                return: (cast: (size_t) Interpreter\\state_owner_name_offset_type_to_int\\whole(state owner 0 0 0))
        ---
''','''                return: (cast: (size_t) Interpreter\\state_owner_name_offset_type_to_int\\whole(state owner 0 0 0))
            alignment:
                if: type = 0
                    return: 0U
                if: Interpreter\\state_type_to_int\\pointered(state type) != 0
                    return: sys.alignof(@)
                if: Interpreter\\state_type_to_int\\stepping(state type) != 0
                    return: Types\\item\\alignment(type)
                owner :@KernelLmx Interpreter\\state_type_to_ref_lmx_record\\standing(state type)
                # a record whose size is not known has no alignment known either
                if: owner = 0 || Interpreter\\state_owner_name_offset_type_to_int\\whole(state owner 0 0 0) = 0
                    return: 0U
                list :@PlaceList Walk\\state_places_ensure\\ensure(Interpreter\\state_to_ref_WalkState\\asked(state) owner)
                widest :size_t 1U
                at :size_t 0U
                while: at < list\\count
                    one :@KernelLmx Interpreter\\state_entry_to_ref_lmx\\typed(state (list\\entries + at))
                    strict :size_t sys.alignof(@)
                    if: one != 0 && Interpreter\\state_type_to_int\\pointered(state one) = 0
                        strict := Types\\item\\alignment(one)
                    if: strict > widest
                        widest := strict
                    at := at + 1U
                return: widest
        ---
''')
open(p,'w',encoding='utf-8').write(t); print('interpreter.lm2',k)
