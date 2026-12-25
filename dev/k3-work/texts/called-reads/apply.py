# apply.py KERNELFOLDER: what a method reads through the methods it calls by a path, and a declared value that needs its own place. walk.lm2 and layout.lm2, by words; over 207 and own-initial
import sys,os
F=sys.argv[1]; T={}; N={}
def lay(f,o,w):
    if f not in T: T[f]=open(os.path.join(F,f),encoding='utf-8').read(); N[f]=0
    assert T[f].count(o)==1,(f,T[f].count(o),o[:100]); T[f]=T[f].replace(o,w); N[f]+=1
lay('layout.lm2','''            reads_depth :size_t
''','''            reads_depth :size_t
            # 1 where the question is whether a method surely reads the place: a local of the same spelling is no read then
            reads_sure :int
            # the group whose place is asked for; 0 where the look goes no farther than the methods of the group being written (an input with no value)
            reads_owner :@KernelLmx
''')
# the call of a method is found by its words, in the group or in a group inside it
lay('walk.lm2','''                    called :@KernelLmx Walk\\state_holder_name_to_ref_lmx\\level(state state\\group label)
                    if: called != 0 && called\\parent = state\\group && Walk\\state_holder_to_int\\holds_code(state called) != 0
''','''                    looked_from :@KernelLmx state\\reads_owner
                    if: looked_from != 0 && state\\reads_depth != 0U
                        looked_from := (cast: (@KernelLmx) state\\reads_ring[state\\reads_depth - 1U])
                    called :@KernelLmx 0
                    plain :int (cast: (int) (looked_from = 0))
                    if: plain != 0
                        called := Walk\\state_holder_name_to_ref_lmx\\level(state state\\group label)
                        if: called != 0 && (called\\parent != state\\group || Walk\\state_holder_to_int\\holds_code(state called) = 0)
                            called := 0
                    if: plain = 0 && path != 0
                        called := Walk\\state_node_ref_size_to_ref_lmx_path\\method(state looked_from cells length(held))
                    if: plain = 0 && path = 0
                        called := Walk\\state_node_ref_size_to_ref_lmx_path\\method(state looked_from slot 1U)
                    call_node :@KernelLmx held
                    if: path != 0 && length(held) != 0U && Printer\\arena_place\\field(arena cells + (length(held) - 1U)) = Printer\\field\\frame
                        call_node := (cast: (@KernelLmx) (cells + (length(held) - 1U))@)
                    if: called != 0 && (plain != 0 || Walk\\state_node_name_to_int_reads\\reaches(state called name call_node) != 0 && Walk\\state_node_name_to_int_reads\\given(state called name call_node) = 0)
''')
lay('walk.lm2','''        state_method_reads_to_int:
            state :@WalkState
''','''        # the method that the words of count cells name from node: the first word from node or a Structure around it, each next one in the one found; 0 where a word names nothing, or two Structures
        state_node_ref_size_to_ref_lmx_path:
            state :@WalkState
            node :@KernelLmx
            steps :@@
            count :size_t
            return: @KernelLmx
            method:
                kept_named :int state\\named
                # a module's name heads a statement of the code of the root, which hides it from a look for a name; a path names it all the same
                kept_r0 :int state\\r0
                state\\r0 := 0
                found :@KernelLmx 0
                each :size_t 0U
                while: each < count
                    word :@KernelLmx Names\\arena_slot\\lookup(state\\arena steps + each)
                    state\\named := 0
                    if: word != 0 && each = 0U
                        upper :@KernelLmx node
                        while: state\\named = 0 && upper != 0
                            found := Walk\\state_holder_name_to_ref_lmx\\level(state upper word)
                            upper := upper\\parent
                    if: word != 0 && each != 0U
                        found := Walk\\state_holder_name_to_ref_lmx\\level(state found word)
                    if: state\\named != 1 || found = 0
                        found := 0
                        break
                    each := each + 1U
                state\\named := kept_named
                state\\r0 := kept_r0
                return: found
        ---
        state_node_name_to_int_reads:
            state :@WalkState
            called :@KernelLmx
            name :@KernelLmx
            call_node :@KernelLmx
            return: int
            # 1 where the call itself gives the place to a method of the group that holds it, by its label or by its position: the method reads the actual then
            given:
                if: called\\parent != state\\reads_owner || length(call_node) = 0U
                    return: 0
                arena :@KernelArena state\\arena
                kept_name :@KernelLmx state\\want_name
                kept_cell :@@ state\\want_cell
                kept_at :size_t state\\want_at
                kept_on :int state\\want_on
                places :@PlaceList Walk\\state_places_ensure\\ensure(state state\\reads_owner)
                state\\want_name := kept_name
                state\\want_cell := kept_cell
                state\\want_at := kept_at
                state\\want_on := kept_on
                if: places = 0
                    return: 0
                position :size_t 0U
                while: position < places\\count && (places\\entries + position)\\name != name
                    position := position + 1U
                actuals :@@ (cast: (@@) call_node\\storage)
                next :size_t 0U
                at :size_t 0U
                while: at < length(call_node)
                    kind :int Printer\\arena_place\\field(arena actuals + at)
                    if: kind = Printer\\field\\mark || kind = Printer\\field\\string_mark || kind = Printer\\field\\comment || kind = Printer\\field\\skip
                        at := at + 1U
                        continue
                    label :@KernelLmx 0
                    if: kind = Printer\\field\\frame && Walk\\lmx_text_to_int\\among(Names\\arena_slot\\lookup(arena actuals + at) ":=") != 0
                        pair :@KernelLmx (cast: (@KernelLmx) (actuals + at)@)
                        if: length(pair) = 2U
                            label := Names\\arena_slot\\lookup(arena (cast: (@@) pair\\storage))
                    if: label != 0
                        if: label = name
                            return: 1
                    else:
                        if: next = position
                            return: 1
                        next := next + 1U
                    at := at + 1U
                return: 0
            # 1 where the place of the group reads_owner can be named by the method called: it stands inside the group, and no nearer place has the name
            reaches:
                above :@KernelLmx called\\parent
                while: above != 0 && above != state\\reads_owner
                    above := above\\parent
                if: above = 0
                    return: 0
                if: called\\parent != state\\reads_owner
                    kept_found :@KernelLmx state\\found
                    nearer :int Walk\\state_shadow_to_int\\between(state called\\parent state\\reads_owner name)
                    state\\found := kept_found
                    if: nearer != 0
                        return: 0
                # a local of the same spelling is no read where the question must be sure
                if: state\\reads_sure != 0 && Walk\\state_name_node_size_to_int\\declares(state name called called 0U) != 0
                    return: 0
                return: 1
        ---
        state_method_reads_to_int:
            state :@WalkState
''')
lay('walk.lm2','''                state\\reads_ring[0] := (cast: (@) node)
''','''                state\\reads_ring[0] := (cast: (@) node)
                state\\reads_owner := 0
                if: node = state\\method
                    state\\reads_owner := state\\group
''')
# the value of a later input is asked from the group
lay('walk.lm2','''                            later_value :@@ Walk\\state_default_to_ref\\value(state state\\want_cell)
''','''                            later_value :@@ Walk\\state_default_to_ref\\value(state state\\want_cell)
                            state\\reads_owner := holder
''')
# a declared value that surely needs its own place, or a place computed after it
lay('walk.lm2','''                    if: computed != 0 && ((wanted_bits >> index) & 1U) != 0U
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
                            state\\reads_depth := 0U
                            if: Walk\\state_to_int\\reads_place(state) != 0
                                return: 2
                            state\\reads_ring[0] := (cast: (@) holder)
                            state\\reads_owner := holder
                            state\\reads_depth := 1U
                            state\\reads_sure := 1
                            named_there :int 0
                            if: needy_value != 0 && needy_name != 0
                                named_there := Walk\\state_reads_to_int\\cell(state computed needy_name 0)
                            state\\reads_sure := 0
                            state\\reads_depth := 0U
                            if: named_there != 0
                                state\\wanted := needy_name
                                return: Walk\\state_rule_to_int\\refuse(state "the declared value of a place needs that place before it has a value")
                            needy := needy + 1U
''')
for f in T: open(os.path.join(F,f),'w',encoding='utf-8').write(T[f]); print(f,N[f])
