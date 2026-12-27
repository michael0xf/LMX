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
""",r"""        # AN ACTIVE PLACE OF AN OWNER, a local of the entry that made the place (kernel/thread.lm2 owner_index_made_record_to_ref): the record linked before it, the path of the
        # owner as the program writes it, `A/B`, the number of the place in it, and the address of the place
        OwnerPlace:
            before :@, owner :@char, index :size_t, place :@
        # THE ANSWER OF ONE LOOKUP OF A NAME, a local of the method that asks (Walk state_into_to_int find; WALK-STATE-IN-THE-FRAME, D): the first declaration met at the nearest level that has one: its TYPE (0 where
"""),
(r"""            guard_callee :@KernelLmx, fault_guarded :int
""",r"""            guard_callee :@KernelLmx, fault_guarded :int
            # the records of the entry being written: their lines, and 1 while the hidden places of an entry are written
            record_lines :@LowerText, record_making :int
            # the methods that link places of their own, called directly: each has a function around it that unlinks them, written as a guard is; the one whose name is written next; 1 while such a function is
            # written; and 1 where an owner with a doubtful call was met, so that a guard gives the records back too
            owned :@@, owned_count :size_t, owned_room :size_t
            owned_callee :@KernelLmx, owned_making :int, owner_found :int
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
            # a body started with a graph of its own reads its places there (LMX_semantics 17.2): no record of the activation around it is seen by it; the top as it was is given back by owners_to_int back
            begun:
                before :@ top()
                if: fields != 0
                    (fields\owners)@ := 0
                return: before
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
            owner :@char
            index :size_t
            made :@
            # an OwnerPlace of the caller. Its TYPE is not named here: the native row of this method is in products that declare no such record
            record :@
            return: @
            # the active place `index` of the owner; where none is active, the one just made, whose record is linked. A chain is of one graph: what starts a body with another begins a new one, so the path tells the owner
            active:
                if: fields = 0
                    return: made
                at :@OwnerPlace (cast: (@OwnerPlace) (fields\owners)@)
                while: at != 0
                    if: at\index = index && c.strcmp(at\owner owner) = 0
                        return: at\place
                    at := (cast: (@OwnerPlace) at\before)
                return: linked()
            # the place of an activation that begins: a method of the owner itself, whose places are its own, links them at its head, and the entry it was called by unlinks them
            linked:
                if: fields = 0
                    return: made
                mine :@OwnerPlace (cast: (@OwnerPlace) record)
                mine\before := (fields\owners)@
                mine\owner := owner
                mine\index := index
                mine\place := made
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
edit('calls.lm2',[(r"""                return: body(arena parent(graph) result)
""",r"""                held :@ThreadFields Thread\current_to_ref_ThreadFields\found()
                owners :@ Thread\owners_to_ref\begun(held)
                answer :int body(arena parent(graph) result)
                Thread\owners_to_int\back(held owners)
                return: answer
"""),
(r"""                entry(lexical)
                return: 0
""",r"""                held :@ThreadFields Thread\current_to_ref_ThreadFields\found()
                owners :@ Thread\owners_to_ref\begun(held)
                entry(lexical)
                Thread\owners_to_int\back(held owners)
                return: 0
""")])
edit('unit.lm2',[(r"""                # what is refused before the body stops it: the body's writing forgets the note of the form (every expression starts with none)
                outcome :int arrayed
""",r"""                # a method of an owner whose places a stranger may ask for links them first
                if: arrayed = 0 && prologued = 0 && state\group != 0 && state\method != 0 && Walk\method_group_to_ref_lmx\of(state state\method) = state\group
                    prologued := Walk\state_group_text_to_int_linked\own(state state\group body_text)
                # what is refused before the body stops it: the body's writing forgets the note of the form (every expression starts with none)
                outcome :int arrayed
"""),
(r"""                guard_at :size_t 0U
""",r"""                guard_at :size_t 0U
                owned_at :size_t 0U
"""),
(r"""                    if: done >= state\reach_count && entry_at >= state\entry_count && piece_at >= state\piece_count && guard_at >= state\guarded_count
""",r"""                    if: done >= state\reach_count && entry_at >= state\entry_count && piece_at >= state\piece_count && guard_at >= state\guarded_count && owned_at >= state\owned_count
"""),
(r"""                        if: entry_at >= state\entry_count && guard_at >= state\guarded_count
""",r"""                        if: entry_at >= state\entry_count && guard_at >= state\guarded_count && owned_at >= state\owned_count
"""),
(r"""                    # the guards of covered calls (Walk state_guard_text_to_int): the call of the method stands in its guard, so writing it may reach more
                    if: done >= state\reach_count && entry_at >= state\entry_count && guard_at < state\guarded_count
                        guarded_method :@KernelLmx (cast: (@KernelLmx) state\guarded[guard_at])
                        guard_at := guard_at + 1U
                        guard_sink :@LowerText LowerOut\to_ref_text\new()
                        if: guard_sink = 0
                            return: 1
                        guard_outcome :int Walk\state_guard_text_to_int\block(state guarded_method guard_sink)
                        if: guard_outcome != 0
                            if: guard_outcome = 2
                                return: 1
                            Unit\arena_refused_word_node_to_int\note(state\arena @(state\unwritten) "the guard of a call under `catch: interpreter` is not written" state\wanted)
                            return: 1
                        gnodes[groups] := (cast: (@) guarded_method)
                        gbound[groups] := (cast: (@) 0)
                        gsinks[groups] := (cast: (@) guard_sink)
                        entry_kind[groups] := 2
                        groups := groups + 1U
                        continue
""",r"""                    # the guards of covered calls (Walk state_guard_text_to_int): the call of the method stands in its guard, so writing it may reach more
                    if: done >= state\reach_count && entry_at >= state\entry_count && guard_at < state\guarded_count
                        guarded_method :@KernelLmx (cast: (@KernelLmx) state\guarded[guard_at])
                        guard_at := guard_at + 1U
                        guard_sink :@LowerText LowerOut\to_ref_text\new()
                        if: guard_sink = 0
                            return: 1
                        guard_outcome :int Walk\state_guard_text_to_int\block(state guarded_method guard_sink)
                        if: guard_outcome != 0
                            if: guard_outcome = 2
                                return: 1
                            Unit\arena_refused_word_node_to_int\note(state\arena @(state\unwritten) "the guard of a call under `catch: interpreter` is not written" state\wanted)
                            return: 1
                        gnodes[groups] := (cast: (@) guarded_method)
                        gbound[groups] := (cast: (@) 0)
                        gsinks[groups] := (cast: (@) guard_sink)
                        entry_kind[groups] := 2
                        groups := groups + 1U
                        continue
                    # the functions around the methods that link places of their own, written as guards are
                    if: done >= state\reach_count && entry_at >= state\entry_count && guard_at >= state\guarded_count && owned_at < state\owned_count
                        owned_method :@KernelLmx (cast: (@KernelLmx) state\owned[owned_at])
                        owned_at := owned_at + 1U
                        owned_sink :@LowerText LowerOut\to_ref_text\new()
                        if: owned_sink = 0
                            return: 1
                        state\owned_making := 1
                        owned_outcome :int Walk\state_guard_text_to_int\block(state owned_method owned_sink)
                        state\owned_making := 0
                        if: owned_outcome != 0
                            if: owned_outcome = 2
                                return: 1
                            Unit\arena_refused_word_node_to_int\note(state\arena @(state\unwritten) "the function around a method that links its places is not written" state\wanted)
                            return: 1
                        gnodes[groups] := (cast: (@) owned_method)
                        gbound[groups] := (cast: (@) 0)
                        gsinks[groups] := (cast: (@) owned_sink)
                        entry_kind[groups] := 2
                        groups := groups + 1U
                        continue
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
                if: kept_front != own
                    state\owner_found := 1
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
(r"""                if: at = 35U
                    return: "number\\power\\real_into"
""",r"""                if: at = 35U
                    return: "number\\power\\real_into"
                if: at = 36U
                    return: "Thread\\owners_to_ref"
                if: at = 37U
                    return: "Thread\\owners_to_int"
                if: at = 38U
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
(r"""                        if: Walk\state_owner_to_int\needed(state above Walk\method_group_to_ref_lmx\of(state called) state\want_name) = 0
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
                called :@KernelLmx state\callee
                above :@KernelLmx Walk\method_group_to_ref_lmx\of(state called)\parent
""",r"""                entered :int 0
                if: slot != 0
                    entered := Walk\state_callee_to_int_entered\due(state state\callee)
                if: caller = 0 && state\r0 != 0 && state\method = state\code_root
                    caller := state\code_root
                called :@KernelLmx state\callee
                above :@KernelLmx Walk\method_group_to_ref_lmx\of(state called)\parent
"""),
(r"""                taken :int Walk\state_holder_size_text_size_to_int\context_taken(state Walk\method_group_to_ref_lmx\of(state called) passed text 0U)
                if: taken != 0
                    return: taken
""",r"""                handed_from :size_t text\used
                taken :int Walk\state_holder_size_text_size_to_int\context_taken(state Walk\method_group_to_ref_lmx\of(state called) passed text 0U)
                if: taken != 0
                    return: taken
                if: entered != 0
                    if: text\used != handed_from || Walk\state_callee_to_int\guarded(state state\callee) != 0
                        state\wanted := Names\arena_address\lookup(arena (cast: (@) state\callee))
                        return: Walk\state_form_to_int\note(state "a method called back from outside its owner that takes a place by context: or stands under a `catch: interpreter`" 0)
                    if: Walk\state_holder_to_int_faults\declares(state state\callee) = 0
                        return: 0
                    return: Walk\state_slot_passed_text_to_int\fault(state slot passed text)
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
""",r"""        # THE WHOLE HEADER of the functions of a group, as the unit writes it (kernel/unit.lm2 state_holder_key_to_int data): the inputs, the places of the owners above, the places of the caller's context, the
        # places of a failure
        state_group_text_to_int_entire:
            state :@WalkState
            group :@KernelLmx
            text :@LowerText
            return: int
            # 0 written, 1 refused, 2 where memory is short
            written:
                outcome :int Walk\state_holder_text_to_int\own(state group text 8U)
                up :@KernelLmx group\parent
                while: outcome = 0 && up != 0 && ((up\parent != 0 && up != state\code_root) || (up = state\code_root && Walk\state_node_root_to_int\kernel_cell(state group) = 0 && Walk\state_root_place_to_size_t\next(state 0U) != (cast: (size_t) -1)))
                    if: up = state\code_root || Walk\state_node_to_int\os_level(state up) = 0
                        outcome := Walk\state_holder_up_text_to_int\hidden(state group up text 8U)
                    up := up\parent
                if: outcome = 0
                    outcome := Walk\state_holder_size_text_size_to_int\context_taken(state group 0U text 8U)
                if: outcome = 0 && Walk\state_holder_to_int_faults\any(state group) != 0
                    outcome := Walk\state_group_text_to_int_entire\failing(state group text)
                return: outcome
            failing:
                if: LowerOut\text_word_to_int\add(text "        lm_f :@size_t\n") != 0
                    return: 2
                return: Walk\state_group_text_to_int_values\formals(state group text)
        ---
        state_node_text_to_int_path:
            state :@WalkState
            node :@KernelLmx
            text :@LowerText
            return: int
            # the path of the node from the root, `A/B`: 0, or 2 where memory is short
            written:
                if: node = 0 || node\parent = 0
                    return: 0
                if: node\parent\parent != 0
                    if: Walk\state_node_text_to_int_path\written(state node\parent text) != 0 || LowerOut\text_char_to_int\put(text '/') != 0
                        return: 2
                name :@KernelLmx Names\arena_address\lookup(state\arena (cast: (@) node))
                if: name = 0
                    return: 0
                return: LowerOut\text_lmx_to_int\add(text name)
        ---
        state_owner_index_serial_text_to_int:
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
                state\callee := active
                answer :int Walk\state_slot_text_to_int\named_path(state 0 lines)
                state\callee := kept_current
                if: answer = 0 && (LowerOut\text_word_to_int\add(lines "(lm_held, \"") != 0 || Walk\state_node_text_to_int_path\written(state owner lines) != 0)
                    answer := 2
                if: answer != 0
                    return: answer
                if: LowerOut\text_word_to_int\add(lines "\", ") != 0 || LowerOut\text_number_to_int\write(lines index) != 0 || LowerOut\text_word_to_int\add(lines "U, (cast: (@) ") != 0 || LowerOut\text_bytes_count_to_int\add(lines text\bytes + from text\used - from) != 0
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
            # the method has such a function from now on: 0, or 1 where memory is short
            wrapped:
                each :size_t 0U
                while: each < state\owned_count
                    if: state\owned[each] = (cast: (@) callee)
                        return: 0
                    each := each + 1U
                if: state\owned_count >= state\owned_room
                    room :size_t state\owned_room * 2U + 16U
                    wide :@ Walk\address_size_to_ref\wider((cast: (@) state\owned) state\owned_count * sizeof(@) room * sizeof(@))
                    if: wide = 0
                        return: 1
                    state\owned := (cast: (@@) wide)
                    state\owned_room := room
                state\owned[state\owned_count] := (cast: (@) callee)
                state\owned_count := state\owned_count + 1U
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
                        if: Walk\state_slot_text_to_int\named_path(state 0 text) != 0 || LowerOut\text_word_to_int\add(text "(lm_owns, \"") != 0 || Walk\state_node_text_to_int_path\written(state group text) != 0
                            return: 2
                        if: LowerOut\text_word_to_int\add(text "\", ") != 0 || LowerOut\text_number_to_int\write(text index) != 0 || LowerOut\text_word_to_int\add(text "U, (cast: (@) ") != 0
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
                    if: state\guard_callee = 0 && state\callee != 0 && Walk\state_node_root_to_int\kernel_cell(state state\callee) = 0 && Walk\state_callee_to_int_entered\holds(state Walk\method_group_to_ref_lmx\of(state state\callee)) != 0
                        if: Walk\state_callee_to_int_entered\wrapped(state state\callee) != 0
                            return: 2
                        state\owned_callee := state\callee
                    pathed := named_path()
                    state\owned_callee := 0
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
"""),
(r"""                if: Walk\state_group_text_to_int\chain(state Walk\method_group_to_ref_lmx\of(state state\callee) scratch) != 0 || (state\guard_callee != 0 && state\callee = state\guard_callee && LowerOut\text_word_to_int\add(scratch "_lm_guard") != 0) || LowerOut\text_char_to_int\put(scratch '\\') != 0 || Walk\state_node_text_to_int\written(state state\callee scratch) != 0
""",r"""                if: Walk\state_group_text_to_int\chain(state Walk\method_group_to_ref_lmx\of(state state\callee) scratch) != 0 || (state\guard_callee != 0 && state\callee = state\guard_callee && LowerOut\text_word_to_int\add(scratch "_lm_guard") != 0) || (state\owned_callee != 0 && state\callee = state\owned_callee && LowerOut\text_word_to_int\add(scratch "_lm_owned") != 0) || LowerOut\text_char_to_int\put(scratch '\\') != 0 || Walk\state_node_text_to_int\written(state state\callee scratch) != 0
"""),
(r"""        state_guard_text_to_int:
            state :@WalkState
            method :@KernelLmx
            text :@LowerText
            return: int
            block:
                arena :@KernelArena state\arena
                group :@KernelLmx Walk\method_group_to_ref_lmx\of(state method)
                state\group := 0
                module :@KernelLmx group
                while: module != 0 && module\parent != 0 && Walk\arena_rooted_to_int\module_level(arena module) = 0
                    module := module\parent
                if: module = 0 || Walk\state_module_text_to_int\printed(state module text) != 0 || LowerOut\text_word_to_int\add(text ":\n") != 0
                    return: 2
                LowerOut\text_count_to_int\spaces(text 4U)
                if: Walk\state_group_text_to_int\chain(state group text) != 0 || LowerOut\text_word_to_int\add(text "_lm_guard:\n") != 0
                    return: 2
                # where the method takes the graph, so does its guard, and hands it on: the unit fills this mark (kernel/unit.lm2)
                if: state\holes != 0 && LowerOut\text_word_to_int\add(text "\001H\001") != 0
                    return: 2
                header_from :size_t text\used
                headed :int Walk\state_holder_text_to_int\own(state group text 8U)
                if: headed != 0
                    return: headed
                header_to :size_t text\used
                made :@LowerText LowerOut\to_ref_text\new()
                call :@LowerText LowerOut\to_ref_text\new()
                result :@LowerText LowerOut\to_ref_text\new()
                if: made = 0 || call = 0 || result = 0
                    return: 2
                state\method := method
                state\list := method
                state\guard_callee := 0
                named :@LowerText LowerOut\to_ref_text\new()
                if: named = 0
                    return: 2
                kept_starting :int state\starting
                state\starting := 1
                state\callee := method
                if: Walk\state_slot_text_to_int\named_path(state 0 named) != 0
                    return: 2
                state\callee := 0
                state\starting := kept_starting
                # the mark of the graph pointer after the name holds the way from the writing method to the callee's graph: the guard has that graph itself
                from_mark :size_t 0U
                while: from_mark < named\used && named\bytes[from_mark] != '\002'
                    from_mark := from_mark + 1U
                till_mark :size_t from_mark
                while: till_mark < named\used && named\bytes[till_mark] != '\001'
                    till_mark := till_mark + 1U
                if: till_mark < named\used
                    if: LowerOut\text_bytes_count_to_int\add(call named\bytes from_mark + 1U) != 0 || LowerOut\text_word_to_int\add(call "lm0_graph") != 0 || LowerOut\text_bytes_count_to_int\add(call named\bytes + till_mark named\used - till_mark) != 0
                        return: 2
                else:
                    if: LowerOut\text_bytes_count_to_int\add(call named\bytes named\used) != 0
                        return: 2
                LowerOut\text_to_int\release(named)
                if: LowerOut\text_char_to_int\put(call '(') != 0
                    return: 2
                # the names of the header's lines are the actuals, its `return:` line the TYPE of the answer
                at :size_t header_from
                given :size_t 0U
                while: at < header_to
                    stop :size_t at
                    while: stop < header_to && text\bytes[stop] != '\n'
                        stop := stop + 1U
                    from :size_t at
                    while: from < stop && text\bytes[from] = ' '
                        from := from + 1U
                    if: stop > from + 8U && Memory\left_right_count\compare(text\bytes + from "return: " 8U) = 0
                        if: LowerOut\text_bytes_count_to_int\add(result text\bytes + from + 8U stop - from - 8U) != 0
                            return: 2
                    else:
                        end :size_t from
                        while: end < stop && text\bytes[end] != ' '
                            end := end + 1U
                        if: end > from
                            if: given != 0U && LowerOut\text_word_to_int\add(call ", ") != 0
                                return: 2
                            if: LowerOut\text_bytes_count_to_int\add(call text\bytes + from end - from) != 0
                                return: 2
                            given := given + 1U
                    at := stop + 1U
                if: LowerOut\text_char_to_int\put(call ')') != 0
                    return: 2
                # the record of the Thread, which the call site found, comes as the last input, before the `return:` line
                answered_at :size_t header_to
                seek :size_t header_from
                while: seek + 16U <= header_to
                    if: (seek = header_from || text\bytes[seek - 1U] = '\n') && Memory\left_right_count\compare(text\bytes + seek "        return: " 16U) = 0
                        answered_at := seek
                    seek := seek + 1U
                tail_line :@LowerText LowerOut\to_ref_text\new()
                if: tail_line = 0 || LowerOut\text_bytes_count_to_int\add(tail_line text\bytes + answered_at text\used - answered_at) != 0
                    return: 2
                text\used := answered_at
                if: LowerOut\text_word_to_int\add(text "        lm_held :@ThreadFields\n") != 0 || LowerOut\text_bytes_count_to_int\add(text tail_line\bytes tail_line\used) != 0
                    return: 2
                LowerOut\text_to_int\release(tail_line)
                linked :@KernelLmx Walk\state_text_text_text_to_ref_lmx\library(state "Thread" "catching_to_ref" "linked")
                passed :@KernelLmx Walk\state_text_text_text_to_ref_lmx\library(state "Thread" "catching_to_int" "passed")
                caught :@KernelLmx Walk\state_text_text_text_to_ref_lmx\library(state "Thread" "catching_to_int" "caught")
                if: linked = 0 || passed = 0 || caught = 0
                    return: Walk\state_form_to_int\note(state "catch: the tree has no Thread\\catching_to_int" 0)
                Walk\state_node_text_to_int\written(state method made)
                if: LowerOut\text_word_to_int\add(made ":\n    lm_point :c.jmp_buf\n    lm_before :@ ") != 0
                    return: 2
                state\callee := linked
                if: Walk\state_slot_text_to_int\named_path(state 0 made) != 0 || LowerOut\text_word_to_int\add(made "(lm_held, (cast: (@) @lm_point))\n    if: c.setjmp((cast: (@) @lm_point)) = 0\n        ") != 0
                    return: 2
                if: result\used != 0U && (LowerOut\text_word_to_int\add(made "lm_answer :") != 0 || LowerOut\text_bytes_count_to_int\add(made result\bytes result\used) != 0 || LowerOut\text_char_to_int\put(made ' ') != 0)
                    return: 2
                if: LowerOut\text_bytes_count_to_int\add(made call\bytes call\used) != 0 || LowerOut\text_word_to_int\add(made "\n        ") != 0
                    return: 2
                state\callee := passed
                if: Walk\state_slot_text_to_int\named_path(state 0 made) != 0 || LowerOut\text_word_to_int\add(made "(lm_held, lm_before)\n        return") != 0
                    return: 2
                if: result\used != 0U && LowerOut\text_word_to_int\add(made ": lm_answer") != 0
                    return: 2
                if: LowerOut\text_word_to_int\add(made "\n    ") != 0
                    return: 2
                state\callee := caught
                if: Walk\state_slot_text_to_int\named_path(state 0 made) != 0 || LowerOut\text_word_to_int\add(made "(lm_held, lm_before)\n    ") != 0
                    return: 2
                state\callee := 0
                if: result\used != 0U
                    if: LowerOut\text_word_to_int\add(made "lm_zero :") != 0 || LowerOut\text_bytes_count_to_int\add(made result\bytes result\used) != 0 || LowerOut\text_word_to_int\add(made "\n    c.memset((cast: (@) @lm_zero) 0 sizeof(lm_zero))\n    return: lm_zero\n") != 0
                        return: 2
                else:
                    if: LowerOut\text_word_to_int\add(made "return\n") != 0
                        return: 2
                UnitText\unit_text_to_int\lines(text made\bytes made\used 8U)
                LowerOut\text_to_int\release(made)
                LowerOut\text_to_int\release(call)
                LowerOut\text_to_int\release(result)
                return: 0
""",r"""        state_guard_text_to_int:
            state :@WalkState
            method :@KernelLmx
            text :@LowerText
            return: int
            block:
                arena :@KernelArena state\arena
                group :@KernelLmx Walk\method_group_to_ref_lmx\of(state method)
                state\group := 0
                module :@KernelLmx group
                while: module != 0 && module\parent != 0 && Walk\arena_rooted_to_int\module_level(arena module) = 0
                    module := module\parent
                if: module = 0 || Walk\state_module_text_to_int\printed(state module text) != 0 || LowerOut\text_word_to_int\add(text ":\n") != 0
                    return: 2
                LowerOut\text_count_to_int\spaces(text 4U)
                ending :@char "_lm_guard:\n"
                if: state\owned_making != 0
                    ending := "_lm_owned:\n"
                if: Walk\state_group_text_to_int\chain(state group text) != 0 || LowerOut\text_word_to_int\add(text ending) != 0
                    return: 2
                # where the method takes the graph, so does its guard, and hands it on: the unit fills this mark (kernel/unit.lm2)
                if: state\holes != 0 && LowerOut\text_word_to_int\add(text "\001H\001") != 0
                    return: 2
                header_from :size_t text\used
                headed :int Walk\state_group_text_to_int_entire\written(state group text)
                if: headed != 0
                    return: headed
                header_to :size_t text\used
                made :@LowerText LowerOut\to_ref_text\new()
                call :@LowerText LowerOut\to_ref_text\new()
                result :@LowerText LowerOut\to_ref_text\new()
                if: made = 0 || call = 0 || result = 0
                    return: 2
                state\method := method
                state\list := method
                state\guard_callee := 0
                state\owned_callee := 0
                named :@LowerText LowerOut\to_ref_text\new()
                if: named = 0
                    return: 2
                kept_starting :int state\starting
                state\starting := 1
                state\callee := method
                if: Walk\state_slot_text_to_int\named_path(state 0 named) != 0
                    return: 2
                state\callee := 0
                state\starting := kept_starting
                # the mark of the graph pointer after the name holds the way from the writing method to the callee's graph: the guard has that graph itself
                from_mark :size_t 0U
                while: from_mark < named\used && named\bytes[from_mark] != '\002'
                    from_mark := from_mark + 1U
                till_mark :size_t from_mark
                while: till_mark < named\used && named\bytes[till_mark] != '\001'
                    till_mark := till_mark + 1U
                if: till_mark < named\used
                    if: LowerOut\text_bytes_count_to_int\add(call named\bytes from_mark + 1U) != 0 || LowerOut\text_word_to_int\add(call "lm0_graph") != 0 || LowerOut\text_bytes_count_to_int\add(call named\bytes + till_mark named\used - till_mark) != 0
                        return: 2
                else:
                    if: LowerOut\text_bytes_count_to_int\add(call named\bytes named\used) != 0
                        return: 2
                LowerOut\text_to_int\release(named)
                if: LowerOut\text_char_to_int\put(call '(') != 0
                    return: 2
                # the names of the header's lines are the actuals, its `return:` line the TYPE of the answer
                at :size_t header_from
                given :size_t 0U
                while: at < header_to
                    stop :size_t at
                    while: stop < header_to && text\bytes[stop] != '\n'
                        stop := stop + 1U
                    from :size_t at
                    while: from < stop && text\bytes[from] = ' '
                        from := from + 1U
                    if: stop > from + 8U && Memory\left_right_count\compare(text\bytes + from "return: " 8U) = 0
                        if: LowerOut\text_bytes_count_to_int\add(result text\bytes + from + 8U stop - from - 8U) != 0
                            return: 2
                    else:
                        end :size_t from
                        while: end < stop && text\bytes[end] != ' '
                            end := end + 1U
                        if: end > from
                            if: given != 0U && LowerOut\text_word_to_int\add(call ", ") != 0
                                return: 2
                            if: LowerOut\text_bytes_count_to_int\add(call text\bytes + from end - from) != 0
                                return: 2
                            given := given + 1U
                    at := stop + 1U
                if: LowerOut\text_char_to_int\put(call ')') != 0
                    return: 2
                # the record of the Thread, which the call site found, comes as the last input, before the `return:` line
                answered_at :size_t header_to
                seek :size_t header_from
                while: seek + 16U <= header_to
                    if: (seek = header_from || text\bytes[seek - 1U] = '\n') && Memory\left_right_count\compare(text\bytes + seek "        return: " 16U) = 0
                        answered_at := seek
                    seek := seek + 1U
                # behind the places of owners, of a context and of a failure, as the call gives it
                answered_at := text\used
                tail_line :@LowerText LowerOut\to_ref_text\new()
                if: tail_line = 0 || LowerOut\text_bytes_count_to_int\add(tail_line text\bytes + answered_at text\used - answered_at) != 0
                    return: 2
                text\used := answered_at
                if: (state\owned_making = 0 && LowerOut\text_word_to_int\add(text "        lm_held :@ThreadFields\n") != 0) || LowerOut\text_bytes_count_to_int\add(text tail_line\bytes tail_line\used) != 0
                    return: 2
                LowerOut\text_to_int\release(tail_line)
                linked :@KernelLmx Walk\state_text_text_text_to_ref_lmx\library(state "Thread" "catching_to_ref" "linked")
                passed :@KernelLmx Walk\state_text_text_text_to_ref_lmx\library(state "Thread" "catching_to_int" "passed")
                caught :@KernelLmx Walk\state_text_text_text_to_ref_lmx\library(state "Thread" "catching_to_int" "caught")
                if: linked = 0 || passed = 0 || caught = 0
                    return: Walk\state_form_to_int\note(state "catch: the tree has no Thread\\catching_to_int" 0)
                Walk\state_node_text_to_int\written(state method made)
                # the records of the owners as they were are given back: after a method that links places of its own, and after a leap over those below
                topped :@KernelLmx Walk\state_text_text_text_to_ref_lmx\library(state "Thread" "owners_to_ref" "top")
                backed :@KernelLmx Walk\state_text_text_text_to_ref_lmx\library(state "Thread" "owners_to_int" "back")
                found :@KernelLmx Walk\state_text_text_text_to_ref_lmx\library(state "Thread" "current_to_ref_ThreadFields" "found")
                if: topped = 0 || backed = 0 || found = 0
                    return: Walk\state_form_to_int\note(state "the record of an owner without the kernel's Thread" 0)
                if: LowerOut\text_word_to_int\add(made ":\n") != 0
                    return: 2
                if: state\owned_making != 0
                    state\callee := found
                    if: LowerOut\text_word_to_int\add(made "    lm_held :@ThreadFields ") != 0 || Walk\state_slot_text_to_int\named_path(state 0 made) != 0 || LowerOut\text_word_to_int\add(made "()\n") != 0
                        return: 2
                if: state\owned_making != 0 || state\owner_found != 0
                    state\callee := topped
                    if: LowerOut\text_word_to_int\add(made "    lm_top :@ ") != 0 || Walk\state_slot_text_to_int\named_path(state 0 made) != 0 || LowerOut\text_word_to_int\add(made "(lm_held)\n") != 0
                        return: 2
                if: state\owned_making != 0
                    if: LowerOut\text_word_to_int\add(made "    ") != 0
                        return: 2
                    if: result\used != 0U && (LowerOut\text_word_to_int\add(made "lm_answer :") != 0 || LowerOut\text_bytes_count_to_int\add(made result\bytes result\used) != 0 || LowerOut\text_char_to_int\put(made ' ') != 0)
                        return: 2
                    state\callee := backed
                    if: LowerOut\text_bytes_count_to_int\add(made call\bytes call\used) != 0 || LowerOut\text_word_to_int\add(made "\n    ") != 0 || Walk\state_slot_text_to_int\named_path(state 0 made) != 0 || LowerOut\text_word_to_int\add(made "(lm_held, lm_top)\n    return") != 0
                        return: 2
                    state\callee := 0
                    if: result\used != 0U && LowerOut\text_word_to_int\add(made ": lm_answer") != 0
                        return: 2
                    if: LowerOut\text_char_to_int\put(made '\n') != 0
                        return: 2
                    UnitText\unit_text_to_int\lines(text made\bytes made\used 8U)
                    LowerOut\text_to_int\release(made)
                    LowerOut\text_to_int\release(call)
                    LowerOut\text_to_int\release(result)
                    return: 0
                if: LowerOut\text_word_to_int\add(made "    lm_point :c.jmp_buf\n    lm_before :@ ") != 0
                    return: 2
                state\callee := linked
                if: Walk\state_slot_text_to_int\named_path(state 0 made) != 0 || LowerOut\text_word_to_int\add(made "(lm_held, (cast: (@) @lm_point))\n    if: c.setjmp((cast: (@) @lm_point)) = 0\n        ") != 0
                    return: 2
                if: result\used != 0U && (LowerOut\text_word_to_int\add(made "lm_answer :") != 0 || LowerOut\text_bytes_count_to_int\add(made result\bytes result\used) != 0 || LowerOut\text_char_to_int\put(made ' ') != 0)
                    return: 2
                if: LowerOut\text_bytes_count_to_int\add(made call\bytes call\used) != 0 || LowerOut\text_word_to_int\add(made "\n        ") != 0
                    return: 2
                state\callee := passed
                if: Walk\state_slot_text_to_int\named_path(state 0 made) != 0 || LowerOut\text_word_to_int\add(made "(lm_held, lm_before)\n        ") != 0
                    return: 2
                if: state\owner_found != 0
                    state\callee := backed
                    if: Walk\state_slot_text_to_int\named_path(state 0 made) != 0 || LowerOut\text_word_to_int\add(made "(lm_held, lm_top)\n        ") != 0
                        return: 2
                if: LowerOut\text_word_to_int\add(made "return") != 0
                    return: 2
                if: result\used != 0U && LowerOut\text_word_to_int\add(made ": lm_answer") != 0
                    return: 2
                if: LowerOut\text_word_to_int\add(made "\n    ") != 0
                    return: 2
                state\callee := caught
                if: Walk\state_slot_text_to_int\named_path(state 0 made) != 0 || LowerOut\text_word_to_int\add(made "(lm_held, lm_before)\n    ") != 0
                    return: 2
                if: state\owner_found != 0
                    state\callee := backed
                    if: Walk\state_slot_text_to_int\named_path(state 0 made) != 0 || LowerOut\text_word_to_int\add(made "(lm_held, lm_top)\n    ") != 0
                        return: 2
                state\callee := 0
                if: result\used != 0U
                    if: LowerOut\text_word_to_int\add(made "lm_zero :") != 0 || LowerOut\text_bytes_count_to_int\add(made result\bytes result\used) != 0 || LowerOut\text_word_to_int\add(made "\n    c.memset((cast: (@) @lm_zero) 0 sizeof(lm_zero))\n    return: lm_zero\n") != 0
                        return: 2
                else:
                    if: LowerOut\text_word_to_int\add(made "return\n") != 0
                        return: 2
                UnitText\unit_text_to_int\lines(text made\bytes made\used 8U)
                LowerOut\text_to_int\release(made)
                LowerOut\text_to_int\release(call)
                LowerOut\text_to_int\release(result)
                return: 0
"""),
(r"""                if: slot = 0
                    return: Walk\state_form_to_int\note(state "throws entry (a method that declares failures as an entry of the unit)" 0)
""",r"""                # the entry of a method that can fail hands on the places that its caller gave
                if: slot = 0 && state\record_making != 0
                    if: LowerOut\text_word_to_int\add(text "lm_f") != 0
                        return: 2
                    handed :c.FailureValues sys.c\zero(c.FailureValues)
                    gathered :int Walk\state_group_values_to_int\gathered(state Walk\method_group_to_ref_lmx\of(state callee) @handed)
                    one :size_t 0U
                    while: gathered = 0 && one < handed\count
                        if: LowerOut\text_word_to_int\add(text ", lm_f_") != 0 || LowerOut\text_number_to_int\write(text one + 1U) != 0
                            gathered := 2
                        one := one + 1U
                    Walk\state_values_to_int\release(state @handed)
                    return: gathered
                if: slot = 0
                    return: Walk\state_form_to_int\note(state "throws entry (a method that declares failures as an entry of the unit)" 0)
"""),
(r"""                headed :int Walk\state_holder_text_to_int\own(state group text 8U)
                if: headed != 0
                    return: headed
                call :@LowerText LowerOut\to_ref_text\new()
                made :@LowerText LowerOut\to_ref_text\new()
                if: call = 0 || made = 0
                    return: 2
                returns :int""",r"""                headed :int Walk\state_holder_text_to_int\own(state group text 8U)
                if: headed != 0
                    return: headed
                # a method that can fail is called through its entry by a call and never by an address (the reference refuses): the places of the failure come last
                if: Walk\state_holder_to_int_faults\declares(state method) != 0
                    headed := Walk\state_group_text_to_int_entire\failing(state group text)
                    if: headed != 0
                        return: headed
                call :@LowerText LowerOut\to_ref_text\new()
                made :@LowerText LowerOut\to_ref_text\new()
                if: call = 0 || made = 0
                    return: 2
                returns :int"""),
(r"""                if: general != 0 && Walk\state_entry_to_int\keep(state named_method) != 0
""",r"""                if: general != 0 && Walk\state_holder_to_int_faults\declares(state named_method) != 0
                    outcome := Walk\state_form_to_int\note(state "throws entry (a method that declares failures as an entry of the unit)" 0)
                    general := 0
                    refused_here := 1
                if: general != 0 && Walk\state_entry_to_int\keep(state named_method) != 0
"""),
(r"""        ---
        # THE NAMES A BODY HOLDS ITSELF: a declaration or a record, a loop head in parentheses, the names of a block headed by a TYPE (`int: a b`, `int: a := 3`), under `@` or `const`
        state_slot_name_to_int_declaring:
""",r"""            # 1 where a word of the methods of the group itself ends at the place, 0 where what they call alone needs it; asked after needed, 1 where the table does not tell
            named:
                at :size_t 0U
                while: at < state\need_count
                    entry :@NeedTable (state\needs + at)
                    at := at + 1U
                    if: (cast: (@byte) entry\owner) != (cast: (@byte) owner) || entry\overflow != 0
                        continue
                    place_at :size_t 0U
                    while: place_at < entry\place_count && (cast: (@byte) entry\places[place_at]) != (cast: (@byte) place)
                        place_at := place_at + 1U
                    node_at :size_t 0U
                    while: node_at < entry\node_count && (cast: (@byte) entry\nodes[node_at]) != (cast: (@byte) group)
                        node_at := node_at + 1U
                    if: place_at < entry\place_count && node_at < entry\node_count
                        return: (cast: (int) (((entry\masks[node_at * entry\words + place_at / 64U]) >> (place_at % 64U)) & (cast: (ulonglong) 1)))
                return: 1
        ---
        # THE NAMES A BODY HOLDS ITSELF: a declaration or a record, a loop head in parentheses, the names of a block headed by a TYPE (`int: a b`, `int: a := 3`), under `@` or `const`
        state_slot_name_to_int_declaring:
""")])
edit('interpreter.lm2',[(r"""                                if: its_kind >= 0
                                    failed := Interpreter\head_label_slot_open_kind_to_int\listed(head label cells + at 0 its_kind)
""",r"""                                # a local of this method bears the name, and what it calls takes the owner's place: the two stand apart
                                if: its_kind = 0 && Walk\state_owner_to_int\named(walking here group label) = 0 && Walk\state_list_name_to_int\named(walking method label) != 0
                                    its_kind := 5
                                if: its_kind >= 0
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
                if: at = 0
                    return: 0
                owner :@KernelLmx state\frame\group
                while: owner != 0 && (slot < (cast: (@@) owner\storage) || slot >= (cast: (@@) owner\storage) + length(owner))
                    owner := owner\parent
                walking :@WalkState Interpreter\state_to_ref_WalkState\asked(state)
                path :@LowerText LowerOut\to_ref_text\new()
                if: owner = 0 || walking = 0 || path = 0
                    return: 0
                met :int 0
                if: Walk\state_node_text_to_int_path\written(walking owner path) = 0 && LowerOut\text_char_to_int\put(path '\0') = 0
                    while: at != 0 && met = 0
                        met := (cast: (int) (c.strcmp(at\owner path\bytes) = 0))
                        at := (cast: (@OwnerPlace) at\before)
                LowerOut\text_to_int\release(path)
                return: met
        ---
        state_slot_label_to_int:
"""),
(r"""                            # the method names it as its own declaration, and what it calls takes the owner's: the entry is the owner's place, handed on
""",r"""                            # the word of the method that put the name here is a name of its own, a local or an input of a call: the owner's place leaves the list, or, where what the method calls takes
                            # it, stands apart from that name
                            if: known != 0 && head\kinds[each - 1U] = 0 && head\slots[each - 1U] = (cast: (@) (cells + at))
                                called_takes :int Walk\state_owner_to_int\needed(walking here group label)
                                if: Walk\state_owner_to_int\named(walking here group label) = 0
                                    head\slots[each - 1U] := 0
                                    if: called_takes != 0 || Walk\state_owner_to_int_doubtful\brought(walking here label) != 0
                                        head\slots[each - 1U] := (cast: (@) (cells + at))
                                        head\kinds[each - 1U] := 5
                            # the list holds a local of the method under the name already
                            else:
                                if: known != 0 && head\kinds[each - 1U] = 0 && Walk\state_shadow_to_int\between(walking group here label) = 0
                                    if: Walk\state_owner_to_int\needed(walking here group label) != 0 || Walk\state_owner_to_int_doubtful\brought(walking here label) != 0
                                        failed := Interpreter\head_label_slot_open_kind_to_int\listed(head label cells + at 0 5)
                            # the method names it as its own declaration, and what it calls takes the owner's: the entry is the owner's place, handed on
""")])
