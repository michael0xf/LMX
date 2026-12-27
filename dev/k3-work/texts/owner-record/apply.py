# apply.py KERNELFOLDER: the record of the active places of an owner (DESIGN.md; over the parts of 226). Exact text, each once.
import sys
D=sys.argv[1]+'/'
def edit(f,pairs):
    t=open(D+f,encoding='utf-8').read()
    for a,b in pairs:
        if t.count(a)!=1: sys.exit('%s: %d times: %s'%(f,t.count(a),a[:120]))
        t=t.replace(a,b)
    open(D+f,'w',encoding='utf-8').write(t)
edit('layout.lm2',[(r"""            catching :@@, raised :@int
""",r"""            catching :@@, raised :@int
            # the innermost record of an active place of an owner (OwnerPlace, in the C frame of the entry that made the place), 0 where none is linked
            owners :@@
"""),
(r"""        # THE ANSWER OF ONE LOOKUP OF A NAME, a local of the method that asks (Walk state_into_to_int find; WALK-STATE-IN-THE-FRAME, D): the first declaration met at the nearest level that has one: its TYPE (0 where
""",r"""        # AN ACTIVE PLACE OF AN OWNER, a local of the entry that made the place (kernel/thread.lm2 owner_index_made_record_to_ref): the record linked before it, the Structure of the owner in the
        # graph, the number of the place in it, and the address of the place
        OwnerPlace:
            before :@, owner :@, index :size_t, place :@
        # THE ANSWER OF ONE LOOKUP OF A NAME, a local of the method that asks (Walk state_into_to_int find; WALK-STATE-IN-THE-FRAME, D): the first declaration met at the nearest level that has one: its TYPE (0 where
"""),
(r"""            guard_callee :@KernelLmx, fault_guarded :int
""",r"""            guard_callee :@KernelLmx, fault_guarded :int
            # the records of the entry being written: their lines, and 1 while the hidden places of an entry are written
            record_lines :@LowerText, record_making :int
            # the methods whose address the program takes, read once (Walk state_node_to_int_referred)
            referred :@@, referred_count :size_t, referred_room :size_t, referred_built :int
""")])
edit('message.lm2',[(r"""                    thread\catching := RuntimeRecords\arena_value_to_ref_ref\make(arena 0)
""",r"""                    thread\catching := RuntimeRecords\arena_value_to_ref_ref\make(arena 0)
                    thread\owners := RuntimeRecords\arena_value_to_ref_ref\make(arena 0)
""")])
edit('thread.lm2',[(r"""        raised_to_int:
            fields :@ThreadFields
""",r"""        # THE RECORD OF AN OWNER'S ACTIVE PLACES (LMX_semantics 17.2, «The active frame of `outer` supplies the place»; plan item 33). The entry of a method that makes a place of an owner links its
        # record for the time of the call; an entry reached below it, by an address or from a stranger's method, finds the place there. The nearest record is that of the innermost activation
        owners_to_ref:
            fields :@ThreadFields
            return: @
            top:
                if: fields = 0
                    return: 0
                return: (fields\owners)@
        owners_to_int:
            fields :@ThreadFields
            before :@
            return: int
            # the call is over, or a guard was leapt to: the records linked since are no more
            back:
                if: fields != 0
                    (fields\owners)@ := before
                return: 0
        owner_index_made_record_to_ref:
            fields :@ThreadFields
            owner :@
            index :size_t
            made :@
            record :@OwnerPlace
            return: @
            # the active place `index` of the Structure owner; where none is active, the one just made, whose record is linked
            active:
                if: fields = 0
                    return: made
                at :@OwnerPlace (cast: (@OwnerPlace) (fields\owners)@)
                while: at != 0
                    if: at\owner = owner && at\index = index
                        return: at\place
                    at := (cast: (@OwnerPlace) at\before)
                return: linked()
            # the place of an activation that begins: a method of the owner itself, whose places are its own, links them at its head, and the entry it was called by unlinks them
            linked:
                if: fields = 0
                    return: made
                record\before := (fields\owners)@
                record\owner := owner
                record\index := index
                record\place := made
                (fields\owners)@ := (cast: (@) record)
                return: made
        raised_to_int:
            fields :@ThreadFields
"""),
(r"""                (fields\catching)@ := 0
                return: status\ok
""",r"""                (fields\catching)@ := 0
                (fields\owners)@ := 0
                return: status\ok
"""),
(r"""                (fields\catching)@ := 0
                return: (fields\body_status)@
""",r"""                (fields\catching)@ := 0
                (fields\owners)@ := 0
                return: (fields\body_status)@
""")])
edit('unit.lm2',[(r"""                # what is refused before the body stops it: the body's writing forgets the note of the form (every expression starts with none)
                outcome :int arrayed
""",r"""                # a method of an owner whose places a stranger may ask for links them first
                if: arrayed = 0 && prologued = 0 && state\group != 0 && state\method != 0 && Walk\method_group_to_ref_lmx\of(state state\method) = state\group
                    prologued := Walk\state_group_text_to_int_linked\own(state state\group body_text)
                # what is refused before the body stops it: the body's writing forgets the note of the form (every expression starts with none)
                outcome :int arrayed
""")])
edit('walk.lm2',[(r"""        state_owner_to_int_hidden:
""",r"""        # THE METHODS WHOSE ADDRESS THE PROGRAM TAKES, `@m`, `@(G\m)`: what the names under each `@` lead to from where it stands, read once over the text of the program. A variable of the name of a method
        # that is seen from there is taken for it: an owner so told of a call that never comes links a record in vain, no more
        state_node_to_int_referred:
            state :@WalkState
            node :@KernelLmx
            return: int
            read:
                state\referred_built := 1
                root :@KernelLmx state\code_root
                if: root = 0
                    return: 0
                while: root\parent != 0
                    root := root\parent
                items :@@ (cast: (@@) root\storage)
                at :size_t state\kept_items
                while: at < length(root)
                    if: Walk\state_slot_to_int_referred\named(state items + at) != 0
                        return: 2
                    at := at + 1U
                return: 0
            # 1 where a method of the group node is such a one
            within:
                cells :@@ (cast: (@@) node\storage)
                at :size_t 0U
                while: at < length(node)
                    one :size_t 0U
                    while: one < state\referred_count
                        if: state\referred[one] = cells[at]
                            return: 1
                        one := one + 1U
                    at := at + 1U
                return: 0
        ---
        state_slot_to_int_referred:
            state :@WalkState
            slot :@@
            return: int
            # what stands in the cell, frames, groups, brackets and declarations, is gone through; 0, or 2 where memory is short
            named:
                arena :@KernelArena state\arena
                field :int Printer\arena_place\field(arena slot)
                if: field != Printer\field\frame && field != Printer\field\group && field != Printer\field\square && field != Printer\field\declaration
                    return: 0
                if: slot@ = 0 || Records\value\type_of((cast: (@byte) slot@)) != Types\arena_to_ref_lmx\structure(arena)
                    return: 0
                holder :@KernelLmx (cast: (@KernelLmx) slot@)
                cells :@@ (cast: (@@) holder\storage)
                sign :@KernelLmx Names\arena_slot\lookup(arena slot)
                if: field = Printer\field\frame && sign != 0 && length(holder) = 1U && Printer\arena_name_word\equals(arena sign "@") != 0
                    aimed :@@ Walk\state_grouped_to_ref_ref\left(state cells)
                    last :@KernelLmx 0
                    if: Printer\arena_place\field(arena aimed) = Printer\field\atom && Names\arena_slot\lookup(arena aimed) != 0
                        last := Builder\arena_level_name_to_ref_lmx\upward(arena holder\parent Names\arena_slot\lookup(arena aimed))
                    if: Printer\arena_place\field(arena aimed) = Printer\field\frame && Names\arena_slot\lookup(arena aimed) != 0 && Printer\arena_name_word\equals(arena Names\arena_slot\lookup(arena aimed) "\\") != 0
                        steps :@KernelLmx (cast: (@KernelLmx) aimed@)
                        step_cells :@@ (cast: (@@) steps\storage)
                        if: length(steps) != 0U && Printer\arena_place\field(arena step_cells) = Printer\field\atom && Names\arena_slot\lookup(arena step_cells) != 0
                            last := Builder\arena_level_name_to_ref_lmx\upward(arena holder\parent Names\arena_slot\lookup(arena step_cells))
                        step :size_t 1U
                        while: last != 0 && step < length(steps)
                            step_name :@KernelLmx Names\arena_slot\lookup(arena step_cells + step)
                            if: step_name = 0 || Printer\arena_place\field(arena step_cells + step) != Printer\field\atom
                                last := 0
                            else:
                                last := Interpreter\structure_name_to_ref_lmx\field(arena last step_name)
                            step := step + 1U
                    if: last != 0
                        if: state\referred_count >= state\referred_room
                            room :size_t state\referred_room * 2U + 64U
                            wide :@ Walk\address_size_to_ref\wider((cast: (@) state\referred) state\referred_count * sizeof(@) room * sizeof(@))
                            if: wide = 0
                                return: 2
                            state\referred := (cast: (@@) wide)
                            state\referred_room := room
                        state\referred[state\referred_count] := (cast: (@) last)
                        state\referred_count := state\referred_count + 1U
                at :size_t 0U
                while: at < length(holder)
                    if: Walk\state_slot_to_int_referred\named(state cells + at) != 0
                        return: 2
                    at := at + 1U
                return: 0
        ---
        state_owner_place_to_int_doubtful:
            state :@WalkState
            owner :@KernelLmx
            place :@KernelLmx
            return: int
            # the groups that stand in the node `place`, at any depth, and take a place of the owner, added to ctx_groups: 0, or 1 where memory is short
            takers:
                cells :@@ (cast: (@@) place\storage)
                sources :@@ (cast: (@@) owner\storage)
                at :size_t 0U
                while: at < length(place)
                    if: Printer\arena_place\field(state\arena cells + at) = Printer\field\frame && Unit\state_slot_to_int\holds_method(state cells + at) != 0
                        group :@KernelLmx (cast: (@KernelLmx) cells[at])
                        takes :int 0
                        one :size_t 0U
                        while: takes = 0 && one < length(owner)
                            label :@KernelLmx Names\arena_slot\lookup(state\arena sources + one)
                            if: label != 0 && Printer\arena_place\field(state\arena sources + one) = Printer\field\record
                                before :size_t state\ctx_count
                                takes := Walk\state_owner_to_int\needed(state owner group label)
                                state\ctx_count := before
                            one := one + 1U
                        if: takes != 0 && Walk\state_node_size_size_to_int_reach\add(state group state\ctx_count 0U) != 0
                            return: 1
                        if: Walk\state_owner_place_to_int_doubtful\takers(state owner group) != 0
                            return: 1
                    at := at + 1U
                return: 0
        ---
        # THE DOUBTFUL CALL OF AN OWNER (LMX_semantics 17.2, «The active frame of `outer` supplies the place»): the owner, while active, comes by direct calls to a group outside it that calls a method of
        # its own. That call hands no place on, so the place is to be found in the record of the owner; both roads ask it here
        state_owner_to_int_doubtful:
            state :@WalkState
            owner :@KernelLmx
            place :@KernelLmx
            return: int
            # 1 where a method so called takes the place of the owner
            brought:
                if: state\flat = 0 || owner = 0 || place = 0
                    return: 0
                kept_name :@KernelLmx state\want_name
                kept_cell :@@ state\want_cell
                kept_holder :@KernelLmx state\want_holder
                kept_head :@KernelLmx state\want_head
                kept_at :size_t state\want_at
                kept_on :int state\want_on
                kept_context :int state\want_context
                kept_wanted :@KernelLmx state\wanted
                kept_found :@KernelLmx state\found
                kept_named :int state\named
                kept_method :@KernelLmx state\callee
                base :size_t state\ctx_count
                kept_alone :int state\calls_alone
                state\calls_alone := 1
                answer :int 0
                here :size_t Walk\state_node_kind_to_size_t_active\place(state owner 5U)
                if: here < state\act_room && state\act_key[here] = 0U
                    answer := Walk\state_owner_to_int_doubtful\gathered(state owner 0)
                    state\ctx_count := base
                    here := Walk\state_node_kind_to_size_t_active\place(state owner 5U)
                if: answer = 0 && here < state\act_room
                    at :size_t state\act_from[here]
                    last :size_t state\act_to[here]
                    while: answer = 0 && at < last
                        answer := Walk\state_owner_to_int\needed(state owner (cast: (@KernelLmx) state\act_cells[at]) place)
                        at := at + 1U
                state\ctx_count := base
                state\calls_alone := kept_alone
                state\want_name := kept_name
                state\want_cell := kept_cell
                state\want_holder := kept_holder
                state\want_head := kept_head
                state\want_at := kept_at
                state\want_on := kept_on
                state\want_context := kept_context
                state\wanted := kept_wanted
                state\found := kept_found
                state\named := kept_named
                state\callee := kept_method
                return: answer
            # the groups of the owner that take a place of it and that a group outside it calls, which the owner reaches: read once, kept as the entry of kind 5; 0, or 1 where memory is short. An owner no
            # place of which is taken by a group in it, and nearly every one is such, asks for no closure of calls. `place` is not read
            gathered:
                own :size_t state\ctx_count
                if: Walk\state_owner_place_to_int_doubtful\takers(state owner owner) != 0
                    return: 1
                until_takers :size_t state\ctx_count
                kept_front :size_t own
                if: until_takers != own
                    # what the kernel's text calls is the kernel's: for an owner of the program nothing is read behind it
                    closure :size_t 2U
                    if: state\kept_items != 0U && Walk\state_node_to_int_kernel\within(state owner) = 0
                        closure := 3U
                    if: Walk\state_node_kind_mark_to_int_active\closed(state owner closure until_takers) != 0
                        return: 1
                    here :size_t Walk\state_node_kind_to_size_t_active\place(state owner closure)
                    if: here >= state\act_room
                        return: 1
                    at :size_t state\act_from[here]
                    last :size_t state\act_to[here]
                    while: at < last
                        reading :@KernelLmx (cast: (@KernelLmx) state\act_cells[at])
                        at := at + 1U
                        if: Walk\state_owner_to_int_doubtful\inside(state owner reading) != 0
                            continue
                        if: Walk\state_node_kind_mark_to_int_active\called(state reading 1U until_takers) != 0
                            return: 1
                        each :size_t until_takers
                        while: each < state\ctx_count
                            one :size_t kept_front
                            while: one < until_takers && state\ctx_groups[one] != state\ctx_groups[each]
                                one := one + 1U
                            if: one < until_takers
                                moved :@ state\ctx_groups[one]
                                state\ctx_groups[one] := state\ctx_groups[kept_front]
                                state\ctx_groups[kept_front] := moved
                                kept_front := kept_front + 1U
                            each := each + 1U
                        state\ctx_count := until_takers
                    # a method whose address the program takes is called from wherever that address comes to
                    if: state\referred_built = 0 && Walk\state_node_to_int_referred\read(state) != 0
                        return: 1
                    addressed :size_t kept_front
                    while: addressed < until_takers
                        if: Walk\state_node_to_int_referred\within(state (cast: (@KernelLmx) state\ctx_groups[addressed])) != 0
                            swapped :@ state\ctx_groups[addressed]
                            state\ctx_groups[addressed] := state\ctx_groups[kept_front]
                            state\ctx_groups[kept_front] := swapped
                            kept_front := kept_front + 1U
                        addressed := addressed + 1U
                state\ctx_count := kept_front
                return: (cast: (int) (Walk\state_node_kind_mark_to_int_active\keep(state owner 5U own) != 0))
            # 1 where the node `place` is the owner or stands in it, at any depth
            inside:
                above :@KernelLmx place
                while: above != 0 && above != owner
                    above := above\parent
                return: (cast: (int) (above != 0))
        ---
        state_owner_to_int_hidden:
"""),
(r"""                if: at = 33U
                    return: "Records\\owner_entry_to_ref_lmx"
""",r"""                if: at = 33U
                    return: "Records\\owner_entry_to_ref_lmx"
                if: at = 34U
                    return: "Thread\\owners_to_ref"
                if: at = 35U
                    return: "Thread\\owners_to_int"
                if: at = 36U
                    return: "Thread\\owner_index_made_record_to_ref"
"""),
(r"""                if: Walk\state_owner_to_int\needed(state owner group place) = 0
                    return: 0
                if: Walk\state_shadow_to_int\between(state group owner place) = 0
                    return: 1
                return: passed()
""",r"""                if: Walk\state_owner_to_int\needed(state owner group place) = 0
                    # a group of the owner that does not take the place itself holds it and hands it on, where a stranger may call back for it
                    if: group = owner || Walk\state_owner_to_int_doubtful\inside(state owner group) = 0
                        return: 0
                    return: Walk\state_owner_to_int_doubtful\brought(state owner place)
                if: Walk\state_shadow_to_int\between(state group owner place) = 0
                    return: 1
                return: passed()
"""),
(r"""                        if: Walk\state_owner_to_int\needed(state above Walk\method_group_to_ref_lmx\of(state state\callee) state\want_name) = 0
                            index := index + 1U
                            continue
                        if: passed != 0U && LowerOut\text_word_to_int\add(text ", ") != 0
""",r"""                        # an entry makes the places of an owner that is no active one, or finds them (state_entry_text_to_int)
                        if: entered != 0
                            if: foreign = 0
                                state\wanted := state\want_name
                                return: Walk\state_form_to_int\note(state "a method called back from outside its owner, which takes a place of another owner above the caller too" 0)
                            index := index + 1U
                            continue
                        if: passed != 0U && LowerOut\text_word_to_int\add(text ", ") != 0
"""),
(r"""                if: caller = 0 && state\r0 != 0 && state\method = state\code_root
                    caller := state\code_root
                above :@KernelLmx Walk\method_group_to_ref_lmx\of(state state\callee)\parent
""",r"""                entered :int 0
                if: slot != 0
                    entered := Walk\state_callee_to_int_entered\due(state state\callee)
                if: caller = 0 && state\r0 != 0 && state\method = state\code_root
                    caller := state\code_root
                above :@KernelLmx Walk\method_group_to_ref_lmx\of(state state\callee)\parent
"""),
(r"""                taken :int Walk\state_holder_size_text_size_to_int\context_taken(state Walk\method_group_to_ref_lmx\of(state state\callee) passed text 0U)
                if: taken != 0
                    return: taken
""",r"""                handed_from :size_t text\used
                taken :int Walk\state_holder_size_text_size_to_int\context_taken(state Walk\method_group_to_ref_lmx\of(state state\callee) passed text 0U)
                if: taken != 0
                    return: taken
                if: entered != 0
                    if: text\used != handed_from || Walk\state_holder_to_int_faults\any(state Walk\method_group_to_ref_lmx\of(state state\callee)) != 0 || Walk\state_callee_to_int\guarded(state state\callee) != 0
                        state\wanted := Names\arena_address\lookup(arena (cast: (@) state\callee))
                        return: Walk\state_form_to_int\note(state "a method called back from outside its owner that can fail, takes a place by context: or stands under a catch" 0)
                    return: 0
"""),
(r"""                            LowerOut\text_to_int\release(held_text)
                            LowerOut\text_to_int\release(line_text)
                            LowerOut\text_to_int\release(value_text)
                            if: forwarded != 0
""",r"""                            if: state\record_making != 0 && Walk\state_owner_to_int_doubtful\brought(state above state\want_name) != 0
                                recorded_line :int Walk\state_owner_index_serial_text_to_int\recorded(state above index held_serial held_text mark text)
                                if: recorded_line != 0
                                    return: recorded_line
                            LowerOut\text_to_int\release(held_text)
                            LowerOut\text_to_int\release(line_text)
                            LowerOut\text_to_int\release(value_text)
                            if: forwarded != 0
"""),
(r"""        state_entry_text_to_int:
""",r"""        state_owner_index_serial_text_to_int:
            state :@WalkState
            owner :@KernelLmx
            index :size_t
            serial :size_t
            type :@LowerText
            from :size_t
            text :@LowerText
            return: int
            # the address of the place just made, that stands in text after from, goes into the lines of the records, `lm_aN :@T (cast: (@T) active(lm_held, OWNER, INDEX, ADDRESS, @lm_rN))`, and the call takes
            # lm_aN: 0 written, 1 refused, 2 where memory is short
            recorded:
                if: state\record_lines = 0
                    state\record_lines := LowerOut\to_ref_text\new()
                lines :@LowerText state\record_lines
                active :@KernelLmx Walk\state_text_text_text_to_ref_lmx\library(state "Thread" "owner_index_made_record_to_ref" "active")
                if: lines = 0
                    return: 2
                if: active = 0
                    return: Walk\state_form_to_int\note(state "the record of an owner without the kernel's Thread" 0)
                if: LowerOut\text_word_to_int\add(lines "    lm_r") != 0 || LowerOut\text_number_to_int\write(lines serial) != 0 || LowerOut\text_word_to_int\add(lines " :c.OwnerPlace\n    lm_a") != 0 || LowerOut\text_number_to_int\write(lines serial) != 0
                    return: 2
                if: LowerOut\text_word_to_int\add(lines " :@") != 0 || LowerOut\text_bytes_count_to_int\add(lines type\bytes type\used) != 0 || LowerOut\text_word_to_int\add(lines " (cast: (@") != 0 || LowerOut\text_bytes_count_to_int\add(lines type\bytes type\used) != 0 || LowerOut\text_word_to_int\add(lines ") ") != 0
                    return: 2
                kept_current :@KernelLmx state\callee
                kept_want :@KernelLmx state\want_name
                kept_wanted :@KernelLmx state\wanted
                kept_marking :int state\owner_marking
                kept_reached :size_t state\reached_number
                state\callee := active
                state\owner_marking := 1
                answer :int Walk\state_slot_text_to_int\named_path(state 0 lines)
                if: answer = 0 && LowerOut\text_word_to_int\add(lines "(lm_held, (cast: (@) ") != 0
                    answer := 2
                if: answer = 0
                    answer := Walk\state_owner_text_to_int\graph_node(state owner lines)
                state\callee := kept_current
                state\want_name := kept_want
                state\wanted := kept_wanted
                state\owner_marking := kept_marking
                state\reached_number := kept_reached
                if: answer != 0
                    return: answer
                if: LowerOut\text_word_to_int\add(lines "), ") != 0 || LowerOut\text_number_to_int\write(lines index) != 0 || LowerOut\text_word_to_int\add(lines "U, (cast: (@) ") != 0 || LowerOut\text_bytes_count_to_int\add(lines text\bytes + from text\used - from) != 0
                    return: 2
                if: LowerOut\text_word_to_int\add(lines "), @lm_r") != 0 || LowerOut\text_number_to_int\write(lines serial) != 0 || LowerOut\text_word_to_int\add(lines "))\n") != 0
                    return: 2
                text\used := from
                if: LowerOut\text_word_to_int\add(text "lm_a") != 0 || LowerOut\text_number_to_int\write(text serial) != 0
                    return: 2
                return: 0
        ---
        # A CALL FROM OUTSIDE AN OWNER THAT MAY BE ACTIVE goes to the entry of the method, the function that stands behind its address: it finds the places of the owner or makes them
        state_callee_to_int_entered:
            state :@WalkState
            callee :@KernelLmx
            return: int
            due:
                if: state\flat = 0 || callee = 0 || Walk\state_node_root_to_int\kernel_cell(state callee) != 0
                    return: 0
                group :@KernelLmx Walk\method_group_to_ref_lmx\of(state callee)
                if: group = 0
                    return: 0
                if: holds(state group) != 0
                    return: 1
                above :@KernelLmx group\parent
                while: above != 0 && above\parent != 0
                    if: Walk\state_owner_to_int_doubtful\inside(state above state\group) = 0
                        cells :@@ (cast: (@@) above\storage)
                        at :size_t 0U
                        while: at < length(above)
                            label :@KernelLmx Names\arena_slot\lookup(state\arena cells + at)
                            if: label != 0 && Printer\arena_place\field(state\arena cells + at) = Printer\field\record
                                if: Walk\state_owner_to_int_doubtful\brought(state above label) != 0 && Walk\state_owner_to_int_hidden\taken(state above group label) != 0
                                    return: 1
                            at := at + 1U
                    above := above\parent
                return: 0
            # 1 where the group `callee` has a place of its own that a method of it takes when a stranger calls back: its own method links the place
            holds:
                if: state\flat = 0 || callee = 0 || callee\parent = 0
                    return: 0
                own_cells :@@ (cast: (@@) callee\storage)
                one :size_t 0U
                while: one < length(callee)
                    own_label :@KernelLmx Names\arena_slot\lookup(state\arena own_cells + one)
                    if: own_label != 0 && Printer\arena_place\field(state\arena own_cells + one) = Printer\field\record && Walk\state_owner_to_int_doubtful\brought(state callee own_label) != 0
                        return: 1
                    one := one + 1U
                return: 0
        ---
        state_group_text_to_int_linked:
            state :@WalkState
            group :@KernelLmx
            text :@LowerText
            return: int
            # the head of a method of the group: a record of each place of it that a method called back takes. 0 written, 1 refused, 2 where memory is short
            own:
                if: Walk\state_callee_to_int_entered\holds(state group) = 0
                    return: 0
                found :@KernelLmx Walk\state_text_text_text_to_ref_lmx\library(state "Thread" "current_to_ref_ThreadFields" "found")
                linking :@KernelLmx Walk\state_text_text_text_to_ref_lmx\library(state "Thread" "owner_index_made_record_to_ref" "linked")
                if: found = 0 || linking = 0
                    return: Walk\state_form_to_int\note(state "the record of an owner without the kernel's Thread" 0)
                kept_callee :@KernelLmx state\callee
                kept_at :size_t state\want_at
                state\callee := found
                if: LowerOut\text_word_to_int\add(text "    lm_owns :@ThreadFields ") != 0 || Walk\state_slot_text_to_int\named_path(state 0 text) != 0 || LowerOut\text_word_to_int\add(text "()\n") != 0
                    return: 2
                index :size_t 0U
                while: index < (cast: (size_t) -1)
                    state\want_name := 0
                    state\want_on := 1
                    state\want_at := index
                    total :size_t 0U
                    Walk\state_container_cell_size_to_int\before(state group 0 @total)
                    state\want_on := 0
                    name :@KernelLmx state\want_name
                    if: name = 0
                        break
                    held :int Walk\state_slot_to_int_array\held(state state\want_cell)
                    if: Walk\state_owner_to_int_doubtful\brought(state group name) != 0
                        if: LowerOut\text_word_to_int\add(text "    lm_q") != 0 || LowerOut\text_number_to_int\write(text index) != 0 || LowerOut\text_word_to_int\add(text " :c.OwnerPlace\n    ") != 0
                            return: 2
                        state\callee := linking
                        if: Walk\state_slot_text_to_int\named_path(state 0 text) != 0 || LowerOut\text_word_to_int\add(text "(lm_owns, (cast: (@) ") != 0
                            return: 2
                        noded :int Walk\state_owner_text_to_int\graph_node(state group text)
                        if: noded != 0
                            return: noded
                        if: LowerOut\text_word_to_int\add(text "), ") != 0 || LowerOut\text_number_to_int\write(text index) != 0 || LowerOut\text_word_to_int\add(text "U, (cast: (@) ") != 0
                            return: 2
                        if: held = 0 && LowerOut\text_char_to_int\put(text '@') != 0
                            return: 2
                        if: LowerOut\text_name_to_int\add(text name) != 0 || LowerOut\text_word_to_int\add(text "), @lm_q") != 0 || LowerOut\text_number_to_int\write(text index) != 0 || LowerOut\text_word_to_int\add(text ")\n") != 0
                            return: 2
                    index := index + 1U
                state\callee := kept_callee
                state\want_at := kept_at
                state\want_name := 0
                return: 0
        ---
        state_entry_text_to_int:
"""),
(r"""                outcome :int Walk\state_slot_text_to_int\hidden(state 0 call)
                state\want_at := 0U
""",r"""                state\record_making := 1
                state\record_lines := 0
                outcome :int Walk\state_slot_text_to_int\hidden(state 0 call)
                state\want_at := 0U
                state\record_making := 0
"""),
(r"""                if: state\guarded_count = 0U
                    LowerOut\text_bytes_count_to_int\add(made call\bytes call\used)
""",r"""                if: state\record_lines = 0 && Walk\state_callee_to_int_entered\holds(state group) != 0
                    state\record_lines := LowerOut\to_ref_text\new()
                    if: state\record_lines = 0
                        return: 2
                if: state\guarded_count = 0U && state\record_lines = 0
                    LowerOut\text_bytes_count_to_int\add(made call\bytes call\used)
"""),
(r"""                                copied :int Walk\state_owner_slot_name_text_to_int\copied(state above its_cell its_name text)
                                if: copied != 0
                                    return: copied
""",r"""                                array_from :size_t text\used
                                copied :int Walk\state_owner_slot_name_text_to_int\copied(state above its_cell its_name text)
                                if: copied != 0
                                    return: copied
                                if: state\record_making != 0 && Walk\state_owner_to_int_doubtful\brought(state above its_name) != 0
                                    array_type :@LowerText LowerOut\to_ref_text\new()
                                    if: array_type = 0 || LowerOut\text_word_to_int\add(array_type "KernelLmx") != 0
                                        return: 2
                                    state\heads_serial := state\heads_serial + 1U
                                    array_line :int Walk\state_owner_index_serial_text_to_int\recorded(state above index state\heads_serial array_type array_from text)
                                    LowerOut\text_to_int\release(array_type)
                                    if: array_line != 0
                                        return: array_line
"""),
(r"""                    state\callee := 0
                    skip :size_t 4U
""",r"""                    state\callee := 0
                    if: state\record_lines != 0
                        state\callee := Walk\state_text_text_text_to_ref_lmx\library(state "Thread" "owners_to_ref" "top")
                        if: state\callee = 0
                            return: Walk\state_form_to_int\note(state "the record of an owner without the kernel's Thread" 0)
                        if: LowerOut\text_word_to_int\add(made "    lm_top :@ ") != 0 || Walk\state_slot_text_to_int\named_path(state 0 made) != 0 || LowerOut\text_word_to_int\add(made "(lm_held)\n") != 0
                            return: 2
                        state\callee := 0
                        if: LowerOut\text_bytes_count_to_int\add(made state\record_lines\bytes state\record_lines\used) != 0
                            return: 2
                    skip :size_t 4U
"""),
(r"""                    if: Walk\state_slot_text_to_int\named_path(state 0 made) != 0 || LowerOut\text_word_to_int\add(made "(lm_held, lm_before)\n") != 0
                        return: 2
                    state\callee := 0
                    if: answer_end > answered""",r"""                    if: Walk\state_slot_text_to_int\named_path(state 0 made) != 0 || LowerOut\text_word_to_int\add(made "(lm_held, lm_before)\n") != 0
                        return: 2
                    state\callee := 0
                    if: state\record_lines != 0
                        state\callee := Walk\state_text_text_text_to_ref_lmx\library(state "Thread" "owners_to_int" "back")
                        if: state\callee = 0 || LowerOut\text_word_to_int\add(made "    ") != 0 || Walk\state_slot_text_to_int\named_path(state 0 made) != 0 || LowerOut\text_word_to_int\add(made "(lm_held, lm_top)\n") != 0
                            return: 2
                        state\callee := 0
                        LowerOut\text_to_int\release(state\record_lines)
                        state\record_lines := 0
                    if: answer_end > answered"""),
(r"""                pathed :int named_path()
                state\guard_callee := 0
""",r"""                pathed :int 0
                if: Walk\state_callee_to_int_entered\due(state state\callee) != 0
                    if: Walk\state_entry_to_int\keep(state state\callee) != 0 || Walk\state_to_int\reached(state) != 0
                        return: 2
                    pathed := Walk\state_entry_text_to_int\name(state state\callee text)
                else:
                    pathed := named_path()
                state\guard_callee := 0
"""),
(r"""                        if: Walk\state_owner_to_int_hidden\taken(state owner_above Walk\method_group_to_ref_lmx\of(state named_method) state\want_name) != 0
                            hidden_places := 1
                            hidden_name := state\want_name
""",r"""                        if: Walk\state_owner_to_int_hidden\taken(state owner_above Walk\method_group_to_ref_lmx\of(state named_method) state\want_name) != 0
                            hidden_places := 1
                            # a method that holds the place for another alone needs none of its own: its entry makes it
                            if: Walk\state_owner_to_int\needed(state owner_above Walk\method_group_to_ref_lmx\of(state named_method) state\want_name) != 0
                                hidden_name := state\want_name
                            if: owner_above = state\code_root
                                hidden_root := 1
"""),
(r"""                general :int Walk\state_entry_to_int\shaped(state named_method)
                if: contextual != 0
                    hidden_places := 1
                    general := 0
""",r"""                general :int Walk\state_entry_to_int\shaped(state named_method)
                if: contextual != 0
                    hidden_places := 1
                    general := 0
                # the entry of any signature finds the active places of an owner in its record, or makes them; a place of the root is in no record
                if: contextual = 0 && hidden_places != 0 && hidden_root = 0
                    general := 1
"""),
(r"""                hidden_places :int 0
""",r"""                hidden_places :int 0
                hidden_root :int 0
"""),
(r"""                    while: hidden_places = 0
""",r"""                    while: hidden_name = 0 || (owner_above = state\code_root && hidden_root = 0)
""")])
edit('interpreter.lm2',[(r"""                                if: its_kind >= 0
                                    failed := Interpreter\head_label_slot_open_kind_to_int\listed(head label cells + at 0 its_kind)
""",r"""                                if: its_kind >= 0
                                    failed := Interpreter\head_label_slot_open_kind_to_int\listed(head label cells + at 0 its_kind)
                            # a place that this method does not take, and that a method of the owner takes when a stranger calls it back: this activation makes it, holds it and hands it on
                            if: known = 0 && Walk\state_owner_to_int\needed(walking here group label) = 0 && Walk\state_owner_to_int_doubtful\brought(walking here label) != 0
                                failed := Interpreter\head_label_slot_open_kind_to_int\listed(head label cells + at 0 5)
"""),
(r"""                        if: Interpreter\state_type_to_ref_lmx\element(state aside_type) = 0
                            state\frame\aside := state\frame\aside + 1
                            aside_shared :int Interpreter\state_slot_label_to_int\shared(state aside_slot label aside_label)
                            if: aside_shared < 0
                                return: Interpreter\flows\memory
                            if: aside_shared = 0
                                aside_own :@byte Records\arena_description_source\write(arena aside_type (cast: (@) aside_held))
                                if: aside_own = 0
                                    return: Interpreter\flows\memory
                                aside_made :int Interpreter\state_slot_name_record_to_int\declare(state aside_slot aside_label aside_own)
                                if: aside_made != Interpreter\flows\next
                                    return: aside_made
""",r"""                        state\frame\aside := state\frame\aside + 1
                        aside_shared :int Interpreter\state_slot_label_to_int\shared(state aside_slot label aside_label)
                        if: aside_shared < 0
                            return: Interpreter\flows\memory
                        if: aside_shared = 0
                            if: Interpreter\state_slot_to_int_owner\compiled(state aside_slot) != 0
                                return: Interpreter\state_rule_to_int\refuse(state "the place of an owner that runs as compiled code is not reached by the interpreter yet")
                            aside_own :@byte 0
                            if: Interpreter\state_type_to_ref_lmx\element(state aside_type) = 0
                                aside_own := Records\arena_description_source\write(arena aside_type (cast: (@) aside_held))
                            else:
                                aside_array :@KernelLmx (cast: (@KernelLmx) aside_held)
                                aside_own := (cast: (@byte) Arrays\arena_description_parent_count_source\create(arena aside_type 0 length(aside_array) aside_array\storage))
                            if: aside_own = 0
                                return: Interpreter\flows\memory
                            aside_made :int Interpreter\state_slot_name_record_to_int\declare(state aside_slot aside_label aside_own)
                            if: aside_made != Interpreter\flows\next
                                return: aside_made
"""),
(r"""                    guarding := (turn\catching)@
""",r"""                    guarding := (turn\catching)@
                    owning := (turn\owners)@
"""),
(r"""                guarding :@ 0
""",r"""                guarding :@ 0
                owning :@ 0
"""),
(r"""                    (turn\catching)@ := guarding
""",r"""                    (turn\catching)@ := guarding
                    (turn\owners)@ := owning
"""),
(r"""                            own :@byte 0
""",r"""                            if: Interpreter\state_slot_to_int_owner\compiled(state slot) != 0
                                return: Interpreter\state_rule_to_int\refuse(state "the place of an owner that runs as compiled code is not reached by the interpreter yet")
                            own :@byte 0
"""),
(r"""        state_slot_label_to_int:
""",r"""        state_slot_to_int_owner:
            state :@InterpreterState
            slot :@@
            return: int
            # 1 where the Structure that holds the declaration at slot is an owner active in compiled code: its places are variables of C, and a copy taken from the graph would be another value
            compiled:
                fields :@ThreadFields Thread\item_to_ref_ThreadFields\fields(Thread\ref_lmx\current())
                if: fields = 0
                    return: 0
                at :@OwnerPlace (cast: (@OwnerPlace) (fields\owners)@)
                while: at != 0
                    owner :@KernelLmx (cast: (@KernelLmx) at\owner)
                    cells :@@ (cast: (@@) owner\storage)
                    if: slot >= cells && slot < cells + length(owner)
                        return: 1
                    at := (cast: (@OwnerPlace) at\before)
                return: 0
        ---
        state_slot_label_to_int:
""")])
