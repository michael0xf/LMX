# apply.py KERNELFOLDER: the address of a method of a general signature (Calls\Body, Calls\Host) that needs places of an owner above is allowed only as an actual of a call of a method: handed on, it is the body of
# another Thread, where the entry's copies are right (tests/running.lm2). Kept in a place, called, or given to a function of C it may be called while the owner is active: there the active place is due (LMX_semantics 17.2)
# and the entry cannot find it. Refused by words, 15. layout.lm2, walk.lm2, by words; after ../entries.
import sys,os
F=sys.argv[1]; T={}; E={}; N={}
def lay(f,o,w):
    if f not in T:
        s=open(os.path.join(F,f),encoding='utf-8',newline='').read(); E[f]='\r\n' in s; T[f]=s.replace('\r\n','\n'); N[f]=0
    assert T[f].count(o)==1,(f,T[f].count(o),o[:120]); T[f]=T[f].replace(o,w); N[f]+=1
lay('layout.lm2','''            method_ref :@KernelLmx
''','''            method_ref :@KernelLmx
            # a place of an owner above that the method needs, by its name; 0 where it needs none
            method_hidden :@KernelLmx
''')
lay('layout.lm2','''            open_blocks :''','''            # the actuals of the call of a method that is written now, the inner one first
            handing :@CallBinding
            open_blocks :''')
lay('walk.lm2','''                out\\method_ref := 0
''','''                out\\method_ref := 0
                out\\method_hidden := 0
''')
lay('walk.lm2','''                        owner_above :@KernelLmx Walk\\method_group_to_ref_lmx\\of(state named_method)\\parent
                        hidden_places :int 0
''','''                        owner_above :@KernelLmx Walk\\method_group_to_ref_lmx\\of(state named_method)\\parent
                        hidden_places :int 0
                        hidden_name :@KernelLmx 0
''')
lay('walk.lm2','''                                    hidden_places := 1
                                probe_index := probe_index + 1U
''','''                                    hidden_places := 1
                                    hidden_name := state\\want_name
                                probe_index := probe_index + 1U
''')
lay('walk.lm2','''                            out\\method_ref := named_method
''','''                            out\\method_ref := named_method
                            out\\method_hidden := hidden_name
''')
lay('walk.lm2','''                    if: graph_outcome = 0 && graph_cell\\method_ref != 0
''','''                    if: graph_outcome = 0 && graph_cell\\method_ref != 0 && graph_cell\\method_hidden != 0 && Walk\\state_slot_to_int_handed\\on(state slot) = 0
                        both :@LowerText LowerOut\\to_ref_text\\new()
                        if: both = 0 || Walk\\state_node_text_to_int\\written(state graph_cell\\method_ref both) != 0 || LowerOut\\text_word_to_int\\add(both ", the place ") != 0
                            return: 2
                        if: LowerOut\\text_lmx_to_int\\add(both graph_cell\\method_hidden) != 0
                            return: 2
                        state\\wanted := Names\\arena_bytes_count\\intern(arena both\\bytes both\\used)
                        LowerOut\\text_to_int\\release(both)
                        return: Walk\\state_form_to_int\\note(state "the address of a method that needs a place of an owner above is kept, called or given to C, and not handed to a call of a method:")
                    if: graph_outcome = 0 && graph_cell\\method_ref != 0
''')
lay('walk.lm2','''                kept_callee :@KernelLmx state\\bind_callee
                state\\bind_callee := saved
                outcome :int Walk\\state_slot_binding_text_to_int\\bind_write(state slot @binding text)
                state\\bind_callee := kept_callee
''','''                kept_callee :@KernelLmx state\\bind_callee
                kept_handing :@CallBinding state\\handing
                state\\bind_callee := saved
                state\\handing := @binding
                outcome :int Walk\\state_slot_binding_text_to_int\\bind_write(state slot @binding text)
                state\\bind_callee := kept_callee
                state\\handing := kept_handing
''')
lay('walk.lm2','''        state_entry_to_int:
            state :@WalkState
''','''        state_slot_to_int_handed:
            state :@WalkState
            slot :@@
            return: int
            # 1 where the node at slot is itself an actual of the call of a method that is written now, bare, under `@`, in round brackets or converted by a cast
            on:
                if: state\\handing = 0
                    return: 0
                arena :@KernelArena state\\arena
                each :size_t 0U
                while: each < state\\handing\\count
                    at :@@ (cast: (@@) state\\handing\\values[each])
                    each := each + 1U
                    while: at != 0
                        if: at = slot || at@ = slot@
                            return: 1
                        field :int Printer\\arena_place\\field(arena at)
                        if: field != Printer\\field\\group && field != Printer\\field\\frame
                            break
                        held :@KernelLmx (cast: (@KernelLmx) at@)
                        head :@KernelLmx Names\\arena_slot\\lookup(arena at)
                        if: length(held) = 0U || (field = Printer\\field\\group && length(held) != 1U) || (field = Printer\\field\\frame && (head = 0 || Walk\\lmx_text_to_int\\among(head "@ cast") = 0))
                            break
                        at := (cast: (@@) held\\storage) + (length(held) - 1U)
                return: 0
        ---
        state_entry_to_int:
            state :@WalkState
''')
# a word that is a place of the group itself, or of a level between, is that place and names no Structure above it: the input `lexical` of a general signature is no call of a group `lexical`
lay('walk.lm2','''                                    while: found = 0 && level_node != 0
                                        found := Walk\\state_holder_name_to_ref_lmx\\level(state level_node word)
                                        level_node := level_node\\parent
''','''                                    met_already :int (cast: (int) (found != 0))
                                    while: found = 0 && level_node != 0
                                        found := Walk\\state_holder_name_to_ref_lmx\\level(state level_node word)
                                        level_node := level_node\\parent
                                    if: found != 0 && met_already = 0
                                        level_node := node
                                        while: found != 0 && level_node != 0 && level_node != found\\parent
                                            level_cells :@@ (cast: (@@) level_node\\storage)
                                            level_at :size_t 0U
                                            while: found != 0 && level_at < length(level_node)
                                                if: Names\\arena_slot\\lookup(arena level_cells + level_at) = word
                                                    level_kind :int Printer\\arena_place\\field(arena level_cells + level_at)
                                                    if: level_kind = Printer\\field\\declaration || level_kind = Printer\\field\\record
                                                        found := 0
                                                level_at := level_at + 1U
                                            if: found != 0
                                                level_node := level_node\\parent
''')
for f in T: open(os.path.join(F,f),'w',encoding='utf-8',newline='').write(T[f].replace('\n','\r\n') if E[f] else T[f]); print(f,N[f])
