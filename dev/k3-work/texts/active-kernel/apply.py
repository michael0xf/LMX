# apply.py KERNELFOLDER: for a caller of the program an owner in the kernel's own text needs no reading of its calls (README.md; over ../active-once). Exact text, each once.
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
            # how many first items of the root are the kernel's own text, carried unchanged; 0 where that is not known
            kept_items :size_t
""")])
edit('unit.lm2',[(r"""                state\own_start := arena\own_product
""",r"""                state\own_start := arena\own_product
                state\kept_items := unchanged
""")])
edit('walk.lm2',[(r"""        state_owner_group_to_int_active:
            state :@WalkState
            owner :@KernelLmx
            group :@KernelLmx
            return: int
            # 1 where a method that stands in owner, at any depth, reaches a method of group by direct calls
            reached:
                if: owner = 0 || group = 0
                    return: 0
""",r"""        # whether node stands in the text of the kernel that the program carries unchanged: its item of the root is one of the first kept_items
        state_node_to_int_kernel:
            state :@WalkState
            node :@KernelLmx
            return: int
            within:
                if: state\kept_items = 0U || node = 0 || node\parent = 0
                    return: 0
                item :@KernelLmx node
                while: item\parent\parent != 0
                    item := item\parent
                items :@@ (cast: (@@) item\parent\storage)
                at :size_t 0U
                while: at < state\kept_items && at < length(item\parent)
                    if: (cast: (@byte) items[at]) = (cast: (@byte) item)
                        return: 1
                    at := at + 1U
                return: 0
        ---
        state_owner_group_to_int_active:
            state :@WalkState
            owner :@KernelLmx
            group :@KernelLmx
            return: int
            # 1 where a method that stands in owner, at any depth, reaches a method of group by direct calls
            reached:
                if: owner = 0 || group = 0
                    return: 0
                # the kernel's text is older than the program's and calls none of its methods: nothing is read to answer that
                if: state\kept_items != 0U && Walk\state_node_to_int_kernel\within(state group) = 0 && Walk\state_node_to_int_kernel\within(state owner) != 0
                    return: 0
"""),
(r"""            closed:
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
""",r"""            closed:
                here :size_t Walk\state_node_kind_to_size_t_active\place(state node kind)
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
                    # kind 3, the closure asked for a group of the program: what the kernel's text calls is the kernel's, and leads to no such group
                    if: failed = 0 && (kind != 3U || Walk\state_node_to_int_kernel\within(state reading) = 0)
                        failed := Walk\state_node_kind_mark_to_int_active\called(state reading 4U own)
                if: failed != 0
                    state\ctx_count := own
                    return: 2
                return: Walk\state_node_kind_mark_to_int_active\keep(state node kind own)
"""),
(r"""                failed :int Walk\state_node_kind_mark_to_int_active\closed(state owner 2U base)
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
""",r"""                closure :size_t 2U
                if: state\kept_items != 0U && Walk\state_node_to_int_kernel\within(state group) = 0
                    closure := 3U
                failed :int Walk\state_node_kind_mark_to_int_active\closed(state owner closure base)
                if: failed = 0
                    here :size_t Walk\state_node_kind_to_size_t_active\place(state owner closure)
                    if: here >= state\act_room
                        failed := 2
                    else:
                        at :size_t state\act_from[here]
                        while: answer = 0 && at < state\act_to[here]
                            if: (cast: (@byte) state\act_cells[at]) = (cast: (@byte) group)
                                answer := 1
                            at := at + 1U
""")])
