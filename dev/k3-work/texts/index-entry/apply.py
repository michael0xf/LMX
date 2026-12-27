# apply.py KERNELFOLDER: `p[i]` of a pointer to a Structure is its entry i (README.md; over the ten parts of 225, in the place of ../pointer-index's refusal). Exact text, each once.
import sys
D=sys.argv[1]+'/'
def edit(f,pairs):
    t=open(D+f,encoding='utf-8').read()
    for a,b in pairs:
        if t.count(a)!=1: sys.exit('%s: %d times: %s'%(f,t.count(a),a[:120]))
        t=t.replace(a,b)
    open(D+f,'w',encoding='utf-8').write(t)
edit('records.lm2',[(r"""        owner_index_to_ref:
            owner :@KernelLmx
            index :size_t
            return: @
""",r"""        # ENTRY i OF THE STRUCTURE THAT A POINTER HOLDS, `p[i]` (LMX_semantics 15.1.1: «A Structure serves as a sequence of `@` entries through ordinary length and indexing»): the slot, read from the
        # header each time, for the table of the entries moves when the Structure grows. A null pointer and an index beyond length fail here, by words
        owner_index_to_ref_ref:
            owner :@KernelLmx
            index :longlong
            return: @@
            entry:
                if: owner = 0
                    Platform\text\abort("a dereference of a null pointer")
                if: index < 0LL || (cast: (ulonglong) index) >= (cast: (ulonglong) length(owner))
                    Platform\text\abort("an index beyond the length of the Structure that the pointer holds")
                return: (cast: (@@) owner\storage) + (cast: (size_t) index)
            ---
        owner_index_to_ref:
            owner :@KernelLmx
            index :size_t
            return: @
""")])
edit('walk.lm2',[(r"""                    return: "Names\\structure_bytes_count_kept_to_ref_ref"
""",r"""                    return: "Names\\structure_bytes_count_kept_to_ref_ref"
                if: at = 32U
                    return: "Records\\owner_index_to_ref_ref"
"""),
(r"""        state_base_text_to_int_cells:
""",r"""        # `p[i]` where p is a pointer, bare (`:@`) or of a Model (`:@Body`), to a Structure of the graph: its entry i
        state_slot_to_int_entry:
            state :@WalkState
            slot :@@
            return: int
            # 1 where a place of this TYPE holds such a pointer
            aimed:
                type :@KernelLmx (cast: (@KernelLmx) slot@)
                if: state\flat = 0 || type = 0
                    return: 0
                if: type = Types\arena_to_ref_lmx\pointer(state\arena)
                    return: 1
                return: (cast: (int) (Walk\arena_type_to_int\pointer(state\arena type) != 0 && Walk\state_model_to_ref_lmx\of_type(state type 0) != 0))
            # 1 where the node is `p[i]` of such a p
            indexed:
                arena :@KernelArena state\arena
                if: state\flat = 0 || (Printer\arena_place\field(arena slot) != Printer\field\square && Printer\arena_place\field(arena slot) != Printer\field\frame)
                    return: 0
                label :@KernelLmx Names\arena_slot\lookup(arena slot)
                if: label = 0 || Printer\arena_name\composite(arena label) != 0 || length(label) < 2U || (cast: (@char) label\storage)[length(label) - 1U] != '[' || length((cast: (@KernelLmx) slot@)) != 1U
                    return: 0
                kept_wanted :@KernelLmx state\wanted
                kept_found :@KernelLmx state\found
                answer :int 0
                state\wanted := Names\arena_bytes_count\intern(arena (cast: (@char) label\storage) length(label) - 1U)
                state\found := 0
                if: state\wanted != 0 && Walk\state_to_int\find(state) = 1
                    held :@ (cast: (@) state\found)
                    answer := Walk\state_slot_to_int_entry\aimed(state (cast: (@@) @held))
                state\wanted := kept_wanted
                state\found := kept_found
                return: answer
            # 1 where the node is `p[i]@`, what the entry aims at
            value:
                arena :@KernelArena state\arena
                if: state\flat = 0 || Printer\arena_place\field(arena slot) != Printer\field\frame || Names\arena_slot\lookup(arena slot) = 0
                    return: 0
                holder :@KernelLmx (cast: (@KernelLmx) slot@)
                if: length(holder) != 1U || Operations\list_node_to_int\usage(state\ops holder) != 3
                    return: 0
                sign :@KernelLmx Operations\list_name_to_ref_lmx\sign(state\ops Names\arena_slot\lookup(arena slot))
                if: sign = 0 || Walk\lmx_text_to_int\among(sign "@") = 0
                    return: 0
                return: Walk\state_slot_to_int_entry\indexed(state (cast: (@@) holder\storage))
        ---
        state_base_text_to_int_cells:
"""),
(r"""                if: seen = 1 && held != 0 && Walk\arena_type_to_int\link(arena held) != 0
                    celled := 1
""",r"""                if: seen = 1 && held != 0 && Walk\arena_type_to_int\link(arena held) != 0
                    celled := 1
                if: seen = 1 && held != 0
                    held_type :@ (cast: (@) held)
                    if: Walk\state_slot_to_int_entry\aimed(state (cast: (@@) @held_type)) != 0
                        celled := 1
"""),
(r"""                    # `b[1]` for b :@Body: a pointer holds the address of one Structure, whose neighbours in memory are none of the program's; C would step by the size of the kernel's own record
                    if: base_seen = 1 && state\found != 0 && Walk\state_model_to_ref_lmx\of_type(state state\found 0) != 0
                        return: Walk\state_form_to_int\note(state "an index over a pointer to one Structure" 0)
""",r"""                    # `p[i]` of a pointer to a Structure of the graph: entry i, its null and its length asked in the operation
                    if: Walk\state_slot_to_int_entry\indexed(state slot) != 0
                        entered :@KernelLmx Walk\state_text_text_text_to_ref_lmx\library(state "Records" "owner_index_to_ref_ref" "entry")
                        if: entered = 0
                            return: Walk\state_form_to_int\note(state "an entry of a Structure by its number without the kernel's reader" 0)
                        entry_kept :@KernelLmx state\callee
                        if: LowerOut\text_char_to_int\put(text '(') != 0
                            return: 2
                        state\callee := entered
                        if: Walk\state_slot_text_to_int\named_path(state 0 text) != 0 || LowerOut\text_word_to_int\add(text "((cast: (@KernelLmx) ") != 0
                            return: 2
                        state\callee := entry_kept
                        state\wanted := base
                        state\found := 0
                        Walk\state_to_int\find(state)
                        entry_base :int named()
                        if: entry_base != 0
                            return: entry_base
                        if: LowerOut\text_word_to_int\add(text "), (cast: (longlong) ") != 0
                            return: 2
                        entry_index :int Walk\state_slot_text_to_int\node(state (cast: (@@) holder\storage) text)
                        if: entry_index != 0
                            return: entry_index
                        if: LowerOut\text_word_to_int\add(text "))@)") != 0
                            return: 2
                        return: 0
"""),
(r"""                if: Walk\state_size_to_int\grown(state 1U) != 0
                    return: Walk\state_form_to_int\note(state "depth" "Internal limit: the translator's table for depth has no room here (not a form of the language).")
                at :@WalkType Walk\state_to_ref_type\cell(state)
                kept_callee :@KernelLmx state\callee
                outcome :int Walk\state_slot_out_to_int\type(state (cast: (@@) holder\storage) at)
                given :@KernelLmx at\type
""",r"""                # `type(p[i]@)`: the record that the entry aims at tells its TYPE itself
                if: Walk\state_slot_to_int_entry\value(state asked_slot) != 0
                    entry_typed :@WalkType Walk\state_to_ref_type\cell(state)
                    if: entry_typed = 0
                        return: Walk\state_form_to_int\note(state "depth" "Internal limit: the translator's table for depth has no room here (not a form of the language).")
                    entry_walked :int Walk\state_slot_out_to_int\type(state (cast: (@@) ((cast: (@KernelLmx) asked_slot@))\storage) entry_typed)
                    entry_told :@KernelLmx entry_typed\type
                    state\top := state\top - 1U
                    if: entry_walked != 0 || entry_told = 0
                        return: entry_walked
                    out\sort := Operations\sorts\value
                    out\type := Types\arena_to_ref_lmx\lmx_pointer(arena)
                    state\rule := "type(x) is what the record of x tells (LMX_semantics 13.2)"
                    return: 0
                if: Walk\state_size_to_int\grown(state 1U) != 0
                    return: Walk\state_form_to_int\note(state "depth" "Internal limit: the translator's table for depth has no room here (not a form of the language).")
                at :@WalkType Walk\state_to_ref_type\cell(state)
                kept_callee :@KernelLmx state\callee
                outcome :int Walk\state_slot_out_to_int\type(state (cast: (@@) holder\storage) at)
                given :@KernelLmx at\type
"""),
(r"""                    described_written :int Walk\state_slot_text_to_int\node(state operands text)
""",r"""                    # the entry is the address of the record; its `@` would be the record's value
                    if: Walk\state_slot_to_int_entry\value(state operands) != 0
                        operands := (cast: (@@) ((cast: (@KernelLmx) operands@))\storage)
                    described_written :int Walk\state_slot_text_to_int\node(state operands text)
""")])
edit('interpreter.lm2',[(r"""                if: kind = 0 && more = 0U && Records\value\type_of(record) = Types\arena_to_ref_lmx\lmx_pointer(arena)
""",r"""                if: kind = 0 && more = 0U && (Records\value\type_of(record) = Types\arena_to_ref_lmx\lmx_pointer(arena) || Interpreter\state_type_to_int_entry\aimed(state Records\value\type_of(record)) != 0)
"""),
(r"""                    if: whole = 0
                        return: Interpreter\state_rule_to_int\refuse(state "a dereference of a null pointer")
                    return: Interpreter\state_whole_to_int\slot(state whole)
""",r"""                    if: whole = 0
                        return: Interpreter\state_rule_to_int\refuse(state "a dereference of a null pointer")
                    # a pointer may hold the address of what is no Structure of the arena: its header is not read
                    if: Records\value\type_of(record) != Types\arena_to_ref_lmx\lmx_pointer(arena) && Arena\arena_address\held_value(arena (cast: (@byte) whole)) = 0
                        return: Interpreter\state_rule_to_int\refuse(state "a pointer to what the interpreter holds no record of")
                    return: Interpreter\state_whole_to_int\slot(state whole)
"""),
(r"""        # ARRAYS of a system TYPE or of pointers. A place holds the Array itself, whose elements stand one after another in its storage.""",r"""        state_slot_to_int_entry:
            state :@InterpreterState
            slot :@@
            return: int
            # 1 where the node is `p[i]@`, p a place that points to a Structure of the graph
            value:
                arena :@KernelArena state\arena
                if: Printer\arena_place\field(arena slot) != Printer\field\frame || Names\arena_slot\lookup(arena slot) = 0
                    return: 0
                holder :@KernelLmx (cast: (@KernelLmx) slot@)
                if: length(holder) != 1U || Operations\list_node_to_int\usage(state\list holder) != 3
                    return: 0
                sign :@KernelLmx Operations\list_name_to_ref_lmx\sign(state\list Names\arena_slot\lookup(arena slot))
                if: sign = 0 || Printer\arena_name_word\equals(arena sign "@") = 0
                    return: 0
                under :@@ (cast: (@@) holder\storage)
                label :@KernelLmx Names\arena_slot\lookup(arena under)
                if: Printer\arena_place\field(arena under) != Printer\field\square || label = 0 || Printer\arena_name\composite(arena label) != 0 || length(label) < 2U
                    return: 0
                found :@@ Interpreter\state_name_to_ref_ref\visible(state Names\arena_bytes_count\intern(arena (cast: (@char) label\storage) length(label) - 1U))
                if: found = 0 || found@ = 0
                    return: 0
                return: Interpreter\state_type_to_int_entry\aimed(state Records\value\type_of((cast: (@byte) found@)))
        ---
        # whether a place of this TYPE points to a Structure of the graph, so that `p[i]` is its entry i (LMX_semantics 15.1.1): a bare `@`, or a pointer to a Structure that is no record of the kernel
        state_type_to_int_entry:
            state :@InterpreterState
            type :@KernelLmx
            return: int
            aimed:
                if: type = 0
                    return: 0
                if: type = Types\arena_to_ref_lmx\pointer(state\arena)
                    return: 1
                if: Interpreter\state_type_to_int\pointered(state type) = 0
                    return: 0
                to :@KernelTypeFields (cast: (@KernelTypeFields) type\storage)
                model :@KernelLmx (cast: (@KernelLmx) (to\target)@)
                if: model = 0 || Walk\arena_type_to_int\structure(state\arena model) = 0 || Walk\arena_type_to_int\pointer(state\arena model) != 0
                    return: 0
                return: (cast: (int) (Interpreter\state_type_to_ref_lmx_record\standing(state model) = 0 && Interpreter\state_type_to_ref_lmx_record\registered(state model) = 0))
        ---
        # ARRAYS of a system TYPE or of pointers. A place holds the Array itself, whose elements stand one after another in its storage."""),
(r"""                if: described = 0
                    flow :int Interpreter\state_slot_to_int\computed(state cells)
                    if: flow != Interpreter\flows\next
                        return: flow
                    described := state\answer\type
""",r"""                # `type(p[i]@)`: the record that the entry aims at tells its TYPE itself
                if: described = 0 && Interpreter\state_slot_to_int_entry\value(state cells) != 0
                    entered :int Interpreter\state_slot_to_int\element(state (cast: (@@) ((cast: (@KernelLmx) cells[0]))\storage))
                    if: entered != Interpreter\flows\next
                        return: entered
                    entry :@ ((cast: (@@) state\target))[0]
                    if: entry = 0
                        return: Interpreter\state_rule_to_int\refuse(state "a dereference of a null pointer")
                    if: Arena\arena_address\held_value(arena (cast: (@byte) entry)) = 0
                        return: Interpreter\state_rule_to_int\refuse(state "a pointer to what the interpreter holds no record of")
                    described := Records\value\type_of((cast: (@byte) entry))
                if: described = 0
                    flow :int Interpreter\state_slot_to_int\computed(state cells)
                    if: flow != Interpreter\flows\next
                        return: flow
                    described := state\answer\type
""")])
