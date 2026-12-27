# apply.py KERNELFOLDER: arithmetic with a value found by name or by number, under a stated TYPE (README.md; over ../copy-path). Exact text, each once.
import sys
D=sys.argv[1]+'/'
def edit(f,pairs):
    t=open(D+f,encoding='utf-8').read()
    for a,b in pairs:
        if t.count(a)!=1: sys.exit('%s: %d times: %s'%(f,t.count(a),a[:120]))
        t=t.replace(a,b)
    open(D+f,'w',encoding='utf-8').write(t)
edit('names.lm2',[(r"""            # the same beside a typed operand of an operation: only a route that widens without loss, for the interpreter would compute in the common TYPE of the two
            valued_beside:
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
                routed :int 0
                if: from != 0 && into != 0 && ConversionTable\admits\allowed(arena from into) != 0
                    kind :int ConversionTable\arithmetic_kind\of(arena from into)
                    # an integer fits a floating TYPE without loss where that TYPE is double or wider and the integer has 32 bits or fewer
                    # and an unsigned integer fits a signed one of more bytes: every value of it is there
                    if: kind = 0 || kind = 1 || (kind = 3 && ConversionTable\arithmetic_sign\of(arena from) = 2 && Types\item\bytes(from) < Types\item\bytes(into)) || (kind = 4 && Types\item\bytes(into) >= sizeof(double) && Types\item\bytes(from) <= 4U)
                        routed := 1
                if: routed != 0
                    if: Names\arena_from_value_into_place\converted(arena from slot_of@ into place) = 0
                        return: place
                c.fputs("the TYPE of the field does not widen without loss to the TYPE of the operand beside it: " c.stderr)
                c.fwrite(bytes 1U count c.stderr)
                c.fputs(", from " c.stderr)
                from_name :@KernelLmx Types\arena_type_to_ref_lmx\system_name(arena from)
                if: from_name != 0
                    c.fwrite((cast: (@char) from_name\storage) 1U length(from_name) c.stderr)
                else:
                    c.fputs("a TYPE of the program" c.stderr)
                c.fputs(" to " c.stderr)
                c.fputs(spelled c.stderr)
                Platform\text\abort("\n")
                return: 0
""",r"""            # the same beside a typed operand of an operation: only a route that widens without loss, for the interpreter would compute in the common TYPE of the two
            valued_beside:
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
                routed :int 0
                if: from != 0 && into != 0 && ConversionTable\admits\allowed(arena from into) != 0
                    kind :int ConversionTable\arithmetic_kind\of(arena from into)
                    # an integer fits a floating TYPE without loss where that TYPE is double or wider and the integer has 32 bits or fewer
                    # and an unsigned integer fits a signed one of more bytes: every value of it is there
                    if: kind = 0 || kind = 1 || (kind = 3 && ConversionTable\arithmetic_sign\of(arena from) = 2 && Types\item\bytes(from) < Types\item\bytes(into)) || (kind = 4 && Types\item\bytes(into) >= sizeof(double) && Types\item\bytes(from) <= 4U)
                        routed := 1
                if: routed != 0
                    if: Names\arena_from_value_into_place\converted(arena from slot_of@ into place) = 0
                        return: place
                c.fputs("the TYPE of the field does not widen without loss to the TYPE of the operand beside it: " c.stderr)
                c.fwrite(bytes 1U count c.stderr)
                c.fputs(", from " c.stderr)
                from_name :@KernelLmx Types\arena_type_to_ref_lmx\system_name(arena from)
                if: from_name != 0
                    c.fwrite((cast: (@char) from_name\storage) 1U length(from_name) c.stderr)
                else:
                    c.fputs("a TYPE of the program" c.stderr)
                c.fputs(" to " c.stderr)
                c.fputs(spelled c.stderr)
                Platform\text\abort("\n")
                return: 0
            # the same under arithmetic whose place states the TYPE: the interpreter computes in the TYPE of the field, so the field is read where that is the stated one, and no route is asked
            valued_exact:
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
                c.fputs("arithmetic with a found value is done in its own TYPE, and the place states another; take it into a place of its TYPE first: " c.stderr)
                c.fwrite(bytes 1U count c.stderr)
                c.fputs(", of " c.stderr)
                from_name :@KernelLmx Types\arena_type_to_ref_lmx\system_name(arena from)
                if: from_name != 0
                    c.fwrite((cast: (@char) from_name\storage) 1U length(from_name) c.stderr)
                else:
                    c.fputs("a TYPE of the program" c.stderr)
                c.fputs(", the place " c.stderr)
                c.fputs(spelled c.stderr)
                Platform\text\abort("\n")
                return: 0
""")])
edit('walk.lm2',[(r"""        # AN OPERAND FOUND BY NAME (LMX_semantics 9.1.4): it takes the TYPE of the typed operand beside it; beside a literal the whole comparison is asked of the kernel, by the class of the field
        state_holder_left_right_to_int_beside:
""",r"""        # THE TYPE THAT A PLACE STATES GOES THROUGH ARITHMETIC to every found value under it (LMX_semantics 9.1.4; fable_pc, 26 December): `x :int item\n + 1`. The operations are `+ - * / %`, the bitwise ones,
        # the shifts, a sign before an operand and brackets; under them stand numbers and found values alone
        state_slot_type_to_int_spread:
            state :@WalkState
            slot :@@
            type :@KernelLmx
            return: int
            # how many found values stand under the node, or -1 where something else stands there; with a TYPE each of them is told to be read as that TYPE and no other
            leaves:
                arena :@KernelArena state\arena
                node :@@ Walk\state_grouped_to_ref_ref\left(state slot)
                field :int Printer\arena_place\field(arena node)
                if: field = Printer\field\literal
                    return: 0
                name :@KernelLmx Names\arena_slot\lookup(arena node)
                if: field != Printer\field\frame || name = 0
                    return: -1
                holder :@KernelLmx (cast: (@KernelLmx) node@)
                found :int Walk\state_slot_to_int_entry\value(state node)
                if: found = 0 && Printer\arena_name_word\equals(arena name "\\") != 0
                    found := (cast: (int) (Walk\state_unknown_path_to_int\named(state holder) != 0))
                if: found != 0
                    if: type != 0
                        if: Walk\state_holder_type_to_int_stated\taken(state holder type) = 0 || Walk\state_holder_type_to_int_stated\kept(state (cast: (@KernelLmx) node) Types\arena_to_ref_lmx\lmx_pointer(arena)) = 0
                            return: -1
                    return: 1
                row :@ExpressionSign Operations\list_name_to_ref_sign\row(state\ops name)
                if: row = 0
                    return: -1
                kind :int row\kind
                if: kind != Operations\kinds\arithmetic && kind != Operations\kinds\bitwise && kind != Operations\kinds\shift
                    return: -1
                cells :@@ (cast: (@@) holder\storage)
                count :int 0
                at :size_t 0U
                while: at < length(holder)
                    part :int Walk\state_slot_type_to_int_spread\leaves(state cells + at type)
                    if: part < 0
                        return: -1
                    count := count + part
                    at := at + 1U
                return: count
            # 1 where the node is such an operation with a found value under it, and the TYPE is told to each; 0 otherwise
            told:
                arena :@KernelArena state\arena
                if: state\flat = 0 || type = 0 || ConversionTable\arithmetic_class\of(arena type) < 0 || Types\arena_type_to_ref_lmx\system_name(arena type) = 0
                    return: 0
                node :@@ Walk\state_grouped_to_ref_ref\left(state slot)
                name :@KernelLmx Names\arena_slot\lookup(arena node)
                if: Printer\arena_place\field(arena node) != Printer\field\frame || name = 0 || Operations\list_name_to_ref_sign\row(state\ops name) = 0
                    return: 0
                if: Printer\arena_name_word\equals(arena name "\\") != 0 || Walk\state_slot_to_int_entry\value(state node) != 0
                    return: 0
                if: Walk\state_slot_type_to_int_spread\leaves(state node 0) <= 0
                    return: 0
                return: (cast: (int) (Walk\state_slot_type_to_int_spread\leaves(state node type) > 0))
        ---
        # AN OPERAND FOUND BY NAME (LMX_semantics 9.1.4): it takes the TYPE of the typed operand beside it; beside a literal the whole comparison is asked of the kernel, by the class of the field
        state_holder_left_right_to_int_beside:
"""),
(r"""                # a field found by name while the program runs takes the TYPE of this place; its own TYPE is asked there, by the table of the actor
""",r"""                # `item\n + 1`: the place states the TYPE for what is found under the arithmetic, and the expression goes on as one of places of that TYPE
                Walk\state_slot_type_to_int_spread\told(state value into)
                # a field found by name while the program runs takes the TYPE of this place; its own TYPE is asked there, by the table of the actor
"""),
(r"""                outcome :int Walk\state_slot_out_to_int\type(state operands left)
                if: outcome = 0
                    outcome := Walk\state_slot_out_to_int\type(state operands + 1U right)
                if: outcome = 0 && kind = Operations\kinds\comparison && Walk\lmx_text_to_int\among(name "= !=") != 0
""",r"""                # `(item\n + 1) * k`: the other operand, the nearer one, states the TYPE for what is found under an operation at this side
                if: state\flat != 0 && kind != Operations\kinds\logical && length(holder) = 2U
                    side :size_t 0U
                    while: side < 2U
                        if: (kind != Operations\kinds\assignment || side = 1U) && Walk\state_slot_type_to_int_spread\leaves(state operands + side 0) > 0 && Walk\state_slot_type_to_int_spread\leaves(state operands + (1U - side) 0) < 0
                            teller :@WalkType Walk\state_to_ref_type\cell(state)
                            told_kept :@KernelLmx state\callee
                            told_outcome :int 1
                            if: teller != 0
                                told_outcome := Walk\state_slot_out_to_int\type(state operands + (1U - side) teller)
                                told_type :@KernelLmx teller\type
                                state\top := state\top - 1U
                                state\callee := told_kept
                                if: told_outcome = 0
                                    Walk\state_slot_type_to_int_spread\told(state operands + side told_type)
                        side := side + 1U
                outcome :int Walk\state_slot_out_to_int\type(state operands left)
                if: outcome = 0
                    outcome := Walk\state_slot_out_to_int\type(state operands + 1U right)
                if: outcome = 0 && kind = Operations\kinds\comparison && Walk\lmx_text_to_int\among(name "= !=") != 0
"""),
(r"""                    search := Walk\state_text_text_text_to_ref_lmx\library(state "Names" "slot_bytes_count_spelled_place_kept_to_ref" "valued_beside")
""",r"""                    search := Walk\state_text_text_text_to_ref_lmx\library(state "Names" "slot_bytes_count_spelled_place_kept_to_ref" "valued_beside")
                if: state\stated_beside = 2
                    search := Walk\state_text_text_text_to_ref_lmx\library(state "Names" "slot_bytes_count_spelled_place_kept_to_ref" "valued_exact")
"""),
(r"""
                        state\stated_beside := (cast: (int) (Walk\state_holder_to_ref_lmx_stated\type(state (cast: (@KernelLmx) slot)) != 0))
""",r"""
                        state\stated_beside := (cast: (int) (Walk\state_holder_to_ref_lmx_stated\type(state (cast: (@KernelLmx) slot)) != 0))
                        if: Walk\state_holder_to_ref_lmx_stated\type(state (cast: (@KernelLmx) slot)) = Types\arena_to_ref_lmx\lmx_pointer(state\arena)
                            state\stated_beside := 2
"""),
(r"""
                    state\stated_beside := (cast: (int) (Walk\state_holder_to_ref_lmx_stated\type(state (cast: (@KernelLmx) slot)) != 0))
""",r"""
                    state\stated_beside := (cast: (int) (Walk\state_holder_to_ref_lmx_stated\type(state (cast: (@KernelLmx) slot)) != 0))
                    if: Walk\state_holder_to_ref_lmx_stated\type(state (cast: (@KernelLmx) slot)) = Types\arena_to_ref_lmx\lmx_pointer(state\arena)
                        state\stated_beside := 2
""")])
