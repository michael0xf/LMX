# apply.py KERNELFOLDER: the initial value of a local Array in parentheses, `c :[3]int (a)`, is the value inside (find of cloud-fable-3; over 222, after ../reader-doors). Exact lines, each once.
import sys
D=sys.argv[1]+'/'
def edit(f,pairs):
    t=open(D+f,encoding='utf-8').read()
    for a,b in pairs:
        if t.count(a)!=1: sys.exit('%s: %d times: %s'%(f,t.count(a),a[:120]))
        t=t.replace(a,b)
    open(D+f,'w',encoding='utf-8').write(t)
# one wrapper is taken off, as everywhere (LMX_semantics :542); what is left is a name, a path, a call, a list or an operation. An operation over whole Arrays is refused by the words of the
# assignment `c := (a * b)`, any other group by words too: until now such a value was left out in silence, and the Array was zeros, or had no storage
edit('walk.lm2',[(r"""                            text_last := text_cells + text_at
                        text_at := text_at + 1U
""",r"""                            text_last := Walk\state_grouped_to_ref_ref\left(state text_cells + text_at)
                        text_at := text_at + 1U
"""),
(r"""                            given_last := given_cells + given_at
                        given_at := given_at + 1U
""",r"""                            given_last := Walk\state_grouped_to_ref_ref\left(state given_cells + given_at)
                        given_at := given_at + 1U
"""),
(r"""                    if: source_cell = 0 && chars_text = 0 && given_parts = 3U && given_last != 0 && (Printer\arena_place\field(arena given_last) = Printer\field\frame || Printer\arena_place\field(arena given_last) = Printer\field\atom)
                        LowerOut\text_to_int\release(element_text)
""",r"""                    if: source_cell = 0 && chars_text = 0 && given_parts = 3U && given_last != 0 && (Printer\arena_place\field(arena given_last) = Printer\field\frame || Printer\arena_place\field(arena given_last) = Printer\field\atom || Printer\arena_place\field(arena given_last) = Printer\field\group)
                        LowerOut\text_to_int\release(element_text)
                        if: Printer\arena_place\field(arena given_last) = Printer\field\frame && Operations\list_name_to_ref_sign\row(state\ops Names\arena_slot\lookup(arena given_last)) != 0
                            # its TYPE is asked for the words alone
                            operated :@WalkType Walk\state_to_ref_type\cell(state)
                            if: operated = 0
                                return: 2
                            of_operation :int Walk\state_slot_out_to_int\type(state given_last operated)
                            state\top := state\top - 1U
                            if: of_operation != 0
                                return: of_operation
""")])
# the interpreter's one taker of an Array (a declaration, an assignment, an actual) takes the wrappers off too
edit('interpreter.lm2',[(r"""                arena :@KernelArena state\arena
                object@ := 0
                if: Interpreter\state_type_slot_to_int\written(state type slot) != 0
""",r"""                arena :@KernelArena state\arena
                object@ := 0
                while: Printer\arena_place\field(arena slot) = Printer\field\group && length((cast: (@KernelLmx) slot@)) = 1U
                    slot := (cast: (@@) ((cast: (@KernelLmx) slot@))\storage)
                if: Interpreter\state_type_slot_to_int\written(state type slot) != 0
""")])
# and the Array that a path reaches, the right side of an assignment to an Array field and the operand of `length`
edit('interpreter.lm2',[(r"""            array_reached:
                arena :@KernelArena state\arena
""",r"""            array_reached:
                arena :@KernelArena state\arena
                while: Printer\arena_place\field(arena slot) = Printer\field\group && length((cast: (@KernelLmx) slot@)) = 1U
                    slot := (cast: (@@) ((cast: (@KernelLmx) slot@))\storage)
""")])
