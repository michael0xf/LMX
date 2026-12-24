# apply_several.py KERNELFOLDER: several asks with answers in one `post:` (15.11.1: «Several asks remain independent executions and replies even when their result routes overlap»): exchange, layout, walk, interpreter_post; after apply_interpreted.py
import sys,os
d=sys.argv[1]
def lay(name,prs):
    p=os.path.join(d,name); t=open(p,encoding='utf-8').read()
    for o,n in prs:
        assert t.count(o)==1,(name,t.count(o),o[:100]); t=t.replace(o,n)
    open(p,'w',encoding='utf-8').write(t); print(name,len(prs))
lay('layout.lm2',[("            losses :@KernelLmx, catches :@KernelLmx, lates :@KernelLmx, limits :@KernelLmx\n","            losses :@KernelLmx, catches :@KernelLmx, lates :@KernelLmx, limits :@KernelLmx\n            # the asks that the interpreter has formed and not sent yet, in their order (ExchangeAsk)\n            formed :@, formed_last :@\n")])
lay('exchange.lm2',[("""        # THE WAITS of the sender, a list in its arena""","""        # SEVERAL ASKS IN ONE POST are independent, and the value of each goes to every answer (15.11.1): each has a wait of its own, with the prepared calls of the post copied before any of them is used
        post_ask_twin:
            ask :@ExchangeAsk
            wait :@ExchangeWait
            return: int
            # the ask leaves with a twin of the wait, which stays for the asks behind it
            sent:
                twin :@ExchangeWait Exchange\\wait_to_ref_ExchangeWait\\twin(wait)
                if: twin = 0
                    Exchange\\ask\\released(ask)
                    Platform\\text\\line("a post could not be formed: memory is short")
                    return: 1
                return: Exchange\\post_ask_wait\\sent(ask twin)
        ---
        wait_to_ref_ExchangeWait:
            wait :@ExchangeWait
            return: @ExchangeWait
            twin:
                made :@ExchangeWait Exchange\\post_wait\\begun()
                if: made = 0
                    return: 0
                scarce :int 0
                made\\caught := wait\\caught
                made\\limit := wait\\limit
                made\\answers := Exchange\\ask_scarce_to_ref_ExchangeAsk\\twins((cast: (@ExchangeAsk) wait\\answers) @scarce)
                made\\lost := Exchange\\ask_scarce_to_ref_ExchangeAsk\\twins((cast: (@ExchangeAsk) wait\\lost) @scarce)
                made\\late := Exchange\\ask_scarce_to_ref_ExchangeAsk\\twins((cast: (@ExchangeAsk) wait\\late) @scarce)
                if: scarce = 0
                    return: made
                left :@ExchangeWait Exchange\\arena_number\\taken(Thread\\item_to_ref_KernelArena\\arena(Thread\\ref_lmx\\current()) made\\number)
                if: left != 0
                    Exchange\\wait_to_int\\released(left)
                return: 0
        ---
        ask_scarce_to_ref_ExchangeAsk:
            ask :@ExchangeAsk
            scarce :@int
            return: @ExchangeAsk
            # the prepared calls of a wait, each on an arena of its own, with the names that its actuals bear; scarce@ is 1 where memory was
            twins:
                arena :@KernelArena Thread\\item_to_ref_KernelArena\\arena(Thread\\ref_lmx\\current())
                first :@ExchangeAsk 0
                last :@ExchangeAsk 0
                each :@ExchangeAsk ask
                while: each != 0 && scarce@ = 0
                    made :@ExchangeAsk Exchange\\arena_to_names_actuals\\opened(arena each\\to 0U 0U)
                    if: made = 0
                        scarce@ := 1
                    else:
                        if: first = 0
                            first := made
                        else:
                            last\\next := made
                        last := made
                        made\\handler := each\\handler
                        made\\lost := each\\lost
                        made\\named := each\\named
                        made\\given := each\\given
                        if: made\\failed = 0
                            made\\path := GraphTransfer\\source_destination_graph_eternal_roots\\copy(each\\donor made\\donor each\\path 0)
                            made\\inputs := GraphTransfer\\source_destination_graph_eternal_roots\\copy(each\\donor made\\donor each\\inputs 0)
                        if: made\\failed != 0 || made\\path = 0 || made\\inputs = 0
                            made\\failed := 1
                            scarce@ := 1
                    each := (cast: (@ExchangeAsk) each\\next)
                return: first
        ---
        # THE WAITS of the sender, a list in its arena""")])
lay('walk.lm2',[("""                if: waits != 0 && length(asks) != 1U
                    return: Walk\\state_form_to_int\\note(state "post (several asks with answers)")
""",""),("""                while: outcome = 0 && ask_at < length(asks)
                    outcome := Walk\\state_slot_serial_answer_indent_text_to_int\\row(state asked + ask_at serial 0 waits indent + 4U text)
                    ask_at := ask_at + 1U
""","""                # each ask has a wait of its own: the last takes the one that was made, those before it a twin of it (waits 2)
                last_ask :size_t length(asks) - 1U
                while: last_ask != 0U && (Printer\\arena_place\\field(arena asked + last_ask) = Printer\\field\\comment || Printer\\arena_place\\field(arena asked + last_ask) = Printer\\field\\skip)
                    last_ask := last_ask - 1U
                while: outcome = 0 && ask_at < length(asks)
                    kind_of_wait :int waits
                    if: waits != 0 && ask_at != last_ask
                        kind_of_wait := 2
                    outcome := Walk\\state_slot_serial_answer_indent_text_to_int\\row(state asked + ask_at serial 0 kind_of_wait indent + 4U text)
                    ask_at := ask_at + 1U
"""),("""                    outcome := Walk\\state_word_number_indent_text_to_int\\opened(state "post_ask_wait" number indent text)
""","""                    leaves :@char "post_ask_wait"
                    if: waits = 2
                        leaves := "post_ask_twin"
                    outcome := Walk\\state_word_number_indent_text_to_int\\opened(state leaves number indent text)
""")])
lay('interpreter_post.lm2',[("""                if: waits != 0 && length(parts\\asks) != 1U
                    return: Interpreter\\state_rule_to_int\\refuse(state "a post: of several asks with answers is not interpreted yet")
""",""),
("rows(state parts\\answers wait 1)","rows(state parts\\answers wait 0)"),
("""                    flow := InterpreterPost\\state_part_wait_to_int\\rows(state parts\\asks wait 0)
""","""                    flow := InterpreterPost\\state_part_wait_to_int\\rows(state parts\\asks wait parts)
                # all is formed before the first of them leaves (15.11.1)
                if: flow = Interpreter\\flows\\next
                    flow := InterpreterPost\\parts_wait_to_int\\left(parts wait)
                InterpreterPost\\parts_wait_to_int\\dropped(parts wait)
"""),
("""        state_limits_wait_to_int:
""","""        parts_wait_to_int:
            parts :@PostParts
            wait :@ExchangeWait
            return: int
            # the asks leave, the last with the wait of the post, those before it each with a twin
            left:
                while: parts\\formed != 0
                    ask :@ExchangeAsk (cast: (@ExchangeAsk) parts\\formed)
                    parts\\formed := ask\\next
                    ask\\next := 0
                    failed :int 0
                    if: wait != 0 && parts\\formed != 0
                        failed := Exchange\\post_ask_twin\\sent(ask wait)
                    else:
                        failed := Exchange\\post_ask_wait\\sent(ask wait)
                    if: failed != 0
                        return: Interpreter\\flows\\memory
                return: Interpreter\\flows\\next
            # those that did not come to leave are given back
            dropped:
                while: parts\\formed != 0
                    kept :@ExchangeAsk (cast: (@ExchangeAsk) parts\\formed)
                    parts\\formed := kept\\next
                    Exchange\\ask\\released(kept)
                return: 0
        ---
        state_limits_wait_to_int:
"""),
("""            # 1 for `answer:`, 0 for `ask:`
            answer :int
            return: int
            rows:""","""            # 0 for `answer:`; for `ask:` the parts, which hold the asks that are formed
            asking :@PostParts
            return: int
            rows:"""),
("state_slot_wait_answer_to_int\\row(state cells + at wait answer)","state_slot_wait_asking_to_int\\row(state cells + at wait asking)"),
("""        state_slot_wait_answer_to_int:
            state :@InterpreterState
            slot :@@
            wait :@ExchangeWait
            answer :int
            return: int
""","""        state_slot_wait_asking_to_int:
            state :@InterpreterState
            slot :@@
            wait :@ExchangeWait
            asking :@PostParts
            return: int
"""),
("""            row:
                arena :@KernelArena state\\arena
""","""            row:
                arena :@KernelArena state\\arena
                answer :int (cast: (int) (asking = 0))
"""),
("""                    failed := Exchange\\post_ask_wait\\sent(ask wait)
                if: failed != 0
                    return: Interpreter\\flows\\memory
""","""                    if: asking\\formed = 0
                        asking\\formed := ask
                    else:
                        behind :@ExchangeAsk (cast: (@ExchangeAsk) asking\\formed_last)
                        behind\\next := ask
                    asking\\formed_last := ask
                if: failed != 0
                    return: Interpreter\\flows\\memory
"""),
])
