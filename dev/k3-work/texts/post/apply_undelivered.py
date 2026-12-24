# apply_undelivered.py FOLDER: `undelivered:` of a post (fable_pc, THREAD-OF-A-PROGRAM-20261223, B); layout.lm2, exchange.lm2, walk.lm2 of FOLDER, after apply_values.py
import sys,os
d=sys.argv[1]
def lay(name,prs):
    p=os.path.join(d,name); t=open(p,encoding='utf-8').read()
    for o,n in prs:
        assert t.count(o)==1,(name,t.count(o),o[:90]); t=t.replace(o,n)
    open(p,'w',encoding='utf-8').write(t); print(name,len(prs))
lay('layout.lm2',[("""            answers :@
            # 1 since the boundary of the turn that made it: its letter has left
            sent :int
""","""            answers :@
            # the calls of `undelivered:`, bound in the same way, each with a copy of the actuals of the ask; and the Thread that was asked
            lost :@
            to :@KernelLmx
            # 1 since the boundary of the turn that made it: its letter has left
            sent :int
"""),("""            named :size_t, given :size_t
            failed :int
            next :@
""","""            named :size_t, given :size_t
            failed :int
            # 1 for a call of `undelivered:`
            lost :int
            next :@
""")])
lay('exchange.lm2',[("""                last\\next := ask
                return: 0
        ---
""","""                last\\next := ask
                return: 0
        ---
        wait_lost_ask:
            wait :@ExchangeWait
            ask :@ExchangeAsk
            return: int
            # a call for the case that the ask is not made (15.11.2); its actuals are the Thread asked and those of the ask, which it gets when the ask leaves
            undelivered:
                if: wait = 0 || ask = 0 || ask\\failed != 0
                    Exchange\\ask\\released(ask)
                    return: 1
                ask\\lost := 1
                behind :@ExchangeAsk (cast: (@ExchangeAsk) wait\\lost)
                if: behind = 0
                    wait\\lost := ask
                    return: 0
                while: behind\\next != 0
                    behind := (cast: (@ExchangeAsk) behind\\next)
                behind\\next := ask
                return: 0
            # the actuals of the ask as they were formed, copied for every call of `undelivered:`, behind the place of the Thread asked; 1 where it cannot be
            kept:
                if: wait = 0 || ask = 0 || ask\\failed != 0
                    return: 0
                wait\\to := ask\\to
                each :@ExchangeAsk (cast: (@ExchangeAsk) wait\\lost)
                while: each != 0
                    copied :@KernelLmx GraphTransfer\\source_destination_graph_eternal_roots\\copy(ask\\donor each\\donor ask\\inputs 0)
                    if: copied = 0
                        return: 1
                    whole :@KernelLmx Graph\\arena_parent_count\\create(each\\donor 0 length(copied) + 1U)
                    if: whole = 0
                        return: 1
                    if: length(copied) != 0U
                        Memory\\destination_source_count\\copy((cast: (@@) whole\\storage) + 1U copied\\storage length(copied) * sizeof(@))
                    each\\inputs := whole
                    each := (cast: (@ExchangeAsk) each\\next)
                return: 0
        ---
"""),("""                    Exchange\\ask\\released(at)
                    at := after
                Memory\\address\\free(wait)
""","""                    Exchange\\ask\\released(at)
                    at := after
                at := (cast: (@ExchangeAsk) wait\\lost)
                while: at != 0
                    behind :@ExchangeAsk (cast: (@ExchangeAsk) at\\next)
                    Exchange\\ask\\released(at)
                    at := behind
                Memory\\address\\free(wait)
"""),("""                number :ulonglong 0ULL
                if: wait != 0
                    number := wait\\number
                failed :int Exchange\\arena_ask_wait\\left(Thread\\item_to_ref_KernelArena\\arena(Thread\\ref_lmx\\current()) ask number)
""","""                number :ulonglong 0ULL
                if: wait != 0
                    number := wait\\number
                    if: Exchange\\wait_lost_ask\\kept(wait ask) != 0
                        ask\\failed := 1
                failed :int Exchange\\arena_ask_wait\\left(Thread\\item_to_ref_KernelArena\\arena(Thread\\ref_lmx\\current()) ask number)
"""),("""                words :@char 0
                answer :int Exchange\\arena_path_inputs_value_answered_words\\called(arena path inputs value (cast: (int) (wait@ != 0ULL)) @words)
""","""                words :@char 0
                # EVERY ASK THAT HAS A WAIT GETS EXACTLY ONE LETTER BACK, AND IT CLOSES THE WAIT (15.11.1, the delivery state): the value where there is one, a refusal where the call was not made, else a bare note, which calls
                # nothing of the program
                answer :int Exchange\\arena_path_inputs_value_words\\called(arena path inputs value @words)
"""),("""        group_to_int:
            group :@KernelLmx
            return: int
            # whether the methods of the group give a value: it has the description of a result
            result:
                arena :@KernelArena Thread\\item_to_ref_KernelArena\\arena(Thread\\ref_lmx\\current())
                cells :@@ (cast: (@@) group\\storage)
                at :size_t 0U
                while: at < length(group)
                    name :@KernelLmx Names\\arena_slot\\lookup(arena cells + at)
                    if: name != 0 && Printer\\arena_place\\field(arena cells + at) = Printer\\field\\frame && Printer\\arena_name_word\\equals(arena name "return") != 0
                        return: 1
                    at := at + 1U
                return: 0
        ---
        arena_path_inputs_value_answered_words:
""","""        arena_path_inputs_value_words:
"""),("""            # 1 where an answer waits for the value
            answered :int
""",""),("""                # «A no-result callable produces no synthetic reply» (15.11.1): an answer would wait for what never comes, so the call is refused before it is made
                if: answered != 0
                    if: Exchange\\group_to_int\\result(method\\parent) = 0
                        words@ := "the method gives no value, and an answer waits for one"
                        return: Exchange\\served\\refused
""",""),("""arena_path_inputs_value_answered_words\\called(arena ask\\path inputs value 0 @words)""","""arena_path_inputs_value_words\\called(arena ask\\path inputs value @words)"""),("""                                held :@ExchangeWait Exchange\\arena_number\\taken(arena number@)
                                if: held != 0
                                    Exchange\\wait_to_int\\released(held)
                                Exchange\\words\\said("its Thread has ended, or is neither this one, nor its maker, nor one it made")
""","""                                away :@char "its Thread has ended, or is neither this one, nor its maker, nor one it made"
                                if: Exchange\\arena_number\\lost(arena number@) != 0
                                    # `undelivered:` is a call of the program and has a turn of its own: the refusal goes into this Thread's own box
                                    Exchange\\arena_from_to_wait_words\\refused(arena item item number@ away)
                                else:
                                    held :@ExchangeWait Exchange\\arena_number\\taken(arena number@)
                                    if: held != 0
                                        Exchange\\wait_to_int\\released(held)
                                    Exchange\\words\\said(away)
"""),("""                    Memory\\address\\free(at)
                    at := after
                before :@ExchangeWait 0
""","""                    Memory\\address\\free(at)
                    at := after
                    # what the boundary itself has laid, letters of this Thread to itself, goes after them
                    if: at = 0
                        at := (cast: (@ExchangeLeaving) arena\\leaving)
                        arena\\leaving := 0
                        arena\\leaving_last := 0
                before :@ExchangeWait 0
"""),("""        letter_index:
            letter :@KernelLmx
""","""        arena_number_to_int:
            arena :@KernelArena
            number :ulonglong
            return: int
            # whether the wait of the number has a call of `undelivered:`
            lost:
                seen :@ExchangeWait (cast: (@ExchangeWait) arena\\waits)
                while: seen != 0 && seen\\number != number
                    seen := seen\\next
                return: (cast: (int) (seen != 0 && seen\\lost != 0))
        ---
        letter_index:
            letter :@KernelLmx
"""),("""                    Exchange\\words\\said((cast: (@char) ((cast: (@KernelLmx) came_value))\\storage))
                    Exchange\\wait_to_int\\released(held)
                    return: Exchange\\served\\done
""","""                    Exchange\\words\\said((cast: (@char) ((cast: (@KernelLmx) came_value))\\storage))
                    told :int Exchange\\arena_wait\\undelivered(arena held)
                    Exchange\\wait_to_int\\released(held)
                    return: told
"""),("""                    inputs := Graph\\arena_parent_count\\create(arena 0 length(inputs) - 1U)
                    if: inputs = 0
""","""                    others :size_t length(inputs) - 1U
                    # «A no-argument handler is triggered by its exchange event» (15.11.3)
                    if: ask\\lost != 0
                        others := 0U
                    inputs := Graph\\arena_parent_count\\create(arena 0 others)
                    if: inputs = 0
"""),("""        arena_ask_value:
""","""        arena_wait:
            arena :@KernelArena
            wait :@ExchangeWait
            return: int
            # the calls of `undelivered:`, each with the Thread that was asked and the actuals as they were formed («sees the original formed x/y», 15.11.4)
            undelivered:
                outcome :int Exchange\\served\\done
                if: wait\\lost = 0
                    return: outcome
                asked :@byte Records\\arena_description_source\\write(arena, Types\\arena_to_ref_lmx\\thread_pointer(arena), @(wait\\to))
                value :@StaticValue (cast: (@StaticValue) Memory\\count_size\\allocate(1U sizeof(StaticValue)))
                at :@ExchangeAsk (cast: (@ExchangeAsk) wait\\lost)
                if: asked = 0 || value = 0
                    outcome := Exchange\\served\\memory
                while: at != 0 && outcome != Exchange\\served\\memory
                    came :int Exchange\\arena_ask_value\\answered(arena at asked value)
                    if: came != Exchange\\served\\done
                        outcome := came
                    at := (cast: (@ExchangeAsk) at\\next)
                Memory\\address\\free(value)
                return: outcome
        ---
        arena_ask_value:
"""),
])
p=os.path.join(d,'exchange.lm2'); t=open(p,encoding='utf-8').read(); assert t.count("Exchange\\arena_number\\lost(")==1
open(p,'w',encoding='utf-8').write(t.replace("Exchange\\arena_number\\lost(","Exchange\\arena_number_to_int\\lost("))
lay('walk.lm2',[("""                answers :@KernelLmx 0
                at :size_t 0U
                while: at < length(holder)
                    part_name""","""                answers :@KernelLmx 0
                losses :@KernelLmx 0
                at :size_t 0U
                while: at < length(holder)
                    part_name"""),("""                            answers := (cast: (@KernelLmx) parts[at])
                        else:
                            if: part_field != Printer\\field\\comment && part_field != Printer\\field\\skip
                                state\\wanted := part_name
                                return: Walk\\state_form_to_int\\note(state "post (a part of it other than one ask and one answer)")
""","""                            answers := (cast: (@KernelLmx) parts[at])
                        else:
                            if: part_field = Printer\\field\\frame && Walk\\lmx_text_to_int\\among(part_name "undelivered") != 0 && losses = 0
                                losses := (cast: (@KernelLmx) parts[at])
                            else:
                                if: part_field != Printer\\field\\comment && part_field != Printer\\field\\skip
                                    state\\wanted := part_name
                                    return: Walk\\state_form_to_int\\note(state "post (a part of it other than one ask, one answer and one undelivered)")
"""),("""                if: answers != 0 && length(answers) != 0U && length(asks) != 1U
                    return: Walk\\state_form_to_int\\note(state "post (several asks with answers)")
""","""                waits :int (cast: (int) ((answers != 0 && length(answers) != 0U) || (losses != 0 && length(losses) != 0U)))
                if: waits != 0 && length(asks) != 1U
                    return: Walk\\state_form_to_int\\note(state "post (several asks with answers)")
"""),("""                waits :int (cast: (int) (answers != 0 && length(answers) != 0U))
""",""),("""                    rows :@@ (cast: (@@) answers\\storage)
                    row :size_t 0U
                    while: outcome = 0 && row < length(answers)
                        outcome := Walk\\state_slot_serial_answer_indent_text_to_int\\row(state rows + row serial 1 waits indent + 4U text)
                        row := row + 1U
""","""                    turn :int 1
                    while: outcome = 0 && turn <= 2
                        listed :@KernelLmx answers
                        if: turn = 2
                            listed := losses
                        row :size_t 0U
                        while: outcome = 0 && listed != 0 && row < length(listed)
                            outcome := Walk\\state_slot_serial_answer_indent_text_to_int\\row(state (cast: (@@) listed\\storage) + row serial turn waits indent + 4U text)
                            row := row + 1U
                        turn := turn + 1
"""),("""                given :size_t 0U
                if: actuals != 0
                    given := length(actuals)
                from :size_t 1U
""","""                given :size_t 0U
                if: actuals != 0
                    given := length(actuals)
                if: answer = 2 && given != 0U
                    return: Walk\\state_form_to_int\\note(state "post (actuals of its own in undelivered)")
                from :size_t 1U
"""),("""                    outcome := Walk\\state_word_number_indent_text_to_int\\opened(state "wait_ask" number indent text)
""","""                    held_word :@char "wait_ask"
                    if: answer = 2
                        held_word := "wait_lost_ask"
                    outcome := Walk\\state_word_number_indent_text_to_int\\opened(state held_word number indent text)
""")])
