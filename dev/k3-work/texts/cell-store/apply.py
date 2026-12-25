# apply.py KERNELFOLDER: a cell of a Structure by its number, `box[1]` of a place `box :lmx` and `Box[1]` of a Structure by its name: the address that the slot holds, read and written
# (html/LMX_semantics 13.7: «Through a raw view of Structure storage, `struct[5] := @newField` replaces the address stored in a slot»; the parent stays). walk.lm2, by words
import sys,os
F=sys.argv[1]; T={}; E={}; N={}
def lay(o,w,f='walk.lm2'):
    if f not in T:
        s=open(os.path.join(F,f),encoding='utf-8',newline='').read(); E[f]='\r\n' in s; T[f]=s.replace('\r\n','\n'); N[f]=0
    assert T[f].count(o)==1,(f,T[f].count(o),o[:120]); T[f]=T[f].replace(o,w); N[f]+=1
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
# THE INTERPRETER: the slot itself is the place, of TYPE `@`; it gave the field's value, and a store went into the field's record
lay('''                if: found = 0
                    return: Interpreter\\state_rule_to_int\\refuse(state "a name that no place of the method has is not interpreted yet")
                record :@byte (cast: (@byte) found@)
                # an index of a pointer place to an Array''','''                if: found = 0 && more = 0U
                    # `Box[k]` by the name of a Structure
                    model :@KernelLmx Interpreter\\state_name_to_ref_lmx\\modeled(state named)
                    if: model != 0
                        by_name :int Interpreter\\state_slot_to_int\\computed(state (cast: (@@) holder\\storage))
                        if: by_name != Interpreter\\flows\\next
                            return: by_name
                        return: Interpreter\\state_whole_to_int\\slot(state model)
                if: found = 0
                    return: Interpreter\\state_rule_to_int\\refuse(state "a name that no place of the method has is not interpreted yet")
                record :@byte (cast: (@byte) found@)
                # an index of a pointer place to an Array''','interpreter.lm2')
lay('''                    # `g[i]` of a `lmx` place is the i-th field of the Structure it holds
''','''                    # `g[i]` of a `lmx` place is the slot i of the Structure it holds: the address there (LMX_semantics 13.7, 15.1.1; a step by name reaches the record, a step by index the slot)
''','interpreter.lm2')
a='''                    if: state\\answer\\floating != 0 || Interpreter\\state_type_to_int\\pointered(state state\\answer\\type) != 0 || (state\\answer\\negative != 0 && state\\answer\\magnitude != 0ULL)
                        return: Interpreter\\state_rule_to_int\\refuse(state "an index that is no integer is not interpreted yet")
                    field_at :ulonglong state\\answer\\magnitude
                    loaded_at :int Interpreter\\state_record_value_to_int\\loaded(state record state\\answer)
                    if: loaded_at != Interpreter\\flows\\next
                        return: loaded_at
                    if: state\\answer\\magnitude = 0ULL
                        return: Interpreter\\state_rule_to_int\\refuse(state "a dereference of a null pointer")
                    whole :@KernelLmx (cast: (@KernelLmx) (cast: (uintptr_t) state\\answer\\magnitude))
                    if: Records\\value\\type_of((cast: (@byte) whole)) != Types\\arena_to_ref_lmx\\structure(arena)
                        return: Interpreter\\state_rule_to_int\\refuse(state "an index of what is no Array of a system TYPE or of pointers is not interpreted yet")
                    if: field_at >= (cast: (ulonglong) length(whole))
                        return: Interpreter\\state_failure_to_int\\raised(state)
                    state\\target := (cast: (@byte) ((cast: (@@) whole\\storage))[(cast: (size_t) field_at)])
                    state\\aimed_type := 0
                    state\\aimed_at := 0
                    return: Interpreter\\flows\\next
'''
lay(a,'''                    whole :@KernelLmx (cast: (@KernelLmx) ((cast: (@@) record))[0])
                    if: whole = 0
                        return: Interpreter\\state_rule_to_int\\refuse(state "a dereference of a null pointer")
                    return: Interpreter\\state_whole_to_int\\slot(state whole)
''','interpreter.lm2')
lay('''        state_type_to_ref_lmx:
            state :@InterpreterState
''','''        state_whole_to_int:
            state :@InterpreterState
            whole :@KernelLmx
            return: int
            # the slot of the Structure whole by the number in state answer: the place state target, of TYPE `@`; past the length an operation error, as for an Array
            slot:
                arena :@KernelArena state\\arena
                answer :@StaticValue state\\answer
                if: answer\\floating != 0 || Interpreter\\state_type_to_int\\pointered(state answer\\type) != 0
                    return: Interpreter\\state_rule_to_int\\refuse(state "an index that is no integer is not interpreted yet")
                if: Records\\value\\type_of((cast: (@byte) whole)) != Types\\arena_to_ref_lmx\\structure(arena)
                    return: Interpreter\\state_rule_to_int\\refuse(state "an index of what is no Array of a system TYPE or of pointers is not interpreted yet")
                if: (answer\\negative != 0 && answer\\magnitude != 0ULL) || answer\\magnitude >= (cast: (ulonglong) length(whole))
                    return: Interpreter\\state_failure_to_int\\raised(state)
                state\\target := (cast: (@byte) ((cast: (@@) whole\\storage) + (cast: (size_t) answer\\magnitude)))
                state\\aimed_type := Types\\arena_to_ref_lmx\\pointer(arena)
                state\\aimed_at := 0
                return: Interpreter\\flows\\next
        ---
        state_type_to_ref_lmx:
            state :@InterpreterState
''','interpreter.lm2')
for f in T: open(os.path.join(F,f),'w',encoding='utf-8',newline='').write(T[f].replace('\n','\r\n') if E[f] else T[f]); print(f,N[f])
