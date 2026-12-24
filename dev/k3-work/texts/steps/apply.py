# apply.py KERNELFOLDER: an index inside of a path (`unit\stack[i]`), a step of a pointer over records of the registry of C (`jobs + n`, `jobs[i]`), a path that begins at an expression (`(cast: (@T) x)\field`). interpreter.lm2; over ../own
import sys,os
p=os.path.join(sys.argv[1],'interpreter.lm2'); t=open(p,encoding='utf-8').read(); k=0
def lay(o,n,c=1):
    global t,k
    assert t.count(o)==c,(t.count(o),o[:110]); t=t.replace(o,n); k+=1
# the bytes of one of a TYPE
lay('''        state_owner_name_offset_type_to_int:
            state :@InterpreterState
''','''        # the bytes from one to the next of the TYPE: a pointer's, a system TYPE's, a record's of the registry of C by its declaration; 0 where it is not known here
        state_type_to_size_t:
            state :@InterpreterState
            type :@KernelLmx
            return: size_t
            spanned:
                if: type = 0
                    return: 0U
                if: Interpreter\\state_type_to_int\\pointered(state type) != 0
                    return: sizeof(@)
                if: Interpreter\\state_type_to_int\\stepping(state type) != 0
                    return: Types\\item\\bytes(type)
                owner :@KernelLmx Interpreter\\state_type_to_ref_lmx_record\\standing(state type)
                if: owner = 0
                    return: 0U
                return: (cast: (size_t) Interpreter\\state_owner_name_offset_type_to_int\\whole(state owner 0 0 0))
        ---
        state_owner_name_offset_type_to_int:
            state :@InterpreterState
''')
lay('''            registered:
                arena :@KernelArena state\\arena
                if: Interpreter\\state_type_to_int\\pointered(state type) = 0
''','''            # the same for the TYPE of a record itself, not of a pointer to one
            standing:
                if: type = 0 || type = Types\\arena_to_ref_lmx\\structure(state\\arena) || Interpreter\\state_type_to_int\\pointered(state type) != 0
                    return: 0
                if: ((cast: (@KernelTypeFields) type\\storage))\\family != Types\\arena_to_ref_lmx\\structure(state\\arena)
                    return: 0
                return: Interpreter\\state_type_to_ref_lmx_record\\registered(state Builder\\arena_type_count\\pointers(state\\arena type 1U 0))
            registered:
                arena :@KernelArena state\\arena
                if: Interpreter\\state_type_to_int\\pointered(state type) = 0
''')
# the step of a pointer
lay('''                if: Interpreter\\state_type_to_int\\stepping(state target) = 0
                    return: Interpreter\\state_rule_to_int\\refuse(state "arithmetic on a pointer is not interpreted yet")
                width :ulonglong (cast: (ulonglong) Types\\item\\bytes(target))
''','''                width :ulonglong (cast: (ulonglong) Interpreter\\state_type_to_size_t\\spanned(state target))
                if: width = 0ULL
                    return: Interpreter\\state_rule_to_int\\refuse(state "arithmetic on a pointer is not interpreted yet")
''')
lay('''                if: Interpreter\\state_type_to_int\\stepping(state type) != 0 && Interpreter\\frame_top_to_int\\owned(state\\frame state\\own_top) != 0
''','''                if: Interpreter\\state_type_to_size_t\\spanned(state type) != 0U && Interpreter\\frame_top_to_int\\owned(state\\frame state\\own_top) != 0
''')
# the path
lay('''                if: length(holder) < 2U || Interpreter\\state_slot_to_int\\fronted(state steps) != 0 || Printer\\arena_place\\field(arena steps) != Printer\\field\\atom
                    return: apart
                start :@KernelLmx Names\\arena_slot\\lookup(arena steps)
''','''                if: length(holder) < 2U || Interpreter\\state_slot_to_int\\fronted(state steps) != 0
                    return: apart
                first_as :int Printer\\arena_place\\field(arena steps)
                if: first_as = Printer\\field\\group || Interpreter\\state_slot_to_int\\subscript(state steps) != 0
                    return: Interpreter\\state_holder_to_int\\begun(state holder)
                if: first_as != Printer\\field\\atom
                    return: apart
                start :@KernelLmx Names\\arena_slot\\lookup(arena steps)
''')
i=t.index('                place :@byte (cast: (@byte) placed@)\n                i :size_t 1U\n                while: i < length(holder)\n'); j=t.index('                state\\target := place\n                state\\aimed_type := kind\n',i)
walk=t[i:j]; e=t.index('                return: Interpreter\\flows\\next\n',j)+len('                return: Interpreter\\flows\\next\n')
t=t[:i]+'''                return: Interpreter\\state_holder_place_type_itself_to_int\\walked(state holder (cast: (@byte) placed@) kind itself)
            # the first step is an expression in a group, `(cast: (@T) x)\\field`, or an element, `jobs[i]\\field`
            begun:
                arena :@KernelArena state\\arena
                steps :@@ (cast: (@@) holder\\storage)
                if: Printer\\arena_place\\field(arena steps) = Printer\\field\\group
                    only :@KernelLmx (cast: (@KernelLmx) steps[0])
                    inside :@@ (cast: (@@) only\\storage)
                    # a cast is told by its head before anything is computed: another expression is left to who reads such a path
                    if: length(only) != 1U || Printer\\arena_place\\field(arena inside) != Printer\\field\\frame || Printer\\arena_name_word\\equals(arena Names\\arena_slot\\lookup(arena inside) "cast") = 0
                        return: -1
                    valued :int Interpreter\\state_slot_to_int\\computed(state inside)
                    if: valued != Interpreter\\flows\\next
                        return: valued
                    pointed :uintptr_t (cast: (uintptr_t) state\\answer\\magnitude)
                    of_type :@KernelLmx state\\answer\\type
                    if: Interpreter\\state_type_to_ref_lmx_record\\registered(state of_type) = 0
                        return: Interpreter\\state_rule_to_int\\refuse(state "a path from an expression that is no pointer to a record of C is not interpreted yet")
                    return: Interpreter\\state_holder_place_type_itself_to_int\\walked(state holder (cast: (@byte) @pointed) of_type 0)
                # an Array's element is another's to read; `p[i]` stands i records after p
                bracketed :@KernelLmx Names\\arena_slot\\lookup(arena steps)
                if: bracketed = 0 || length(bracketed) < 2U || Printer\\arena_place\\field(arena steps) != Printer\\field\\square
                    return: -1
                based :@KernelLmx Names\\arena_bytes_count\\intern(arena (cast: (@char) bracketed\\storage) length(bracketed) - 1U)
                found :@@ Interpreter\\state_name_to_ref_ref\\visible(state based)
                if: found = 0 || found@ = 0 || Interpreter\\state_type_to_int\\pointered(state Records\\value\\type_of((cast: (@byte) found@))) = 0
                    return: -1
                took :int Interpreter\\state_slot_to_int\\element(state steps)
                if: took != Interpreter\\flows\\next
                    return: took
                stood :@byte state\\target
                stood_as :@KernelLmx state\\aimed_type
                if: Interpreter\\state_type_to_ref_lmx_record\\standing(state stood_as) != 0
                    return: Interpreter\\state_holder_place_type_itself_to_int\\walked(state holder stood stood_as 1)
                if: Interpreter\\state_type_to_ref_lmx_record\\registered(state stood_as) != 0
                    return: Interpreter\\state_holder_place_type_itself_to_int\\walked(state holder stood stood_as 0)
                return: Interpreter\\state_rule_to_int\\refuse(state "a path through a pointer to no Structure is not interpreted yet")
'''.replace('\\\\\\\\','\\\\')+t[e:]
k+=1
lay('''        # the bytes from one to the next of the TYPE: a pointer's,''','''        # the steps of a path after its first, over records of the registry of C: place holds a pointer of TYPE kind to one, or, where itself is 1, is the record. The place of the last step into
        # state\\target, its TYPE into state\\aimed_type
        state_holder_place_type_itself_to_int:
            state :@InterpreterState
            holder :@KernelLmx
            place :@byte
            kind :@KernelLmx
            itself :int
            return: int
            walked:
                arena :@KernelArena state\\arena
                steps :@@ (cast: (@@) holder\\storage)
                here :@byte place
                as :@KernelLmx kind
                direct :int itself
                i :size_t 1U
                while: i < length(holder)
                    owner :@KernelLmx 0
                    if: direct != 0
                        owner := Interpreter\\state_type_to_ref_lmx_record\\standing(state as)
                    else:
                        owner := Interpreter\\state_type_to_ref_lmx_record\\registered(state as)
                    written_as :int Printer\\arena_place\\field(arena steps + i)
                    word :@KernelLmx Names\\arena_slot\\lookup(arena steps + i)
                    indexed :@KernelLmx 0
                    if: written_as = Printer\\field\\square && word != 0 && length(word) > 1U
                        indexed := (cast: (@KernelLmx) steps[i])
                        word := Names\\arena_bytes_count\\intern(arena (cast: (@char) word\\storage) length(word) - 1U)
                        if: length(indexed) != 1U
                            return: Interpreter\\state_rule_to_int\\refuse(state "an index of this form is not interpreted yet")
                    if: owner = 0 || (written_as != Printer\\field\\atom && indexed = 0)
                        return: Interpreter\\state_rule_to_int\\refuse(state "a path through a pointer to no Structure is not interpreted yet")
                    address :@byte here
                    if: direct = 0
                        address := (cast: (@byte) ((cast: (@@) here))[0])
                    direct := 0
                    if: address = 0
                        return: Interpreter\\state_rule_to_int\\refuse(state "a dereference of a null pointer")
                    offset :size_t 0U
                    met :int Interpreter\\state_owner_name_offset_type_to_int\\field(state owner word @offset @as)
                    if: met = 1
                        return: Interpreter\\state_rule_to_int\\refuse(state "the record that the pointer aims at has no field of this name")
                    if: met != 0
                        return: Interpreter\\state_rule_to_int\\refuse(state "a field of a record whose layout is not known is not interpreted yet")
                    here := address + offset
                    following :int Interpreter\\state_address_type_to_int\\followed(state here as)
                    if: following != Interpreter\\flows\\next
                        return: following
                    if: indexed != 0
                        # `a\\items[n]`: n of what the field points to after it
                        if: Interpreter\\state_type_to_int\\pointered(state as) = 0
                            return: Interpreter\\state_rule_to_int\\refuse(state "an index of what is no pointer in a path is not interpreted yet")
                        from :@byte (cast: (@byte) ((cast: (@@) here))[0])
                        if: from = 0
                            return: Interpreter\\state_rule_to_int\\refuse(state "a dereference of a null pointer")
                        flow :int Interpreter\\state_slot_to_int\\computed(state (cast: (@@) indexed\\storage))
                        if: flow != Interpreter\\flows\\next
                            return: flow
                        if: state\\answer\\floating != 0 || Interpreter\\state_type_to_int\\pointered(state state\\answer\\type) != 0
                            return: Interpreter\\state_rule_to_int\\refuse(state "an index that is no integer is not interpreted yet")
                        of_field :@KernelTypeFields (cast: (@KernelTypeFields) as\\storage)
                        as := (cast: (@KernelLmx) (of_field\\target)@)
                        width :size_t Interpreter\\state_type_to_size_t\\spanned(state as)
                        if: width = 0U
                            return: Interpreter\\state_rule_to_int\\refuse(state "arithmetic on a pointer is not interpreted yet")
                        apart :size_t (cast: (size_t) state\\answer\\magnitude) * width
                        if: state\\answer\\negative != 0
                            apart := 0U - apart
                        here := (cast: (@byte) ((cast: (uintptr_t) from) + apart))
                        reached :int Interpreter\\state_address_type_to_int\\followed(state here as)
                        if: reached != Interpreter\\flows\\next
                            return: reached
                        if: Interpreter\\state_type_to_ref_lmx_record\\standing(state as) != 0
                            direct := 1
                    i := i + 1U
                state\\target := here
                state\\aimed_type := as
                state\\aimed_at := 0
                return: Interpreter\\flows\\next
        ---
        # the bytes from one to the next of the TYPE: a pointer's,'''.replace('\\\\','\\'))
open(p,'w',encoding='utf-8').write(t); print('interpreter.lm2',k)
