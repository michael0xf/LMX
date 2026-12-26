# apply.py KERNELFOLDER: the direct calls that the question of an owner's active frame stands on are read once in a unit (README.md). Exact text, each once.
import sys
D=sys.argv[1]+'/'
def edit(f,pairs):
    t=open(D+f,encoding='utf-8').read()
    for a,b in pairs:
        if t.count(a)!=1: sys.exit('%s: %d times: %s'%(f,t.count(a),a[:120]))
        t=t.replace(a,b)
    open(D+f,'w',encoding='utf-8').write(t)
edit('layout.lm2',[(r"""            calls_alone :int
""",r"""            calls_alone :int
            # the direct calls of a group and the closure of an owner, each gathered once (walk.lm2 state_node_kind_to_size_t_active): a table of act_room places, a power of two, and the groups
            act_key :@size_t, act_from :@size_t, act_to :@size_t, act_used :size_t, act_room :size_t, act_stamp :size_t
            act_cells :@@, act_cells_count :size_t, act_cells_room :size_t
""")])
edit('walk.lm2',[(r"""        state_owner_group_to_int_active:
""",r"""        # THE DIRECT CALLS READ ONCE for the question of an owner's active frame: the groups that a group calls (kind 1), and all that a method standing in an owner reaches (kind 2). The graph does not
        # change while the unit is written, so each is gathered one time and kept in state act_cells, from act_from to act_to of its entry. The key is the address of the node and the kind
        state_node_kind_to_size_t_active:
            state :@WalkState
            node :@KernelLmx
            kind :size_t
            return: size_t
            # the entry of the node and the kind, or the empty one due to it; act_room where memory is short
            place:
                if: (state\act_used + 1U) * 2U > state\act_room
                    room :size_t state\act_room * 2U
                    if: room = 0U
                        room := 256U
                    keys :@size_t (cast: (@size_t) Memory\count_size\allocate(room sizeof(size_t)))
                    first :@size_t (cast: (@size_t) Memory\count_size\allocate(room sizeof(size_t)))
                    last :@size_t (cast: (@size_t) Memory\count_size\allocate(room sizeof(size_t)))
                    if: keys = 0 || first = 0 || last = 0
                        Memory\address\free(keys)
                        Memory\address\free(first)
                        Memory\address\free(last)
                        return: state\act_room
                    Memory\destination_value_count\fill(keys 0 room * sizeof(size_t))
                    laid :size_t 0U
                    while: laid < state\act_room
                        if: state\act_key[laid] != 0U
                            put :size_t ((state\act_key[laid] >> 4) ^ (state\act_key[laid] >> 13) ^ state\act_key[laid]) & (room - 1U)
                            while: keys[put] != 0U
                                put := (put + 1U) & (room - 1U)
                            keys[put] := state\act_key[laid]
                            first[put] := state\act_from[laid]
                            last[put] := state\act_to[laid]
                        laid := laid + 1U
                    Memory\address\free(state\act_key)
                    Memory\address\free(state\act_from)
                    Memory\address\free(state\act_to)
                    state\act_key := keys
                    state\act_from := first
                    state\act_to := last
                    state\act_room := room
                key :size_t (cast: (size_t) (cast: (uintptr_t) node)) + kind
                at :size_t ((key >> 4) ^ (key >> 13) ^ key) & (state\act_room - 1U)
                while: state\act_key[at] != 0U && state\act_key[at] != key
                    at := (at + 1U) & (state\act_room - 1U)
                return: at
        ---
        state_node_kind_mark_to_int_active:
            state :@WalkState
            node :@KernelLmx
            kind :size_t
            mark :size_t
            return: int
            # what stands in ctx_groups from mark on becomes the entry of the node, and ctx_groups ends at mark again: 0, or 2 where memory is short
            keep:
                count :size_t state\ctx_count - mark
                state\ctx_count := mark
                if: state\act_cells_count + count > state\act_cells_room
                    wider :size_t (state\act_cells_count + count) * 2U + 256U
                    grown :@ Walk\address_size_to_ref\wider((cast: (@) state\act_cells) state\act_cells_count * sizeof(@) wider * sizeof(@))
                    if: grown = 0
                        return: 2
                    state\act_cells := (cast: (@@) grown)
                    state\act_cells_room := wider
                here :size_t Walk\state_node_kind_to_size_t_active\place(state node kind)
                if: here >= state\act_room
                    return: 2
                state\act_key[here] := (cast: (size_t) (cast: (uintptr_t) node)) + kind
                state\act_from[here] := state\act_cells_count
                each :size_t 0U
                while: each < count
                    state\act_cells[state\act_cells_count] := state\ctx_groups[mark + each]
                    state\act_cells_count := state\act_cells_count + 1U
                    each := each + 1U
                state\act_to[here] := state\act_cells_count
                state\act_used := state\act_used + 1U
                return: 0
            # node is added to ctx_groups where the closure being gathered (act_stamp) has not met it: the entry of kind 4 bears the stamp of the closure that met it last
            once:
                if: node = 0 || Records\value\type_of((cast: (@byte) node)) != Types\arena_to_ref_lmx\structure(state\arena)
                    return: 0
                here :size_t Walk\state_node_kind_to_size_t_active\place(state node 4U)
                if: here >= state\act_room
                    return: 2
                if: state\act_key[here] != 0U && state\act_from[here] = state\act_stamp
                    return: 0
                if: state\act_key[here] = 0U
                    state\act_key[here] := (cast: (size_t) (cast: (uintptr_t) node)) + 4U
                    state\act_used := state\act_used + 1U
                    state\act_to[here] := 0U
                state\act_from[here] := state\act_stamp
                return: Walk\state_node_size_size_to_int_reach\add(state node state\ctx_count 0U)
            # the groups that the methods of node call, added to ctx_groups from mark on; kind 4: to the closure being gathered
            called:
                here :size_t Walk\state_node_kind_to_size_t_active\place(state node 1U)
                if: here >= state\act_room
                    return: 2
                if: state\act_key[here] = 0U
                    own :size_t state\ctx_count
                    bodies :@@ (cast: (@@) node\storage)
                    one :size_t 0U
                    while: one < length(node)
                        if: Printer\arena_place\field(state\arena bodies + one) = Printer\field\frame && Walk\state_node_size_size_to_int_reach\calls(state (cast: (@KernelLmx) (bodies + one)@) own 0U) != 0
                            state\ctx_count := own
                            return: 2
                        one := one + 1U
                    if: Walk\state_node_kind_mark_to_int_active\keep(state node 1U own) != 0
                        return: 2
                    here := Walk\state_node_kind_to_size_t_active\place(state node 1U)
                    if: here >= state\act_room
                        return: 2
                each :size_t state\act_from[here]
                until_here :size_t state\act_to[here]
                while: each < until_here
                    met :@KernelLmx (cast: (@KernelLmx) state\act_cells[each])
                    added :int 0
                    if: kind = 4U
                        added := Walk\state_node_kind_mark_to_int_active\once(state met 4U mark)
                    else:
                        added := Walk\state_node_size_size_to_int_reach\add(state met mark 0U)
                    if: added != 0
                        return: 2
                    each := each + 1U
                return: 0
            # the entry of all that a method standing in node, at any depth, reaches by direct calls, is made where there is none
            closed:
                here :size_t Walk\state_node_kind_to_size_t_active\place(state node 2U)
                if: here >= state\act_room
                    return: 2
                if: state\act_key[here] != 0U
                    return: 0
                own :size_t state\ctx_count
                state\act_stamp := state\act_stamp + 1U
                failed :int Walk\state_node_kind_mark_to_int_active\once(state node 4U own)
                at :size_t own
                while: failed = 0 && at < state\ctx_count
                    reading :@KernelLmx (cast: (@KernelLmx) state\ctx_groups[at])
                    at := at + 1U
                    inside :@KernelLmx reading
                    while: inside != 0 && (cast: (@byte) inside) != (cast: (@byte) node)
                        inside := inside\parent
                    # a group that stands in the owner is of the owner's text too
                    if: inside != 0
                        bodies :@@ (cast: (@@) reading\storage)
                        one :size_t 0U
                        while: failed = 0 && one < length(reading)
                            if: Printer\arena_place\field(state\arena bodies + one) = Printer\field\frame && Unit\state_slot_to_int\holds_method(state bodies + one) != 0
                                failed := Walk\state_node_kind_mark_to_int_active\once(state (cast: (@KernelLmx) (bodies + one)@) 4U own)
                            one := one + 1U
                    if: failed = 0
                        failed := Walk\state_node_kind_mark_to_int_active\called(state reading 4U own)
                if: failed != 0
                    state\ctx_count := own
                    return: 2
                return: Walk\state_node_kind_mark_to_int_active\keep(state node 2U own)
        ---
        state_owner_group_to_int_active:
"""),
(r"""                failed :int Walk\state_node_size_size_to_int_reach\add(state owner base 0U)
                at :size_t base
                while: failed = 0 && answer = 0 && at < state\ctx_count
                    reading :@KernelLmx (cast: (@KernelLmx) state\ctx_groups[at])
                    at := at + 1U
                    if: (cast: (@byte) reading) = (cast: (@byte) group)
                        answer := 1
                        break
                    inside :@KernelLmx reading
                    while: inside != 0 && (cast: (@byte) inside) != (cast: (@byte) owner)
                        inside := inside\parent
                    bodies :@@ (cast: (@@) reading\storage)
                    one :size_t 0U
                    while: failed = 0 && one < length(reading)
                        if: Printer\arena_place\field(arena bodies + one) = Printer\field\frame
                            child :@KernelLmx (cast: (@KernelLmx) (bodies + one)@)
                            # a group that stands in the owner is of the owner's text too
                            if: inside != 0 && Unit\state_slot_to_int\holds_method(state bodies + one) != 0
                                failed := Walk\state_node_size_size_to_int_reach\add(state child base 0U)
                            if: failed = 0
                                failed := Walk\state_node_size_size_to_int_reach\calls(state child base 0U)
                        one := one + 1U
""",r"""                failed :int Walk\state_node_kind_mark_to_int_active\closed(state owner 2U base)
                if: failed = 0
                    here :size_t Walk\state_node_kind_to_size_t_active\place(state owner 2U)
                    if: here >= state\act_room
                        failed := 2
                    else:
                        at :size_t state\act_from[here]
                        while: answer = 0 && at < state\act_to[here]
                            if: (cast: (@byte) state\act_cells[at]) = (cast: (@byte) group)
                                answer := 1
                            at := at + 1U
"""),
(r"""                    bodies :@@ (cast: (@@) reading\storage)
                    one :size_t 0U
                    while: answer = 0 && one < length(reading)
                        if: Printer\arena_place\field(arena bodies + one) = Printer\field\frame && Walk\state_node_size_size_to_int_reach\calls(state (cast: (@KernelLmx) (bodies + one)@) base 0U) != 0
                            answer := 1
                        one := one + 1U
""",r"""                    if: Walk\state_node_kind_mark_to_int_active\called(state reading 1U base) != 0
                        answer := 1
"""),
(r"""                arena :@KernelArena state\arena
                if: owner = 0 || group = 0
                    return: 0
                kept_name :@KernelLmx state\want_name
""",r"""                if: owner = 0 || group = 0
                    return: 0
                kept_name :@KernelLmx state\want_name
"""),
(r"""                Memory\address\free(state\ctx_info_slots)
                kept_values :size_t 0U
""",r"""                Memory\address\free(state\ctx_info_slots)
                Memory\address\free(state\act_key)
                Memory\address\free(state\act_from)
                Memory\address\free(state\act_to)
                Memory\address\free(state\act_cells)
                kept_values :size_t 0U
""")])
