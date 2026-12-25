# apply.py KERNELFOLDER: a cell of a Structure by its number, `box[1]` of a place `box :lmx` and `Box[1]` of a Structure by its name: the address that the slot holds, read and written
# (html/LMX_semantics 13.7: «Through a raw view of Structure storage, `struct[5] := @newField` replaces the address stored in a slot»; the parent stays). walk.lm2, by words
import sys,os
p=os.path.join(sys.argv[1],'walk.lm2'); t=open(p,encoding='utf-8',newline='').read(); crlf='\r\n' in t; t=t.replace('\r\n','\n')
def lay(o,w):
    global t
    assert t.count(o)==1,(t.count(o),o[:120]); t=t.replace(o,w)
lay('''                if: seen != 1
                    if: Walk\\state_word_to_int\\undeclared(state base) != 0
                        return: Walk\\state_rule_to_int\\refuse(state "the name is not declared")
                    return: Walk\\state_form_to_int\\note(state "name")
                held :@KernelLmx state\\found
''','''                celled :int 0
                if: seen != 1 && Walk\\state_base_text_to_int_cells\\structure(state base) != 0
                    celled := 1
                if: seen != 1 && celled = 0
                    if: Walk\\state_word_to_int\\undeclared(state base) != 0
                        return: Walk\\state_rule_to_int\\refuse(state "the name is not declared")
                    return: Walk\\state_form_to_int\\note(state "name")
                held :@KernelLmx state\\found
                if: seen = 1 && held != 0 && Walk\\arena_type_to_int\\link(arena held) != 0
                    celled := 1
''')
lay('''                if: Walk\\arena_type_to_int\\pointer(arena held) != 0
                    out\\type := Walk\\arena_type_to_ref_lmx\\target(arena held)
                    # the element of a pointer to a record is the record itself: a step after it takes its address first (the text of a path writes `(@(steps[0]))\\x`)
''','''                if: celled != 0
                    out\\type := Types\\arena_to_ref_lmx\\pointer(arena)
                    state\\rule := "a cell of a Structure by its number is the address that the slot holds (LMX_semantics 13.7)"
                    return: 0
                if: Walk\\arena_type_to_int\\pointer(arena held) != 0
                    out\\type := Walk\\arena_type_to_ref_lmx\\target(arena held)
                    # the element of a pointer to a record is the record itself: a step after it takes its address first (the text of a path writes `(@(steps[0]))\\x`)
''')
lay('''                else:
                    outcome := named()
                    if: outcome != 0
                        return: outcome
                if: LowerOut\\text_char_to_int\\put(text '[') != 0
''','''                else:
                    celled :int -1
                    if: state\\flat != 0 && (base_seen != 1 || (state\\found != 0 && Walk\\arena_type_to_int\\link(arena state\\found) != 0))
                        celled := Walk\\state_base_text_to_int_cells\\written(state base text)
                    if: celled > 0
                        return: celled
                    if: celled < 0
                        outcome := named()
                    if: outcome != 0
                        return: outcome
                if: LowerOut\\text_char_to_int\\put(text '[') != 0
''')
lay('''        state_entry_to_int:
            state :@WalkState
''','''        state_base_text_to_int_cells:
            state :@WalkState
            base :@KernelLmx
            text :@LowerText 0
            return: int
            # THE CELLS OF A STRUCTURE as an array of addresses, written before `[k]`: `((cast: (@@) holder\\storage))`, the holder a place of TYPE lmx or a Structure by its name. 0 written; -1 where
            # base is neither; else the outcome of the refusal. One text for the read and for the write: what is stored there is an address, and no header is touched
            written:
                kept_wanted :@KernelLmx state\\wanted
                kept_found :@KernelLmx state\\found
                state\\wanted := base
                state\\found := 0
                seen :int Walk\\state_to_int\\find(state)
                held :@KernelLmx state\\found
                state\\wanted := kept_wanted
                state\\found := kept_found
                if: seen = 1 && (held = 0 || Walk\\arena_type_to_int\\link(state\\arena held) = 0)
                    return: -1
                named :@KernelLmx 0
                if: seen != 1
                    named := Walk\\state_name_to_ref_lmx\\structure(state base)
                    if: named = 0
                        return: -1
                if: LowerOut\\text_word_to_int\\add(text "((cast: (@@) ") != 0
                    return: 2
                if: named != 0
                    if: LowerOut\\text_word_to_int\\add(text "((cast: (@KernelLmx) ") != 0
                        return: 2
                    outcome :int Walk\\state_owner_text_to_int\\graph_node(state named text)
                    if: outcome != 0
                        return: outcome
                    if: LowerOut\\text_word_to_int\\add(text "))") != 0
                        return: 2
                else:
                    if: LowerOut\\text_name_to_int\\add(text base) != 0
                        return: 2
                if: LowerOut\\text_word_to_int\\add(text "\\\\storage))") != 0
                    return: 2
                return: 0
            # 1 where base names one Structure and no place
            structure:
                kept_named :int state\\named
                found :@KernelLmx 0
                if: state\\flat != 0
                    state\\named := 0
                    found := Walk\\state_name_to_ref_lmx\\structure(state base)
                    if: state\\named > 1
                        found := 0
                state\\named := kept_named
                return: (cast: (int) (found != 0))
        ---
        state_entry_to_int:
            state :@WalkState
''')
open(p,'w',encoding='utf-8',newline='').write(t.replace('\n','\r\n') if crlf else t); print('walk.lm2 4')
