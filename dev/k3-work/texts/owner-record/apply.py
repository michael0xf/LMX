# apply.py KERNELFOLDER: the record of the active places of an owner (DESIGN.md; over the parts of 226). Exact text, each once.
import sys
D=sys.argv[1]+'/'
def edit(f,pairs):
    t=open(D+f,encoding='utf-8').read()
    for a,b in pairs:
        if t.count(a)!=1: sys.exit('%s: %d times: %s'%(f,t.count(a),a[:120]))
        t=t.replace(a,b)
    open(D+f,'w',encoding='utf-8').write(t)
edit('walk.lm2',[(r"""        state_owner_to_int_hidden:
""",r"""        # THE DOUBTFUL CALL OF AN OWNER (LMX_semantics 17.2, «The active frame of `outer` supplies the place»): the owner, while active, comes by direct calls to a group outside it that calls a method of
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
                if: Walk\state_node_kind_mark_to_int_active\closed(state owner 2U base) = 0
                    here :size_t Walk\state_node_kind_to_size_t_active\place(state owner 2U)
                    at :size_t 0U
                    last :size_t 0U
                    if: here < state\act_room
                        at := state\act_from[here]
                        last := state\act_to[here]
                    while: answer = 0 && at < last
                        reading :@KernelLmx (cast: (@KernelLmx) state\act_cells[at])
                        at := at + 1U
                        if: Walk\state_owner_to_int_doubtful\inside(state owner reading) = 0
                            if: Walk\state_node_kind_mark_to_int_active\called(state reading 1U base) = 0
                                each :size_t base
                                while: answer = 0 && each < state\ctx_count
                                    met :@KernelLmx (cast: (@KernelLmx) state\ctx_groups[each])
                                    each := each + 1U
                                    if: met != owner && Walk\state_owner_to_int_doubtful\inside(state owner met) != 0
                                        until_met :size_t state\ctx_count
                                        answer := Walk\state_owner_to_int\needed(state owner met place)
                                        state\ctx_count := until_met
                            state\ctx_count := base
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
            # 1 where the node `place` is the owner or stands in it, at any depth
            inside:
                above :@KernelLmx place
                while: above != 0 && above != owner
                    above := above\parent
                return: (cast: (int) (above != 0))
        ---
        state_owner_to_int_hidden:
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
""")])
