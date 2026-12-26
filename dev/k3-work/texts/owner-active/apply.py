# apply.py KERNELFOLDER: the place of an owner that is active, for a call that does not see it (plan item 33; over 222 with ../front-observer, ../signature-call, ../array-places, ../array-pointers). Exact lines, each once.
import sys
D=sys.argv[1]+'/'
def edit(f,pairs):
    t=open(D+f,encoding='utf-8').read()
    for a,b in pairs:
        if t.count(a)!=1: sys.exit('%s: %d times: %s'%(f,t.count(a),a[:120]))
        t=t.replace(a,b)
    open(D+f,'w',encoding='utf-8').write(t)
# a flag of the walk: the graph of calls is read for methods alone
edit('layout.lm2',[(r"""            ctx_any :int
""",r"""            ctx_any :int
            # 1 while the owner of an active place is asked for: the graph of calls then holds the methods called and nothing else (state_node_ref_size_size_to_int_path)
            calls_alone :int
""")])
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
                kept_alone :int state\calls_alone
                state\calls_alone := 1
                if: Walk\state_node_size_size_to_int_reach\add(state group base 0U) != 0
                    answer := 1
                at :size_t base
                while: answer = 0 && at < state\ctx_count
                    reading :@KernelLmx (cast: (@KernelLmx) state\ctx_groups[at])
                    at := at + 1U
                    if: reading = 0 || Records\value\type_of((cast: (@byte) reading)) != Types\arena_to_ref_lmx\structure(arena)
                        continue
                    # a node of a call stands among the groups too (it bears the name of what it calls): it holds no method, and what it calls is read in the body around it
                    if: Unit\state_slot_to_int\holds_method(state (cast: (@@) @reading)) = 0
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
                state\calls_alone := kept_alone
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
# THE INTERPRETER. Such a method begins the owner's place too, under a name of its own (`lm_base`), so that what it calls below the owner finds it by its declaration
edit('layout.lm2',[(r"""            links :@InterpreterLink
            # the places, by their number, that a held declaration declared in this frame
""",r"""            links :@InterpreterLink
            # how many places of outer levels stand here under a name of their own, for this activation declares the name itself
            aside :int
            # the places, by their number, that a held declaration declared in this frame
""")])
edit('interpreter.lm2',[(r"""                frame\link_count := 0U
                frame\link_room := 0U
                frame\depth := 1
                frame\type := 0
                frame\procedure := 0
                frame\rooted := (cast: (int) (method\parent = 0))
""",r"""                frame\link_count := 0U
                frame\link_room := 0U
                frame\aside := 0
                frame\depth := 1
                frame\type := 0
                frame\procedure := 0
                frame\rooted := (cast: (int) (method\parent = 0))
"""),
# the list of the method: kind 5
(r"""                            if: known = 0 && Walk\state_owner_to_int\needed(walking here group label) != 0
                                failed := Interpreter\head_label_slot_open_kind_to_int\listed(head label cells + at 0 0)
""",r"""                            # the method names it as its own declaration, and what it calls takes the owner's: the entry is the owner's place, handed on
                            if: known != 0 && head\kinds[each - 1U] = 0 && Walk\state_shadow_to_int\between(walking group here label) != 0 && Walk\state_owner_to_int_hidden\taken(walking here group label) != 0
                                head\slots[each - 1U] := (cast: (@) (cells + at))
                                head\kinds[each - 1U] := 5
                            if: known = 0 && Walk\state_owner_to_int\needed(walking here group label) != 0
                                # a name that the group declares itself, or one between it and the owner: the owner's place is only handed on
                                its_kind :int 0
                                if: Walk\state_shadow_to_int\between(walking group here label) != 0
                                    its_kind := -1
                                    if: Walk\state_owner_to_int_hidden\passed(walking here group label) != 0
                                        its_kind := 5
                                if: its_kind >= 0
                                    failed := Interpreter\head_label_slot_open_kind_to_int\listed(head label cells + at 0 its_kind)
"""),
(r"""                    if: head\kinds[at] != 0
                        sourced_slot""",r"""                    if: head\kinds[at] = 5
                        aside_slot :@@ (cast: (@@) head\slots[at])
                        aside_held :@byte (cast: (@byte) aside_slot@)
                        aside_type :@KernelLmx Records\value\type_of(aside_held)
                        aside_label :@KernelLmx Interpreter\arena_label_to_ref_lmx\aside(arena label)
                        if: aside_label = 0
                            return: Interpreter\flows\memory
                        if: Interpreter\state_type_to_ref_lmx\element(state aside_type) = 0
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
                        at := at + 1U
                        continue
                    if: head\kinds[at] != 0
                        sourced_slot"""),
(r"""Interpreter\state_slot_label_to_int\shared(state slot label)
""",r"""Interpreter\state_slot_label_to_int\shared(state slot label label)
"""),
(r"""        state_slot_label_to_int:
            state :@InterpreterState
            slot :@@
            label :@KernelLmx
            return: int
""",r"""        arena_label_to_ref_lmx:
            arena :@KernelArena
            label :@KernelLmx
            return: @KernelLmx
            # the name under which an activation holds an outer place whose name it declares itself: `lm_` and the name, as the hidden formal of the compiled program
            aside:
                count :size_t length(label)
                bytes :@char (cast: (@char) Memory\count_size\allocate(count + 4U 1U))
                if: bytes = 0
                    return: 0
                bytes[0] := 'l'
                bytes[1] := 'm'
                bytes[2] := '_'
                Memory\destination_source_count\copy((cast: (@byte) bytes) + 3U label\storage count)
                named :@KernelLmx Names\arena_bytes_count\intern(arena bytes count + 3U)
                Memory\address\free(bytes)
                return: named
        ---
        state_slot_label_to_int:
            state :@InterpreterState
            slot :@@
            label :@KernelLmx
            # the name that the place gets in this activation
            under :@KernelLmx
            return: int
"""),
(r"""                    if: holder != 0 && holder\declarers[position] = (cast: (@) slot)
                        if: frame\link_count = frame\link_room
""",r"""                    if: at\aside != 0 && (holder = 0 || holder\declarers[position] != (cast: (@) slot))
                        beside :@KernelLmx Interpreter\arena_label_to_ref_lmx\aside(state\arena label)
                        holder := 0
                        if: beside != 0
                            found := Interpreter\frame_name_to_ref_ref\place(state\arena at beside)
                            if: found != 0
                                position := (cast: (size_t) (found - (cast: (@@) at\places\storage)))
                                holder := at
                            else:
                                beside_link :@InterpreterLink Interpreter\frame_name_to_ref_InterpreterLink\bound(at beside)
                                if: beside_link != 0
                                    holder := beside_link\frame
                                    position := beside_link\position
                    if: holder != 0 && holder\declarers[position] = (cast: (@) slot)
                        if: frame\link_count = frame\link_room
"""),
(r"""                        made\name := label
                        made\frame := holder
                        made\position := position
                        made\writable := 1
""",r"""                        made\name := under
                        made\frame := holder
                        made\position := position
                        made\writable := 1
""")])
# the graph of direct calls: a path whose first words name a group alone (`state_ask` of `state_ask\handlers()`) calls nothing of the group around it
edit('walk.lm2',[(r"""                if: found = 0 || found\parent = 0
                    return: 0
                return: Walk\state_node_size_size_to_int_reach\add(state Walk\method_group_to_ref_lmx\of(state found) base 0U)
""",r"""                if: found = 0 || found\parent = 0
                    return: 0
                # the question of the owner's place counts methods alone: a group is called by nobody, and neither the head of a statement (`return: int` of the group's own header) nor a sign (`@` of `@T: a b`) is a method. The
                # question of `context:` keeps its wider count, which its refusals stand on
                if: state\calls_alone != 0
                    if: Unit\state_slot_to_int\holds_method(state (cast: (@@) @found)) != 0
                        return: 0
                    last_word :@KernelLmx Names\arena_slot\lookup(arena steps + (count - 1U))
                    if: Operations\list_name_to_ref_sign\row(state\ops last_word) != 0 || Walk\lmx_text_to_int\among(last_word "return const required dynamic immutable independent uninit import") != 0 || Walk\lmx_text_to_int\among(last_word "if else while until break continue os default throws throw catch cast") != 0
                        return: 0
                return: Walk\state_node_size_size_to_int_reach\add(state Walk\method_group_to_ref_lmx\of(state found) base 0U)
""")])
# STEP 2. A CALL FROM OUTSIDE THE OWNER THAT CAN RUN WHILE THE OWNER IS ACTIVE. Its place is the active one (LMX_semantics 17.2), and compiled code has no record of it yet: refused by words where a
# method that stands in the owner reaches the caller by direct calls. It took a copy from the graph and gave another number in silence. The entry of a method (slot 0) keeps its copy: it may be the body of another Thread
edit('walk.lm2',[(r"""                        if: apart != 0
                            # a method of another module has no frame of this module to give""",r"""                        if: foreign != 0 && slot != 0 && Walk\state_owner_group_to_int_active\reached(state above caller) != 0
                            state\wanted := state\want_name
                            return: Walk\state_form_to_int\note(state "a call from outside a group whose place is needed, from a method that the group itself can have called: the active place is not found by compiled code yet" 0)
                        if: apart != 0
                            # a method of another module has no frame of this module to give"""),
(r"""        state_owner_to_int_hidden:
            state :@WalkState
            owner :@KernelLmx
""",r"""        state_owner_group_to_int_active:
            state :@WalkState
            owner :@KernelLmx
            group :@KernelLmx
            return: int
            # 1 where a method that stands in owner, at any depth, reaches a method of group by direct calls
            reached:
                arena :@KernelArena state\arena
                if: owner = 0 || group = 0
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
                answer :int 0
                kept_alone :int state\calls_alone
                state\calls_alone := 1
                failed :int Walk\state_node_size_size_to_int_reach\add(state owner base 0U)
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
                return: (cast: (int) (answer != 0 || failed != 0))
        ---
        state_owner_to_int_hidden:
            state :@WalkState
            owner :@KernelLmx
""")])
