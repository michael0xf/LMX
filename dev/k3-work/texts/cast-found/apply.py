# apply.py KERNELFOLDER: a `cast:` to a number over a value found by name or by number (README.md; over ../found-arith). Exact text, each once.
import sys
D=sys.argv[1]+'/'
def edit(f,pairs):
    t=open(D+f,encoding='utf-8').read()
    for a,b in pairs:
        if t.count(a)!=1: sys.exit('%s: %d times: %s'%(f,t.count(a),a[:120]))
        t=t.replace(a,b)
    open(D+f,'w',encoding='utf-8').write(t)
edit('names.lm2',[(r"""            # the same under arithmetic whose place states the TYPE: the interpreter computes in the TYPE of the field, so the field is read where that is the stated one, and no route is asked
            valued_exact:
""",r"""            # the same under a `cast:` to a number, a machine cast and no admission: the value is read in its own TYPE and converted as C does, and no table is asked (WALK-NOTES section 65)
            valued_cast:
                if: kept_type@ != 0 && slot_of@ != 0 && (cast: (@) Records\value\type_of((cast: (@byte) slot_of@))) = kept_type@
                    return: slot_of@
                arena :@KernelArena Thread\item_to_ref_KernelArena\arena(Thread\ref_lmx\current())
                into :@KernelLmx Types\arena_spelled_description\get(arena spelled)
                from :@KernelLmx 0
                if: slot_of@ != 0
                    from := Records\value\type_of((cast: (@byte) slot_of@))
                if: from != 0 && from = into
                    kept_type@ := (cast: (@) from)
                    return: slot_of@
                if: from != 0 && into != 0
                    if: Names\arena_from_value_into_place\converted(arena from slot_of@ into place) = 0
                        return: place
                c.fputs("a cast to a number of a found value that is no number: " c.stderr)
                c.fwrite(bytes 1U count c.stderr)
                c.fputs(", the cast to " c.stderr)
                c.fputs(spelled c.stderr)
                Platform\text\abort("\n")
                return: 0
            # the same under arithmetic whose place states the TYPE: the interpreter computes in the TYPE of the field, so the field is read where that is the stated one, and no route is asked
            valued_exact:
""")])
edit('walk.lm2',[(r"""                at :@WalkType Walk\state_to_ref_type\cell(state)
                outcome :int Walk\state_slot_out_to_int\type(state operands + 1U at)
                state\top := state\top - 1U
                if: outcome != 0
                    return: outcome
                if: Types\arena_type_to_int\decimal_cell(arena made)""",r"""                # `(cast: (int) doc\n)`, `(cast: (int) p[i]@)`: the cast names the TYPE of its result, and the found value is read in its own TYPE and converted; the mark is the TYPE of a Structure, which no
                # number has
                cast_of :@@ Walk\state_grouped_to_ref_ref\left(state operands + 1U)
                if: made != 0 && Printer\arena_place\field(arena cast_of) = Printer\field\frame && Walk\state_holder_type_to_int_stated\taken(state (cast: (@KernelLmx) cast_of@) made) != 0
                    if: Walk\state_holder_type_to_int_stated\kept(state (cast: (@KernelLmx) cast_of) Types\arena_to_ref_lmx\structure(arena)) = 0
                        return: 1
                at :@WalkType Walk\state_to_ref_type\cell(state)
                outcome :int Walk\state_slot_out_to_int\type(state operands + 1U at)
                state\top := state\top - 1U
                if: outcome != 0
                    return: outcome
                if: Types\arena_type_to_int\decimal_cell(arena made)"""),
(r"""                if: state\stated_beside = 2
                    search := """,r"""                if: state\stated_beside = 3
                    search := Walk\state_text_text_text_to_ref_lmx\library(state "Names" "slot_bytes_count_spelled_place_kept_to_ref" "valued_cast")
                if: state\stated_beside = 2
                    search := """),
(r"""
                        if: Walk\state_holder_to_ref_lmx_stated\type(state (cast: (@KernelLmx) slot)) = Types\arena_to_ref_lmx\lmx_pointer(state\arena)
                            state\stated_beside := 2
""",r"""
                        if: Walk\state_holder_to_ref_lmx_stated\type(state (cast: (@KernelLmx) slot)) = Types\arena_to_ref_lmx\lmx_pointer(state\arena)
                            state\stated_beside := 2
                        if: Walk\state_holder_to_ref_lmx_stated\type(state (cast: (@KernelLmx) slot)) = Types\arena_to_ref_lmx\structure(state\arena)
                            state\stated_beside := 3
"""),
(r"""
                    if: Walk\state_holder_to_ref_lmx_stated\type(state (cast: (@KernelLmx) slot)) = Types\arena_to_ref_lmx\lmx_pointer(state\arena)
                        state\stated_beside := 2
""",r"""
                    if: Walk\state_holder_to_ref_lmx_stated\type(state (cast: (@KernelLmx) slot)) = Types\arena_to_ref_lmx\lmx_pointer(state\arena)
                        state\stated_beside := 2
                    if: Walk\state_holder_to_ref_lmx_stated\type(state (cast: (@KernelLmx) slot)) = Types\arena_to_ref_lmx\structure(state\arena)
                        state\stated_beside := 3
""")])
