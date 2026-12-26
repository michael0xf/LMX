# apply.py KERNELFOLDER: an element of a written list in a declaration, `owned :[]int [copy(values)]`, is asked for its TYPE as in an assignment (find of cloud-sonnet-2; over 223, after ../block-computed). Exact lines, each once.
import sys
D=sys.argv[1]+'/'
def edit(f,pairs):
    t=open(D+f,encoding='utf-8').read()
    for a,b in pairs:
        if t.count(a)!=1: sys.exit('%s: %d times: %s'%(f,t.count(a),a[:120]))
        t=t.replace(a,b)
    open(D+f,'w',encoding='utf-8').write(t)
# asked of a decimal and a real alone, so the address of an Array or a pointer went into the cell of an int, and only a strict compiler of C said so
edit('walk.lm2',[(r"""                        if: (Types\arena_type_to_int\decimal_cell(arena element) != 0 || Types\arena_type_to_int\real_cell(arena element) != 0) && Walk\state_route_into_to_int\routed_into(state element (cast: (@@) element_cells[stored])) = 0
                            LowerOut\text_to_int\release(element_text)
                            Memory\address\free(element_cells)
                            return: Walk\state_rule_to_int\refuse(state "the conversion table has no route from the TYPE of the value to the TYPE of the elements")
""",r"""                        if: (Walk\state_type_number_to_int\number_kind(state element) != 0 || Types\arena_type_to_int\decimal_cell(arena element) != 0 || Types\arena_type_to_int\real_cell(arena element) != 0) && Walk\state_route_into_to_int\routed_into(state element (cast: (@@) element_cells[stored])) = 0
                            LowerOut\text_to_int\release(element_text)
                            Memory\address\free(element_cells)
                            # what was noted on the way here (the square, as an expression) is not the reason
                            if: state\ruled = 0
                                state\form := 0
                                state\form_sentence := 0
                                state\wanted := name
                            return: Walk\state_rule_to_int\refuse(state "the conversion table has no route from the TYPE of the value to the TYPE of the elements")
"""),
# the same words for an assignment, `owned := [copy(values)]`
(r"""                        if: Walk\state_route_into_to_int\routed_into(state element cells + at) = 0
                            return: Walk\state_rule_to_int\refuse(state "the conversion table has no route from the TYPE of the value to the TYPE of the elements")
""",r"""                        if: Walk\state_route_into_to_int\routed_into(state element cells + at) = 0
                            # what was noted on the way here (the square, as an expression) is not the reason
                            if: state\ruled = 0
                                state\form := 0
                                state\form_sentence := 0
                                state\wanted := Walk\state_place_name_to_ref_lmx\of(state place)
                            return: Walk\state_rule_to_int\refuse(state "the conversion table has no route from the TYPE of the value to the TYPE of the elements")
""")])
