# apply_timeout.py FOLDER: `timeout:` and `unanswered:` of a post (15.11.2; fable_pc, THREAD-OF-A-PROGRAM-20261223); layout, exchange, walk of FOLDER, after apply_catch.py
import sys,os
d=sys.argv[1]
def lay(name,prs):
    p=os.path.join(d,name); t=open(p,encoding='utf-8').read()
    for o,n in prs:
        assert t.count(o)==1,(name,t.count(o),o[:100]); t=t.replace(o,n)
    open(p,'w',encoding='utf-8').write(t); print(name,len(prs))
lay('layout.lm2',[("""            # what is known of the delivery (15.11.1): 0 on its way, 1 the call was begun and its Thread stopped
            state :int
""","""            # what is known of the delivery (15.11.1; Exchange delivery)
            state :int
            # `timeout\\ms\\time` in milliseconds, 0 for none; when the letter left and when the wait expires, by Clock ulong; the handler `unanswered:`, and 1 once it was called; the letters still to be served before the
            # expiry is acted on, and one more, 0 while nobody has seen it
            limit :ulong
            posted :ulong
            expiry :ulong
            late :@
            told :int
            ahead :size_t
""")])
lay('exchange.lm2',[("""        # what a method that serves a letter answers to the turn""","""        # the state of a delivery, which `unanswered:` gets by the name `state`
        delivery:
            away :int 0
            stopped :int 1
        # what a method that serves a letter answers to the turn"""),
("""            served:
                letter :@KernelLmx Exchange\\item_to_ref_lmx\\next(item)
                if: letter = 0
                    return: -1
""","""            served:
                arena :@KernelArena Thread\\item_to_ref_KernelArena\\arena(item)
                fields :@ThreadFields Thread\\item_to_ref_ThreadFields\\fields(item)
                if: arena = 0 || fields = 0
                    return: -1
                expired :@ExchangeWait 0
                if: arena\\waits != 0
                    expired := Exchange\\arena_box_to_ref_ExchangeWait\\due(arena (cast: (@KernelLmx) (fields\\mail)@))
                if: expired != 0 && expired\\ahead = 1U
                    return: Exchange\\arena_expired\\unanswered(arena expired)
                letter :@KernelLmx Exchange\\item_to_ref_lmx\\next(item)
                if: letter = 0
                    if: expired != 0
                        return: Exchange\\arena_expired\\unanswered(arena expired)
                    return: -1
                Exchange\\arena_to_int\\passed(arena)
"""),
("""        item_to_ref_lmx:
            item :@KernelLmx
            return: @KernelLmx
""","""        arena_box_to_ref_ExchangeWait:
            arena :@KernelArena
            box :@KernelLmx
            return: @ExchangeWait
            # the wait whose time has run out and whose handler has not been called, the one that is nearest to its turn; 0 where there is none. THE LETTERS THAT WERE IN THE BOX WHEN THE EXPIRY WAS SEEN go first, one a turn, for a
            # reply that came in time may lie among them; those that come later do not hold it back
            due:
                found :@ExchangeWait 0
                now :ulong 0
                at :@ExchangeWait (cast: (@ExchangeWait) arena\\waits)
                while: at != 0
                    if: at\\expiry != 0 && at\\told = 0 && at\\late != 0
                        if: now = 0
                            now := Clock\\ulong\\now()
                        if: at\\ahead = 0U && now >= at\\expiry
                            at\\ahead := 1U
                            if: box != 0
                                at\\ahead := Post\\box_to_size_t\\inbox(box) + 1U
                        if: at\\ahead != 0U
                            if: found = 0
                                found := at
                            if: at\\ahead < found\\ahead
                                found := at
                    at := at\\next
                return: found
        ---
        arena_to_int:
            arena :@KernelArena
            return: int
            # a letter of those that stood before an expiry has been taken
            passed:
                at :@ExchangeWait (cast: (@ExchangeWait) arena\\waits)
                while: at != 0
                    if: at\\ahead > 1U
                        at\\ahead := at\\ahead - 1U
                    at := at\\next
                return: 0
        ---
        arena_to_ulong:
            arena :@KernelArena
            return: ulong
            # the moment of the nearest expiry, 0 for none: a Thread that waits for a letter wakes by then
            nearest:
                soonest :ulong 0
                at :@ExchangeWait (cast: (@ExchangeWait) arena\\waits)
                while: at != 0
                    if: at\\expiry != 0 && at\\told = 0 && at\\late != 0 && (soonest = 0 || at\\expiry < soonest)
                        soonest := at\\expiry
                    at := at\\next
                return: soonest
        ---
        item_to_ref_lmx:
            item :@KernelLmx
            return: @KernelLmx
"""),
("""            # the actuals of the ask as they were formed, copied for every call of `undelivered:`, behind the place of the Thread asked; 1 where it cannot be
            kept:
                if: wait = 0 || ask = 0 || ask\\failed != 0
                    return: 0
                wait\\to := ask\\to
                each :@ExchangeAsk (cast: (@ExchangeAsk) wait\\lost)
                while: each != 0
""","""            # the actuals of the ask as they were formed, copied for `undelivered:` and for `unanswered:`, behind the place of the Thread asked; 1 where it cannot be
            kept:
                if: wait = 0 || ask = 0 || ask\\failed != 0
                    return: 0
                wait\\to := ask\\to
                if: Exchange\\ask_first\\copied(ask (cast: (@ExchangeAsk) wait\\lost)) != 0
                    return: 1
                return: Exchange\\ask_first\\copied(ask (cast: (@ExchangeAsk) wait\\late))
        ---
        ask_first:
            @ExchangeAsk: ask first
            return: int
            copied:
                each :@ExchangeAsk first
                while: each != 0
"""),
("""                    Exchange\\ask\\released(at)
                    at := behind
                Memory\\address\\free(wait)
""","""                    Exchange\\ask\\released(at)
                    at := behind
                Exchange\\ask\\released((cast: (@ExchangeAsk) wait\\late))
                Memory\\address\\free(wait)
"""),
("""        arena_donor_container_to_ref_lmx:
""","""        wait_late_ask:
            wait :@ExchangeWait
            ask :@ExchangeAsk
            return: int
            # the handler `unanswered:`; its actuals are those of `undelivered:`, and by their names the time that has passed and the state
            unanswered:
                if: wait = 0 || ask = 0 || ask\\failed != 0
                    Exchange\\ask\\released(ask)
                    return: 1
                wait\\late := ask
                return: 0
        ---
        wait_milliseconds:
            wait :@ExchangeWait
            milliseconds :longlong
            return: int
            # `timeout\\ms\\time` of the post, computed once, when it is formed; what is not above 0 is no limit
            limited:
                if: wait = 0
                    return: 1
                if: milliseconds > 0LL
                    wait\\limit := (cast: (ulong) milliseconds)
                return: 0
        ---
        arena_donor_container_to_ref_lmx:
"""),
("""                    else:
                        wait\\sent := 1
                        before := wait
""","""                    else:
                        # «The timeout starts when the original letter is sent» (15.11.2)
                        if: wait\\sent = 0
                            wait\\posted := Clock\\ulong\\now()
                            if: wait\\limit != 0
                                wait\\expiry := wait\\posted + wait\\limit
                        wait\\sent := 1
                        before := wait
"""),
("""                    held\\state := 1
""","""                    held\\state := Exchange\\delivery\\stopped
"""),
("""                    Platform\\text\\line((cast: (@char) ((cast: (@KernelLmx) came_value))\\storage))
                    Exchange\\wait_to_int\\released(held)
                    return: Exchange\\served\\done
""","""                    Platform\\text\\line((cast: (@char) ((cast: (@KernelLmx) came_value))\\storage))
                    # its `unanswered:` learns it at the expiry; without one nothing is left to come, and the wait is closed
                    if: held\\expiry != 0 && held\\late != 0 && held\\told = 0
                        held\\next := (cast: (@ExchangeWait) arena\\waits)
                        arena\\waits := held
                        return: Exchange\\served\\done
                    Exchange\\wait_to_int\\released(held)
                    return: Exchange\\served\\done
"""),
("""        arena_ask_value:
""","""        arena_handler_name_to_int:
            arena :@KernelArena
            @KernelLmx: handler name
            return: int
            # whether the handler has an input of that name
            declares:
                cells :@@ (cast: (@@) handler\\storage)
                at :size_t 0U
                while: at < length(handler)
                    declared :@KernelLmx 0
                    if: Printer\\arena_place\\field(arena cells + at) = Printer\\field\\declaration
                        Builder\\arena_place_declared_to_ref_lmx\\head(arena cells + at @declared)
                    if: Printer\\arena_place\\field(arena cells + at) = Printer\\field\\record
                        declared := Names\\arena_slot\\lookup(arena cells + at)
                    if: declared != 0 && Printer\\arena_name_word\\equals(arena declared (cast: (@char) name\\storage)) != 0
                        return: 1
                    at := at + 1U
                return: 0
        ---
        arena_expired:
            arena :@KernelArena
            wait :@ExchangeWait
            return: int
            # THE TIME HAS RUN OUT, a turn of its own: the handler gets the Thread asked and the formed actuals in their order, and `time`, the milliseconds since the letter left, and `state` by their names, where it declares them.
            # The wait stays, for a late reply still calls its answers («Expiry alone neither cancels work, deletes routes, suppresses a late answer», 15.11.2), but not where the Thread has stopped
            unanswered:
                wait\\told := 1
                wait\\ahead := 0U
                ask :@ExchangeAsk (cast: (@ExchangeAsk) wait\\late)
                wait\\late := 0
                came :@byte Records\\arena_description_source\\write(arena, Types\\arena_to_ref_lmx\\thread_pointer(arena), @(wait\\to))
                passed :int (cast: (int) (Clock\\ulong\\now() - wait\\posted))
                timed :@KernelLmx Names\\arena_bytes_count\\intern(arena "time" 4U)
                stated :@KernelLmx Names\\arena_bytes_count\\intern(arena "state" 5U)
                value :@StaticValue (cast: (@StaticValue) Memory\\count_size\\allocate(1U sizeof(StaticValue)))
                result :int Exchange\\served\\memory
                if: came != 0 && value != 0 && timed != 0 && stated != 0 && Exchange\\arena_ask_to_int\\handed(arena ask) = 0
                    size_t: named := 0U, plain := 0U
                    if: Exchange\\arena_handler_name_to_int\\declares(arena ask\\handler timed) != 0
                        named := named + 1U
                    if: Exchange\\arena_handler_name_to_int\\declares(arena ask\\handler stated) != 0
                        named := named + 1U
                    if: (cast: (size_t) Exchange\\arena_ask_to_int\\takes(arena ask)) > named
                        plain := length(ask\\inputs)
                    whole :@KernelLmx Graph\\arena_parent_count\\create(arena 0 plain + named)
                    if: whole != 0
                        slots :@@ (cast: (@@) whole\\storage)
                        if: plain != 0U
                            Memory\\destination_source_count\\copy(slots ask\\inputs\\storage plain * sizeof(@))
                            slots[0] := (cast: (@) came)
                        put :size_t plain
                        if: Exchange\\arena_handler_name_to_int\\declares(arena ask\\handler timed) != 0
                            slots[put] := (cast: (@) Records\\arena_description_source\\write(arena, Types\\arena_to_ref_lmx\\integer(arena), @passed))
                            Names\\arena_slot_record\\rename(arena slots + put timed)
                            put := put + 1U
                        if: Exchange\\arena_handler_name_to_int\\declares(arena ask\\handler stated) != 0
                            slots[put] := (cast: (@) Records\\arena_description_source\\write(arena, Types\\arena_to_ref_lmx\\integer(arena), @(wait\\state)))
                            Names\\arena_slot_record\\rename(arena slots + put stated)
                        words :@char 0
                        result := Exchange\\arena_method_inputs_value_words\\called(arena ask\\handler whole value 0 1 @words)
                        if: result = Exchange\\served\\thrown
                            Memory\\address\\free(value\\rule)
                            result := Exchange\\served\\refused
                        if: result = Exchange\\served\\refused
                            Platform\\text\\line(words)
                Memory\\address\\free(value)
                Exchange\\ask\\released(ask)
                if: wait\\state = Exchange\\delivery\\stopped
                    gone :@ExchangeWait Exchange\\arena_number\\taken(arena wait\\number)
                    if: gone != 0
                        Exchange\\wait_to_int\\released(gone)
                return: result
        ---
        arena_ask_value:
"""),
("""                # the prepared call goes over to the Thread as a letter that has come does, with its names, on which the actuals by name stand
                both :@KernelLmx Graph\\arena_parent_count\\create(ask\\donor 0 2U)
                if: both = 0
                    return: Exchange\\served\\memory
                ((cast: (@@) both\\storage))[0] := (cast: (@) ask\\path)
                ((cast: (@@) both\\storage))[1] := (cast: (@) ask\\inputs)
                handed :@ (cast: (@) both)
                if: Ownership\\destination_source_handed_count_to_int\\attach(arena ask\\donor @handed 1U) != 0
                    return: Exchange\\served\\memory
                Ownership\\arena\\release(ask\\donor)
                ask\\donor := 0
""","""                if: Exchange\\arena_ask_to_int\\handed(arena ask) != 0
                    return: Exchange\\served\\memory
"""),
("""            # whether the destination of an answer has any input
            takes:
""","""            # the prepared call goes over to the Thread as a letter that has come does, with its names, on which the actuals by name stand; 1 where memory is short
            handed:
                both :@KernelLmx Graph\\arena_parent_count\\create(ask\\donor 0 2U)
                if: both = 0
                    return: 1
                ((cast: (@@) both\\storage))[0] := (cast: (@) ask\\path)
                ((cast: (@@) both\\storage))[1] := (cast: (@) ask\\inputs)
                given :@ (cast: (@) both)
                if: Ownership\\destination_source_handed_count_to_int\\attach(arena ask\\donor @given 1U) != 0
                    return: 1
                Ownership\\arena\\release(ask\\donor)
                ask\\donor := 0
                return: 0
            # how many inputs the destination of an answer, or a handler, has
            takes:
"""),
("""has := (cast: (int) (Interpreter\\state_group_label_to_size_t\\inputs(state group 0) != 0U))""","""has := (cast: (int) Interpreter\\state_group_label_to_size_t\\inputs(state group 0))"""),
])
lay('walk.lm2',[("""                catches :@KernelLmx 0
                at :size_t 0U
""","""                catches :@KernelLmx 0
                lates :@KernelLmx 0
                limits :@KernelLmx 0
                at :size_t 0U
"""),("""                                    catches := (cast: (@KernelLmx) parts[at])
                                else:
                                    if: part_field != Printer\\field\\comment && part_field != Printer\\field\\skip
""","""                                    catches := (cast: (@KernelLmx) parts[at])
                                    at := at + 1U
                                    continue
                                if: part_field = Printer\\field\\frame && Walk\\lmx_text_to_int\\among(part_name "unanswered") != 0 && lates = 0
                                    lates := (cast: (@KernelLmx) parts[at])
                                    at := at + 1U
                                    continue
                                if: part_field = Printer\\field\\frame && Walk\\lmx_text_to_int\\among(part_name "timeout") != 0 && limits = 0
                                    limits := (cast: (@KernelLmx) parts[at])
                                else:
                                    if: part_field != Printer\\field\\comment && part_field != Printer\\field\\skip
"""),("(a part of it other than one ask, one answer, one undelivered and one catch)","(a part of it that the book does not name, or one written twice)"),
("|| (catches != 0 && length(catches) != 0U)))\n","|| (catches != 0 && length(catches) != 0U) || (lates != 0 && length(lates) != 0U)))\n"),
("""\\held(state catches "wait_lmx" serial indent + 4U text)
""","""\\held(state catches "wait_lmx" serial indent + 4U text)
                    if: outcome = 0 && lates != 0 && length(lates) != 0U
                        outcome := Walk\\state_handler_word_serial_indent_text_to_int\\bound(state lates "wait_late_ask" serial indent + 4U text)
                    if: outcome = 0 && limits != 0
                        outcome := Walk\\state_handler_word_serial_indent_text_to_int\\limited(state limits "wait_milliseconds" serial indent + 4U text)
"""),
("""            # the block as it stands in the graph of the program
            standing:
""","""            # `timeout: ms: time :int 500`, a setting (15.11.2), computed where the post is formed
            limited:
                arena :@KernelArena state\\arena
                unit_slot :@@ (cast: (@@) handler\\storage)
                unit_name :@KernelLmx 0
                if: length(handler) = 1U
                    unit_name := Names\\arena_slot\\lookup(arena unit_slot)
                if: unit_name = 0 || Printer\\arena_place\\field(arena unit_slot) != Printer\\field\\frame || Printer\\arena_name_word\\equals(arena unit_name "ms") = 0
                    state\\wanted := unit_name
                    return: Walk\\state_form_to_int\\note(state "post (a timeout other than `ms: time`)")
                unit :@KernelLmx (cast: (@KernelLmx) unit_slot@)
                setting :@@ (cast: (@@) unit\\storage)
                declared :@KernelLmx 0
                if: length(unit) = 1U
                    Builder\\arena_place_declared_to_ref_lmx\\head(arena setting @declared)
                    if: declared = 0
                        declared := Names\\arena_slot\\lookup(arena setting)
                if: declared = 0 || Printer\\arena_name_word\\equals(arena declared "time") = 0
                    state\\wanted := declared
                    return: Walk\\state_form_to_int\\note(state "post (a timeout other than `ms: time`)")
                outcome :int Walk\\state_word_number_indent_text_to_int\\opened(state word serial indent text)
                if: outcome != 0
                    return: outcome
                LowerOut\\text_word_to_int\\add(text "lm_w")
                LowerOut\\text_number_to_int\\write(text serial)
                LowerOut\\text_word_to_int\\add(text ", (cast: (longlong) (")
                if: Printer\\arena_place\\field(arena setting) = Printer\\field\\declaration
                    outcome := Walk\\state_slot_indent_text_to_int\\expression(state (cast: (@@) ((cast: (@KernelLmx) setting@))\\storage) + 2U indent text)
                else:
                    written :@KernelLmx Printer\\arena_record_part_to_ref_lmx\\text(arena Printer\\arena_slot_to_ref_byte\\recorded(arena setting) Printer\\part\\value 0U)
                    if: written = 0
                        return: Walk\\state_form_to_int\\note(state "post (a timeout with no number)")
                    LowerOut\\text_lmx_to_int\\add(text written)
                if: outcome != 0
                    return: outcome
                if: LowerOut\\text_word_to_int\\add(text ")))\\n") != 0
                    return: 2
                return: 0
            # the block as it stands in the graph of the program
            standing:
"""),
])
