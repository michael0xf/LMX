# apply_delta.py KERNELFOLDER, over owner-record (alone, with what lies on it, or in the joint tree of 227): the translation of a program with methods in its fields ends.
# A method in a field that is refused is left out and the whole program is translated again; one that calls it was left out with it by the record of the call. A call through an
# entry (owner-record) put the callee on the list with no such record, so the refused one came back each time, was noted again as new, and the walks never ended (Mix, 27 December)
import sys
def ed(f,*prs):
    q=sys.argv[1]+'/'+f; s=open(q,encoding='utf-8').read()
    for a,c in prs:
        if isinstance(a,tuple):
            hit=[(x,y) for x,y in zip(a,c) if s.count(x)==1]; assert len(hit)==1,(f,[s.count(x) for x in a],a[0][:120]); x,y=hit[0]; s=s.replace(x,y); continue
        assert s.count(a)==1,(f,s.count(a),a[:130]); s=s.replace(a,c)
    open(q,'w',encoding='utf-8').write(s)
ed('layout.lm2',('''            call_from :@size_t, call_to :@size_t, call_count :size_t, call_room :size_t
''','''            call_from :@size_t, call_to :@size_t, call_count :size_t, call_room :size_t
            # the calls that go through the entry of their method: the entry reads the graph itself, so the caller is not told to need it; read where a refused method is left out with those that call it
            enter_from :@size_t, enter_to :@size_t, enter_count :size_t, enter_room :size_t
'''))
def keep(n): return '''                    if: Walk\\state_entry_to_int\\keep(state %s) != 0 || Walk\\state_to_int\\reached(state) != 0
                        return: 2
'''%n
def kept(n): return '''                    if: Walk\\state_entry_to_int\\keep(state %s) != 0 || Walk\\state_to_int\\reached(state) != 0
                        return: 2
                    if: state\\writing != 0U && Walk\\state_to_int\\enters(state) != 0
                        return: 2
'''%n
ed('walk.lm2',
('''                Memory\\address\\free(state\\call_from)
''','''                Memory\\address\\free(state\\call_from)
                Memory\\address\\free(state\\enter_from)
                Memory\\address\\free(state\\enter_to)
'''),
('''            calls:
                if: state\\call_count >= state\\call_room
''','''            enters:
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
                state\\enter_from[state\\enter_count] := state\\writing
                state\\enter_to[state\\enter_count] := state\\reached_number
                state\\enter_count := state\\enter_count + 1U
                return: 0
            calls:
                if: state\\call_count >= state\\call_room
'''),
((keep('state\\callee'),keep('called')),(kept('state\\callee'),kept('called'))))
ed('unit.lm2',
('''                    edge :size_t 0U
                    while: edge < state\\call_count
                        size_t: from := state\\call_from[edge], to := state\\call_to[edge]
                        edge := edge + 1U
''','''                    edge :size_t 0U
                    while: edge < state\\call_count + state\\enter_count
                        size_t: from := 0U, to := 0U
                        if: edge < state\\call_count
                            from := state\\call_from[edge]
                            to := state\\call_to[edge]
                        else:
                            from := state\\enter_from[edge - state\\call_count]
                            to := state\\enter_to[edge - state\\call_count]
                        edge := edge + 1U
'''),
('''                    if: found != 0U
                        kept :@@ (cast: (@@) Arena\\arena_count_alignment\\allocate(arena, 2U * sizeof(@), sys.alignof(@)))
''','''                    # one that is left out already and came back by a road that no record tells is nothing new: the next walk would be this one again
                    known :int 0
                    left_link :@@ (cast: (@@) arena\\aimed_left)
                    while: found != 0U && left_link != 0 && known = 0
                        if: (cast: (@byte) left_link[0]) = (cast: (@byte) record[0])
                            known := 1
                        left_link := (cast: (@@) left_link[1])
                    if: known != 0
                        state\\aimed_failed[found] := 0
                        found := 0U
                    if: found != 0U
                        kept :@@ (cast: (@@) Arena\\arena_count_alignment\\allocate(arena, 2U * sizeof(@), sys.alignof(@)))
'''))
print('owner-record delta lies')
