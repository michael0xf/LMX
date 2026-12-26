# apply.py KERNELFOLDER: the values of a block of DATA, `int: a := 5, b := 7`, are records of the block's TYPE, and a call that leaves such an input out reads the graph (over kernel 221, 18faae8e54).
# LMX_semantics :179, :197. Exact lines, each once.
import sys
D=sys.argv[1]+'/'
def edit(f,pairs):
    t=open(D+f,encoding='utf-8').read()
    for a,b in pairs:
        if t.count(a)!=1: sys.exit('%s: %d times: %s'%(f,t.count(a),a[:120]))
        t=t.replace(a,b)
    open(D+f,'w',encoding='utf-8').write(t)
edit('builder.lm2',[(r'''                            failed := Builder\arena_structure_at_to_int\aimed(arena at declared_at)
''',r'''                            failed := Builder\arena_structure_at_to_int\aimed(arena at declared_at)
                        if: failed = 0
                            failed := Builder\arena_level_index_to_int\typed(arena at declared_at)
'''),
(r'''        arena_structure_at_to_int:
''',r'''        arena_level_index_to_int:
            arena :@KernelArena
            level :@KernelLmx
            index :size_t
            return: int
            # «the builder … creates the destination's value record» (LMX_semantics :197): in a block of a Structure that is DATA, headed by a TYPE of the system, `int: a := 5`, or by a run of `@` over
            # one, `@char: s := "ab"`, or by the bare `@`, what is written on the right of a line and is a value becomes the record of the block's TYPE, as in `a :int 5`. What the TYPE
            # does not admit, and all that is computed, stay as written. The code of a method and the root of a file keep theirs. 0, or 1 where memory is short
            typed:
                slot :@@ (cast: (@@) level\storage) + index
                if: level\parent = 0 || slot@ = 0 || Records\value\type_of((cast: (@byte) slot@)) != Types\arena_to_ref_lmx\structure(arena) || Printer\arena_place\field(arena slot) != Printer\field\frame
                    return: 0
                block :@KernelLmx (cast: (@KernelLmx) slot@)
                head :@KernelLmx Names\arena_slot\lookup(arena slot)
                marks :size_t 0U
                while: head != 0 && Printer\arena_name\composite(arena head) = 0 && Printer\arena_name_word\equals(arena head "@") != 0
                    marks := marks + 1U
                    if: length(block) != 1U || Printer\arena_place\field(arena (cast: (@@) block\storage)) != Printer\field\frame
                        head := 0
                    else:
                        under :@@ (cast: (@@) block\storage)
                        next_head :@KernelLmx Names\arena_slot\lookup(arena under)
                        if: next_head = 0 || Printer\arena_name\composite(arena next_head) != 0 || Printer\arena_name_word\equals(arena next_head ":=") != 0
                            head := 0
                        else:
                            block := (cast: (@KernelLmx) under@)
                            head := next_head
                type :@KernelLmx 0
                if: head != 0
                    if: Printer\arena_name\composite(arena head) != 0 || length(head) = 0U
                        return: 0
                    # `int`, or the marks in the word itself, `@int`
                    letters :@char (cast: (@char) head\storage)
                    first :size_t 0U
                    while: first < length(head) && letters[first] = '@'
                        first := first + 1U
                    if: first = length(head)
                        return: 0
                    type := Types\arena_bytes_description\get(arena letters + first length(head) - first)
                    marks := marks + first
                    if: type != 0 && marks != 0U
                        type := Builder\arena_type_count\pointers(arena type marks 0)
                else:
                    if: marks = 1U
                        type := Types\arena_to_ref_lmx\pointer(arena)
                if: type = 0
                    return: 0
                above :@KernelLmx level
                while: above != 0 && above\parent != 0
                    held_above :@ (cast: (@) above)
                    if: UnitDeclarations\arena_slot_to_int\is_method(arena @held_above) != 0 && Builder\arena_level_to_int\holds_method(arena above) = 0
                        return: 0
                    above := above\parent
                lines :@@ (cast: (@@) block\storage)
                line :size_t 0U
                while: line < length(block)
                    here :@@ lines + line
                    line := line + 1U
                    if: Printer\arena_place\field(arena here) != Printer\field\frame || Printer\arena_name_word\equals(arena Names\arena_slot\lookup(arena here) ":=") = 0
                        continue
                    sides :@KernelLmx (cast: (@KernelLmx) here@)
                    if: length(sides) != 2U
                        continue
                    two :@@ (cast: (@@) sides\storage)
                    if: Printer\arena_place\field(arena two) != Printer\field\atom || two[1] = 0 || Records\value\type_of((cast: (@byte) two[1])) = type
                        continue
                    # a number by the one maker of a declared value: one kept as its spelling and a minus among them; a pointer takes 0 or a string
                    record :@byte 0
                    if: marks = 0U
                        record := Builder\arena_slots_count_type\value(arena two + 1U 1U type)
                    else: if: Printer\arena_place\field(arena two + 1U) = Printer\field\literal
                        record := Admission\arena_type_literal_negate\record(arena type (cast: (@byte) two[1]) 0)
                    if: record = 0 || record = (cast: (@byte) two[1])
                        continue
                    two[1] := (cast: (@) record)
                return: 0
        ---
        arena_structure_at_to_int:
''')])
# AN INPUT THAT A CALL LEAVES OUT, DECLARED IN A BLOCK: `int: a := 5, b := 7` is read from the graph as `b :int 7` is, not written as its first value (a store `Box\b := 9` before the call was lost in silence)
edit('walk.lm2',[(r'''                if: state\want_const != 0 || Printer\arena_place\field(arena cell) != Printer\field\record
                    return: -1
''',r'''                in_block :int 0
                if: Printer\arena_place\field(arena cell) = Printer\field\frame && Printer\arena_name_word\equals(arena Names\arena_slot\lookup(arena cell) ":=") != 0 && length((cast: (@KernelLmx) cell@)) = 2U
                    # the right side is the value's record; what is computed (a Structure) and what is no record of the place's TYPE stays as written
                    line_value :@byte (cast: (@byte) ((cast: (@@) (cast: (@KernelLmx) cell@)\storage))[1])
                    if: line_value != 0
                        line_type :@KernelLmx Records\value\type_of(line_value)
                        kept_wanted :@KernelLmx state\wanted
                        kept_found :@KernelLmx state\found
                        # the holder of such a cell is its block; the owner's own cells are read, where the block stands with all the `@` over it
                        line_owner :@KernelLmx state\want_holder
                        while: line_owner != 0 && in_block = 0
                            line_met :c.NameHit sys.c\zero(c.NameHit)
                            line_met\level := 2
                            state\wanted := Names\arena_slot\lookup(arena (cast: (@@) (cast: (@KernelLmx) cell@)\storage))
                            state\found := 0
                            Walk\state_container_limit_into_to_int\scan(state line_owner (cast: (size_t) -1) @line_met)
                            in_block := (cast: (int) (line_met\hits = 1 && line_met\cell = cell && line_met\type != 0 && line_met\type = line_type))
                            line_owner := line_owner\parent
                        state\wanted := kept_wanted
                        state\found := kept_found
                if: state\want_const != 0 || (in_block = 0 && Printer\arena_place\field(arena cell) != Printer\field\record)
                    return: -1
''')])
# the right side of such a line is written as a field's value is: a number by the TYPE of its record, as after `a :size_t`; a pointer by `@` and the path of its target
edit('writer.lm2',[(r'''                    if: Writer\state_form_to_int\marked(state form) = 0
                        Printer\state_value\literal(state\page state\walk\value)
''',r'''                    value_family :@KernelLmx (cast: (@KernelTypeFields) (Records\value\type_of(state\walk\value))\storage)\family
                    in_line :@KernelLmx Names\arena_address\lookup(arena (cast: (@) form\node))
                    of_type :@KernelLmx Records\value\type_of(state\walk\value)
                    # (a number kept as its spelling is a record of the pointer family too: it is no address)
                    address_value :int (cast: (int) (of_type != Types\arena_to_ref_lmx\literal_spelling(arena) && value_family = Types\arena_to_ref_lmx\pointer(arena)))
                    if: address_value != 0 || (Types\arena_type_to_ref_lmx\system_name(arena of_type) != 0 && in_line != 0 && state\walk\name = 0 && Printer\arena_name\composite(arena in_line) = 0 && Printer\arena_name_word\equals(arena in_line ":=") != 0)
                        Writer\state_slot\valued(state state\walk\slot)
                        return
                    if: Writer\state_form_to_int\marked(state form) = 0
                        Printer\state_value\literal(state\page state\walk\value)
''')])
# the head of the block is its TYPE there; and a block of one line, `@:` over `first := @remember` alone, is headed by the `@`, not by `:=` under a run of it
edit('walk.lm2',[(r'''                saved_head :@KernelLmx state\want_head
                state\want_head := 0
                type_text''',r'''                saved_head :@KernelLmx state\want_head
                if: in_block = 0
                    state\want_head := 0
                type_text''')])
# a line whose right side is a finished value names no input: it is written as it is, whoever asks (the local that stands for a Thread with no graph asks with no callee)
edit('walk.lm2',[(r'''                    if: length(pair) = 2U
                        names_seen :int''',r'''                    if: length(pair) = 2U
                        side_field :int Printer\arena_place\field(arena (cast: (@@) pair\storage) + 1U)
                        if: side_field = Printer\field\literal || side_field = Printer\field\record
                            return: Walk\state_slot_text_to_int\node(state (cast: (@@) pair\storage) + 1U text)
                        names_seen :int''')])
# A FIELD OF A BLOCK BEHIND A POINTER, `p\b` of `int: a := 5, b := 7`: the record stands under the block and its line, so it is reached by as many reads: read(read(read(p, block), line), 1). Before, the
# one read took the number of a cell that is none of the Structure's
edit('walk.lm2',[(r'''        state_above_context_text_to_int:
            state :@WalkState
''',r'''        state_owner_cell_to_ref_ref:
            state :@WalkState
            owner :@KernelLmx
            cell :@@
            return: @@
            # the slot that holds the value of the place declared at cell: the right side of its line in a block, else the cell
            leaf:
                if: cell != 0 && Printer\arena_place\field(state\arena cell) = Printer\field\frame && Printer\arena_name_word\equals(state\arena Names\arena_slot\lookup(state\arena cell) ":=") != 0 && length((cast: (@KernelLmx) cell@)) = 2U
                    return: (cast: (@@) (cast: (@KernelLmx) cell@)\storage) + 1U
                return: cell
        ---
        state_owner_cell_number_to_ref_lmx:
            state :@WalkState
            owner :@KernelLmx
            cell :@@
            # how many Structures above the one that holds the value
            number :size_t
            return: @KernelLmx
            # the Structure from which the value of cell is reached by number + 1 reads, the last of them in the one that holds it; 0 past owner
            holding:
                slot :@@ Walk\state_owner_cell_to_ref_ref\leaf(state owner cell)
                here :@KernelLmx 0
                if: slot != cell
                    here := (cast: (@KernelLmx) cell@)
                else:
                    here := Walk\state_holding_to_ref_lmx\of(state owner cell)
                up :size_t 0U
                while: up < number && here != 0 && here != owner
                    here := here\parent
                    up := up + 1U
                if: up < number
                    return: 0
                return: here
        ---
        state_owner_cell_to_size_t:
            state :@WalkState
            owner :@KernelLmx
            cell :@@
            return: size_t
            # the number of reads before the last one: 0 for a field that stands in owner itself
            reads:
                count :size_t 0U
                here :@KernelLmx Walk\state_owner_cell_number_to_ref_lmx\holding(state owner cell 0U)
                while: here != 0 && here != owner
                    here := here\parent
                    count := count + 1U
                return: count
            # the number of the value in the Structure that holds it
            last:
                here :@KernelLmx Walk\state_owner_cell_number_to_ref_lmx\holding(state owner cell 0U)
                if: here = 0
                    return: 0U
                return: Records\arena_list_slot_to_size_t\index(state\arena here Walk\state_owner_cell_to_ref_ref\leaf(state owner cell))
        ---
        state_owner_cell_names_text_to_int:
            state :@WalkState
            owner :@KernelLmx
            cell :@@
            # the last two actuals of a read, as they are written
            names :@LowerText
            text :@LowerText
            return: int
            # `read(` for each read before the last one; state callee is the method that reads. 0, or 2 where memory is short
            opened:
                left :size_t Walk\state_owner_cell_to_size_t\reads(state owner cell)
                while: left != 0U
                    if: Walk\state_slot_text_to_int\named_path(state 0 text) != 0 || LowerOut\text_char_to_int\put(text '(') != 0
                        return: 2
                    left := left - 1U
                return: 0
            # `, k, names)` for each of them, from owner down
            stepped:
                left :size_t Walk\state_owner_cell_to_size_t\reads(state owner cell)
                while: left != 0U
                    inner :@KernelLmx Walk\state_owner_cell_number_to_ref_lmx\holding(state owner cell left - 1U)
                    if: inner = 0 || inner\parent = 0
                        return: 2
                    if: LowerOut\text_word_to_int\add(text ", ") != 0 || LowerOut\text_number_to_int\write(text Records\arena_list_child_to_size_t\position(state\arena inner\parent inner)) != 0 || LowerOut\text_word_to_int\add(text "U, ") != 0
                        return: 2
                    if: LowerOut\text_bytes_count_to_int\add(text names\bytes names\used) != 0 || LowerOut\text_char_to_int\put(text ')') != 0
                        return: 2
                    left := left - 1U
                return: 0
        ---
        state_above_context_text_to_int:
            state :@WalkState
'''),
(r'''                if: place_holder != above || place_cell = 0 || Printer\arena_place\field(arena place_cell) = Printer\field\declaration
''',r'''                # the holder of a place of a block is the block, which stands in the owner
                in_owner :@KernelLmx place_holder
                while: in_owner != 0 && in_owner != above && Printer\arena_place\field(arena place_cell) != Printer\field\record
                    in_owner := in_owner\parent
                if: in_owner != above || place_cell = 0 || Printer\arena_place\field(arena place_cell) = Printer\field\declaration
'''),
(r'''                number :size_t Records\arena_list_slot_to_size_t\index(arena above place_cell)
''',r'''                number :size_t Walk\state_owner_cell_to_size_t\last(state above place_cell)
'''),
(r'''                if: Walk\state_slot_text_to_int\named_path(state 0 text) != 0 || LowerOut\text_char_to_int\put(text '(') != 0
                    return: 2
                if: Walk\state_text_to_int_occurrence\group(state text) != 0
''',r'''                if: Walk\state_slot_text_to_int\named_path(state 0 text) != 0 || LowerOut\text_char_to_int\put(text '(') != 0 || Walk\state_owner_cell_names_text_to_int\opened(state above place_cell names text) != 0
                    return: 2
                if: Walk\state_text_to_int_occurrence\group(state text) != 0
'''),
(r'''                    walker := walker\parent
                if: LowerOut\text_word_to_int\add(text ", ") != 0 ||''',r'''                    walker := walker\parent
                if: Walk\state_owner_cell_names_text_to_int\stepped(state above place_cell names text) != 0
                    return: 2
                if: LowerOut\text_word_to_int\add(text ", ") != 0 ||'''),
(r'''                number :size_t Records\arena_list_slot_to_size_t\index(arena model met\cell)
                field_type :@KernelLmx Walk\state_shape_to_ref_lmx\placed(state met\type)
''',r'''                number :size_t Walk\state_owner_cell_to_size_t\last(state model met\cell)
                field_type :@KernelLmx Walk\state_shape_to_ref_lmx\placed(state met\type)
                field_names :@LowerText LowerOut\to_ref_text\new()
                if: field_names = 0
                    return: 2
                bound_before :@KernelLmx state\bind_callee
                name_before :@KernelLmx state\want_name
                state\bind_callee := state\method
                state\want_name := member
                names_said :int Walk\state_text_to_int\graph_names(state field_names)
                state\bind_callee := bound_before
                state\want_name := name_before
                if: names_said != 0
                    return: 2
'''),
(r'''                state\callee := 0
                base_word :@KernelLmx Walk\state_path_to_ref_lmx\pointer_word(state operands)
                if: state\held_elements != 0
''',r'''                if: Walk\state_owner_cell_names_text_to_int\opened(state model met\cell field_names text) != 0
                    return: 2
                state\callee := 0
                base_word :@KernelLmx Walk\state_path_to_ref_lmx\pointer_word(state operands)
                if: state\held_elements != 0
'''),
(r'''                        if: base_written != 0
                            return: base_written
                if: LowerOut\text_word_to_int\add(text ", ") != 0 ||''',r'''                        if: base_written != 0
                            return: base_written
                if: Walk\state_owner_cell_names_text_to_int\stepped(state model met\cell field_names text) != 0
                    return: 2
                LowerOut\text_to_int\release(field_names)
                if: LowerOut\text_word_to_int\add(text ", ") != 0 ||''')])
# THE INTERPRETER reads and stores such a field by its name and by a path, `b`, `Box\b`, `p\b`; it takes it into the places of a call as any field of the owner
edit('interpreter.lm2',[(r'''        # whether the cell at slot is a `context:` block
        arena_slot_to_int_context:
''',r'''        arena_level_name_to_ref_ref:
            arena :@KernelArena
            level :@KernelLmx
            name :@KernelLmx
            return: @@
            # the value's cell of the line `name := v` in a block of level headed by a TYPE of the system, by the bare `@`, or by a run of `@` over one; v is a finished record. 0 where there is none
            lined:
                cells :@@ (cast: (@@) level\storage)
                at :size_t 0U
                while: at < length(level)
                    if: Interpreter\arena_slot_to_int_context\typed(arena cells + at) != 0
                        found :@@ Interpreter\arena_level_name_to_ref_ref\line(arena (cast: (@KernelLmx) cells[at]) name)
                        if: found != 0
                            return: found
                    at := at + 1U
                return: 0
            # the same in the block level itself
            line:
                lines :@@ (cast: (@@) level\storage)
                at :size_t 0U
                while: at < length(level)
                    if: Printer\arena_place\field(arena lines + at) = Printer\field\frame
                        word :@KernelLmx Names\arena_slot\lookup(arena lines + at)
                        sides :@KernelLmx (cast: (@KernelLmx) lines[at])
                        if: word != 0 && Printer\arena_name\composite(arena word) = 0 && Printer\arena_name_word\equals(arena word ":=") != 0
                            if: length(sides) = 2U && Names\arena_slot\lookup(arena (cast: (@@) sides\storage)) = name
                                value :@@ (cast: (@@) sides\storage) + 1U
                                if: value@ != 0 && Records\value\type_of((cast: (@byte) value@)) != Types\arena_to_ref_lmx\structure(arena) && Records\value\type_of((cast: (@byte) value@)) != Types\arena_to_ref_lmx\name(arena)
                                    return: value
                        else:
                            under :@@ Interpreter\arena_level_name_to_ref_ref\line(arena sides name)
                            if: under != 0
                                return: under
                    at := at + 1U
                return: 0
        ---
        # whether the cell at slot is a `context:` block
        arena_slot_to_int_context:
'''),
(r'''                return: (cast: (int) (word != 0 && Printer\arena_name_word\equals(arena word "context") != 0))
''',r'''                return: (cast: (int) (word != 0 && Printer\arena_name_word\equals(arena word "context") != 0))
            # whether it is a block headed by a TYPE of the system or by `@`
            typed:
                if: Printer\arena_place\field(arena slot) != Printer\field\frame
                    return: 0
                word :@KernelLmx Names\arena_slot\lookup(arena slot)
                if: word = 0 || Printer\arena_name\composite(arena word) != 0 || length(word) = 0U
                    return: 0
                if: ((cast: (@char) word\storage))[0] = '@'
                    return: 1
                return: (cast: (int) (Types\arena_bytes_description\get(arena (cast: (@char) word\storage) length(word)) != 0))
'''),
(r'''                    made\blocks[at] := (cast: (int) (Interpreter\arena_slot_to_int_context\block(arena cells + at) != 0))
''',r'''                    made\blocks[at] := (cast: (int) (Interpreter\arena_slot_to_int_context\block(arena cells + at) != 0))
                    if: made\blocks[at] = 0 && Interpreter\arena_slot_to_int_context\typed(arena cells + at) != 0
                        made\blocks[at] := 2
'''),
(r'''                                    if: outer\blocks[seen] != 0
                                        open := ''',r'''                                    if: outer\blocks[seen] = 2
                                        record := Interpreter\arena_level_name_to_ref_ref\line(arena (cast: (@KernelLmx) held[seen]) label)
                                    if: outer\blocks[seen] = 1
                                        open := '''),
(r'''                                        if: (cast: (@KernelLmx) mine\names[own_at]) = label
''',r'''                                        if: mine\blocks[own_at] = 2 && Interpreter\arena_level_name_to_ref_ref\line(arena (cast: (@KernelLmx) own_cells[own_at]) label) != 0
                                            declares := 1
                                        if: (cast: (@KernelLmx) mine\names[own_at]) = label
'''),
(r'''                        if: Printer\arena_place\field(arena cells + at) = Printer\field\record && Names\arena_slot\lookup(arena cells + at) = name
                            return: cells + at
                        at := at + 1U
                    here := here\parent
                return: 0
            # a declaration of a level above that stands AS WRITTEN''',r'''                        if: Printer\arena_place\field(arena cells + at) = Printer\field\record && Names\arena_slot\lookup(arena cells + at) = name
                            return: cells + at
                        at := at + 1U
                    lined_here :@@ Interpreter\arena_level_name_to_ref_ref\lined(arena here name)
                    if: lined_here != 0
                        return: lined_here
                    here := here\parent
                return: 0
            # a declaration of a level above that stands AS WRITTEN'''),
(r'''                    if: wanted >= 0LL && count = 0U
                        return: Interpreter\state_rule_to_int\refuse(state "the occurrence selects no field of that name")
''',r'''                    if: group_head = 0 && count = 0U
                        found := Interpreter\arena_level_name_to_ref_ref\lined(arena base last)
                        if: found != 0
                            count := 1U
                    if: wanted >= 0LL && count = 0U
                        return: Interpreter\state_rule_to_int\refuse(state "the occurrence selects no field of that name")
''')])
edit('interpreter.lm2',[(r'''                            found := cells + at
                            count := count + 1U
                        at := at + 1U
                    ---
                pointed_to :@byte 0
''',r'''                            found := cells + at
                            count := count + 1U
                        at := at + 1U
                    if: count = 0U
                        found := Interpreter\arena_level_name_to_ref_ref\lined(arena base last)
                        if: found != 0
                            count := 1U
                    ---
                pointed_to :@byte 0
''')])
# … and such a value stands in the inputs of a method, `int: total := 0` of its own group: a record of a TYPE is loaded, as a named one is
edit('interpreter.lm2',[(r'''                        if: literal\family = Types\arena_to_ref_lmx\characters(arena)
                            return: Interpreter\state_record_value_to_int\loaded(state held answer)
                        Fold\list_slot_value_to_int\known(state\list slot answer)
''',r'''                        of_held :@KernelLmx Records\value\type_of(held)
                        if: literal\family = Types\arena_to_ref_lmx\characters(arena) || Types\arena_type_to_ref_lmx\system_name(arena of_held) != 0 || (literal\family = Types\arena_to_ref_lmx\pointer(arena) && of_held != Types\arena_to_ref_lmx\literal_spelling(arena))
                            return: Interpreter\state_record_value_to_int\loaded(state held answer)
                        Fold\list_slot_value_to_int\known(state\list slot answer)
''')])
