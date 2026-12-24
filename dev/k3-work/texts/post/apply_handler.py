# apply_handler.py FOLDER: `undelivered:` is a handler, a Structure with inputs of its own and a body (15.11; fable_pc, THREAD-OF-A-PROGRAM-20261223): the exchange calls the Structure itself; layout, exchange, walk of FOLDER, after apply_result.py
import sys,os
d=sys.argv[1]
def lay(name,prs):
    p=os.path.join(d,name); t=open(p,encoding='utf-8').read()
    for o,n in prs:
        assert t.count(o)==1,(name,t.count(o),o[:90]); t=t.replace(o,n)
    open(p,'w',encoding='utf-8').write(t); print(name,len(prs))
lay('layout.lm2',[("""            path :@KernelLmx
            inputs :@KernelLmx
            named :size_t, given :size_t
""","""            path :@KernelLmx
            inputs :@KernelLmx
            # a handler of the post itself, in the graph of the program: called in place of a path
            handler :@KernelLmx
            named :size_t, given :size_t
""")])
lay('exchange.lm2',[("""        wait_lost_ask:
""","""        post_lmx:
            handler :@KernelLmx
            return: @ExchangeAsk
            # the call of a handler of the post, `undelivered:`, a Structure with its inputs and its body, bound before the letter leaves (15.11); its actuals come with the event
            formed:
                ask :@ExchangeAsk Exchange\\post_names_actuals\\formed(0U 0U)
                if: ask != 0
                    ask\\handler := handler
                return: ask
        ---
        wait_lost_ask:
"""),("""        arena_path_inputs_value_words:
            arena :@KernelArena
            @KernelLmx: path inputs
""","""        arena_ask_to_ref_lmx:
            arena :@KernelArena
            ask :@ExchangeAsk
            return: @KernelLmx
            # the Structure whose code an answer or a handler runs; 0 where a path leads to none
            method:
                if: ask\\handler != 0
                    return: ask\\handler
                return: Exchange\\arena_root_path\\method(arena Thread\\item_to_ref_lmx\\graph(Thread\\ref_lmx\\current()) ask\\path)
        ---
        arena_method_inputs_value_words:
            arena :@KernelArena
            @KernelLmx: method inputs
"""),("""                me :@KernelLmx Thread\\ref_lmx\\current()
                method :@KernelLmx Exchange\\arena_root_path\\method(arena Thread\\item_to_ref_lmx\\graph(me) path)
                words@ := 0
""","""                # a handler of a post is its own group, its inputs stand beside its statements
                own :int 0
                words@ := 0
"""),("""                rule :@char 0
                flow :int Interpreter\\arena_group_method_arguments_result_rule_to_int\\run(arena method\\parent method inputs value @rule 1)
""","""                group :@KernelLmx method\\parent
                if: handled != 0
                    group := method
                rule :@char 0
                flow :int Interpreter\\arena_group_method_arguments_result_rule_to_int\\run(arena group method inputs value @rule 1)
"""),("""            # 1 where the value goes back by a letter
            answered :int
""","""            # 1 where the value goes back by a letter
            answered :int
            # 1 where method is a handler of a post
            handled :int
"""),("arena_path_inputs_value_words\\called(arena path inputs value (cast: (int) (wait@ != 0ULL)) @words)","arena_method_inputs_value_words\\called(arena Exchange\\arena_root_path\\method(arena Thread\\item_to_ref_lmx\\graph(Thread\\ref_lmx\\current()) path) inputs value (cast: (int) (wait@ != 0ULL)) 0 @words)"),
("arena_path_inputs_value_words\\called(arena ask\\path inputs value 0 @words)","arena_method_inputs_value_words\\called(arena Exchange\\arena_ask_to_ref_lmx\\method(arena ask) inputs value 0 (cast: (int) (ask\\handler != 0)) @words)"),
("""                method :@KernelLmx Exchange\\arena_root_path\\method(arena Thread\\item_to_ref_lmx\\graph(Thread\\ref_lmx\\current()) ask\\path)
                if: method = 0
                    return: 0
""","""                method :@KernelLmx Exchange\\arena_ask_to_ref_lmx\\method(arena ask)
                if: method = 0
                    return: 0
                group :@KernelLmx method\\parent
                if: ask\\handler != 0
                    group := method
"""),("inputs(state method\\parent 0) != 0U))","inputs(state group 0) != 0U))")])
p=os.path.join(d,'exchange.lm2'); t=open(p,encoding='utf-8').read(); t=t.replace("                # a handler of a post is its own group, its inputs stand beside its statements\n                own :int 0\n                words@ := 0\n","                words@ := 0\n").replace("                group :@KernelLmx method\\parent\n                if: handled != 0\n","                # a handler is its own group: its inputs stand beside its statements\n                group :@KernelLmx method\\parent\n                if: handled != 0\n"); open(p,'w',encoding='utf-8').write(t)
lay('walk.lm2',[("""                    turn :int 1
                    while: outcome = 0 && turn <= 2
                        listed :@KernelLmx answers
                        if: turn = 2
                            listed := losses
                        row :size_t 0U
                        while: outcome = 0 && listed != 0 && row < length(listed)
                            outcome := Walk\\state_slot_serial_answer_indent_text_to_int\\row(state (cast: (@@) listed\\storage) + row serial turn waits indent + 4U text)
                            row := row + 1U
                        turn := turn + 1
""","""                    row :size_t 0U
                    while: outcome = 0 && answers != 0 && row < length(answers)
                        outcome := Walk\\state_slot_serial_answer_indent_text_to_int\\row(state (cast: (@@) answers\\storage) + row serial 1 waits indent + 4U text)
                        row := row + 1U
                    if: outcome = 0 && losses != 0 && length(losses) != 0U
                        outcome := Walk\\state_handler_word_serial_indent_text_to_int\\bound(state losses "wait_lost_ask" serial indent + 4U text)
"""),("""                if: answer = 2 && given != 0U
                    return: Walk\\state_form_to_int\\note(state "post (actuals of its own in undelivered)")
""",""),("""                    held_word :@char "wait_ask"
                    if: answer = 2
                        held_word := "wait_lost_ask"
                    outcome := Walk\\state_word_number_indent_text_to_int\\opened(state held_word number indent text)
""","""                    outcome := Walk\\state_word_number_indent_text_to_int\\opened(state "wait_ask" number indent text)
"""),("""        state_word_number_indent_text_to_int:
            state :@WalkState
            word :@char
            number :size_t
""","""        state_handler_word_serial_indent_text_to_int:
            state :@WalkState
            handler :@KernelLmx
            word :@char
            serial :size_t
            indent :size_t
            text :@LowerText
            return: int
            # a handler of the post bound to its wait: the block itself, as it stands in the graph of the program, is what the exchange calls when the event comes («the sender executes answer calls and outcome handlers, each
            # in its own serial turns», 15.11.3)
            bound:
                number :size_t state\\array_serial
                state\\array_serial := state\\array_serial + 1U
                outcome :int Walk\\state_word_number_indent_text_to_int\\opened(state "post_lmx" number indent text)
                if: outcome != 0
                    return: outcome
                kept_callee :@KernelLmx state\\bind_callee
                kept_name :@KernelLmx state\\want_name
                state\\bind_callee := state\\method
                state\\want_name := Names\\arena_address\\lookup(state\\arena (cast: (@) handler))
                outcome := Walk\\state_owner_text_to_int\\graph_node(state handler text)
                state\\bind_callee := kept_callee
                state\\want_name := kept_name
                if: outcome != 0
                    return: outcome
                if: LowerOut\\text_word_to_int\\add(text ")\\n") != 0
                    return: 2
                outcome := Walk\\state_word_number_indent_text_to_int\\opened(state word number indent text)
                if: outcome != 0
                    return: outcome
                LowerOut\\text_word_to_int\\add(text "lm_w")
                LowerOut\\text_number_to_int\\write(text serial)
                LowerOut\\text_word_to_int\\add(text ", ")
                Walk\\state_word_number_indent_text_to_int\\ask(state "" number indent text)
                if: LowerOut\\text_word_to_int\\add(text ")\\n") != 0
                    return: 2
                return: 0
        ---
        state_word_number_indent_text_to_int:
            state :@WalkState
            word :@char
            number :size_t
"""),("""                if: Memory\\left_right\\compare(word "post_to_names_actuals") = 0 ||""","""                if: Memory\\left_right\\compare(word "post_lmx") = 0 || Memory\\left_right\\compare(word "post_to_names_actuals") = 0 ||""")])
lay('walk.lm2',[("""                    # a declaration holds no statements of the method: its names are places of its own (the same things `statement` passes over)
""","""                    # the inputs of a handler of a `post:` are given by its event (15.11): none is unset; its statements are a body of its own
                    if: field = Printer\\field\\frame && Walk\\lmx_text_to_int\\among(label "undelivered unanswered") != 0
                        event_count :size_t count@
                        event_at :size_t 0U
                        while: event_at < length(holder)
                            event_field :int Printer\\arena_place\\field(arena cells + event_at)
                            if: event_field = Printer\\field\\declaration || event_field = Printer\\field\\record
                                if: Walk\\state_unset_to_int\\shadowed(state (cells + event_at) count 0) != 0
                                    return: 1
                            else:
                                event_answer :int Walk\\state_unset_to_int\\cell(state (cells + event_at) count 0)
                                if: event_answer != 0
                                    return: event_answer
                            event_at := event_at + 1U
                        count@ := event_count
                        return: 0
                    # a declaration holds no statements of the method: its names are places of its own (the same things `statement` passes over)
""")])
