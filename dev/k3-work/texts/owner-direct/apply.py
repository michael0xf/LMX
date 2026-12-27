# apply.py KERNELFOLDER, over ../owner-record (opus, 27 December): a method of another owner that is CALLED, and not given by its address, is called through a function of its own, `<group>_lm_called`.
# It makes the places of the owner and links their records as the entry does, and leaves the landing of a leap as it is. The entry, `<group>_lm_entry`, is for an address: it may be called from C or
# from the kernel, and no leap passes it. A direct call went through the entry, so a failure caught above aborted the program
import sys
def ed(f,*prs):
    q=sys.argv[1]+'/'+f; s=open(q,encoding='utf-8').read()
    for a,c in prs:
        assert s.count(a)==1,(f,s.count(a),a[:130]); s=s.replace(a,c)
    open(q,'w',encoding='utf-8').write(s)
ed('layout.lm2',('''            owned_callee :@KernelLmx, owned_making :int, owner_found :int
''','''            owned_callee :@KernelLmx, owned_making :int, owner_found :int
            # the methods of an owner that a stranger calls directly, each with a function that makes the places of the owner (<group>_lm_called); 1 while such a function is written, 2 while its name is
            directs :@@, direct_count :size_t, direct_room :size_t, direct_making :int
'''))
ed('walk.lm2',('''                Memory\\address\\free(state\\entries)
''','''                Memory\\address\\free(state\\entries)
                Memory\\address\\free(state\\directs)
'''),('''                state\\entries[state\\entry_count] := (cast: (@) method)
                state\\entry_count := state\\entry_count + 1U
                return: 0
''','''                state\\entries[state\\entry_count] := (cast: (@) method)
                state\\entry_count := state\\entry_count + 1U
                return: 0
            # a stranger of its owner calls the method: 0, or 1 where memory is short
            direct:
                each :size_t 0U
                while: each < state\\direct_count
                    if: state\\directs[each] = (cast: (@) method)
                        return: 0
                    each := each + 1U
                if: state\\direct_count >= state\\direct_room
                    direct_room :size_t state\\direct_room * 2U + 16U
                    wider :@ Walk\\address_size_to_ref\\wider((cast: (@) state\\directs) state\\direct_count * sizeof(@) direct_room * sizeof(@))
                    if: wider = 0
                        return: 1
                    state\\directs := (cast: (@@) wider)
                    state\\direct_room := direct_room
                state\\directs[state\\direct_count] := (cast: (@) method)
                state\\direct_count := state\\direct_count + 1U
                return: 0
'''),('''                if: Walk\\state_group_text_to_int\\chain(state Walk\\method_group_to_ref_lmx\\of(state method) scratch) != 0 || LowerOut\\text_word_to_int\\add(scratch "_lm_entry\\\\") != 0''','''                ending :@char "_lm_entry\\\\"
                if: state\\direct_making = 2
                    ending := "_lm_called\\\\"
                if: Walk\\state_group_text_to_int\\chain(state Walk\\method_group_to_ref_lmx\\of(state method) scratch) != 0 || LowerOut\\text_word_to_int\\add(scratch ending) != 0'''),
('''                if: Walk\\state_group_text_to_int\\chain(state group text) != 0 || LowerOut\\text_word_to_int\\add(text "_lm_entry:\\n") != 0
''','''                ending :@char "_lm_entry:\\n"
                if: state\\direct_making != 0
                    ending := "_lm_called:\\n"
                if: Walk\\state_group_text_to_int\\chain(state group text) != 0 || LowerOut\\text_word_to_int\\add(text ending) != 0
'''),('''                if: state\\guarded_count = 0U && state\\record_lines = 0
''','''                if: state\\record_lines = 0 && (state\\guarded_count = 0U || state\\direct_making != 0)
'''),('''                    # a call by an address may come from the kernel or from C: a border that no leap passes (FAILURE-LEAP)
''','''                    # a call by an address may come from the kernel or from C: a border that no leap passes (FAILURE-LEAP). A call written in the program is no border: a leap over it lands above, and the
                    # guard there gives the records of the owners back
'''),('''                    if: LowerOut\\text_word_to_int\\add(made "    lm_before :@ ") != 0 || Walk\\state_slot_text_to_int\\named_path(state 0 made) != 0 || LowerOut\\text_word_to_int\\add(made "(lm_held, 0)\\n") != 0
''','''                    if: state\\direct_making = 0 && (LowerOut\\text_word_to_int\\add(made "    lm_before :@ ") != 0 || Walk\\state_slot_text_to_int\\named_path(state 0 made) != 0 || LowerOut\\text_word_to_int\\add(made "(lm_held, 0)\\n") != 0)
'''),('''LowerOut\\text_word_to_int\\add(made ")\\n    ") != 0
                        return: 2
                    state\\callee := passed
                    if: Walk\\state_slot_text_to_int\\named_path(state 0 made) != 0 || LowerOut\\text_word_to_int\\add(made "(lm_held, lm_before)\\n") != 0
''','''LowerOut\\text_word_to_int\\add(made ")\\n") != 0
                        return: 2
                    state\\callee := passed
                    if: state\\direct_making = 0 && (LowerOut\\text_word_to_int\\add(made "    ") != 0 || Walk\\state_slot_text_to_int\\named_path(state 0 made) != 0 || LowerOut\\text_word_to_int\\add(made "(lm_held, lm_before)\\n") != 0)
'''),('''                    if: Walk\\state_entry_to_int\\keep(state state\\callee) != 0 || Walk\\state_to_int\\reached(state) != 0
                        return: 2
                    pathed := Walk\\state_entry_text_to_int\\name(state state\\callee text)
''','''                    if: Walk\\state_entry_to_int\\direct(state state\\callee) != 0 || Walk\\state_to_int\\reached(state) != 0
                        return: 2
                    kept_direct :int state\\direct_making
                    state\\direct_making := 2
                    pathed := Walk\\state_entry_text_to_int\\name(state state\\callee text)
                    state\\direct_making := kept_direct
'''),('''                    if: text\\used != handed_from || Walk\\state_callee_to_int\\guarded(state state\\callee) != 0
                        state\\wanted := Names\\arena_address\\lookup(arena (cast: (@) state\\callee))
                        return: Walk\\state_form_to_int\\note(state "a method called back from outside its owner that takes a place by context: or stands under a `catch: interpreter`" 0)
''','''                    if: text\\used != handed_from
                        state\\wanted := Names\\arena_address\\lookup(arena (cast: (@) state\\callee))
                        return: Walk\\state_form_to_int\\note(state "a method called from outside its owner that takes a place by context:" 0)
                    if: Walk\\state_callee_to_int\\guarded(state state\\callee) != 0
                        state\\wanted := Names\\arena_address\\lookup(arena (cast: (@) state\\callee))
                        return: Walk\\state_form_to_int\\note(state "a method called from outside its owner stands itself under `catch: interpreter`; call it from a method of your own, and that one under the catch" 0)
'''))
ed('unit.lm2',('''                owned_at :size_t 0U
''','''                owned_at :size_t 0U
                direct_at :size_t 0U
'''),('''guard_at >= state\\guarded_count && owned_at >= state\\owned_count
                        if: state\\by_address_count''','''guard_at >= state\\guarded_count && owned_at >= state\\owned_count && direct_at >= state\\direct_count
                        if: state\\by_address_count'''),('''                        if: entry_at >= state\\entry_count && guard_at >= state\\guarded_count && owned_at >= state\\owned_count
''','''                        if: entry_at >= state\\entry_count && guard_at >= state\\guarded_count && owned_at >= state\\owned_count && direct_at >= state\\direct_count
'''),('''                    if: done >= state\\reach_count && entry_at < state\\entry_count
                        entry_method :@KernelLmx (cast: (@KernelLmx) state\\entries[entry_at])
                        entry_at := entry_at + 1U
''','''                    if: done >= state\\reach_count && (entry_at < state\\entry_count || direct_at < state\\direct_count)
                        # the entries, and the functions by which a stranger calls a method of an owner: one text, but for the border
                        entry_method :@KernelLmx 0
                        if: entry_at < state\\entry_count
                            entry_method := (cast: (@KernelLmx) state\\entries[entry_at])
                            entry_at := entry_at + 1U
                        else:
                            entry_method := (cast: (@KernelLmx) state\\directs[direct_at])
                            direct_at := direct_at + 1U
                            state\\direct_making := 1
'''),('''                        entry_outcome :int Walk\\state_entry_text_to_int\\block(state entry_method entry_sink)
''','''                        entry_outcome :int Walk\\state_entry_text_to_int\\block(state entry_method entry_sink)
                        state\\direct_making := 0
'''))
print('owner-direct lies')
