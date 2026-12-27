# apply.py KERNELFOLDER, over index-entry: an entry by an index through a pointer is asked of what the pointer aims at, and takes no number
import sys
K=sys.argv[1]+'/'
def ed(f,*prs):
    t=open(K+f,encoding='utf-8').read()
    for a,c in prs:
        assert t.count(a)==1,(f,t.count(a),a[:120]); t=t.replace(a,c)
    open(K+f,'w',encoding='utf-8').write(t)
ed('records.lm2',('''                if: owner = 0
                    Platform\\text\\abort("a dereference of a null pointer")
                if: index < 0LL || (cast: (ulonglong) index) >= (cast: (ulonglong) length(owner))
                    Platform\\text\\abort("an index beyond the length of the Structure that the pointer holds")
''','''                if: owner = 0
                    Platform\\text\\abort("a dereference of a null pointer")
                # the entries are addresses in a Structure and in an Array of addresses alone: an Array of numbers has elements of another width
                typed :@KernelLmx Records\\value\\type_of((cast: (@byte) owner))
                arena :@KernelArena Thread\\item_to_ref_KernelArena\\arena(Thread\\ref_lmx\\current())
                if: typed != Types\\arena_to_ref_lmx\\structure(arena)
                    addresses :int 0
                    if: typed != 0
                        fields :@KernelTypeFields (cast: (@KernelTypeFields) typed\\storage)
                        if: fields\\family = Types\\arena_to_ref_lmx\\characters(arena)
                            element :@KernelLmx (cast: (@KernelLmx) (fields\\target)@)
                            if: element != 0 && Types\\arena_type_to_int\\bigint_cell(arena element) = 0
                                element_family :@KernelLmx (cast: (@KernelTypeFields) element\\storage)\\family
                                addresses := (cast: (int) (element_family = Types\\arena_to_ref_lmx\\pointer(arena) || element_family = Types\\arena_to_ref_lmx\\structure(arena)))
                    if: addresses = 0
                        Platform\\text\\abort("an index through a pointer that holds no Structure and no Array of addresses is not written yet")
                if: index < 0LL || (cast: (ulonglong) index) >= (cast: (ulonglong) length(owner))
                    Platform\\text\\abort("an index beyond the length of the Structure that the pointer holds")
'''))
ed('walk.lm2',('''        # the same asked of the holder of the `@`, whose name goes by its address
        state_holder_to_int_entry:
''','''        # 1 where the place is an entry by an index, `p[i]`, and the value a number: the entry holds an address, and a number has no route to one. A written 0 is the null address
        state_place_value_to_int_entry:
            state :@WalkState
            place :@@
            value :@@
            return: int
            numbered:
                arena :@KernelArena state\\arena
                if: Walk\\state_slot_to_int_entry\\indexed(state place) = 0
                    return: 0
                shown :@WalkType Walk\\state_to_ref_type\\cell(state)
                if: shown = 0
                    return: 0
                kept_callee :@KernelLmx state\\callee
                kept_wanted :@KernelLmx state\\wanted
                kept_found :@KernelLmx state\\found
                outcome :int Walk\\state_slot_out_to_int\\type(state value shown)
                given :@KernelLmx shown\\type
                state\\top := state\\top - 1U
                state\\callee := kept_callee
                state\\wanted := kept_wanted
                state\\found := kept_found
                if: outcome != 0 || given = 0 || Types\\arena_type_to_int\\scalar(arena given) = 0
                    return: 0
                return: (cast: (int) (Walk\\state_slot_to_int\\written_zero(state value) = 0))
        ---
        # the same asked of the holder of the `@`, whose name goes by its address
        state_holder_to_int_entry:
'''),
('''                place_type :@KernelLmx shown\\type
                if: Walk\\state_route_into_to_int\\routed_into(state place_type value) = 0
''','''                place_type :@KernelLmx shown\\type
                if: Walk\\state_place_value_to_int_entry\\numbered(state place value) != 0
                    state\\wanted := Walk\\state_place_name_to_ref_lmx\\of(state place)
                    return: Walk\\state_rule_to_int\\refuse(state "the conversion table has no route from the TYPE of the value to the TYPE of the place")
                if: Walk\\state_route_into_to_int\\routed_into(state place_type value) = 0
'''),
('''                        if: place_outcome = 0 && Walk\\state_route_into_to_int\\routed_into(state place_type inner + 1U) = 0
''','''                        if: place_outcome = 0 && Walk\\state_place_value_to_int_entry\\numbered(state inner inner + 1U) != 0
                            state\\wanted := Walk\\state_place_name_to_ref_lmx\\of(state inner)
                            return: Walk\\state_rule_to_int\\refuse(state "the conversion table has no route from the TYPE of the value to the TYPE of the place")
                        if: place_outcome = 0 && Walk\\state_route_into_to_int\\routed_into(state place_type inner + 1U) = 0
'''))
print('entry-kind lies')
