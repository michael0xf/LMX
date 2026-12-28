# apply.py KERNELFOLDER, for 231, after merge-held: a branch under `immutable:` that refers to what is not immutable is refused when the graph is taken (LMX_semantics 9.3.2: «Stored reference to an external
# object: require an already immutable target»). The translator asks it once a tree beside the sources of `import:`, the interpreter once a root
import sys
def ed(f,*prs):
    q=sys.argv[1]+'/'+f; s=open(q,encoding='utf-8').read()
    for a,c in prs:
        assert s.count(a)==1,(f,s.count(a),a[:130]); s=s.replace(a,c)
    open(q,'w',encoding='utf-8').write(s)
ed('graph_transfer.lm2',('''        arena_node_branch_to_int_retained:
''','''        arena_node_from_to_ref_lmx_immutable:
            arena :@KernelArena
            node :@KernelLmx
            from :size_t
            return: @KernelLmx
            # THE FIRST BRANCH under an `immutable:` of the tree of node, from its cell number from, that refers to what is not immutable; 0 where there is none. CODE is not entered: what it makes is asked when
            # it is made
            broken:
                if: node = 0
                    return: 0
                cells :@@ (cast: (@@) node\\storage)
                at :size_t from
                while: at < length(node)
                    slot :@@ cells + at
                    at := at + 1U
                    if: slot@ = 0 || Printer\\arena_place\\field(arena slot) != Printer\\field\\frame || Records\\value\\type_of((cast: (@byte) slot@)) != Types\\arena_to_ref_lmx\\structure(arena)
                        continue
                    child :@KernelLmx (cast: (@KernelLmx) slot@)
                    if: child\\parent != node || length(child) = 0U
                        continue
                    label :@KernelLmx Names\\arena_slot\\lookup(arena slot)
                    if: label != 0 && Printer\\arena_name\\composite(arena label) = 0 && Printer\\arena_name_word\\equals(arena label "immutable") != 0
                        if: GraphTransfer\\arena_node_branch_to_int_retained\\sound(arena child child) = 0
                            return: child
                        continue
                    if: UnitDeclarations\\arena_slot_to_int\\is_method(arena slot) != 0 && Builder\\arena_level_to_int\\holds_method(arena child) = 0
                        continue
                    within :@KernelLmx broken(arena child 0U)
                    if: within != 0
                        return: within
                return: 0
        ---
        arena_node_branch_to_int_retained:
'''))
ed('unit.lm2',('''                        if: outcome = 0 && length(state\\unwritten) != before_imports
                            outcome := 1
''','''                        if: outcome = 0 && length(state\\unwritten) != before_imports
                            outcome := 1
                        # and what stands under its `immutable:`; the kernel's own cells were asked when the kernel was built
                        own_from :size_t 0U
                        if: arena\\kernel_end != 0U && top\\parent = 0 && arena\\kernel_end <= length(top)
                            own_from := arena\\kernel_end
                        broken_branch :@KernelLmx 0
                        if: outcome = 0
                            broken_branch := GraphTransfer\\arena_node_from_to_ref_lmx_immutable\\broken(arena top own_from)
                        if: broken_branch != 0
                            outcome := 1
                            Unit\\arena_refused_word_node_to_int\\note(arena @(state\\refused) "a branch under `immutable:` refers to what is not immutable (LMX_semantics 9.3.2)" broken_branch)
'''))
ed('layout.lm2',('''            interpreted :int
''','''            interpreted :int
            # the root whose `immutable:` branches the interpreter asked last (kernel/interpreter.lm2 run)
            immutable_asked :@KernelLmx
'''))
ed('interpreter.lm2',('''                    if: flow = Interpreter\\flows\\next
                        flow := Interpreter\\state_group_method_from_count_to_int\\entered(state group method 0U taken present)
''','''                    # what stands under `immutable:` in the tree of this method is asked once a tree (LMX_semantics 9.3.2)
                    if: flow = Interpreter\\flows\\next && group != 0
                        asked_root :@KernelLmx group
                        while: asked_root\\parent != 0 && Names\\arena_address\\lookup(arena (cast: (@) asked_root)) != 0
                            asked_root := asked_root\\parent
                        if: arena\\immutable_asked != asked_root
                            asked_from :size_t 0U
                            if: arena\\kernel_end != 0U && asked_root\\parent = 0 && arena\\kernel_end <= length(asked_root)
                                asked_from := arena\\kernel_end
                            if: GraphTransfer\\arena_node_from_to_ref_lmx_immutable\\broken(arena asked_root asked_from) != 0
                                flow := Interpreter\\state_rule_to_int\\refuse(state "a branch under `immutable:` refers to what is not immutable (LMX_semantics 9.3.2)")
                            else:
                                arena\\immutable_asked := asked_root
                    if: flow = Interpreter\\flows\\next
                        flow := Interpreter\\state_group_method_from_count_to_int\\entered(state group method 0U taken present)
'''))
print('immutable-build lies')
