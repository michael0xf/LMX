# apply.py KERNELFOLDER: a path to a line of a block whose value is computed, `int: x := f(), y := 20`, `S\int\x`, is refused as a path to `x :int f()` is (over 223, after ../array-group). Exact lines, each once.
import sys
D=sys.argv[1]+'/'
def edit(f,pairs):
    t=open(D+f,encoding='utf-8').read()
    for a,b in pairs:
        if t.count(a)!=1: sys.exit('%s: %d times: %s'%(f,t.count(a),a[:120]))
        t=t.replace(a,b)
    open(D+f,'w',encoding='utf-8').write(t)
# the value of the line is a Structure, a call or an operation, and no record: its address was read as the number, in silence (16 for 3)
edit('walk.lm2',[(r"""                    owner := (cast: (@KernelLmx) leaf@)
                    leaf := (cast: (@@) owner\storage) + 1U
                # a field that the graph holds""",r"""                    owner := (cast: (@KernelLmx) leaf@)
                    leaf := (cast: (@@) owner\storage) + 1U
                    if: leaf@ != 0 && Records\value\type_of((cast: (@byte) leaf@)) = Types\arena_to_ref_lmx\structure(arena)
                        return: Walk\state_form_to_int\note(state "the field is a declaration that is not one record" 0)
                # a field that the graph holds""")])
# and behind a pointer, `q\x` for q :@S
edit('walk.lm2',[(r"""                if: Printer\arena_place\field(arena met\cell) = Printer\field\declaration
                    return: Walk\state_form_to_int\note(state "the field is a declaration that is not one record" 0)
                number :size_t Walk\state_owner_cell_to_size_t\last(state model met\cell)
""",r"""                if: Printer\arena_place\field(arena met\cell) = Printer\field\declaration
                    return: Walk\state_form_to_int\note(state "the field is a declaration that is not one record" 0)
                met_cell :@@ met\cell
                if: Printer\arena_place\field(arena met_cell) = Printer\field\frame && Printer\arena_name_word\equals(arena Names\arena_slot\lookup(arena met_cell) ":=") != 0 && length((cast: (@KernelLmx) met_cell@)) = 2U
                    line_sides :@KernelLmx (cast: (@KernelLmx) met_cell@)
                    of_line :@byte (cast: (@byte) ((cast: (@@) line_sides\storage))[1])
                    if: of_line != 0 && Records\value\type_of(of_line) = Types\arena_to_ref_lmx\structure(arena)
                        state\wanted := member
                        return: Walk\state_form_to_int\note(state "the field is a declaration that is not one record" 0)
                number :size_t Walk\state_owner_cell_to_size_t\last(state model met\cell)
""")])
