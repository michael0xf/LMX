# apply.py KERNELFOLDER: `context:` in the interpreter (LMX_semantics 17.3). layout.lm2 and interpreter.lm2; over 201 (72a6c2f31) with ../number
import sys,os
D=sys.argv[1]; k=0
def rd(n): return open(os.path.join(D,n),encoding='utf-8').read()
def lay(t,o,n,c=1):
    global k
    assert t.count(o)==c,(t.count(o),o[:140]); k+=1
    return t.replace(o,n)
t=rd('layout.lm2')
t=lay(t,'''            parent :@InterpreterFrame
            # at the number of a place: 0 it holds''','''            parent :@InterpreterFrame
            # the frame that made this activation, 0 for the first one of a run. No ordinary look-up of a name reads it: only `context:` does (LMX_semantics 17.3)
            caller :@InterpreterFrame
            # the caller's places that the names of this activation stand for: names declared with `context:` above its group (LMX_semantics 17.3.3)
            links :@InterpreterLink
            link_count :size_t, link_room :size_t
            # at the number of a place: 1 where its declaration stands under `context:`, so that a callee may write it
            opened :@byte
            # at the number of a place: 0 it holds''')
t=lay(t,'''        # a sign of the language: its word, its built-in syntactic uses''','''        # a name of an activation that stands for a place of a caller: the frame that owns the place, its number there, and whether it may be written
        InterpreterLink:
            name :@KernelLmx
            frame :@InterpreterFrame
            position :size_t
            writable :int
        # a sign of the language: its word, its built-in syntactic uses''')
t=lay(t,'''            slots :@@
            labels :@@
            count :size_t, room :size_t
''','''            slots :@@
            labels :@@
            # for each name the cell that declares it under a `context:` of the nearest level that declares it, else 0; and how many names have one
            opens :@@
            open_count :size_t
            count :size_t, room :size_t
''')
t=lay(t,'''            # that Thread itself: whether it still runs is asked between the statements
            began :@KernelLmx
''','''            # that Thread itself: whether it still runs is asked between the statements
            began :@KernelLmx
            # 1 where this run was begun by machine code that another run called: the caller of its first activation is not known to it
            within :int
            # how many links the frames of the run hold now
            linked :size_t
''')
open(os.path.join(D,'layout.lm2'),'w',encoding='utf-8').write(t)
t=rd('interpreter.lm2')
# the name search
t=lay(t,'''                    found :@@ Interpreter\\frame_name_to_ref_ref\\place(state\\arena at name)
                    if: found != 0
                        return: found
                    at := at\\parent
                return: 0
''','''                    found :@@ Interpreter\\frame_name_to_ref_ref\\place(state\\arena at name)
                    if: found != 0
                        return: found
                    link :@InterpreterLink Interpreter\\frame_name_to_ref_InterpreterLink\\bound(at name)
                    if: link != 0
                        return: (cast: (@@) link\\frame\\places\\storage) + link\\position
                    at := at\\parent
                return: 0
''')
t=lay(t,'''                                passed := passed + 1U
                            i := i + 1U
                        return: 0
                    at := at\\parent
''','''                                passed := passed + 1U
                            i := i + 1U
                        return: 0
                    link :@InterpreterLink Interpreter\\frame_name_to_ref_InterpreterLink\\bound(at name)
                    if: link != 0
                        if: index != 0U
                            return: 0
                        return: (cast: (@@) link\\frame\\places\\storage) + link\\position
                    at := at\\parent
''')
t=lay(t,'''                            earlier := earlier + 1U
                        return: Interpreter\\flows\\next
                    at := at\\parent
                return: Interpreter\\flows\\next
''','''                            earlier := earlier + 1U
                        return: Interpreter\\flows\\next
                    if: Interpreter\\frame_name_to_ref_InterpreterLink\\bound(at name) != 0
                        return: Interpreter\\flows\\next
                    at := at\\parent
                return: Interpreter\\flows\\next
            # a direct write to a place of a caller that is declared there without `context:` is refused (LMX_semantics 17.3.3)
            written_here:
                in_frame :@InterpreterFrame state\\frame
                while: state\\linked != 0U && in_frame != 0
                    if: Interpreter\\frame_name_to_ref_ref\\place(state\\arena in_frame name) != 0
                        return: Interpreter\\flows\\next
                    link :@InterpreterLink Interpreter\\frame_name_to_ref_InterpreterLink\\bound(in_frame name)
                    if: link != 0
                        if: link\\writable = 0
                            return: Interpreter\\state_rule_to_int\\refuse(state "the caller declares the place without context: and the callee writes it: a direct dynamic write is refused (LMX_semantics 17.3.3)")
                        return: Interpreter\\flows\\next
                    in_frame := in_frame\\parent
                return: Interpreter\\flows\\next
''')
t=lay(t,'''        # the place of a name among the frames that the activation sees: its own, then those of its lexical owners; never a caller's (:1169)
''','''        # THE CALLER'S CONTEXT (LMX_semantics 17.3). The place of a caller that a name of this frame stands for, 0 where it stands for none
        frame_name_to_ref_InterpreterLink:
            frame :@InterpreterFrame
            name :@KernelLmx
            return: @InterpreterLink
            bound:
                at :size_t 0U
                while: at < frame\\link_count
                    if: (frame\\links + at)\\name = name
                        return: frame\\links + at
                    at := at + 1U
                return: 0
        ---
        # the frame of a caller where the slot found stands, asked of the links of the frame from and of its owners; 0 where no link leads there
        frame_found_to_ref_InterpreterFrame:
            from :@InterpreterFrame
            found :@@
            return: @InterpreterFrame
            linked:
                at :@InterpreterFrame from
                while: at != 0
                    each :size_t 0U
                    while: each < at\\link_count
                        link :@InterpreterLink at\\links + each
                        if: (cast: (@@) link\\frame\\places\\storage) + link\\position = found
                            return: link\\frame
                        each := each + 1U
                    at := at\\parent
                return: 0
        ---
        # the nearest place of the name that the frame from sees, into link: its own, those of its lexical owners, and where these have none, what its caller sees. Whether it may be written does
        # not change which one is nearest. 1, or 0 where no frame has it
        state_frame_name_link_to_int:
            state :@InterpreterState
            from :@InterpreterFrame
            name :@KernelLmx
            link :@InterpreterLink
            return: int
            seen:
                calling :@InterpreterFrame from
                while: calling != 0
                    at :@InterpreterFrame calling
                    while: at != 0
                        found :@@ Interpreter\\frame_name_to_ref_ref\\place(state\\arena at name)
                        if: found != 0
                            slots :@@ (cast: (@@) at\\places\\storage)
                            position :size_t 0U
                            while: slots + position != found
                                position := position + 1U
                            link\\name := name
                            link\\frame := at
                            link\\position := position
                            link\\writable := (cast: (int) at\\opened[position])
                            return: 1
                        further :@InterpreterLink Interpreter\\frame_name_to_ref_InterpreterLink\\bound(at name)
                        if: further != 0
                            link\\name := name
                            link\\frame := further\\frame
                            link\\position := further\\position
                            link\\writable := further\\writable
                            return: 1
                        at := at\\parent
                    calling := calling\\caller
                return: 0
        ---
        # the places that the cells of a `context:` block have declared in the running frame: each may be written by a callee, and one left with no value takes that of the caller's place
        state_holder_to_int_context:
            state :@InterpreterState
            holder :@KernelLmx
            return: int
            supplied:
                arena :@KernelArena state\\arena
                frame :@InterpreterFrame state\\frame
                cells :@@ (cast: (@@) holder\\storage)
                slots :@@ (cast: (@@) frame\\places\\storage)
                position :size_t 0U
                while: position < frame\\used
                    declarer :@@ (cast: (@@) frame\\declarers[position])
                    if: declarer >= cells && declarer < cells + length(holder)
                        frame\\opened[position] := 1
                        flow :int Interpreter\\state_position_to_int\\from_caller(state position)
                        if: flow != Interpreter\\flows\\next
                            return: flow
                    position := position + 1U
                # `context: int: x y`: the names stand in the block of the TYPE
                at :size_t 0U
                while: at < length(holder)
                    if: Printer\\arena_place\\field(arena cells + at) = Printer\\field\\frame && Records\\value\\type_of((cast: (@byte) cells[at])) = Types\\arena_to_ref_lmx\\structure(arena)
                        inside :int Interpreter\\state_holder_to_int_context\\supplied(state (cast: (@KernelLmx) cells[at]))
                        if: inside != Interpreter\\flows\\next
                            return: inside
                        ---
                    at := at + 1U
                return: Interpreter\\flows\\next
        ---
        state_position_to_int:
            state :@InterpreterState
            position :size_t
            return: int
            # the place at position of the running frame, where it holds nothing: the value of the caller's place of its name
            from_caller:
                arena :@KernelArena state\\arena
                frame :@InterpreterFrame state\\frame
                slots :@@ (cast: (@@) frame\\places\\storage)
                record :@byte (cast: (@byte) slots[position])
                type :@KernelLmx Records\\value\\type_of(record)
                array :int (cast: (int) (Interpreter\\state_type_to_ref_lmx\\element(state type) != 0))
                if: array = 0 && frame\\unmade[position] != 3
                    return: Interpreter\\flows\\next
                if: array != 0
                    if: length((cast: (@KernelLmx) record)) != 0U
                        return: Interpreter\\flows\\next
                    ---
                name :@KernelLmx Names\\arena_slot\\lookup(arena slots + position)
                link :@InterpreterLink (cast: (@InterpreterLink) Memory\\count_size\\allocate(1U sizeof(InterpreterLink)))
                if: link = 0
                    return: Interpreter\\flows\\memory
                met :int Interpreter\\state_frame_name_link_to_int\\seen(state frame\\caller name link)
                owner :@InterpreterFrame link\\frame
                number :size_t link\\position
                Memory\\address\\free(link)
                if: met = 0
                    if: state\\within != 0
                        return: Interpreter\\state_rule_to_int\\refuse(state "the place of a caller beyond the machine code that began this run is not interpreted yet")
                    return: Interpreter\\flows\\next
                if: array != 0
                    return: Interpreter\\state_rule_to_int\\refuse(state "an Array filled from the place of the caller is not interpreted yet")
                # the caller's place holds nothing either
                if: owner\\unmade[number] = 3
                    return: Interpreter\\flows\\next
                source :@@ (cast: (@@) owner\\places\\storage) + number
                ready :int Interpreter\\state_from_found_to_int\\needed(state owner source)
                if: ready != Interpreter\\flows\\next
                    return: ready
                read :int Interpreter\\state_record_value_to_int\\loaded(state (cast: (@byte) source@) state\\answer)
                if: read != Interpreter\\flows\\next
                    return: read
                put :int Interpreter\\state_type_record_value_to_int\\stored(state type record state\\answer)
                if: put != Interpreter\\flows\\next
                    return: put
                frame\\unmade[position] := 0
                return: Interpreter\\flows\\next
        ---
        # the names of the method that a `context:` of an outer level declares: each stands for the caller's place, and where no caller has one, for the lexical source. Chosen once, at the entry: no
        # place of a caller changes while its callee runs («The selected binding remains stable within its scope», LMX_semantics 17.3.4)
        state_group_head_to_int:
            state :@InterpreterState
            group :@KernelLmx
            head :@InterpreterHead
            return: int
            opened:
                arena :@KernelArena state\\arena
                frame :@InterpreterFrame state\\frame
                at :size_t 0U
                while: at < head\\count
                    label :@KernelLmx (cast: (@KernelLmx) head\\labels[at])
                    declaring :@@ (cast: (@@) head\\opens[at])
                    if: declaring != 0 && Interpreter\\frame_name_to_ref_ref\\place(arena frame label) = 0
                        flow :int Interpreter\\state_group_label_declaring_to_int\\chosen(state group label declaring)
                        if: flow != Interpreter\\flows\\next
                            return: flow
                    at := at + 1U
                return: Interpreter\\flows\\next
        ---
        state_group_label_declaring_to_int:
            state :@InterpreterState
            group :@KernelLmx
            label :@KernelLmx
            # the cell that declares the name in the `context:` block of an outer level
            declaring :@@
            return: int
            chosen:
                arena :@KernelArena state\\arena
                frame :@InterpreterFrame state\\frame
                if: frame\\link_count = frame\\link_room
                    more :size_t 2U * frame\\link_room + 4U
                    wider :@InterpreterLink (cast: (@InterpreterLink) Memory\\count_size\\allocate(more sizeof(InterpreterLink)))
                    if: wider = 0
                        return: Interpreter\\flows\\memory
                    if: frame\\link_count != 0U
                        Memory\\destination_source_count\\copy(wider frame\\links frame\\link_count * sizeof(InterpreterLink))
                    Memory\\address\\free(frame\\links)
                    frame\\links := wider
                    frame\\link_room := more
                link :@InterpreterLink frame\\links + frame\\link_count
                if: Interpreter\\state_frame_name_link_to_int\\seen(state frame\\caller label link) != 0
                    aimed :@@ (cast: (@@) link\\frame\\places\\storage) + link\\position
                    if: link\\writable = 0 && Interpreter\\state_type_to_ref_lmx\\element(state Records\\value\\type_of((cast: (@byte) aimed@))) != 0
                        return: Interpreter\\state_rule_to_int\\refuse(state "an Array of the caller declared without context: is not interpreted yet")
                    frame\\link_count := frame\\link_count + 1U
                    state\\linked := state\\linked + 1U
                    return: Interpreter\\flows\\next
                if: state\\within != 0
                    return: Interpreter\\state_rule_to_int\\refuse(state "the place of a caller beyond the machine code that began this run is not interpreted yet")
                if: Interpreter\\state_name_to_ref_ref\\visible(state label) != 0 && Interpreter\\state_group_slot_label_to_int\\nearer(state group declaring label) = 0
                    return: Interpreter\\flows\\next
                field :int Printer\\arena_place\\field(arena declaring)
                if: field != Printer\\field\\record && field != Printer\\field\\declaration
                    return: Interpreter\\state_rule_to_int\\refuse(state "a name of a block under context: that no caller has is not interpreted yet")
                before :size_t frame\\used
                made :int Interpreter\\state_slot_to_int\\statement(state declaring)
                if: made = Interpreter\\flows\\next && frame\\used > before
                    frame\\opened[before] := 1
                return: made
        ---
        # the cell that declares the name in a `context:` block, itself or in the block of a TYPE under it; 0 where none does
        arena_holder_name_to_ref_ref:
            arena :@KernelArena
            holder :@KernelLmx
            name :@KernelLmx
            return: @@
            contexted:
                cells :@@ (cast: (@@) holder\\storage)
                at :size_t 0U
                while: at < length(holder)
                    field :int Printer\\arena_place\\field(arena cells + at)
                    if: (field = Printer\\field\\record || field = Printer\\field\\declaration || field = Printer\\field\\atom) && Names\\arena_slot\\lookup(arena cells + at) = name
                        return: cells + at
                    if: field = Printer\\field\\frame && Records\\value\\type_of((cast: (@byte) cells[at])) = Types\\arena_to_ref_lmx\\structure(arena)
                        deeper :@@ Interpreter\\arena_holder_name_to_ref_ref\\contexted(arena (cast: (@KernelLmx) cells[at]) name)
                        if: deeper != 0
                            return: deeper
                        ---
                    at := at + 1U
                return: 0
            # whether the cell at slot is a `context:` block
        ---
        arena_slot_to_int_context:
            arena :@KernelArena
            slot :@@
            return: int
            block:
                if: Printer\\arena_place\\field(arena slot) != Printer\\field\\frame
                    return: 0
                word :@KernelLmx Names\\arena_slot\\lookup(arena slot)
                return: (cast: (int) (word != 0 && Printer\\arena_name_word\\equals(arena word "context") != 0))
        ---
        # the place of a name among the frames that the activation sees: its own, then those of its lexical owners; never a caller's (:1169)
''')
t=t.replace('''                return: 0
            # whether the cell at slot is a `context:` block
        ---
        arena_slot_to_int_context:''','''                return: 0
        ---
        # whether the cell at slot is a `context:` block
        arena_slot_to_int_context:''')
# the mark of an empty place, through a link
t=lay(t,'''                owner :@InterpreterFrame from
                position :size_t 0U
                met :int 0
''','''                owner :@InterpreterFrame Interpreter\\frame_found_to_ref_InterpreterFrame\\linked(from found)
                if: owner = 0
                    owner := from
                position :size_t 0U
                met :int 0
''')
t=lay(t,'''                holds :@InterpreterFrame from
                while: holds != 0
''','''                holds :@InterpreterFrame Interpreter\\frame_found_to_ref_InterpreterFrame\\linked(from found)
                if: holds = 0
                    holds := from
                while: holds != 0
''')
# a frame
t=lay(t,'''                    levels :@int (cast: (@int) Memory\\count_size\\allocate(frame\\used * 2U, sizeof(int)))
                    if: wider = 0 || more = 0 || marks = 0 || levels = 0
''','''                    levels :@int (cast: (@int) Memory\\count_size\\allocate(frame\\used * 2U, sizeof(int)))
                    opened :@byte (cast: (@byte) Memory\\count_size\\allocate(frame\\used * 2U, 1U))
                    if: wider = 0 || more = 0 || marks = 0 || levels = 0 || opened = 0
                        Memory\\address\\free(opened)
''')
t=lay(t,'''                        levels[at] := frame\\level[at]
                        at := at + 1U
''','''                        levels[at] := frame\\level[at]
                        opened[at] := frame\\opened[at]
                        at := at + 1U
                    Memory\\address\\free(frame\\opened)
                    frame\\opened := opened
''')
t=lay(t,'''                frame\\unmade[frame\\used] := 0
''','''                frame\\unmade[frame\\used] := 0
                frame\\opened[frame\\used] := 0
''')
t=lay(t,'''                frame\\level := (cast: (@int) Memory\\count_size\\allocate(4U sizeof(int)))
''','''                frame\\level := (cast: (@int) Memory\\count_size\\allocate(4U sizeof(int)))
                frame\\opened := (cast: (@byte) Memory\\count_size\\allocate(4U 1U))
                frame\\links := 0
                frame\\link_count := 0U
                frame\\link_room := 0U
''')
t=lay(t,'''                caller :@InterpreterFrame state\\frame
                state\\frame := frame
''','''                caller :@InterpreterFrame state\\frame
                frame\\caller := caller
                state\\frame := frame
''')
t=lay(t,'''frame\\unmade != 0 && frame\\level != 0
''','''frame\\unmade != 0 && frame\\level != 0 && frame\\opened != 0
''')
t=lay(t,'''                Memory\\address\\free(frame\\level)
                Memory\\address\\free(frame)
''','''                Memory\\address\\free(frame\\level)
                Memory\\address\\free(frame\\opened)
                state\\linked := state\\linked - frame\\link_count
                Memory\\address\\free(frame\\links)
                Memory\\address\\free(frame)
''')
t=lay(t,'''                state\\began := began
''','''                state\\began := began
                state\\within := (cast: (int) (arena\\interpreted > 1))
                state\\linked := 0U
''')
# the inputs of a group
t=lay(t,'''Printer\\arena_name_word\\equals(state\\arena over_it "required") = 0
                    return: 0
                return: (cast: (@KernelLmx) slot@)
''','''Printer\\arena_name_word\\equals(state\\arena over_it "required") = 0 && Printer\\arena_name_word\\equals(state\\arena over_it "context") = 0
                    return: 0
                return: (cast: (@KernelLmx) slot@)
''')
t=t.replace("            # the block of `const:` or `required:`, whose cells","            # the block of `const:`, `required:` or `context:`, whose cells")
t=lay(t,'''filled(state group modified same from count present taken described_result)
                        if: inside != Interpreter\\flows\\next
                            return: inside
''','''filled(state group modified same from count present taken described_result)
                        if: inside = Interpreter\\flows\\next && Interpreter\\arena_slot_to_int_context\\block(arena cells + at) != 0
                            inside := Interpreter\\state_holder_to_int_context\\supplied(state modified)
                        if: inside != Interpreter\\flows\\next
                            return: inside
''')
# a statement
t=lay(t,'''                what :int Builder\\list_place_to_int\\cell(state\\list slot)
                # a head of two signs and more over a block''','''                # `context: x :int` in the code: the places are declared where the line stands, and one with no value is filled from the caller's place (LMX_semantics 17.3.2)
                if: Interpreter\\arena_slot_to_int_context\\block(arena slot) != 0
                    contextual :@KernelLmx (cast: (@KernelLmx) slot@)
                    declaring :@@ (cast: (@@) contextual\\storage)
                    each_of :size_t 0U
                    while: each_of < length(contextual)
                        its_field :int Printer\\arena_place\\field(arena declaring + each_of)
                        if: its_field != Printer\\field\\comment && its_field != Printer\\field\\skip && its_field != Printer\\field\\mark && its_field != Printer\\field\\string_mark
                            laid :int Interpreter\\state_slot_to_int\\statement(state declaring + each_of)
                            if: laid = Interpreter\\flows\\next
                                laid := Interpreter\\state_holder_to_int_context\\supplied(state contextual)
                            if: laid != Interpreter\\flows\\next
                                return: laid
                            ---
                        each_of := each_of + 1U
                    return: Interpreter\\flows\\next
                what :int Builder\\list_place_to_int\\cell(state\\list slot)
                # a head of two signs and more over a block''')
# a write
t=lay(t,'''                    state\\target := (cast: (@byte) found@)
                    state\\aimed_at := found
                    return: Interpreter\\flows\\next
''','''                    allowed :int Interpreter\\state_name_to_int\\written_here(state Names\\arena_slot\\lookup(arena slot))
                    if: allowed != Interpreter\\flows\\next
                        return: allowed
                    state\\target := (cast: (@byte) found@)
                    state\\aimed_at := found
                    return: Interpreter\\flows\\next
''')
# the list of the names
t=lay(t,'''                    Memory\\address\\free(head\\labels)
                    head\\slots := 0
''','''                    Memory\\address\\free(head\\labels)
                    Memory\\address\\free(head\\opens)
                    head\\opens := 0
                    head\\open_count := 0U
                    head\\slots := 0
''')
t=lay(t,'''                head\\count := 0U
                head\\binds := state\\arena\\binds
''','''                head\\count := 0U
                head\\open_count := 0U
                head\\binds := state\\arena\\binds
''')
t=lay(t,'''                            while: here != 0 && record = 0
                                held :@@ (cast: (@@) here\\storage)
                                seen :size_t 0U
                                while: seen < length(here) && record = 0
''','''                            open :@@ 0
                            while: here != 0 && record = 0 && open = 0
                                held :@@ (cast: (@@) here\\storage)
                                seen :size_t 0U
                                while: seen < length(here) && record = 0 && open = 0
                                    if: Interpreter\\arena_slot_to_int_context\\block(arena held + seen) != 0
                                        open := Interpreter\\arena_holder_name_to_ref_ref\\contexted(arena (cast: (@KernelLmx) held[seen]) label)
''')
t=lay(t,'''                                    labels :@@ (cast: (@@) Memory\\count_size\\allocate(more sizeof(@)))
                                    if: slots = 0 || labels = 0
''','''                                    labels :@@ (cast: (@@) Memory\\count_size\\allocate(more sizeof(@)))
                                    opens :@@ (cast: (@@) Memory\\count_size\\allocate(more sizeof(@)))
                                    if: slots = 0 || labels = 0 || opens = 0
                                        Memory\\address\\free(opens)
''')
t=lay(t,'''                                        Memory\\destination_source_count\\copy(labels head\\labels head\\count * sizeof(@))
''','''                                        Memory\\destination_source_count\\copy(labels head\\labels head\\count * sizeof(@))
                                        Memory\\destination_source_count\\copy(opens head\\opens head\\count * sizeof(@))
''')
t=lay(t,'''                                    head\\labels := labels
''','''                                    head\\labels := labels
                                    Memory\\address\\free(head\\opens)
                                    head\\opens := opens
''')
t=lay(t,'''                                head\\labels[head\\count] := (cast: (@) label)
''','''                                head\\labels[head\\count] := (cast: (@) label)
                                head\\opens[head\\count] := (cast: (@) open)
                                if: open != 0
                                    head\\open_count := head\\open_count + 1U
''')
t=lay(t,'''                    if: (kind = Printer\\field\\declaration || kind = Printer\\field\\record) && Names\\arena_slot\\lookup(arena cells + at) = name
                        return: 1
                    at := at + 1U
''','''                    if: (kind = Printer\\field\\declaration || kind = Printer\\field\\record) && Names\\arena_slot\\lookup(arena cells + at) = name
                        return: 1
                    if: Interpreter\\arena_slot_to_int_context\\block(arena cells + at) != 0
                        if: Interpreter\\arena_holder_name_to_ref_ref\\contexted(arena (cast: (@KernelLmx) cells[at]) name) != 0
                            return: 1
                        ---
                    at := at + 1U
''')
t=lay(t,'''                if: head = 0
                    return: Interpreter\\flows\\memory
                at :size_t 0U
                while: at < head\\count
''','''                if: head = 0
                    return: Interpreter\\flows\\memory
                if: head\\open_count != 0U
                    stands :int Interpreter\\state_group_head_to_int\\opened(state group head)
                    if: stands != Interpreter\\flows\\next
                        return: stands
                at :size_t 0U
                while: at < head\\count
''')
open(os.path.join(D,'interpreter.lm2'),'w',encoding='utf-8').write(t); print('laid',k)
