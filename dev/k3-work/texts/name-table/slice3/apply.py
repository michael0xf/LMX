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
print('slice 3 lies: tables, native_rows, thread, calls, arrays, modifiers, layout; stub, collection, ownership and checkpoint follow slice 2')
