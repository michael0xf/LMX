# apply.py KERNELFOLDER: the place of an owner that is active, for a call that does not see it (plan item 33; over 222 with ../front-observer, ../signature-call, ../array-places, ../array-pointers). Exact lines, each once.
import sys
D=sys.argv[1]+'/'
def edit(f,pairs):
    t=open(D+f,encoding='utf-8').read()
    for a,b in pairs:
        if t.count(a)!=1: sys.exit('%s: %d times: %s'%(f,t.count(a),a[:120]))
        t=t.replace(a,b)
    open(D+f,'w',encoding='utf-8').write(t)
# STEP 1. A METHOD THAT DECLARES THE NAME ITSELF HANDS THE OWNER'S PLACE ON. Its own `base` is another place (LMX_semantics 17.2), and what it calls below the owner needs the owner's: the hidden formal
# `lm_base` stands beside its own `base`, so that all calls below one call that entered the owner share one place. It took a copy for every call
edit('walk.lm2',[(r"""        state_shadow_to_int:
            state :@WalkState
            group :@KernelLmx
            above :@KernelLmx
""",r"""        state_owner_to_int_hidden:
            state :@WalkState
            owner :@KernelLmx
            group :@KernelLmx
            place :@KernelLmx
            return: int
            # 1 where the group takes the place of the owner as a hidden formal: it needs it and declares no such name, or declares it and calls, by whatever number of such groups, one that takes it
            taken:
                if: Walk\state_owner_to_int\needed(state owner group place) = 0
                    return: 0
                if: Walk\state_shadow_to_int\between(state group owner place) = 0
                    return: 1
                return: passed()
            passed:
                if: state\flat = 0 || owner = 0 || group = 0 || place = 0
                    return: 0
                kept_name :@KernelLmx state\want_name
                kept_cell :@@ state\want_cell
                kept_holder :@KernelLmx state\want_holder
                kept_head :@KernelLmx state\want_head
                kept_at :size_t state\want_at
                kept_on :int state\want_on
                kept_context :int state\want_context
                kept_required :int state\want_required
                kept_const :int state\want_const
                kept_levels :size_t state\want_levels
                kept_wanted :@KernelLmx state\wanted
                kept_found :@KernelLmx state\found
                kept_named :int state\named
                arena :@KernelArena state\arena
                base :size_t state\ctx_count
                answer :int 0
                # the groups to read stand in ctx_groups from base on: this one, then those met that declare the name too
                if: Walk\state_node_size_size_to_int_reach\add(state group base 0U) != 0
                    answer := 1
                at :size_t base
                while: answer = 0 && at < state\ctx_count
                    reading :@KernelLmx (cast: (@KernelLmx) state\ctx_groups[at])
                    at := at + 1U
                    if: reading = 0 || Records\value\type_of((cast: (@byte) reading)) != Types\arena_to_ref_lmx\structure(arena)
                        continue
                    if: (cast: (@byte) reading) != (cast: (@byte) group)
                        inside :@KernelLmx reading\parent
                        while: inside != 0 && (cast: (@byte) inside) != (cast: (@byte) owner)
                            inside := inside\parent
                        if: inside = 0 || Walk\state_owner_to_int\needed(state owner reading place) = 0
                            continue
                        if: Walk\state_shadow_to_int\between(state reading owner place) = 0
                            answer := 1
                            break
                    bodies :@@ (cast: (@@) reading\storage)
                    one :size_t 0U
                    while: answer = 0 && one < length(reading)
                        if: Printer\arena_place\field(arena bodies + one) = Printer\field\frame && Walk\state_node_size_size_to_int_reach\calls(state (cast: (@KernelLmx) (bodies + one)@) base 0U) != 0
                            answer := 1
                        one := one + 1U
                state\ctx_count := base
                state\want_name := kept_name
                state\want_cell := kept_cell
                state\want_holder := kept_holder
                state\want_head := kept_head
                state\want_at := kept_at
                state\want_on := kept_on
                state\want_context := kept_context
                state\want_required := kept_required
                state\want_const := kept_const
                state\want_levels := kept_levels
                state\wanted := kept_wanted
                state\found := kept_found
                state\named := kept_named
                return: answer
        ---
        state_shadow_to_int:
            state :@WalkState
            group :@KernelLmx
            above :@KernelLmx
"""),
# the header
(r"""                    if: Walk\state_shadow_to_int\between(state holder up state\want_name) = 0 && Walk\state_owner_to_int\needed(state up holder state\want_name) != 0
""",r"""                    if: Walk\state_owner_to_int_hidden\taken(state up holder state\want_name) != 0
"""),
# the call: what the callee takes
(r"""                        if: Walk\state_shadow_to_int\between(state Walk\method_group_to_ref_lmx\of(state state\callee) above state\want_name) != 0
                            index := index + 1U
                            continue
""",r"""                        if: Walk\state_owner_to_int_hidden\taken(state above Walk\method_group_to_ref_lmx\of(state state\callee) state\want_name) = 0
                            index := index + 1U
                            continue
"""),
# the call: what the caller has to give
(r"""if: foreign = 0 && (hops = 0U || Walk\state_shadow_to_int\between(state caller caller\parent its_name) = 0)""",r"""if: foreign = 0 && (hops = 0U || Walk\state_owner_to_int_hidden\taken(state above caller its_name) != 0)"""),
(r"""if: foreign = 0 && hops != 0U && Walk\state_shadow_to_int\between(state caller caller\parent state\want_name) != 0""",r"""if: foreign = 0 && hops != 0U && Walk\state_owner_to_int_hidden\taken(state above caller state\want_name) = 0"""),
# the address of such a method
(r"""if: Walk\state_shadow_to_int\between(state Walk\method_group_to_ref_lmx\of(state named_method) owner_above state\want_name) = 0 && Walk\state_owner_to_int\needed(state owner_above Walk\method_group_to_ref_lmx\of(state named_method) state\want_name) != 0""",r"""if: Walk\state_owner_to_int_hidden\taken(state owner_above Walk\method_group_to_ref_lmx\of(state named_method) state\want_name) != 0""")])
