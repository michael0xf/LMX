# apply_walk.py FILE: `post:` with `ask` and `answer` in the translator (walk.lm2)
import sys
p=sys.argv[1]; t=open(p,encoding='utf-8').read()
def r(o,n):
    global t
    assert t.count(o)==1,(t.count(o),o[:80]); t=t.replace(o,n)
r("""                if: Walk\\lmx_text_to_int\\among(name "throws") != 0
                    return: Walk\\state_slot_indent_text_to_int_faults\\listing(state slot indent text)
""","""                if: Walk\\lmx_text_to_int\\among(name "throws") != 0
                    return: Walk\\state_slot_indent_text_to_int_faults\\listing(state slot indent text)
                if: Walk\\lmx_text_to_int\\among(name "post") != 0 && length(body) != 0U && Walk\\lmx_text_to_int\\among(Names\\arena_slot\\lookup(arena inner) "ask answer timeout undelivered unanswered catch") != 0
                    return: Walk\\state_slot_indent_text_to_int_post\\posted(state slot indent text)
""")
i=t.rindex("    end: Walk")
t=t[:i]+r"""        ---
        # A CALL TO ANOTHER THREAD, `post:` with `ask` and `answer` (html LMX_semantics 15.11; kernel/exchange.lm2, which its lines call). Everything is looked at, and every actual computed, before the letter is laid
        # among those that leave at the end of the turn
        state_slot_indent_text_to_int_post:
            state :@WalkState
            slot :@@
            indent :size_t
            text :@LowerText
            return: int
            posted:
                arena :@KernelArena state\arena
                holder :@KernelLmx (cast: (@KernelLmx) slot@)
                parts :@@ (cast: (@@) holder\storage)
                asks :@KernelLmx 0
                answers :@KernelLmx 0
                at :size_t 0U
                while: at < length(holder)
                    part_name :@KernelLmx Names\arena_slot\lookup(arena parts + at)
                    part_field :int Printer\arena_place\field(arena parts + at)
                    if: part_field = Printer\field\frame && Walk\lmx_text_to_int\among(part_name "ask") != 0 && asks = 0
                        asks := (cast: (@KernelLmx) parts[at])
                    else:
                        if: part_field = Printer\field\frame && Walk\lmx_text_to_int\among(part_name "answer") != 0 && answers = 0
                            answers := (cast: (@KernelLmx) parts[at])
                        else:
                            if: part_field != Printer\field\comment && part_field != Printer\field\skip
                                state\wanted := part_name
                                return: Walk\state_form_to_int\note(state "post (a part of it other than one ask and one answer)")
                    at := at + 1U
                if: asks = 0 || length(asks) = 0U
                    return: Walk\state_rule_to_int\refuse(state "post: asks nothing: it has no `ask:` with a call")
                if: answers != 0 && length(answers) != 0U && length(asks) != 1U
                    return: Walk\state_form_to_int\note(state "post (several asks with answers)")
                serial :size_t state\array_serial
                state\array_serial := state\array_serial + 1U
                waits :int (cast: (int) (answers != 0 && length(answers) != 0U))
                if: LowerOut\text_count_to_int\spaces(text indent) != 0 || LowerOut\text_word_to_int\add(text "if: 1\n") != 0
                    return: 2
                outcome :int 0
                if: waits != 0
                    outcome := Walk\state_word_number_indent_text_to_int\opened(state "post_wait" serial indent + 4U text)
                    if: outcome = 0 && LowerOut\text_word_to_int\add(text ")\n") != 0
                        outcome := 2
                    rows :@@ (cast: (@@) answers\storage)
                    row :size_t 0U
                    while: outcome = 0 && row < length(answers)
                        outcome := Walk\state_slot_serial_answer_indent_text_to_int\row(state rows + row serial 1 waits indent + 4U text)
                        row := row + 1U
                asked :@@ (cast: (@@) asks\storage)
                ask_at :size_t 0U
                while: outcome = 0 && ask_at < length(asks)
                    outcome := Walk\state_slot_serial_answer_indent_text_to_int\row(state asked + ask_at serial 0 waits indent + 4U text)
                    ask_at := ask_at + 1U
                return: outcome
        ---
        state_word_number_indent_text_to_int:
            state :@WalkState
            word :@char
            number :size_t
            indent :size_t
            text :@LowerText
            return: int
            # the head of a line that calls a group of Exchange, `lm_w3 :@ExchangeWait Exchange…(` for the wait, `lm_k4 :@ExchangeAsk …(` for a call that is formed, the call alone for the others
            opened:
                callee :@KernelLmx Walk\state_text_text_to_ref_lmx\library(state "Exchange" word)
                if: callee = 0
                    return: Walk\state_form_to_int\note(state "post (the kernel of the program has no Exchange)")
                if: LowerOut\text_count_to_int\spaces(text indent) != 0
                    return: 2
                if: Memory\left_right\compare(word "post_wait") = 0
                    LowerOut\text_word_to_int\add(text "lm_w")
                    LowerOut\text_number_to_int\write(text number)
                    LowerOut\text_word_to_int\add(text " :@ExchangeWait ")
                if: Memory\left_right\compare(word "post_to_names_actuals") = 0 || Memory\left_right\compare(word "post_names_actuals") = 0
                    LowerOut\text_word_to_int\add(text "lm_k")
                    LowerOut\text_number_to_int\write(text number)
                    LowerOut\text_word_to_int\add(text " :@ExchangeAsk ")
                state\callee := callee
                if: Walk\state_slot_text_to_int\named_path(state 0 text) != 0 || LowerOut\text_char_to_int\put(text '(') != 0
                    return: 2
                state\callee := 0
                return: 0
            # `lm_k4` as an actual
            ask:
                LowerOut\text_word_to_int\add(text "lm_k")
                return: LowerOut\text_number_to_int\write(text number)
        ---
        state_slot_serial_answer_indent_text_to_int:
            state :@WalkState
            slot :@@
            serial :size_t
            answer :int
            waits :int
            indent :size_t
            text :@LowerText
            return: int
            # one row of `ask:` or of `answer:`, a path of names that ends in a call; of an ask the first step is the Thread that is asked
            row:
                arena :@KernelArena state\arena
                field :int Printer\arena_place\field(arena slot)
                if: field = Printer\field\comment || field = Printer\field\skip
                    return: 0
                name :@KernelLmx Names\arena_slot\lookup(arena slot)
                if: field != Printer\field\frame || name = 0 || Printer\arena_name_word\equals(arena name "\\") = 0
                    state\wanted := name
                    return: Walk\state_form_to_int\note(state "post (a row that is no path to a method)")
                path :@KernelLmx (cast: (@KernelLmx) slot@)
                steps :@@ (cast: (@@) path\storage)
                count :size_t length(path)
                last :@@ steps + (count - 1U)
                actuals :@KernelLmx 0
                if: Printer\arena_place\field(arena last) = Printer\field\frame
                    actuals := (cast: (@KernelLmx) last@)
                if: answer = 0 && actuals = 0
                    return: Walk\state_rule_to_int\refuse(state "ask: names a method and does not call it")
                given :size_t 0U
                if: actuals != 0
                    given := length(actuals)
                from :size_t 1U
                if: answer != 0
                    from := 0U
                if: count - from < 2U
                    return: Walk\state_form_to_int\note(state "post (a method that stands in no group of the Thread's graph)")
                # the names, and of an answer the method itself: it is the sender's own
                step :size_t from
                here :@KernelLmx state\method
                while: here != 0 && here\parent != 0
                    here := here\parent
                while: step < count
                    step_name :@KernelLmx Names\arena_slot\lookup(arena steps + step)
                    if: step_name = 0 || (step + 1U < count && Printer\arena_place\field(arena steps + step) != Printer\field\atom)
                        return: Walk\state_form_to_int\note(state "post (a step of the path that is no name)")
                    if: answer != 0
                        found :@@ Walk\arena_named_to_ref_ref\found(arena here step_name)
                        if: found = 0
                            state\wanted := step_name
                            return: Walk\state_form_to_int\note(state "post (an answer by a path that does not begin at the root)")
                        here := (cast: (@KernelLmx) found@)
                    step := step + 1U
                # the actuals first, each in a place of its own, in their order
                places :size_t state\array_serial
                state\array_serial := state\array_serial + given + 1U
                values :@@ 0
                if: actuals != 0
                    values := (cast: (@@) actuals\storage)
                types :@@ (cast: (@@) Arena\arena_count_alignment\allocate(arena, (given + 1U) * sizeof(@), sys.alignof(@)))
                if: types = 0
                    return: 2
                at :size_t 0U
                while: at < given
                    shown :@WalkType Walk\state_to_ref_type\cell(state)
                    if: shown = 0
                        return: 2
                    typed :int Walk\state_slot_out_to_int\type(state values + at shown)
                    kind :@KernelLmx shown\type
                    several :int shown\several
                    state\top := state\top - 1U
                    if: Printer\arena_name_word\equals(arena Names\arena_slot\lookup(arena values + at) ":=") != 0 && Printer\arena_place\field(arena values + at) = Printer\field\frame
                        return: Walk\state_form_to_int\note(state "post (an actual by its name)")
                    if: typed != 0
                        return: typed
                    word :@KernelLmx 0
                    if: kind != 0 && Walk\arena_type_to_int\number(arena kind) != 0
                        word := Types\arena_type_to_ref_lmx\system_name(arena kind)
                    if: word = 0
                        return: Walk\state_form_to_int\note(state "post (an actual that is no number)")
                    if: several != 0
                        return: Walk\state_rule_to_int\refuse(state "post: the TYPE of the operation is one on one platform of the product and another on another: a `cast:` says which is meant")
                    types[at] := (cast: (@) word)
                    LowerOut\text_count_to_int\spaces(text indent)
                    LowerOut\text_word_to_int\add(text "lm_p")
                    LowerOut\text_number_to_int\write(text places + at)
                    LowerOut\text_word_to_int\add(text " :")
                    LowerOut\text_lmx_to_int\add(text word)
                    if: LowerOut\text_char_to_int\put(text ' ') != 0
                        return: 2
                    part :int Walk\state_slot_indent_text_to_int\expression(state values + at indent text)
                    if: part != 0
                        return: part
                    if: LowerOut\text_char_to_int\put(text '\n') != 0
                        return: 2
                    at := at + 1U
                number :size_t places + given
                outcome :int 0
                if: answer = 0
                    outcome := Walk\state_word_number_indent_text_to_int\opened(state "post_to_names_actuals" number indent text)
                    if: outcome = 0
                        outcome := Walk\state_slot_indent_text_to_int\expression(state steps indent text)
                    LowerOut\text_word_to_int\add(text ", ")
                else:
                    outcome := Walk\state_word_number_indent_text_to_int\opened(state "post_names_actuals" number indent text)
                if: outcome != 0
                    return: outcome
                LowerOut\text_number_to_int\write(text count - from)
                LowerOut\text_word_to_int\add(text "U, ")
                LowerOut\text_number_to_int\write(text given)
                if: LowerOut\text_word_to_int\add(text "U)\n") != 0
                    return: 2
                step := from
                while: step < count
                    outcome := Walk\state_word_number_indent_text_to_int\opened(state "ask_text" number indent text)
                    if: outcome != 0
                        return: outcome
                    Walk\state_word_number_indent_text_to_int\ask(state "" number indent text)
                    LowerOut\text_word_to_int\add(text ", \"")
                    LowerOut\text_lmx_to_int\add(text Names\arena_slot\lookup(arena steps + step))
                    if: LowerOut\text_word_to_int\add(text "\")\n") != 0
                        return: 2
                    step := step + 1U
                at := 0U
                while: at < given
                    outcome := Walk\state_word_number_indent_text_to_int\opened(state "ask_type_place" number indent text)
                    if: outcome != 0
                        return: outcome
                    Walk\state_word_number_indent_text_to_int\ask(state "" number indent text)
                    LowerOut\text_word_to_int\add(text ", \"")
                    LowerOut\text_lmx_to_int\add(text (cast: (@KernelLmx) types[at]))
                    LowerOut\text_word_to_int\add(text "\", @lm_p")
                    LowerOut\text_number_to_int\write(text places + at)
                    if: LowerOut\text_word_to_int\add(text ")\n") != 0
                        return: 2
                    at := at + 1U
                if: answer != 0
                    outcome := Walk\state_word_number_indent_text_to_int\opened(state "wait_ask" number indent text)
                    if: outcome != 0
                        return: outcome
                    LowerOut\text_word_to_int\add(text "lm_w")
                    LowerOut\text_number_to_int\write(text serial)
                    LowerOut\text_word_to_int\add(text ", ")
                    Walk\state_word_number_indent_text_to_int\ask(state "" number indent text)
                else:
                    outcome := Walk\state_word_number_indent_text_to_int\opened(state "post_ask_wait" number indent text)
                    if: outcome != 0
                        return: outcome
                    Walk\state_word_number_indent_text_to_int\ask(state "" number indent text)
                    LowerOut\text_word_to_int\add(text ", ")
                    if: waits != 0
                        LowerOut\text_word_to_int\add(text "lm_w")
                        LowerOut\text_number_to_int\write(text serial)
                    else:
                        LowerOut\text_char_to_int\put(text '0')
                if: LowerOut\text_word_to_int\add(text ")\n") != 0
                    return: 2
                return: 0
"""+t[i:]
open(p,'w',encoding='utf-8').write(t)
