# apply.py KERNEL3 (the folder that holds kernel/ and tests/), over base232 (232K) and assign-array-field: the values that running code keeps, the execution roots of an arena, are a dense table of the graph and
# no chain. «address -> name это таблица … доводите граф до состояния по ТЗ» (the author, 28 December 2026); «доведите таблицы графа до состояния по ТЗ» (29 December). The form is that of
# dev/k3-actors/fable/NAME-TABLE-FORM-20261228.md: a row is cells of one Array and nothing else. For each retained value there stood a Structure {value, next} and a record of the pointer `next`; now a row is
# the address of the value, one cell, and the handle is that address. KernelLinkFields goes
import sys,os,re
R=sys.argv[1]
def rd(f): return open(os.path.join(R,f),encoding='utf-8',newline='').read()
def wr(f,s): open(os.path.join(R,f),'w',encoding='utf-8',newline='').write(s)
def one(f,s,a,c,n=1):
    if s.count(a)!=n: sys.exit('%s: %d places of %r'%(f,s.count(a),a[:100]))
    return s.replace(a,c)
wr('kernel/execution_roots.lm2','''include: "<stddef.h>"

# THE EXECUTION ROOTS OF AN ARENA: the values that running code keeps while nothing of the graph names them (a packet that the C of the platform holds, a letter that is being written out, the executor's record).
# A dense table of the root (row_table.lm2), hashed, a row is one address, the value's. A table of roots, not a weak one as the names are: the collection marks from every address and takes no row away. The
# handle is the address itself, so a value is retained once at a time: a second retention of it is refused. The table is made by the first retention
immutable:
    ExecutionRoots:
        import: @layout
        arena_value:
            arena :@KernelArena
            value :@byte
            return: @KernelLmx
            # the handle, 0 where the value is no record of the arena, is retained already, or memory is short
            retain:
                if: arena = 0 || arena\\root = 0 || arena\\ready = 0 || value = 0
                    return: 0
                if: Arena\\arena_address\\held_record(arena value) = 0 || ExecutionRoots\\arena_value_to_int\\retained(arena value) != 0
                    return: 0
                roots :@KernelRootFields (cast: (@KernelRootFields) arena\\root\\storage)
                table :@KernelLmx (cast: (@KernelLmx) (roots\\execution_roots)@)
                if: table = 0
                    table := RowTable\\arena_kind_parent_next_width_room_to_ref_lmx\\made(arena Types\\arena_to_ref_lmx\\pointer_array(arena) arena\\root 0 1U 4U)
                    if: table = 0
                        return: 0
                    (roots\\execution_roots)@ := (cast: (@) table)
                if: RowTable\\arena_table_width_key_word_to_int\\put(arena table 1U (cast: (@) value) 0) != 0
                    return: 0
                return: (cast: (@KernelLmx) value)
            ---
        arena_value_to_int:
            arena :@KernelArena
            value :@byte
            return: int
            retained:
                if: arena = 0 || arena\\root = 0
                    return: 0
                roots :@KernelRootFields (cast: (@KernelRootFields) arena\\root\\storage)
                return: (cast: (int) (RowTable\\table_width_key_to_ref_ref\\find((cast: (@KernelLmx) (roots\\execution_roots)@) 1U (cast: (@) value)) != 0))
            ---
        arena_token:
            arena :@KernelArena
            token :@KernelLmx
            return: int
            # 1 where the value is not retained
            release:
                if: ExecutionRoots\\arena_value_to_int\\retained(arena (cast: (@byte) token)) = 0
                    return: 1
                roots :@KernelRootFields (cast: (@KernelRootFields) arena\\root\\storage)
                return: RowTable\\arena_table_width_key_to_int\\remove(arena (cast: (@KernelLmx) (roots\\execution_roots)@) 1U (cast: (@) token))
            ---
        arena_token_token_to_int:
            arena :@KernelArena
            one :@KernelLmx
            two :@KernelLmx
            return: int
            # 1 where the arena keeps a value beside one and two (each 0 for none)
            others:
                if: arena = 0 || arena\\root = 0
                    return: 0
                roots :@KernelRootFields (cast: (@KernelRootFields) arena\\root\\storage)
                known :size_t (cast: (size_t) ExecutionRoots\\arena_value_to_int\\retained(arena (cast: (@byte) one)))
                if: two != one
                    known := known + (cast: (size_t) ExecutionRoots\\arena_value_to_int\\retained(arena (cast: (@byte) two)))
                return: (cast: (int) (RowTable\\table_to_size_t\\counted((cast: (@KernelLmx) (roots\\execution_roots)@)) != known))
            ---
        scratch_arena_to_ref_lmx:
            scratch :@KernelArena
            arena :@KernelArena
            return: @KernelLmx
            # the addresses as they stand, for a checkpoint
            noted:
                roots :@KernelRootFields (cast: (@KernelRootFields) arena\\root\\storage)
                table :@KernelLmx (cast: (@KernelLmx) (roots\\execution_roots)@)
                held :@KernelLmx Arrays\\arena_description_parent_count_source\\create(scratch Types\\arena_to_ref_lmx\\pointer_array(scratch) 0 RowTable\\table_to_size_t\\counted(table) 0)
                if: held = 0 || length(held) = 0U
                    return: held
                cells :@@ (cast: (@@) held\\storage)
                size_t: at := 0U, places := RowTable\\table_width_to_size_t\\capacity(table 1U), to := 0U
                while: at < places
                    row :@@ RowTable\\table_width_row_column_to_ref_ref\\cell(table 1U at 0U)
                    if: row@ != 0
                        cells[to] := row@
                        to := to + 1U
                    at := at + 1U
                return: held
            ---
        arena_lmx_to_int:
            arena :@KernelArena
            held :@KernelLmx
            return: int
            # 1 where the arena keeps other values than held names. The count alone does not tell: one released and another retained leave it as it was
            differs:
                roots :@KernelRootFields (cast: (@KernelRootFields) arena\\root\\storage)
                if: held = 0 || RowTable\\table_to_size_t\\counted((cast: (@KernelLmx) (roots\\execution_roots)@)) != length(held)
                    return: 1
                cells :@@ (cast: (@@) held\\storage)
                at :size_t 0U
                while: at < length(held)
                    if: ExecutionRoots\\arena_value_to_int\\retained(arena (cast: (@byte) cells[at])) = 0
                        return: 1
                    at := at + 1U
                return: 0
            ---
''')
f='kernel/executor.lm2'; s=rd(f)
i=s.index('                roots :@KernelRootFields (cast: (@KernelRootFields) arena\\root\\storage)\n                row :@KernelLmx (cast: (@KernelLmx) (roots\\execution_roots)@)\n'); j=s.index('                return: 1\n',i)
s=s[:i]+'''                own :@KernelLmx 0
                if: arena\\context != 0 && arena\\context\\packet != 0 && Arena\\arena_address\\owns_value(arena, (cast: (@byte) arena\\context\\packet)) != 0
                    own := Callback\\packet_to_ref_KernelLmx\\token((cast: (@KernelLmx) arena\\context\\packet))
                if: ExecutionRoots\\arena_token_token_to_int\\others(arena (cast: (@KernelLmx) (fields\\root_token)@) own) != 0
                    return: 0
'''+s[j:]
wr(f,s)
f='kernel/ownership.lm2'; s=rd(f)
i=s.index('                roots :@KernelRootFields (cast: (@KernelRootFields) arena\\root\\storage)\n                row :@KernelLmx (cast: (@KernelLmx) (roots\\execution_roots)@)\n'); j=s.index('                return: 0\n',i)+len('                return: 0\n')
s=s[:i]+'''                own :@KernelLmx 0
                if: arena\\context != 0 && arena\\context\\packet != 0 && Arena\\arena_address\\owns_value(arena, (cast: (@byte) arena\\context\\packet)) != 0
                    own := Callback\\packet_to_ref_KernelLmx\\token((cast: (@KernelLmx) arena\\context\\packet))
                return: ExecutionRoots\\arena_token_token_to_int\\others(arena own 0)
'''+s[j:]
wr(f,s)
f='kernel/checkpoint.lm2'; s=rd(f)
s=one(f,s,'''                saved\\execution_roots := RuntimeRecords\\arena_value_to_ref_ref\\make(scratch, (roots\\execution_roots)@)
''','''                saved\\execution_roots := RuntimeRecords\\arena_value_to_ref_ref\\make(scratch, (roots\\execution_roots)@)
                running :@KernelLmx (cast: (@KernelLmx) (roots\\execution_roots)@)
                running_rows :@ 0
                if: running != 0
                    running_rows := ((cast: (@@) running\\storage))[0]
                saved\\running_rows := RuntimeRecords\\arena_value_to_ref_ref\\make(scratch running_rows)
                noted :@KernelLmx ExecutionRoots\\scratch_arena_to_ref_lmx\\noted(scratch arena)
                if: noted = 0
                    return: 0
                saved\\running_noted := RuntimeRecords\\arena_value_to_ref_ref\\make(scratch noted)
''')
s=one(f,s,'''                if: (roots\\execution_roots)@ != (saved\\execution_roots)@
                    return: 1
''','''                # a value retained after the point is held by code that still runs: the point is not returned to
                if: ExecutionRoots\\arena_lmx_to_int\\differs(arena (cast: (@KernelLmx) (saved\\running_noted)@)) != 0
                    return: 1
                running :@KernelLmx (cast: (@KernelLmx) (saved\\execution_roots)@)
                if: running != 0
                    ((cast: (@@) running\\storage))[0] := (saved\\running_rows)@
''')
s=one(f,s,'''                (roots\\reserves)@ := (saved\\reserves)@,
                (roots\\owner)@''','''                (roots\\reserves)@ := (saved\\reserves)@,
                (roots\\execution_roots)@ := (saved\\execution_roots)@,
                (roots\\owner)@''')
wr(f,s)
f='kernel/layout.lm2'; s=rd(f)
s=one(f,s,'''        KernelLinkFields:
            value :@KernelLmx
            next :@@
''','')
s=one(f,s,'''            native_count :@size_t, reserves_count :@size_t
''','''            native_count :@size_t, reserves_count :@size_t
            # the Array of the table of execution roots, and its rows as they stood (their count is asked with them)
            running_rows :@@, running_noted :@@
''')
wr(f,s)
f='kernel/collection.lm2'; s=rd(f)
s=one(f,s,'state_value_ref_to_int\\push(state, (roots\\execution_roots)@) != 0','state_table_to_int\\retained(state (cast: (@KernelLmx) (roots\\execution_roots)@) 1U) != 0')
s=one(f,s,'''            # no journal: no checkpoint is open when a collection runs
            swept:
''','''            # the execution roots: the table stays whole, and every address of it is a root
            retained:
                if: table = 0
                    return: 0
                if: marked() != 0
                    return: 1
                rows :@KernelLmx (cast: (@KernelLmx) ((cast: (@@) table\\storage))[0])
                slots :@@ (cast: (@@) rows\\storage)
                at :size_t 0U
                while: at < length(rows) / width
                    if: slots[at * width] != 0 && state_value_ref_to_int\\push(state slots[at * width]) != 0
                        return: 1
                    at := at + 1U
                return: 0
            # no journal: no checkpoint is open when a collection runs
            swept:
''')
wr(f,s)
# the tests that knew the chain
f='tests/callback.lm2'; s=rd(f)
s=one(f,s,'if: (fields\\root_token)@ = 0 || (roots\\execution_roots)@ = 0','if: (fields\\root_token)@ != packet || ExecutionRoots\\arena_value_to_int\\retained(arena (cast: (@byte) packet)) = 0')
s=one(f,s,'            (fields\\root_token)@ := packet\n','            (fields\\root_token)@ := owner_token\n')
s=one(f,s,'            token :@KernelLmx (cast: (@KernelLmx) (fields\\root_token)@)\n            (fields','            token :@KernelLmx (cast: (@KernelLmx) (fields\\root_token)@)\n            # a handle that nothing retains\n            owner_token :@KernelLmx owner\n            (fields')
s=one(f,s,'(fields\\root_token)@ != packet\n                return: 26','(fields\\root_token)@ != owner_token\n                return: 26')
s=one(f,s,'(roots\\execution_roots)@ != async_token','ExecutionRoots\\arena_token_token_to_int\\others(arena async_token 0) != 0 || ExecutionRoots\\arena_value_to_int\\retained(arena (cast: (@byte) async_token)) = 0')
s=one(f,s,'(roots\\execution_roots)@ != 0 || (owner_fields','ExecutionRoots\\arena_token_token_to_int\\others(arena 0 0) != 0 || (owner_fields')
wr(f,s)
f='tests/executor.lm2'; s=rd(f)
i=s.index('                row :@KernelLmx (cast: (@KernelLmx) (roots\\execution_roots)@)\n'); j=s.index('                if: own_rows != 1 || packet_rows != 1\n',i)
s=s[:i]+'''                int: own_rows := ExecutionRoots\\arena_value_to_int\\retained(arena (cast: (@byte) token)), packet_rows := ExecutionRoots\\arena_value_to_int\\retained(arena (cast: (@byte) held))
'''+s[j:]
s=one(f,s,'(roots\\execution_roots)@ != extra','ExecutionRoots\\arena_value_to_int\\retained(arena (cast: (@byte) extra)) = 0 || ExecutionRoots\\arena_token_token_to_int\\others(arena extra token) != 0')
wr(f,s)
for f,a in (('tests/interpreter_sizes.lm2',()),('tests/sljit_places.lm2',(('one\\value','one\\entries'),('one\\next','one\\count'),('"value"','"entries"'),('"next"','"count"')))):
    s=rd(f); L=s.split('\n')
    k=[i for i,l in enumerate(L) if 'KernelLinkFields' in l]
    if not k: sys.exit(f+' does not name KernelLinkFields')
    for i in k:
        for x,y in a: L[i]=L[i].replace(x,y)
        L[i]=L[i].replace('KernelLinkFields','ServiceFields')
    wr(f,'\n'.join(L))
print('the execution roots are a dense table')
