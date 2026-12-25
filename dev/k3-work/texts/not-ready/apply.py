# apply.py KERNELFOLDER: a place that has no value and that every run reads is refused by words, through the methods called by a path too. walk.lm2, by words; over 207, own-initial and called-reads
import sys,os
F=sys.argv[1]; p=os.path.join(F,'walk.lm2'); t=open(p,encoding='utf-8').read(); n=0
def lay(o,w):
    global t,n
    assert t.count(o)==1,(t.count(o),o[:100]); t=t.replace(o,w); n+=1
lay('''        state_default_text_to_int:
            state :@WalkState
''','''        # WHETHER NO RUN AVOIDS THE READ of the place name of the group reads_owner: only the row of statements that every run goes through is looked at, up to the first that branches, repeats or
        # leaves; so a program that reads the place under a condition is not refused for it. The methods called on the way are looked into the same way
        state_slot_to_int_surely:
            state :@WalkState
            slot :@@
            name :@KernelLmx
            return: int
            # by the statements of the method whose Frame is at slot
            method:
                arena :@KernelArena state\\arena
                node :@KernelLmx (cast: (@KernelLmx) slot@)
                ring_at :size_t 0U
                while: ring_at < state\\reads_depth
                    if: (cast: (@byte) state\\reads_ring[ring_at]) = (cast: (@byte) node)
                        return: 0
                    ring_at := ring_at + 1U
                if: Walk\\state_to_int\\reads_place(state) != 0
                    return: 0
                state\\reads_ring[state\\reads_depth] := (cast: (@) node)
                state\\reads_depth := state\\reads_depth + 1U
                cells :@@ (cast: (@@) node\\storage)
                answer :int 0
                at :size_t 0U
                while: answer = 0 && at < length(node)
                    kind :int Printer\\arena_place\\field(arena cells + at)
                    label :@KernelLmx Names\\arena_slot\\lookup(arena cells + at)
                    # a local of that name, or a write of the place, comes first: what is read after it is another value
                    if: (kind = Printer\\field\\record || kind = Printer\\field\\declaration) && label = name
                        break
                    if: kind = Printer\\field\\record || kind = Printer\\field\\literal || kind = Printer\\field\\comment || kind = Printer\\field\\skip || kind = Printer\\field\\string_mark
                        at := at + 1U
                        continue
                    if: label != 0 && Walk\\lmx_text_to_int\\among(label "if while for each until choose else os catch throws context import include break continue") != 0
                        break
                    answer := Walk\\state_slot_to_int_surely\\cell(state (cells + at) name)
                    if: label != 0 && Walk\\lmx_text_to_int\\among(label "return throw") != 0
                        break
                    if: label != 0 && Walk\\lmx_text_to_int\\among(label ":=") != 0
                        written :@KernelLmx (cast: (@KernelLmx) (cells + at)@)
                        if: length(written) != 0U && Names\\arena_slot\\lookup(arena (cast: (@@) written\\storage)) = name
                            break
                    at := at + 1U
                state\\reads_depth := state\\reads_depth - 1U
                return: answer
            # by the parts of an expression that are always computed
            cell:
                arena :@KernelArena state\\arena
                field :int Printer\\arena_place\\field(arena slot)
                if: field = Printer\\field\\literal || field = Printer\\field\\record || field = Printer\\field\\comment || field = Printer\\field\\skip || field = Printer\\field\\string_mark
                    return: 0
                label :@KernelLmx Names\\arena_slot\\lookup(arena slot)
                if: label != 0 && Printer\\arena_name\\composite(arena label) != 0
                    label := 0
                if: field = Printer\\field\\atom
                    return: (cast: (int) (label = name))
                held :@KernelLmx (cast: (@KernelLmx) slot@)
                if: held = 0 || Records\\value\\type_of((cast: (@byte) held)) != Types\\arena_to_ref_lmx\\structure(arena)
                    return: 0
                cells :@@ (cast: (@@) held\\storage)
                if: label != 0 && Walk\\lmx_text_to_int\\among(label "sizeof type sys.alignof satisfies @ choose") != 0
                    return: 0
                from :size_t 0U
                last :size_t length(held)
                # a declaration: its name and its TYPE read nothing, its value is the last cell
                if: field = Printer\\field\\declaration
                    if: last < 3U
                        return: 0
                    from := last - 1U
                # the left part of `:=` and of a label is written
                if: label != 0 && Walk\\lmx_text_to_int\\among(label ":=") != 0 && last = 2U && Printer\\arena_place\\field(arena cells) = Printer\\field\\atom
                    from := 1U
                # the right part of `&&` and `||` is computed under a condition
                if: label != 0 && Walk\\lmx_text_to_int\\among(label "&& ||") != 0 && last > 1U
                    last := 1U
                path :int 0
                if: label != 0 && length(label) = 1U && ((cast: (@char) label\\storage))@ = '\\\\'
                    path := 1
                at :size_t from
                while: at < last
                    # a step of a path is the name of a field; what stands inside it is computed
                    if: path = 0 || at = 0U || Printer\\arena_place\\field(arena cells + at) != Printer\\field\\atom
                        if: path != 0 && at != 0U
                            inner :@KernelLmx (cast: (@KernelLmx) (cells + at)@)
                            inner_cells :@@ (cast: (@@) inner\\storage)
                            deep :size_t 0U
                            while: deep < length(inner)
                                if: Walk\\state_slot_to_int_surely\\cell(state (inner_cells + deep) name) != 0
                                    return: 1
                                deep := deep + 1U
                        else:
                            if: Walk\\state_slot_to_int_surely\\cell(state (cells + at) name) != 0
                                return: 1
                    at := at + 1U
                if: field != Printer\\field\\frame || label = 0 || state\\reads_depth = 0U
                    return: 0
                looked_from :@KernelLmx (cast: (@KernelLmx) state\\reads_ring[state\\reads_depth - 1U])
                called :@KernelLmx 0
                call_node :@KernelLmx held
                if: path != 0
                    if: length(held) < 2U || Printer\\arena_place\\field(arena cells + (length(held) - 1U)) != Printer\\field\\frame
                        return: 0
                    call_node := (cast: (@KernelLmx) (cells + (length(held) - 1U))@)
                    called := Walk\\state_node_ref_size_to_ref_lmx_path\\method(state looked_from cells length(held))
                else:
                    called := Walk\\state_node_ref_size_to_ref_lmx_path\\method(state looked_from slot 1U)
                if: called = 0 || called = held
                    return: 0
                if: Walk\\state_node_name_to_int_reads\\reaches(state called name call_node) = 0 || Walk\\state_node_name_to_int_reads\\given(state called name call_node) != 0
                    return: 0
                return: Walk\\state_slot_to_int_surely\\method(state (cast: (@@) @called) name)
        ---
        state_default_text_to_int:
            state :@WalkState
''')
# an input with no value that a call leaves out
lay('''                                state\\group := kept_group
                                if: read_here != 0
''','''                                if: read_here = 0 && saved != 0
                                    kept_called :@KernelLmx saved
                                    state\\reads_owner := group
                                    state\\reads_depth := 0U
                                    read_here := Walk\\state_slot_to_int_surely\\method(state (cast: (@@) @kept_called) formal_name)
                                    state\\reads_depth := 0U
                                state\\group := kept_group
                                if: read_here != 0
''')
# a place whose own value, or the value of a place before it, reads it
lay('''                    if: computed != 0 && ((wanted_bits >> index) & 1U) != 0U
''','''                    if: computed != 0 && ((wanted_bits >> index) & 1U) != 0U
                        needy :size_t index
                        while: needy < count
                            state\\want_at := needy
                            Walk\\state_places_restore\\restore(state places_list needy)
                            needy_name :@KernelLmx state\\want_name
                            needy_value :@@ 0
                            if: state\\want_cell != 0
                                needy_value := Walk\\state_default_to_ref\\value(state state\\want_cell)
                            state\\want_on := 0
                            state\\want_name := 0
                            named_there :int 0
                            if: needy_value != 0 && needy_name != 0
                                state\\reads_depth := 0U
                                if: Walk\\state_to_int\\reads_place(state) != 0
                                    return: 2
                                state\\reads_ring[0] := (cast: (@) holder)
                                state\\reads_depth := 1U
                                state\\reads_owner := holder
                                named_there := Walk\\state_slot_to_int_surely\\cell(state computed needy_name)
                                state\\reads_depth := 0U
                            if: named_there != 0 && needy = index
                                state\\wanted := needy_name
                                return: Walk\\state_rule_to_int\\refuse(state "the declared value of a place needs that place before it has a value")
                            # a place declared after it has its value where the call gives it; left out, it is not there yet
                            if: named_there != 0
                                LowerOut\\text_count_to_int\\spaces(text indent)
                                if: LowerOut\\text_word_to_int\\add(text "if: ((lm_absent >> ") != 0 || LowerOut\\text_number_to_int\\write(text index) != 0 || LowerOut\\text_word_to_int\\add(text "U) & 1U) != 0U && ((lm_absent >> ") != 0 || LowerOut\\text_number_to_int\\write(text needy) != 0 || LowerOut\\text_word_to_int\\add(text "U) & 1U) != 0U\\n") != 0
                                    return: 2
                                LowerOut\\text_count_to_int\\spaces(text indent + 4U)
                                if: LowerOut\\text_word_to_int\\add(text "c.fputs(\\"a declared value is named before it is computed at the call: ") != 0 || LowerOut\\text_name_to_int\\add(text needy_name) != 0 || LowerOut\\text_word_to_int\\add(text "\\\\n\\" c.stderr)\\n") != 0
                                    return: 2
                                LowerOut\\text_count_to_int\\spaces(text indent + 4U)
                                if: LowerOut\\text_word_to_int\\add(text "c.exit(16)\\n") != 0
                                    return: 2
                            needy := needy + 1U
''')
open(p,'w',encoding='utf-8').write(t); print('walk.lm2',n)
