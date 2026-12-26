# apply.py KERNELFOLDER: a method that only a field of the program names and that cannot be written is left out of the unit (over the join of 221 of 8b3d2dcbf3). Exact lines, each once.
import sys
D=sys.argv[1]+'/'
def edit(f,pairs):
    t=open(D+f,encoding='utf-8').read()
    for a,b in pairs:
        if t.count(a)!=1: sys.exit('%s: %d times: %s'%(f,t.count(a),a[:120]))
        t=t.replace(a,b)
    open(D+f,'w',encoding='utf-8').write(t)
edit('layout.lm2',[(r'''            aimed_methods :@
''',r'''            aimed_methods :@
            # THE METHODS OF FIELDS THAT ARE NOT WRITTEN: a method that nothing but a field names, `f :@ @(Other\go)`, and that the walk refuses, or that calls one it refuses, is no fault of the program: it
            # has no machine code, its field keeps the node, and the interpreter calls it. A chain of two words {method, next}, found by one walk of the unit and left out by the next; aimed_again 1 where a
            # walk found more of them; aimed_none 1 where none of the methods of fields is written, since the walk could not say which one stops it (kernel/unit.lm2)
            aimed_left :@, aimed_again :int, aimed_none :int
'''),
(r'''            no_letters :int
''',r'''            no_letters :int
            # the number of the first method that is on the list for a field alone (those of the code are written before it), 0 where there is none; a byte for each method number: 1 where the walk refused it;
            # aimed_walked 1 once all of them were tried
            aimed_from :size_t, aimed_failed :@char, aimed_failed_room :size_t, aimed_walked :int
''')])
edit('arena.lm2',[(r'''                arena\aimed_methods := 0
''',r'''                arena\aimed_methods := 0
                arena\aimed_left := 0
                arena\aimed_again := 0
                arena\aimed_none := 0
''')])
edit('walk.lm2',[(r'''                Memory\address\free(state\call_from)
''',r'''                Memory\address\free(state\call_from)
                Memory\address\free(state\aimed_failed)
''')])
edit('unit.lm2',[
(r'''                state\no_letters := letterless
''',r'''                state\no_letters := letterless
                state\aimed_from := 0U
                state\aimed_failed := 0
                state\aimed_failed_room := 0U
                state\aimed_walked := 0
'''),
(r'''                arena\own_candidate := 0
''',r'''                arena\own_candidate := 0
                arena\aimed_left := 0
                arena\aimed_again := 0
                arena\aimed_none := 0
'''),
# the unit is walked once more without the methods of fields that this walk refused
(r'''                if: outcome@ != 1 || state\letters = 0 || letterless != 0
                    # the catalogue is told''',r'''                if: outcome@ = 1 && state\aimed_from != 0U
                    # the walk was stopped among them, by what no method answers for: none of them is written
                    if: state\aimed_walked = 0
                        arena\aimed_none := 1
                        arena\aimed_again := 1
                    if: arena\aimed_again != 0
                        arena\aimed_again := 0
                        if: main_out@ != 0
                            LowerOut\text_to_int\release(main_out@)
                        LowerOut\text_to_int\release(key_out@)
                        Walk\state_to_int\release(state)
                        methods\used := methods_before
                        declarations\used := declarations_before
                        return: Unit\arena_entries_methods_declarations_to_ref_state\walked(arena entries methods declarations tests unchanged key_out root_out main_out outcome letterless)
                if: outcome@ != 1 || state\letters = 0 || letterless != 0
                    # the catalogue is told'''),
# no longer first
(r'''                # the methods written in the fields of the program, `f :@ @(Other\go)`: no code need name them, and the field takes their machine code
                aimed_link :@@ (cast: (@@) state\arena\aimed_methods)
                program_top :@KernelLmx state\code_root
                while: program_top != 0 && program_top\parent != 0
                    program_top := program_top\parent
                while: state\protos = 0 && aimed_link != 0
                    aimed_record :@@ (cast: (@@) aimed_link[0])
                    aimed_one :@KernelLmx (cast: (@KernelLmx) aimed_record[0])
                    aimed_top :@KernelLmx aimed_one
                    while: aimed_top != 0 && aimed_top\parent != 0
                        aimed_top := aimed_top\parent
                    if: aimed_top != 0 && aimed_top = program_top
                        kept_aimed :@KernelLmx state\callee
                        state\callee := aimed_one
                        if: Walk\state_to_int\reached(state) != 0 || Walk\state_entry_to_int\address(state aimed_one) != 0
                            return: 1
                        state\callee := kept_aimed
                    aimed_link := (cast: (@@) aimed_link[1])
''',r'''                aimed_listed :int 0
'''),
(r'''                        if: entry_at >= state\entry_count && guard_at >= state\guarded_count
                            break
''',r'''                        if: entry_at >= state\entry_count && guard_at >= state\guarded_count
                            if: aimed_listed != 0
                                break
                            # all that the code needs is written: now the methods written in the fields of the program, `f :@ @(Other\go)`: no code need name them, and the field takes their machine code
                            aimed_listed := 1
                            if: Unit\state_to_int_fields\listed(state) != 0
                                return: 1
                            continue
'''),
(r'''                        outcome := Unit\state_slot_key_to_int\block(state members + member made\bytes)
                        state\writing := 0U
''',r'''                        diagnosed :size_t length(state\refused) + length(state\unwritten)
                        outcome := Unit\state_slot_key_to_int\block(state members + member made\bytes)
                        state\writing := 0U
                        if: outcome = 0 && state\aimed_from != 0U && number_now >= state\aimed_from && length(state\refused) + length(state\unwritten) != diagnosed
                            outcome := Unit\state_number_to_int_field\refused(state number_now)
'''),
(r'''                # the pointer to the graph is given to the methods that need it: the closure over the records, then the holes of each text are filled''',r'''                # where a method that only a field names was refused, this text is not to be read: the next walk leaves it out
                state\aimed_walked := 1
                if: state\aimed_failed != 0
                    if: Unit\state_to_int_fields\left(state) != 0
                        return: 1
                    return: 0
                # the pointer to the graph is given to the methods that need it: the closure over the records, then the holes of each text are filled'''),
# a refusal with no words is a refusal all the same
(r'''                    LowerOut\text_word_to_int\add(line "X|")
''',r'''                    if: state\form = 0
                        state\form := "a form that is not written, and the walk names no rule of it"
                    LowerOut\text_word_to_int\add(line "X|")
'''),
(r'''        # the Array the diagnostic of the walk's form goes to: `errors` for a rule's refusal, `unwritten` for a form not written yet
''',r'''        state_number_to_int_field:
            state :@WalkState
            number :size_t
            return: int
            # the method of that number, which only a field names, was refused by the walk: 0, or 1 where memory is short
            refused:
                if: number >= state\aimed_failed_room
                    wide :size_t number * 2U + 64U
                    made :@ Walk\address_size_to_ref\wider((cast: (@) state\aimed_failed) state\aimed_failed_room wide)
                    if: made = 0
                        return: 1
                    state\aimed_failed := (cast: (@char) made)
                    Memory\destination_value_count\fill(state\aimed_failed + state\aimed_failed_room 0 wide - state\aimed_failed_room)
                    state\aimed_failed_room := wide
                state\aimed_failed[number] := 1
                return: 0
        ---
        # the methods written in the fields of the program (arena aimed_methods, made by the Builder)
        state_to_int_fields:
            state :@WalkState
            return: int
            # they go on the list, after all that the code reaches; those left out by an earlier walk of this unit do not. 0, or 1 where memory is short
            listed:
                arena :@KernelArena state\arena
                if: state\protos != 0 || arena\aimed_none != 0
                    return: 0
                link :@@ (cast: (@@) arena\aimed_methods)
                program_top :@KernelLmx state\code_root
                while: program_top != 0 && program_top\parent != 0
                    program_top := program_top\parent
                first :size_t state\reach_count + 1U
                kept :@KernelLmx state\callee
                while: link != 0
                    record :@@ (cast: (@@) link[0])
                    one :@KernelLmx (cast: (@KernelLmx) record[0])
                    top :@KernelLmx one
                    while: top != 0 && top\parent != 0
                        top := top\parent
                    out :int 0
                    left_link :@@ (cast: (@@) arena\aimed_left)
                    while: left_link != 0 && out = 0
                        if: (cast: (@byte) left_link[0]) = (cast: (@byte) one)
                            out := 1
                        left_link := (cast: (@@) left_link[1])
                    if: top != 0 && top = program_top && out = 0
                        state\callee := one
                        if: Walk\state_to_int\reached(state) != 0 || Walk\state_entry_to_int\address(state one) != 0
                            return: 1
                    link := (cast: (@@) link[1])
                state\callee := kept
                if: state\reach_count >= first
                    state\aimed_from := first
                return: 0
            # those that were refused, and those that reach a refused one by their calls, are noted for the next walk; where a refused one is reached from none of them by a call (its address is taken in one),
            # the next walk writes no method of a field. 0, or 1 where memory is short
            left:
                arena :@KernelArena state\arena
                changed :int 1
                while: changed != 0
                    changed := 0
                    edge :size_t 0U
                    while: edge < state\call_count
                        size_t: from := state\call_from[edge], to := state\call_to[edge]
                        edge := edge + 1U
                        if: from < state\aimed_from || to >= state\aimed_failed_room
                            continue
                        if: state\aimed_failed[to] = 0 || (from < state\aimed_failed_room && state\aimed_failed[from] != 0)
                            continue
                        if: Unit\state_number_to_int_field\refused(state from) != 0
                            return: 1
                        changed := 1
                link :@@ (cast: (@@) arena\aimed_methods)
                more :int 0
                while: link != 0
                    record :@@ (cast: (@@) link[0])
                    number :size_t state\aimed_from
                    found :size_t 0U
                    while: number <= state\reach_count && number < state\aimed_failed_room && found = 0U
                        if: state\aimed_failed[number] != 0 && (cast: (@byte) state\reach[number - 1U]) = (cast: (@byte) record[0])
                            found := number
                        number := number + 1U
                    if: found != 0U
                        kept :@@ (cast: (@@) Arena\arena_count_alignment\allocate(arena, 2U * sizeof(@), sys.alignof(@)))
                        if: kept = 0
                            return: 1
                        kept[0] := record[0]
                        kept[1] := arena\aimed_left
                        arena\aimed_left := (cast: (@) kept)
                        # two fields may name one method: it is noted once
                        state\aimed_failed[found] := 0
                        more := 1
                    link := (cast: (@@) link[1])
                if: more = 0
                    arena\aimed_none := 1
                arena\aimed_again := 1
                return: 0
        ---
        # the Array the diagnostic of the walk's form goes to: `errors` for a rule's refusal, `unwritten` for a form not written yet
''')])
