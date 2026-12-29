# apply.py KERNEL3 (the folder that holds kernel/ and tests/), over 232K, assign-array-field and execution-roots: STEP 1 of the tables of the modifiers. «доведите таблицы графа до состояния по ТЗ» (the author,
# 29 December 2026); the form is fable_pc's (dev/k3-actors/fable/MODIFIER-TABLES-20261229.md), the order of the work is in README.md beside this file. The tables are made, marked by the builder and by the loading
# of a ready graph, swept, returned by a checkpoint and joined with a donor's. NOBODY READS THEM YET: the readers change over after the judge
import sys,os
R=sys.argv[1]
def rd(f): return open(os.path.join(R,f),encoding='utf-8',newline='').read()
def wr(f,s): open(os.path.join(R,f),'w',encoding='utf-8',newline='').write(s)
def ed(f,L):
    s=rd(f)
    for a,c in L:
        if s.count(a)!=1: sys.exit('%s: %d places of %r'%(f,s.count(a),a[:120]))
        s=s.replace(a,c)
    wr(f,s)
wr('kernel/modifier_marks.lm2','''include: "<stddef.h>"

# THE TABLES OF THE MODIFIERS (LMX_semantics 9.3: «For each modifier the arena stores only marked addresses, meaning true; absence means false»). One dense set for each word (row_table.lm2, a row is one
# address), six of them in one Structure of the root, `marked`; each is made by the first mark of its word. The word written in the text stays in the graph, and the marks follow from it: they are set at the
# end of the construction of the block, by whoever lays content under the word, and never carried from another graph.
# WHAT IS MARKED: the block itself and each thing that stands directly in it. `const`, `case`, `context` and `required` are asked by one look; `immutable` and `independent` protect a whole tree, whose top alone
# is marked, so their question climbs by `parent`, a look at each level. The key is the address of an object or of a declaration, never of a slot. A set is weak: the collection takes the rows of what left.
# Behind the arena's own sets stand others, asked next, as with the names: the sealed ones of the kernel, or those of the arena behind this one (arena\\\\marks_behind; the last cell of `marked`)
immutable:
    ModifierMarks:
        import: @layout
        # the place of each word in `marked`
        words:
            constant :int 0
            immutable_word :int 1
            independent_word :int 2
            context_word :int 3
            required_word :int 4
            case_word :int 5
            all :int 6
        ---
        arena_name_to_int:
            arena :@KernelArena
            name :@KernelLmx
            return: int
            # the place of the word, or -1 for another name. The length chooses the one word it is compared with
            word:
                if: name = 0 || Records\\value\\type_of((cast: (@byte) name)) != Types\\arena_to_ref_lmx\\characters(arena)
                    return: -1
                count :size_t length(name)
                if: count < 4U || count > 11U
                    return: -1
                if: count = 5U && Memory\\left_right_count\\compare(name\\storage "const" count) = 0
                    return: ModifierMarks\\words\\constant
                if: count = 9U && Memory\\left_right_count\\compare(name\\storage "immutable" count) = 0
                    return: ModifierMarks\\words\\immutable_word
                if: count = 11U && Memory\\left_right_count\\compare(name\\storage "independent" count) = 0
                    return: ModifierMarks\\words\\independent_word
                if: count = 7U && Memory\\left_right_count\\compare(name\\storage "context" count) = 0
                    return: ModifierMarks\\words\\context_word
                if: count = 8U && Memory\\left_right_count\\compare(name\\storage "required" count) = 0
                    return: ModifierMarks\\words\\required_word
                if: count = 4U && Memory\\left_right_count\\compare(name\\storage "case" count) = 0
                    return: ModifierMarks\\words\\case_word
                return: -1
        ---
        sets_word_to_ref_lmx:
            sets :@KernelLmx
            word :int
            return: @KernelLmx
            # the set of the word in a Structure `marked`, 0 where there is none; at the place `all` the Structure asked next
            table:
                if: sets = 0
                    return: 0
                return: (cast: (@KernelLmx) ((cast: (@@) sets\\storage) + word)@)
        ---
        arena_word_address_to_int:
            arena :@KernelArena
            word :int
            address :@
            return: int
            # 1 where the address is marked by the word
            holds:
                if: arena = 0 || arena\\root = 0 || address = 0
                    return: 0
                roots :@KernelRootFields (cast: (@KernelRootFields) arena\\root\\storage)
                sets :@KernelLmx (cast: (@KernelLmx) (roots\\marked)@)
                if: sets = 0
                    sets := (cast: (@KernelLmx) arena\\marks_behind)
                while: sets != 0
                    if: RowTable\\table_width_key_to_ref_ref\\find(ModifierMarks\\sets_word_to_ref_lmx\\table(sets word) 1U address) != 0
                        return: 1
                    sets := ModifierMarks\\sets_word_to_ref_lmx\\table(sets ModifierMarks\\words\\all)
                return: 0
            # 0, or 1 where memory is short
            add:
                if: arena = 0 || arena\\root = 0 || address = 0
                    return: 1
                roots :@KernelRootFields (cast: (@KernelRootFields) arena\\root\\storage)
                sets :@KernelLmx (cast: (@KernelLmx) (roots\\marked)@)
                if: sets = 0
                    sets := RuntimeRecords\\arena_parent_count\\create_shape(arena arena\\root (cast: (size_t) ModifierMarks\\words\\all) + 1U)
                    if: sets = 0
                        return: 1
                    ((cast: (@@) sets\\storage) + ModifierMarks\\words\\all)@ := arena\\marks_behind
                    (roots\\marked)@ := (cast: (@) sets)
                return: Modifiers\\arena_head_address\\add(arena (cast: (@@) sets\\storage) + word address)
        ---
        arena_word_node_to_int:
            arena :@KernelArena
            word :int
            node :@KernelLmx
            return: int
            # 1 where the node or a Structure above it is marked by the word: the question of `immutable` and `independent`
            under:
                above :@KernelLmx node
                while: above != 0
                    if: ModifierMarks\\arena_word_address_to_int\\holds(arena word (cast: (@) above)) != 0
                        return: 1
                    above := above\\parent
                return: 0
        ---
        arena_block_name_to_ref_ref:
            arena :@KernelArena
            block :@KernelLmx
            name :@KernelLmx
            return: @@
            # the slot of the declaration of that name in the Structure that the block stands in, 0 where there is none
            declared:
                if: name = 0 || block\\parent = 0
                    return: 0
                level :@KernelLmx block\\parent
                cells :@@ (cast: (@@) level\\storage)
                at :size_t 0U
                while: at < length(level)
                    slot :@@ cells + at
                    at := at + 1U
                    if: slot@ = 0 || Names\\arena_slot\\lookup(arena slot) != name
                        continue
                    kind :int Printer\\arena_place\\field(arena slot)
                    if: kind = Printer\\field\\declaration || kind = Printer\\field\\record
                        return: slot
                return: 0
        ---
        arena_block_to_int:
            arena :@KernelArena
            block :@KernelLmx
            return: int
            # the block is laid whole: where its name is a word of a modifier, it and what stands directly in it are marked. A mark set twice is one row. 0, or 1 where memory is short
            laid:
                word :int ModifierMarks\\arena_name_to_int\\word(arena Names\\arena_address\\lookup(arena (cast: (@) block)))
                if: word < 0
                    return: 0
                # a place that only bears the name of a modifier (`context :@T value`) is a declaration, one cell whose first is the colon, and no block
                own :@ (cast: (@) block)
                if: Builder\\arena_place_declared_to_ref_lmx\\head(arena @own 0) != 0
                    return: 0
                if: ModifierMarks\\arena_word_address_to_int\\add(arena word (cast: (@) block)) != 0
                    return: 1
                cells :@@ (cast: (@@) block\\storage)
                at :size_t 0U
                while: at < length(block)
                    slot :@@ cells + at
                    at := at + 1U
                    if: slot@ = 0
                        continue
                    kind :int Printer\\arena_place\\field(arena slot)
                    # a bare name in the block (`required: left`) is the shared string of its spelling: what is marked is the declaration it means, beside the block
                    if: kind = Printer\\field\\atom
                        meant :@@ ModifierMarks\\arena_block_name_to_ref_ref\\declared(arena block Names\\arena_slot\\lookup(arena slot))
                        if: meant != 0 && ModifierMarks\\arena_word_address_to_int\\add(arena word meant@) != 0
                            return: 1
                    if: kind != Printer\\field\\frame && kind != Printer\\field\\declaration && kind != Printer\\field\\record
                        continue
                    if: Records\\value\\type_of((cast: (@byte) slot@)) = Types\\arena_to_ref_lmx\\structure(arena)
                        child :@KernelLmx (cast: (@KernelLmx) slot@)
                        # a Structure that has another parent stands elsewhere, and the cell is only a reference to it; one with none was cut by `independent`
                        if: child\\parent != block && child\\parent != 0
                            continue
                    if: ModifierMarks\\arena_word_address_to_int\\add(arena word slot@) != 0
                        return: 1
                return: 0
        ---
        arena_donor_to_int:
            arena :@KernelArena
            donor :@KernelLmx
            return: int
            # the marks of a donor arena, set in the arena's own tables. 0, or 1 where memory is short
            joined:
                if: donor = 0
                    return: 0
                word :int 0
                while: word < ModifierMarks\\words\\all
                    table :@KernelLmx ModifierMarks\\sets_word_to_ref_lmx\\table(donor word)
                    size_t: at := 0U, places := 0U
                    if: table != 0
                        places := RowTable\\table_width_to_size_t\\capacity(table 1U)
                    while: at < places
                        row :@@ RowTable\\table_width_row_column_to_ref_ref\\cell(table 1U at 0U)
                        if: row@ != 0 && ModifierMarks\\arena_word_address_to_int\\add(arena word row@) != 0
                            return: 1
                        at := at + 1U
                    word := word + 1
                return: 0
        ---
        scratch_sets_to_ref_lmx:
            scratch :@KernelArena
            sets :@KernelLmx
            return: @KernelLmx
            # for a checkpoint: of each word its table, the Array of the rows and the count, three words of one Array of the scratch arena
            noted:
                kept :@KernelLmx RuntimeRecords\\arena_parent_count\\create_array(scratch 0 3U * (cast: (size_t) ModifierMarks\\words\\all))
                if: kept = 0 || sets = 0
                    return: kept
                cells :@@ (cast: (@@) kept\\storage)
                word :int 0
                while: word < ModifierMarks\\words\\all
                    table :@KernelLmx ModifierMarks\\sets_word_to_ref_lmx\\table(sets word)
                    if: table != 0
                        cells[3 * word] := (cast: (@) table)
                        cells[3 * word + 1] := ((cast: (@@) table\\storage))[0]
                        cells[3 * word + 2] := (cast: (@) (cast: (uintptr_t) RowTable\\table_to_size_t\\counted(table)))
                    word := word + 1
                return: kept
        ---
        sets_noted_to_int:
            sets :@KernelLmx
            noted :@KernelLmx
            return: int
            # the tables are again those of the checkpoint, with the Array and the count each had; the words written into the rows after it are the journal's
            restored:
                if: sets = 0 || noted = 0
                    return: 0
                own :@@ (cast: (@@) sets\\storage)
                cells :@@ (cast: (@@) noted\\storage)
                word :int 0
                while: word < ModifierMarks\\words\\all
                    table :@KernelLmx (cast: (@KernelLmx) cells[3 * word])
                    own[word] := (cast: (@) table)
                    if: table != 0
                        held :@@ (cast: (@@) table\\storage)
                        held[0] := cells[3 * word + 1]
                        counted :@size_t (cast: (@size_t) held[1])
                        counted@ := (cast: (size_t) (cast: (uintptr_t) cells[3 * word + 2]))
                    word := word + 1
                return: 0
'''.replace('\\\\marks_behind;','\\marks_behind;'))
ed('kernel/layout.lm2',[
 ('            reserves :@@\n            execution_roots :@@\n','            reserves :@@\n            execution_roots :@@\n            # the sets of the addresses that the modifiers mark, one for each word (kernel/modifier_marks.lm2), 0 until the first mark\n            marked :@@\n'),
 ('            natives_sealed :@\n','            natives_sealed :@\n            # the sets of the modifiers asked after those of the arena itself (kernel/modifier_marks.lm2): the sealed ones of the kernel, or those of the arena behind; 0 for none\n            marks_behind :@\n            # 1 in the arena of the builder: the graph in it is made again by the Emit, which marks it (kernel/emit.lm2)\n            emits :int\n'),
 ('            running_rows :@@, running_noted :@@\n','            running_rows :@@, running_noted :@@\n            # the sets of the modifiers, and of each its table, Array and count\n            marked :@@, marked_noted :@@\n')])
ed('kernel/arena.lm2',[('                arena\\natives_sealed := 0\n','                arena\\natives_sealed := 0\n                arena\\marks_behind := 0\n                arena\\emits := 0\n')])
ed('kernel/types.lm2',[
 ('                    if: roots\\execution_roots = 0\n                        return: 0\n','                    if: roots\\execution_roots = 0\n                        return: 0\n                    roots\\marked := (cast: (@@) Records\\arena_description_bytes_alignment_source\\write(arena pointer sizeof(@) sys.alignof(@) @empty))\n                    if: roots\\marked = 0\n                        return: 0\n'),
 ('                if: into\\execution_roots = 0\n                    return: 1\n','                if: into\\execution_roots = 0\n                    return: 1\n                into\\marked := (cast: (@@) Records\\arena_description_bytes_alignment_source\\write(arena from\\pointer sizeof(@) sys.alignof(@) @empty))\n                if: into\\marked = 0\n                    return: 1\n')])
ed('kernel/checkpoint.lm2',[
 ('                saved\\opened := RuntimeRecords','                saved\\marked := RuntimeRecords\\arena_value_to_ref_ref\\make(scratch, (roots\\marked)@)\n                marks_noted :@KernelLmx ModifierMarks\\scratch_sets_to_ref_lmx\\noted(scratch (cast: (@KernelLmx) (roots\\marked)@))\n                if: marks_noted = 0\n                    return: 0\n                saved\\marked_noted := RuntimeRecords\\arena_value_to_ref_ref\\make(scratch marks_noted)\n                saved\\opened := RuntimeRecords'),
 ('                # the descriptor that the context of the Thread keeps for its graph may be of the trial: it is asked again\n','                ModifierMarks\\sets_noted_to_int\\restored((cast: (@KernelLmx) (saved\\marked)@) (cast: (@KernelLmx) (saved\\marked_noted)@))\n                # the descriptor that the context of the Thread keeps for its graph may be of the trial: it is asked again\n'),
 ('                (roots\\execution_roots)@ := (saved\\execution_roots)@,\n','                (roots\\execution_roots)@ := (saved\\execution_roots)@,\n                (roots\\marked)@ := (saved\\marked)@,\n')])
s=rd('kernel/collection.lm2')
a='state_table_to_int\\marked(state (cast: (@KernelLmx) (roots\\reserves)@) 2U) != 0\n'
if s.count(a)!=1: sys.exit('collection.lm2: the line of the tables')
s=s.replace(a,a[:-1]+' || state_table_to_int\\sets_marked(state (cast: (@KernelLmx) (roots\\marked)@) 1U) != 0\n')
a='state_table_to_int\\swept(state (cast: (@KernelLmx) (roots\\reserves)@) 2U) != 0\n                        return: 1\n'
if s.count(a)!=1: sys.exit('collection.lm2: the sweep')
s=s.replace(a,a+'                    if: state_table_to_int\\sets_swept(state (cast: (@KernelLmx) (roots\\marked)@) 1U) != 0\n                        return: 1\n')
a='''                if: width = 2U
                    return: RowTable\\arena_table_width_to_int\\settle(arena table 2U)
                return: Names\\arena_table_to_int\\settled_spellings(arena table)
'''
if s.count(a)!=1: sys.exit('collection.lm2: settle')
s=s.replace(a,'''                # the strings are placed by their text, every other table by the address
                roots :@KernelRootFields (cast: (@KernelRootFields) arena\\root\\storage)
                if: (cast: (@) table) != (roots\\spellings_index)@
                    return: RowTable\\arena_table_width_to_int\\settle(arena table width)
                return: Names\\arena_table_to_int\\settled_spellings(arena table)
            # the sets of the modifiers: table is the Structure that holds them, one for each word or 0; its last cell, the sets asked next, is no concern of the collector
            sets_marked:
                if: table = 0
                    return: 0
                if: state_item_width\\keep(state table length(table) * sizeof(@)) != 0
                    return: 1
                sets :@@ (cast: (@@) table\\storage)
                each :size_t 0U
                while: each + 1U < length(table)
                    if: state_table_to_int\\marked(state (cast: (@KernelLmx) sets[each]) 1U) != 0
                        return: 1
                    each := each + 1U
                return: 0
            sets_swept:
                if: table = 0
                    return: 0
                sets :@@ (cast: (@@) table\\storage)
                each :size_t 0U
                while: each + 1U < length(table)
                    if: state_table_to_int\\swept(state (cast: (@KernelLmx) sets[each]) 1U) != 0
                        return: 1
                    each := each + 1U
                return: 0
''')
wr('kernel/collection.lm2',s)
ed('kernel/ownership.lm2',[('                (from\\reserves)@ := 0\n','                (from\\reserves)@ := 0\n                if: ModifierMarks\\arena_donor_to_int\\joined(destination (cast: (@KernelLmx) (from\\marked)@)) != 0\n                    return: status\\invalid\n                (from\\marked)@ := 0\n')])
ed('kernel/stub.lm2',[
 ('                    older_native :@KernelLmx (cast: (@KernelLmx) (roots\\native)@)\n','                    older_native :@KernelLmx (cast: (@KernelLmx) (roots\\native)@)\n                    older_marks :@KernelLmx (cast: (@KernelLmx) (roots\\marked)@)\n                    (roots\\marked)@ := 0\n                    ModifierMarks\\arena_donor_to_int\\joined(arena older_marks)\n'),
 ('                    if: sealed_native != 0\n','                    arena\\marks_behind := (roots\\marked)@\n                    (roots\\marked)@ := 0\n                    if: sealed_native != 0\n')])
ed('kernel/graph_put.lm2',[('''                    if: owner = 0 || slot < length(owner)
                        return: 0
                    put\\depth := put\\depth - 1U
''','''                    if: owner = 0 || slot < length(owner)
                        return: 0
                    put\\depth := put\\depth - 1U
                    # it is whole: what stands under the word of a modifier is marked
                    if: ModifierMarks\\arena_block_to_int\\laid(put\\arena owner) != 0
                        put\\failed := put\\failed + 1
''')])
s=rd('kernel/builder.lm2')
a='''                            if: ((cast: (@@) holder\\storage) + index)@ != was
                                settled_out@ := settled_out@ + 1U
'''
if s.count(a)!=1: sys.exit('builder.lm2: a waiting cell')
s=s.replace(a,a+'''                                # the cell has another record now: where it stands in the block of a modifier, that record is marked
                                if: failed = 0 && arena\\emits = 0
                                    failed := ModifierMarks\\arena_block_to_int\\laid(arena holder)
''')
a='''                        declared_at := declared_at + 1U
                Memory\\address\\free(steps)
'''
if s.count(a)!=1: sys.exit('builder.lm2: the end of a Structure')
s=s.replace(a,'''                        declared_at := declared_at + 1U
                    # its cells are laid: what stands under the word of a modifier is marked. A graph that the Emit makes again in the owner's arena is marked there
                    if: failed = 0 && arena\\emits = 0
                        failed := ModifierMarks\\arena_block_to_int\\laid(arena at)
                Memory\\address\\free(steps)
''')
wr('kernel/builder.lm2',s)
# the builder works in an arena of its own (base233), and the Emit makes the graph again in the owner's: the marks are set there, by the written form of what was made
O='builder :@KernelArena Message\\canonical_chunk_size\\open(Types\\arena_to_ref_KernelArena\\canonical(arena) arena\\chunk_size)\n                if: builder = 0\n                    return: %s\n'
ed('kernel/l1_graph.lm2',[(O%'0',O%'0'+'                builder\\emits := 1\n')])
ed('kernel/builder.lm2',[(O%'1',O%'1'+'                builder\\emits := 1\n')])
ed('kernel/emit.lm2',[('''                        Emit\\emit_to_int\\appended(emit)
''','''                        Emit\\emit_to_int\\appended(emit)
                    # after the cells of `behind`: a bare name in a block of the text means the declaration that stands beside it there
                    if: emit\\failed = 0
                        Emit\\emit_to_int\\modified(emit)
'''),('''                    owner\\bigint_written := owner\\bigint_class
                return: 0
''','''                    owner\\bigint_written := owner\\bigint_class
                return: 0
            # what stands in the block of a modifier is marked in the owner's arena (kernel/modifier_marks.lm2): the name of a block was taken when it was met, so only the blocks are asked further
            modified:
                i :size_t 0U
                while: i < emit\\count
                    if: emit\\names[i] != 0 && emit\\made[i] != 0 && Records\\value\\type_of((cast: (@byte) emit\\met[i])) = emit\\t_structure
                        if: ModifierMarks\\arena_name_to_int\\word(emit\\from (cast: (@KernelLmx) emit\\names[i])) >= 0 && ModifierMarks\\arena_block_to_int\\laid(emit\\to (cast: (@KernelLmx) emit\\made[i])) != 0
                            return: Emit\\emit_text_to_int\\fail(emit "no memory for the marks of the modifiers")
                    i += 1U
                return: 0
''')])
print('the tables of the modifiers, step 1')
