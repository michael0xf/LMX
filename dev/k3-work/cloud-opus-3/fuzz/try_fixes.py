# try_fixes.py <kernel folder>: the changes of FINDS.md tried on a COPY of the kernel. Each place is found by its text, once; no text, no change.
import sys
K=sys.argv[1]+'/'
def once(f,a,b):
    s=open(K+f).read(); assert s.count(a)==1,(f,s.count(a),a); open(K+f,'w').write(s.replace(a,b))
once('builder.lm2',"""                        if: Records\\value\\type_of((cast: (@byte) slot@)) = Types\\arena_to_ref_lmx\\structure(arena)
                            steps[count]\\structure := (cast: (@KernelLmx) slot@)
""","""                        if: Records\\value\\type_of((cast: (@byte) slot@)) = Types\\arena_to_ref_lmx\\structure(arena) && (cast: (@) name) != slot@
                            steps[count]\\structure := (cast: (@KernelLmx) slot@)
""")
once('reader.lm2',"if: list\\modifier = 0 && (state\\text[at] = ')' || state\\text[at] = ']') && at + 1U < stop && state\\text[at + 1U] = '['","if: list\\square != 1 && list\\modifier = 0 && (state\\text[at] = ')' || state\\text[at] = ']') && at + 1U < stop && state\\text[at + 1U] = '['")
once('reader.lm2',"if: (state\\text[first] = '=' || state\\text[first] = '*') && first + 2U < stop &&","if: first + 2U < stop && (state\\text[first] = '=' || state\\text[first] = '*') &&")
once('reader.lm2',"separated :int (state\\text[first] = ';' || state\\text[first] = ',')","separated :int (cast: (int) (first < stop && (state\\text[first] = ';' || state\\text[first] = ',')))")

# find 12: a list that ends with a refusal, or gives its place up, gives its operations back
once('reader.lm2',"""                made :@KernelLmx Reader\\state_list_to_ref_lmx\\made(state list)
                if: made = 0
                    return: 1
                # a Mix mark is noted""","""                made :@KernelLmx Reader\\state_list_to_ref_lmx\\made(state list)
                if: made = 0
                    if: list\\ops != 0
                        Operations\\list_to_int\\release(list\\ops)
                        list\\ops := 0
                    return: 1
                # a Mix mark is noted""")
once('reader.lm2',"""                if: list\\pholder != 0
                    return: 0
""","""                if: list\\pholder != 0
                    Operations\\list_to_int\\release(list\\ops)
                    list\\ops := 0
                    return: 0
""")
