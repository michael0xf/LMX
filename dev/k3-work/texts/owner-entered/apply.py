# apply.py KERNELFOLDER: THE INTERPRETER: a free name whose owner is not active has ONE place for the whole call that enters the owner's text from outside; whatever is called below it, directly or not, has that
# place too (LMX_semantics 17.2, 17.3; fable_pc, 25 December). Each method made a place of its own from the graph: the caller's write was not seen. interpreter.lm2, by words
import sys,os
p=os.path.join(sys.argv[1],'interpreter.lm2'); t=open(p,encoding='utf-8',newline='').read(); crlf='\r\n' in t; t=t.replace('\r\n','\n')
def lay(o,w):
    global t
    assert t.count(o)==1,(t.count(o),o[:120]); t=t.replace(o,w)
# the growing of a list: one method for the two that add to it
a=t.index("                                if: head\\count = head\\room\n                                    more :size_t 2U * head\\room + 8U\n"); b=t.index("                                head\\count := head\\count + 1U\n",a)+len("                                head\\count := head\\count + 1U\n")
block=t[a:b]; t=t[:a]+'''                                if: Interpreter\\head_label_slot_open_kind_to_int\\listed(head label record open given_kind) != 0
                                    return: 1
'''+t[b:]
body=''.join(l[16:]+'\n' if l.strip() else '\n' for l in block.split('\n')[:-1]).replace('(cast: (@) record)','(cast: (@) slot)').replace('given_kind','kind')
lay('''        state_group_method_code_head_to_int:
            state :@InterpreterState
''','''        head_label_slot_open_kind_to_int:
            head :@InterpreterHead
            label :@KernelLmx
            slot :@@
            open :@@
            kind :int
            return: int
            # one name more in the list of a method: 0, or 1 where memory is short
            listed:
'''+body+'''                return: 0
        ---
        state_group_method_head_to_int:
            state :@InterpreterState
            group :@KernelLmx
            method :@KernelLmx
            head :@InterpreterHead
            return: int
            # the places of the levels above that the methods called below need, though this one does not name them: where it enters the owner's text from outside, they begin with it. By the walk's own
            # question (Walk state_owner_to_int needed), as the compiled program hands them. A name that the method has already is its own. 0, or 1 where memory is short
            below:
                arena :@KernelArena state\\arena
                walking :@WalkState Interpreter\\state_to_ref_WalkState\\asked(state)
                if: walking = 0
                    return: 1
                kept_flat :int walking\\flat
                walking\\flat := 1
                failed :int 0
                here :@KernelLmx group\\parent
                while: failed = 0 && here != 0 && here\\parent != 0
                    cells :@@ (cast: (@@) here\\storage)
                    at :size_t 0U
                    while: failed = 0 && at < length(here)
                        label :@KernelLmx Names\\arena_slot\\lookup(arena cells + at)
                        if: label != 0 && Printer\\arena_place\\field(arena cells + at) = Printer\\field\\record && Interpreter\\state_type_to_ref_lmx\\element(state Records\\value\\type_of((cast: (@byte) cells[at]))) = 0
                            known :int 0
                            each :size_t 0U
                            while: each < head\\count && known = 0
                                known := (cast: (int) ((cast: (@KernelLmx) head\\labels[each]) = label))
                                each := each + 1U
                            if: known = 0 && Walk\\state_owner_to_int\\needed(walking here group label) != 0
                                failed := Interpreter\\head_label_slot_open_kind_to_int\\listed(head label cells + at 0 0)
                        at := at + 1U
                    here := here\\parent
                walking\\flat := kept_flat
                return: failed
        ---
        state_slot_label_to_int:
            state :@InterpreterState
            slot :@@
            label :@KernelLmx
            return: int
            # the place that a caller of this Thread holds for the declaration at slot, bound to the name in this activation: 1 where one holds it, 0 where none does, -1 where memory is short
            shared:
                frame :@InterpreterFrame state\\frame
                at :@InterpreterFrame frame\\caller
                while: at != 0
                    holder :@InterpreterFrame 0
                    position :size_t 0U
                    found :@@ Interpreter\\frame_name_to_ref_ref\\place(state\\arena at label)
                    if: found != 0
                        position := (cast: (size_t) (found - (cast: (@@) at\\places\\storage)))
                        holder := at
                    else:
                        link :@InterpreterLink Interpreter\\frame_name_to_ref_InterpreterLink\\bound(at label)
                        if: link != 0
                            holder := link\\frame
                            position := link\\position
                    if: holder != 0 && holder\\declarers[position] = (cast: (@) slot)
                        if: frame\\link_count = frame\\link_room
                            more :size_t 2U * frame\\link_room + 4U
                            wider :@InterpreterLink (cast: (@InterpreterLink) Memory\\count_size\\allocate(more sizeof(InterpreterLink)))
                            if: wider = 0
                                return: -1
                            if: frame\\link_count != 0U
                                Memory\\destination_source_count\\copy(wider frame\\links frame\\link_count * sizeof(InterpreterLink))
                            Memory\\address\\free(frame\\links)
                            frame\\links := wider
                            frame\\link_room := more
                        made :@InterpreterLink frame\\links + frame\\link_count
                        made\\name := label
                        made\\frame := holder
                        made\\position := position
                        made\\writable := 1
                        frame\\link_count := frame\\link_count + 1U
                        state\\linked := state\\linked + 1U
                        return: 1
                    at := at\\caller
                return: 0
        ---
        state_group_method_code_head_to_int:
            state :@InterpreterState
''')
lay('''                    # a list that is not whole is taken by nobody
                    head\\cells := 0
                    return: 0
''','''                    # a list that is not whole is taken by nobody
                    head\\cells := 0
                    return: 0
                if: method\\parent != 0 && Interpreter\\state_group_method_head_to_int\\below(state group method head) != 0
                    head\\cells := 0
                    return: 0
''')
lay('''                        if: Interpreter\\state_type_to_ref_lmx\\element(state of) = 0
                            own :@byte Records\\arena_description_source\\write(arena of (cast: (@) held))
                            if: own = 0
                                return: Interpreter\\flows\\memory
                            made :int Interpreter\\state_slot_name_record_to_int\\declare(state slot label own)
''','''                        # a caller that holds the place of this declaration shares it; the first that enters makes it
                        shared :int 0
                        if: Interpreter\\state_type_to_ref_lmx\\element(state of) = 0
                            shared := Interpreter\\state_slot_label_to_int\\shared(state slot label)
                        if: shared < 0
                            return: Interpreter\\flows\\memory
                        if: shared = 0 && Interpreter\\state_type_to_ref_lmx\\element(state of) = 0
                            own :@byte Records\\arena_description_source\\write(arena of (cast: (@) held))
                            if: own = 0
                                return: Interpreter\\flows\\memory
                            made :int Interpreter\\state_slot_name_record_to_int\\declare(state slot label own)
''')
# a place that a frame holds for a declaration further up is not nearer than a record of the name that has come between meanwhile (machine code edits the graph: interpreter_kept)
lay('''                at :@InterpreterFrame state\\frame
                while: at != 0 && Interpreter\\frame_name_to_ref_ref\\place(state\\arena at label) = 0
                    at := at\\parent
                if: at = 0 || at = state\\frame
                    return: 0
''','''                at :@InterpreterFrame state\\frame
                held :@InterpreterFrame 0
                position :size_t 0U
                while: at != 0 && held = 0
                    placed :@@ Interpreter\\frame_name_to_ref_ref\\place(state\\arena at label)
                    if: placed != 0
                        held := at
                        position := (cast: (size_t) (placed - (cast: (@@) at\\places\\storage)))
                    else:
                        link :@InterpreterLink Interpreter\\frame_name_to_ref_InterpreterLink\\bound(at label)
                        if: link != 0
                            held := link\\frame
                            position := link\\position
                        else:
                            at := at\\parent
                if: at = 0 || at = state\\frame
                    return: 0
                declared :@@ (cast: (@@) held\\declarers[position])
                if: declared = slot
                    return: 0
                further :@KernelLmx held\\group\\parent
                while: further != 0
                    its_cells :@@ (cast: (@@) further\\storage)
                    if: declared >= its_cells && declared < its_cells + length(further)
                        return: 1
                    further := further\\parent
''')
open(p,'w',encoding='utf-8',newline='').write(t.replace('\n','\r\n') if crlf else t); print('interpreter.lm2 5')
