# apply.py KERNELFOLDER: an input `xs :@[]@Model`, the address of an Array of pointers to a Structure of the program, is a pointer for the body of its method as it is for the header. The TYPE of
# the input lost the first @: the header took the address, the body made an Array of its own and copied `lm_in_xs`, which stood nowhere, and the C did not compile
import sys
def ed(f,*prs):
    q=sys.argv[1]+'/'+f; s=open(q,encoding='utf-8').read()
    for a,c in prs:
        assert s.count(a)==1,(f,s.count(a),a[:130]); s=s.replace(a,c)
    open(q,'w',encoding='utf-8').write(s)
ed('walk.lm2',('''                        candidate :@KernelLmx Walk\\state_candidate_to_ref_lmx\\typed(state formal)
                        if: candidate != 0
                            into := candidate
                # an input that the builder settled''','''                        candidate :@KernelLmx Walk\\state_candidate_to_ref_lmx\\typed(state formal)
                        if: candidate != 0
                            into := candidate
                        # the cell says that it is a pointer to an Array (kind 2, by which the header is written): the TYPE says the same
                        if: into != 0 && Walk\\arena_type_to_int\\array(arena into) != 0 && Walk\\arena_type_to_int\\pointer(arena into) = 0 && Walk\\state_array_cell_to_int\\kind(state formal) = 2
                            into := Builder\\arena_type_count\\pointers(arena into 1U 0)
                # an input that the builder settled'''))
print('pointer-input lies')
