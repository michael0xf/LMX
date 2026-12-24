# apply_values.py FOLDER: a letter carries strings, Arrays, Structures by a copy, and a Thread by its address (fable_pc, THREAD-OF-A-PROGRAM-20261223, A 1-5); walk.lm2 and exchange.lm2 of FOLDER, after apply_named.py
import sys,os
d=sys.argv[1]
def lay(name,prs):
    p=os.path.join(d,name); t=open(p,encoding='utf-8').read()
    for o,n in prs:
        assert t.count(o)==1,(name,t.count(o),o[:90]); t=t.replace(o,n)
    open(p,'w',encoding='utf-8').write(t); print(name,len(prs))
lay('exchange.lm2',[("""        ask_label:
""","""        ask_text_count:
            ask :@ExchangeAsk
            const: text :@char
            count :size_t
            return: int
            # a text as written, the next actual: an Array of its characters in the letter, one NUL past them for the C door
            given:
                if: ask = 0 || ask\\failed != 0
                    return: 1
                made :@KernelLmx Admission\\arena_element_count\\terminated(ask\\donor Literal\\arena_spelled\\system(ask\\donor "char") count)
                if: made != 0 && count != 0U
                    Memory\\destination_source_count\\copy(made\\storage text count)
                ((cast: (@@) ask\\inputs\\storage))[ask\\given] := (cast: (@) made)
                if: made = 0
                    ask\\failed := 1
                ask\\given := ask\\given + 1U
                return: ask\\failed
        ---
        ask_lmx:
            ask :@ExchangeAsk
            value :@KernelLmx
            return: int
            # an Array or a Structure, the next actual
            given:
                if: ask = 0 || ask\\failed != 0
                    return: 1
                record :@byte Exchange\\source_destination_value_to_ref_byte\\carried(Thread\\item_to_ref_KernelArena\\arena(Thread\\ref_lmx\\current()) ask\\donor value)
                ((cast: (@@) ask\\inputs\\storage))[ask\\given] := (cast: (@) record)
                if: record = 0
                    ask\\failed := 1
                ask\\given := ask\\given + 1U
                return: ask\\failed
        ---
        source_destination_value_to_ref_byte:
            @KernelArena: source destination
            value :@KernelLmx
            return: @byte
            # WHAT A LETTER CARRIES OF A GRAPH: nothing by its address, for a Message owns its graph alone (15.5), but a Thread, which is an addressee and no part of a graph (15.8). An Array and a Structure go as a deep
            # copy with one map, whose parent is 0 (14.3.3); an Array stands in the cell itself, of a Structure the cell holds the pointer. 0 where it cannot be copied or memory is short
            carried:
                if: value = 0
                    return: Records\\arena_description_source\\write(destination, Types\\arena_to_ref_lmx\\pointer(destination), @value)
                if: Message\\item_to_int\\is_thread(value) != 0
                    return: Records\\arena_description_source\\write(destination, Types\\arena_to_ref_lmx\\thread_pointer(destination), @value)
                copied :@KernelLmx GraphTransfer\\source_destination_graph_eternal_roots\\copy(source destination value 0)
                if: copied = 0
                    return: 0
                if: Records\\value\\type_of((cast: (@byte) copied)) != Types\\arena_to_ref_lmx\\structure(destination)
                    return: (cast: (@byte) copied)
                row :@KernelLmx Types\\arena_family_bytes_alignment_target_shape_requirements_template_rank\\intern(destination Types\\arena_to_ref_lmx\\structure(destination) sizeof(KernelLmx) sys.alignof(KernelLmx) copied 0 0 0 0)
                if: row = 0
                    return: 0
                return: Records\\arena_description_source\\write(destination, Builder\\arena_type_count\\pointers(destination row 1U 0), @copied)
        ---
        ask_label:
""")])
lay('walk.lm2',[("""                    word :@KernelLmx 0
                    if: kind != 0 && Walk\\arena_type_to_int\\number(arena kind) != 0
                        word := Types\\arena_type_to_ref_lmx\\system_name(arena kind)
                    if: word = 0
                        return: Walk\\state_form_to_int\\note(state "post (an actual that is no number)")
""","""                    # what the letter carries: a number as it is; a text as written, an Array and a Structure as a copy, a Thread by its address, all three told apart when the letter is formed
                    word :@KernelLmx 0
                    if: kind != 0 && Walk\\arena_type_to_int\\number(arena kind) != 0
                        word := Types\\arena_type_to_ref_lmx\\system_name(arena kind)
                    types[at] := 0
                    if: word = 0 && kind != 0 && Printer\\arena_place\\field(arena valued) = Printer\\field\\literal && Walk\\arena_type_to_int\\array(arena kind) != 0
                        at := at + 1U
                        continue
                    if: word = 0 && kind != 0
                        graphic :int (cast: (int) (Walk\\arena_type_to_int\\array(arena kind) != 0 || Walk\\arena_type_to_int\\link(arena kind) != 0))
                        if: graphic = 0 && Walk\\arena_type_to_int\\pointer(arena kind) != 0
                            aimed :@KernelLmx Walk\\arena_type_to_ref_lmx\\target(arena kind)
                            graphic := (cast: (int) (Walk\\arena_type_to_int\\array(arena aimed) != 0 || Walk\\arena_type_to_int\\link(arena aimed) != 0 || Walk\\arena_type_to_int\\structure(arena aimed) != 0))
                            if: graphic = 0
                                return: Walk\\state_rule_to_int\\refuse(state "post: an address of this Thread is nothing in another; give the value, an Array or a Structure")
                        if: graphic != 0
                            word := Names\\arena_bytes_count\\intern(arena "@KernelLmx" 10U)
                    if: word = 0
                        return: Walk\\state_form_to_int\\note(state "post (an actual of this TYPE)")
"""),("""                while: at < given
                    outcome := Walk\\state_word_number_indent_text_to_int\\opened(state "ask_type_place" number indent text)
                    if: outcome != 0
                        return: outcome
                    Walk\\state_word_number_indent_text_to_int\\ask(state "" number indent text)
                    LowerOut\\text_word_to_int\\add(text ", \\"")
                    LowerOut\\text_lmx_to_int\\add(text (cast: (@KernelLmx) types[at]))
                    LowerOut\\text_word_to_int\\add(text "\\", @lm_p")
                    LowerOut\\text_number_to_int\\write(text places + at)
                    if: LowerOut\\text_word_to_int\\add(text ")\\n") != 0
                        return: 2
""","""                while: at < given
                    carried_word :@KernelLmx (cast: (@KernelLmx) types[at])
                    graphic_word :int (cast: (int) (carried_word != 0 && Printer\\arena_name_word\\equals(arena carried_word "@KernelLmx") != 0))
                    group_word :@char "ask_type_place"
                    if: carried_word = 0
                        group_word := "ask_text_count"
                    if: graphic_word != 0
                        group_word := "ask_lmx"
                    outcome := Walk\\state_word_number_indent_text_to_int\\opened(state group_word number indent text)
                    if: outcome != 0
                        return: outcome
                    Walk\\state_word_number_indent_text_to_int\\ask(state "" number indent text)
                    LowerOut\\text_word_to_int\\add(text ", ")
                    if: carried_word = 0
                        written_text :@@ values + at
                        if: labels[at] != 0
                            written_text := (cast: (@@) ((cast: (@KernelLmx) written_text@))\\storage) + 1U
                        once :int Walk\\state_slot_indent_text_to_int\\expression(state written_text indent text)
                        LowerOut\\text_word_to_int\\add(text ", sizeof(")
                        if: once = 0
                            once := Walk\\state_slot_indent_text_to_int\\expression(state written_text indent text)
                        if: once != 0
                            return: once
                        if: LowerOut\\text_word_to_int\\add(text ") - 1U)\\n") != 0
                            return: 2
                    else:
                        if: graphic_word != 0
                            LowerOut\\text_word_to_int\\add(text "lm_p")
                        else:
                            LowerOut\\text_word_to_int\\add(text "\\"")
                            LowerOut\\text_lmx_to_int\\add(text carried_word)
                            LowerOut\\text_word_to_int\\add(text "\\", @lm_p")
                        LowerOut\\text_number_to_int\\write(text places + at)
                        if: LowerOut\\text_word_to_int\\add(text ")\\n") != 0
                            return: 2
""")])
