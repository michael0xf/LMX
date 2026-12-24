# apply_catch.py FOLDER: `catch:` of a post (15.11, 10.3; fable_pc, THREAD-OF-A-PROGRAM-20261223, and opus on :1707); layout, exchange, walk, platform of FOLDER, after apply_handler.py
import sys,os
d=sys.argv[1]
def lay(name,prs):
    p=os.path.join(d,name); t=open(p,encoding='utf-8').read()
    for o,n in prs:
        assert t.count(o)==1,(name,t.count(o),o[:100]); t=t.replace(o,n)
    open(p,'w',encoding='utf-8').write(t); print(name,len(prs))
lay('platform.lm2',[("""            abort:
                c.fputs(text c.stderr)
""","""            # a line for whoever runs the program, not part of what it writes
            warn:
                c.fflush(c.stdout)
                c.fputs(text c.stderr)
                c.fputs("\\n" c.stderr)
                c.fflush(c.stderr)
            abort:
                c.fputs(text c.stderr)
""")])
lay('layout.lm2',[("""            lost :@
            to :@KernelLmx
""","""            lost :@
            to :@KernelLmx
            # the container `catch:` of the post, in the graph of the program: a declared failure of the asked method calls its body of that name
            caught :@KernelLmx
            # what is known of the delivery (15.11.1): 0 on its way, 1 the call was begun and its Thread stopped
            state :int
""")])
lay('exchange.lm2',[("""            value :size_t 4U
            count :size_t 5U
""","""            value :size_t 4U
            # of a call: the names of the failures the post handles, or 0
            handles :size_t 5U
            count :size_t 6U
"""),("""            refusal :int 3
""","""            refusal :int 3
            # the method threw a failure that the post handles: in `value` a Structure of its name and its values
            failure :int 4
            # the call was begun, a failure that nobody handles stopped the Thread: the words in `value`
            stopped :int 5
"""),("""            refused :int 1
            memory :int 2
""","""            refused :int 1
            memory :int 2
            # the method threw; the name is in the value's rule
            thrown :int 3
"""),("""                if: kind != Exchange\\kinds\\call && kind != Exchange\\kinds\\reply && kind != Exchange\\kinds\\refusal
""","""                if: kind < Exchange\\kinds\\call || kind > Exchange\\kinds\\stopped
"""),("""            @KernelLmx: path inputs
            value :@byte
            return: @KernelLmx
""","""            @KernelLmx: path inputs
            value :@byte
            handles :@KernelLmx 0
            return: @KernelLmx
"""),("""                slots[Exchange\\fields\\value] := value
""","""                slots[Exchange\\fields\\value] := value
                slots[Exchange\\fields\\handles] := handles
"""),("""            wait :ulonglong
            return: int
            # the ask is formed and leaves with the turn; 1 where it could not be formed, and nothing is sent
""","""            wait :ulonglong
            container :@KernelLmx 0
            return: int
            # the ask is formed and leaves with the turn; 1 where it could not be formed, and nothing is sent
"""),("""payload(ask\\donor Exchange\\kinds\\call wait ask\\path ask\\inputs 0), ask\\donor)
""","""payload(ask\\donor Exchange\\kinds\\call wait ask\\path ask\\inputs 0 Exchange\\arena_donor_container_to_ref_lmx\\names(arena ask\\donor container)), ask\\donor)
"""),("""                    if: Exchange\\wait_lost_ask\\kept(wait ask) != 0
                        ask\\failed := 1
""","""                    container := wait\\caught
                    if: Exchange\\wait_lost_ask\\kept(wait ask) != 0
                        ask\\failed := 1
"""),("""arena(Thread\\ref_lmx\\current()) ask number)
""","""arena(Thread\\ref_lmx\\current()) ask number container)
"""),("""            sent:
                number :ulonglong 0ULL
""","""            sent:
                number :ulonglong 0ULL
                container :@KernelLmx 0
"""),("""        post_lmx:
""","""        wait_lmx:
            wait :@ExchangeWait
            container :@KernelLmx
            return: int
            # the `catch:` of the post, bound before the letter leaves
            caught:
                if: wait = 0 || container = 0
                    return: 1
                wait\\caught := container
                return: 0
        ---
        arena_donor_container_to_ref_lmx:
            @KernelArena: arena donor
            container :@KernelLmx
            return: @KernelLmx
            # the names of the bodies of a `catch:`, for the letter: the recipient, who knows the method, holds them against its `throws:`; 0 where there are none
            names:
                if: container = 0
                    return: 0
                cells :@@ (cast: (@@) container\\storage)
                size_t: at := 0U, count := 0U
                while: at < length(container)
                    if: Printer\\arena_place\\field(arena cells + at) = Printer\\field\\frame && Names\\arena_slot\\lookup(arena cells + at) != 0
                        count := count + 1U
                    at := at + 1U
                if: count = 0U
                    return: 0
                made :@KernelLmx Graph\\arena_parent_count\\create(donor 0 count)
                if: made = 0
                    return: 0
                put :size_t 0U
                at := 0U
                while: at < length(container)
                    name :@KernelLmx Names\\arena_slot\\lookup(arena cells + at)
                    if: Printer\\arena_place\\field(arena cells + at) = Printer\\field\\frame && name != 0
                        ((cast: (@@) made\\storage))[put] := (cast: (@) Names\\arena_bytes_count\\intern(donor (cast: (@char) name\\storage) length(name)))
                        put := put + 1U
                    at := at + 1U
                return: made
        ---
        handles_text_count_to_int:
            handles :@KernelLmx
            const: text :@char
            count :size_t
            return: int
            # whether the post handles a failure of that name
            named:
                at :size_t 0U
                while: handles != 0 && at < length(handles)
                    one :@KernelLmx (cast: (@KernelLmx) ((cast: (@@) handles\\storage))[at])
                    if: one != 0 && length(one) = count && Memory\\left_right_count\\compare(one\\storage text count) = 0
                        return: 1
                    at := at + 1U
                return: 0
        ---
        arena_method_handles_to_int:
            arena :@KernelArena
            @KernelLmx: method handles
            return: int
            # whether every failure that the method declares has a body in the post: «declared exits are checked» before the call (15.11.1), and a post cannot propagate one outward, its turn being over
            covered:
                if: method = 0
                    return: 1
                cells :@@ (cast: (@@) method\\storage)
                size_t: at := 0U, declares := 0U
                while: at < length(method)
                    word :@KernelLmx Names\\arena_slot\\lookup(arena cells + at)
                    if: word != 0 && Printer\\arena_place\\field(arena cells + at) = Printer\\field\\frame && Printer\\arena_name_word\\equals(arena word "throws") != 0
                        declares := declares + 1U
                    at := at + 1U
                if: declares = 0U
                    return: 1
                state :@WalkState Walk\\arena_to_ref_state\\open(arena)
                if: state = 0
                    return: 0
                state\\method := method
                own :c.FailureList sys.c\\zero(c.FailureList)
                all :int (cast: (int) (Walk\\state_method_faults_to_int\\listed(state method @own) = 0))
                listed :@@ own\\names
                at := 0U
                while: all != 0 && at < own\\count
                    declared :@KernelLmx (cast: (@KernelLmx) listed[at])
                    all := Exchange\\handles_text_count_to_int\\named(handles (cast: (@char) declared\\storage) length(declared))
                    at := at + 1U
                Memory\\address\\free(own\\names)
                Walk\\state_to_int\\release(state)
                return: all
        ---
        post_lmx:
"""),("""                words@ := rule
                if: rule = 0
                    words@ := "the call was refused"
""","""                words@ := rule
                if: rule = 0
                    words@ := "the call was refused"
                if: value\\rule != 0 && flow != Interpreter\\flows\\memory
                    return: Exchange\\served\\thrown
"""),("""                Memory\\address\\free(value)
                if: answer = Exchange\\served\\refused
                    if: Exchange\\arena_from_to_wait_words\\refused(arena Thread\\ref_lmx\\current() asker wait@ words) != 0
                        return: Exchange\\served\\memory
                return: answer
""","""                if: answer = Exchange\\served\\thrown
                    answer := Exchange\\arena_asker_wait_name_handles\\failed(arena asker wait@ value\\rule handles)
                    Memory\\address\\free(value\\rule)
                Memory\\address\\free(value)
                if: answer = Exchange\\served\\refused
                    if: Exchange\\arena_from_to_wait_words\\refused(arena Thread\\ref_lmx\\current() asker wait@ words) != 0
                        return: Exchange\\served\\memory
                return: answer
        ---
        arena_asker_wait_name_handles:
            arena :@KernelArena
            asker :@KernelLmx
            wait :ulonglong
            name :@char
            handles :@KernelLmx
            return: int
            # THE METHOD THREW. The post has a body of that name: the failure goes back, and the Thread lives on. It has none, and then the failure is an implicit one (a declared one was refused at the check): it «reaches the
            # executing Message's root and stops that object's execution (`running = 0`)» (:1707). The turn has failed and its letters are dropped, but the asker's one letter goes outside of them, before the Thread is down
            failed:
                me :@KernelLmx Thread\\ref_lmx\\current()
                count :size_t Memory\\text\\measure(name)
                donor :@KernelArena 0
                if: wait != 0ULL
                    donor := Message\\canonical_chunk_size\\open(Types\\arena_to_ref_KernelArena\\canonical(arena), arena\\chunk_size)
                    if: donor = 0
                        return: Exchange\\served\\memory
                if: Exchange\\handles_text_count_to_int\\named(handles name count) != 0
                    if: donor = 0
                        return: Exchange\\served\\done
                    pair :@KernelLmx Graph\\arena_parent_count\\create(donor 0 2U)
                    if: pair != 0
                        ((cast: (@@) pair\\storage))[0] := (cast: (@) Names\\arena_bytes_count\\intern(donor name count))
                        ((cast: (@@) pair\\storage))[1] := (cast: (@) Graph\\arena_parent_count\\create(donor 0 0U))
                        if: Exchange\\arena_from_to_payload_donor\\posted(arena me asker Exchange\\arena_kind_wait_path_inputs_value\\payload(donor Exchange\\kinds\\failure wait 0 0 (cast: (@byte) pair)) donor) = 0
                            return: Exchange\\served\\done
                    Ownership\\arena\\release(donor)
                    return: Exchange\\served\\memory
                Platform\\text\\warn("a Thread stops: a call that a letter asked for failed, and nobody catches it:")
                Platform\\text\\warn(name)
                fields :@ThreadFields Thread\\item_to_ref_ThreadFields\\fields(me)
                if: fields != 0
                    Memory\\flag_value\\store(fields\\running 0)
                if: donor != 0
                    held :@KernelLmx Names\\arena_bytes_count\\intern(donor name count + 1U)
                    letter :@KernelLmx Deliver\\arena_destination_payload\\create(donor me Exchange\\arena_kind_wait_path_inputs_value\\payload(donor Exchange\\kinds\\stopped wait 0 0 (cast: (@byte) held)))
                    gone :int 0
                    if: letter != 0 && Exchange\\item_destination_to_int\\near(me asker) != 0
                        gone := (cast: (int) (Deliver\\arena_postman_letter_destination_donor\\send(arena me letter asker donor) = Deliver\\status\\ok))
                    if: gone = 0
                        Ownership\\arena\\release(donor)
                return: Exchange\\served\\memory
"""),("""                words :@char 0
                # EVERY ASK THAT HAS A WAIT""","""                words :@char 0
                handles :@KernelLmx (cast: (@KernelLmx) Exchange\\letter_index\\cell(letter Exchange\\fields\\handles))
                asked :@KernelLmx Exchange\\arena_root_path\\method(arena Thread\\item_to_ref_lmx\\graph(Thread\\ref_lmx\\current()) path)
                if: Exchange\\arena_method_handles_to_int\\covered(arena asked handles) = 0
                    Memory\\address\\free(value)
                    if: Exchange\\arena_from_to_wait_words\\refused(arena Thread\\ref_lmx\\current() asker wait@ "the method declares a failure that the post has no catch for") != 0
                        return: Exchange\\served\\memory
                    return: Exchange\\served\\refused
                # EVERY ASK THAT HAS A WAIT"""),("called(arena Exchange\\arena_root_path\\method(arena Thread\\item_to_ref_lmx\\graph(Thread\\ref_lmx\\current()) path) inputs value","called(arena asked inputs value"),
("""                if: outcome = Exchange\\served\\refused
                    Platform\\text\\line(words)
                return: outcome
""","""                if: outcome = Exchange\\served\\thrown
                    # a call of the sender's own that throws: nobody is left to catch it
                    Memory\\address\\free(value\\rule)
                    value\\rule := 0
                    outcome := Exchange\\served\\refused
                if: outcome = Exchange\\served\\refused
                    Platform\\text\\line(words)
                return: outcome
"""),("""                if: came_value = 0
                    Exchange\\wait_to_int\\released(held)
                    return: Exchange\\served\\done
""","""                # the call was begun and its Thread stopped (:1707): nothing of the program is called, for no time has run out; the state of the delivery is written, and the wait is closed
                if: Exchange\\letter_to_int\\kind(letter) = Exchange\\kinds\\stopped && came_value != 0
                    held\\state := 1
                    Platform\\text\\line("a call of a post was begun and its Thread stopped, for a failure that nobody catches:")
                    Platform\\text\\line((cast: (@char) ((cast: (@KernelLmx) came_value))\\storage))
                    Exchange\\wait_to_int\\released(held)
                    return: Exchange\\served\\done
                if: Exchange\\letter_to_int\\kind(letter) = Exchange\\kinds\\failure && came_value != 0
                    thrown :int Exchange\\arena_wait_pair\\caught(arena held (cast: (@KernelLmx) came_value))
                    Exchange\\wait_to_int\\released(held)
                    return: thrown
                if: came_value = 0
                    Exchange\\wait_to_int\\released(held)
                    return: Exchange\\served\\done
"""),("""        arena_wait:
            arena :@KernelArena
            wait :@ExchangeWait
""","""        arena_wait_pair:
            arena :@KernelArena
            wait :@ExchangeWait
            pair :@KernelLmx
            return: int
            # a declared failure: «The associated ordinary catch receives its name and payload» (15.11.2): the body of that name in the container is called, the container's DATA its inputs, a call of the sender's own turn
            caught:
                if: wait\\caught = 0 || length(pair) != 2U
                    return: Exchange\\served\\done
                name :@KernelLmx (cast: (@KernelLmx) ((cast: (@@) pair\\storage))[0])
                values :@KernelLmx (cast: (@KernelLmx) ((cast: (@@) pair\\storage))[1])
                known :@KernelLmx Names\\arena_bytes_count\\find(arena (cast: (@char) name\\storage) length(name))
                slot :@@ 0
                if: known != 0
                    slot := Walk\\arena_named_to_ref_ref\\found(arena wait\\caught known)
                value :@StaticValue (cast: (@StaticValue) Memory\\count_size\\allocate(1U sizeof(StaticValue)))
                if: slot = 0 || value = 0
                    Memory\\address\\free(value)
                    return: Exchange\\served\\memory
                words :@char 0
                outcome :int Exchange\\arena_method_inputs_value_words\\called(arena (cast: (@KernelLmx) slot@) values value 0 0 @words)
                Memory\\address\\free(value\\rule)
                Memory\\address\\free(value)
                if: outcome = Exchange\\served\\thrown
                    outcome := Exchange\\served\\refused
                if: outcome = Exchange\\served\\refused
                    Platform\\text\\line(words)
                return: outcome
        ---
        arena_wait:
            arena :@KernelArena
            wait :@ExchangeWait
""")])
lay('walk.lm2',[("""                losses :@KernelLmx 0
                at :size_t 0U
""","""                losses :@KernelLmx 0
                catches :@KernelLmx 0
                at :size_t 0U
"""),("""                                losses := (cast: (@KernelLmx) parts[at])
                            else:
                                if: part_field != Printer\\field\\comment && part_field != Printer\\field\\skip
                                    state\\wanted := part_name
                                    return: Walk\\state_form_to_int\\note(state "post (a part of it other than one ask, one answer and one undelivered)")
""","""                                losses := (cast: (@KernelLmx) parts[at])
                            else:
                                if: part_field = Printer\\field\\frame && Walk\\lmx_text_to_int\\among(part_name "catch") != 0 && catches = 0
                                    catches := (cast: (@KernelLmx) parts[at])
                                else:
                                    if: part_field != Printer\\field\\comment && part_field != Printer\\field\\skip
                                        state\\wanted := part_name
                                        return: Walk\\state_form_to_int\\note(state "post (a part of it other than one ask, one answer, one undelivered and one catch)")
"""),("|| (losses != 0 && length(losses) != 0U)))\n","|| (losses != 0 && length(losses) != 0U) || (catches != 0 && length(catches) != 0U)))\n"),
("""                        outcome := Walk\\state_handler_word_serial_indent_text_to_int\\bound(state losses "wait_lost_ask" serial indent + 4U text)
""","""                        outcome := Walk\\state_handler_word_serial_indent_text_to_int\\bound(state losses "wait_lost_ask" serial indent + 4U text)
                    if: outcome = 0 && catches != 0 && length(catches) != 0U
                        outcome := Walk\\state_handler_word_serial_indent_text_to_int\\held(state catches "wait_lmx" serial indent + 4U text)
"""),("""            bound:
                number :size_t state\\array_serial
""","""            # the container of a `catch:` given to its wait, whose bodies are found by their names when a failure comes
            held:
                outcome :int Walk\\state_word_number_indent_text_to_int\\opened(state word serial indent text)
                if: outcome != 0
                    return: outcome
                LowerOut\\text_word_to_int\\add(text "lm_w")
                LowerOut\\text_number_to_int\\write(text serial)
                LowerOut\\text_word_to_int\\add(text ", ")
                outcome := standing()
                if: outcome != 0
                    return: outcome
                if: LowerOut\\text_word_to_int\\add(text ")\\n") != 0
                    return: 2
                return: 0
            # the block as it stands in the graph of the program
            standing:
                kept_callee :@KernelLmx state\\bind_callee
                kept_name :@KernelLmx state\\want_name
                state\\bind_callee := state\\method
                state\\want_name := Names\\arena_address\\lookup(state\\arena (cast: (@) handler))
                written :int Walk\\state_owner_text_to_int\\graph_node(state handler text)
                state\\bind_callee := kept_callee
                state\\want_name := kept_name
                return: written
            bound:
                number :size_t state\\array_serial
"""),("""                kept_callee :@KernelLmx state\\bind_callee
                kept_name :@KernelLmx state\\want_name
                state\\bind_callee := state\\method
                state\\want_name := Names\\arena_address\\lookup(state\\arena (cast: (@) handler))
                outcome := Walk\\state_owner_text_to_int\\graph_node(state handler text)
                state\\bind_callee := kept_callee
                state\\want_name := kept_name
                if: outcome != 0
""","""                outcome := standing()
                if: outcome != 0
"""),("""                    if: actual = 0 && field = Printer\\field\\frame && Walk\\lmx_text_to_int\\among(label "catch") != 0
""","""                    if: field = Printer\\field\\frame && Walk\\lmx_text_to_int\\among(label "catch") != 0
"""),("Walk\\state_unset_to_int\\shadowed(state (cells + caught_at) count actual)","Walk\\state_unset_to_int\\shadowed(state (cells + caught_at) count 0)")])
lay('exchange.lm2',[("""            ended:
                letter :@KernelLmx Exchange\\item_to_ref_lmx\\next(item)
                while: letter != 0
""","""            ended:
                left()
                return: Exchange\\arena_item_success\\boundary(arena item 1)
            # the refusals laid, how many
            left:
                count :int 0
                letter :@KernelLmx Exchange\\item_to_ref_lmx\\next(item)
                while: letter != 0
"""),("""                            Exchange\\arena_from_to_wait_words\\refused(arena item asker number@ "the Thread that was asked has ended")
                    letter := Exchange\\item_to_ref_lmx\\next(item)
                return: Exchange\\arena_item_success\\boundary(arena item 1)
""","""                            Exchange\\arena_from_to_wait_words\\refused(arena item asker number@ "the Thread that was asked has ended")
                            count := count + 1
                    letter := Exchange\\item_to_ref_lmx\\next(item)
                return: count
"""),("""                        before := wait
                    wait := next
                return: lost
""","""                        before := wait
                    wait := next
                # the last turn of the Thread: what is left in its box is answered now, for nobody serves it any more
                down :@ThreadFields Thread\\item_to_ref_ThreadFields\\fields(item)
                if: down != 0
                    if: Memory\\flag\\load(down\\running) = 0 || Memory\\flag\\load(down\\success) != 0
                        if: Exchange\\arena_item_to_int\\left(arena item) != 0
                            return: lost + Exchange\\arena_item_success\\boundary(arena item 1)
                return: lost
"""),("""                return: Thread\\parent_child\\contains(item destination)
""","""                # a Thread that has stopped takes no letter: its maker still holds it, so it can be asked
                if: Thread\\parent_child\\contains(item destination) = 0
                    return: 0
                return: Thread\\item_to_int\\running(destination)
""")])
lay('exchange.lm2',[("""            name :@char
            handles :@KernelLmx
            return: int
            # THE METHOD THREW.""","""            name :@char
            @KernelLmx: handles path
            return: int
            # THE METHOD THREW."""),("failed(arena asker wait@ value\\rule handles)","failed(arena asker wait@ value\\rule handles path)"),
("""                Platform\\text\\warn("a Thread stops: a call that a letter asked for failed, and nobody catches it:")
                Platform\\text\\warn(name)
""","""                told :@LowerText LowerOut\\to_ref_text\\new()
                if: told != 0
                    LowerOut\\text_word_to_int\\add(told "a Thread stops: ")
                    step :size_t 0U
                    while: step < length(path)
                        if: step != 0U
                            LowerOut\\text_char_to_int\\put(told '\\\\')
                        LowerOut\\text_lmx_to_int\\add(told (cast: (@KernelLmx) ((cast: (@@) path\\storage))[step]))
                        step := step + 1U
                    LowerOut\\text_word_to_int\\add(told ", called by a letter, failed, and nobody catches it: ")
                    LowerOut\\text_word_to_int\\add(told name)
                    if: LowerOut\\text_char_to_int\\put(told '\\0') = 0
                        Platform\\text\\warn(told\\bytes)
                    LowerOut\\text_to_int\\release(told)
""")])
