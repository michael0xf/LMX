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
                Memory\address\free(state\ctx_info_group)
                Memory\address\free(state\ctx_info_flag)
                Memory\address\free(state\ctx_info_from)
                Memory\address\free(state\ctx_info_to)
                Memory\address\free(state\ctx_info_slots)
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
# A TARGET THAT STANDS LATER THAN THE CELL. The Builder finds a name of DATA by the lexical levels, back and forward alike (builder.lm2 lexical, aimed), so the text may name a later target as the program
# did, `held :@ @Later`: where the Builder, asked from this very cell, answers the same Structure, the reading back gives the same record. The refusal stays where it answers another one or none
edit('writer.lm2',[(r'''                            if: below != 0U
                                # said with its cell and its target''',r'''                            by_name :int 0
                            if: below != 0U && mention = 0 && slot != 0
                                by_name := Writer\state_holder_slot_child_to_int\told(state holder slot first)
                            if: below != 0U && by_name = 0
                                # said with its cell and its target'''),
(r'''                            start := 0U
                            ahead := 1
''',r'''                            start := 0U
                            ahead := (cast: (int) (by_name = 0))
'''),
(r'''        state_holder_slot_target_mention_to_int:
''',r'''        state_holder_slot_child_to_int:
            state :@WriterState
            holder :@KernelLmx
            slot :@@
            child :@KernelLmx
            return: int
            # 1 where the name of child, a field of the Structure that is printed, leads the Builder to child from the cell at slot of holder
            told:
                arena :@KernelArena state\page\arena
                root :@KernelLmx (state\forms + 0U)\node
                word :@KernelLmx Writer\state_structure_child_to_ref_lmx\named(state root (cast: (@) child))
                if: word = 0 || child\parent != root
                    return: 0
                answered :int 0
                found :@KernelLmx Builder\arena_level_name_told_to_ref_lmx\lexical(arena holder Records\arena_list_slot_to_size_t\index(arena holder slot) 0 1 word @answered)
                return: (cast: (int) (answered = 1 && found = child))
        ---
        state_holder_slot_target_mention_to_int:
''')])
# the groups of the calls are asked by their address: the table was looked through from its beginning for each question, which with the methods of a whole library (Mix) took most of the time
edit('layout.lm2',[(r'''            ctx_info_room :size_t
''',r'''            ctx_info_room :size_t
            # the numbers of the groups by their addresses: a table of ctx_info_slots_room places, a power of two at least twice the count; 0 is empty
            ctx_info_slots :@size_t, ctx_info_slots_room :size_t
''')])
edit('walk.lm2',[(r'''            index:
                at :size_t 0U
                while: at < state\ctx_info_count
                    if: (cast: (@byte) state\ctx_info_group[at]) = (cast: (@byte) node)
                        return: at + 1U
                    at := at + 1U
''',r'''            index:
                if: (state\ctx_info_count + 1U) * 2U > state\ctx_info_slots_room
                    slots_room :size_t state\ctx_info_slots_room * 2U
                    if: slots_room = 0U
                        slots_room := 256U
                    slots :@size_t (cast: (@size_t) Memory\count_size\allocate(slots_room sizeof(size_t)))
                    if: slots = 0
                        return: 0U
                    Memory\destination_value_count\fill(slots 0 slots_room * sizeof(size_t))
                    Memory\address\free(state\ctx_info_slots)
                    state\ctx_info_slots := slots
                    state\ctx_info_slots_room := slots_room
                    laid :size_t 0U
                    while: laid < state\ctx_info_count
                        place :size_t Walk\state_node_to_size_t_slot\place(state (cast: (@KernelLmx) state\ctx_info_group[laid]))
                        slots[place] := laid + 1U
                        laid := laid + 1U
                here :size_t Walk\state_node_to_size_t_slot\place(state node)
                if: state\ctx_info_slots[here] != 0U
                    return: state\ctx_info_slots[here]
'''),
(r'''                state\ctx_info_group[state\ctx_info_count] := (cast: (@) node)
''',r'''                state\ctx_info_slots[here] := state\ctx_info_count + 1U
                state\ctx_info_group[state\ctx_info_count] := (cast: (@) node)
'''),
(r'''        state_node_to_int_info:
''',r'''        # the place of node in ctx_info_slots: where it stands, or the empty one it is due to
        state_node_to_size_t_slot:
            state :@WalkState
            node :@KernelLmx
            return: size_t
            place:
                mask :size_t state\ctx_info_slots_room - 1U
                bits :size_t (cast: (size_t) (cast: (uintptr_t) node))
                at :size_t ((bits >> 4) ^ (bits >> 13)) & mask
                while: state\ctx_info_slots[at] != 0U && (cast: (@byte) state\ctx_info_group[state\ctx_info_slots[at] - 1U]) != (cast: (@byte) node)
                    at := (at + 1U) & mask
                return: at
        ---
        state_node_to_int_info:
''')])
# an expression refused with no words
edit('unit.lm2',[(r'''                outcome :int Walk\state_slot_out_to_int\type(state slot cell)
                line :@LowerText LowerOut\to_ref_text\new()
                if: line = 0
                    return: 1
''',r'''                outcome :int Walk\state_slot_out_to_int\type(state slot cell)
                line :@LowerText LowerOut\to_ref_text\new()
                if: line = 0
                    return: 1
                if: outcome != 0 && state\form = 0
                    state\form := "a form that is not written, and the walk names no rule of it"
'''),
(r'''                    if: written = 0
                        LowerOut\text_word_to_int\add(line text\bytes)
                    else:
                        LowerOut\text_word_to_int\add(line state\form)
''',r'''                    if: written = 0
                        LowerOut\text_word_to_int\add(line text\bytes)
                    else:
                        if: state\form = 0
                            state\form := "a form that is not written, and the walk names no rule of it"
                        LowerOut\text_word_to_int\add(line state\form)
''')])
# one name of a value and of a method in one group (`text :[]char` and the method `text:`), and a field that bears the name of its target: the Builder's question is «name -> Structure», so a value is no answer
# to it, and the text may use the name where the Builder is led to the same Structure
edit('writer.lm2',[(r'''                    if: Names\arena_slot\lookup(arena cells + at) = label
                        seen := seen + 1U
                    at := at + 1U
                if: seen != 1U
                    return: 0
                return: label
''',r'''                    if: Names\arena_slot\lookup(arena cells + at) = label
                        seen := seen + 1U
                    at := at + 1U
                if: seen != 1U && (cast: (@) Builder\arena_level_name_to_ref_lmx\only(arena structure label)) != child
                    return: 0
                return: label
'''),
(r'''                        if: Names\arena_slot\lookup(arena held + each) = head && held[each] != (cast: (@) up[index])
                            return: 1
''',r'''                        if: Names\arena_slot\lookup(arena held + each) = head && held[each] != (cast: (@) up[index])
                            told_here :int 0
                            if: slot = 0 || mention != 0 || Builder\arena_level_name_told_to_ref_lmx\lexical(arena holder Records\arena_list_slot_to_size_t\index(arena holder slot) 0 1 head @told_here) != up[index] || told_here != 1
                                return: 1
''')])
# the values that the failures of a group carry are the same at each call of it; they were gathered anew each time, over all that its methods call. With the methods of a library that all declare failures (Mix)
# that was most of the time: kept for each group while the unit is walked
edit('layout.lm2',[(r'''            fault_serial :size_t, fault_visits :@FailureVisit
''',r'''            fault_serial :size_t, fault_visits :@FailureVisit
            # the values of the failures of a group, once gathered: the group, the target it was walked for, and its values (kernel/walk.lm2 state_group_values_to_int)
            values_groups :@@, values_targets :@@, values_kept :@FailureValues, values_count :size_t, values_room :size_t
''')])
edit('walk.lm2',[(r'''                Memory\address\free(state\ctx_info_to)
                Memory\address\free(state\ctx_info_slots)
''',r'''                Memory\address\free(state\ctx_info_to)
                Memory\address\free(state\ctx_info_slots)
                kept_values :size_t 0U
                while: kept_values < state\values_count
                    Walk\state_values_to_int\release(state state\values_kept + kept_values)
                    kept_values := kept_values + 1U
                Memory\address\free(state\values_groups)
                Memory\address\free(state\values_targets)
                Memory\address\free(state\values_kept)
'''),
(r'''            # the values of all the failures that the methods of the group declare, in the order of the methods and of their lists. 0; the note of the refusal, or 2 where memory is short
            gathered:
''',r'''            # the values of all the failures that the methods of the group declare, in the order of the methods and of their lists. 0; the note of the refusal, or 2 where memory is short
            gathered:
                # inside a chain of failures, for a generic group bound to a TYPE and into a list begun, the answer is of that place alone
                if: group = 0 || state\fault_visits != 0 || state\auto_type != 0 || values\count != 0U
                    return: Walk\state_group_values_to_int\collected(state group values)
                at :size_t 0U
                while: at < state\values_count
                    if: (cast: (@byte) state\values_groups[at]) = (cast: (@byte) group) && (cast: (@byte) state\values_targets[at]) = (cast: (@byte) (cast: (@) state\target))
                        return: Walk\state_values_values_to_int\copied(state state\values_kept + at values)
                    at := at + 1U
                outcome :int Walk\state_group_values_to_int\collected(state group values)
                if: outcome != 0
                    return: outcome
                if: state\values_count >= state\values_room
                    room :size_t state\values_room * 2U + 32U
                    used :size_t state\values_count
                    groups_made :@ Walk\address_size_to_ref\wider((cast: (@) state\values_groups) used * sizeof(@) room * sizeof(@))
                    if: groups_made = 0
                        return: 2
                    state\values_groups := (cast: (@@) groups_made)
                    targets_made :@ Walk\address_size_to_ref\wider((cast: (@) state\values_targets) used * sizeof(@) room * sizeof(@))
                    if: targets_made = 0
                        return: 2
                    state\values_targets := (cast: (@@) targets_made)
                    kept_made :@ Walk\address_size_to_ref\wider((cast: (@) state\values_kept) used * sizeof(FailureValues) room * sizeof(FailureValues))
                    if: kept_made = 0
                        return: 2
                    state\values_kept := (cast: (@FailureValues) kept_made)
                    state\values_room := room
                Memory\destination_value_count\fill(state\values_kept + state\values_count 0 sizeof(FailureValues))
                if: Walk\state_values_values_to_int\copied(state values state\values_kept + state\values_count) != 0
                    return: 2
                state\values_groups[state\values_count] := (cast: (@) group)
                state\values_targets[state\values_count] := (cast: (@) state\target)
                state\values_count := state\values_count + 1U
                return: 0
            collected:
'''),
(r'''        state_group_values_to_int:
''',r'''        state_values_values_to_int:
            state :@WalkState
            source :@FailureValues
            values :@FailureValues
            return: int
            # the values of source after those of values; 0, or 2 where memory is short
            copied:
                at :size_t 0U
                while: at < source\count
                    if: Walk\state_values_to_int\roomy(state values) != 0
                        return: 2
                    values\names[values\count] := source\names[at]
                    values\types[values\count] := source\types[at]
                    values\numbers[values\count] := source\numbers[at]
                    values\count := values\count + 1U
                    at := at + 1U
                return: 0
        ---
        state_group_values_to_int:
''')])
# whether a word is declared anywhere in the graph is asked by a walk over the whole of it, for each place that uses a word the search does not find: the graph is the same while the unit is walked, so each
# word is looked for once
edit('layout.lm2',[(r'''            values_groups :@@, values_targets :@@,''',r'''            # the words that were looked for in the whole graph, and the answers: 1 found, plus 2 where a TYPE was asked for (kernel/walk.lm2 declared_anywhere)
            sought_words :@@, sought_answers :@char, sought_count :size_t, sought_room :size_t
            values_groups :@@, values_targets :@@,''')])
edit('walk.lm2',[(r'''                Memory\address\free(state\values_groups)
''',r'''                Memory\address\free(state\sought_words)
                Memory\address\free(state\sought_answers)
                Memory\address\free(state\values_groups)
'''),
(r'''            declared_anywhere:
''',r'''            declared_anywhere:
                asked :char (cast: (char) 0)
                if: state\type_asked != 0
                    asked := (cast: (char) 2)
                # a source that sys.translate looks at is another graph for each code_root: asked anew
                if: state\code_root != 0 && state\code_root\parent != 0
                    return: Walk\state_word_to_int\looked_for(state word)
                at :size_t 0U
                while: at < state\sought_count
                    if: (cast: (@byte) state\sought_words[at]) = (cast: (@byte) word) && (state\sought_answers[at] & 2) = asked
                        return: state\sought_answers[at] & 1
                    at := at + 1U
                answer :int Walk\state_word_to_int\looked_for(state word)
                if: state\sought_count >= state\sought_room
                    room :size_t state\sought_room * 2U + 32U
                    words_made :@ Walk\address_size_to_ref\wider((cast: (@) state\sought_words) state\sought_count * sizeof(@) room * sizeof(@))
                    if: words_made = 0
                        return: answer
                    state\sought_words := (cast: (@@) words_made)
                    answers_made :@ Walk\address_size_to_ref\wider((cast: (@) state\sought_answers) state\sought_count room)
                    if: answers_made = 0
                        return: answer
                    state\sought_answers := (cast: (@char) answers_made)
                    state\sought_room := room
                state\sought_words[state\sought_count] := (cast: (@) word)
                state\sought_answers[state\sought_count] := asked
                if: answer != 0
                    state\sought_answers[state\sought_count] := (cast: (char) (asked + 1))
                state\sought_count := state\sought_count + 1U
                return: answer
            looked_for:
''')])
