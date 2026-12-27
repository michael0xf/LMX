# apply.py KERNELFOLDER: `p[i]` of a pointer to a Structure is its entry i (README.md; over the ten parts of 225, in the place of ../pointer-index's refusal). Exact text, each once.
import sys
D=sys.argv[1]+'/'
def edit(f,pairs):
    t=open(D+f,encoding='utf-8').read()
    for a,b in pairs:
        if t.count(a)!=1: sys.exit('%s: %d times: %s'%(f,t.count(a),a[:120]))
        t=t.replace(a,b)
    open(D+f,'w',encoding='utf-8').write(t)
edit('layout.lm2',[(r"""            stated_beside :int
""",r"""            stated_beside :int
            # 1 while the text of `p[i]` is written as the head of a path: the Structure that the entry is
            entry_through :int
""")])
edit('records.lm2',[(r"""        owner_index_to_ref:
            owner :@KernelLmx
            index :size_t
            return: @
""",r"""        # ENTRY i OF THE STRUCTURE THAT A POINTER HOLDS, `p[i]` (LMX_semantics 15.1.1: «A Structure serves as a sequence of `@` entries through ordinary length and indexing»): the slot, read from the
        # header each time, for the table of the entries moves when the Structure grows. A null pointer and an index beyond length fail here, by words
        owner_entry_to_ref_ref:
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
        # the Structure that entry i is, for a step beyond it, `p[i]\x`
        owner_entry_to_ref_lmx:
            owner :@KernelLmx
            index :longlong
            return: @KernelLmx
            structured:
                slot :@@ Records\owner_entry_to_ref_ref\entry(owner index)
                if: slot@ = 0
                    Platform\text\abort("a dereference of a null pointer")
                if: Records\value\type_of((cast: (@byte) slot@)) != Types\arena_to_ref_lmx\structure(Thread\item_to_ref_KernelArena\arena(Thread\ref_lmx\current()))
                    Platform\text\abort("the entry that the index takes is a scalar: it has no fields")
                return: (cast: (@KernelLmx) slot@)
            ---
        owner_index_to_ref:
            owner :@KernelLmx
            index :size_t
            return: @
""")])
edit('walk.lm2',[(r"""                    return: "Names\\structure_bytes_count_kept_to_ref_ref"
""",r"""                    return: "Names\\structure_bytes_count_kept_to_ref_ref"
                if: at = 32U
                    return: "Records\\owner_entry_to_ref_ref"
                if: at = 33U
                    return: "Records\\owner_entry_to_ref_lmx"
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
            # 1 where the node is `p[i]` and what is known when the program is translated, the Structure of p and a written i, says that the entry is no Structure or that there is none
            scalar:
                arena :@KernelArena state\arena
                if: Walk\state_slot_to_int_entry\indexed(state slot) = 0
                    return: 0
                index :@@ (cast: (@@) ((cast: (@KernelLmx) slot@))\storage)
                digits :@KernelLmx Names\arena_slot\lookup(arena index)
                if: Printer\arena_place\field(arena index) != Printer\field\literal || digits = 0 || length(digits) = 0U || length(digits) > 9U
                    return: 0
                number :size_t 0U
                at :size_t 0U
                while: at < length(digits)
                    digit :char (cast: (@char) digits\storage)[at]
                    if: digit < '0' || digit > '9'
                        return: 0
                    number := number * 10U + (cast: (size_t) (digit - '0'))
                    at := at + 1U
                label :@KernelLmx Names\arena_slot\lookup(arena slot)
                kept_wanted :@KernelLmx state\wanted
                kept_found :@KernelLmx state\found
                model :@KernelLmx 0
                state\wanted := Names\arena_bytes_count\intern(arena (cast: (@char) label\storage) length(label) - 1U)
                state\found := 0
                if: state\wanted != 0 && Walk\state_to_int\find(state) = 1 && state\found != 0
                    model := Walk\state_model_to_ref_lmx\of_type(state state\found 0)
                state\wanted := kept_wanted
                state\found := kept_found
                if: model = 0
                    return: 0
                if: number >= length(model)
                    return: 1
                stands :int Printer\arena_place\field(arena (cast: (@@) model\storage) + number)
                return: (cast: (int) (stands = Printer\field\record || stands = Printer\field\declaration))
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
        # the same asked of the holder of the `@`, whose name goes by its address
        state_holder_to_int_entry:
            state :@WalkState
            holder :@KernelLmx
            return: int
            value:
                if: state\flat = 0 || holder = 0 || length(holder) != 1U || Operations\list_node_to_int\usage(state\ops holder) != 3
                    return: 0
                name :@KernelLmx Names\arena_address\lookup(state\arena (cast: (@) holder))
                if: name = 0
                    return: 0
                sign :@KernelLmx Operations\list_name_to_ref_lmx\sign(state\ops name)
                if: sign = 0 || Walk\lmx_text_to_int\among(sign "@") = 0
                    return: 0
                return: Walk\state_slot_to_int_entry\indexed(state (cast: (@@) holder\storage))
        ---
        state_slot_text_to_int_entry:
            state :@WalkState
            slot :@@
            text :@LowerText
            return: int
            # the slot of the entry `p[i]`: `(entry((cast: (@KernelLmx) p), (cast: (longlong) i)))`; 0 written, 1 refused, 2 no memory
            slot_of:
                arena :@KernelArena state\arena
                holder :@KernelLmx (cast: (@KernelLmx) slot@)
                label :@KernelLmx Names\arena_slot\lookup(arena slot)
                entered :@KernelLmx Walk\state_text_text_text_to_ref_lmx\library(state "Records" "owner_entry_to_ref_ref" "entry")
                if: state\entry_through != 0
                    entered := Walk\state_text_text_text_to_ref_lmx\library(state "Records" "owner_entry_to_ref_lmx" "structured")
                state\entry_through := 0
                if: entered = 0 || label = 0
                    return: Walk\state_form_to_int\note(state "an entry of a Structure by its number without the kernel's reader" 0)
                kept_to :@KernelLmx state\callee
                if: LowerOut\text_char_to_int\put(text '(') != 0
                    return: 2
                state\callee := entered
                if: Walk\state_slot_text_to_int\named_path(state 0 text) != 0 || LowerOut\text_word_to_int\add(text "((cast: (@KernelLmx) ") != 0
                    return: 2
                state\callee := kept_to
                state\wanted := Names\arena_bytes_count\intern(arena (cast: (@char) label\storage) length(label) - 1U)
                state\found := 0
                Walk\state_to_int\find(state)
                based :int Walk\state_slot_text_to_int\named(state slot text)
                if: based != 0
                    return: based
                if: LowerOut\text_word_to_int\add(text "), (cast: (longlong) ") != 0
                    return: 2
                index :int Walk\state_slot_text_to_int\node(state (cast: (@@) holder\storage) text)
                if: index != 0
                    return: index
                if: LowerOut\text_word_to_int\add(text ")))") != 0
                    return: 2
                return: 0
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
                        entry_text :int Walk\state_slot_text_to_int_entry\slot_of(state slot text)
                        if: entry_text != 0
                            return: entry_text
                        return: (cast: (int) (LowerOut\text_char_to_int\put(text '@') != 0)) * 2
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
"""),
(r"""        state_holder_type_text_to_int_stated:
            state :@WalkState
            holder :@KernelLmx
            type :@KernelLmx
            text :@LowerText
            return: int
            # `((cast: (@T) valued(step(X, "name", N, the kept find), "name", N, "T", @lm_statedK, @lm_statedK_as)))@`, X the Structure that the steps before the last one find: 0 written, 1 refused, 2 no memory
            written:
                arena :@KernelArena state\arena
                cells :@@ (cast: (@@) holder\storage)
                name :@KernelLmx Names\arena_slot\lookup(arena cells + (length(holder) - 1U))
                spelling :@KernelLmx Types\arena_type_to_ref_lmx\system_name(arena type)
                search :@KernelLmx Walk\state_text_text_text_to_ref_lmx\library(state "Names" "slot_bytes_count_spelled_place_kept_to_ref" "valued")
                if: state\stated_beside != 0
                    search := Walk\state_text_text_text_to_ref_lmx\library(state "Names" "slot_bytes_count_spelled_place_kept_to_ref" "valued_beside")
                state\stated_beside := 0
                if: search = 0 || name = 0 || spelling = 0
                    return: Walk\state_form_to_int\note(state "a step by name without the kernel's search" 0)
                if: state\heads = 0
                    state\heads := LowerOut\to_ref_text\new()
                if: state\heads = 0
                    return: 2
                state\stated_serial := state\stated_serial + 1U
                serial :size_t state\stated_serial
                if: LowerOut\text_word_to_int\add(state\heads "    lm_stated") != 0 || LowerOut\text_number_to_int\write(state\heads serial) != 0 || LowerOut\text_word_to_int\add(state\heads " :") != 0 || LowerOut\text_lmx_to_int\add(state\heads spelling) != 0 || LowerOut\text_word_to_int\add(state\heads " 0\n") != 0
                    return: 2
                if: LowerOut\text_word_to_int\add(state\heads "    lm_stated") != 0 || LowerOut\text_number_to_int\write(state\heads serial) != 0 || LowerOut\text_word_to_int\add(state\heads "_as :@ 0\n") != 0
                    return: 2
                if: LowerOut\text_word_to_int\add(text "((cast: (@") != 0 || LowerOut\text_lmx_to_int\add(text spelling) != 0 || LowerOut\text_word_to_int\add(text ") ") != 0
                    return: 2
                kept_to :@KernelLmx state\callee
                state\callee := search
                if: Walk\state_slot_text_to_int\named_path(state 0 text) != 0 || LowerOut\text_char_to_int\put(text '(') != 0
                    return: 2
                state\callee := kept_to
                begun :int Walk\state_name_word_text_to_int_kept\begun(state name "step" text)
                if: begun != 0
                    return: begun
                state\stated_steps := length(holder) - 1U
                before :int Walk\state_unknown_path_to_int\written(state holder text)
                state\stated_steps := 0U
                if: before != 0
                    return: before
                if: Walk\state_name_word_text_to_int_kept\ended(state name "step" text) != 0
                    return: 2
                if: LowerOut\text_word_to_int\add(text ", \"") != 0 || LowerOut\text_lmx_to_int\add(text name) != 0 || LowerOut\text_word_to_int\add(text "\", ") != 0 || LowerOut\text_number_to_int\write(text length(name)) != 0 || LowerOut\text_word_to_int\add(text "U, \"") != 0 || LowerOut\text_lmx_to_int\add(text spelling) != 0 || LowerOut\text_word_to_int\add(text "\", (cast: (@) @lm_stated") != 0 || LowerOut\text_number_to_int\write(text serial) != 0 || LowerOut\text_word_to_int\add(text "), @lm_stated") != 0 || LowerOut\text_number_to_int\write(text serial) != 0 || LowerOut\text_word_to_int\add(text "_as)))@") != 0
                    return: 2
                return: 0
""",r"""        state_holder_type_text_to_int_stated:
            state :@WalkState
            holder :@KernelLmx
            type :@KernelLmx
            text :@LowerText
            return: int
            # `((cast: (@T) valued(step(X, "name", N, the kept find), "name", N, "T", @lm_statedK, @lm_statedK_as)))@`, X the Structure that the steps before the last one find: 0 written, 1 refused, 2 no memory
            written:
                arena :@KernelArena state\arena
                cells :@@ (cast: (@@) holder\storage)
                name :@KernelLmx Names\arena_slot\lookup(arena cells + (length(holder) - 1U))
                # the words of a refusal name the pointer, without the bracket of its index
                if: name != 0 && Walk\state_holder_to_int_entry\value(state holder) != 0
                    name := Names\arena_bytes_count\intern(arena (cast: (@char) name\storage) length(name) - 1U)
                spelling :@KernelLmx Types\arena_type_to_ref_lmx\system_name(arena type)
                search :@KernelLmx Walk\state_text_text_text_to_ref_lmx\library(state "Names" "slot_bytes_count_spelled_place_kept_to_ref" "valued")
                if: state\stated_beside != 0
                    search := Walk\state_text_text_text_to_ref_lmx\library(state "Names" "slot_bytes_count_spelled_place_kept_to_ref" "valued_beside")
                state\stated_beside := 0
                if: search = 0 || name = 0 || spelling = 0
                    return: Walk\state_form_to_int\note(state "a step by name without the kernel's search" 0)
                if: state\heads = 0
                    state\heads := LowerOut\to_ref_text\new()
                if: state\heads = 0
                    return: 2
                state\stated_serial := state\stated_serial + 1U
                serial :size_t state\stated_serial
                if: LowerOut\text_word_to_int\add(state\heads "    lm_stated") != 0 || LowerOut\text_number_to_int\write(state\heads serial) != 0 || LowerOut\text_word_to_int\add(state\heads " :") != 0 || LowerOut\text_lmx_to_int\add(state\heads spelling) != 0 || LowerOut\text_word_to_int\add(state\heads " 0\n") != 0
                    return: 2
                if: LowerOut\text_word_to_int\add(state\heads "    lm_stated") != 0 || LowerOut\text_number_to_int\write(state\heads serial) != 0 || LowerOut\text_word_to_int\add(state\heads "_as :@ 0\n") != 0
                    return: 2
                if: LowerOut\text_word_to_int\add(text "((cast: (@") != 0 || LowerOut\text_lmx_to_int\add(text spelling) != 0 || LowerOut\text_word_to_int\add(text ") ") != 0
                    return: 2
                kept_to :@KernelLmx state\callee
                state\callee := search
                if: Walk\state_slot_text_to_int\named_path(state 0 text) != 0 || LowerOut\text_char_to_int\put(text '(') != 0
                    return: 2
                state\callee := kept_to
                if: Walk\state_holder_to_int_entry\value(state holder) != 0
                    entry_of :int Walk\state_slot_text_to_int_entry\slot_of(state (cast: (@@) holder\storage) text)
                    if: entry_of != 0
                        return: entry_of
                else:
                    begun :int Walk\state_name_word_text_to_int_kept\begun(state name "step" text)
                    if: begun != 0
                        return: begun
                    state\stated_steps := length(holder) - 1U
                    before :int Walk\state_unknown_path_to_int\written(state holder text)
                    state\stated_steps := 0U
                    if: before != 0
                        return: before
                    if: Walk\state_name_word_text_to_int_kept\ended(state name "step" text) != 0
                        return: 2
                if: LowerOut\text_word_to_int\add(text ", \"") != 0 || LowerOut\text_lmx_to_int\add(text name) != 0 || LowerOut\text_word_to_int\add(text "\", ") != 0 || LowerOut\text_number_to_int\write(text length(name)) != 0 || LowerOut\text_word_to_int\add(text "U, \"") != 0 || LowerOut\text_lmx_to_int\add(text spelling) != 0 || LowerOut\text_word_to_int\add(text "\", (cast: (@) @lm_stated") != 0 || LowerOut\text_number_to_int\write(text serial) != 0 || LowerOut\text_word_to_int\add(text "), @lm_stated") != 0 || LowerOut\text_number_to_int\write(text serial) != 0 || LowerOut\text_word_to_int\add(text "_as)))@") != 0
                    return: 2
                return: 0
"""),
(r"""        state_holder_text_to_int_beside:
            state :@WalkState
            holder :@KernelLmx
            text :@LowerText
            return: int
            # `compared(step(X, "name", N, the kept find), "name", N, sign, whole, real, written_real)`, the sign turned where the literal stands first
            written:
                arena :@KernelArena state\arena
                cells :@@ (cast: (@@) holder\storage)
                sign_name :@KernelLmx Names\arena_address\lookup(arena (cast: (@) holder))
                path_at :size_t 0U
                if: Printer\arena_place\field(arena cells) != Printer\field\frame
                    path_at := 1U
                path :@KernelLmx (cast: (@KernelLmx) cells[path_at])
                literal :@@ cells + (1U - path_at)
                sign :int 0
                if: Walk\lmx_text_to_int\among(sign_name "!=") != 0
                    sign := 1
                if: Walk\lmx_text_to_int\among(sign_name "<") != 0
                    sign := 2 + (cast: (int) path_at)
                if: Walk\lmx_text_to_int\among(sign_name ">") != 0
                    sign := 3 - (cast: (int) path_at)
                if: Walk\lmx_text_to_int\among(sign_name "<=") != 0
                    sign := 4 + (cast: (int) path_at)
                if: Walk\lmx_text_to_int\among(sign_name ">=") != 0
                    sign := 5 - (cast: (int) path_at)
                name :@KernelLmx Names\arena_slot\lookup(arena (cast: (@@) path\storage) + (length(path) - 1U))
                search :@KernelLmx Walk\state_text_text_text_to_ref_lmx\library(state "Names" "slot_bytes_count_sign_literal_to_int" "compared")
                if: search = 0 || name = 0
                    return: Walk\state_form_to_int\note(state "a step by name without the kernel's search" 0)
                # a literal written with a point or an exponent is a floating one
                real :int 0
                if: Printer\arena_place\field(arena literal) = Printer\field\literal
                    word :@KernelLmx Names\arena_slot\lookup(arena literal)
                    if: word != 0 && length(word) > 0U && (cast: (@char) word\storage)[0] >= '0' && (cast: (@char) word\storage)[0] <= '9'
                        letters :@char (cast: (@char) word\storage)
                        hex :int (cast: (int) (length(word) > 1U && (letters[1] = 'x' || letters[1] = 'X')))
                        at :size_t 0U
                        while: at < length(word)
                            if: letters[at] = '.' || (hex = 0 && (letters[at] = 'e' || letters[at] = 'E'))
                                real := 1
                            at := at + 1U
                kept_to :@KernelLmx state\callee
                state\callee := search
                if: Walk\state_slot_text_to_int\named_path(state 0 text) != 0 || LowerOut\text_char_to_int\put(text '(') != 0
                    return: 2
                state\callee := kept_to
                begun :int Walk\state_name_word_text_to_int_kept\begun(state name "step" text)
                if: begun != 0
                    return: begun
                state\stated_steps := length(path) - 1U
                before :int Walk\state_unknown_path_to_int\written(state path text)
                state\stated_steps := 0U
                if: before != 0
                    return: before
                if: Walk\state_name_word_text_to_int_kept\ended(state name "step" text) != 0
                    return: 2
                if: LowerOut\text_word_to_int\add(text ", \"") != 0 || LowerOut\text_lmx_to_int\add(text name) != 0 || LowerOut\text_word_to_int\add(text "\", ") != 0 || LowerOut\text_number_to_int\write(text length(name)) != 0 || LowerOut\text_word_to_int\add(text "U, ") != 0 || LowerOut\text_number_to_int\write(text (cast: (size_t) sign)) != 0
                    return: 2
                turn :int 0
                while: turn < 2
                    if: LowerOut\text_word_to_int\add(text ", (cast: (") != 0
                        return: 2
                    if: turn = 0 && LowerOut\text_word_to_int\add(text "longlong) ") != 0
                        return: 2
                    if: turn = 1 && LowerOut\text_word_to_int\add(text "ldouble) ") != 0
                        return: 2
                    if: Printer\arena_place\field(arena literal) = Printer\field\literal
                        given :int Walk\state_slot_text_to_int\node(state literal text)
                        if: given != 0
                            return: given
                    else:
                        if: LowerOut\text_char_to_int\put(text '0') != 0
                            return: 2
                    if: LowerOut\text_char_to_int\put(text ')') != 0
                        return: 2
                    turn := turn + 1
                if: LowerOut\text_word_to_int\add(text ", ") != 0 || LowerOut\text_number_to_int\write(text (cast: (size_t) real)) != 0 || LowerOut\text_char_to_int\put(text ')') != 0
                    return: 2
                return: 0
""",r"""        state_holder_text_to_int_beside:
            state :@WalkState
            holder :@KernelLmx
            text :@LowerText
            return: int
            # `compared(step(X, "name", N, the kept find), "name", N, sign, whole, real, written_real)`, the sign turned where the literal stands first
            written:
                arena :@KernelArena state\arena
                cells :@@ (cast: (@@) holder\storage)
                sign_name :@KernelLmx Names\arena_address\lookup(arena (cast: (@) holder))
                path_at :size_t 0U
                if: Printer\arena_place\field(arena cells) != Printer\field\frame
                    path_at := 1U
                path :@KernelLmx (cast: (@KernelLmx) cells[path_at])
                literal :@@ cells + (1U - path_at)
                sign :int 0
                if: Walk\lmx_text_to_int\among(sign_name "!=") != 0
                    sign := 1
                if: Walk\lmx_text_to_int\among(sign_name "<") != 0
                    sign := 2 + (cast: (int) path_at)
                if: Walk\lmx_text_to_int\among(sign_name ">") != 0
                    sign := 3 - (cast: (int) path_at)
                if: Walk\lmx_text_to_int\among(sign_name "<=") != 0
                    sign := 4 + (cast: (int) path_at)
                if: Walk\lmx_text_to_int\among(sign_name ">=") != 0
                    sign := 5 - (cast: (int) path_at)
                name :@KernelLmx Names\arena_slot\lookup(arena (cast: (@@) path\storage) + (length(path) - 1U))
                # the words of a refusal name the pointer, without the bracket of its index
                if: name != 0 && Walk\state_holder_to_int_entry\value(state path) != 0
                    name := Names\arena_bytes_count\intern(arena (cast: (@char) name\storage) length(name) - 1U)
                search :@KernelLmx Walk\state_text_text_text_to_ref_lmx\library(state "Names" "slot_bytes_count_sign_literal_to_int" "compared")
                if: search = 0 || name = 0
                    return: Walk\state_form_to_int\note(state "a step by name without the kernel's search" 0)
                # a literal written with a point or an exponent is a floating one
                real :int 0
                if: Printer\arena_place\field(arena literal) = Printer\field\literal
                    word :@KernelLmx Names\arena_slot\lookup(arena literal)
                    if: word != 0 && length(word) > 0U && (cast: (@char) word\storage)[0] >= '0' && (cast: (@char) word\storage)[0] <= '9'
                        letters :@char (cast: (@char) word\storage)
                        hex :int (cast: (int) (length(word) > 1U && (letters[1] = 'x' || letters[1] = 'X')))
                        at :size_t 0U
                        while: at < length(word)
                            if: letters[at] = '.' || (hex = 0 && (letters[at] = 'e' || letters[at] = 'E'))
                                real := 1
                            at := at + 1U
                kept_to :@KernelLmx state\callee
                state\callee := search
                if: Walk\state_slot_text_to_int\named_path(state 0 text) != 0 || LowerOut\text_char_to_int\put(text '(') != 0
                    return: 2
                state\callee := kept_to
                if: Walk\state_holder_to_int_entry\value(state path) != 0
                    entry_of :int Walk\state_slot_text_to_int_entry\slot_of(state (cast: (@@) path\storage) text)
                    if: entry_of != 0
                        return: entry_of
                else:
                    begun :int Walk\state_name_word_text_to_int_kept\begun(state name "step" text)
                    if: begun != 0
                        return: begun
                    state\stated_steps := length(path) - 1U
                    before :int Walk\state_unknown_path_to_int\written(state path text)
                    state\stated_steps := 0U
                    if: before != 0
                        return: before
                    if: Walk\state_name_word_text_to_int_kept\ended(state name "step" text) != 0
                        return: 2
                if: LowerOut\text_word_to_int\add(text ", \"") != 0 || LowerOut\text_lmx_to_int\add(text name) != 0 || LowerOut\text_word_to_int\add(text "\", ") != 0 || LowerOut\text_number_to_int\write(text length(name)) != 0 || LowerOut\text_word_to_int\add(text "U, ") != 0 || LowerOut\text_number_to_int\write(text (cast: (size_t) sign)) != 0
                    return: 2
                turn :int 0
                while: turn < 2
                    if: LowerOut\text_word_to_int\add(text ", (cast: (") != 0
                        return: 2
                    if: turn = 0 && LowerOut\text_word_to_int\add(text "longlong) ") != 0
                        return: 2
                    if: turn = 1 && LowerOut\text_word_to_int\add(text "ldouble) ") != 0
                        return: 2
                    if: Printer\arena_place\field(arena literal) = Printer\field\literal
                        given :int Walk\state_slot_text_to_int\node(state literal text)
                        if: given != 0
                            return: given
                    else:
                        if: LowerOut\text_char_to_int\put(text '0') != 0
                            return: 2
                    if: LowerOut\text_char_to_int\put(text ')') != 0
                        return: 2
                    turn := turn + 1
                if: LowerOut\text_word_to_int\add(text ", ") != 0 || LowerOut\text_number_to_int\write(text (cast: (size_t) real)) != 0 || LowerOut\text_char_to_int\put(text ')') != 0
                    return: 2
                return: 0
"""),
(r"""                if: Walk\state_unknown_path_to_int\named(state holder) = 0
                    return: 0
                return: Walk\state_holder_type_to_int_stated\kept(state holder type)
""",r"""                if: Walk\state_unknown_path_to_int\named(state holder) = 0 && Walk\state_holder_to_int_entry\value(state holder) = 0
                    return: 0
                return: Walk\state_holder_type_to_int_stated\kept(state holder type)
"""),
(r"""                # a field found by name while the program runs takes the TYPE of this place; its own TYPE is asked there, by the table of the actor
""",r"""                if: Walk\state_slot_to_int_entry\value(state value) != 0 && Walk\state_holder_type_to_int_stated\taken(state (cast: (@KernelLmx) value@) into) != 0
                    return: 1
                # a field found by name while the program runs takes the TYPE of this place; its own TYPE is asked there, by the table of the actor
"""),
(r"""        state_holder_left_right_to_int_beside:
            state :@WalkState
            holder :@KernelLmx
            left :@WalkType
            right :@WalkType
            kind :int
            return: int
            # which operand is such a path: 1 the left, 2 the right, 3 both, 0 none
            found:
                arena :@KernelArena state\arena
                cells :@@ (cast: (@@) holder\storage)
                link :@KernelLmx Types\arena_to_ref_lmx\lmx_pointer(arena)
                sides :int 0
                if: state\flat = 0 || (left\type != link && right\type != link)
                    return: 0
                at :size_t 0U
                while: at < 2U
                    side_type :@KernelLmx left\type
                    if: at = 1U
                        side_type := right\type
                    if: side_type = link && Printer\arena_place\field(arena cells + at) = Printer\field\frame && Printer\arena_name_word\equals(arena Names\arena_slot\lookup(arena cells + at) "\\") != 0 && Walk\state_unknown_path_to_int\named(state (cast: (@KernelLmx) cells[at])) != 0
                        sides := sides + 1 + (cast: (int) at)
                    at := at + 1U
                return: sides
            # 0 nothing to do; 1 the operand has its TYPE now; 2 the comparison with a literal is kept for the kernel; 3 nothing states a TYPE
            resolved:
                arena :@KernelArena state\arena
                if: kind = Operations\kinds\assignment
                    return: 0
                sides :int found()
                if: sides = 0
                    return: 0
                if: sides = 3
                    return: 3
                cells :@@ (cast: (@@) holder\storage)
                other :@WalkType right
                mine :@WalkType left
                path_at :size_t 0U
                if: sides = 2
                    other := left
                    mine := right
                    path_at := 1U
                other_cell :@@ cells + (1U - path_at)
                literal :int (cast: (int) (Printer\arena_place\field(arena other_cell) = Printer\field\literal))
                if: kind = Operations\kinds\comparison && (literal != 0 || Walk\lmx_text_to_int\among(Names\arena_slot\lookup(arena other_cell) "nil") != 0)
                    if: Walk\state_holder_type_to_int_stated\kept(state holder Types\arena_to_ref_lmx\lmx_pointer(arena)) = 0
                        return: 3
                    return: 2
                if: literal != 0 || other\type = 0
                    return: 3
                if: Walk\arena_type_to_int\pointer(arena other\type) != 0 || Walk\arena_type_to_int\link(arena other\type) != 0
                    return: 0
                if: Walk\state_holder_type_to_int_stated\taken(state (cast: (@KernelLmx) cells[path_at]) other\type) = 0
                    return: 3
                if: Walk\state_holder_type_to_int_stated\kept(state (cast: (@KernelLmx) (cells + path_at)) other\type) = 0
                    return: 3
                mine\type := other\type
                return: 1
""",r"""        state_holder_left_right_to_int_beside:
            state :@WalkState
            holder :@KernelLmx
            left :@WalkType
            right :@WalkType
            kind :int
            return: int
            # which operand is such a path: 1 the left, 2 the right, 3 both, 0 none
            found:
                arena :@KernelArena state\arena
                cells :@@ (cast: (@@) holder\storage)
                link :@KernelLmx Types\arena_to_ref_lmx\lmx_pointer(arena)
                sides :int 0
                if: state\flat = 0 || (left\type != link && right\type != link)
                    return: 0
                at :size_t 0U
                while: at < 2U
                    side_type :@KernelLmx left\type
                    if: at = 1U
                        side_type := right\type
                    if: side_type = link && Printer\arena_place\field(arena cells + at) = Printer\field\frame && Printer\arena_name_word\equals(arena Names\arena_slot\lookup(arena cells + at) "\\") != 0 && Walk\state_unknown_path_to_int\named(state (cast: (@KernelLmx) cells[at])) != 0
                        sides := sides + 1 + (cast: (int) at)
                    if: side_type = link && Walk\state_slot_to_int_entry\value(state cells + at) != 0
                        sides := sides + 1 + (cast: (int) at)
                    at := at + 1U
                return: sides
            # 0 nothing to do; 1 the operand has its TYPE now; 2 the comparison with a literal is kept for the kernel; 3 nothing states a TYPE
            resolved:
                arena :@KernelArena state\arena
                if: kind = Operations\kinds\assignment
                    return: 0
                sides :int found()
                if: sides = 0
                    return: 0
                if: sides = 3
                    return: 3
                cells :@@ (cast: (@@) holder\storage)
                other :@WalkType right
                mine :@WalkType left
                path_at :size_t 0U
                if: sides = 2
                    other := left
                    mine := right
                    path_at := 1U
                other_cell :@@ cells + (1U - path_at)
                literal :int (cast: (int) (Printer\arena_place\field(arena other_cell) = Printer\field\literal))
                if: kind = Operations\kinds\comparison && (literal != 0 || Walk\lmx_text_to_int\among(Names\arena_slot\lookup(arena other_cell) "nil") != 0)
                    if: Walk\state_holder_type_to_int_stated\kept(state holder Types\arena_to_ref_lmx\lmx_pointer(arena)) = 0
                        return: 3
                    return: 2
                if: literal != 0 || other\type = 0
                    return: 3
                if: Walk\arena_type_to_int\pointer(arena other\type) != 0 || Walk\arena_type_to_int\link(arena other\type) != 0
                    return: 0
                if: Walk\state_holder_type_to_int_stated\taken(state (cast: (@KernelLmx) cells[path_at]) other\type) = 0
                    return: 3
                if: Walk\state_holder_type_to_int_stated\kept(state (cast: (@KernelLmx) (cells + path_at)) other\type) = 0
                    return: 3
                mine\type := other\type
                return: 1
"""),
(r"""            suffix:
                arena :@KernelArena state\arena
                holder :@KernelLmx (cast: (@KernelLmx) slot@)
                name :@KernelLmx Names\arena_slot\lookup(arena slot)
                row :@ExpressionSign Operations\list_name_to_ref_sign\row(state\ops name)
                kind :int row\kind
                if: kind != Operations\kinds\address && kind != Operations\kinds\increment
                    return: Walk\state_form_to_int\note(state "sign" "This operator sign in a prefix or suffix position is not written yet.")
                if: Walk\state_size_to_int\grown(state 1U) != 0
                    return: Walk\state_form_to_int\note(state "depth" "Internal limit: the translator's table for depth has no room here (not a form of the language).")
""",r"""            suffix:
                arena :@KernelArena state\arena
                holder :@KernelLmx (cast: (@KernelLmx) slot@)
                name :@KernelLmx Names\arena_slot\lookup(arena slot)
                row :@ExpressionSign Operations\list_name_to_ref_sign\row(state\ops name)
                kind :int row\kind
                if: kind != Operations\kinds\address && kind != Operations\kinds\increment
                    return: Walk\state_form_to_int\note(state "sign" "This operator sign in a prefix or suffix position is not written yet.")
                if: Walk\state_size_to_int\grown(state 1U) != 0
                    return: Walk\state_form_to_int\note(state "depth" "Internal limit: the translator's table for depth has no room here (not a form of the language).")
                if: Walk\state_slot_to_int_entry\value(state slot) != 0
                    entry_at :@WalkType Walk\state_to_ref_type\cell(state)
                    entry_seen :int Walk\state_slot_out_to_int\type(state (cast: (@@) holder\storage) entry_at)
                    entry_type :@KernelLmx entry_at\type
                    state\top := state\top - 1U
                    if: entry_seen != 0 || entry_type = 0
                        return: entry_seen
                    out\sort := Operations\sorts\value
                    out\type := Walk\state_holder_to_ref_lmx_stated\type(state holder)
                    if: out\type = 0
                        out\type := Types\arena_to_ref_lmx\lmx_pointer(arena)
                    state\rule := "an entry's own value is of the TYPE its record holds; the place of the read states what is taken"
                    return: 0
"""),
(r"""            suffix:
                arena :@KernelArena state\arena
                holder :@KernelLmx (cast: (@KernelLmx) slot@)
                sign :@KernelLmx Operations\list_name_to_ref_lmx\sign(state\ops Names\arena_slot\lookup(arena slot))
                above :@@ (cast: (@@) holder\storage)
                outcome :int 0
                if: state\flat != 0 && Walk\lmx_text_to_int\among(sign "++ --") != 0 && Walk\state_slot_text_to_int\empty_target(state above text) != 0
                    return: 1
""",r"""            suffix:
                arena :@KernelArena state\arena
                holder :@KernelLmx (cast: (@KernelLmx) slot@)
                sign :@KernelLmx Operations\list_name_to_ref_lmx\sign(state\ops Names\arena_slot\lookup(arena slot))
                above :@@ (cast: (@@) holder\storage)
                outcome :int 0
                if: state\flat != 0 && Walk\lmx_text_to_int\among(sign "++ --") != 0 && Walk\state_slot_text_to_int\empty_target(state above text) != 0
                    return: 1
                if: Walk\state_slot_to_int_entry\value(state slot) != 0
                    entry_as :@KernelLmx Walk\state_holder_to_ref_lmx_stated\type(state holder)
                    if: entry_as = 0
                        return: Walk\state_form_to_int\note(state "nothing states the TYPE of the value that an entry of a Structure holds: take it into a declared place first" 0)
                    state\stated_beside := (cast: (int) (Walk\state_holder_to_ref_lmx_stated\type(state (cast: (@KernelLmx) slot)) != 0))
                    return: Walk\state_holder_type_text_to_int_stated\written(state holder entry_as text)
"""),
(r"""                at :size_t 0U
                while: at < length(holder)
                    if: Printer\arena_place\field(arena operands + at) != Printer\field\atom
                        return: 0
                    at := at + 1U
                # exactly where the walk has refused it before""",r"""                # `p[i]\x`: the entry is the head, and what it holds is found out while running
                headed :int Walk\state_slot_to_int_entry\indexed(state operands)
                at :size_t 0U
                if: headed != 0
                    at := 1U
                while: at < length(holder)
                    if: Printer\arena_place\field(arena operands + at) != Printer\field\atom
                        return: 0
                    at := at + 1U
                if: headed != 0
                    return: 1
                # exactly where the walk has refused it before"""),
(r"""                if: LowerOut\text_word_to_int\add(text "(cast: (@KernelLmx) ") != 0
                    return: 2
                headed :int Walk\state_slot_text_to_int\node(state operands text)
""",r"""                if: LowerOut\text_word_to_int\add(text "(cast: (@KernelLmx) ") != 0
                    return: 2
                headed :int 0
                if: Walk\state_slot_to_int_entry\indexed(state operands) != 0
                    state\entry_through := 1
                    headed := Walk\state_slot_text_to_int_entry\slot_of(state operands text)
                else:
                    headed := Walk\state_slot_text_to_int\node(state operands text)
"""),
(r"""                    state\pathtype := Types\arena_to_ref_lmx\lmx_pointer(arena)
                    stated_here :@KernelLmx""",r"""                    if: Walk\state_slot_to_int_entry\scalar(state operands) != 0
                        return: Walk\state_rule_to_int\refuse(state "the entry that the index takes is a scalar: it has no fields")
                    state\pathtype := Types\arena_to_ref_lmx\lmx_pointer(arena)
                    stated_here :@KernelLmx""")])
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
                return: Interpreter\state_slot_to_int_entry\indexed(state (cast: (@@) holder\storage))
            # 1 where the node is `p[i]` of such a place
            indexed:
                arena :@KernelArena state\arena
                label :@KernelLmx Names\arena_slot\lookup(arena slot)
                if: Printer\arena_place\field(arena slot) != Printer\field\square || label = 0 || Printer\arena_name\composite(arena label) != 0 || length(label) < 2U
                    return: 0
                found :@@ Interpreter\state_name_to_ref_ref\visible(state Names\arena_bytes_count\intern(arena (cast: (@char) label\storage) length(label) - 1U))
                if: found = 0 || found@ = 0
                    return: 0
                return: Interpreter\state_type_to_int_entry\aimed(state Records\value\type_of((cast: (@byte) found@)))
            # the Structure that the entry of `p[i]` is, into state stepped_to
            stepped:
                arena :@KernelArena state\arena
                into :int Interpreter\state_slot_to_int\element(state slot)
                if: into != Interpreter\flows\next
                    return: into
                entry :@byte (cast: (@byte) ((cast: (@@) state\target))[0])
                if: entry = 0
                    return: Interpreter\state_rule_to_int\refuse(state "a dereference of a null pointer")
                if: Arena\arena_address\held_value(arena entry) = 0
                    return: Interpreter\state_rule_to_int\refuse(state "a pointer to what the interpreter holds no record of")
                if: Records\value\type_of(entry) != Types\arena_to_ref_lmx\structure(arena)
                    return: Interpreter\state_rule_to_int\refuse(state "the entry that the index takes is a scalar: it has no fields")
                state\stepped_to := (cast: (@KernelLmx) entry)
                return: Interpreter\flows\next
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
"""),
(r"""                return: Interpreter\state_slot_to_int\aimed_at_by(state (cast: (@@) holder\storage))
            # the place that the pointer points at""",r"""                # `p[i]@` of a pointer to a Structure: the record that its entry holds, whose own TYPE says how it is read
                if: Interpreter\state_slot_to_int_entry\value(state slot) != 0
                    entered :int Interpreter\state_slot_to_int\element(state (cast: (@@) holder\storage))
                    if: entered != Interpreter\flows\next
                        return: entered
                    entry :@ ((cast: (@@) state\target))[0]
                    if: entry = 0
                        return: Interpreter\state_rule_to_int\refuse(state "a dereference of a null pointer")
                    if: Arena\arena_address\held_value(arena (cast: (@byte) entry)) = 0
                        return: Interpreter\state_rule_to_int\refuse(state "a pointer to what the interpreter holds no record of")
                    state\target := (cast: (@byte) entry)
                    state\aimed_type := 0
                    return: Interpreter\flows\next
                return: Interpreter\state_slot_to_int\aimed_at_by(state (cast: (@@) holder\storage))
            # the place that the pointer points at"""),
(r"""                    # `xs :@[]Model`: the pointer to the Array is read as the Array is, by the path of its elements
""",r"""                    # `p[i]\x`: the entry of the Structure that p points to, and a step into it
                    if: Interpreter\state_type_to_int_entry\aimed(state Records\value\type_of((cast: (@byte) found@))) != 0
                        into :int Interpreter\state_slot_to_int_entry\stepped(state steps)
                        if: into != Interpreter\flows\next
                            return: into
                        return: -1
                    # `xs :@[]Model`: the pointer to the Array is read as the Array is, by the path of its elements
"""),
(r"""                # the computed step has been done: the names behind it are those of what it points at
                if: state\stepped_to != 0
                    from_step :@KernelLmx state\stepped_to
""",r"""                # `p[i]\x` of a pointer to a Structure goes from its entry i
                if: state\stepped_to = 0 && Interpreter\state_slot_to_int_entry\indexed(state steps) != 0
                    into :int Interpreter\state_slot_to_int_entry\stepped(state steps)
                    if: into != Interpreter\flows\next
                        return: into
                # the computed step has been done: the names behind it are those of what it points at
                if: state\stepped_to != 0
                    from_step :@KernelLmx state\stepped_to
""")])
