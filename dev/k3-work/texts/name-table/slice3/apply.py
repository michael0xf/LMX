# apply.py KERNEL: slice 3 of the tables of the graph, the part that does not wait for slice 2: `native` and `reserves` on the table of pairs (row_table.lm2 of fifth)
# To be laid over dev/k3-work/opus/base231 and fifth's slice 1. Exact text, each place once
import sys,os,re
K=sys.argv[1]
def rd(f): return open(os.path.join(K,f),encoding='utf-8',newline='').read()
def wr(f,s): open(os.path.join(K,f),'w',encoding='utf-8',newline='').write(s)
def ed(f,prs):
    s=rd(f)
    for a,c in prs:
        if s.count(a)!=1: sys.exit('%s: %d places of %r'%(f,s.count(a),a[:90]))
        s=s.replace(a,c)
    wr(f,s)
def body(f,head,indent,new):
    # the method `head:` at that indentation, its comments inside, up to the next line of no greater indentation, is replaced by new
    s=rd(f); m=re.findall(r'(?m)^ {%d}%s:\n(?:(?: {%d,}[^\n]*)?\n)*'%(indent,re.escape(head),indent+1),s)
    if len(m)!=1: sys.exit('%s: %d methods %s'%(f,len(m),head))
    wr(f,s.replace(m[0],new))

# tables.lm2: address of a Structure -> its native descriptor
s=rd('tables.lm2'); i=s.index('                row :@KernelLmx Tables\\arena_key\\native_row(arena key)\n'); j=s.index('                    held_name :@KernelLmx',i)
s=s[:i]+'''                held :@KernelLmx Tables\\arena_key\\native(arena key)
                if: held = 0
                    return: 0
                # a `{row N}` of the table of native code (kernel/native_rows.lm2) stands under the same key and is no body: nothing to carry here
                if: length(held) = 1U && held\\storage != 0
'''+s[j:]
i=s.index('                return: Tables\\row_body\\read(row body)\n'); j=s.index('                if: native = 0 || length(native)',i)
s=s[:i]+'''                return: Tables\\descriptor_body\\read(held body)
            ---
        descriptor_body:
            native :@KernelLmx
            body :@@
            return: int
            read:
                # the body of a native entry
'''+s[j:]
wr('tables.lm2',s)
s=rd('tables.lm2'); i=s.index('        arena_key:\n'); j=s.index('        arena_key_value:\n'); k=s.index('        head_key:\n')
s=s[:i]+'''        arena_key:
            arena :@KernelArena
            key :@
            return: @KernelLmx
            # the native descriptor of the Structure key, 0 where it has none: the word of its pair in the table of the root. What is kept across calls is the descriptor, never the
            # place of the pair, which moves when the table grows
            native:
                if: arena = 0 || arena\\root = 0 || key = 0
                    return: 0
                roots :@KernelRootFields (cast: (@KernelRootFields) arena\\root\\storage)
                found :@@ RowTable\\table_width_key_to_ref_ref\\find((cast: (@KernelLmx) (roots\\native)@) 2U key)
                if: found = 0
                    return: 0
                return: (cast: (@KernelLmx) found@)
        arena_key_value:
            arena :@KernelArena
            key :@
            value :@KernelLmx
            return: int
            # binds the descriptor value to the Structure key, in place of the one it had. 0, or 1 where memory is short
            native:
                if: arena = 0 || arena\\root = 0 || key = 0 || value = 0
                    return: 1
                roots :@KernelRootFields (cast: (@KernelRootFields) arena\\root\\storage)
                table :@KernelLmx (cast: (@KernelLmx) (roots\\native)@)
                if: table = 0
                    table := RowTable\\arena_kind_parent_next_width_room_to_ref_lmx\\made(arena Types\\arena_to_ref_lmx\\pointer_array(arena) arena\\root 0 2U 16U)
                    if: table = 0
                        return: 1
                    (roots\\native)@ := (cast: (@) table)
                if: RowTable\\arena_table_width_key_word_to_int\\put(arena table 2U key (cast: (@) value)) != 0
                    return: 1
                # the descriptor that the context of the Thread keeps for its graph is asked again (kernel/thread.lm2 body_row)
                if: arena\\context != 0
                    arena\\context\\graph := 0
                return: 0
'''+s[k:]
wr('tables.lm2',s)

# native_rows.lm2: the method of a machine code, by the descriptors of the program's table and of the kernel's behind it
ed('native_rows.lm2',[('''                bound :@KernelLmx (cast: (@KernelLmx) (roots\\native)@)
                while: bound != 0
                    fields :@KernelAssociationFields (cast: (@KernelAssociationFields) bound\\storage)
                    held :@KernelLmx (cast: (@KernelLmx) fields\\value)
                    if: held != 0 && length(held) = 1U && held\\storage != 0
                        cells :@@ (cast: (@@) held\\storage)
                        label :@KernelLmx Names\\arena_slot\\lookup(arena cells)
                        if: label != 0 && Printer\\arena_name_word\\equals(arena label "row") != 0 && ((cast: (@size_t) cells[0]))@ = found
                            return: (cast: (@KernelLmx) (fields\\key)@)
                    bound := (cast: (@KernelLmx) (fields\\next)@)
''','''                table :@KernelLmx (cast: (@KernelLmx) (roots\\native)@)
                while: table != 0
                    size_t: place := 0U, places := RowTable\\table_width_to_size_t\\capacity(table 2U)
                    while: place < places
                        pair :@@ RowTable\\table_width_row_column_to_ref_ref\\cell(table 2U place 0U)
                        held :@KernelLmx 0
                        if: pair[0] != 0
                            held := (cast: (@KernelLmx) pair[1])
                        if: held != 0 && length(held) = 1U && held\\storage != 0
                            cells :@@ (cast: (@@) held\\storage)
                            label :@KernelLmx Names\\arena_slot\\lookup(arena cells)
                            if: label != 0 && Printer\\arena_name_word\\equals(arena label "row") != 0 && ((cast: (@size_t) cells[0]))@ = found
                                return: (cast: (@KernelLmx) pair[0])
                        place := place + 1U
                    behind :@KernelLmx 0
                    if: length(table) > 2U
                        behind := (cast: (@KernelLmx) ((cast: (@@) table\\storage))[2])
                    table := behind
''')])

# thread.lm2, calls.lm2: the context keeps the descriptor of the graph's body, and a new binding clears it (tables.lm2)
ed('thread.lm2',[('''                roots :@KernelRootFields (cast: (@KernelRootFields) arena\\root\\storage)
                if: context\\graph = graph && (context\\row != 0 || context\\table = (roots\\native)@)
                    return: context\\row
                context\\graph := graph
                context\\row := Tables\\arena_key\\native_row(arena graph)
                context\\table := (roots\\native)@
                return: context\\row
''','''                if: context\\graph = graph
                    return: context\\descriptor
                context\\graph := graph
                context\\descriptor := Tables\\arena_key\\native(arena graph)
                return: context\\descriptor
''')])
ed('layout.lm2',[('''            graph :@KernelLmx, row :@KernelLmx
            table :@
''','''            # the graph whose body was asked last and its native descriptor, 0 where it has none; graph is 0 where the answer is to be asked again
            graph :@KernelLmx, descriptor :@KernelLmx
''')])
s=rd('calls.lm2'); n=s.count('arena_graph_row_result'); s=s.replace('arena_graph_row_result','arena_graph_descriptor_result'); wr('calls.lm2',s)
s=rd('thread.lm2'); s=s.replace('arena_graph_row_result','arena_graph_descriptor_result'); wr('thread.lm2',s)
ed('calls.lm2',[('''            @KernelLmx: graph row
            result :@int
''','''            @KernelLmx: graph descriptor
            result :@int
'''),
('''                if: row = 0
                    if: length(graph) = 0U
''','''                if: descriptor = 0
                    if: length(graph) = 0U
'''),
('Tables\\row_body\\read(row @body_value)','Tables\\descriptor_body\\read(descriptor @body_value)'),
('Tables\\arena_key\\native_row(arena graph)','Tables\\arena_key\\native(arena graph)')])

# arrays.lm2: Array -> the capacity of its storage; the word of a pair is the number itself
s=rd('arrays.lm2')
i=s.index('                row :@KernelLmx (cast: (@KernelLmx) (roots\\reserves)@)\n                while: row != 0\n                    fields :@KernelReserveFields (cast: (@KernelReserveFields) row\\storage)\n                    if: (fields\\key)@ = item\n                        return: fields\\capacity\n')
j=s.index('                return: 0\n',i)
s=s[:i]+'''                return: (cast: (@size_t) RowTable\\table_width_key_to_ref_ref\\find((cast: (@KernelLmx) (roots\\reserves)@) 2U (cast: (@) item)))
'''+s[j+len('                return: 0\n'):]
i=s.index('                previous :@@ roots\\reserves\n'); j=s.index('                (roots\\reserves)@ := row\n',i)+len('                (roots\\reserves)@ := row\n')
s=s[:i]+'''                table :@KernelLmx (cast: (@KernelLmx) (roots\\reserves)@)
                # no reserve: the pair goes, where there was one
                if: capacity <= count
                    return: RowTable\\arena_table_width_key_to_int\\remove(arena table 2U (cast: (@) item))
                if: table = 0
                    # both words of a row are numbers: the address of the Array and its capacity; the cells are `size_t`
                    of_pointers :@KernelTypeFields (cast: (@KernelTypeFields) Types\\arena_to_ref_lmx\\pointer_array(arena)\\storage)
                    numbers :@KernelLmx Types\\arena_element_axes\\intern(arena Types\\arena_to_ref_lmx\\size(arena) (cast: (@KernelLmx) (of_pointers\\axes)@))
                    if: numbers = 0
                        return: 1
                    table := RowTable\\arena_kind_parent_next_width_room_to_ref_lmx\\made(arena numbers arena\\root 0 2U 8U)
                    if: table = 0
                        return: 1
                    (roots\\reserves)@ := (cast: (@) table)
                return: RowTable\\arena_table_width_key_word_to_int\\put(arena table 2U (cast: (@) item) (cast: (@) (cast: (uintptr_t) capacity)))
'''+s[j:].replace('                return: 0\n','',1)
wr('arrays.lm2',s)
# modifiers.lm2: a set of marked addresses (lmx-dev/redesign/astra/01-LMX-rules.ru.md :120) is a table whose row is one address; head holds the table
s=rd('modifiers.lm2'); i=s.index('                return: Tables\\head_key\\find(head address) != 0\n')
s=s[:i]+'''                if: head = 0 || address = 0
                    return: 0
                return: RowTable\\table_width_key_to_ref_ref\\find((cast: (@KernelLmx) head@) 1U address) != 0
'''+s[i+len('                return: Tables\\head_key\\find(head address) != 0\n'):]
i=s.index('                if: Tables\\head_key\\find(head address) != 0\n                    return: 0\n'); j=s.index('            remove:\n',i); k=s.index('        ---\n',j)
s=s[:i]+'''                table :@KernelLmx (cast: (@KernelLmx) head@)
                if: table = 0
                    table := RowTable\\arena_kind_parent_next_width_room_to_ref_lmx\\made(arena Types\\arena_to_ref_lmx\\pointer_array(arena) arena\\root 0 1U 8U)
                    if: table = 0
                        return: 1
                    head@ := (cast: (@) table)
                return: RowTable\\arena_table_width_key_word_to_int\\put(arena table 1U address 0)
            remove:
                if: head = 0 || address = 0
                    return: 1
                return: RowTable\\arena_table_width_key_to_int\\remove(arena (cast: (@KernelLmx) head@) 1U address)
'''+s[k:]
wr('modifiers.lm2',s)

def cut(f,a,b,new,keep=True):
    # the text from the first a up to b (b itself stays) is replaced by new
    s=rd(f)
    if s.count(a)!=1: sys.exit('%s: %d places of %r'%(f,s.count(a),a[:90]))
    i=s.index(a); j=s.index(b,i+len(a)); wr(f,s[:i]+new+s[j:])

# THE TAIL, over fifth's apply_names.py: the kernel's sealed table of `native`, the collection, the transfer, the join, the checkpoint
# stub.lm2: the kernel's table is made inside the run with room for every row of native code; the program's stands before it
ed('stub.lm2',[('''                    older_native :@ (roots\\native)@
''','''                    older_native :@KernelLmx (cast: (@KernelLmx) (roots\\native)@)
                    kernel_rows :size_t ((cast: (@size_t) c.lm_native_row_count))@
                    (roots\\native)@ := (cast: (@) RowTable\\arena_kind_parent_next_width_room_to_ref_lmx\\made(arena Types\\arena_to_ref_lmx\\pointer_array(arena) arena\\root 0 2U kernel_rows))
                    Tables\\arena_donor_to_int\\joined(arena older_native)
'''),
('''                    Retention\\arena_to_int\\close(arena)
                    if: (roots\\native)@ != older_native
                        arena\\natives_sealed := (roots\\native)@
                        arena\\natives_older := older_native
                        (roots\\native_index)@ := 0
''','''                    sealed_native :@KernelLmx (cast: (@KernelLmx) (roots\\native)@)
                    Retention\\arena_to_int\\close(arena)
                    if: sealed_native != 0
                        arena\\natives_sealed := (cast: (@) sealed_native)
                        (roots\\native)@ := (cast: (@) RowTable\\arena_kind_parent_next_width_room_to_ref_lmx\\made(arena Types\\arena_to_ref_lmx\\pointer_array(arena) arena\\root sealed_native 2U 16U))
                        if: (roots\\native)@ = 0
                            kernel := 0
''')])
# tables.lm2: a donor's pairs are bound in the table of the arena
s=rd('tables.lm2'); i=s.index('        head_key:\n')
s=s[:i]+'''        arena_donor_to_int:
            arena :@KernelArena
            donor :@KernelLmx
            return: int
            # the native descriptors of a donor arena, bound in the arena's own table; the donor's table is left to the collection. 0, or 1 where memory is short
            joined:
                if: donor = 0
                    return: 0
                size_t: at := 0U, places := RowTable\\table_width_to_size_t\\capacity(donor 2U)
                while: at < places
                    pair :@@ RowTable\\table_width_row_column_to_ref_ref\\cell(donor 2U at 0U)
                    if: pair[0] != 0 && Tables\\arena_key_value\\native(arena pair[0] (cast: (@KernelLmx) pair[1])) != 0
                        return: 1
                    at := at + 1U
                return: 0
'''+s[i:]
wr('tables.lm2',s)
# arrays.lm2: the row of a reserve, for the put of a living Array and for the join
s=rd('arrays.lm2'); i=s.index('                if: table = 0\n                    # both words of a row are numbers'); e='(cast: (@) (cast: (uintptr_t) capacity)))\n'; j=s.index(e,i)+len(e)
row=s[i:j]
s=s[:i]+'                return: Arrays\\arena_address_capacity_to_int\\reserved(arena (cast: (@) item) capacity)\n'+s[j:]
k=s.index('        arena_item_capacity_count:\n')
row=row.replace('(cast: (@) item)','address')
s=s[:k]+'''        arena_address_capacity_to_int:
            arena :@KernelArena
            address :@
            capacity :size_t
            return: int
            # the row {address of the Array, its capacity} in the table of the root. 0, or 1 where memory is short
            reserved:
                roots :@KernelRootFields (cast: (@KernelRootFields) arena\\root\\storage)
                table :@KernelLmx (cast: (@KernelLmx) (roots\\reserves)@)
'''+row+'''        ---
        arena_donor_to_int:
            arena :@KernelArena
            donor :@KernelLmx
            return: int
            # the reserves of a donor arena, entered in the arena's own table
            joined:
                if: donor = 0
                    return: 0
                size_t: at := 0U, places := RowTable\\table_width_to_size_t\\capacity(donor 2U)
                while: at < places
                    pair :@@ RowTable\\table_width_row_column_to_ref_ref\\cell(donor 2U at 0U)
                    if: pair[0] != 0 && Arrays\\arena_address_capacity_to_int\\reserved(arena pair[0] (cast: (size_t) (cast: (uintptr_t) pair[1]))) != 0
                        return: 1
                    at := at + 1U
                return: 0
        ---
'''+s[k:]
wr('arrays.lm2',s)

# collection.lm2: the chains go; a key of `reserves` is asked whether it lives, a key of `native` whether it is reached
cut('collection.lm2','                state_head_to_int:\n                    state :@KernelLmx\n','                state_head:\n                    state :@KernelLmx\n','')
cut('collection.lm2','                    associations:\n                        item :@KernelLmx','                drain:\n','                    ---\n')
ed('collection.lm2',[
('state_head_to_int\\associations(state roots\\native) != 0 || state_head_to_int\\reserves(state roots\\reserves) != 0','state_table_to_int\\named(state (cast: (@KernelLmx) (roots\\native)@) 2U) != 0 || state_table_to_int\\marked(state (cast: (@KernelLmx) (roots\\reserves)@) 2U) != 0'),
('''                    state_head\\associations(state roots\\native)
                    state_head\\reserves(state roots\\reserves)
''','''                    if: state_table_to_int\\swept(state (cast: (@KernelLmx) (roots\\native)@) 2U) != 0 || state_table_to_int\\swept(state (cast: (@KernelLmx) (roots\\reserves)@) 2U) != 0
                        return: 1
'''),
('''                size_t: at := 0U, places := length(rows) / width, left := 0U
                while: at < places
                    if: slots[at * width] != 0 && state_address\\reached(state slots[at * width]) = 0
''','''                size_t: at := 0U, places := length(rows) / width, left := 0U
                # rows of numbers are the reserves: an Array is asked whether it lives
                of :@CollectionFields (cast: (@CollectionFields) state\\storage)
                numbers :int (cast: (int) (Records\\value\\type_of((cast: (@byte) rows)) != Types\\arena_to_ref_lmx\\pointer_array((cast: (@KernelArena) (of\\arena)@))))
                while: at < places
                    stays :int 1
                    if: slots[at * width] != 0 && numbers = 0
                        stays := state_address\\reached(state slots[at * width])
                    if: slots[at * width] != 0 && numbers != 0
                        stays := state_address\\live(state slots[at * width])
                    if: stays = 0
''')])

# ownership.lm2: the keys of the two tables in the plan of a transfer, and the join
cut('ownership.lm2','                row :@KernelLmx (cast: (@KernelLmx) (roots\\native)@)\n                while: row != 0\n','                return: 0\n        ---\n','''                turn :int 0
                while: turn < 2
                    held :@KernelLmx (cast: (@KernelLmx) (roots\\native)@)
                    if: turn = 1
                        held := (cast: (@KernelLmx) (roots\\reserves)@)
                    size_t: held_at := 0U, held_all := 0U
                    if: held != 0
                        held_all := RowTable\\table_width_to_size_t\\capacity(held 2U)
                    while: held_at < held_all
                        held_pair :@@ RowTable\\table_width_row_column_to_ref_ref\\cell(held 2U held_at 0U)
                        if: held_pair[0] != 0 && Ownership\\destination_source_scratch_plan_slot_to_int\\word(destination source scratch plan held_pair) != 0
                            return: 1
                        held_at := held_at + 1U
                    turn := turn + 1
''')
s=rd('ownership.lm2'); i=s.index('            destination_source:\n                @@: destination source\n'); j=s.index('            preflight:\n',i); wr('ownership.lm2',s[:i]+s[j:])
ed('ownership.lm2',[('''                # the joined native rows are not in the index: it is made again at the next lookup
                (into\\native_index)@ := 0
''',''),
('''                destination_source\\append_chains(into\\native from\\native)
                destination_source\\append_reserves(into\\reserves from\\reserves)
''','''                if: Tables\\arena_donor_to_int\\joined(destination (cast: (@KernelLmx) (from\\native)@)) != 0 || Arrays\\arena_donor_to_int\\joined(destination (cast: (@KernelLmx) (from\\reserves)@)) != 0
                    return: status\\invalid
                (from\\native)@ := 0
                (from\\reserves)@ := 0
''')])

# checkpoint.lm2: the headers of the two tables as they stood at the point, put back before the journal is undone
ed('layout.lm2',[('''            names_count :@size_t, spellings_count :@size_t, journal_mark :@size_t
''','''            names_count :@size_t, spellings_count :@size_t, journal_mark :@size_t
            # the same of the tables `native` and `reserves`
            native_rows :@@, reserves_rows :@@
            native_count :@size_t, reserves_count :@size_t
''')])
ed('checkpoint.lm2',[('''                journal :@KernelTableJournal (cast: (@KernelTableJournal) arena\\journal)
                if: journal != 0
                    mark_at := journal\\count
''','''                bodies :@KernelLmx (cast: (@KernelLmx) (roots\\native)@)
                kept :@KernelLmx (cast: (@KernelLmx) (roots\\reserves)@)
                @: bodies_rows := 0, kept_rows := 0
                size_t: bodies_count := 0U, kept_count := 0U
                if: bodies != 0
                    bodies_cells :@@ (cast: (@@) bodies\\storage)
                    bodies_rows := bodies_cells[0]
                    bodies_count := RowTable\\table_to_size_t\\counted(bodies)
                if: kept != 0
                    kept_cells :@@ (cast: (@@) kept\\storage)
                    kept_rows := kept_cells[0]
                    kept_count := RowTable\\table_to_size_t\\counted(kept)
                saved\\native_rows := RuntimeRecords\\arena_value_to_ref_ref\\make(scratch bodies_rows)
                saved\\native_count := RuntimeRecords\\arena_value_to_ref_size_t\\make(scratch bodies_count)
                saved\\reserves_rows := RuntimeRecords\\arena_value_to_ref_ref\\make(scratch kept_rows)
                saved\\reserves_count := RuntimeRecords\\arena_value_to_ref_size_t\\make(scratch kept_count)
                journal :@KernelTableJournal (cast: (@KernelTableJournal) arena\\journal)
                if: journal != 0
                    mark_at := journal\\count
'''),
('''                RowTable\\arena_size_t_to_int\\undone(arena (saved\\journal_mark)@)
''','''                bodies :@KernelLmx (cast: (@KernelLmx) (saved\\native)@)
                if: bodies != 0
                    bodies_cells :@@ (cast: (@@) bodies\\storage)
                    bodies_cells[0] := (saved\\native_rows)@
                    bodies_counted :@size_t (cast: (@size_t) bodies_cells[1])
                    bodies_counted@ := (saved\\native_count)@
                reserved :@KernelLmx (cast: (@KernelLmx) (saved\\reserves)@)
                if: reserved != 0
                    reserved_cells :@@ (cast: (@@) reserved\\storage)
                    reserved_cells[0] := (saved\\reserves_rows)@
                    reserved_counted :@size_t (cast: (@size_t) reserved_cells[1])
                    reserved_counted@ := (saved\\reserves_count)@
                # the descriptor that the context of the Thread keeps for its graph may be of the trial: it is asked again
                if: arena\\context != 0
                    arena\\context\\graph := 0
                RowTable\\arena_size_t_to_int\\undone(arena (saved\\journal_mark)@)
''')])

# tests/arrays.lm2 reads the reserve of an Array past the kernel's look-up
ed('../tests/arrays.lm2',[('''            row :@KernelLmx (cast: (@KernelLmx) (roots\\reserves)@)
            while: row != 0
                fields :@KernelReserveFields (cast: (@KernelReserveFields) row\\storage)
                if: (fields\\key)@ = item
                    return: fields\\capacity
                row := (cast: (@KernelLmx) (fields\\next)@)
            return: 0
''','''            table :@KernelLmx (cast: (@KernelLmx) (roots\\reserves)@)
            if: table = 0
                return: 0
            rows :@KernelLmx (cast: (@KernelLmx) ((cast: (@@) table\\storage))[0])
            cells :@@ (cast: (@@) rows\\storage)
            at :size_t 0U
            while: at < length(rows)
                if: cells[at] = (cast: (@) item)
                    return: (cast: (@size_t) (cells + at + 1U))
                at := at + 2U
            return: 0
''')])
ed('../tests/arrays.lm2',[('''        if: reserve = 0 || Records\\value\\type_of((cast: (@byte) reserve)) != Types\\arena_to_ref_lmx\\size(arena) || Arena\\arena_address\\owns_address(arena, (cast: (@byte) reserve)) = 0
''','''        # a cell of the dense table of the reserves: it lies in the arena, and has no TypeRef of its own
        if: reserve = 0 || Arena\\arena_address\\owns_address(arena, (cast: (@byte) reserve)) = 0
''')])
# tests/memory.lm2 asks that the chunk of a dead key leaves: the table itself must not have been made in that chunk
ed('../tests/memory.lm2',[('''            dead :@KernelLmx Graph\\arena_parent_count\\create(arena 0 0U)
            if: dead = 0 || Tables\\arena_key_value\\native(arena dead graph) != 0''','''            if: Tables\\arena_key_value\\native(arena graph graph) != 0 || arena_to_size_t\\fill(arena) != 0U
                return: 34
            dead :@KernelLmx Graph\\arena_parent_count\\create(arena 0 0U)
            if: dead = 0 || Tables\\arena_key_value\\native(arena dead graph) != 0''')])
# tests/sljit_places.lm2 names the fields of the kernel's layouts one by one
s=rd('../tests/sljit_places.lm2')
row='            wrong += asked\\differs(lowered "KernelContext" "%s" (cast: (size_t) ((cast: (@byte) @(one\\%s)) - base)))\n'
for name in ('row','table'):
    if s.count(row%(name,name))!=1: sys.exit('sljit_places: %s'%name)
s=s.replace(row%('row','row'),row%('descriptor','descriptor')).replace(row%('table','table'),'')
wr('../tests/sljit_places.lm2',s)
# tests/ownership.lm2 counts the refusals of a joining while the room grows. The previous parent's row of the reserves stands in its table since the child was added, so
# a move and an adoption write into it and allocate nothing there: with no room at all they complete
ed('../tests/ownership.lm2',[('''                if: result = 0 || refused < 8U
''','''                # a gain, not a hole: in the arena of the previous parent (2, 4) the operation has nothing left to refuse. Its row of the reserves stands there since
                # the child was added, so nothing is allocated, and with no room at all the operation completes
                least :size_t 8U
                if: scenario = 2 || scenario = 4
                    least := 0U
                if: result = 0 || refused < least
''')])
print('slice 3 lies whole; the dead layouts and fields (KernelAssociationFields, KernelReserveFields, native_index, rows_sealed) are slice 4')
