# apply.py KERNELFOLDER, over store-name: a step beyond a field of the graph declared with a bare `@`, `copied\left\value`, goes by name (fable_pc, 27 December, WALK-NOTES «Section 57, the assumption
# withdrawn», 3): another method, a letter or a document may have stored any address there
import sys
def ed(f,*prs):
    q=sys.argv[1]+'/'+f; s=open(q,encoding='utf-8').read()
    for a,c in prs:
        assert s.count(a)==1,(f,s.count(a),a[:130]); s=s.replace(a,c)
    open(q,'w',encoding='utf-8').write(s)
ed('layout.lm2',('''            told_depth :int
''','''            told_depth :int
            # 1 while a path of words is walked: a bare field on the way keeps its TYPE `@` and is not taken for its written value; 1 where the path begins with `\\`
            bare_stop :int
            bare_lexical :int
'''))
ed('walk.lm2',
('''                                        if: behind != 0
                                            state\\pathtype := behind
''','''                                        if: behind != 0 && state\\bare_stop = 0
                                            state\\pathtype := behind
'''),
('''                        behind_field :@KernelLmx Walk\\state_bare_to_ref_lmx\\model(state met\\cell)
                        if: behind_field != 0
''','''                        behind_field :@KernelLmx Walk\\state_bare_to_ref_lmx\\model(state met\\cell)
                        if: behind_field != 0 && state\\bare_stop = 0 && step + 1U < length(holder)
'''),
('''                                if: behind_member != 0
                                    state\\pathtype := behind_member
''','''                                if: behind_member != 0 && state\\bare_stop = 0
                                    state\\pathtype := behind_member
'''),
('''                    outcome := Walk\\state_step_out_to_int\\advance(state operands out)
                else:
                    outcome := Walk\\state_slot_out_to_int\\start(state operands base)
''','''                    outcome := Walk\\state_step_out_to_int\\advance(state operands out)
                    state\\bare_lexical := 1
                else:
                    state\\bare_lexical := 0
                    outcome := Walk\\state_slot_out_to_int\\start(state operands base)
'''),
# the memo is opened before the question is asked of this very path
('''                if: outcome = 0 && Walk\\state_unknown_path_to_int\\named(state holder) != 0
                    if: Walk\\state_slot_to_int_entry\\scalar(state operands) != 0
''','''                by_words :int 0
                if: outcome = 0 && state\\bare_lexical = 0 && state\\flat != 0 && Walk\\state_unknown_path_to_int\\words(state holder) != 0
                    by_words := 1
                    # a bare field may stand on the way of three words or more
                    if: length(holder) > 2U
                        Walk\\state_node_size_to_int_from\\opened(state holder)
                state\\bare_lexical := 0
                if: outcome = 0 && Walk\\state_unknown_path_to_int\\named(state holder) != 0
                    if: Walk\\state_slot_to_int_entry\\scalar(state operands) != 0
'''),
('''                    outcome := Walk\\state_step_out_to_int\\advance(state operands + at out)
                    # a call in the middle of a path''','''                    stop_before :int state\\bare_stop
                    state\\bare_stop := by_words
                    outcome := Walk\\state_step_out_to_int\\advance(state operands + at out)
                    state\\bare_stop := stop_before
                    # a bare field and a step beyond it: what the field holds is known at run alone, the rest of the path goes by name
                    if: by_words != 0 && outcome = 0 && at + 1U < length(holder) && out\\container = 0 && state\\pathtype = Types\\arena_to_ref_lmx\\pointer(arena)
                        Walk\\state_node_size_to_int_from\\put(state holder at)
                        state\\pathtype := Types\\arena_to_ref_lmx\\lmx_pointer(arena)
                        stated_beyond :@KernelLmx Walk\\state_holder_to_ref_lmx_stated\\type(state holder)
                        if: stated_beyond != 0
                            state\\pathtype := stated_beyond
                        out\\path_cell := 0
                        at := length(holder) - 1U
                    # a call in the middle of a path'''),
('''        state_unknown_path_to_int:
            state :@WalkState
            holder :@KernelLmx
            text :@LowerText
            return: int
''','''        # from which step a path of words goes by name: the memo of the walk of its TYPE, kept by the node of the path (kind 6 of the act table: 1 none, n + 2 the step n is the last known one)
        state_node_size_to_int_from:
            state :@WalkState
            node :@KernelLmx
            step :size_t 0U
            return: int
            opened:
                here :size_t Walk\\state_node_kind_to_size_t_active\\place(state node 6U)
                if: here < state\\act_room && state\\act_key[here] = 0U
                    state\\act_key[here] := (cast: (size_t) (cast: (uintptr_t) node)) + 6U
                    state\\act_from[here] := 1U
                    state\\act_used := state\\act_used + 1U
                return: 0
            put:
                here :size_t Walk\\state_node_kind_to_size_t_active\\place(state node 6U)
                if: here < state\\act_room && state\\act_key[here] != 0U
                    state\\act_from[here] := step + 2U
                return: 0
            # the step, 0 where the path does not go by name from a field of it
            known:
                here :size_t Walk\\state_node_kind_to_size_t_active\\place(state node 6U)
                if: here >= state\\act_room
                    return: 0
                if: state\\act_key[here] = 0U
                    shown :@WalkType Walk\\state_to_ref_type\\cell(state)
                    if: shown = 0
                        return: 0
                    kept_type :@KernelLmx state\\pathtype
                    kept_step :@KernelLmx state\\steptype
                    kept_callee :@KernelLmx state\\callee
                    kept_wanted :@KernelLmx state\\wanted
                    kept_found :@KernelLmx state\\found
                    kept_form :@char state\\form
                    kept_rule :@char state\\rule
                    # the entry stands before the question: a path of two words, or one that begins with `\\`, opens none itself, and its walk asks this very question. The answer there is 0, and it is
                    # the right one: a bare field on the way needs three words, and the walk of such a path has opened its entry before it asks
                    opened()
                    cell :@ (cast: (@) node)
                    Walk\\state_slot_out_to_int\\type(state (cast: (@@) @cell) shown)
                    state\\top := state\\top - 1U
                    state\\pathtype := kept_type
                    state\\steptype := kept_step
                    state\\callee := kept_callee
                    state\\wanted := kept_wanted
                    state\\found := kept_found
                    state\\form := kept_form
                    state\\rule := kept_rule
                    opened()
                    here := Walk\\state_node_kind_to_size_t_active\\place(state node 6U)
                    if: here >= state\\act_room
                        return: 0
                if: state\\act_from[here] < 2U
                    return: 0
                return: (cast: (int) (state\\act_from[here] - 2U))
        ---
        state_unknown_path_to_int:
            state :@WalkState
            holder :@KernelLmx
            text :@LowerText
            return: int
            # 1 where the path is of words and nothing else
            words:
                operands :@@ (cast: (@@) holder\\storage)
                if: length(holder) < 2U
                    return: 0
                joined :@KernelLmx Names\\arena_address\\lookup(state\\arena (cast: (@) holder))
                if: joined = 0 || Printer\\arena_name_word\\equals(state\\arena joined "\\\\") = 0
                    return: 0
                at :size_t 0U
                while: at < length(holder)
                    if: Printer\\arena_place\\field(state\\arena operands + at) != Printer\\field\\atom
                        return: 0
                    at := at + 1U
                return: 1
            # the address that the known beginning of the path gives, the words up to the step `from`, written as the path it is
            beginning:
                from :int Walk\\state_node_size_to_int_from\\known(state holder)
                begin :@KernelLmx RuntimeRecords\\arena_parent_count\\create_shape(state\\arena holder\\parent 0U)
                if: begin = 0 || from <= 0
                    return: 2
                begin\\storage := holder\\storage
                begin\\length := (cast: (size_t) from) + 1U
                if: Names\\arena_address_record\\bind(state\\arena (cast: (@) begin) Names\\arena_address\\lookup(state\\arena (cast: (@) holder))) != 0
                    return: 2
                cell :@ (cast: (@) begin)
                # the field at its end is read as the `@` it is, and not by the TYPE of its written value, which a target with methods has no name for in C
                stop_before :int state\\bare_stop
                state\\bare_stop := 1
                begun_text :int Walk\\state_slot_text_to_int\\node(state (cast: (@@) @cell) text)
                state\\bare_stop := stop_before
                return: begun_text
'''),
('''                if: Walk\\state_bare_step_to_int\\of_step(state operands) = 0
                    return: 0
                kept_type :@KernelLmx state\\pathtype
                kept_callee :@KernelLmx state\\callee
                shown :@WalkType Walk\\state_to_ref_type\\cell(state)
                if: shown = 0
                    return: 0
                outcome :int Walk\\state_slot_out_to_int\\start(state operands shown)
''','''                if: length(holder) > 2U && words() != 0 && Walk\\state_node_size_to_int_from\\known(state holder) > 0
                    return: 1
                if: Walk\\state_bare_step_to_int\\of_step(state operands) = 0
                    return: 0
                kept_type :@KernelLmx state\\pathtype
                kept_callee :@KernelLmx state\\callee
                shown :@WalkType Walk\\state_to_ref_type\\cell(state)
                if: shown = 0
                    return: 0
                outcome :int Walk\\state_slot_out_to_int\\start(state operands shown)
'''),
('''                    steps := state\\stated_steps
                at :size_t 1U
                while: at < steps
                    if: LowerOut\\text_word_to_int\\add(text "(cast: (@KernelLmx) (") != 0
                        return: 2
                    search_word :@char "held"
                    if: at = 1U && steps = length(holder)
''','''                    steps := state\\stated_steps
                from :int 0
                if: length(holder) > 2U && words() != 0
                    from := Walk\\state_node_size_to_int_from\\known(state holder)
                first :size_t (cast: (size_t) from) + 1U
                at :size_t first
                while: at < steps
                    if: LowerOut\\text_word_to_int\\add(text "(cast: (@KernelLmx) (") != 0
                        return: 2
                    search_word :@char "held"
                    if: at = first && steps = length(holder)
'''),
('''                    headed := Walk\\state_slot_text_to_int_entry\\slot_of(state operands text)
                else:
                    headed := Walk\\state_slot_text_to_int\\node(state operands text)
                if: headed != 0
                    return: headed
                if: LowerOut\\text_char_to_int\\put(text ')') != 0
                    return: 2
                at := 1U
''','''                    headed := Walk\\state_slot_text_to_int_entry\\slot_of(state operands text)
                else:
                    if: from > 0
                        headed := beginning()
                    else:
                        headed := Walk\\state_slot_text_to_int\\node(state operands text)
                if: headed != 0
                    return: headed
                if: LowerOut\\text_char_to_int\\put(text ')') != 0
                    return: 2
                at := first
'''))
print('graph-field lies')
