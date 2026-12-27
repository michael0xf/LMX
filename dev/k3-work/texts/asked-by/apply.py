# apply.py KERNELFOLDER, over left-known: who asks for whom among the methods that only a field names is told in the one gate of the list (walk.lm2 state_to_int reached), by whatever road the
# method is asked for: a call, an entry, an address, the head of a group. What the head of a group asks for (its written values, its declarations) is asked by every method of the group: the head is
# written once, for the first of them, and where that one was left out the next one wrote it and brought the refused method back
import sys
def ed(f,*prs):
    q=sys.argv[1]+'/'+f; s=open(q,encoding='utf-8').read()
    for a,c in prs:
        assert s.count(a)==1,(f,s.count(a),a[:130]); s=s.replace(a,c)
    open(q,'w',encoding='utf-8').write(s)
ed('layout.lm2',('''            call_from :@size_t, call_to :@size_t, call_count :size_t, call_room :size_t
''','''            call_from :@size_t, call_to :@size_t, call_count :size_t, call_room :size_t
            # which method put which on the list, told for those that only a field names: twice the number of the asker, and 1 more where the head of its group asks; read where a refused one is left out
            enter_from :@size_t, enter_to :@size_t, enter_count :size_t, enter_room :size_t
'''))
ed('walk.lm2',
('''                Memory\\address\\free(state\\call_from)
''','''                Memory\\address\\free(state\\call_from)
                Memory\\address\\free(state\\enter_from)
                Memory\\address\\free(state\\enter_to)
'''),
('''            calls:
                if: state\\call_count >= state\\call_room
''','''            enters:
                asker :size_t state\\writing * 2U
                if: asker = 0U
                    asker := state\\declarations_of * 2U + 1U
                if: asker / 2U < state\\aimed_from || asker / 2U = state\\reached_number
                    return: 0
                # one method asks for one callee many times in a row
                if: state\\enter_count != 0U && state\\enter_from[state\\enter_count - 1U] = asker && state\\enter_to[state\\enter_count - 1U] = state\\reached_number
                    return: 0
                if: state\\enter_count >= state\\enter_room
                    room :size_t state\\enter_room * 2U + 64U
                    from_made :@ Walk\\address_size_to_ref\\wider((cast: (@) state\\enter_from) state\\enter_count * sizeof(size_t) room * sizeof(size_t))
                    if: from_made = 0
                        return: 1
                    state\\enter_from := (cast: (@size_t) from_made)
                    to_made :@ Walk\\address_size_to_ref\\wider((cast: (@) state\\enter_to) state\\enter_count * sizeof(size_t) room * sizeof(size_t))
                    if: to_made = 0
                        return: 1
                    state\\enter_to := (cast: (@size_t) to_made)
                    state\\enter_room := room
                state\\enter_from[state\\enter_count] := asker
                state\\enter_to[state\\enter_count] := state\\reached_number
                state\\enter_count := state\\enter_count + 1U
                return: 0
            calls:
                if: state\\call_count >= state\\call_room
'''),
('''            reached:
                if: state\\places_short != 0
                    return: 1
                if: state\\flat = 0 || state\\callee = 0
                    return: 0
''','''            reached:
                put :int listed()
                if: put != 0 || state\\aimed_from = 0U || state\\flat = 0 || state\\callee = 0
                    return: put
                return: enters()
            listed:
                if: state\\places_short != 0
                    return: 1
                if: state\\flat = 0 || state\\callee = 0
                    return: 0
'''),
# the group that calls through a field is written once for a method: the next one that asks for it asks for the method too
('''                    if: (cast: (@byte) state\\field_methods[at]) = (cast: (@byte) method)
                        number@ := at
                        return: 0
''','''                    if: (cast: (@byte) state\\field_methods[at]) = (cast: (@byte) method)
                        number@ := at
                        kept_callee :@KernelLmx state\\callee
                        state\\callee := method
                        told :int Walk\\state_to_int\\reached(state)
                        state\\callee := kept_callee
                        return: told * 2
'''))
ed('unit.lm2',('''                    while: edge < state\\call_count
                        size_t: from := state\\call_from[edge], to := state\\call_to[edge]
                        edge := edge + 1U
''','''                    while: edge < state\\enter_count
                        size_t: from := state\\enter_from[edge] / 2U, to := state\\enter_to[edge]
                        by_head :size_t state\\enter_from[edge] % 2U
                        edge := edge + 1U
                        if: by_head != 0U && to < state\\aimed_failed_room && state\\aimed_failed[to] != 0 && from <= state\\reach_count
                            # the head of the group asks: every method of the group is left out with it
                            of_group :@KernelLmx Walk\\method_group_to_ref_lmx\\of(state (cast: (@KernelLmx) state\\reach[from - 1U]))
                            member :size_t state\\aimed_from
                            while: member <= state\\reach_count
                                if: (member >= state\\aimed_failed_room || state\\aimed_failed[member] = 0) && Walk\\method_group_to_ref_lmx\\of(state (cast: (@KernelLmx) state\\reach[member - 1U])) = of_group
                                    if: Unit\\state_number_to_int_field\\refused(state member) != 0
                                        return: 1
                                    changed := 1
                                member := member + 1U
                            continue
'''))
print('asked-by lies')
