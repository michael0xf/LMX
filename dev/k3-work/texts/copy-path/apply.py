# apply.py KERNELFOLDER: a path to a field that a written `copy` or `merge` gives, `Copied\x` (README.md; over ../aim-callable). Exact text, each once.
import sys
D=sys.argv[1]+'/'
def edit(f,pairs):
    t=open(D+f,encoding='utf-8').read()
    for a,b in pairs:
        if t.count(a)!=1: sys.exit('%s: %d times: %s'%(f,t.count(a),a[:120]))
        t=t.replace(a,b)
    open(D+f,'w',encoding='utf-8').write(t)
edit('layout.lm2',[(r"""            stored_into :@KernelLmx
""",r"""            stored_into :@KernelLmx
            # 1 where the place that stored_into is of is a field that a written `merge` gives
            stored_merged :int
""")])
edit('interpreter.lm2',[(r"""                if: count != 1U
                    return: Interpreter\state_rule_to_int\refuse(state "a path that names no one value is not interpreted yet")
                state\target := (cast: (@byte) found@)
                state\aimed_type := 0
                state\stored_into := base
""",r"""                # `Copied\x` where the Structure is written `copy(@A)` or `merge(@A @B)`: the field of the source which gives it (LMX_semantics 14.3.1)
                given_by :int 0
                if: count = 0U && found = 0 && group_head = 0
                    found := Interpreter\arena_holder_label_kind_to_ref_ref\sourced(arena base Names\arena_slot\lookup(arena steps + (length(holder) - 1U)) @given_by)
                    if: found != 0 && (given_by = 1 || given_by = 2)
                        count := 1U
                if: count != 1U
                    return: Interpreter\state_rule_to_int\refuse(state "a path that names no one value is not interpreted yet")
                state\target := (cast: (@byte) found@)
                state\aimed_type := 0
                state\stored_into := base
                state\stored_merged := (cast: (int) (given_by = 2))
"""),
(r"""                    if: flow = Interpreter\flows\next && state\stored_into != 0 && Modifiers\arena_node_to_int\frozen(state\arena state\stored_into) != 0
                        flow := Interpreter\state_rule_to_int\refuse(state "the place is immutable: nothing writes it (LMX_semantics :1548)")
                    if: flow = Interpreter\flows\next
                        record :@byte state\target
                        of_record :@KernelLmx state\aimed_type
""",r"""                    if: flow = Interpreter\flows\next && state\stored_into != 0 && state\stored_merged != 0
                        flow := Interpreter\state_rule_to_int\refuse(state "a field of a merged Structure is written into a copy that the frame holds, and not by the path of its declaration")
                    if: flow = Interpreter\flows\next && state\stored_into != 0 && Modifiers\arena_node_to_int\frozen(state\arena state\stored_into) != 0
                        flow := Interpreter\state_rule_to_int\refuse(state "the place is immutable: nothing writes it (LMX_semantics :1548)")
                    if: flow = Interpreter\flows\next
                        record :@byte state\target
                        of_record :@KernelLmx state\aimed_type
"""),
(r"""                if: state\stored_into != 0 && Modifiers\arena_node_to_int\frozen(state\arena state\stored_into) != 0
                    return: Interpreter\state_rule_to_int\refuse(state "the place is immutable: nothing writes it (LMX_semantics :1548)")
                record :@byte state\target
                named :@@ state\aimed_at
                of_record :@KernelLmx state\aimed_type
""",r"""                if: state\stored_into != 0 && state\stored_merged != 0
                    return: Interpreter\state_rule_to_int\refuse(state "a field of a merged Structure is written into a copy that the frame holds, and not by the path of its declaration")
                if: state\stored_into != 0 && Modifiers\arena_node_to_int\frozen(state\arena state\stored_into) != 0
                    return: Interpreter\state_rule_to_int\refuse(state "the place is immutable: nothing writes it (LMX_semantics :1548)")
                record :@byte state\target
                named :@@ state\aimed_at
                of_record :@KernelLmx state\aimed_type
"""),
(r"""                if: state\stored_into != 0 && Modifiers\arena_node_to_int\frozen(state\arena state\stored_into) != 0
                    return: Interpreter\state_rule_to_int\refuse(state "the place is immutable: nothing writes it (LMX_semantics :1548)")
                record :@byte state\target
                of_record :@KernelLmx state\aimed_type
                if: of_record = 0
""",r"""                if: state\stored_into != 0 && state\stored_merged != 0
                    return: Interpreter\state_rule_to_int\refuse(state "a field of a merged Structure is written into a copy that the frame holds, and not by the path of its declaration")
                if: state\stored_into != 0 && Modifiers\arena_node_to_int\frozen(state\arena state\stored_into) != 0
                    return: Interpreter\state_rule_to_int\refuse(state "the place is immutable: nothing writes it (LMX_semantics :1548)")
                record :@byte state\target
                of_record :@KernelLmx state\aimed_type
                if: of_record = 0
"""),
(r"""                    state\stored_into := base
""",r"""                    state\stored_into := base
                    state\stored_merged := 0
""")])
edit('walk.lm2',[(r"""                            if: met\hits = 0
                                return: Walk\state_form_to_int\note(state "path_level" "A step names no Structure, no declared place""",r"""                            # `Copied\x` where Copied is written `copy(@A)` or `merge(@A @B)`: the field is that of the source which gives it (LMX_semantics 14.3.1)
                            if: met\hits = 0
                                given :c.NameHit sys.c\zero(c.NameHit)
                                given\level := 2
                                owner_before :@KernelLmx state\copy_owner
                                merge_before :int state\copy_merge
                                state\wanted := name
                                gave :int Walk\state_copy_source_to_int\gives(state @given out\container)
                                state\copy_owner := owner_before
                                state\copy_merge := merge_before
                                if: gave > 1
                                    return: Walk\state_rule_to_int\refuse(state "the name is declared more than once at this level; write (i)name")
                                if: gave < 0
                                    return: Walk\state_form_to_int\note(state "a field that the sources of a `merge` give in different TYPEs" 0)
                                if: gave = 1 && given\hits = 1 && given\unknown = 0 && given\type != 0
                                    state\pathtype := given\type
                                    state\steptype := given\type
                                    out\path_cell := given\cell
                                    out\path_owner := given\owner
                                    out\container := 0
                                    Walk\state_name_place_to_int\row(state name 5)
                                    return: 0
                            if: met\hits = 0
                                return: Walk\state_form_to_int\note(state "path_level" "A step names no Structure, no declared place"""),
(r"""        state_copy_source_to_int:
""",r"""        # 1 where the path of holder ends in a field that a written `merge` gives: the merged Structure has values of its own, which the graph does not hold, so such a path is read and is no place
        state_holder_to_int_merged:
            state :@WalkState
            holder :@KernelLmx
            return: int
            field:
                arena :@KernelArena state\arena
                cells :@@ (cast: (@@) holder\storage)
                if: state\flat = 0 || length(holder) < 2U || Printer\arena_place\field(arena cells) != Printer\field\atom
                    return: 0
                wanted_before :@KernelLmx state\wanted
                named_before :int state\named
                owner_before :@KernelLmx state\copy_owner
                merge_before :int state\copy_merge
                reached :@KernelLmx Walk\state_name_to_ref_lmx\structure(state Names\arena_slot\lookup(arena cells))
                at :size_t 1U
                while: reached != 0 && at + 1U < length(holder)
                    step :@KernelLmx Names\arena_slot\lookup(arena cells + at)
                    if: step = 0 || Printer\arena_place\field(arena cells + at) != Printer\field\atom
                        reached := 0
                    else:
                        reached := Walk\state_holder_name_to_ref_lmx\level(state reached step)
                    at := at + 1U
                answer :int 0
                last :@KernelLmx Names\arena_slot\lookup(arena cells + at)
                if: reached != 0 && last != 0 && Printer\arena_place\field(arena cells + at) = Printer\field\atom
                    own :c.NameHit sys.c\zero(c.NameHit)
                    own\level := 2
                    state\wanted := last
                    Walk\state_container_limit_into_to_int\scan(state reached (cast: (size_t) -1) @own)
                    if: own\hits = 0
                        given :c.NameHit sys.c\zero(c.NameHit)
                        given\level := 2
                        state\copy_merge := 0
                        answer := (cast: (int) (Walk\state_copy_source_to_int\gives(state @given reached) = 1 && state\copy_merge != 0))
                state\wanted := wanted_before
                state\named := named_before
                state\copy_owner := owner_before
                state\copy_merge := merge_before
                return: answer
        ---
        state_copy_source_to_int:
"""),
(r"""            # one; a number, an operation, a call and the address of a word are none (E8; typing.lm2 place). 1 where it is
            place:
                arena :@KernelArena state\arena
                # the node as the grouping leaves it: the wrappers of one member are passed; a group that is left has several members, or none
                unwrapped :@@ Walk\state_grouped_to_ref_ref\left(state slot)
                field :int Printer\arena_place\field(arena unwrapped)
                if: field = Printer\field\atom
                    return: 1
""",r"""            # one; a number, an operation, a call and the address of a word are none (E8; typing.lm2 place). 1 where it is
            place:
                arena :@KernelArena state\arena
                # the node as the grouping leaves it: the wrappers of one member are passed; a group that is left has several members, or none
                unwrapped :@@ Walk\state_grouped_to_ref_ref\left(state slot)
                field :int Printer\arena_place\field(arena unwrapped)
                if: field = Printer\field\atom
                    return: 1
                # a merged field is read by its path and is no place: its sources keep their values
                if: field = Printer\field\frame && Names\arena_slot\lookup(arena unwrapped) != 0 && Printer\arena_name_word\equals(arena Names\arena_slot\lookup(arena unwrapped) "\\") != 0 && Walk\state_holder_to_int_merged\field(state (cast: (@KernelLmx) unwrapped@)) != 0
                    return: 0
"""),
(r"""                if: Walk\lmx_text_to_int\among(word ":=") != 0 && length(body) = 2U && Printer\arena_place\field(arena inner) = Printer\field\literal
""",r"""                if: Walk\lmx_text_to_int\among(word ":= += -= *= /= %= <<= >>= &= ^= |= var++ var-- ++var --var") != 0 && length(body) != 0U && Printer\arena_place\field(arena inner) = Printer\field\frame && Names\arena_slot\lookup(arena inner) != 0 && Printer\arena_name_word\equals(arena Names\arena_slot\lookup(arena inner) "\\") != 0 && Walk\state_holder_to_int_merged\field(state (cast: (@KernelLmx) inner@)) != 0
                    return: Walk\state_rule_to_int\refuse(state "a field of a merged Structure is written into a copy that the frame holds (`m :@ merge(..)`), and not by the path of its declaration")
                if: Walk\lmx_text_to_int\among(word ":=") != 0 && length(body) = 2U && Printer\arena_place\field(arena inner) = Printer\field\literal
""")])
