# apply_named.py FOLDER: actuals by name in `post:` (walk.lm2, exchange.lm2 of FOLDER)
import sys,os
d=sys.argv[1]
def lay(name,prs):
    p=os.path.join(d,name); t=open(p,encoding='utf-8').read()
    for o,n in prs:
        assert t.count(o)==1,(name,t.count(o),o[:90]); t=t.replace(o,n)
    open(p,'w',encoding='utf-8').write(t); print(name,len(prs))
lay('exchange.lm2',[("""                ask\\given := ask\\given + 1U
                return: ask\\failed
        ---
""","""                ask\\given := ask\\given + 1U
                return: ask\\failed
        ---
        ask_label:
            ask :@ExchangeAsk
            const: label :@char
            return: int
            # the last actual goes to the input of that name: its cell bears it, and the letter carries it; the recipient, who has the method, finds the input
            named:
                if: ask = 0 || ask\\failed != 0 || ask\\given = 0U
                    return: 1
                slots :@@ (cast: (@@) ask\\inputs\\storage)
                name :@KernelLmx Names\\arena_bytes_count\\intern(ask\\donor label Memory\\text\\measure(label))
                if: name = 0 || Names\\arena_slot_record\\rename(ask\\donor slots + (ask\\given - 1U) name) != 0
                    ask\\failed := 1
                return: ask\\failed
        ---
""")])
lay('walk.lm2',[("""                types :@@ (cast: (@@) Arena\\arena_count_alignment\\allocate(arena, (given + 1U) * sizeof(@), sys.alignof(@)))
                if: types = 0
                    return: 2
                at :size_t 0U
                while: at < given
                    shown :@WalkType Walk\\state_to_ref_type\\cell(state)
                    if: shown = 0
                        return: 2
                    typed :int Walk\\state_slot_out_to_int\\type(state values + at shown)
""","""                types :@@ (cast: (@@) Arena\\arena_count_alignment\\allocate(arena, (given + 1U) * sizeof(@), sys.alignof(@)))
                labels :@@ (cast: (@@) Arena\\arena_count_alignment\\allocate(arena, (given + 1U) * sizeof(@), sys.alignof(@)))
                if: types = 0 || labels = 0
                    return: 2
                at :size_t 0U
                while: at < given
                    # `by := 6`: the value is the second cell, and its name goes with it
                    valued :@@ values + at
                    labels[at] := 0
                    if: Printer\\arena_place\\field(arena valued) = Printer\\field\\frame && Printer\\arena_name_word\\equals(arena Names\\arena_slot\\lookup(arena valued) ":=") != 0
                        pair :@KernelLmx (cast: (@KernelLmx) valued@)
                        halves :@@ (cast: (@@) pair\\storage)
                        if: length(pair) != 2U || Printer\\arena_place\\field(arena halves) != Printer\\field\\atom
                            return: Walk\\state_form_to_int\\note(state "post (a named actual of this form)")
                        labels[at] := (cast: (@) Names\\arena_slot\\lookup(arena halves))
                        valued := halves + 1U
                    shown :@WalkType Walk\\state_to_ref_type\\cell(state)
                    if: shown = 0
                        return: 2
                    typed :int Walk\\state_slot_out_to_int\\type(state valued shown)
"""),("""                    if: Printer\\arena_name_word\\equals(arena Names\\arena_slot\\lookup(arena values + at) ":=") != 0 && Printer\\arena_place\\field(arena values + at) = Printer\\field\\frame
                        return: Walk\\state_form_to_int\\note(state "post (an actual by its name)")
""",""),("""                    part :int Walk\\state_slot_indent_text_to_int\\expression(state values + at indent text)
                    if: part != 0
                        return: part
                    if: LowerOut\\text_char_to_int\\put(text '\\n') != 0
                        return: 2
                    at := at + 1U
                number :size_t places + given
""","""                    part :int Walk\\state_slot_indent_text_to_int\\expression(state valued indent text)
                    if: part != 0
                        return: part
                    if: LowerOut\\text_char_to_int\\put(text '\\n') != 0
                        return: 2
                    at := at + 1U
                number :size_t places + given
"""),("""                    LowerOut\\text_word_to_int\\add(text "\\", @lm_p")
                    LowerOut\\text_number_to_int\\write(text places + at)
                    if: LowerOut\\text_word_to_int\\add(text ")\\n") != 0
                        return: 2
""","""                    LowerOut\\text_word_to_int\\add(text "\\", @lm_p")
                    LowerOut\\text_number_to_int\\write(text places + at)
                    if: LowerOut\\text_word_to_int\\add(text ")\\n") != 0
                        return: 2
                    if: labels[at] != 0
                        outcome := Walk\\state_word_number_indent_text_to_int\\opened(state "ask_label" number indent text)
                        if: outcome != 0
                            return: outcome
                        Walk\\state_word_number_indent_text_to_int\\ask(state "" number indent text)
                        LowerOut\\text_word_to_int\\add(text ", \\"")
                        LowerOut\\text_lmx_to_int\\add(text (cast: (@KernelLmx) labels[at]))
                        if: LowerOut\\text_word_to_int\\add(text "\\")\\n") != 0
                            return: 2
""")])
lay('exchange.lm2',[("""                inputs :@KernelLmx ask\\inputs
                slots :@@ (cast: (@@) inputs\\storage)
                slots[0] := (cast: (@) came)
""","""                # the prepared call goes over to the Thread as a letter that has come does, with its names, on which the actuals by name stand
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
                inputs :@KernelLmx ask\\inputs
                slots :@@ (cast: (@@) inputs\\storage)
                slots[0] := (cast: (@) came)
"""),("inputs := Graph\\arena_parent_count\\create(ask\\donor 0 length(inputs) - 1U)","inputs := Graph\\arena_parent_count\\create(arena 0 length(inputs) - 1U)")])
lay('exchange.lm2',[("\\run(arena method\\parent method inputs value @rule)","\\run(arena method\\parent method inputs value @rule 1)")])
