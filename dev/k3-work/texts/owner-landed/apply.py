# apply.py KERNELFOLDER, for 229, over ../owner-direct: a method of another owner called straight under a `catch: interpreter:`. The call goes through a function of its own, `<group>_lm_landed`: it
# has the header by which a stranger calls (`<group>_lm_called`) and the body of the guard of a covered call. The table of such calls holds pairs: the method, and which of the two functions it is
import sys
def ed(f,*prs):
    q=sys.argv[1]+'/'+f; s=open(q,encoding='utf-8').read()
    for a,c in prs:
        assert s.count(a)==1,(f,s.count(a),a[:130]); s=s.replace(a,c)
    open(q,'w',encoding='utf-8').write(s)
ed('layout.lm2',('''1 while such a function is written, 2 while its name is
''','''1 while such a function is written, 2 while its name is;
            # 3 while the function that also lands a failure is written (<group>_lm_landed, for a call straight under a `catch: interpreter:`), 4 while its name is. The table holds pairs: method, 1 or 3
'''))
ed('walk.lm2',('''                    if: state\\directs[each] = (cast: (@) method)
                        return: 0
                    each := each + 1U
                if: state\\direct_count >= state\\direct_room
''','''                    if: state\\directs[each] = (cast: (@) method) && state\\directs[each + 1U] = which
                        return: 0
                    each := each + 2U
                if: state\\direct_count + 1U >= state\\direct_room
'''),('''            # a stranger of its owner calls the method: 0, or 1 where memory is short
            direct:
''','''            # a stranger of its owner calls the method: 0, or 1 where memory is short. Which function the call goes through is told by direct_making, 2 or 4, as for its name
            direct:
                which :@ (cast: (@) (cast: (uintptr_t) (state\\direct_making - 1)))
'''),('''                state\\directs[state\\direct_count] := (cast: (@) method)
                state\\direct_count := state\\direct_count + 1U
''','''                state\\directs[state\\direct_count] := (cast: (@) method)
                state\\directs[state\\direct_count + 1U] := which
                state\\direct_count := state\\direct_count + 2U
'''),('''                if: state\\direct_making = 2
                    ending := "_lm_called\\\\"
''','''                if: state\\direct_making = 2
                    ending := "_lm_called\\\\"
                if: state\\direct_making = 4
                    ending := "_lm_landed\\\\"
'''),('''                if: state\\owned_making != 0
                    ending := "_lm_owned:\\n"
''','''                if: state\\owned_making != 0
                    ending := "_lm_owned:\\n"
                if: state\\direct_making = 3
                    ending := "_lm_landed:\\n"
'''),('''                if: state\\holes != 0 && LowerOut\\text_word_to_int\\add(text "\\001H\\001") != 0
                    return: 2
                header_from :size_t text\\used
                headed :int Walk\\state_group_text_to_int_entire\\written(state group text)
                if: headed != 0
''','''                if: state\\holes != 0 && state\\direct_making != 3 && LowerOut\\text_word_to_int\\add(text "\\001H\\001") != 0
                    return: 2
                header_from :size_t text\\used
                headed :int 0
                if: state\\direct_making = 3
                    # a stranger has no places of the owners to give: the inputs, and the places of a failure
                    headed := Walk\\state_holder_text_to_int\\own(state group text 8U)
                    if: headed = 0 && Walk\\state_holder_to_int_faults\\any(state group) != 0
                        headed := Walk\\state_group_text_to_int_entire\\failing(state group text)
                else:
                    headed := Walk\\state_group_text_to_int_entire\\written(state group text)
                if: headed != 0
'''),('''                state\\callee := method
                if: Walk\\state_slot_text_to_int\\named_path(state 0 named) != 0
                    return: 2
                state\\callee := 0
                state\\starting := kept_starting
''','''                state\\callee := method
                if: state\\direct_making = 3
                    state\\direct_making := 2
                    if: Walk\\state_entry_text_to_int\\name(state method named) != 0
                        return: 2
                    state\\direct_making := 3
                else:
                    if: Walk\\state_slot_text_to_int\\named_path(state 0 named) != 0
                        return: 2
                state\\callee := 0
                state\\starting := kept_starting
'''),('''                if: Walk\\state_callee_to_int\\guarded(state state\\callee) != 0
                    if: Walk\\state_callee_to_int\\recorded(state state\\callee) != 0
''','''                stranger :int Walk\\state_callee_to_int_entered\\due(state state\\callee)
                if: Walk\\state_callee_to_int\\guarded(state state\\callee) != 0
                    if: stranger = 0 && Walk\\state_callee_to_int\\recorded(state state\\callee) != 0
'''),('''                if: Walk\\state_callee_to_int_entered\\due(state state\\callee) != 0
                    if: Walk\\state_entry_to_int\\direct(state state\\callee) != 0 || Walk\\state_to_int\\reached(state) != 0
                        return: 2
                    kept_direct :int state\\direct_making
                    state\\direct_making := 2
''','''                if: stranger != 0
                    kept_direct :int state\\direct_making
                    state\\direct_making := 2
                    if: Walk\\state_entry_to_int\\direct(state state\\callee) != 0 || Walk\\state_to_int\\reached(state) != 0
                        return: 2
                    if: state\\guard_callee != 0
                        state\\direct_making := 4
                        if: Walk\\state_entry_to_int\\direct(state state\\callee) != 0
                            return: 2
'''),('''                    if: Walk\\state_callee_to_int\\guarded(state state\\callee) != 0
                        state\\wanted := Names\\arena_address\\lookup(arena (cast: (@) state\\callee))
                        return: Walk\\state_form_to_int\\note(state "a method called from outside its owner stands itself under `catch: interpreter`; call it from a method of your own, and that one under the catch" 0)
                    if: Walk\\state_holder_to_int_faults\\declares(state state\\callee) = 0
                        return: 0
                    return: Walk\\state_slot_passed_text_to_int\\fault(state slot passed text)
''','''                    landing :int Walk\\state_callee_to_int\\guarded(state state\\callee)
                    if: landing = 0 && Walk\\state_holder_to_int_faults\\declares(state state\\callee) = 0
                        return: 0
                    entered_fault :int Walk\\state_slot_passed_text_to_int\\fault(state slot passed text)
                    if: entered_fault != 0 || landing = 0
                        return: entered_fault
                    if: text\\used != 0U && text\\bytes[text\\used - 1U] != '(' && LowerOut\\text_word_to_int\\add(text ", ") != 0
                        return: 2
                    return: LowerOut\\text_word_to_int\\add(text "lm_held")
'''))
ed('unit.lm2',('''                            entry_method := (cast: (@KernelLmx) state\\directs[direct_at])
                            direct_at := direct_at + 1U
                            state\\direct_making := 1
''','''                            entry_method := (cast: (@KernelLmx) state\\directs[direct_at])
                            state\\direct_making := (cast: (int) (cast: (uintptr_t) state\\directs[direct_at + 1U]))
                            direct_at := direct_at + 2U
'''),('''                        entry_outcome :int Walk\\state_entry_text_to_int\\block(state entry_method entry_sink)
''','''                        entry_outcome :int 0
                        if: state\\direct_making = 3
                            entry_outcome := Walk\\state_guard_text_to_int\\block(state entry_method entry_sink)
                        else:
                            entry_outcome := Walk\\state_entry_text_to_int\\block(state entry_method entry_sink)
'''))
print('owner-landed lies')
