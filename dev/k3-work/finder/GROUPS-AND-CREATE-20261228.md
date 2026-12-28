# GROUPS-AND-CREATE-20261228 (finder, для sonnet; дерево main lmx-dev/kernel-3/kernel; только чтение)

## А. Вызовы Graph\arena_parent_count\create (всего 99 строк в *.lm2)

### admission.lm2:504
                axes :@KernelLmx Graph\arena_parent_count\create(arena 0 1U)
                if: axes = 0
                    return: 0
                extents :@@ (cast: (@@) axes\storage)
                extents[0] := Records\arena_description_source\write(arena, Types\arena_to_ref_lmx\size(arena), @count)
                if: extents[0] = 0
                    return: 0
                type :@KernelLmx Types\arena_element_axes\intern(arena element axes)
                if: type = 0

### arrays.lm2:92
                pair :@KernelLmx Graph\arena_parent_count\create(arena 0 2U)
                if: pair = 0
                    return: 0
                cells :@@ (cast: (@@) pair\storage)
                number :int known
                size :size_t extent
                cells[0] := Records\arena_description_source\write(arena Types\arena_to_ref_lmx\integer(arena) @number)
                cells[1] := Records\arena_description_source\write(arena Types\arena_to_ref_lmx\size(arena) @size)
                if: cells[0] = 0 || cells[1] = 0

### arrays.lm2:535
                    axes :@KernelLmx Graph\arena_parent_count\create(arena 0 rank)
                    if: axes = 0
                        Platform\no_local_memory\end()
                    cells :@@ (cast: (@@) axes\storage)
                    at :size_t 0U
                    while: at < rank
                        extent :size_t first
                        if: at != 0U
                            extent := second

### arrays.lm2:563
                return: Graph\arena_parent_count\create(arena 0 rank)
        ---
        local_cell:
            spelled :@char
            levels :size_t
            return: @byte
            # a cell for a returned local: a record of the system TYPE `spelled` behind `levels` pointers, in the arena of this Thread
            new:
                arena :@KernelArena Thread\item_to_ref_KernelArena\arena(Thread\ref_lmx\current())

### arrays.lm2:753
                    one :@KernelLmx Graph\arena_parent_count\create(arena 0 1U)
                    if: one = 0
                        Platform\text\abort("lmx: merge: there is no memory for its sources\n")
                    cells :@@ (cast: (@@) one\storage)
                    cells[0] := (cast: (@) source)
                    return: Arrays\merged_list_to_ref_lmx\made(one)
                made :@KernelLmx GraphTransfer\source_destination_graph_eternal_roots\copy(arena arena source 0)
                if: made = 0
                    Platform\text\abort("lmx: merge: the copy could not be made\n")

### arrays.lm2:772
                    list := Graph\arena_parent_count\create(arena 0 count)
                if: list = 0
                    Platform\text\abort("lmx: merge: there is no memory for its sources\n")
                return: list
        ---
        merge_sources_at_to_ref_lmx:
            list :@KernelLmx
            at :size_t
            source :@KernelLmx

### arrays.lm2:944
                made :@KernelLmx Graph\arena_parent_count\create(arena 0 3U)
                if: made = 0
                    Platform\no_local_memory\end()
                cells :@@ (cast: (@@) made\storage)
                above :@KernelLmx Builder\arena_type_count\pointers(arena Types\arena_to_ref_lmx\lmx_pointer(arena) 1U 0)
                counted :@KernelLmx Builder\arena_type_count\pointers(arena Types\arena_to_ref_lmx\size(arena) 1U 0)
                stored :@KernelLmx Builder\arena_type_count\pointers(arena Types\arena_to_ref_lmx\pointer(arena) 1U 0)
                if: above = 0 || counted = 0 || stored = 0
                    Platform\no_local_memory\end()

### builder.lm2:430
                    written_in :@KernelLmx Graph\arena_parent_count\create(arena 0 1U)
                    field_name :@KernelLmx Names\arena_bytes_count\intern(arena "field" 5U)
                    if: written_in = 0 || field_name = 0
                        return: 1
                    written_cells :@@ (cast: (@@) written_in\storage)
                    written_cells[0] := (cast: (@) Records\arena_description_source\write(arena Types\arena_to_ref_lmx\pointer(arena) (cast: (@) @method_at)))
                    if: written_cells[0] = 0 || Names\arena_slot_record\rename(arena written_cells field_name) != 0 || Tables\arena_key_value\native(arena (cast: (@) meth
                        return: 1
                    if: declared = 0

### builder.lm2:2396
                copy :@KernelLmx Graph\arena_parent_count\create(arena 0 length(body))
                value :@byte Records\arena_description\fresh(arena Types\arena_to_ref_lmx\name(arena))
                if: copy = 0 || value = 0 || Names\arena_address_record\bind(arena value word) != 0
                    return: 0
                made_cells :@@ (cast: (@@) copy\storage)
                Memory\destination_source_count\copy(made_cells cells length(body) * sizeof(@))
                made_cells[1] := value
                return: copy
        ---

### builder.lm2:2520
                axes :@KernelLmx Graph\arena_parent_count\create(arena 0 count)
                if: axes = 0
                    return: 0
                extents :@@ (cast: (@@) axes\storage)
                i :size_t 0U
                while: i < count
                    extents[i] := Builder\arena_square\extent(arena, (cast: (@KernelLmx) squares[i]))
                    if: extents[i] = 0
                        if: marker = 0

### builder.lm2:2544
                axes :@KernelLmx Graph\arena_parent_count\create(arena 0 count)
                if: axes = 0
                    return: 0
                extents :@@ (cast: (@@) axes\storage)
                i :size_t 0U
                while: i < count
                    extents[i] := Records\arena_description\fresh(arena Types\arena_to_ref_lmx\absent_size(arena))
                    i := i + 1U
                return: Types\arena_family_bytes_alignment_target_shape_requirements_template_rank\intern(arena Types\arena_to_ref_lmx\characters(arena) sizeof(KernelLmx)

### builder.lm2:3050
                rest :@KernelLmx Graph\arena_parent_count\create(arena 0 length(name) - skipped)
                if: rest = 0
                    return: 0
                kept :@@ (cast: (@@) rest\storage)
                at :size_t 0U
                if: skipped = 0U
                    word :@byte Records\arena_description\fresh(arena Types\arena_to_ref_lmx\name(arena))
                    if: word = 0 || Names\arena_address_record\bind(arena word Names\arena_bytes_count\intern(arena, (cast: (@char) first\storage) + 1U, length(first) - 1
                        return: 0

### builder.lm2:3150
                one :@KernelLmx Graph\arena_parent_count\create(arena 0 1U)
                if: one = 0
                    return: 0
                held :@@ (cast: (@@) one\storage)
                held[0] := cells[1]
                return: one
        ---
        arena_structure_index_declared_to_ref_lmx:
            arena :@KernelArena

### builder.lm2:3206
                    made :@KernelLmx Graph\arena_parent_count\create(arena structure length(frame) + 2U)
                    mark :@byte Records\arena_description\fresh(arena Types\arena_to_ref_lmx\name(arena))
                    if: made = 0 || mark = 0 || Names\arena_address_record\bind(arena mark Names\arena_bytes_count\intern(arena ":" 1U)) != 0 || Names\arena_address_recor
                        status@ := 1
                        return: 3
                    fields :@@ (cast: (@@) made\storage)
                    fields[0] := mark
                    # the TYPE: a word as its atom, a TYPE of one Structure (a path) as that Structure, a composite as the value named by itself
                    if: Records\value\type_of((cast: (@byte) head)) != Types\arena_to_ref_lmx\structure(arena)

### control.lm2:79
                made :@KernelLmx Graph\arena_parent_count\create(arena 0 count + 2U)
                if: made = 0
                    return: 0
                cells :@@ (cast: (@@) made\storage)
                from :@@ (cast: (@@) inputs\storage)
                at :size_t 0U
                while: at < count
                    cells[at] := from[at]
                    spelled :@KernelLmx Names\arena_slot\lookup(arena from + at)

### deliver.lm2:74
                graph :@KernelLmx Graph\arena_parent_count\create(arena 0 envelope_fields\count)
                if: graph = 0
                    return: 0
                address_type :@KernelLmx Types\arena_to_ref_lmx\thread_pointer(arena)
                address :@byte Records\arena_description_source\write(arena address_type @destination)
                if: address = 0
                    return: 0
                slots :@@ (cast: (@@) graph\storage)
                slots[envelope_fields\address] := address

### deliver.lm2:231
                graph :@KernelLmx Graph\arena_parent_count\create(arena 0 0U)
                if: graph = 0
                    return: 0
                item :@KernelLmx Thread\arena_graph_limit\create(arena graph limit)
                if: item = 0
                    return: 0
                if: Calls\arena_graph_body\put(arena graph @(arena_lexical_result\run)) != 0
                    ThreadMail\arena_item\close(arena item)
                    return: 0

### door.lm2:542
                made :@KernelLmx Graph\arena_parent_count\create(arena 0 1U)
                if: made = 0
                    return: 0
                block :@KernelLmx Graph\arena_parent_count\create(arena made count)
                if: block = 0
                    return: 0
                top :@@ (cast: (@@) made\storage)
                top[0] := (cast: (@) block)
                # the document whose name is not known, for the reader refused it, is answered under this one

### door.lm2:545
                block :@KernelLmx Graph\arena_parent_count\create(arena made count)
                if: block = 0
                    return: 0
                top :@@ (cast: (@@) made\storage)
                top[0] := (cast: (@) block)
                # the document whose name is not known, for the reader refused it, is answered under this one
                spelled :@char "document"
                spelled_count :size_t 8U
                if: name != 0

### door.lm2:567
                        named :@KernelLmx Graph\arena_parent_count\create(arena block 1U)
                        if: named = 0
                            return: 0
                        ((cast: (@@) named\storage))[0] := (cast: (@) record)
                        slots[at] := (cast: (@) named)
                    # a Structure of the program keeps the name it has
                    if: Names\arena_address\lookup(arena (cast: (@) record)) = 0 && Names\arena_slot_bytes_count\bind(arena slots + at, "value", 5U) != 0
                        return: 0
                    at := at + 1U

### exchange.lm2:219
                made :@KernelLmx Graph\arena_parent_count\create(arena 0 Exchange\fields\count)
                if: made = 0
                    return: 0
                slots :@@ (cast: (@@) made\storage)
                slots[Exchange\fields\kind] := Records\arena_description_source\write(arena, Types\arena_to_ref_lmx\integer(arena), @kind)
                slots[Exchange\fields\wait] := Records\arena_description_source\write(arena, Literal\arena_spelled\system(arena "ulonglong"), @wait)
                slots[Exchange\fields\path] := path
                slots[Exchange\fields\inputs] := inputs
                slots[Exchange\fields\value] := value

### exchange.lm2:248
                    ask\path := Graph\arena_parent_count\create(ask\donor 0 names)
                    ask\inputs := Graph\arena_parent_count\create(ask\donor 0 actuals)
                if: to = 0 || ask\path = 0 || ask\inputs = 0
                    ask\failed := 1
                return: ask
        ---
        # the method of an answer that stands in no tree of the Thread (a translated Structure): the ask keeps its address, and the collector takes it for a root while th
        ask_node:
            ask :@ExchangeAsk

### exchange.lm2:249
                    ask\inputs := Graph\arena_parent_count\create(ask\donor 0 actuals)
                if: to = 0 || ask\path = 0 || ask\inputs = 0
                    ask\failed := 1
                return: ask
        ---
        # the method of an answer that stands in no tree of the Thread (a translated Structure): the ask keeps its address, and the collector takes it for a root while th
        ask_node:
            ask :@ExchangeAsk
            node :@KernelLmx

### exchange.lm2:512
                made :@KernelLmx Graph\arena_parent_count\create(donor 0 count)
                if: made = 0
                    return: 0
                put :size_t 0U
                at := 0U
                while: at < length(container)
                    name :@KernelLmx Names\arena_slot\lookup(arena cells + at)
                    if: Printer\arena_place\field(arena cells + at) = Printer\field\frame && name != 0
                        ((cast: (@@) made\storage))[put] := (cast: (@) Names\arena_bytes_count\intern(donor (cast: (@char) name\storage) length(name)))

### exchange.lm2:619
                    whole :@KernelLmx Graph\arena_parent_count\create(each\donor 0 length(copied) + 1U)
                    if: whole = 0
                        return: 1
                    if: length(copied) != 0U
                        Memory\destination_source_count\copy((cast: (@@) whole\storage) + 1U copied\storage length(copied) * sizeof(@))
                    each\inputs := whole
                    each := (cast: (@ExchangeAsk) each\next)
                return: 0
        ---

### exchange.lm2:1181
                    pair :@KernelLmx Graph\arena_parent_count\create(donor 0 2U)
                    given :@KernelLmx Exchange\arena_donor_values_to_ref_lmx\thrown(arena donor thrown)
                    if: given = 0
                        Ownership\arena\release(donor)
                        if: Exchange\arena_from_to_wait_words\refused(arena me asker wait "the method threw a value that no letter carries") != 0
                            return: Exchange\served\memory
                        return: Exchange\served\done
                    if: pair != 0
                        ((cast: (@@) pair\storage))[0] := (cast: (@) Names\arena_bytes_count\intern(donor name count))

### exchange.lm2:1276
                made :@KernelLmx Graph\arena_parent_count\create(donor 0 count)
                state :@InterpreterState (cast: (@InterpreterState) Memory\count_size\allocate(1U sizeof(InterpreterState)))
                value :@StaticValue (cast: (@StaticValue) Memory\count_size\allocate(1U sizeof(StaticValue)))
                if: state = 0 || value = 0
                    made := 0
                if: made != 0 && count != 0U
                    state\arena := donor
                    from :@@ (cast: (@@) values\storage)
                    into :@@ (cast: (@@) made\storage)

### exchange.lm2:1598
                    whole :@KernelLmx Graph\arena_parent_count\create(arena 0 plain + named)
                    if: whole != 0
                        slots :@@ (cast: (@@) whole\storage)
                        if: plain != 0U
                            Memory\destination_source_count\copy(slots ask\inputs\storage plain * sizeof(@))
                            slots[0] := (cast: (@) came)
                        put :size_t plain
                        if: Exchange\arena_handler_word_to_int\declares(arena ask\handler "time") != 0
                            slots[put] := (cast: (@) Records\arena_description_source\write(arena, Types\arena_to_ref_lmx\integer(arena), @passed))

### exchange.lm2:1647
                    inputs := Graph\arena_parent_count\create(arena 0 others)
                    if: inputs = 0
                        return: Exchange\served\memory
                    if: length(inputs) != 0U
                        Memory\destination_source_count\copy(inputs\storage slots + 1U length(inputs) * sizeof(@))
                Memory\destination_value_count\fill(value 0 sizeof(StaticValue))
                words :@char 0
                outcome :int Exchange\arena_method_inputs_value_words_thrown\called(arena Exchange\arena_ask_to_ref_lmx\method(arena ask) inputs value 0 (cast: (int) (ask
                if: outcome = Exchange\served\thrown

### exchange.lm2:1670
                both :@KernelLmx Graph\arena_parent_count\create(ask\donor 0 2U)
                if: both = 0
                    return: 1
                ((cast: (@@) both\storage))[0] := (cast: (@) ask\path)
                ((cast: (@@) both\storage))[1] := (cast: (@) ask\inputs)
                given :@ (cast: (@) both)
                if: Ownership\destination_source_handed_count_to_int\attach(arena ask\donor @given 1U) != 0
                    return: 1
                Ownership\arena\release(ask\donor)

### executor.lm2:76
                    parent_graph := Graph\arena_parent_count\create(parent_arena 0 0U)
                    parent := Thread\arena_graph_limit\create(parent_arena parent_graph turn_limit)
                if: parent = 0
                    parent_arena_arena\allocation(parent_arena arena)
                    return: 0
                if: Thread\item_to_int\enter(parent) != 0
                    parent_arena_arena\allocation(parent_arena arena)
                    return: 0
                thread :@KernelLmx Child\parent_source_arena_child_arena_result_graph_eternal_roots_limit\reserve(parent parent_arena arena 0 parent_graph 0 turn_limit)

### graph_tool.lm2:555
                    made := Graph\arena_parent_count\create(arena 0 count)
                if: made != 0
                    slots :@@ (cast: (@@) made\storage)
                    j :size_t 0U
                    while: j < count
                        slots[j] := kept[j]
                        j := j + 1U
                Memory\address\free(kept)
                return: made

### graph_transfer.lm2:1197
                scratch_root := Graph\arena_parent_count\create(scratch 0 0U)
                owner :@KernelLmx
                owner := Message\arena_graph\plain(scratch scratch_root)
                checkpoint :@KernelLmx
                checkpoint := Checkpoint\scratch_arena\mark(scratch destination)
                context :@KernelLmx
                context := scratch_source_destination_eternal_roots\create(scratch source destination 0)
                result :@KernelLmx
                result := 0

### graph_transfer.lm2:1234
                scratch_root := Graph\arena_parent_count\create(scratch 0 0U)
                owner :@KernelLmx
                owner := Message\arena_graph\plain(scratch scratch_root)
                checkpoint :@KernelLmx
                checkpoint := Checkpoint\scratch_arena\mark(scratch destination)
                context :@KernelLmx
                context := scratch_source_destination_eternal_roots\create(scratch source destination eternal_roots)
                result :@KernelLmx
                result := 0

### graph_transfer.lm2:1260
                scratch_root := Graph\arena_parent_count\create(scratch 0 0U)
                owner :@KernelLmx
                owner := Message\arena_graph\plain(scratch scratch_root)
                checkpoint :@KernelLmx
                checkpoint := Checkpoint\scratch_arena\mark(scratch destination)
                context :@KernelLmx
                context := scratch_source_destination_eternal_roots\create(scratch source destination eternal_roots)
                result :@KernelLmx
                result := 0

### interpreter.lm2:750
                    seen_frame\places := Graph\arena_parent_count\create(arena 0 0U)
                    reading :@InterpreterFrame state\frame
                    state\frame := seen_frame
                    flow := Interpreter\flows\memory
                    if: seen_frame\places != 0
                        flow := Interpreter\state_slot_to_int\computed(state parts + 2U)
                    state\frame := reading
                    Memory\address\free(seen_frame)
                if: flow != Interpreter\flows\next

### interpreter.lm2:1994
                seen\places := Graph\arena_parent_count\create(arena 0 0U)
                reading :@InterpreterFrame state\frame
                state\frame := seen
                flow :int Interpreter\flows\memory
                if: seen\places != 0
                    flow := Interpreter\state_slot_to_int\computed(state parts + 2U)
                state\frame := reading
                Memory\address\free(seen)
                if: flow != Interpreter\flows\next

### interpreter.lm2:2261
                    wider :@KernelLmx Graph\arena_parent_count\create(arena 0 frame\used * 2U)
                    more :@@ (cast: (@@) Memory\count_size\allocate(frame\used * 2U, sizeof(@)))
                    marks :@byte (cast: (@byte) Memory\count_size\allocate(frame\used * 2U, 1U))
                    levels :@int (cast: (@int) Memory\count_size\allocate(frame\used * 2U, sizeof(int)))
                    opened :@byte (cast: (@byte) Memory\count_size\allocate(frame\used * 2U, 1U))
                    if: wider = 0 || more = 0 || marks = 0 || levels = 0 || opened = 0
                        Memory\address\free(opened)
                        Memory\address\free(more)
                        Memory\address\free(marks)

### interpreter.lm2:3457
                made :@KernelLmx Graph\arena_parent_count\create(arena 0 state\payload_count)
                if: made = 0
                    return: 0
                cells :@@ (cast: (@@) made\storage)
                at :size_t 0U
                while: at < state\payload_count
                    value :@StaticValue state\payload + at
                    # a number as written has no TYPE until a place gives it one, and a throw has no place: it leaves by the author's table of bare numbers (kernel/number
                    # a fraction as its exact decimal, an integer as the first TYPE that holds it (opus, 24 December)

### interpreter.lm2:4043
                    of_axes :@KernelLmx Graph\arena_parent_count\create(arena 0 ranked)
                    if: of_axes = 0
                        return: Interpreter\flows\memory
                    into :@@ (cast: (@@) of_axes\storage)
                    one_at :size_t 0U
                    seen_at :size_t 0U
                    while: seen_at < ranked
                        size_here :size_t 0U
                        if: from_array != 0

### interpreter.lm2:4103
                extents :@KernelLmx Graph\arena_parent_count\create(arena 0 squares)
                if: extents = 0
                    return: Interpreter\flows\memory
                cells :@@ (cast: (@@) extents\storage)
                axis := 0U
                at := 0U
                while: at < length(head)
                    if: Builder\arena_slot_to_size_t\type_square(arena parts + at) != 0U
                        written :@KernelLmx (cast: (@KernelLmx) parts[at])

### interpreter.lm2:4324
                    material_of := Graph\arena_parent_count\create(arena 0 0U)
                    if: material_of = 0
                        return: Interpreter\flows\memory
                state\material := material_of
                return: Interpreter\state_callee_actuals_labels_to_int\handed(state method material_of 0)
        ---
        # THE BRACKET SLICE `a[start:stop:step]` (TERNARY_AND_SLICES sections 3 and 8; WALK-NOTES-20261222.md, sections 66 and 71)
        state_slot_to_int_slice:
            state :@InterpreterState

### interpreter.lm2:8932
                frame\places := Graph\arena_parent_count\create(arena 0 4U)
                frame\declarers := (cast: (@@) Memory\count_size\allocate(4U sizeof(@)))
                frame\unmade := (cast: (@byte) Memory\count_size\allocate(4U 1U))
                frame\level := (cast: (@int) Memory\count_size\allocate(4U sizeof(int)))
                frame\opened := (cast: (@byte) Memory\count_size\allocate(4U 1U))
                frame\depth := 1
                frame\parent := Interpreter\state_group_to_ref_InterpreterFrame\owning(state block)
                frame\caller := reading
                flow :int Interpreter\flows\memory

### interpreter.lm2:12014
                frame\places := Graph\arena_parent_count\create(state\arena 0 4U)
                frame\used := 0U
                frame\declarers := (cast: (@@) Memory\count_size\allocate(4U sizeof(@)))
                frame\unmade := (cast: (@byte) Memory\count_size\allocate(4U 1U))
                frame\supplied := 0ULL
                frame\block := 0
                frame\level := (cast: (@int) Memory\count_size\allocate(4U sizeof(int)))
                frame\opened := (cast: (@byte) Memory\count_size\allocate(4U 1U))
                frame\links := 0

### interpreter.lm2:12393
                asker :@KernelLmx Thread\arena_graph_limit\create(home, Graph\arena_parent_count\create(home 0 0U), (cast: (ulong) -1))
                if: asker = 0
                    Platform\text\line("tool: the checks of the build were not run: no memory for the asking Thread")
                    return: 3
                service :@KernelLmx Interpreter\arena_root_tests_asker_to_ref_lmx\started(arena root tests asker)
                if: service = 0
                    return: 3
                Thread\item\make_current(asker)
                code :int Interpreter\arena_asker_service_tests_to_int\asked(home asker service tests)

### interpreter.lm2:12417
                graph :@KernelLmx Graph\arena_parent_count\create(arena 0 2U)
                if: graph = 0
                    Platform\text\line("tool: the checks of the build were not run: no memory for the interpreter's Thread")
                    return: 0
                service :@KernelLmx Thread\arena_graph_limit\create(arena, graph, (cast: (ulong) -1))
                if: service = 0
                    Platform\text\line("tool: the checks of the build were not run: the program's arena takes no Thread of its own")
                    return: 0
                if: Calls\arena_graph_body\put(arena graph @(Interpreter\arena_lexical_result\serve)) != 0 || Thread\arena_parent_child\add(Thread\item_to_ref_KernelArena

### interpreter.lm2:12475
                request :@KernelLmx Graph\arena_parent_count\create(donor 0 2U)
                numbered :@byte Records\arena_description_source\write(donor, Types\arena_to_ref_lmx\size(donor), @number)
                letter :@KernelLmx 0
                if: request != 0 && numbered != 0
                    slots :@@ (cast: (@@) request\storage)
                    slots[0] := numbered
                    slots[1] := tests
                    letter := Deliver\arena_destination_payload\create(donor asker request)
                if: letter = 0 || ThreadMail\arena_item_target_donor_queue\accept(Thread\item_to_ref_KernelArena\arena(service), service, letter, donor, Post\lane\inbox) 

### interpreter.lm2:12643
                reply :@KernelLmx Graph\arena_parent_count\create(donor 0 5U)
                answered :@KernelLmx 0
                if: reply != 0
                    slots :@@ (cast: (@@) reply\storage)
                    slots[0] := Records\arena_description_source\write(donor, Types\arena_to_ref_lmx\thread_pointer(donor), @service)
                    slots[2] := Records\arena_description_source\write(donor, Types\arena_to_ref_lmx\integer(donor), @code)
                    slots[3] := Literal\arena_bytes_count\text(donor rule Memory\text\measure(rule))
                    if: name != 0 && length(name) != 0U
                        slots[4] := Literal\arena_bytes_count\text(donor (cast: (@char) name\storage) length(name))

### message.lm2:14
                graph :@KernelLmx Graph\arena_parent_count\create(arena 0 0U)
                if: graph = 0
                    Arena\arena\release(arena)
                    return: 0
                owner :@KernelLmx arena_graph\plain(arena graph)
                if: owner = 0
                    Arena\arena\release(arena)
                    return: 0
                return: arena

### native_rows.lm2:398
                row :@KernelLmx Graph\arena_parent_count\create(arena 0 1U)
                sized :@KernelLmx Literal\arena_spelled\system(arena "size_t")
                number_name :@KernelLmx Names\arena_bytes_count\intern(arena "row" 3U)
                value :size_t number
                record :@byte Records\arena_description_source\write(arena sized (cast: (@) @value))
                if: row = 0 || sized = 0 || number_name = 0 || record = 0
                    return: 1
                cells :@@ (cast: (@@) row\storage)
                cells[0] := (cast: (@) record)

### operations.lm2:1002
                made :@KernelLmx Graph\arena_parent_count\create(list\arena 0 count)
                if: made = 0
                    return: 0
                if: Names\arena_address_record\bind(list\arena made name) != 0
                    return: 0
                return: made
        ---
        list_item_to_int:
            list :@OperationList

### parser_service.lm2:44
                graph :@KernelLmx Graph\arena_parent_count\create(own 0 0U)
                # a service has no time of its own to run out: its asker bounds the wait, the close of R0 the tree
                service :@KernelLmx Thread\arena_graph_limit\create(own, graph, (cast: (ulong) -1))
                if: service = 0
                    Ownership\arena\release(own)
                    return: 1
                if: Calls\arena_graph_body\put(own graph @(ParserService\arena_lexical_result\serve)) != 0 || Thread\arena_parent_child\add(arena thread service) != Threa
                    ThreadMail\arena_item\close(own service)
                    Ownership\arena\release(own)

### parser_service.lm2:177
                made :@KernelLmx Graph\arena_parent_count\create(arena 0 count)
                if: made != 0
                    cells :@@ (cast: (@@) made\storage)
                    cells[ParserService\reply_fields\parser] := Records\arena_description_source\write(arena, Types\arena_to_ref_lmx\thread_pointer(arena), @service)
                    cells[ParserService\reply_fields\number] := Records\arena_description_source\write(arena, Types\arena_to_ref_lmx\size(arena), number)
                return: made
            ---
        payload_count:
            payload :@KernelLmx

### parser_service.lm2:248
                request :@KernelLmx Graph\arena_parent_count\create(donor 0 ParserService\request_fields\count)
                operand :@KernelLmx 0
                if: kind = ParserService\kinds\writing
                    operand := GraphTransfer\source_destination_graph_eternal_roots\copy(arena donor graph 0)
                else:
                    operand := (cast: (@KernelLmx) Literal\arena_bytes_count\text(donor text count))
                @byte:
                    numbered := Records\arena_description_source\write(donor, Types\arena_to_ref_lmx\size(donor), @number)
                    kinded := Records\arena_description_source\write(donor, Types\arena_to_ref_lmx\integer(donor), @kind)

### post.lm2:68
                    graph := Graph\arena_parent_count\create(private_arena private_arena\root 0U)
                    owner := Message\arena_graph\plain(private_arena graph)
                if: owner = 0
                    Arena\arena\release(private_arena)
                    return: status\full
                inbox :@KernelLmx arena_parent_count\create(private_arena graph 2U)
                if: inbox = 0
                    Ownership\arena\release(private_arena)
                    return: status\full

### reader.lm2:92
                state\hold := Graph\arena_parent_count\create(arena 0 0U)
                memory_short :int 0
                if: state\template != 0 && state\hold != 0
                    if: Reader\state_kind_head_level_to_ref_list\push(state Reader\kind\root 0 0U) != 0 && Reader\state_to_int\run(state) = 0
                        document\root := Reader\state_to_ref_lmx\root(state)
                else:
                    Document\document_to_int\out_of_memory(document)
                    memory_short := 1
                # what the rules of the operations still hold (the lists that a refusal left open) and the table of the signs are given back

### reader.lm2:397
                head :@KernelLmx Graph\arena_parent_count\create(state\arena 0 1U)
                list\ops := Operations\list_to_ref_list\fresh(state\template)
                if: head = 0 || list\ops = 0
                    return: Reader\state_code_at_message\refuse(state 1 0U "out of memory while building the graph")
                held :@@ (cast: (@@) head\storage)
                held[0] := (cast: (@) made)
                sys.changeParent(made head)
                list\head := head
                list\kind := Reader\kind\bracket

### reader.lm2:667
                    taken :@KernelLmx Graph\arena_parent_count\create(state\arena 0 count)
                    if: word = 0 || assign = 0 || frame = 0 || taken = 0
                        return: Reader\state_code_at_message\refuse(state 1 0U "out of memory while building the graph")
                    pair :@@ (cast: (@@) frame\storage)
                    pair[0] := (cast: (@) word)
                    pair[1] := (cast: (@) cells)
                    cells\parent := frame
                    into :@@ (cast: (@@) taken\storage)
                    into[0] := (cast: (@) frame)

### reader.lm2:780
                    block :@KernelLmx Graph\arena_parent_count\create(arena 0 last - i + 1U)
                    if: block = 0
                        Memory\address\free(out)
                        Reader\state_code_at_message\refuse(state 1 0U "out of memory while building the graph")
                        return: 1
                    slots :@@ (cast: (@@) block\storage)
                    size_t: k := 0U
                    while: k <= last - i
                        slots[k] := ops\roots[i + k]

### reader.lm2:830
                made :@KernelLmx Graph\arena_parent_count\create(arena 0 ops\root_count)
                if: made = 0
                    Reader\state_code_at_message\refuse(state 1 0U "out of memory while building the graph")
                    return: 0
                slots :@@ (cast: (@@) made\storage)
                i :size_t 0U
                while: i < ops\root_count
                    slots[i] := ops\roots[i]
                    type :@KernelLmx Records\value\type_of((cast: (@byte) ops\roots[i]))

### reader.lm2:2358
                parts :@KernelLmx Graph\arena_parent_count\create(state\arena 0 2U)
                if: alone = 0 || parts = 0
                    return: Reader\state_code_at_message\refuse(state 1 0U "out of memory while building the graph")
                slots :@@ (cast: (@@) parts\storage)
                slots[0] := (cast: (@) alone)
                expression :@KernelLmx Reader\state_at_past_to_ref_lmx\path(state at + 1U past parts)
                if: expression = 0
                    return: 1
                slots[1] := (cast: (@) expression)

### reader.lm2:3529
                head :@KernelLmx Graph\arena_parent_count\create(arena 0 cells)
                square_name :@KernelLmx Names\arena_bytes_count\intern(arena "[" 1U)
                if: head = 0 || square_name = 0
                    Reader\state_code_at_message\refuse(state 1 0U "out of memory while building the graph")
                    return: 0
                slots :@@ (cast: (@@) head\storage)
                if: lead != 0U
                    alone :@byte Reader\state_at_past_to_ref_byte\atom(state at - 1U from)
                    if: alone = 0

### reader.lm2:3654
                made :@KernelLmx Graph\arena_parent_count\create(arena head holds)
                if: made = 0 || Names\arena_address_record\bind(arena made square_name) != 0
                    Reader\state_code_at_message\refuse(state 1 0U "out of memory while building the graph")
                    return: 0
                inside :@@ (cast: (@@) made\storage)
                if: expression != 0
                    expression_slots :@@ (cast: (@@) expression\storage)
                    part :size_t 0U
                    while: part < holds

### reader.lm2:3985
                    head := Graph\arena_parent_count\create(state\arena 0 1U)
                    if: head != 0
                        held :@@ (cast: (@@) head\storage)
                        held[0] := value
                        sys.changeParent((cast: (@KernelLmx) value) head)
                if: value = 0 || head = 0
                    return: Reader\state_code_at_message\refuse(state 207 past "an expression that the rules of the operations refuse")
                list :@ReadList Reader\state_kind_head_level_to_ref_list\push(state Reader\kind\bracket head state\column_count)
                if: list = 0

### reader.lm2:4077
                step :@KernelLmx Graph\arena_parent_count\create(state\arena 0 2U)
                head :@KernelLmx Names\arena_bytes_count\intern(state\arena state\text + shut + 1U past - shut - 1U)
                if: step = 0 || head = 0
                    return: Reader\state_code_at_message\refuse(state 1 0U "out of memory while building the graph")
                group :@KernelLmx Reader\state_at_past_to_ref_lmx\group(state at shut + 1U step)
                if: group = 0
                    return: 1
                cells :@@ (cast: (@@) step\storage)
                cells[0] := (cast: (@) group)

### reparent.lm2:479
                        root := Graph\arena_parent_count\create(arena 0 0U)
                        owner := Message\arena_graph\plain(arena root)
                        transfer := GraphTransfer\scratch_source_destination_eternal_roots\create(scratch view arena 0)
                    result := status\invalid
                    if: owner != 0 && transfer != 0
                        fields :@TransferFields (cast: (@TransferFields) transfer\storage)
                        (fields\external)@ := (state\external)@,
                        (fields\materialize)@ := 1
                        result := context_arena_transfer\publish(context arena transfer)

### reparent.lm2:506
                root := Graph\arena_parent_count\create(scratch 0 0U)
                owner := Message\arena_graph\plain(scratch root)
                context := scratch_moved_proposed_home_view_external\create(scratch moved proposed home view external)
                result :int status\invalid
                if: owner != 0 && context != 0
                    if: prepare != 0
                        result := Reparent\home_moved_view_proposed_external_prepare\env\perform(context)
                    else:
                        result := Reparent\home_moved_view_proposed_external_prepare\env\subjects(context)

### retention.lm2:245
                    root :@KernelLmx Graph\arena_parent_count\create(scratch 0 0U)
                    if: root = 0 || Message\arena_graph\plain(scratch root) = 0
                        Ownership\arena\release(scratch)
                        return: 0
                    return: scratch
                ---
            arena_records:
                arena :@KernelArena
                records :@KernelLmx

### splice.lm2:253
                view :@KernelLmx Graph\arena_parent_count\create(arena 0 rest_count)
                if: view = 0
                    return: 0
                if: rest_count != 0U
                    Memory\destination_source_count\copy((cast: (@byte) view\storage) (cast: (@byte) ((cast: (@@) root\storage) + items)) rest_count * sizeof(@))
                arena\writer_root := root
                rest :@KernelLmx Writer\arena_structure\text(arena view)
                arena\writer_root := 0
                if: rest = 0

### stub.lm2:152
                    settings\parameters := Graph\arena_parent_count\create(arena record 0U)
                    failed := (cast: (int) (settings\parameters = 0))
                if: failed = 0 && total != 0U
                    refusal :@P0Document 0
                    graph :@KernelLmx L1Graph\arena_bytes_count_refusal\read(arena buffer total @refusal)
                    if: graph != 0
                        graph\parent := record
                        settings\parameters := graph
                    else:

### stub.lm2:311
                        root := Graph\arena_parent_count\create(arena 0 length(kernel))
                    if: root != 0
                        Memory\destination_source_count\copy(root\storage kernel\storage length(kernel) * sizeof(@))
                        cells :@@ (cast: (@@) root\storage)
                        at :size_t 0U
                        while: at < length(root)
                            if: Records\value\type_of((cast: (@byte) cells[at])) = Types\arena_to_ref_lmx\structure(arena)
                                child :@KernelLmx (cast: (@KernelLmx) cells[at])
                                if: child\parent = kernel

### tool.lm2:2085
                            parent_thread :@KernelLmx Thread\arena_graph_limit\create(above, Graph\arena_parent_count\create(above 0 0U), (cast: (ulong) -1))
                            served :@KernelLmx Graph\arena_parent_count\create(side 0 0U)
                            service :@KernelLmx Thread\arena_graph_limit\create(side, served, (cast: (ulong) -1))
                            request :@KernelLmx Graph\arena_parent_count\create(donor 0 3U)
                            verdict_at :@int @(ToolBuild\build\verdict)
                            verdict_address :size_t (cast: (size_t) (cast: (uintptr_t) verdict_at))
                            held :@byte Records\arena_description_source\write(donor, Types\arena_to_ref_lmx\size(donor), @verdict_address)
                            if: parent_thread != 0 && served != 0 && service != 0 && request != 0 && held != 0
                                cells :@@ (cast: (@@) request\storage)

### tool.lm2:2086
                            served :@KernelLmx Graph\arena_parent_count\create(side 0 0U)
                            service :@KernelLmx Thread\arena_graph_limit\create(side, served, (cast: (ulong) -1))
                            request :@KernelLmx Graph\arena_parent_count\create(donor 0 3U)
                            verdict_at :@int @(ToolBuild\build\verdict)
                            verdict_address :size_t (cast: (size_t) (cast: (uintptr_t) verdict_at))
                            held :@byte Records\arena_description_source\write(donor, Types\arena_to_ref_lmx\size(donor), @verdict_address)
                            if: parent_thread != 0 && served != 0 && service != 0 && request != 0 && held != 0
                                cells :@@ (cast: (@@) request\storage)
                                cells[0] := lender

### tool.lm2:2088
                            request :@KernelLmx Graph\arena_parent_count\create(donor 0 3U)
                            verdict_at :@int @(ToolBuild\build\verdict)
                            verdict_address :size_t (cast: (size_t) (cast: (uintptr_t) verdict_at))
                            held :@byte Records\arena_description_source\write(donor, Types\arena_to_ref_lmx\size(donor), @verdict_address)
                            if: parent_thread != 0 && served != 0 && service != 0 && request != 0 && held != 0
                                cells :@@ (cast: (@@) request\storage)
                                cells[0] := lender
                                cells[1] := answer\tests
                                cells[2] := held

### types.lm2:308
                axes :@KernelLmx Graph\arena_parent_count\create(arena root 1U)
                unknown :@byte Records\arena_description\fresh(arena absent_size)
                if: roots\thread_pointer = 0 || roots\message_pointer = 0 || roots\lmx_pointer = 0 || roots\absent_pointer = 0 || axes = 0 || unknown = 0
                    return: 1
                axis_slots :@@ (cast: (@@) axes\storage)
                axis_slots[0] := unknown
                roots\pointer_array := Types\arena_element_axes\intern(arena pointer axes)
                if: roots\pointer_array = 0
                    return: 1

### unit.lm2:992
                    one :@KernelLmx Graph\arena_parent_count\create(arena 0 1U)
                    if: r0sink = 0 || r0made = 0 || one = 0
                        return: 1
                    held :@@ (cast: (@@) one\storage)
                    held[0] := (cast: (@) state\code_root)
                    LowerOut\text_word_to_int\add(r0made "R0:\n")
                    # the root is the method and no group: its own level is the cells of the root, once (a group as well would hold them a second time, and a name would b
                    state\method := state\code_root
                    state\group := 0

### unit.lm2:1054
                                    r0one :@KernelLmx Graph\arena_parent_count\create(arena 0 1U)
                                    if: r0one != 0
                                        r0held :@@ (cast: (@@) r0one\storage)
                                        r0held[0] := state\form_statement[0]
                                        # a text for a person: by the Writer; where it has none in the base grammar, the note says so and keeps its statement line
                                        r0shown :@KernelLmx Writer\arena_structure\text(arena r0one)
                                        if: r0shown = 0
                                            r0shown := Names\arena_bytes_count\intern(arena "no text in the base grammar" 27U)
                                        if: r0shown != 0

### unit.lm2:2348
                made :@KernelLmx Graph\arena_parent_count\create(arena 0 length(block))
                if: made = 0
                    return: 0
                size_t: at := 0U
                from :@@ (cast: (@@) block\storage)
                into :@@ (cast: (@@) made\storage)
                while: at < length(block)
                    into[at] := from[at]
                    label :@KernelLmx Names\arena_slot\lookup(arena from + at)

### unit.lm2:2360
                            line :@KernelLmx Graph\arena_parent_count\create(arena made 2U)
                            nothing :@ 0
                            empty :@byte Records\arena_description_source\write(arena Types\arena_to_ref_lmx\pointer(arena) (cast: (@) @nothing))
                            if: line = 0 || empty = 0
                                return: 0
                            two :@@ (cast: (@@) line\storage)
                            two[0] := sides[0]
                            two[1] := (cast: (@) empty)
                            if: Names\arena_slot_record\rename(arena two Names\arena_slot\lookup(arena sides)) != 0

### unit.lm2:2392
                temp :@KernelLmx Graph\arena_parent_count\create(arena 0 count)
                if: temp = 0
                    return: 0
                held :@@ (cast: (@@) temp\storage)
                at := 0U
                count := 0U
                while: at < length(holder)
                    if: Unit\state_slot_to_int\declared(state slots + at) != 0
                        held[count] := slots[at]

### unit.lm2:2933
                            one :@KernelLmx Graph\arena_parent_count\create(state\arena 0 1U)
                            if: one != 0
                                held :@@ (cast: (@@) one\storage)
                                held[0] := slot[0]
                                # a text for a person: by the Writer; where it has none in the base grammar, the note says so and keeps its statement line
                                shown :@KernelLmx Writer\arena_structure\text(state\arena one)
                                if: shown = 0
                                    shown := Names\arena_bytes_count\intern(state\arena "no text in the base grammar" 27U)
                                if: shown != 0

### unit.lm2:3091
                        one :@KernelLmx Graph\arena_parent_count\create(state\arena 0 1U)
                        if: one != 0
                            held :@@ (cast: (@@) one\storage)
                            held[0] := state\form_statement[0]
                            # a text for a person: by the Writer; where it has none in the base grammar, the note says so and keeps its statement line
                            shown :@KernelLmx Writer\arena_structure\text(state\arena one)
                            if: shown = 0
                                shown := Names\arena_bytes_count\intern(state\arena "no text in the base grammar" 27U)
                            if: shown != 0

### walk.lm2:2480
                arguments :@KernelLmx Graph\arena_parent_count\create(arena 0 length(check))
                if: arguments = 0
                    return: 2
                given :@@ (cast: (@@) arguments\storage)
                count :size_t 0U
                at := 0U
                while: at < length(check)
                    if: Walk\state_cell_check_to_int\reference(state fields + at) != 0
                        if: method != 0

### walk.lm2:2558
                    exact := Graph\arena_parent_count\create(arena 0 count)
                    if: exact = 0
                        return: 2
                    slots :@@ (cast: (@@) exact\storage)
                    at := 0U
                    while: at < count
                        slots[at] := given[at]
                        at := at + 1U
                item :@KernelLmx Graph\arena_parent_count\create(arena 0 6U)

### walk.lm2:2566
                item :@KernelLmx Graph\arena_parent_count\create(arena 0 6U)
                if: item = 0
                    return: 2
                parts :@@ (cast: (@@) item\storage)
                parts[0] := check
                parts[1] := Walk\method_group_to_ref_lmx\of(state method)
                parts[2] := method
                parts[3] := exact
                parts[4] := unknown

### walk.lm2:4180
                carrier :@KernelLmx Graph\arena_parent_count\create(arena holder\parent 1U)
                begun :@ operands[at]
                if: Printer\arena_place\field(arena operands + at) != Printer\field\group
                    bracket :@KernelLmx Graph\arena_parent_count\create(arena holder\parent 1U)
                    if: bracket = 0
                        return: 0
                    ((cast: (@@) bracket\storage))[0] := begun
                    begun := (cast: (@) bracket)
                left :size_t length(holder) - at

### walk.lm2:4183
                    bracket :@KernelLmx Graph\arena_parent_count\create(arena holder\parent 1U)
                    if: bracket = 0
                        return: 0
                    ((cast: (@@) bracket\storage))[0] := begun
                    begun := (cast: (@) bracket)
                left :size_t length(holder) - at
                made :@KernelLmx 0
                if: left = 1U
                    made := Operations\list_name_count_to_ref_lmx\make(state\ops state\ops\post_address 1U)

### walk.lm2:32630
                copy :@KernelLmx Graph\arena_parent_count\create(arena call\parent length(call) + 1U)
                if: copy = 0
                    return: 0
                made :@@ (cast: (@@) copy\storage)
                Memory\destination_source_count\copy(made call\storage length(call) * sizeof(@))
                assign :@KernelLmx Graph\arena_parent_count\create(arena copy 2U)
                named :@byte Records\arena_description\fresh(arena Types\arena_to_ref_lmx\name(arena))
                if: assign = 0 || named = 0 || Names\arena_address_record\bind(arena named Names\arena_bytes_count\intern(arena "depth" 5U)) != 0
                    return: 0

### walk.lm2:32635
                assign :@KernelLmx Graph\arena_parent_count\create(arena copy 2U)
                named :@byte Records\arena_description\fresh(arena Types\arena_to_ref_lmx\name(arena))
                if: assign = 0 || named = 0 || Names\arena_address_record\bind(arena named Names\arena_bytes_count\intern(arena "depth" 5U)) != 0
                    return: 0
                if: Names\arena_address_record\bind(arena (cast: (@) assign) Names\arena_bytes_count\intern(arena ":=" 2U)) != 0 || Names\arena_address_record\bind(arena 
                    return: 0
                sides :@@ (cast: (@@) assign\storage)
                sides[0] := (cast: (@) named)
                sides[1] := value

### walk.lm2:32692
                copy :@KernelLmx Graph\arena_parent_count\create(arena call\parent length(call))
                if: call = 0 || copy = 0 || Names\arena_address_record\bind(arena (cast: (@) copy) inner) != 0
                    return: 0
                Memory\destination_source_count\copy(copy\storage call\storage length(call) * sizeof(@))
                carrier :@KernelLmx Graph\arena_parent_count\create(arena call\parent 1U)
                if: carrier = 0
                    return: 0
                kept :@@ (cast: (@@) carrier\storage)
                kept[0] := (cast: (@) copy)

### walk.lm2:32696
                carrier :@KernelLmx Graph\arena_parent_count\create(arena call\parent 1U)
                if: carrier = 0
                    return: 0
                kept :@@ (cast: (@@) carrier\storage)
                kept[0] := (cast: (@) copy)
                # in an expression the occurrence stands in brackets, so that `` `+`(a, b) * 10 `` is `(a + b) * 10`; where it is a statement the brackets are taken off
                if: row\kind != 0
                    bracketed :@KernelLmx Graph\arena_parent_count\create(arena call\parent 1U)
                    if: bracketed = 0

### walk.lm2:32703
                    bracketed :@KernelLmx Graph\arena_parent_count\create(arena call\parent 1U)
                    if: bracketed = 0
                        return: 0
                    inside :@@ (cast: (@@) bracketed\storage)
                    inside[0] := (cast: (@) copy)
                    kept[0] := (cast: (@) bracketed)
                if: state\depth_count = state\depth_room
                    wider :size_t state\depth_room * 2U + 8U
                    froms :@@ (cast: (@@) Memory\count_size\allocate(wider sizeof(@)))

### walk.lm2:32771
                    copy := Graph\arena_parent_count\create(arena call\parent length(call))
                    if: copy = 0 || Names\arena_address_record\bind(arena (cast: (@) copy) label) != 0
                        return: 0
                    laid :@@ (cast: (@@) copy\storage)
                    Memory\destination_source_count\copy(laid call\storage length(call) * sizeof(@))
                    laid[length(call) - 1U] := (cast: (@) stepped)
                else:
                    copy := Walk\state_slot_value_to_ref_lmx_depthed\appended(state called (cast: (@) cells[0]))
                    if: copy = 0

### walk.lm2:32781
                carrier :@KernelLmx Graph\arena_parent_count\create(arena call\parent 1U)
                if: carrier = 0
                    return: 0
                kept :@@ (cast: (@@) carrier\storage)
                kept[0] := (cast: (@) copy)
                if: state\depth_count = state\depth_room
                    wider :size_t state\depth_room * 2U + 8U
                    froms :@@ (cast: (@@) Memory\count_size\allocate(wider sizeof(@)))
                    tos :@@ (cast: (@@) Memory\count_size\allocate(wider sizeof(@)))

### walk_text.lm2:17
                    made := Graph\arena_parent_count\create(arena 0 1U)
                if: made = 0
                    return: 0
                cells :@@ (cast: (@@) made\storage)
                cells[0] := slot@
                return: Writer\arena_structure\text(arena made)
            # the TYPE of the record at slot: its record's TYPE, that of a declaration without a value being the target of its absence
            recorded:
                written :@KernelLmx Records\value\type_of((cast: (@byte) slot@))

### writer.lm2:291
                holder :@KernelLmx Graph\arena_parent_count\create(arena 0 1U)
                if: holder = 0
                    state\page\failed := Writer\failure\memory
                    return
                cells :@@ (cast: (@@) holder\storage)
                cells[0] := (cast: (@@) entry@)@
                inner :@KernelLmx (cast: (@KernelLmx) cells[0])
                walk\slot := cells
                walk\place := inner

### writer.lm2:688
                holder :@KernelLmx Graph\arena_parent_count\create(arena 0 1U)
                if: holder = 0
                    state\page\failed := Writer\failure\memory
                    return
                held :@@ (cast: (@@) holder\storage)
                held[0] := slot@
                written :@KernelLmx 0
                failing :@KernelLmx 0
                failed :int Writer\arena_structure_to_int\refusal(arena holder @written @failing 0)

### writer.lm2:1468
                one :@KernelLmx Graph\arena_parent_count\create(state\page\arena 0 1U)
                root :@KernelLmx Graph\arena_parent_count\create(state\page\arena 0 1U)
                if: one = 0 || root = 0
                    state\page\failed := Writer\failure\memory
                    return: 1
                into :@@ (cast: (@@) one\storage)
                into[0] := slot@
                top :@@ (cast: (@@) root\storage)
                top[0] := (cast: (@) one)

### writer.lm2:1469
                root :@KernelLmx Graph\arena_parent_count\create(state\page\arena 0 1U)
                if: one = 0 || root = 0
                    state\page\failed := Writer\failure\memory
                    return: 1
                into :@@ (cast: (@@) one\storage)
                into[0] := slot@
                top :@@ (cast: (@@) root\storage)
                top[0] := (cast: (@) one)
                text :@KernelLmx 0


## Б. Группы типа `TYPE: a := v, b := w` и `TYPE: a b` (грубый счёт по строкам; эвристика)

Метод счёта: строка вида `[отступ]HEAD: REST`, где HEAD — имя типа или `@…`/`[…]`, REST начинается с имени или `@`/`[`; строки-объявления `name :TYPE` (одиночные) исключены. Без учёта DATA/CODE (эта разбивка НЕ сделана). «Вычисление» — значение `:= имя(` (вызов). Читатели группы — НЕ перечислены (не сделано).

| набор | файлов | всего строк-групп | с `:=` | только имена (без `:=`) | с вычислением в `:=` |
|---|---|---|---|---|---|
| lmx-dev/kernel-3/kernel/*.lm2 | 104 | 817 | 464 | 353 | 94 |
| lmx-dev/kernel-3/tests/**/*.lm2 | 1698 | 881 | 426 | 455 | 99 |
| lmx-dev/kernel-3/programs/**/*.lm2 | 1487 | 221 | 68 | 153 | 7 |

Первые 20 мест в ядре с `:=` (файл:строка): admission.lm2:104, 261, 431, 469, 667, 711; arena.lm2:359, 421, 531; arrays.lm2:17, 64, 120, 161, 316, 336, 364, 370, 399, 1048, 1118 (полный список — пересчётом тем же скриптом).

Не сделано: разбивка DATA/CODE по столбцам; список читателей (транслятор, интерпретатор, писатель sys.toLmx, sys.translate/эмиттер) по строкам; счёт групп в самой приёмке (acceptance_cases.tsv — строки, не файлы).

## Б-2. DATA / CODE по пяти столбцам (роль — по ближайшему заголовку с меньшим отступом: run/code/read/write/checks/check/body/turn/step/begin/accept/apply/translate/interpret = CODE, иначе DATA; эвристика)

| набор | DATA: все значения готовые | DATA: член без значения | DATA: с вычислением | CODE: все готовые | CODE: с вычислением | CODE: член без значения |
|---|---|---|---|---|---|---|
| ядро (kernel/*.lm2) | 334 | 351 | 78 | 36 | 16 | 2 |
| tests/ | 199 | 424 | 50 | 128 | 49 | 31 |
| programs/ | 51 | 106 | 4 | 10 | 3 | 47 |

## Б-3. Читатели (кто идёт по `:=` внутри групп) — кандидаты по файлам, НЕ разрешены до строк

Файлы ядра, где ведётся разбор групп и присваиваний (по словам «assign»/«group» в коде; число строк со словом — не доказательство, что это читатель `:=` в группе):
- walk.lm2 (транслятор), interpreter.lm2 и interpreter_post.lm2 (интерпретатор), writer.lm2 (sys.toLmx), reader.lm2 и builder.lm2 (построитель/читатель), l1_emit_stmt.lm2, l1_emit_expr.lm2, l1_emit_decl.lm2 (sys.translate, эмиттер C), translator.lm2, sys.lm2, operations.lm2.
Строки-читатели по `:=` внутри `int:`-групп не выделены: это следующий проход.

## Б-3a. Читатели членов группы (по вызовам Builder\arena_member_to_ref_ref\value и Builder\arena_slot_to_int\dense_group) — ПРОХОД ПЕРВЫЙ, модуль builder/interpreter/walk/unit

- kernel/builder.lm2:2863 `arena_member_to_ref_ref:` — читатель члена группы (блок `block`, `at`, `name`, `held`); строка 2917 — комментарий «the members are read by arena_member_to_ref_ref».
- kernel/builder.lm2:2918 `dense_group:` — читатель плотной группы записи (`record`, `storage`).
- kernel/interpreter.lm2:7625 — `valued :@@ Builder\arena_member_to_ref_ref\value(arena holder at @member_name @member_held)`; метод `state_slot_to_int` (группа с 5103).
- kernel/interpreter.lm2:7670 — `valued :@@ Builder\arena_member_to_ref_ref\value(arena body at @member_name @member_held)`; метод `state_slot_to_int` (5103). Комментарий 7667: «no `:=` cell and no element of a dense record is looked into here».
- kernel/interpreter.lm2:6048 — `if: Builder\arena_slot_to_int\dense_group(arena slot) != 0`; метод `state_slot_to_int` (5103).
- kernel/unit.lm2:2864 — `member_value :@@ Builder\arena_member_to_ref_ref\value(state\arena block at @member_name @member_held)`.
- kernel/walk.lm2:13733 — `Builder\arena_member_to_ref_ref\value(state\arena block at @name 0)`; метод `state_member_to_ref_lmx` (группа с 13725); комментарий 13730 — «as Builder arena_member_to_ref_ref tells it».
- kernel/writer.lm2 — вызовов arena_member_to_ref_ref / dense_group не найдено; писатель опирается на `Writer\arena_slot_to_int\colon_headed` (363) и роли (`role = Writer\role\declaration || role = Writer\role\assigned`, 367).
- tests/sljit_emit.lm2 — вызовов не найдено (эмиттер не читает эти функции по имени).

Что не сделано: по строкам внутри `int: a := 1, b` (кто берёт значение `:=` у каждого члена) — только места вызова; проход по остальным модулям — следующий.
