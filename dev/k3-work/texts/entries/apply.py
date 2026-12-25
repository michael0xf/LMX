# apply.py KERNELFOLDER: the row of a method names its entry, so that the interpreter can give machine code the address of a method that reads the graph. layout.lm2, native_thunks.lm2, interpreter.lm2, by words
import sys,os
F=sys.argv[1]; T={}; E={}; N={}
def lay(f,o,w,c=1):
    if f not in T:
        s=open(os.path.join(F,f),encoding='utf-8',newline='').read(); E[f]='\r\n' in s; T[f]=s.replace('\r\n','\n'); N[f]=0
    assert T[f].count(o)==c,(f,T[f].count(o),o[:120]); T[f]=T[f].replace(o,w); N[f]+=c
lay('layout.lm2','''            # 4, it declares failures (throws)
            takes :uint
''','''            # 4, it declares failures (throws)
            takes :uint
            # the C function that stands for the method's address where its own takes more than the signature: the entry (walk.lm2 state_entry_text_to_int); 0 where it has none
            address :@
''')
lay('native_thunks.lm2','path :@char 0\\n    takes :uint 0\\nstruct: lm_native_shape','path :@char 0\\n    takes :uint 0\\n    address :@ 0\\nstruct: lm_native_shape')
lay('native_thunks.lm2','lm_program_rows :[]lm_native_row [[0 0 0 0]]','lm_program_rows :[]lm_native_row [[0 0 0 0 0]]')
lay('native_thunks.lm2','''add(out "[0 0 0 0] ") != 0''','''add(out "[0 0 0 0 0] ") != 0''')
lay('native_thunks.lm2','''LowerOut\\text_number_to_int\\write(rows takes) != 0 || LowerOut\\text_char_to_int\\put(rows '\\n') != 0
                            return: 1
''','''LowerOut\\text_number_to_int\\write(rows takes) != 0 || LowerOut\\text_char_to_int\\put(rows ' ') != 0
                            return: 1
                        if: NativeThunks\\arena_module_group_method_text_to_int\\entered(arena module_name module group_name name rows) != 0 || LowerOut\\text_char_to_int\\put(rows '\\n') != 0
                            return: 1
''')
lay('native_thunks.lm2','''        arena_structure_to_size_t:
''','''        arena_module_group_method_text_to_int:
            arena :@KernelArena
            module_name :@KernelLmx
            module :@KernelLmx
            group_name :@KernelLmx
            method_name :@KernelLmx
            rows :@LowerText
            return: int
            # the C name of the method's entry, which stands in the group `<group>_lm_entry` of the same module under the method's name; `0` where there is none
            entered:
                tail :@char "_lm_entry"
                at :size_t 0U
                while: at < L1Graph\\slots\\count(module)
                    cell :@@ L1Graph\\slot_at\\address(module at)
                    at := at + 1U
                    title :@KernelLmx L1Graph\\cell_name\\lookup(arena cell)
                    body :@KernelLmx cell@
                    if: title = 0 || body = 0 || length(title) != length(group_name) + 9U
                        continue
                    if: Memory\\left_right_count\\compare((cast: (@char) title\\storage) (cast: (@char) group_name\\storage) length(group_name)) != 0
                        continue
                    if: Memory\\left_right_count\\compare((cast: (@char) title\\storage) + length(group_name) tail 9U) != 0
                        continue
                    inner :size_t 0U
                    while: inner < L1Graph\\slots\\count(body)
                        member :@@ L1Graph\\slot_at\\address(body inner)
                        inner := inner + 1U
                        if: L1Graph\\cell_name\\lookup(arena member) != method_name || L1EmitDecl\\code_child\\check(arena member) = 0
                            continue
                        path :@LowerText LowerOut\\to_ref_text\\new()
                        if: path = 0 || LowerOut\\text_lmx_to_int\\add(path module_name) != 0 || LowerOut\\text_char_to_int\\put(path '\\\\') != 0 || LowerOut\\text_lmx_to_int\\add(path title) != 0
                            return: 1
                        if: LowerOut\\text_char_to_int\\put(path '\\\\') != 0 || LowerOut\\text_lmx_to_int\\add(path method_name) != 0
                            return: 1
                        c_name :@char L1CName\\name(0, 0U, 0U, path\\bytes, path\\used)
                        LowerOut\\text_to_int\\release(path)
                        if: c_name = 0
                            return: 1
                        added :int LowerOut\\text_word_to_int\\add(rows c_name)
                        Memory\\address\\free(c_name)
                        return: added
                return: LowerOut\\text_char_to_int\\put(rows '0')
        ---
        arena_structure_to_size_t:
''')
lay('interpreter.lm2','''                row :@KernelNativeRow rows + number
                if: row\\takes != 0U
                    return: 0
                return: row\\entry
''','''                row :@KernelNativeRow rows + number
                # a method that reads the graph is given by its entry, which has the public signature and finds the graph itself
                if: row\\address != 0
                    return: row\\address
                if: row\\takes != 0U
                    return: 0
                return: row\\entry
''')
# a path that ends at a method is the address of the method, as the translator has it (walk.lm2 path, method_ref); at a block of one operation or number it is the block's value
lay('interpreter.lm2','''                        if: block_there != 0
                            return: Interpreter\\state_named_block_to_int\\valued(state block_there)
''','''                        if: block_there != 0 && Interpreter\\state_named_block_to_int\\acts(state block_there) != 0
                            method_walk :@WalkState Interpreter\\state_to_ref_WalkState\\asked(state)
                            if: method_walk = 0
                                return: Interpreter\\flows\\memory
                            acting :@KernelLmx Builder\\arena_type_count\\pointers(arena Walk\\state_owner_to_ref_lmx\\described(method_walk block_there) 1U 0)
                            if: acting = 0
                                return: Interpreter\\flows\\memory
                            method_at :@StaticValue state\\answer
                            method_at\\state := Static\\states\\known
                            method_at\\negative := 0
                            method_at\\floating := 0
                            method_at\\exponent := 0
                            method_at\\type := acting
                            method_at\\magnitude := (cast: (ulonglong) (cast: (uintptr_t) block_there))
                            return: Interpreter\\flows\\next
                        if: block_there != 0
                            return: Interpreter\\state_named_block_to_int\\valued(state block_there)
''')
lay('interpreter.lm2','''            # the value of the block, in state answer: computed at each occurrence, its names read from where the block stands
            valued:
''','''            # 1 where the Structure is a method: it holds a statement and no method below it, and is not one operation or number, which is a block (the translator tells them apart so too)
            acts:
                arena :@KernelArena state\\arena
                walking :@WalkState Interpreter\\state_to_ref_WalkState\\asked(state)
                if: walking = 0 || length(block) = 0U
                    return: 0
                cells :@@ (cast: (@@) block\\storage)
                if: length(block) = 1U
                    what :int Builder\\list_place_to_int\\cell(state\\list cells)
                    if: what = Builder\\cells\\value || Printer\\arena_place\\field(arena cells) = Printer\\field\\group
                        return: 0
                    if: what = Builder\\cells\\operation && Printer\\arena_name_word\\equals(arena Names\\arena_slot\\lookup(arena cells) "\\\\") = 0 && Printer\\arena_name_word\\equals(arena Names\\arena_slot\\lookup(arena cells) ":=") = 0
                        return: 0
                if: UnitDeclarations\\arena_slot_to_int\\is_method(arena (cast: (@@) @block)) = 0
                    return: 0
                return: (cast: (int) (Unit\\state_slot_to_int\\holds_method(walking (cast: (@@) @block)) = 0))
            # the value of the block, in state answer: computed at each occurrence, its names read from where the block stands
            valued:
''')
# AN ENTRY FOR ANY SIGNATURE: a method that reads the graph and whose address is taken where the signature is no general one
lay('layout.lm2','''            entries :@@
            entry_count :size_t
''','''            entries :@@
            entry_count :size_t
            # the methods whose address is taken by their own name: the unit gives an entry to those of them that read the graph, which is known once all are written
            by_address :@@
            by_address_count :size_t, by_address_room :size_t
''')
lay('layout.lm2','''            # the Structure sys.translate looks at while its parent is only lent to it, else 0 (kernel/translator.lm2)
''','''            # the root of the program whose machine code this is, set at its start (kernel/stub.lm2): compiled code reads the graph by the places of this root, so an entry
            # gives the running Thread's graph only where it is this one (kernel/calls.lm2 method_to_ref_lmx)
            program_graph :@KernelLmx
            # the Structure sys.translate looks at while its parent is only lent to it, else 0 (kernel/translator.lm2)
''')
lay('stub.lm2','''                NativeRows\\arena_root_from_to_to_int\\bound(arena root bound_already length(root) system_items)
''','''                NativeRows\\arena_root_from_to_to_int\\bound(arena root bound_already length(root) system_items)
                arena\\program_graph := root
''')
lay('calls.lm2','''        # THE ROW OF A NATIVE METHOD in the constant table of a unit, by its number; 0 where the table holds no such number
''','''        # THE GRAPH FOR AN ENTRY whose signature says nothing of it: C calls the method by its address, and the running Thread has the graph. Where none can be given the program
        # stops by words, exit 16, before the method begins. A foreign thread is refused by the rule (LMX_semantics 15.5.1: it reaches an actor by mail). A Thread made by
        # sys.thread has a graph of its own, which the machine code, compiled for the places of the program's root, does not read: not written yet
        method_to_ref_lmx:
            method :@char
            return: @KernelLmx
            running:
                thread :@KernelLmx Thread\\ref_lmx\\current()
                if: thread = 0
                    c.fprintf(c.stderr "the method %s is called by its address on a thread where no Thread of the program runs: a foreign thread reaches an actor by mail\\n" method)
                    c.exit(16)
                arena :@KernelArena Thread\\item_to_ref_KernelArena\\arena(thread)
                graph :@KernelLmx Thread\\item_to_ref_lmx\\graph(thread)
                if: arena = 0 || graph = 0 || arena\\program_graph != graph
                    c.fprintf(c.stderr "the method %s is called by its address in a Thread with a graph of its own: machine code that reads such a graph is not written yet\\n" method)
                    c.exit(16)
                return: graph
        ---
        # THE ROW OF A NATIVE METHOD in the constant table of a unit, by its number; 0 where the table holds no such number
''')
lay('walk.lm2','''                Memory\\address\\free(state\\entries)
''','''                Memory\\address\\free(state\\entries)
                Memory\\address\\free(state\\by_address)
''')
lay('walk.lm2','''            # whether the signature of the method's group is that of a general entry, Calls\\Body or Calls\\Host (their TYPEs, not their names): 1 or 0
''','''            # the address of the method is taken by its own name: 0, or 1 where memory is short (the table grows with the count)
            address:
                met :size_t 0U
                while: met < state\\by_address_count
                    if: (cast: (@byte) state\\by_address[met]) = (cast: (@byte) method)
                        return: 0
                    met := met + 1U
                if: state\\by_address_count >= state\\by_address_room
                    room :size_t state\\by_address_room * 2U + 16U
                    wide :@ Walk\\address_size_to_ref\\wider((cast: (@) state\\by_address) state\\by_address_count * sizeof(size_t) room * sizeof(size_t))
                    if: wide = 0
                        return: 1
                    state\\by_address := (cast: (@@) wide)
                    state\\by_address_room := room
                state\\by_address[state\\by_address_count] := (cast: (@) method)
                state\\by_address_count := state\\by_address_count + 1U
                return: 0
            # whether the signature of the method's group is that of a general entry, Calls\\Body or Calls\\Host (their TYPEs, not their names): 1 or 0
''')
lay('walk.lm2','''                        else:
                            named_ref := Walk\\state_slot_text_to_int\\named_path(state 0 text)
                        state\\callee := 0
                        return: named_ref
''','''                        else:
                            named_from :size_t text\\used
                            named_ref := Walk\\state_slot_text_to_int\\named_path(state 0 text)
                            # after the name and its mark a mark with the entry's name, and the length of the method's: where the method proves to read the graph, the unit puts the entry in
                            # its place (Unit state_text_head_to_int). A method that the running program's C holds has no such mark, and none is written
                            marked_at :size_t named_from
                            while: named_ref = 0 && marked_at < text\\used && text\\bytes[marked_at] != '\\001'
                                marked_at := marked_at + 1U
                            if: named_ref = 0 && marked_at + 1U < text\\used && text\\bytes[marked_at + 1U] >= '0' && text\\bytes[marked_at + 1U] <= '9'
                                if: Walk\\state_entry_to_int\\address(state state\\callee) != 0 || LowerOut\\text_char_to_int\\put(text '\\001') != 0 || LowerOut\\text_char_to_int\\put(text 'A') != 0
                                    return: 2
                                if: LowerOut\\text_number_to_int\\write(text marked_at - named_from) != 0 || LowerOut\\text_char_to_int\\put(text '\\002') != 0
                                    return: 2
                                if: Walk\\state_entry_text_to_int\\name(state state\\callee text) != 0 || LowerOut\\text_char_to_int\\put(text '\\001') != 0
                                    return: 2
                        state\\callee := 0
                        return: named_ref
''')
lay('walk.lm2','''                LowerOut\\text_to_int\\release(signature_text)
                if: lexical_line != 1000U
''','''                LowerOut\\text_to_int\\release(signature_text)
                # a signature that is no general one says nothing of the graph, though an input of it may be a Structure: the running Thread has it
                if: Walk\\state_entry_to_int\\shaped(state method) = 0
                    lexical_line := 1000U
                    state\\callee := Walk\\state_text_text_text_to_ref_lmx\\library(state "Calls" "method_to_ref_lmx" "running")
                    if: state\\callee = 0
                        return: Walk\\state_form_to_int\\note(state "entry_graph")
                    if: LowerOut\\text_word_to_int\\add(made "    lm0_graph :@KernelLmx ") != 0 || Walk\\state_slot_text_to_int\\named_path(state 0 made) != 0 || LowerOut\\text_word_to_int\\add(made "(\\"") != 0
                        return: 2
                    if: Walk\\state_node_text_to_int\\written(state method made) != 0 || LowerOut\\text_word_to_int\\add(made "\\")\\n") != 0
                        return: 2
                    state\\callee := 0
                if: lexical_line != 1000U
''')
lay('unit.lm2','''                while: done < state\\reach_count || entry_at < state\\entry_count || piece_at < state\\piece_count
''','''                while: 1 = 1
                    # all is written: the methods whose address is taken and which read the graph get their entries now, which may put more on the work list
                    if: done >= state\\reach_count && entry_at >= state\\entry_count && piece_at >= state\\piece_count
                        if: state\\by_address_count != 0U && Unit\\state_sinks_to_int\\addressed(state gnodes entry_kind groups gbound) != 0
                            return: 1
                        if: entry_at >= state\\entry_count
                            break
''')
lay('unit.lm2','''            return: int
            needs:
                count :size_t state\\reach_count + 1U
''','''            return: int
            # an entry for each method whose address is taken and which, by the closure over what is written, takes the pointer to the graph; 0, or 1 where memory is short
            addressed:
                # the records of the readers stay as they are: the closure is made on their copy
                held :@char state\\reads_graph
                held_room :size_t state\\reads_graph_room
                copied :@char (cast: (@char) Memory\\count_size\\allocate(held_room + 1U 1U))
                if: copied = 0
                    return: 1
                if: held_room != 0U
                    Memory\\destination_source_count\\copy(copied held held_room)
                state\\reads_graph := copied
                failed :int needs()
                each :size_t 0U
                while: failed = 0 && each < state\\by_address_count
                    method :@KernelLmx (cast: (@KernelLmx) state\\by_address[each])
                    each := each + 1U
                    at :size_t 1U
                    while: at < state\\reads_graph_room && (cast: (@byte) state\\reach[at - 1U]) != (cast: (@byte) method)
                        at := at + 1U
                    if: at < state\\reads_graph_room && state\\reads_graph[at] != 0
                        failed := Walk\\state_entry_to_int\\keep(state method)
                Memory\\address\\free(state\\reads_graph)
                state\\reads_graph := held
                state\\reads_graph_room := held_room
                return: failed
            needs:
                count :size_t state\\reach_count + 1U
''')
lay('unit.lm2','''                    # the hole of a call of a method taken as written, which takes the pointer
''','''                    # the mark of an address whose method reads no graph: its own name stands, the mark goes
                    if: after < text\\used && text\\bytes[after] = 'A'
                        while: after < text\\used && text\\bytes[after] != '\\001'
                            after := after + 1U
                        at := after + 1U
                        copied := at
                        continue
                    # the hole of a call of a method taken as written, which takes the pointer
''')
lay('unit.lm2','''                    if: state\\reads_graph[number] != 0
                        if: after >= text\\used || text\\bytes[after] != '('
''','''                    # an address: the entry's name is put in the place of the method's, which is written already
                    if: state\\reads_graph[number] != 0 && after + 1U < text\\used && text\\bytes[after] = '\\001' && text\\bytes[after + 1U] = 'A'
                        after := after + 2U
                        name_length :size_t 0U
                        while: after < text\\used && text\\bytes[after] >= '0' && text\\bytes[after] <= '9'
                            name_length := name_length * 10U + (cast: (size_t) (text\\bytes[after] - '0'))
                            after := after + 1U
                        entry_from :size_t after + 1U
                        entry_end :size_t entry_from
                        while: entry_end < text\\used && text\\bytes[entry_end] != '\\001'
                            entry_end := entry_end + 1U
                        if: name_length > made\\used || entry_end >= text\\used
                            return: 1
                        made\\used := made\\used - name_length
                        if: LowerOut\\text_bytes_count_to_int\\add(made text\\bytes + entry_from entry_end - entry_from) != 0
                            return: 1
                        at := entry_end + 1U
                        copied := at
                        continue
                    if: state\\reads_graph[number] != 0
                        if: after >= text\\used || text\\bytes[after] != '('
''')
for f in T: open(os.path.join(F,f),'w',encoding='utf-8',newline='').write(T[f].replace('\n','\r\n') if E[f] else T[f]); print(f,N[f])
