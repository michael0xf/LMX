# apply.py KERNELFOLDER: the first program of the book (html/language.en.md:20-36): a place that holds a method is called by its bare name, and the method takes what it needs of the levels around it
# (over kernel 221, 18faae8e54, after ../view-methods/apply.py and ../block-values/apply.py). Exact lines, each once.
import sys
D=sys.argv[1]+'/'
def edit(f,pairs):
    t=open(D+f,encoding='utf-8').read()
    for a,b in pairs:
        if t.count(a)!=1: sys.exit('%s: %d times: %s'%(f,t.count(a),a[:120]))
        t=t.replace(a,b)
    open(D+f,'w',encoding='utf-8').write(t)
edit('layout.lm2',[(r'''            called_field :@@
''',r'''            called_field :@@
            # 1 where that place is named by its bare name, `first(value)`: an input of the group or a place of a level above, whose value now is what is called
            called_bare :int
'''),
(r'''            code_from :size_t, code_to :size_t
''',r'''            code_from :size_t, code_to :size_t
            # the functions, among those that a field was completed with, that take places of the levels around them: a chain of two words {function, next}. Only a call that hands those places may jump
            # there (kernel/native_rows.lm2 standing)
            code_hidden :@
''')])
edit('arena.lm2',[(r'''                arena\code_to := 0U
''',r'''                arena\code_to := 0U
                arena\code_hidden := 0
''')])
# the field of such a method holds its function too: it is what the place is compared with
edit('interpreter.lm2',[(r'''                if: row\takes != 4U
                    return: 0
                return: row\entry
''',r'''                if: row\takes != 4U && (row\takes & 2U) = 0U
                    return: 0
                return: row\entry
            # 1 where that function takes places of the levels around the method
            hidden:
                held :@KernelLmx Tables\arena_key\native(arena method)
                if: held = 0 || Records\value\type_of((cast: (@byte) held)) != Types\arena_to_ref_lmx\structure(arena) || length(held) != 1U
                    return: 0
                cells :@@ (cast: (@@) held\storage)
                its_label :@KernelLmx Names\arena_slot\lookup(arena cells)
                if: its_label = 0 || Printer\arena_name_word\equals(arena its_label "row") = 0
                    return: 0
                number :size_t ((cast: (@size_t) cells[0]))@
                kernel_count :size_t ((cast: (@size_t) c.lm_native_row_count))@
                rows :@KernelNativeRow (cast: (@KernelNativeRow) c.lm_native_rows)
                if: number >= kernel_count
                    number := number - kernel_count
                    if: number >= ((cast: (@size_t) c.lm_program_row_count))@
                        return: 0
                    rows := (cast: (@KernelNativeRow) c.lm_program_rows)
                if: (((rows + number)\takes) & 2U) = 0U
                    return: 0
                return: (rows + number)\entry
''')])
edit('native_rows.lm2',[(r'''                    if: code != 0
                        place[0] := code
''',r'''                    if: code != 0
                        if: Interpreter\arena_method_to_ref\hidden(arena (cast: (@KernelLmx) place[0])) = code
                            known :@@ (cast: (@@) Arena\arena_count_alignment\allocate(arena, 2U * sizeof(@), sys.alignof(@)))
                            if: known = 0
                                Platform\no_local_memory\end()
                            known[0] := code
                            known[1] := arena\code_hidden
                            arena\code_hidden := (cast: (@) known)
                        place[0] := code
'''),
(r'''                arena :@KernelArena Thread\item_to_ref_KernelArena\arena(Thread\ref_lmx\current())
                # inside the functions of the program: code, by two comparisons; anything else is asked of the arena
''',r'''                arena :@KernelArena Thread\item_to_ref_KernelArena\arena(Thread\ref_lmx\current())
                hidden_link :@@ 0
                if: arena != 0
                    hidden_link := (cast: (@@) arena\code_hidden)
                while: hidden_link != 0
                    if: hidden_link[0] = address
                        Platform\text\abort("a call through a place that holds a method which takes places of the levels around it, where the call does not know them, is not written yet for compiled code")
                    hidden_link := (cast: (@@) hidden_link[1])
                # inside the functions of the program: code, by two comparisons; anything else is asked of the arena
''')])
edit('unit.lm2',[(r'''                state\called_field := 0
''',r'''                state\called_field := 0
                state\called_bare := 0
''')])
edit('walk.lm2',[
# the callee by the bare name of such a place: the nearest that the name has, an input of the group or a field of a level above
(r'''                if: state\named != 1
                    state\wanted := name
                    state\found := 0
                    seen_variable :int Walk\state_to_int\find(state)
''',r'''                bare_place :int 0
                if: state\named != 1 && state\flat != 0 && chosen = 0 && group = state\group && out\view = 0 && field_cell = 0
                    aimed_bare :@KernelLmx Walk\state_name_cell_owner_to_ref_lmx\bare(state name @field_cell @field_owner)
                    if: aimed_bare != 0
                        callee := aimed_bare
                        chosen := aimed_bare
                        field_shape := 0
                        field_method := aimed_bare
                        group := Walk\method_group_to_ref_lmx\of(state aimed_bare)
                        bare_place := 1
                    if: bare_place != 0
                        state\named := 1
                if: state\named != 1
                    state\wanted := name
                    state\found := 0
                    seen_variable :int Walk\state_to_int\find(state)
'''),
(r'''                state\called_field := field_cell
                state\called_owner := field_owner
''',r'''                state\called_field := field_cell
                state\called_bare := bare_place
                state\called_owner := field_owner
'''),
(r'''                    written :@KernelLmx state\callee
                    state\called_field := 0
''',r'''                    written :@KernelLmx state\callee
                    state\called_field := 0
                    by_name :int state\called_bare
                    state\called_bare := 0
'''),
(r'''                    size_t: written_at := 1U, handed := 0U, open := 0U
''',r'''                    size_t: written_at := 1U, handed := 0U, open := 0U, inputs_end := 0U
'''),
(r'''                            if: one = ',' && open = 0U
                                handed := handed + 1U
                        written_at := written_at + 1U
                    if: handed != state\field_inputs[number]
''',r'''                            if: one = ',' && open = 0U
                                if: handed = state\field_inputs[number]
                                    inputs_end := written_at
                                handed := handed + 1U
                        written_at := written_at + 1U
                    # THE METHOD TAKES PLACES OF THE LEVELS AROUND IT: where the place still holds the method written in its declaration, the call is the direct call of it, with all that a direct call hands;
                    # another method goes the way of every field call, with the inputs alone: `(first = remember ? remember(value, lm_last) : lm_field_0\call(first, value))`
                    direct :int 0
                    if: handed > state\field_inputs[number] && field_shape = 0 && Walk\state_holder_to_int_faults\any(state Walk\method_group_to_ref_lmx\of(state written)) = 0
                        direct := 1
                        if: state\field_inputs[number] = 0U
                            inputs_end := 1U
                        placed_text :@LowerText LowerOut\to_ref_text\new()
                        scratch :@LowerText LowerOut\to_ref_text\new()
                        if: placed_text = 0 || scratch = 0
                            return: 2
                        first_placed :int Walk\state_slot_cell_model_owner_named_text_to_int\placed(state slot field_cell field_model field_owner by_name placed_text)
                        if: first_placed != 0
                            return: first_placed
                        state\callee := written
                        if: LowerOut\text_word_to_int\add(text "((") != 0 || LowerOut\text_bytes_count_to_int\add(text placed_text\bytes placed_text\used) != 0 || LowerOut\text_word_to_int\add(text " = (cast: (@) ") != 0
                            return: 2
                        if: Walk\state_slot_text_to_int\named_path(state 0 scratch) != 0
                            return: 2
                        plain :size_t 0U
                        while: plain < scratch\used && scratch\bytes[plain] != '\001'
                            plain := plain + 1U
                        if: LowerOut\text_bytes_count_to_int\add(text scratch\bytes plain) != 0 || LowerOut\text_word_to_int\add(text ")) ? (") != 0 || LowerOut\text_bytes_count_to_int\add(text scratch\bytes scratch\used) != 0
                            return: 2
                        if: LowerOut\text_bytes_count_to_int\add(text given\bytes given\used) != 0 || LowerOut\text_word_to_int\add(text ") : (") != 0
                            return: 2
                        LowerOut\text_to_int\release(placed_text)
                        LowerOut\text_to_int\release(scratch)
                        given\used := inputs_end
                        if: LowerOut\text_char_to_int\put(given ')') != 0
                            return: 2
                    if: direct = 0 && handed != state\field_inputs[number]
'''),
(r'''                    placed :int 0
                    if: field_model != 0
                        # the place is that of the Structure the pointer points at now
                        if: length(holder) != 2U
                            return: Walk\state_form_to_int\note(state "a call through a field behind a pointer that stands deeper in a path" 0)
                        placed := Walk\state_slot_owner_text_to_int\pointed_field(state slot field_model text)
                    else:
                        placed := Walk\state_owner_leaf_text_to_int\graph_place(state field_owner field_cell text)
                    if: placed != 0
''',r'''                    placed :int Walk\state_slot_cell_model_owner_named_text_to_int\placed(state slot field_cell field_model field_owner by_name text)
                    if: placed != 0
'''),
(r'''                    if: LowerOut\text_bytes_count_to_int\add(text given\bytes + 1U given\used - 1U) != 0
                        return: 2
                    LowerOut\text_to_int\release(given)
''',r'''                    if: LowerOut\text_bytes_count_to_int\add(text given\bytes + 1U given\used - 1U) != 0
                        return: 2
                    if: direct != 0 && LowerOut\text_word_to_int\add(text "))") != 0
                        return: 2
                    LowerOut\text_to_int\release(given)
'''),
(r'''                    text_seen :int Walk\state_to_int\find(state)
''',r'''                    if: state\flat != 0
                        bare_cell :@@ 0
                        bare_owner :@KernelLmx 0
                        if: Walk\state_name_cell_owner_to_ref_lmx\bare(state name @bare_cell @bare_owner) != 0
                            state\wanted := name
                            return: called()
                        state\wanted := name
                        state\found := 0
                    text_seen :int Walk\state_to_int\find(state)
'''),
(r'''        state_method_number_to_int:
''',r'''        state_name_cell_owner_to_ref_lmx:
            state :@WalkState
            name :@KernelLmx
            cell :@@@
            owner :@@KernelLmx
            return: @KernelLmx
            # the method written in the declaration of the nearest place called name, an input of the group or a field of a level above it (`first :@ @remember`, `first := @remember` under `@:`); 0 where the
            # name is none such, a local of the method and a place of the root among them. The counts of the walk stay as they were
            bare:
                cell@ := 0
                kept_named :int state\named
                kept_found :@KernelLmx state\found
                nearest :c.NameHit sys.c\zero(c.NameHit)
                state\wanted := name
                state\found := 0
                seen :int Walk\state_into_to_int\find(state @nearest)
                method :@KernelLmx 0
                if: (seen = 1 || seen = 2) && nearest\cell != 0 && nearest\owner != 0
                    level :@KernelLmx state\group
                    while: level != 0 && level != nearest\owner
                        level := level\parent
                    if: level != 0 && level\parent != 0
                        method := Walk\state_holder_name_cell_to_ref_lmx\aimed(state level name cell)
                        if: method != 0 && (cell@ != nearest\cell || state\called_shape != 0)
                            method := 0
                        owner@ := level
                if: method = 0
                    cell@ := 0
                state\called_shape := 0
                state\wanted := name
                state\found := kept_found
                state\named := kept_named
                return: method
        ---
        state_slot_cell_model_owner_named_text_to_int:
            state :@WalkState
            slot :@@
            cell :@@
            model :@KernelLmx
            owner :@KernelLmx
            # 1 where the call names the place by its bare name
            named :int
            text :@LowerText
            return: int
            # the value of the place whose method is called: an input of the group by its name, a place of a level above by its hidden formal, else the field of the graph, of the Structure that is named or
            # of the one that a pointer points at now
            placed:
                arena :@KernelArena state\arena
                state\graph_type := Types\arena_to_ref_lmx\pointer(arena)
                if: named != 0
                    name :@KernelLmx Names\arena_slot\lookup(arena cell)
                    if: name != 0 && Printer\arena_name_word\equals(arena name ":=") != 0
                        name := Names\arena_slot\lookup(arena (cast: (@@) (cast: (@KernelLmx) cell@)\storage))
                    if: owner = state\group
                        return: LowerOut\text_name_to_int\add(text name) * 2
                    if: LowerOut\text_word_to_int\add(text "lm_") != 0 || LowerOut\text_lmx_to_int\add(text name) != 0 || LowerOut\text_word_to_int\add(text "[0]") != 0
                        return: 2
                    return: 0
                if: model != 0
                    if: length((cast: (@KernelLmx) slot@)) != 2U
                        return: Walk\state_form_to_int\note(state "a call through a field behind a pointer that stands deeper in a path" 0)
                    return: Walk\state_slot_owner_text_to_int\pointed_field(state slot model text)
                return: Walk\state_owner_leaf_text_to_int\graph_place(state owner cell text)
        ---
        state_method_number_to_int:
''')])
# the header of a group is made of its declarations: a bare `@` that holds the address of a method is shown there as the null pointer, as a pointer to a Model is; its value is read from the graph at run
edit('unit.lm2',[(r'''                            if: Printer\arena_value_to_int\written(arena pointed) != 0 && Walk\state_model_to_ref_lmx\of_type(state Records\value\type_of(pointed) 0) != 0
''',r'''                            if: Printer\arena_value_to_int\written(arena pointed) != 0 && (Records\value\type_of(pointed) = Types\arena_to_ref_lmx\pointer(arena) || Walk\state_model_to_ref_lmx\of_type(state Records\value\type_of(pointed) 0) != 0)
''')])
# a method of no result is told by what it does: `total += value` acts as `last := value` does
edit('builder.lm2',[(r'''                        if: verb != 0 && (Printer\arena_name_word\equals(arena verb ":=") != 0 || CDoor\arena_name_to_int\door(arena verb) != 0)
''',r'''                        if: verb != 0 && (Walk\lmx_text_to_int\among(verb ":= += -= *= /= %= &= |= ^= <<= >>= **= ++ --") != 0 || CDoor\arena_name_to_int\door(arena verb) != 0)
''')])

# THE BLOCK OF THE BOOK, `@:` over `first := @remember`: each value under a bare `@` that is the address of a path is built as the value of `first :@ @remember` is; the record stands where the value stood
src=open(D+'builder.lm2',encoding='utf-8').read()
start=src.index("            aimed:\n"); start=src.index("                # the code of a method computes its own values, and the translator writes them: only DATA takes the finished record\n",start)
stop=src.index("                slot@ := (cast: (@) record)\n                return: Names\\arena_slot_record\\rename(arena slot declared)\n",start); stop=src.index("\n",src.index("return: Names",stop))+1
tail=src[start:stop]
RENAME="return: Names\\arena_slot_record\\rename(arena slot declared)"
if tail.count(RENAME)!=2: sys.exit('builder.lm2: the tail of aimed is another one')
made=''
for line in tail.split('\n')[:-1]:
    if line.strip()==RENAME:
        pad=line[:len(line)-len(line.lstrip())]
        made+=pad+'if: declared = 0\n'+pad+'    return: 0\n'
    made+=line+'\n'
HEAD="        arena_structure_at_to_int:\n"
if src.count(HEAD)!=1: sys.exit('builder.lm2: arena_structure_at_to_int')
src=src[:start]+"""                return: Builder\\arena_structure_at_word_bare_over_slot_declared_to_int\\made(arena structure at word bare over slot declared)
            # the values of a block headed by a bare `@`, `@:` over `first := @remember`, in a Structure that is DATA
            blocked:
                block_slot :@@ (cast: (@@) structure\\storage) + at
                if: structure\\parent = 0 || Records\\value\\type_of((cast: (@byte) block_slot@)) != Types\\arena_to_ref_lmx\\structure(arena) || Printer\\arena_place\\field(arena block_slot) != Printer\\field\\frame
                    return: 0
                head :@KernelLmx Names\\arena_slot\\lookup(arena block_slot)
                if: head = 0 || Printer\\arena_name_word\\equals(arena head "@") = 0
                    return: 0
                block :@KernelLmx (cast: (@KernelLmx) block_slot@)
                lines :@@ (cast: (@@) block\\storage)
                line :size_t 0U
                while: line < length(block)
                    here :@@ lines + line
                    line := line + 1U
                    if: Printer\\arena_place\\field(arena here) != Printer\\field\\frame || Printer\\arena_name_word\\equals(arena Names\\arena_slot\\lookup(arena here) ":=") = 0
                        continue
                    sides :@KernelLmx (cast: (@KernelLmx) here@)
                    two :@@ (cast: (@@) sides\\storage)
                    if: length(sides) != 2U || Printer\\arena_place\\field(arena two) != Printer\\field\\atom || Printer\\arena_place\\field(arena two + 1U) != Printer\\field\\frame
                        continue
                    if: Printer\\arena_name_word\\equals(arena Names\\arena_slot\\lookup(arena two + 1U) "@") = 0 || length((cast: (@KernelLmx) two[1])) != 1U
                        continue
                    if: Builder\\arena_structure_at_word_bare_over_slot_declared_to_int\\made(arena structure at 0 1 (cast: (@KernelLmx) two[1]) two + 1U 0) != 0
                        return: 1
                return: 0
"""+src[stop:]
src=src.replace(HEAD,"""        arena_structure_at_word_bare_over_slot_declared_to_int:
            arena :@KernelArena
            structure :@KernelLmx
            at :size_t
            word :@KernelLmx
            bare :int
            over :@KernelLmx
            slot :@@
            declared :@KernelLmx
            return: int
            # the record of the address `@path` (over is the Frame `@`), declared in the cell at of structure, put into slot under the name declared, or under none; the TYPE is `@word`, or the bare `@`. 0,
            # or 1 where memory is short
            made:
                marks :size_t 1U
"""+made+"        ---\n"+HEAD)
open(D+'builder.lm2','w',encoding='utf-8').write(src)
edit('builder.lm2',[(r'''                            failed := Builder\arena_structure_at_to_int\aimed(arena at declared_at)
''',r'''                            failed := Builder\arena_structure_at_to_int\aimed(arena at declared_at)
                        if: failed = 0
                            failed := Builder\arena_structure_at_to_int\blocked(arena at declared_at)
''')])
edit('walk.lm2',[(r'''                if: Printer\arena_place\field(arena met\cell) != Printer\field\record
                    return: 0
                value :@byte (cast: (@byte) (met\cell)@)
''',r'''                its_cell :@@ met\cell
                # in a block, `@:` over `first := @remember`, the record is the right side of the line
                if: Printer\arena_place\field(arena its_cell) = Printer\field\frame && Printer\arena_name_word\equals(arena Names\arena_slot\lookup(arena its_cell) ":=") != 0
                    line_of :@KernelLmx (cast: (@KernelLmx) its_cell@)
                    if: length(line_of) != 2U
                        return: 0
                    its_cell := (cast: (@@) line_of\storage) + 1U
                    value_in_line :@byte (cast: (@byte) its_cell@)
                    if: value_in_line = 0 || Records\value\type_of(value_in_line) != Types\arena_to_ref_lmx\pointer(arena)
                        return: 0
                else: if: Printer\arena_place\field(arena its_cell) != Printer\field\record
                    return: 0
                value :@byte (cast: (@byte) its_cell@)
''')])
# … and in the header of a group such a block is shown with null pointers
edit('unit.lm2',[(r'''                        if: Printer\arena_place\field(arena slots + at) = Printer\field\record
                            pointed :@byte''',r'''                        if: Printer\arena_place\field(arena slots + at) = Printer\field\frame && Printer\arena_name_word\equals(arena Names\arena_slot\lookup(arena slots + at) "@") != 0
                            shown :@KernelLmx Unit\arena_block_to_ref_lmx\nulled(arena (cast: (@KernelLmx) slots[at]))
                            if: shown = 0
                                return: 0
                            held[count] := (cast: (@) shown)
                            if: Names\arena_slot_record\rename(arena held + count Names\arena_slot\lookup(arena slots + at)) != 0
                                return: 0
                        if: Printer\arena_place\field(arena slots + at) = Printer\field\record
                            pointed :@byte'''),
(r'''        state_holder_to_ref_lmx:
            state :@WalkState
            holder :@KernelLmx
            return: @KernelLmx
''',r'''        arena_block_to_ref_lmx:
            arena :@KernelArena
            block :@KernelLmx
            return: @KernelLmx
            # a copy of the block `@:` whose lines hold the null pointer in place of a finished address; 0 where memory is short
            nulled:
                made :@KernelLmx Graph\arena_parent_count\create(arena 0 length(block))
                if: made = 0
                    return: 0
                size_t: at := 0U
                from :@@ (cast: (@@) block\storage)
                into :@@ (cast: (@@) made\storage)
                while: at < length(block)
                    into[at] := from[at]
                    label :@KernelLmx Names\arena_slot\lookup(arena from + at)
                    if: Printer\arena_place\field(arena from + at) = Printer\field\frame && Printer\arena_name_word\equals(arena label ":=") != 0 && length((cast: (@KernelLmx) from[at])) = 2U
                        sides :@@ (cast: (@@) (cast: (@KernelLmx) from[at])\storage)
                        if: sides[1] != 0 && Records\value\type_of((cast: (@byte) sides[1])) = Types\arena_to_ref_lmx\pointer(arena)
                            line :@KernelLmx Graph\arena_parent_count\create(arena made 2U)
                            nothing :@ 0
                            empty :@byte Records\arena_description_source\write(arena Types\arena_to_ref_lmx\pointer(arena) (cast: (@) @nothing))
                            if: line = 0 || empty = 0
                                return: 0
                            two :@@ (cast: (@@) line\storage)
                            two[0] := sides[0]
                            two[1] := (cast: (@) empty)
                            if: Names\arena_slot_record\rename(arena two Names\arena_slot\lookup(arena sides)) != 0
                                return: 0
                            into[at] := (cast: (@) line)
                    if: label != 0 && Names\arena_slot_record\rename(arena into + at label) != 0
                        return: 0
                    at := at + 1U
                return: made
        ---
        state_holder_to_ref_lmx:
            state :@WalkState
            holder :@KernelLmx
            return: @KernelLmx
''')])
edit('walk.lm2',[(r'''                            return: Walk\state_owner_text_to_int\graph_node(state (cast: (@KernelLmx) (cast: (@@) held_value)@) text)
                        source_text :@KernelLmx''',r'''                            return: Walk\state_owner_text_to_int\graph_node(state (cast: (@KernelLmx) (cast: (@@) held_value)@) text)
                        # so is the address of a method under a bare `@`: where the Thread has no graph of the program, there is none
                        if: Records\value\type_of(held_value) = Types\arena_to_ref_lmx\pointer(arena)
                            return: LowerOut\text_char_to_int\put(text '0') * 2
                        source_text :@KernelLmx'''),
(r'''                        if: side_field = Printer\field\literal || side_field = Printer\field\record
''',r'''                        right_side :@byte (cast: (@byte) ((cast: (@@) pair\storage))[1])
                        if: right_side != 0 && Records\value\type_of(right_side) = Types\arena_to_ref_lmx\pointer(arena)
                            return: LowerOut\text_char_to_int\put(text '0') * 2
                        if: side_field = Printer\field\literal || side_field = Printer\field\record
''')])

# a block of one line, `@:` over `first := @remember` alone, is headed by the `@`: a run of `@` ends where the one cell under it is an assignment. Every reader of such a run (seven)
import re
runs=0
for f in ('walk.lm2','unit.lm2'):
    src=open(D+f,encoding='utf-8').read()
    lines=src.split('\n')
    for k,l in enumerate(lines):
        if l.lstrip().startswith('while:') and 'state\\ops\\address' in l and 'length(block) = 1U' in l:
            if l.count('length(block) = 1U')!=1: sys.exit(f+': a run of @ is another one')
            lines[k]=l.replace('length(block) = 1U','length(block) = 1U && Walk\\arena_node_to_int\\assigning(state\\arena block) = 0'); runs+=1
    open(D+f,'w',encoding='utf-8').write('\n'.join(lines))
if runs!=7: sys.exit('runs of @: %d, not 7'%runs)
edit('walk.lm2',[(r'''        state_name_cell_owner_to_ref_lmx:
''',r'''        arena_node_to_int:
            arena :@KernelArena
            node :@KernelLmx
            return: int
            # 1 where the first cell of node is an assignment, `first := @remember`
            assigning:
                if: length(node) = 0U
                    return: 0
                first_cell :@@ (cast: (@@) node\storage)
                line_head :@KernelLmx Names\arena_slot\lookup(arena first_cell)
                return: (cast: (int) (line_head != 0 && Printer\arena_place\field(arena first_cell) = Printer\field\frame && Printer\arena_name\composite(arena line_head) = 0 && Printer\arena_name_word\equals(arena line_head ":=") != 0))
        ---
        state_name_cell_owner_to_ref_lmx:
''')])
# THE INTERPRETER: a method called by the bare name of a place that holds it, `first(value)`: what the place holds now is called, the labels are those of the method written in the declaration; and the finished
# value of a line of a block in the data of the method's own group is its place's value, as of a single declaration
edit('interpreter.lm2',[(r'''                    if: labels != 0
                        standing :int Interpreter\state_from_found_to_int\needed(state state\frame held_at)
''',r'''                    if: labels = 0 && held_at != 0 && held_at@ != 0 && Records\value\type_of((cast: (@byte) held_at@)) = Types\arena_to_ref_lmx\pointer(arena)
                        bare_source :@@ Interpreter\state_name_to_ref_ref\declared_in_graph(state word)
                        bare_declared :@KernelLmx 0
                        if: bare_source != 0 && bare_source@ != 0
                            bare_declared := NativeRows\arena_address_to_ref_lmx\declared(arena bare_source@)
                        if: bare_declared != 0
                            bare_ready :int Interpreter\state_from_found_to_int\needed(state state\frame held_at)
                            if: bare_ready != Interpreter\flows\next
                                return: bare_ready
                            bare_address :@byte (cast: (@byte) ((cast: (@@) held_at@))[0])
                            if: bare_address = 0
                                return: Interpreter\state_rule_to_int\refuse(state "a call through a field that holds no method")
                            if: Arena\arena_address\held_value(arena bare_address) != 0
                                if: Records\value\type_of(bare_address) = Types\arena_to_ref_lmx\structure(arena)
                                    callee := (cast: (@KernelLmx) bare_address)
                            else:
                                if: Interpreter\arena_method_to_ref\fielded(arena bare_declared) = (cast: (@) bare_address)
                                    callee := bare_declared
                                else:
                                    callee := NativeRows\arena_address_to_ref_lmx\coded(arena (cast: (@) bare_address))
                            if: callee = 0 || callee\parent = 0
                                return: Interpreter\state_rule_to_int\refuse(state "a call through a field of machine code that is no method of this program is not interpreted yet")
                            return: Interpreter\state_callee_actuals_labels_to_int\handed(state callee actuals bare_declared\parent)
                    if: labels != 0
                        standing :int Interpreter\state_from_found_to_int\needed(state state\frame held_at)
'''),
(r'''                        # `name := value` in the block: computed at the call, as the value of a declaration with an expression is
                        if: kind = 0
''',r'''                        line_of :@KernelLmx 0
                        if: Printer\arena_place\field(arena slot) = Printer\field\frame
                            line_of := (cast: (@KernelLmx) slot@)
                        if: kind != 0 && line_of != 0 && length(line_of) = 2U
                            right_side :@byte (cast: (@byte) ((cast: (@@) line_of\storage))[1])
                            if: right_side != 0 && Records\value\type_of(right_side) = kind
                                finished :@byte Records\arena_description_source\write(arena kind (cast: (@) right_side))
                                if: finished = 0
                                    return: Interpreter\flows\memory
                                return: Interpreter\state_slot_name_record_to_int\declare(state slot name finished)
                        # `name := value` in the block: computed at the call, as the value of a declaration with an expression is
                        if: kind = 0
''')])
