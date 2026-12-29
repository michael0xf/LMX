# apply_tables_three.py TREE, over refs/opus/232L (the author, 29 December, through opus: «доведите таблицы графа до состояния по ТЗ»; dev/k3-actors/fable/NAME-TABLE-FORM-20261228.md:
# «The table as a whole is an ordinary Structure with its TypeRef: a dense Array of rows ... Nothing of it is raw bytes of the arena»). Three service structures that stood in raw bytes
# of the arena become tables of RowTable:
#   1. the index of the TYPE rows by their target (KernelTypeIndex, three raw arrays and a raw header): a hashed table of width 2 {target, row}, several rows of one target;
#   2. the kept signs of the language (roots signs_cache): a table of numbers of width 2 {name, the four numbers and the kind packed};
#   3. the chain of the hidden code (arena code_hidden, a raw piece of two cells a method): a hashed set of width 1.
import io, os, subprocess, sys

tree = sys.argv[1]
kernel = os.path.join(tree, "lmx-dev", "kernel-3", "kernel")
files = {}


def read(name):
    if name not in files:
        files[name] = io.open(os.path.join(kernel, name), "r", encoding="utf-8", newline="").read()
        assert "\r" not in files[name], name
    return files[name]


def swap(name, old, new, count=1):
    s = read(name)
    assert s.count(old) == count, (name, s.count(old), count, old[:120])
    files[name] = s.replace(old, new)


def cut(name, first, stop, new):
    # the block from the line `first` up to, not including, the line `stop`
    s = read(name)
    a = s.index(first)
    b = s.index(stop, a + len(first))
    assert s.count(first) == 1, (name, first)
    files[name] = s[:a] + new + s[b:]


# ---- RowTable: several rows of one key -------------------------------------------------------------------------------------------------------------------------------
swap("row_table.lm2", r'''        journal_entry:
            journal :@KernelTableJournal
''', r'''        # SEVERAL ROWS OF ONE KEY in a hashed table of width 2 (the index of the TYPE rows by their target): a row goes into the first free slot of its key's run, so of the rows of
        # one key the one added first is met first. Nothing is journalled and nothing grows: such a table is derived from other rows and is made again instead. 0, or 1 where it is full
        table_key_word_to_int:
            table :@KernelLmx
            key :@
            word :@
            return: int
            added:
                counted :@size_t (cast: (@size_t) ((cast: (@@) table\storage))[1])
                rows :@KernelLmx (cast: (@KernelLmx) ((cast: (@@) table\storage))[0])
                slots :@@ (cast: (@@) rows\storage)
                mask :size_t length(rows) / 2U - 1U
                if: (counted@ + 1U) * 4U > (mask + 1U) * 3U
                    return: 1
                at :size_t (Names\address_to_size_t\hash(key) & mask)
                while: slots[at * 2U] != 0
                    at := (at + 1U) & mask
                slots[at * 2U + 1U] := word
                slots[at * 2U] := key
                counted@ := counted@ + 1U
                return: 0
        ---
        # the next row of the key: at@ is (size_t) -1 at the first call and is left on the row given. The address of the row's word, 0 after the last
        table_key_at_to_ref_ref:
            table :@KernelLmx
            key :@
            at :@size_t
            return: @@
            next:
                rows :@KernelLmx (cast: (@KernelLmx) ((cast: (@@) table\storage))[0])
                slots :@@ (cast: (@@) rows\storage)
                mask :size_t length(rows) / 2U - 1U
                here :size_t (Names\address_to_size_t\hash(key) & mask)
                if: at@ <= mask
                    here := (at@ + 1U) & mask
                while: slots[here * 2U] != 0
                    if: slots[here * 2U] = key
                        at@ := here
                        return: slots + (here * 2U + 1U)
                    here := (here + 1U) & mask
                return: 0
        ---
        journal_entry:
            journal :@KernelTableJournal
''')

# ---- 1. the index of the TYPE rows -----------------------------------------------------------------------------------------------------------------------------------
swap("layout.lm2", r'''        KernelTypeIndex:
            heads :@size_t
            links :@size_t
            rows :@@
            count :size_t, room :size_t, mask :size_t
''', "")
s = read("layout.lm2")
for line in s.split("\n"):
    if "the cell of a KernelTypeIndex" in line:
        swap("layout.lm2", line, line.replace("the cell of a KernelTypeIndex", "the cell of a table {target, row}"))

swap("types.lm2", r'''                index :@KernelTypeIndex (cast: (@KernelTypeIndex) (roots\type_index)@)
                if: index != 0
                    if: index\count >= index\room
                        (roots\type_index)@ := 0
                    else:
                        slot :size_t Names\address_to_size_t\hash((cast: (@) target)) & index\mask
                        index\rows[index\count] := (cast: (@) item)
                        index\links[index\count] := index\heads[slot]
                        index\count := index\count + 1U
                        index\heads[slot] := index\count
                return: 0
''', r'''                index :@KernelLmx (cast: (@KernelLmx) (roots\type_index)@)
                if: index != 0 && Types\table_item_to_int\indexed(index item) != 0
                    (roots\type_index)@ := 0
                return: 0
''')

lookup_old_first = r'''                if: index != 0
                    entry :size_t index\heads[Names\address_to_size_t\hash((cast: (@) target)) & index\mask]
                    while: entry != 0U
                        item :@KernelLmx
                        item := (cast: (@KernelLmx) index\rows[entry - 1U])
                        if: item_to_int\matches(item) != 0
                            return: item
                        entry := index\links[entry - 1U]
                else:
'''
lookup_new = r'''                if: index != 0
                    key :@ (cast: (@) target)
                    if: key = 0
                        key := (cast: (@) index)
                    seen :size_t (cast: (size_t) -1)
                    row_of :@@ RowTable\table_key_at_to_ref_ref\next(index key @seen)
                    while: row_of != 0
                        item :@KernelLmx
                        item := (cast: (@KernelLmx) row_of@)
                        if: item_to_int\matches(item) != 0
                            return: item
                        row_of := RowTable\table_key_at_to_ref_ref\next(index key @seen)
                else:
'''
swap("types.lm2", lookup_old_first, lookup_new, 2)
swap("types.lm2", r'''                index :@KernelTypeIndex 0
                if: arena = canonical
                    index := Types\arena_type_index\ready(canonical roots)
                else:
                    index := (cast: (@KernelTypeIndex) (roots\type_index)@)
''', r'''                index :@KernelLmx 0
                if: arena = canonical
                    index := Types\arena_type_index\ready(canonical roots)
                else:
                    index := (cast: (@KernelLmx) (roots\type_index)@)
''')
swap("types.lm2", r'''                index :@KernelTypeIndex Types\arena_type_index\ready(arena roots)
''', r'''                index :@KernelLmx Types\arena_type_index\ready(arena roots)
''')

cut("types.lm2", "        arena_type_index:\n", "        arena_type_table:\n", r'''        # THE INDEX OF THE TYPE ROWS by their target: a table of the graph, {target, row} a row, several rows of one target. It is derived from the rows of type_rows: dropped by a
        # collection, a return to a checkpoint, a join that fills it, and made again when next asked. A row with no target stands under the table's own address
        table_item_to_int:
            table :@KernelLmx
            item :@KernelLmx
            return: int
            indexed:
                fields :@KernelTypeFields (cast: (@KernelTypeFields) item\storage)
                key :@ (cast: (@) (fields\target)@)
                if: key = 0
                    key := (cast: (@) table)
                return: RowTable\table_key_word_to_int\added(table key (cast: (@) item))
        ---
        arena_type_index:
            arena :@KernelArena
            roots :@KernelRootFields
            return: @KernelLmx
            ready:
                index :@KernelLmx (cast: (@KernelLmx) (roots\type_index)@)
                if: index != 0
                    return: index
                return: Types\arena_type_index\build(arena roots)
            build:
                if: Types\arena_to_ref_lmx\pointer_array(arena) = 0
                    return: 0
                table :@KernelLmx (cast: (@KernelLmx) (roots\type_rows)@)
                count :size_t RowTable\table_to_size_t\counted(table)
                index :@KernelLmx RowTable\arena_kind_parent_next_width_room_to_ref_lmx\made(arena Types\arena_to_ref_lmx\pointer_array(arena) arena\root 0 2U count + 8U)
                if: index = 0
                    return: 0
                # the newest row first: of the rows of one target the newest is met first
                at :size_t count
                while: at > 0U
                    at := at - 1U
                    held :@@ RowTable\table_width_row_column_to_ref_ref\cell(table 1U at 0U)
                    if: Types\table_item_to_int\indexed(index (cast: (@KernelLmx) held@)) != 0
                        return: 0
                (roots\type_index)@ := (cast: (@) index)
                return: index
        ---
        arena_type_index_older:
            roots :@KernelRootFields
            donor :@KernelLmx
            return: int
            # the rows of a joined arena are the oldest of their targets: added after those that stand, the newest of them first
            joined:
                index :@KernelLmx (cast: (@KernelLmx) (roots\type_index)@)
                at :size_t RowTable\table_to_size_t\counted(donor)
                while: index != 0 && at > 0U
                    at := at - 1U
                    held :@@ RowTable\table_width_row_column_to_ref_ref\cell(donor 1U at 0U)
                    if: Types\table_item_to_int\indexed(index (cast: (@KernelLmx) held@)) != 0
                        (roots\type_index)@ := 0
                        return: 0
                return: 0
        ---
''')

cut("types.lm2", "        arena_type_index_check:\n", "        arena_family_bytes_alignment_target_shape_requirements_template_rank:\n", r'''        arena_type_index_check:
            arena :@KernelArena
            roots :@KernelRootFields
            return: int
            verify:
                index :@KernelLmx (cast: (@KernelLmx) (roots\type_index)@)
                if: index = 0
                    return: 0
                wrong :int 0
                listed :size_t 0U
                table :@KernelLmx (cast: (@KernelLmx) (roots\type_rows)@)
                at_row :size_t 0U
                while: at_row < RowTable\table_to_size_t\counted(table)
                    held :@@ RowTable\table_width_row_column_to_ref_ref\cell(table 1U at_row 0U)
                    item :@KernelLmx (cast: (@KernelLmx) held@)
                    fields :@KernelTypeFields (cast: (@KernelTypeFields) item\storage)
                    listed := listed + 1U
                    key :@ (cast: (@) (fields\target)@)
                    if: key = 0
                        key := (cast: (@) index)
                    found :int 0
                    seen :size_t (cast: (size_t) -1)
                    row_of :@@ RowTable\table_key_at_to_ref_ref\next(index key @seen)
                    while: row_of != 0
                        if: row_of@ = (cast: (@) item)
                            found := 1
                        row_of := RowTable\table_key_at_to_ref_ref\next(index key @seen)
                    if: found = 0
                        wrong := wrong + 1
                    at_row := at_row + 1U
                if: RowTable\table_to_size_t\counted(index) != listed
                    wrong := wrong + 1
                return: wrong
        ---
''')
assert "KernelTypeIndex" not in read("types.lm2")

# ---- 2. the kept signs -----------------------------------------------------------------------------------------------------------------------------------------------
swap("operations.lm2", r'''                if: cache != 0 && cache@ != 0
                    held :@byte (cast: (@byte) cache@)
                    rows :size_t ((cast: (@size_t) held)@)
                    copy :@ExpressionSign (cast: (@ExpressionSign) Memory\count_size\allocate(rows sizeof(ExpressionSign)))
                    if: copy = 0
                        return: 0
                    Memory\destination_source_count\copy((cast: (@byte) copy) held + sizeof(@) rows * sizeof(ExpressionSign))
                    count@ := rows
                    return: copy
''', r'''                if: cache != 0 && cache@ != 0
                    held :@KernelLmx (cast: (@KernelLmx) cache@)
                    rows :size_t RowTable\table_to_size_t\counted(held)
                    copy :@ExpressionSign (cast: (@ExpressionSign) Memory\count_size\allocate(rows sizeof(ExpressionSign)))
                    if: copy = 0
                        return: 0
                    taken :size_t 0U
                    while: taken < rows
                        sign :@ExpressionSign (copy + taken)
                        name_at :@@ RowTable\table_width_row_column_to_ref_ref\cell(held 2U taken 0U)
                        numbers_at :@@ RowTable\table_width_row_column_to_ref_ref\cell(held 2U taken 1U)
                        sign\name := (cast: (@KernelLmx) name_at@)
                        packed :size_t (cast: (size_t) (cast: (uintptr_t) numbers_at@))
                        sign\uses := (cast: (int) (packed & 255U))
                        sign\priority := (cast: (int) ((packed >> 8) & 255U))
                        sign\threshold := (cast: (int) ((packed >> 16) & 255U))
                        sign\rightward := (cast: (int) ((packed >> 24) & 1U))
                        sign\kind := (cast: (int) ((packed >> 25) & 127U))
                        taken := taken + 1U
                    count@ := rows
                    return: copy
''')
swap("operations.lm2", r'''                if: cache != 0
                    made :@byte Arena\arena_count_alignment\allocate(arena sizeof(@) + count@ * sizeof(ExpressionSign) sys.alignof(@))
                    if: made != 0
                        (cast: (@size_t) made)@ := count@
                        Memory\destination_source_count\copy(made + sizeof(@) (cast: (@byte) signs) count@ * sizeof(ExpressionSign))
                        cache@ := (cast: (@) made)
                return: signs
''', r'''                # keeping them is only a saving: where there is no room the next ask makes them again
                if: cache != 0
                    saved :int Operations\arena_sign_rows_to_int\kept(arena signs count@)
                return: signs
''')
swap("operations.lm2", r'''        arena_signs_count_to_int:
            arena :@KernelArena
            signs :@ExpressionSign
            count :@size_t
            return: int
''', r'''        # the signs kept in the graph of the arena: a table of numbers, {name, uses, priority, threshold, rightward and kind packed into one} a row; numbers that do not fit
        # their bits are not kept
        arena_sign_rows_to_int:
            arena :@KernelArena
            signs :@ExpressionSign
            count :size_t
            return: int
            kept:
                taken :size_t 0U
                while: taken < count
                    sign :@ExpressionSign (signs + taken)
                    if: sign\uses < 0 || sign\uses > 255 || sign\priority < 0 || sign\priority > 255 || sign\threshold < 0 || sign\threshold > 255 || sign\rightward < 0 || sign\rightward > 1 || sign\kind < 0 || sign\kind > 127
                        return: 1
                    taken := taken + 1U
                shaped :@KernelTypeFields (cast: (@KernelTypeFields) Types\arena_to_ref_lmx\pointer_array(arena)\storage)
                numbers :@KernelLmx Types\arena_element_axes\intern(arena Types\arena_to_ref_lmx\size(arena) (cast: (@KernelLmx) (shaped\axes)@))
                if: numbers = 0
                    return: 1
                table :@KernelLmx RowTable\arena_kind_parent_next_width_room_to_ref_lmx\made(arena numbers arena\root 0 2U count / 2U + 1U)
                if: table = 0
                    return: 1
                taken := 0U
                while: taken < count
                    at_sign :@ExpressionSign (signs + taken)
                    number :long RowTable\arena_table_width_to_long\opened(arena table 2U)
                    if: number < 0L
                        return: 1
                    packed :size_t (cast: (size_t) at_sign\uses) | ((cast: (size_t) at_sign\priority) << 8) | ((cast: (size_t) at_sign\threshold) << 16) | ((cast: (size_t) at_sign\rightward) << 24) | ((cast: (size_t) at_sign\kind) << 25)
                    if: RowTable\arena_table_cell_word_to_int\written(arena table RowTable\table_width_row_column_to_ref_ref\cell(table 2U taken 0U) (cast: (@) at_sign\name)) != 0
                        return: 1
                    if: RowTable\arena_table_cell_word_to_int\written(arena table RowTable\table_width_row_column_to_ref_ref\cell(table 2U taken 1U) (cast: (@) (cast: (uintptr_t) packed))) != 0
                        return: 1
                    taken := taken + 1U
                roots :@KernelRootFields (cast: (@KernelRootFields) arena\root\storage)
                (roots\signs_cache)@ := (cast: (@) table)
                return: 0
        ---
        arena_signs_count_to_int:
            arena :@KernelArena
            signs :@ExpressionSign
            count :@size_t
            return: int
''')

# ---- 3. the hidden code ----------------------------------------------------------------------------------------------------------------------------------------------
swap("native_rows.lm2", r'''                hidden_link :@@ 0
                if: arena != 0
                    hidden_link := (cast: (@@) arena\code_hidden)
                while: hidden_link != 0
                    if: hidden_link[0] = address
                        Platform\text\abort("a call through a place that holds a method which takes places of the levels around it, where the call does not know them, is not written yet for compiled code")
                    hidden_link := (cast: (@@) hidden_link[1])
''', r'''                if: arena != 0 && arena\code_hidden != 0 && RowTable\table_width_key_to_ref_ref\find((cast: (@KernelLmx) arena\code_hidden) 1U address) != 0
                    Platform\text\abort("a call through a place that holds a method which takes places of the levels around it, where the call does not know them, is not written yet for compiled code")
''')
swap("native_rows.lm2", r'''                        if: Interpreter\arena_method_to_ref\hidden(arena (cast: (@KernelLmx) place[0])) = code
                            known :@@ (cast: (@@) Arena\arena_count_alignment\allocate(arena, 2U * sizeof(@), sys.alignof(@)))
                            if: known = 0
                                Platform\no_local_memory\end()
                            known[0] := code
                            known[1] := arena\code_hidden
                            arena\code_hidden := (cast: (@) known)
''', r'''                        if: Interpreter\arena_method_to_ref\hidden(arena (cast: (@KernelLmx) place[0])) = code
                            if: arena\code_hidden = 0
                                arena\code_hidden := (cast: (@) RowTable\arena_kind_parent_next_width_room_to_ref_lmx\made(arena Types\arena_to_ref_lmx\pointer_array(arena) arena\root 0 1U 8U))
                            if: arena\code_hidden = 0 || RowTable\arena_table_width_key_word_to_int\put(arena (cast: (@KernelLmx) arena\code_hidden) 1U code 0) != 0
                                Platform\no_local_memory\end()
''')
# the collector keeps the set: its keys are addresses of code, so only the table itself is marked
s = read("collection.lm2")
old = r'''if: state_table_to_int\named(state (cast: (@KernelLmx) (roots\names)@) 2U) != 0 || state_table_to_int\marked(state (cast: (@KernelLmx) (roots\spellings_index)@) 1U) != 0'''
assert s.count(old) == 1, s.count(old)
swap("collection.lm2", old, old + r''' || state_table_to_int\marked(state (cast: (@KernelLmx) arena\code_hidden) 1U) != 0''')

for name, body in sorted(files.items()):
    io.open(os.path.join(kernel, name), "w", encoding="utf-8", newline="").write(body)
# the test that compares the places of the kernel's records with the lowered ones is generated from the layout: made again, so that the record that is gone leaves it
generator = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "cloud-opus", "gen", "places.py")
subprocess.run([sys.executable, "-I", generator, tree, os.path.join(tree, "lmx-dev", "kernel-3", "tests", "sljit_places.lm2")], check=True)
print("ok three tables of the graph: " + " ".join(sorted(files)))
