# apply_typetables.py KERNELFOLDER (over 231 as frozen, tree 9f23cd46, AFTER dev/k3-work/fifth/name-table/apply_table.py): the three tables whose rows were Structures
# become dense tables of kernel/row_table.lm2 (fable_pc's form, NAME-TABLE-FORM-20261228.md): the TYPE descriptions an arena made (width 1, oldest first), the
# conversions (width 3 {from, to, receiver}: «forbidden» is the description of the absence of a pointer in the receiver, an address as every other) and the common
# TYPEs (width 3 {left, right, common}). Conversions and common TYPEs stay one table for all actors, as before. ConversionIndex and three row records go
import io, os, subprocess, sys

kernel = sys.argv[1]
here = os.path.dirname(os.path.abspath(__file__))


def read(name):
    text = io.open(os.path.join(kernel, name), "r", encoding="utf-8", newline="").read()
    assert "\r" not in text, name
    return text


def write(name, text):
    io.open(os.path.join(kernel, name), "w", encoding="utf-8", newline="").write(text)


def swap(text, old, new, count=1, where=""):
    assert text.count(old) == count, (where, old[:90], text.count(old))
    return text.replace(old, new)


def cut(text, start, end, new, where=""):
    """from the start of `start` to the start of `end` is replaced by `new`"""
    assert text.count(start) == 1, (where, start[:90], text.count(start))
    a = text.index(start)
    b = text.index(end, a)
    return text[:a] + new + text[b:]


# ---------------------------------------------------------------- types.lm2
t = read("types.lm2")

# the start: no row is laid while the root is built; the cell of the table is empty until the table is made
t = cut(t, "                    index :size_t 0U\n                    previous :@KernelLmx 0\n                    while: index < 13U\n",
        "                    return: root\n", "", "types start loop")

# the table is made once the Array TYPE of pointers exists, with the rows of the start in the order in which they were made: the primaries, then the five after them
t = swap(t, r'''                roots\pointer_array := Types\arena_element_axes\intern(arena pointer axes)
                if: roots\pointer_array = 0
                    return: 1
''', r'''                roots\pointer_array := Types\arena_element_axes\intern(arena pointer axes)
                if: roots\pointer_array = 0 || Types\arena_type_rows_primary\laid(arena roots) != 0
                    return: 1
''', where="types lay the table")

# conversions: one cell for the table, no index
t = cut(t, "                    # the head slot and the index slot of the conversion rows, allocated like the slots for names\n",
        "                    roots\\common_rows := ", r'''                    # the cell of the table of conversions, empty: ConversionTable makes the table when a row is first stored
                    roots\conversions := (cast: (@@) Records\arena_description_bytes_alignment_source\write(arena pointer sizeof(@) sys.alignof(@) @empty))
                    if: roots\conversions = 0
                        return: 0
''', "types conversion cells")

# a new description joins the table
t = cut(t, "                row :@KernelLmx Records\\arena_description_parent_count\\create(arena, Types\\arena_to_ref_lmx\\structure(arena), arena\\root, sizeof(KernelLinkFields)",
        "                # the derived index of the rows by target", r'''                roots :@KernelRootFields (cast: (@KernelRootFields) arena\root\storage)
                if: Types\arena_type_rows_item\appended(arena roots item) != 0
                    return: 1
''', "types link")

# the index is built from the table: row numbers are ages, the oldest inserted first, so the newest heads its chain
t = cut(t, "                count :size_t 0U\n                row :@KernelLmx (cast: (@KernelLmx) (roots\\type_rows)@)\n                while: row != 0\n                    link :@KernelLinkFields (cast: (@KernelLinkFields) row\\storage)\n                    count := count + 1U\n",
        "                room :size_t 16U\n", r'''                table :@KernelLmx (cast: (@KernelLmx) (roots\type_rows)@)
                count :size_t RowTable\table_to_size_t\counted(table)
''', "types index count")
t = cut(t, "                at :size_t 0U\n                row := (cast: (@KernelLmx) (roots\\type_rows)@)\n                while: row != 0\n                    listed ",
        "                (roots\\type_index)@ := (cast: (@) index)\n", r'''                index\count := count
                index\room := room
                index\mask := room - 1U
                at :size_t 0U
                while: at < count
                    held :@@ RowTable\table_width_row_column_to_ref_ref\cell(table 1U at 0U)
                    item :@KernelLmx (cast: (@KernelLmx) held@)
                    index\rows[at] := (cast: (@) item)
                    fields :@KernelTypeFields (cast: (@KernelTypeFields) item\storage)
                    slot :size_t Names\address_to_size_t\hash((fields\target)@) & index\mask
                    index\links[at] := index\heads[slot]
                    index\heads[slot] := at + 1U
                    at := at + 1U
''', "types index fill")

# a join's rows, older than all of the arena's own, go into the made index at the end of their chains
t = cut(t, "        arena_type_index_older:\n", "        arena_type_index_check:\n", r'''        arena_type_index_older:
            roots :@KernelRootFields
            donor :@KernelLmx
            return: int
            # the rows that joined a root's table in front of its own (a donor's, older than all of them) into the made index, the donor's newest first, each the
            # oldest of its slot, so the row that stood before is still the first a walk finds; an index that is full is dropped and made again when next used
            joined:
                index :@KernelTypeIndex (cast: (@KernelTypeIndex) (roots\type_index)@)
                at :size_t RowTable\table_to_size_t\counted(donor)
                while: index != 0 && at > 0U
                    at := at - 1U
                    if: index\count >= index\room
                        (roots\type_index)@ := 0
                        return: 0
                    held :@@ RowTable\table_width_row_column_to_ref_ref\cell(donor 1U at 0U)
                    item :@KernelLmx (cast: (@KernelLmx) held@)
                    fields :@KernelTypeFields (cast: (@KernelTypeFields) item\storage)
                    slot :size_t Names\address_to_size_t\hash((fields\target)@) & index\mask
                    index\rows[index\count] := (cast: (@) item)
                    index\links[index\count] := 0U
                    if: index\heads[slot] = 0U
                        index\heads[slot] := index\count + 1U
                    else:
                        last :size_t index\heads[slot] - 1U
                        while: index\links[last] != 0U
                            last := index\links[last] - 1U
                        index\links[last] := index\count + 1U
                    index\count := index\count + 1U
                return: 0
        ---
        # THE DESCRIPTIONS AN ARENA MADE: a dense table of one word a row (kernel/row_table.lm2), the row number is the age. The root's cell holds the table, 0 while
        # the arena has made none
        arena_type_table:
            arena :@KernelArena
            roots :@KernelRootFields
            return: @KernelLmx
            made:
                table :@KernelLmx (cast: (@KernelLmx) (roots\type_rows)@)
                if: table != 0
                    return: table
                if: Types\arena_to_ref_lmx\pointer_array(arena) = 0
                    return: 0
                # an actor's arena starts small, as it pays for one description what it makes, and the canonical arena at once with room for the start's and more
                room :size_t 8U
                if: Types\arena_to_ref_KernelArena\canonical(arena) = arena
                    room := 64U
                table := RowTable\arena_kind_parent_next_width_room_to_ref_lmx\made(arena Types\arena_to_ref_lmx\pointer_array(arena) arena\root 0 1U room)
                (roots\type_rows)@ := table
                return: table
        ---
        arena_type_rows_item:
            arena :@KernelArena
            roots :@KernelRootFields
            item :@KernelLmx
            return: int
            # 0 where the description stands in the table, or where the start has not yet made the Array TYPE (it lays those rows itself)
            appended:
                if: Types\arena_to_ref_lmx\pointer_array(arena) = 0
                    return: 0
                table :@KernelLmx Types\arena_type_table\made(arena roots)
                if: table = 0
                    return: 1
                word :@ (cast: (@) item)
                if: RowTable\arena_table_width_row_to_long\append(arena table 1U @word) < 0L
                    return: 1
                return: 0
        ---
        arena_type_rows_primary:
            arena :@KernelArena
            roots :@KernelRootFields
            return: int
            # the rows of the start in the order in which they were made: the primaries, the four pointer descriptions, the Array TYPE of pointers
            laid:
                failed :int 0
                failed += Types\arena_type_rows_item\appended(arena roots roots\meta)
                failed += Types\arena_type_rows_item\appended(arena roots roots\size)
                failed += Types\arena_type_rows_item\appended(arena roots roots\pointer)
                failed += Types\arena_type_rows_item\appended(arena roots roots\structure)
                failed += Types\arena_type_rows_item\appended(arena roots roots\character)
                failed += Types\arena_type_rows_item\appended(arena roots roots\integer)
                failed += Types\arena_type_rows_item\appended(arena roots roots\unsigned_integer)
                failed += Types\arena_type_rows_item\appended(arena roots roots\long_integer)
                failed += Types\arena_type_rows_item\appended(arena roots roots\double_description)
                failed += Types\arena_type_rows_item\appended(arena roots roots\characters)
                failed += Types\arena_type_rows_item\appended(arena roots roots\absent_size)
                failed += Types\arena_type_rows_item\appended(arena roots roots\message)
                failed += Types\arena_type_rows_item\appended(arena roots roots\thread_type)
                failed += Types\arena_type_rows_item\appended(arena roots roots\thread_pointer)
                failed += Types\arena_type_rows_item\appended(arena roots roots\message_pointer)
                failed += Types\arena_type_rows_item\appended(arena roots roots\lmx_pointer)
                failed += Types\arena_type_rows_item\appended(arena roots roots\absent_pointer)
                failed += Types\arena_type_rows_item\appended(arena roots roots\pointer_array)
                # an index made while the table was not yet laid holds none of these
                (roots\type_index)@ := 0
                return: failed
        ---
''', "types index older")

# the test of the index walks the table
t = swap(t, r'''                row :@KernelLmx (cast: (@KernelLmx) (roots\type_rows)@)
                while: row != 0
                    link :@KernelLinkFields (cast: (@KernelLinkFields) row\storage)
                    item :@KernelLmx
                    item := link\value
                    fields :@KernelTypeFields (cast: (@KernelTypeFields) item\storage)
                    listed := listed + 1U
''', r'''                table :@KernelLmx (cast: (@KernelLmx) (roots\type_rows)@)
                at_row :size_t 0U
                while: at_row < RowTable\table_to_size_t\counted(table)
                    held :@@ RowTable\table_width_row_column_to_ref_ref\cell(table 1U at_row 0U)
                    item :@KernelLmx (cast: (@KernelLmx) held@)
                    fields :@KernelTypeFields (cast: (@KernelTypeFields) item\storage)
                    listed := listed + 1U
''', where="types verify head")
t = swap(t, r'''                        wrong := wrong + 1
                    row := (cast: (@KernelLmx) (link\next)@)
                counted :size_t 0U
''', r'''                        wrong := wrong + 1
                    at_row := at_row + 1U
                counted :size_t 0U
''', where="types verify tail")

# the two walks used where the index could not be made: newest first
t = swap(t, r'''                    row :@KernelLmx 0
                    if: roots\type_rows != 0
                        row := (cast: (@KernelLmx) (roots\type_rows)@)
                    while: row != 0
                        link :@KernelLinkFields (cast: (@KernelLinkFields) row\storage)
                        if: item_to_int\matches(link\value) != 0
                            return: link\value
                        row := (cast: (@KernelLmx) (link\next)@)
''', r'''                    table :@KernelLmx 0
                    if: roots\type_rows != 0
                        table := (cast: (@KernelLmx) (roots\type_rows)@)
                    at_row :size_t RowTable\table_to_size_t\counted(table)
                    while: at_row > 0U
                        at_row := at_row - 1U
                        held :@@ RowTable\table_width_row_column_to_ref_ref\cell(table 1U at_row 0U)
                        if: item_to_int\matches((cast: (@KernelLmx) held@)) != 0
                            return: (cast: (@KernelLmx) held@)
''', where="types walk canonical")
t = swap(t, r'''                    row :@KernelLmx (cast: (@KernelLmx) (roots\type_rows)@)
                    while: row != 0
                        link :@KernelLinkFields (cast: (@KernelLinkFields) row\storage)
                        if: item_to_int\matches(link\value) != 0
                            return: link\value
                        row := (cast: (@KernelLmx) (link\next)@)
''', r'''                    table :@KernelLmx (cast: (@KernelLmx) (roots\type_rows)@)
                    at_row :size_t RowTable\table_to_size_t\counted(table)
                    while: at_row > 0U
                        at_row := at_row - 1U
                        held :@@ RowTable\table_width_row_column_to_ref_ref\cell(table 1U at_row 0U)
                        if: item_to_int\matches((cast: (@KernelLmx) held@)) != 0
                            return: (cast: (@KernelLmx) held@)
''', where="types walk made_here")
write("types.lm2", t)

# ---------------------------------------------------------------- collection.lm2
c = read("collection.lm2")
c = cut(c, "                    # the rows of the descriptions that this arena made itself: a row keeps its description",
        "                    if: state_value_ref_to_int\\push(state, (roots\\owner)@) != 0",
        r'''                    # the dense tables of the roots: the descriptions this arena made (`find` and `intern` answer them), the conversions and the common TYPEs. A table
                    # of the kernel's rows may stand in a sealed chunk that a mark does not pass through, so its Array, its count and every value are named
                    if: state_table_width_to_int\kept(state (cast: (@KernelLmx) (roots\type_rows)@) 1U) != 0 || state_table_width_to_int\kept(state (cast: (@KernelLmx) (roots\conversions)@) 3U) != 0 || state_table_width_to_int\kept(state (cast: (@KernelLmx) (roots\common_rows)@) 3U) != 0
                        return: 1
''', "collection rows")
anchor = "        state_value_ref_to_int:\n"
c = swap(c, anchor, r'''        state_table_width_to_int:
            state :@KernelLmx
            table :@KernelLmx
            width :size_t
            return: int
            kept:
                if: table = 0
                    return: 0
                parts :@@ (cast: (@@) table\storage)
                if: state_value_ref_to_int\push(state (cast: (@) table)) != 0 || state_value_ref_to_int\push(state parts[0]) != 0 || state_value_ref_to_int\push(state parts[1]) != 0
                    return: 1
                at :size_t 0U
                while: at < RowTable\table_to_size_t\counted(table)
                    column :size_t 0U
                    while: column < width
                        held :@@ RowTable\table_width_row_column_to_ref_ref\cell(table width at column)
                        if: state_value_ref_to_int\push(state held@) != 0
                            return: 1
                        column := column + 1U
                    at := at + 1U
                return: 0
        ---
''' + anchor, where="collection method")
write("collection.lm2", c)

# ---------------------------------------------------------------- ownership.lm2
o = read("ownership.lm2")
o = swap(o, r'''                if: (roots\type_rows)@ = 0
                    return: Ownership\destination_source_to_int\splice(destination source)
''', r'''                if: RowTable\table_to_size_t\counted((cast: (@KernelLmx) (roots\type_rows)@)) = 0U
                    return: Ownership\destination_source_to_int\splice(destination source)
''', where="ownership empty")
# what apply writes is allocated here: a table of the scratch for the rows that stay, and room in the destination's table for them
o = swap(o, r'''                # `apply` writes the source before the splice: the splice cannot refuse after the preflight (its one fallible step, the release of the source's activation context, was asked there)
''', r'''                # what `apply` writes into is made now, so that it allocates nothing: a table of the scratch for the rows that stay, and room for them in the destination's table
                total :size_t RowTable\table_to_size_t\counted((cast: (@KernelLmx) (roots\type_rows)@))
                into_roots :@KernelRootFields (cast: (@KernelRootFields) destination\root\storage)
                plan\rows := RowTable\arena_kind_parent_next_width_room_to_ref_lmx\made(scratch Types\arena_to_ref_lmx\pointer_array(destination) scratch\root 0 1U total)
                if: plan\rows = 0
                    Arena\arena\release(scratch)
                    return: status\invalid
                # the destination pays only for the rows that stay: where every row has its equal there, it gets no table and no room
                staying :size_t total - plan\pairs
                if: staying != 0U
                    into_table :@KernelLmx Types\arena_type_table\made(destination into_roots)
                    if: into_table = 0 || RowTable\arena_table_width_extra_to_int\reserve(destination into_table 1U staying) != 0
                        Arena\arena\release(scratch)
                        return: status\invalid
                    ---
                # `apply` writes the source before the splice: the splice cannot refuse after the preflight (its one fallible step, the release of the source's activation context, was asked there)
''', where="ownership reserve")
o = cut(o, "                total :size_t 0U\n                row :@KernelLmx (cast: (@KernelLmx) (roots\\type_rows)@)\n",
        "                    described :@KernelTypeFields (cast: (@KernelTypeFields) item\\storage)\n",
        r'''                table :@KernelLmx (cast: (@KernelLmx) (roots\type_rows)@)
                total :size_t RowTable\table_to_size_t\counted(table)
                plan\from := (cast: (@@) Arena\arena_count_alignment\allocate(scratch total * sizeof(@) sys.alignof(@)))
                plan\into := (cast: (@@) Arena\arena_count_alignment\allocate(scratch total * sizeof(@) sys.alignof(@)))
                if: plan\from = 0 || plan\into = 0
                    return: 1
                at :size_t 0U
                while: at < total
                    held :@@ RowTable\table_width_row_column_to_ref_ref\cell(table 1U at 0U)
                    item :@KernelLmx (cast: (@KernelLmx) held@)
                    at := at + 1U
''', "ownership pairs")
o = cut(o, "            # the plan written: the dropped rows leave the source's list", "        ---\n        arena:\n",
        r'''            # the plan written: the rows that stay, oldest first, are read into the scratch's table (the words are relocated after), the words are relocated, and
            # those rows go in front of the destination's: `find` and a later attach take the newest row of a key, so the accepted description stands before a kept
            # duplicate of it, and the order is relied on
            apply:
                roots :@KernelRootFields (cast: (@KernelRootFields) source\root\storage)
                table :@KernelLmx (cast: (@KernelLmx) (roots\type_rows)@)
                total :size_t RowTable\table_to_size_t\counted(table)
                at :size_t 0U
                while: at < total
                    held :@@ RowTable\table_width_row_column_to_ref_ref\cell(table 1U at 0U)
                    if: Ownership\plan_value_to_ref\stands(plan held@) = 0
                        word :@ held@
                        if: RowTable\arena_table_width_row_to_long\append(scratch plan\rows 1U @word) < 0L
                            return: 1
                        ---
                    at := at + 1U
                if: plan\words != 0
                    word_at :size_t 0U
                    while: word_at < plan\words\count
                        slot :@@ (cast: (@@) plan\words\items[word_at])
                        slot@ := Ownership\plan_value_to_ref\stands(plan slot@)
                        word_at := word_at + 1U
                into :@KernelRootFields (cast: (@KernelRootFields) destination\root\storage)
                if: RowTable\table_to_size_t\counted(plan\rows) != 0U
                    if: RowTable\arena_table_width_donor_to_int\prepend(destination (cast: (@KernelLmx) (into\type_rows)@) 1U plan\rows) != 0
                        return: 1
                    ---
                (roots\type_rows)@ := 0
                (roots\type_index)@ := 0
                # the rows that joined are the oldest of their targets
                Types\arena_type_index_older\joined(into plan\rows)
                return: 0
''', "ownership apply")
write("ownership.lm2", o)

# ---------------------------------------------------------------- conversion_table.lm2
v = read("conversion_table.lm2")
v = swap(v, r'''# no converter checks the value; only a converter that the program supplies can check and refuse. A stored row is a
# record of its from and to descriptors, its receiver, whether the pair is forbidden and the older record of the same from; the
# general index keeps one row per from, by the address of the from, and that row holds the newest record of the from.
''', r'''# no converter checks the value; only a converter that the program supplies can check and refuse. The table is a dense table of
# the arena (kernel/row_table.lm2) of three words a row {from, to, receiver}, appended only, the newest row of a pair answering; a
# receiver is 0 where none is authored, and the description of the absence of a pointer where the pair is forbidden.
''', where="conversion head")
v = cut(v, "            # the row of a pair of descriptors: 0, or 1 where memory is short\n", "        ---\n        # THE PRIMITIVE CONVERSIONS",
        r'''            # the row of a pair of descriptors: 0, or 1 where memory is short
            stored:
                roots :@KernelRootFields (cast: (@KernelRootFields) arena\root\storage)
                table :@KernelLmx (cast: (@KernelLmx) (roots\conversions)@)
                if: table = 0
                    table := RowTable\arena_kind_parent_next_width_room_to_ref_lmx\made(arena Types\arena_to_ref_lmx\pointer_array(arena) arena\root 0 3U 16U)
                    if: table = 0
                        return: 1
                    (roots\conversions)@ := table
                number :long RowTable\arena_table_width_to_long\opened(arena table 3U)
                if: number < 0L
                    return: 1
                at :size_t (cast: (size_t) number)
                failed :int RowTable\arena_table_cell_word_to_int\written(arena table RowTable\table_width_row_column_to_ref_ref\cell(table 3U at 0U) (cast: (@) source))
                failed += RowTable\arena_table_cell_word_to_int\written(arena table RowTable\table_width_row_column_to_ref_ref\cell(table 3U at 1U) (cast: (@) target))
                if: forbidden != 0
                    failed += RowTable\arena_table_cell_word_to_int\written(arena table RowTable\table_width_row_column_to_ref_ref\cell(table 3U at 2U) (cast: (@) Types\arena_to_ref_lmx\absent_pointer(arena)))
                return: failed
''', "conversion stored")
v = cut(v, "        row:\n            arena :@KernelArena\n            @KernelLmx: from to\n            return: @KernelLmx\n", "        ---\n        admits:\n",
        r'''        row:
            arena :@KernelArena
            @KernelLmx: from to
            return: long
            # the number of the newest row of the pair, -1 where the table has none
            find:
                if: arena = 0 || from = 0 || to = 0
                    return: -1L
                roots :@KernelRootFields (cast: (@KernelRootFields) arena\root\storage)
                table :@KernelLmx (cast: (@KernelLmx) (roots\conversions)@)
                at :size_t RowTable\table_to_size_t\counted(table)
                while: at > 0U
                    at := at - 1U
                    first :@@ RowTable\table_width_row_column_to_ref_ref\cell(table 3U at 0U)
                    second :@@ RowTable\table_width_row_column_to_ref_ref\cell(table 3U at 1U)
                    if: first@ = (cast: (@) from) && second@ = (cast: (@) to)
                        return: (cast: (long) at)
                return: -1L
''', "conversion find")
v = swap(v, r'''                candidate :@KernelLmx ConversionTable\row\find(arena from to)
                if: candidate != 0
                    record :@KernelConversionFields (cast: (@KernelConversionFields) candidate\storage)
                    return: (cast: (int) (record\forbidden = 0))
''', r'''                candidate :long ConversionTable\row\find(arena from to)
                if: candidate >= 0L
                    roots :@KernelRootFields (cast: (@KernelRootFields) arena\root\storage)
                    held :@@ RowTable\table_width_row_column_to_ref_ref\cell((cast: (@KernelLmx) (roots\conversions)@) 3U (cast: (size_t) candidate) 2U)
                    return: (cast: (int) (held@ != (cast: (@) Types\arena_to_ref_lmx\absent_pointer(arena))))
''', where="conversion admits")
assert "ConversionIndex" not in v
write("conversion_table.lm2", v)

# ---------------------------------------------------------------- common_table.lm2
m = read("common_table.lm2")
m = swap(m, "program writes the conversion. A row is its two TYPEs, their common one and the older row; the arena's roots hold the newest.\n",
         "program writes the conversion. The table is a dense table of the arena (kernel/row_table.lm2) of three words a row {left, right, common}, appended only.\n", where="common head")
m = cut(m, "                record :@KernelLmx Records\\arena_description_parent_count\\create(", "        ---\n        arena_left_right_to_ref_lmx:\n",
        r'''                roots :@KernelRootFields (cast: (@KernelRootFields) arena\root\storage)
                table :@KernelLmx (cast: (@KernelLmx) (roots\common_rows)@)
                if: table = 0
                    table := RowTable\arena_kind_parent_next_width_room_to_ref_lmx\made(arena Types\arena_to_ref_lmx\pointer_array(arena) arena\root 0 3U 16U)
                    if: table = 0
                        return: 1
                    (roots\common_rows)@ := table
                number :long RowTable\arena_table_width_to_long\opened(arena table 3U)
                if: number < 0L
                    return: 1
                at :size_t (cast: (size_t) number)
                failed :int RowTable\arena_table_cell_word_to_int\written(arena table RowTable\table_width_row_column_to_ref_ref\cell(table 3U at 0U) (cast: (@) first))
                failed += RowTable\arena_table_cell_word_to_int\written(arena table RowTable\table_width_row_column_to_ref_ref\cell(table 3U at 1U) (cast: (@) second))
                failed += RowTable\arena_table_cell_word_to_int\written(arena table RowTable\table_width_row_column_to_ref_ref\cell(table 3U at 2U) (cast: (@) made))
                return: failed
''', "common add")
m = swap(m, r'''                row :@KernelLmx (cast: (@KernelLmx) (roots\common_rows)@)
                while: row != 0
                    fields :@KernelCommonFields (cast: (@KernelCommonFields) row\storage)
                    if: fields\left = left && fields\right = right
                        return: fields\common
                    row := fields\next
                return: 0
''', r'''                table :@KernelLmx (cast: (@KernelLmx) (roots\common_rows)@)
                at :size_t RowTable\table_to_size_t\counted(table)
                while: at > 0U
                    at := at - 1U
                    one :@@ RowTable\table_width_row_column_to_ref_ref\cell(table 3U at 0U)
                    two :@@ RowTable\table_width_row_column_to_ref_ref\cell(table 3U at 1U)
                    if: one@ = (cast: (@) left) && two@ = (cast: (@) right)
                        both :@@ RowTable\table_width_row_column_to_ref_ref\cell(table 3U at 2U)
                        return: (cast: (@KernelLmx) both@)
                return: 0
''', where="common find")
write("common_table.lm2", m)

# ---------------------------------------------------------------- layout.lm2
l = read("layout.lm2")
l = swap(l, r'''            # the head and the index of the conversion table's rows, keyed by the descriptor of their from
            conversion_head :@@, conversion_index :@@
''', r'''            # the cell of the dense table of conversions (kernel/conversion_table.lm2), 0 while there is none
            conversions :@@
''', where="layout cells")
l = swap(l, "            # the cell of the newest row of the table of common TYPEs, 0 while there is none\n",
         "            # the cell of the dense table of common TYPEs, 0 while there is none\n", where="layout common")
# the three row records go, from the comment of the first through the last line of the third (what follows them differs between trees)
first = l.index("        # An indexed primitive-conversion association; not used for names.\n")
third = l.index("        KernelCommonFields:\n", first)
last = "            next :@KernelLmx\n"
l = l[:first] + l[l.index(last, third) + len(last):]
l = swap(l, "            kept :@KernelSet\n            sealed :int, again :int\n",
         "            kept :@KernelSet\n            sealed :int, again :int\n            # the table of the scratch that takes the descriptions which stay (kernel/ownership.lm2)\n            rows :@KernelLmx\n",
         where="layout plan")
write("layout.lm2", l)

os.remove(os.path.join(kernel, "conversion_index.lm2"))

# ---------------------------------------------------------------- tests
tests = os.path.join(kernel, "..", "tests")


def test_read(name):
    text = io.open(os.path.join(tests, name), "r", encoding="utf-8", newline="").read()
    assert "\r" not in text, name
    return text


def test_write(name, text):
    io.open(os.path.join(tests, name), "w", encoding="utf-8", newline="").write(text)


k = test_read("conversion_table.lm2")
k = cut(k, "        from_row :@KernelLmx ConversionIndex", "        if: ConversionTable\\row\\find(arena int_type int_type) != 0\n",
        r'''        rows :@KernelLmx (cast: (@KernelLmx) (roots\conversions)@)
        at :size_t RowTable\table_to_size_t\counted(rows)
        newest :long -1L
        while: at > 0U && newest < 0L
            at := at - 1U
            left :@@ RowTable\table_width_row_column_to_ref_ref\cell(rows 3U at 0U)
            if: left@ = (cast: (@) int_type)
                newest := (cast: (long) at)
        if: newest < 0L
            return: 20
        right :@@ RowTable\table_width_row_column_to_ref_ref\cell(rows 3U (cast: (size_t) newest) 1U)
        if: right@ != (cast: (@) void_type)
            return: 21
''', "test newest")
k = swap(k, r'''        if: ConversionTable\row\find(arena int_type int_type) != 0
            return: 22
        if: ConversionIndex\head_index_key\find(roots\conversion_head roots\conversion_index long_type) != 0
            return: 23
        if: ConversionTable\row\find(arena int_type long_type) != 0
''', r'''        if: ConversionTable\row\find(arena int_type int_type) >= 0L
            return: 22
        at := RowTable\table_to_size_t\counted(rows)
        while: at > 0U
            at := at - 1U
            from_cell :@@ RowTable\table_width_row_column_to_ref_ref\cell(rows 3U at 0U)
            if: from_cell@ = (cast: (@) long_type)
                return: 23
        if: ConversionTable\row\find(arena int_type long_type) >= 0L
''', where="test from long")
k = swap(k, r'''        if: ConversionTable\row\find(arena void_type int_type) = 0
''', r'''        if: ConversionTable\row\find(arena void_type int_type) < 0L
''', where="test void")
k = swap(k, r'''        if: ConversionTable\row\find(arena missing int_type) != 0
''', r'''        if: ConversionTable\row\find(arena missing int_type) >= 0L
''', where="test missing")
k = swap(k, r'''        if: ConversionTable\row\find(arena int_type uchar_type) != 0
''', r'''        if: ConversionTable\row\find(arena int_type uchar_type) >= 0L
''', where="test uchar")
k = swap(k, r'''        if: ConversionTable\row\find(arena int_type long_type) != 0 || ConversionTable\row\find(arena long_type int_type) != 0
''', r'''        if: ConversionTable\row\find(arena int_type long_type) >= 0L || ConversionTable\row\find(arena long_type int_type) >= 0L
''', where="test both")
test_write("conversion_table.lm2", k)

p = test_read("physical.lm2")
p = swap(p, r'''            @KernelLmx:
                types_before := (cast: (@KernelLmx) (roots\type_rows)@)
''', r'''            counted_before :size_t RowTable\table_to_size_t\counted((cast: (@KernelLmx) (roots\type_rows)@))
            @KernelLmx:
                types_before := (cast: (@KernelLmx) (roots\type_rows)@)
''', where="physical before")
p = swap(p, r'''|| (roots\type_rows)@ != types_before
''', r'''|| (roots\type_rows)@ != types_before || RowTable\table_to_size_t\counted(types_before) != counted_before
''', where="physical check")
test_write("physical.lm2", p)

q = test_read("conversion_rule.lm2")
q = swap(q, r'''            if: ConversionTable\row\find(arena from_type to_type) != 0
''', r'''            if: ConversionTable\row\find(arena from_type to_type) >= 0L
''', where="rule test")
test_write("conversion_rule.lm2", q)

y = test_read("types_arenas.lm2")
y = swap(y, r'''            row :@KernelLmx (cast: (@KernelLmx) (roots\type_rows)@)
            count :size_t 0U
            while: row != 0
                count := count + 1U
                link :@KernelLinkFields (cast: (@KernelLinkFields) row\storage)
                row := (cast: (@KernelLmx) (link\next)@)
            return: count
''', r'''            return: RowTable\table_to_size_t\counted((cast: (@KernelLmx) (roots\type_rows)@))
''', where="arenas test")
test_write("types_arenas.lm2", y)

# a tree whose size test takes a row record that is gone takes the link record, which stays
z = test_read("interpreter_sizes.lm2")
if "KernelIndexedAssociationFields" in z:
    test_write("interpreter_sizes.lm2", z.replace("KernelIndexedAssociationFields", "KernelLinkFields"))

# the refused-allocations check caps the room it gives at 2048 bytes, a figure of the old records: the first description an arena of an actor makes now lays a table
# (about 192 bytes more than a row), so the cap is doubled; every refusal is still met and told
w = test_read("ownership.lm2")
w = swap(w, "                while: room <= 2048U\n", "                # 4096: the first TYPE an actor's arena makes lays a table of about 216 bytes where a row of 24 stood\n                while: room <= 4096U\n", where="ownership room cap")
test_write("ownership.lm2", w)

# the layout test is made again from the layout (its generator); run after every change of layout.lm2
tree = os.path.abspath(os.path.join(kernel, "..", "..", ".."))
# why the cap of the refused-allocations check is what it is, in the note of the row
rows_file = os.path.join(tree, "tools", "lmx_dev", "acceptance_cases.tsv")
table = io.open(rows_file, "r", encoding="utf-8", newline="").read()
why = "the cap of its refused-allocations check is 4096 bytes: the first TYPE an actor's arena makes lays a table of about 216 bytes where a row of 24 stood"
lines = table.split("\n")
own = [n for n, line in enumerate(lines) if line.startswith("ownership\townership.lm2\t")]
assert len(own) == 1, own
fields = lines[own[0]].split("\t")
fields = fields[:4] + [(fields[4] + "; " if len(fields) > 4 and fields[4] else "") + why]
lines[own[0]] = "\t".join(fields)
io.open(rows_file, "w", encoding="utf-8", newline="").write("\n".join(lines))
layout = os.path.join(tree, "tools", "layout_src.sh")
script = io.open(layout, "r", encoding="utf-8", newline="").read()
script = swap(script, "types common_table conversion_index conversion_table", "types common_table conversion_table", where="layout_src")
io.open(layout, "w", encoding="utf-8", newline="").write(script)
subprocess.run([sys.executable, "-I", os.path.join(here, "..", "cloud-opus", "gen", "places.py"), tree, os.path.join(tests, "sljit_places.lm2")], check=True, stdout=subprocess.DEVNULL)
print("ok the TYPE rows, the conversions and the common TYPEs are dense tables")
