# apply_main.py KERNELFOLDER [files]: `sys.thread(@S)` for a Structure that has CODE of its own: its main algorithm (THREAD-OF-A-PROGRAM-20261223, «What a turn of a made Thread runs»; html/LMX_semantics 17.1, 17.7, 15.5.1); layout, walk, thread,
# interpreter, interpreter_post; after apply_made.py and apply_root.py
import sys,os
d=sys.argv[1]; only=sys.argv[2:]
def lay(name,prs):
    if only and name not in only: return
    p=os.path.join(d,name); t=open(p,encoding='utf-8').read()
    for o,n in prs:
        assert t.count(o)==1,(name,t.count(o),o[:100]); t=t.replace(o,n)
    open(p,'w',encoding='utf-8').write(t); print(name,len(prs))
lay('layout.lm2',[("            exchange :@\n","""            exchange :@
            # the main algorithm of a made Thread, the CODE of its own Structure: 1 its turn is due, 2 due when the box is empty (the last turn was its own, and the letters go between), 0 there is none, or it has returned; and
            # 1 in `turn_ended` where the turn that runs was ended by `sys.endturn()`
            main_due :int
            turn_ended :int
""")])
lay('walk.lm2',[(r"""                    model :@KernelLmx Walk\state_data_to_ref_lmx\node(state (cast: (@@) holder\storage) 1)
                    if: model != 0
                        out\sort""",r"""                    model :@KernelLmx Walk\state_data_to_ref_lmx\node(state (cast: (@@) holder\storage) Walk\arena_holder_to_int\addressed(arena holder))
                    if: model != 0
                        out\sort"""),
(r"""                    model :@KernelLmx Walk\state_data_to_ref_lmx\node(state (cast: (@@) holder\storage) 1)
                    if: model != 0
                        kept_callee_of""",r"""                    model :@KernelLmx Walk\state_data_to_ref_lmx\node(state (cast: (@@) holder\storage) Walk\arena_holder_to_int\addressed(arena holder))
                    if: model != 0
                        kept_callee_of"""),
(r"""                if: found = 0 || state\named != 1 || found\parent = 0 || Walk\state_group_to_int\declares_result(state found) != 0
                    return: 0
                if: addressed = 0 || steps != 0U""",r"""                if: found = 0 || state\named != 1 || found\parent = 0
                    return: 0
                # the Structure of a Thread is what it is: its CODE is the main algorithm of the Thread, and nobody calls it here
                if: addressed = 2
                    return: found
                if: Walk\state_group_to_int\declares_result(state found) != 0
                    return: 0
                if: addressed = 0 || steps != 0U"""),
("        state_data_to_ref_lmx:\n            state :@WalkState\n",r"""        arena_holder_to_int:
            arena :@KernelArena
            holder :@KernelLmx
            return: int
            # how the address of a Structure is asked by the block `@`: 2 as the one operand of `sys.thread`, 1 anywhere else
            addressed:
                above :@KernelLmx 0
                if: holder\parent != 0
                    above := Names\arena_address\lookup(arena (cast: (@) holder\parent))
                if: above != 0
                    if: Printer\arena_name\composite(arena above) = 0 && Printer\arena_name_word\equals(arena above "sys.thread") != 0
                        return: 2
                return: 1
        ---
        state_data_to_ref_lmx:
            state :@WalkState
""")])
lay('thread.lm2',[(r"""                own\exchange := arena\exchange
""",r"""                own\exchange := arena\exchange
                own\main_due := InterpreterPost\arena_graph_to_int\main(own graph)
"""),(r"""                outcome :int Exchange\item_to_int\served(made)
                result@ := 0
""",r"""                own :@KernelArena Thread\item_to_ref_KernelArena\arena(made)
                due :int 0
                if: own != 0
                    due := own\main_due
                outcome :int -1
                if: due != 1
                    outcome := Exchange\item_to_int\served(made)
                    # a letter has had its turn: the main algorithm is next
                    if: outcome >= 0 && due = 2
                        own\main_due := 1
                if: due = 1 || (due = 2 && outcome < 0)
                    outcome := InterpreterPost\arena_item_to_int\turned(own made)
                result@ := 0
""")])
lay('interpreter.lm2',[(r"""                if: Printer\arena_name_word\equals(arena word "sys.endturn") != 0 && length(holder) = 0U
""",r"""                if: Printer\arena_name_word\equals(arena word "sys.endturn") != 0 && length(holder) = 0U
                    arena\turn_ended := 1
"""),(r"""                        if: Builder\list_place_to_int\cell(state\list slot) = Builder\cells\declaration || Interpreter\state_block_to_ref_lmx\body(state slot) != 0
                            return: Interpreter\flows\next
""",r"""                        if: Builder\list_place_to_int\cell(state\list slot) = Builder\cells\declaration || Interpreter\state_block_to_ref_lmx\body(state slot) != 0
                            return: Interpreter\flows\next
                        # the main algorithm of a Thread stands among the Structures of its graph, as the CODE of a root does: the same rule tells them apart
                        if: InterpreterPost\state_group_slot_to_int\declares(state state\frame\group slot) != 0
                            return: Interpreter\flows\next
""")])
lay('interpreter_post.lm2',[("        lmx:\n            part :@KernelLmx\n",r"""        state_group_slot_to_int:
            state :@InterpreterState
            group :@KernelLmx
            slot :@@
            return: int
            # whether the cell of the group declares a Structure and is no statement (Walk declares, the rule of a root)
            declares:
                arena :@KernelArena state\arena
                if: Printer\arena_place\field(arena slot) != Printer\field\frame
                    return: 0
                walking :@WalkState Interpreter\state_to_ref_WalkState\asked(state)
                if: walking = 0
                    return: 0
                return: Walk\state_holder_name_body_to_int\declares(walking group Names\arena_slot\lookup(arena slot) (cast: (@KernelLmx) slot@))
        ---
        arena_graph_to_int:
            arena :@KernelArena
            graph :@KernelLmx
            return: int
            # 1 where the Structure of a Thread has CODE of its own: a statement among its cells. `return: T` describes a result, and is none
            main:
                walking :@WalkState Walk\arena_to_ref_state\open(arena)
                if: walking = 0
                    return: 0
                cells :@@ (cast: (@@) graph\storage)
                found :int 0
                at :size_t 0U
                while: found = 0 && at < length(graph)
                    field :int Printer\arena_place\field(arena cells + at)
                    name :@KernelLmx Names\arena_slot\lookup(arena cells + at)
                    if: field = Printer\field\group && name = 0
                        found := 1
                    if: field = Printer\field\frame && name != 0
                        if: Walk\arena_name_to_int\heads_statement(arena name) != 0
                            found := (cast: (int) (Walk\lmx_text_to_int\among(name "return throws catch") = 0))
                        else:
                            if: Walk\lmx_text_to_int\among(name "import include end os layout test") = 0 && Modifiers\arena_name_to_int\modifier(arena name) = 0
                                found := (cast: (int) (Walk\state_holder_name_body_to_int\declares(walking graph name (cast: (@KernelLmx) cells[at])) = 0))
                    at := at + 1U
                Walk\state_to_int\release(walking)
                return: found
        ---
        arena_item_to_int:
            arena :@KernelArena
            item :@KernelLmx
            return: int
            # ONE TURN OF THE MAIN ALGORITHM, from its first line, its locals anew: after `sys.endturn()` another is due, when the letters have had theirs; once it returns there is none, and the Thread lives for its letters. A failure that nobody
            # catches stops the Thread (:1707). 0 the turn is over; 2 it failed
            turned:
                graph :@KernelLmx Thread\item_to_ref_lmx\graph(item)
                value :@StaticValue (cast: (@StaticValue) Memory\count_size\allocate(1U sizeof(StaticValue)))
                if: graph = 0 || value = 0
                    Memory\address\free(value)
                    return: 2
                arena\main_due := 0
                arena\turn_ended := 0
                words :@char 0
                flow :int Interpreter\arena_group_method_arguments_result_rule_to_int\run(arena graph graph 0 value @words 0 0)
                if: flow = Interpreter\flows\returned
                    if: arena\turn_ended != 0
                        arena\main_due := 2
                    Memory\address\free(value\rule)
                    Memory\address\free(value)
                    return: 0
                Platform\text\warn("a Thread stops: its main algorithm did not come to its end:")
                if: value\rule != 0
                    Platform\text\warn(value\rule)
                if: words != 0
                    Platform\text\warn(words)
                Memory\address\free(value\rule)
                Memory\address\free(value)
                fields :@ThreadFields Thread\item_to_ref_ThreadFields\fields(item)
                if: fields != 0
                    Memory\flag_value\store(fields\running 0)
                return: 2
        ---
        lmx:
            part :@KernelLmx
""")])
