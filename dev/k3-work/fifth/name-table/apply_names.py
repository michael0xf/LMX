# apply_names.py KERNELFOLDER: slices 1 and 2 of dev/k3-actors/fable/NAME-TABLE-FORM-20261228.md for the NAMES, over 231 as frozen (tree 9f23cd46) with apply_table.py
# laid first. The relation address -> name is one dense table (kernel/row_table.lm2), no Structure per name; the spellings are a second table of the strings alone. The
# tests beside the kernel (../tests) that read the rows are mended too. mac-opus's lines (native, reserves) are left as they are
import io, os, re, sys

kernel = sys.argv[1]
tests = os.path.join(os.path.dirname(os.path.abspath(kernel)), "tests")


def load(path):
    raw = io.open(path, encoding="utf-8", newline="").read()
    nl = "\r\n" if "\r\n" in raw else "\n"
    return raw.replace("\r\n", "\n"), nl


def save(path, text, nl):
    io.open(path, "w", encoding="utf-8", newline="").write(text.replace("\n", nl))


def mend(path, pairs):
    text, nl = load(path)
    for old, new, times in [(p[0], p[1], p[2] if len(p) > 2 else 1) for p in pairs]:
        assert text.count(old) == times, (os.path.basename(path), text.count(old), times, old)
        text = text.replace(old, new)
    save(path, text, nl)


def k(name):
    return os.path.join(kernel, name)


# ---------------------------------------------------------------- names.lm2
names, names_nl = load(k("names.lm2"))


def span(name):
    head = "\n        %s:\n" % name
    assert names.count(head) == 1, (name, names.count(head))
    start = names.index(head) + 1
    lines = names[:start].split("\n")[:-1]
    while lines and lines[-1].startswith("        #"):
        start -= len(lines.pop()) + 1
    stop = names.find("\n        ---\n", names.index(head) + 1)
    if stop < 0:
        return start, len(names), False
    return start, stop + len("\n        ---\n"), True


def group(name, new):
    # the group `name` with the comments above it gives way to new (its own comments first, no closing ---); new None removes it
    global names
    start, stop, closed = span(name)
    body = "" if new is None else new + ("        ---\n" if closed else "")
    names = names[:start] + body + names[stop:]


def inside(old, new):
    global names
    assert names.count(old) == 1, (names.count(old), old)
    names = names.replace(old, new)


first = names.index("# One primary address -> name relation per arena.")
stop = names.index("immutable:\n", first)
names = names[:first] + """# THE ONE RELATION address -> name of an arena (the contract 5.1; the author, 28 December: «address → name это таблица»). The key is the address of a value, never the
# address or index of a storage slot; the word is the address of the name's string. It is one dense table (kernel/row_table.lm2), a Structure in the arena of its graph:
# an entry is two words and nothing else, no Structure, header, TypeRef or link of its own. A second table holds the strings alone, placed by their text: one string for
# each spelling of the arena: a string names itself and has NO entry of its own in the first table, the second answers for it. A table is asked, then the sealed one behind it (the kernel's, made at the start and never written after). A collection sweeps the two, a
# checkpoint's return undoes what was written after the point, a join binds the donor's entries. Native L2 bodies never call Names as implicit variable-access machinery.
""" + names[stop:]

group("arena_address", """        arena_address:
            arena :@KernelArena
            address :@
            return: @KernelLmx
            lookup:
                if: arena = 0 || arena\\root = 0 || address = 0
                    return: 0
                roots :@KernelRootFields (cast: (@KernelRootFields) arena\\root\\storage)
                found :@@ RowTable\\table_width_key_to_ref_ref\\find((cast: (@KernelLmx) (roots\\names)@) 2U address)
                if: found != 0
                    return: (cast: (@KernelLmx) found@)
                return: Names\\arena_address_spelled\\itself(arena address)
            # the same read for an arena that other arenas read, the canonical one: a look writes nothing and makes no table
            held:
                return: lookup()
""")
group("arena_address_row", None)
group("arena_address_record", """        arena_address_record:
            arena :@KernelArena
            address :@
            record :@KernelLmx
            return: int
            bind:
                if: arena = 0 || arena\\root = 0 || address = 0 || record = 0
                    return: 1
                arena\\binds := arena\\binds + 1U
                if: address = (cast: (@) record) && Records\\value\\type_of((cast: (@byte) record)) = Types\\arena_to_ref_lmx\\characters(arena)
                    if: Names\\arena_spelled_to_int\\noted(arena record) != 0
                        return: 1
                    roots :@KernelRootFields (cast: (@KernelRootFields) arena\\root\\storage)
                    # the arena's string of its text names itself by the second table alone: an entry of a former name leaves
                    if: Names\\name_table_text\\find((cast: (@KernelLmx) (roots\\spellings_index)@) (cast: (@char) record\\storage) length(record)) = record
                        return: RowTable\\arena_table_width_key_to_int\\remove(arena (cast: (@KernelLmx) (roots\\names)@) 2U address)
                table :@KernelLmx Names\\arena_name_table\\made(arena 512U)
                if: table = 0
                    return: 1
                if: RowTable\\arena_table_width_key_word_to_int\\put(arena table 2U address (cast: (@) record)) != 0
                    return: 1
                return: Names\\arena_spelled_to_int\\noted(arena record)
        ---
        # A STRING NAMES ITSELF and has no entry: where the table of names has none for address, the table of strings answers. 0 where address is not the arena's string of its text
        arena_address_spelled:
            arena :@KernelArena
            address :@
            return: @KernelLmx
            itself:
                if: Arena\\arena_address\\held_value(arena (cast: (@byte) address)) = 0
                    return: 0
                record :@KernelLmx (cast: (@KernelLmx) address)
                if: Records\\value\\type_of((cast: (@byte) address)) != Types\\arena_to_ref_lmx\\characters(arena)
                    return: 0
                if: Arena\\arena_address\\in_array(arena (cast: (@byte) address)) != 0
                    return: 0
                roots :@KernelRootFields (cast: (@KernelRootFields) arena\\root\\storage)
                if: Names\\name_table_text\\find((cast: (@KernelLmx) (roots\\spellings_index)@) (cast: (@char) record\\storage) length(record)) = record
                    return: record
                return: 0
        ---
        # the table of the names of an arena, made where there is none, with room for room entries at least
        arena_name_table:
            arena :@KernelArena
            room :size_t
            return: @KernelLmx
            made:
                roots :@KernelRootFields (cast: (@KernelRootFields) arena\\root\\storage)
                table :@KernelLmx (cast: (@KernelLmx) (roots\\names)@)
                if: table != 0
                    return: table
                table := RowTable\\arena_kind_parent_next_width_room_to_ref_lmx\\made(arena Types\\arena_to_ref_lmx\\pointer_array(arena) arena\\root 0 2U room)
                if: table != 0
                    (roots\\names)@ := (cast: (@) table)
                return: table
        ---
        arena_spelling_table:
            arena :@KernelArena
            room :size_t
            return: @KernelLmx
            made:
                roots :@KernelRootFields (cast: (@KernelRootFields) arena\\root\\storage)
                table :@KernelLmx (cast: (@KernelLmx) (roots\\spellings_index)@)
                if: table != 0
                    return: table
                table := RowTable\\arena_kind_parent_next_width_room_to_ref_lmx\\made(arena Types\\arena_to_ref_lmx\\pointer_array(arena) arena\\root 0 1U room)
                if: table != 0
                    (roots\\spellings_index)@ := (cast: (@) table)
                return: table
        ---
        # a record that is a string is found by its text too: it goes into the table of the strings unless its text is there already
        arena_spelled_to_int:
            arena :@KernelArena
            record :@KernelLmx
            return: int
            noted:
                if: Records\\value\\type_of((cast: (@byte) record)) != Types\\arena_to_ref_lmx\\characters(arena)
                    return: 0
                table :@KernelLmx Names\\arena_spelling_table\\made(arena 512U)
                if: table = 0
                    return: 1
                return: Names\\arena_table_spelling_to_int\\put(arena table record)
""")
group("arena_names_reserve", """        # the table of names made wide once, before the first name of a text is bound, for the entries that the text will hold (about one for every 8 bytes of the text)
        arena_names_reserve:
            arena :@KernelArena
            rows :size_t
            return: int
            address_table:
                table :@KernelLmx Names\\arena_name_table\\made(arena rows)
                if: table = 0
                    return: 1
                while: RowTable\\table_width_to_size_t\\capacity(table 2U) < 2U * rows
                    if: RowTable\\arena_table_width_to_int\\grow(arena table 2U) != 0
                        return: 1
                return: 0
""")

inside("""                roots :@KernelRootFields (cast: (@KernelRootFields) arena\\root\\storage)
                table :@KernelNameIndex Names\\arena_to_ref_name_index\\spellings(arena)
                if: table = 0
                    return: Names\\chain_spelling\\find(arena roots\\names bytes count)
                return: Names\\name_index_text\\find(table bytes count)
""", """                roots :@KernelRootFields (cast: (@KernelRootFields) arena\\root\\storage)
                return: Names\\name_table_text\\find((cast: (@KernelLmx) (roots\\spellings_index)@) bytes count)
""")

group("arena_spellings", """        # the table of the strings of an arena that other arenas read: the one that is there, or 0; it is never made here
        arena_spellings:
            arena :@KernelArena
            return: @KernelLmx
            held:
                if: arena = 0 || arena\\root = 0
                    return: 0
                roots :@KernelRootFields (cast: (@KernelRootFields) arena\\root\\storage)
                return: (cast: (@KernelLmx) (roots\\spellings_index)@)
""")
group("chain_spelling", """        # THE TABLE OF THE STRINGS (width 1): a cell is a string, placed by its text; the sealed table behind is asked where this one has none
        name_table_text:
            table :@KernelLmx
            bytes :@char
            count :size_t
            return: @KernelLmx
            find:
                if: table = 0
                    return: 0
                hashed :size_t Names\\text_count_to_size_t\\hash(bytes count)
                one :@KernelLmx table
                while: one != 0
                    cells :@@ (cast: (@@) one\\storage)
                    rows :@KernelLmx (cast: (@KernelLmx) cells[0])
                    slots :@@ (cast: (@@) rows\\storage)
                    mask :size_t length(rows) - 1U
                    at :size_t (hashed & mask)
                    while: slots[at] != 0
                        spelled :@KernelLmx (cast: (@KernelLmx) slots[at])
                        if: length(spelled) = count && (count = 0U || Memory\\left_right_count\\compare(spelled\\storage bytes count) = 0)
                            return: spelled
                        at := (at + 1U) & mask
                    after :@KernelLmx 0
                    if: length(one) > 2U
                        after := (cast: (@KernelLmx) cells[2])
                    one := after
                return: 0
        ---
        # the place of the string's text in this table alone: the cell that holds it, or the free cell where it goes
        table_spelling_to_size_t:
            table :@KernelLmx
            spelling :@KernelLmx
            return: size_t
            placed:
                cells :@@ (cast: (@@) table\\storage)
                rows :@KernelLmx (cast: (@KernelLmx) cells[0])
                slots :@@ (cast: (@@) rows\\storage)
                mask :size_t length(rows) - 1U
                at :size_t (Names\\text_count_to_size_t\\hash((cast: (@char) spelling\\storage) length(spelling)) & mask)
                while: slots[at] != 0
                    spelled :@KernelLmx (cast: (@KernelLmx) slots[at])
                    if: length(spelled) = length(spelling) && (length(spelling) = 0U || Memory\\left_right_count\\compare(spelled\\storage spelling\\storage length(spelling)) = 0)
                        break
                    at := (at + 1U) & mask
                return: at
        ---
        arena_table_spelling_to_int:
            arena :@KernelArena
            table :@KernelLmx
            spelling :@KernelLmx
            return: int
            put:
                cells :@@ (cast: (@@) table\\storage)
                counted :@size_t (cast: (@size_t) cells[1])
                if: (counted@ + 1U) * 2U > RowTable\\table_width_to_size_t\\capacity(table 1U) && Names\\arena_table_to_int\\widened_spellings(arena table) != 0
                    return: 1
                at :size_t Names\\table_spelling_to_size_t\\placed(table spelling)
                cell :@@ RowTable\\table_width_row_column_to_ref_ref\\cell(table 1U at 0U)
                if: cell@ != 0
                    return: 0
                if: RowTable\\arena_table_cell_word_to_int\\written(arena table cell (cast: (@) spelling)) != 0
                    return: 1
                counted@ := counted@ + 1U
                return: 0
        ---
        arena_table_to_int:
            arena :@KernelArena
            table :@KernelLmx
            return: int
            widened_spellings:
                cells :@@ (cast: (@@) table\\storage)
                old :@KernelLmx (cast: (@KernelLmx) cells[0])
                size :size_t length(old)
                grown :@KernelLmx Arrays\\arena_description_parent_count_source\\create(arena Records\\value\\type_of((cast: (@byte) old)) table 2U * size 0)
                if: grown = 0
                    return: 1
                Memory\\destination_value_count\\fill(grown\\storage 0 2U * size * sizeof(@))
                from :@@ (cast: (@@) old\\storage)
                into :@@ (cast: (@@) grown\\storage)
                mask :size_t 2U * size - 1U
                at :size_t 0U
                while: at < size
                    if: from[at] != 0
                        spelled :@KernelLmx (cast: (@KernelLmx) from[at])
                        to :size_t (Names\\text_count_to_size_t\\hash((cast: (@char) spelled\\storage) length(spelled)) & mask)
                        while: into[to] != 0
                            to := (to + 1U) & mask
                        into[to] := from[at]
                    at := at + 1U
                cells[0] := (cast: (@) grown)
                return: 0
            # after a collection zeroed the cells of dead strings, the others are put again
            settled_spellings:
                cells :@@ (cast: (@@) table\\storage)
                rows :@KernelLmx (cast: (@KernelLmx) cells[0])
                total :size_t length(rows)
                slots :@@ (cast: (@@) rows\\storage)
                kept :@@ (cast: (@@) Memory\\count_size\\allocate(total sizeof(@)))
                if: kept = 0
                    return: 1
                Memory\\destination_source_count\\copy(kept slots total * sizeof(@))
                Memory\\destination_value_count\\fill(slots 0 total * sizeof(@))
                at :size_t 0U
                while: at < total
                    if: kept[at] != 0
                        to :size_t Names\\table_spelling_to_size_t\\placed(table (cast: (@KernelLmx) kept[at]))
                        slots[to] := kept[at]
                    at := at + 1U
                Memory\\address\\free(kept)
                return: 0
""")
group("chain_attach", """        # the names of a donor's table bound in arena (a join; the kernel's tables at the start): a string of the donor whose text arena has already gives way to arena's own,
        # and the donor's own entry of that string is left out
        arena_donor_to_int:
            arena :@KernelArena
            donor :@KernelLmx
            strings :@KernelLmx
            return: int
            joined:
                # the donor's strings first: a text the arena has none of is the arena's from here on
                if: strings != 0
                    size_t: cell_at := 0U, cells_all := RowTable\\table_width_to_size_t\\capacity(strings 1U)
                    while: cell_at < cells_all
                        cell :@@ RowTable\\table_width_row_column_to_ref_ref\\cell(strings 1U cell_at 0U)
                        cell_at := cell_at + 1U
                        if: cell@ != 0 && Names\\arena_spelled_to_int\\noted(arena (cast: (@KernelLmx) cell@)) != 0
                            return: 1
                if: donor = 0
                    return: 0
                size_t: at := 0U, places := RowTable\\table_width_to_size_t\\capacity(donor 2U)
                while: at < places
                    pair :@@ RowTable\\table_width_row_column_to_ref_ref\\cell(donor 2U at 0U)
                    at := at + 1U
                    if: pair[0] = 0
                        continue
                    value :@KernelLmx (cast: (@KernelLmx) pair[1])
                    if: value != 0 && Records\\value\\type_of((cast: (@byte) value)) = Types\\arena_to_ref_lmx\\characters(arena)
                        existing :@KernelLmx Names\\arena_bytes_count\\find(arena (cast: (@char) value\\storage) length(value))
                        if: existing != 0 && existing != value
                            value := existing
                    if: Names\\arena_address_record\\bind(arena pair[0] value) != 0
                        return: 1
                return: 0
        ---
        # the arena's own tables stand before the sealed ones: what is bound from here on is written there, and a look asks it first
        arena_next_to_int:
            arena :@KernelArena
            sealed_names :@KernelLmx
            sealed_spellings :@KernelLmx
            return: int
            fronted:
                roots :@KernelRootFields (cast: (@KernelRootFields) arena\\root\\storage)
                if: sealed_names != 0
                    own_names :@KernelLmx RowTable\\arena_kind_parent_next_width_room_to_ref_lmx\\made(arena Types\\arena_to_ref_lmx\\pointer_array(arena) arena\\root sealed_names 2U 512U)
                    if: own_names = 0
                        return: 1
                    (roots\\names)@ := (cast: (@) own_names)
                if: sealed_spellings != 0
                    own_strings :@KernelLmx RowTable\\arena_kind_parent_next_width_room_to_ref_lmx\\made(arena Types\\arena_to_ref_lmx\\pointer_array(arena) arena\\root sealed_spellings 1U 512U)
                    if: own_strings = 0
                        return: 1
                    (roots\\spellings_index)@ := (cast: (@) own_strings)
                return: 0
""")

a, b, _ = span("arena_slot")
start = names.index("            lookup:\n", a)
stop = names.index("            held:\n", start)
assert stop < b
names = names[:start] + """            lookup:
                if: slot = 0
                    return: 0
                address :@ slot@
                if: arena = 0 || arena\\root = 0 || address = 0
                    return: 0
                roots :@KernelRootFields (cast: (@KernelRootFields) arena\\root\\storage)
                table :@KernelLmx (cast: (@KernelLmx) (roots\\names)@)
                word :size_t ((cast: (size_t) (cast: (uintptr_t) address)) / sizeof(@))
                mixed :size_t (word * 2654435761U)
                hashed :size_t (mixed ^ (mixed >> 15U) ^ (mixed >> 31U))
                while: table != 0
                    cells :@@ (cast: (@@) table\\storage)
                    rows :@KernelLmx (cast: (@KernelLmx) cells[0])
                    slots :@@ (cast: (@@) rows\\storage)
                    mask :size_t ((length(rows) >> 1U) - 1U)
                    at :size_t (hashed & mask)
                    while: slots[2U * at] != 0
                        if: slots[2U * at] = address
                            return: (cast: (@KernelLmx) slots[2U * at + 1U])
                        at := (at + 1U) & mask
                    after :@KernelLmx 0
                    if: length(table) > 2U
                        after := (cast: (@KernelLmx) cells[2])
                    table := after
                return: Names\\arena_address_spelled\\itself(arena address)
""" + names[stop:]

group("program_to_size_t", None)
group("arena_to_size_t", """        arena_to_size_t:
            arena :@KernelArena
            return: size_t
            # the names of the arena's own table, not of the kernel's behind it
            rows:
                roots :@KernelRootFields (cast: (@KernelRootFields) arena\\root\\storage)
                return: RowTable\\table_to_size_t\\counted((cast: (@KernelLmx) (roots\\names)@))
""")

# the address index of KernelNameIndex stays for `native` (tables.lm2, the slice of mac-opus): its making by pairs, the put of a row and the look
a, b, _ = span("arena_slots_to_ref_name_index")
old = names[a:b]
old = old[:old.index("            create:\n")] + old[old.index("            create_pairs:\n"):]
names = names[:a] + old + names[b:]
group("arena_index_size_to_int", None)
a, b, _ = span("name_index_row")
old = names[a:b]
old = old[:old.index("            put_spelling:\n")] + "        ---\n"
names = names[:a] + old + names[b:]
group("name_index_spelling", None)
group("name_index_text", None)
group("arena_to_ref_name_index", None)
group("arena_name_index", None)
group("arena_row_to_int", None)
group("arena_to_int", """        arena_to_int:
            arena :@KernelArena
            return: int
            # drops what is derived from the graph: the index of `native`, the marks of the prepared roots and the caches of the interpreter. The two tables of names are the
            # relation itself and stay
            forget:
                roots :@KernelRootFields (cast: (@KernelRootFields) arena\\root\\storage)
                (roots\\native_index)@ := 0
                (roots\\root_marks)@ := 0
                (roots\\signs_cache)@ := 0
                arena\\binds := arena\\binds + 1U
                if: arena\\memo != 0
                    Memory\\destination_value_count\\fill(arena\\memo 0 1024U * sizeof(KernelCellMemo))
                return: 0
""")
group("arena_stride_to_int", """        arena_stride_to_int:
            arena :@KernelArena
            stride :size_t
            return: int
            # a check of the table against itself: every stride-th name is found by its address, a name that is a string is found by its text, and the count is that of
            # the entries. 0 where all is right
            verify:
                if: arena = 0 || arena\\root = 0 || stride = 0U
                    return: 0
                roots :@KernelRootFields (cast: (@KernelRootFields) arena\\root\\storage)
                table :@KernelLmx (cast: (@KernelLmx) (roots\\names)@)
                if: table = 0
                    return: 0
                wrong :int 0
                size_t: at := 0U, seen := 0U, places := RowTable\\table_width_to_size_t\\capacity(table 2U)
                while: at < places
                    pair :@@ RowTable\\table_width_row_column_to_ref_ref\\cell(table 2U at 0U)
                    if: pair[0] != 0
                        if: seen % stride = 0U
                            value :@KernelLmx (cast: (@KernelLmx) pair[1])
                            if: Names\\arena_address\\lookup(arena pair[0]) != value
                                wrong := wrong + 1
                            if: value != 0 && Records\\value\\type_of((cast: (@byte) value)) = Types\\arena_to_ref_lmx\\characters(arena)
                                if: Names\\arena_bytes_count\\find(arena (cast: (@char) value\\storage) length(value)) = 0
                                    wrong := wrong + 1
                        seen := seen + 1U
                    at := at + 1U
                if: seen != RowTable\\table_to_size_t\\counted(table)
                    wrong := wrong + 1
                return: wrong
""")
save(k("names.lm2"), names, names_nl)

# ---------------------------------------------------------------- layout.lm2
mend(k("layout.lm2"), [
    ("            names_index :@@, spellings_index :@@\n", "            spellings_index :@@\n"),
    ("# The primary value-address -> name relation. The rows are the relation; names_index and spellings_index (below) are derived tables over the same rows.",
     "# The two tables of names (kernel/row_table.lm2): `names` holds the relation value address -> name, `spellings_index` (below) the strings by their text."),
    ("""            # the derived indexes of the names relation, each the cell of a KernelNameIndex, 0 until Names makes it: the address table (the row of an
            # address) and the spelling table (the spelling of a text). They only find a row faster and never answer what a walk of the rows from the
            # newest would not; Names makes them again after a revert, a collection or a join dropped them
""", """            # the table of the strings of the arena, one for each spelling, placed by its text; 0 until the first name that is a string is bound
"""),
    ("made by the same methods as names_index at the first lookup, dropped where the rows change", "made at the first lookup, dropped where the rows change"),
    ("""            names :@@, native :@@, reserves :@@, owner :@@, thread :@@, execution_roots :@@
            opened :@int
""", """            names :@@, native :@@, reserves :@@, owner :@@, thread :@@, execution_roots :@@
            opened :@int
            # the headers of the two tables of names as they stood at the point (the Array of rows and the count), and the mark of the journal
            names_rows :@@, spellings :@@, spellings_rows :@@
            names_count :@size_t, spellings_count :@size_t, journal_mark :@size_t
"""),
])

# ---------------------------------------------------------------- types.lm2
mend(k("types.lm2"), [
    ("""                    roots\\names_index := (cast: (@@) Records\\arena_description_bytes_alignment_source\\write(arena pointer sizeof(@) sys.alignof(@) @empty))
                    if: roots\\names_index = 0
                        return: 0
""", ""),
    ("""                into\\names_index := (cast: (@@) Records\\arena_description_bytes_alignment_source\\write(arena from\\pointer sizeof(@) sys.alignof(@) @empty))
                if: into\\names_index = 0
                    return: 1
""", ""),
    ("""                if: Names\\arena_to_ref_name_index\\addresses(arena) = 0 || Names\\arena_to_ref_name_index\\spellings(arena) = 0
                    return: 1
""", """                if: Arena\\arena_to_ref_KernelPages\\index(arena) = 0
                    return: 1
"""),
    ("spellings :@KernelNameIndex Names\\arena_spellings\\held(canonical)", "spellings :@KernelLmx Names\\arena_spellings\\held(canonical)"),
    ("found := Names\\name_index_text\\find(spellings spelled count)", "found := Names\\name_table_text\\find(spellings spelled count)"),
])
text, nl = load(k("types.lm2"))
text, found = re.subn(r"(?m)^( +)# this arena is complete here, and the arenas that are derived from it read it .*\n +# operator cannot change its graph.*\n +# so that no read of it makes one\n",
                      lambda m: m.group(1) + "# this arena is complete here, and the arenas that are derived from it read it (the descriptors and their names) and never write it (CORE 7 #post-between-threads):\n"
                      + m.group(1) + "# its tables of names stand already, and its index of the chunks and of the TYPE rows by target are made now, by its own Thread, so that no read of it makes one\n", text)
save(k("types.lm2"), text, nl)

# ---------------------------------------------------------------- stub.lm2
text, nl = load(k("stub.lm2"))
a = text.index("                    older :@ (roots\\names)@\n")
b = text.index("                    older_native :@ (roots\\native)@\n", a)
text = text[:a] + "                    older_names :@KernelLmx (cast: (@KernelLmx) (roots\\names)@)\n                    older_strings :@KernelLmx (cast: (@KernelLmx) (roots\\spellings_index)@)\n" + text[b:]
a = text.index("                    # the tables are made again inside the run, so that they lie in the sealed chain with the kernel's rows\n")
b = text.index("                    # the address table made at once", a)
text = text[:a] + """                    # the kernel's tables of names are made inside the run, so that they lie in the sealed chunks; what was named before goes into them
                    (roots\\names)@ := 0
                    (roots\\spellings_index)@ := 0
""" + text[b:]
a = text.index("                    Names\\arena_names_reserve\\address_table(arena count / 8U)\n")
b = a + len("                    Names\\arena_names_reserve\\address_table(arena count / 8U)\n")
text = text[:b] + "                    Names\\arena_donor_to_int\\joined(arena older_names older_strings)\n" + text[b:]
a = text.index("                    made_names :@KernelNameIndex Names\\arena_to_ref_name_index\\addresses(arena)\n")
b = text.index("                    if: kernel != 0\n                        root := Graph\\arena_parent_count\\create(arena 0 length(kernel))\n", a)
text = text[:a] + """                    sealed_names :@KernelLmx (cast: (@KernelLmx) (roots\\names)@)
                    sealed_spellings :@KernelLmx (cast: (@KernelLmx) (roots\\spellings_index)@)
                    Retention\\arena_to_int\\close(arena)
                    if: (roots\\native)@ != older_native
                        arena\\natives_sealed := (roots\\native)@
                        arena\\natives_older := older_native
                        (roots\\native_index)@ := 0
                    if: Names\\arena_next_to_int\\fronted(arena sealed_names sealed_spellings) != 0
                        kernel := 0
""" + text[b:]
save(k("stub.lm2"), text, nl)

# ---------------------------------------------------------------- checkpoint.lm2
mend(k("checkpoint.lm2"), [
    ("""                saved\\opened := RuntimeRecords\\arena_value_to_ref_int\\make(scratch, (roots\\opened)@)
                if: RuntimeRecords\\item\\complete(point) = 0
                    return: 0
                return: point
""", """                saved\\opened := RuntimeRecords\\arena_value_to_ref_int\\make(scratch, (roots\\opened)@)
                table :@KernelLmx (cast: (@KernelLmx) (roots\\names)@)
                spelt :@KernelLmx (cast: (@KernelLmx) (roots\\spellings_index)@)
                @: held_rows := 0, spelt_rows := 0
                size_t: held_count := 0U, spelt_count := 0U, mark_at := 0U
                if: table != 0
                    cells :@@ (cast: (@@) table\\storage)
                    held_rows := cells[0]
                    counted :@size_t (cast: (@size_t) cells[1])
                    held_count := counted@
                if: spelt != 0
                    spelt_cells :@@ (cast: (@@) spelt\\storage)
                    spelt_rows := spelt_cells[0]
                    spelt_counted :@size_t (cast: (@size_t) spelt_cells[1])
                    spelt_count := spelt_counted@
                journal :@KernelTableJournal (cast: (@KernelTableJournal) arena\\journal)
                if: journal != 0
                    mark_at := journal\\count
                saved\\names_rows := RuntimeRecords\\arena_value_to_ref_ref\\make(scratch held_rows)
                saved\\names_count := RuntimeRecords\\arena_value_to_ref_size_t\\make(scratch held_count)
                saved\\spellings := RuntimeRecords\\arena_value_to_ref_ref\\make(scratch, (roots\\spellings_index)@)
                saved\\spellings_rows := RuntimeRecords\\arena_value_to_ref_ref\\make(scratch spelt_rows)
                saved\\spellings_count := RuntimeRecords\\arena_value_to_ref_size_t\\make(scratch spelt_count)
                saved\\journal_mark := RuntimeRecords\\arena_value_to_ref_size_t\\make(scratch mark_at)
                if: RuntimeRecords\\item\\complete(point) = 0
                    return: 0
                if: journal = 0
                    journal := (cast: (@KernelTableJournal) Memory\\count_size\\allocate(1U sizeof(KernelTableJournal)))
                    if: journal = 0
                        return: 0
                    arena\\journal := (cast: (@) journal)
                journal\\depth := journal\\depth + 1U
                return: point
"""),
    ("""                chunk :@KernelChunk last\\next
""", """                # the headers of the tables of names first, then what was written into their rows after the point, and only then the chunks of the trial leave
                back :@KernelLmx (cast: (@KernelLmx) (saved\\names)@)
                if: back != 0
                    cells :@@ (cast: (@@) back\\storage)
                    cells[0] := (saved\\names_rows)@
                    counted :@size_t (cast: (@size_t) cells[1])
                    counted@ := (saved\\names_count)@
                spelt :@KernelLmx (cast: (@KernelLmx) (saved\\spellings)@)
                if: spelt != 0
                    spelt_cells :@@ (cast: (@@) spelt\\storage)
                    spelt_cells[0] := (saved\\spellings_rows)@
                    spelt_counted :@size_t (cast: (@size_t) spelt_cells[1])
                    spelt_counted@ := (saved\\spellings_count)@
                RowTable\\arena_size_t_to_int\\undone(arena (saved\\journal_mark)@)
                keep()
                chunk :@KernelChunk last\\next
"""),
    ("""                (roots\\names)@ := (saved\\names)@,
""", """                (roots\\names)@ := (saved\\names)@,
                (roots\\spellings_index)@ := (saved\\spellings)@,
"""),
    ("""                # the tables of the names relation were made from rows that may have left with the chunks: they are made again from the rows that remain
""", """                # the index of `native` and what the interpreter keeps were made from a graph that may have left with the chunks
"""),
    ("""                # the saved indexes predate the point; their buckets are made again from the rows that remain
                return: 0
""", """                return: 0
            # a point that is not returned to: the journal of the tables closes with the last open point
            keep:
                if: arena = 0 || arena\\journal = 0
                    return: 0
                journal :@KernelTableJournal (cast: (@KernelTableJournal) arena\\journal)
                if: journal\\depth > 1U
                    journal\\depth := journal\\depth - 1U
                    return: 0
                Memory\\address\\free(journal\\entries)
                Memory\\address\\free(journal)
                arena\\journal := 0
                return: 0
"""),
])

# ---------------------------------------------------------------- child.lm2, graph_transfer.lm2: a trial that stands keeps its binds
mend(k("child.lm2"), [("""                if: child = 0
                    Checkpoint\\arena_point\\revert(child_arena checkpoint)
""", """                if: child = 0
                    Checkpoint\\arena_point\\revert(child_arena checkpoint)
                else:
                    Checkpoint\\arena_point\\keep(child_arena checkpoint)
""")])
mend(k("graph_transfer.lm2"), [("""                if: result = 0 && checkpoint != 0
                    Checkpoint\\arena_point\\revert(destination checkpoint)
""", """                if: result = 0 && checkpoint != 0
                    Checkpoint\\arena_point\\revert(destination checkpoint)
                if: result != 0 && checkpoint != 0
                    Checkpoint\\arena_point\\keep(destination checkpoint)
""", 3)])

# ---------------------------------------------------------------- collection.lm2
mend(k("collection.lm2"), [
    ("if: state_head_to_int\\named(state roots\\names) != 0 || state_head_to_int\\associations(state roots\\native) != 0",
     "if: state_table_to_int\\named(state (cast: (@KernelLmx) (roots\\names)@) 2U) != 0 || state_table_to_int\\marked(state (cast: (@KernelLmx) (roots\\spellings_index)@) 1U) != 0 || state_head_to_int\\associations(state roots\\native) != 0"),
    ("""                    state_head\\associations(state roots\\names)
""", """                    if: state_table_to_int\\swept(state (cast: (@KernelLmx) (roots\\names)@) 2U) != 0 || state_table_to_int\\swept(state (cast: (@KernelLmx) (roots\\spellings_index)@) 1U) != 0
                        return: 1
"""),
    ("""        state_item_width:
""", """        # THE TABLES OF NAMES of an arena (kernel/row_table.lm2) are swept, not walked through: the table, its Array and its count are kept as they are, the names of
        # reached addresses are reached, and when the walk ends the rows of unreached keys leave. The sealed table behind is not the collector's
        state_table_to_int:
            state :@KernelLmx
            table :@KernelLmx
            width :size_t
            return: int
            marked:
                if: table = 0
                    return: 0
                cells :@@ (cast: (@@) table\\storage)
                rows :@KernelLmx (cast: (@KernelLmx) cells[0])
                if: state_item_width\\keep(state table length(table) * sizeof(@)) != 0
                    return: 1
                if: state_value_ref_byte_to_int\\shallow(state (cast: (@byte) rows)) != 0 || state_address_count\\keep(state (cast: (@byte) rows\\storage) length(rows) * sizeof(@)) != 0
                    return: 1
                return: state_value_ref_byte_to_int\\shallow(state (cast: (@byte) cells[1]))
            named:
                if: table = 0
                    return: 0
                if: marked() != 0
                    return: 1
                cells :@@ (cast: (@@) table\\storage)
                rows :@KernelLmx (cast: (@KernelLmx) cells[0])
                slots :@@ (cast: (@@) rows\\storage)
                size_t: at := 0U, places := length(rows) / width
                while: at < places
                    if: slots[at * width] != 0 && state_address\\reached(state slots[at * width]) != 0
                        if: state_value_ref_to_int\\push(state slots[at * width + 1U]) != 0
                            return: 1
                    at := at + 1U
                return: 0
            # no journal: no checkpoint is open when a collection runs
            swept:
                if: table = 0
                    return: 0
                cells :@@ (cast: (@@) table\\storage)
                rows :@KernelLmx (cast: (@KernelLmx) cells[0])
                slots :@@ (cast: (@@) rows\\storage)
                counted :@size_t (cast: (@size_t) cells[1])
                size_t: at := 0U, places := length(rows) / width, left := 0U
                while: at < places
                    if: slots[at * width] != 0 && state_address\\reached(state slots[at * width]) = 0
                        Memory\\destination_value_count\\fill(slots + at * width 0 width * sizeof(@))
                        counted@ := counted@ - 1U
                        left := left + 1U
                    at := at + 1U
                if: left = 0U
                    return: 0
                context :@CollectionFields (cast: (@CollectionFields) state\\storage)
                arena :@KernelArena (cast: (@KernelArena) (context\\arena)@)
                if: width = 2U
                    return: RowTable\\arena_table_width_to_int\\settle(arena table 2U)
                return: Names\\arena_table_to_int\\settled_spellings(arena table)
        ---
        state_item_width:
"""),
])

# ---------------------------------------------------------------- ownership.lm2
mend(k("ownership.lm2"), [
    ("""                # before the chains are joined: an incoming spelling the accepting arena already names is replaced by its record, so one
                # spelling record per text stays and a name compares by address (name_identity: attached fields)
                Names\\chain_attach\\rewrite(destination into\\names from\\names)
                incoming :@KernelLmx (cast: (@KernelLmx) (from\\names)@)
                held_before :@KernelLmx (cast: (@KernelLmx) (into\\names)@)
                destination_source\\append_chains(into\\names from\\names)
                # the rows that joined go into the tables that are made: a table is not made again for each arena that joins (an arena that takes many letters in one
                # turn would build it as often, each time in storage that stays until a collection). The marks of the prepared roots are dropped as before
                # only the donor's rows: its chain now runs on into the receiver's, which begins at held_before
                taken_row :@KernelLmx incoming
                while: taken_row != 0 && taken_row != held_before
                    Names\\arena_row_to_int\\put(destination taken_row)
                    taken_fields :@KernelAssociationFields (cast: (@KernelAssociationFields) taken_row\\storage)
                    taken_row := (cast: (@KernelLmx) (taken_fields\\next)@)
""", """                # the donor's names are bound in the accepting arena's own table, a string of the donor whose text that arena has already giving way to its own record, so one
                # record per text stays and a name compares by address (name_identity: attached fields). The donor's tables are left to the collection
                if: Names\\arena_donor_to_int\\joined(destination (cast: (@KernelLmx) (from\\names)@) (cast: (@KernelLmx) (from\\spellings_index)@)) != 0
                    return: status\\invalid
                (from\\names)@ := 0
                (from\\spellings_index)@ := 0
"""),
    ("""                row :@KernelLmx (cast: (@KernelLmx) (roots\\names)@)
                pass :int 0
                while: pass < 2
                    while: row != 0
                        fields :@KernelAssociationFields (cast: (@KernelAssociationFields) row\\storage)
                        if: Ownership\\destination_source_scratch_plan_slot_to_int\\word(destination source scratch plan (cast: (@@) fields\\key)) != 0
                            return: 1
                        row := (cast: (@KernelLmx) (fields\\next)@)
                    row := (cast: (@KernelLmx) (roots\\native)@)
                    pass := pass + 1
""", """                # a key that names a dropped description is rewritten in the donor's own cell: its place in the table is then wrong, which is no matter, since the join walks the cells
                # and leaves the table
                own_names :@KernelLmx (cast: (@KernelLmx) (roots\\names)@)
                if: own_names != 0
                    size_t: place := 0U, places := RowTable\\table_width_to_size_t\\capacity(own_names 2U)
                    while: place < places
                        pair :@@ RowTable\\table_width_row_column_to_ref_ref\\cell(own_names 2U place 0U)
                        if: pair[0] != 0 && Ownership\\destination_source_scratch_plan_slot_to_int\\word(destination source scratch plan pair) != 0
                            return: 1
                        place := place + 1U
                row :@KernelLmx (cast: (@KernelLmx) (roots\\native)@)
                while: row != 0
                    fields :@KernelAssociationFields (cast: (@KernelAssociationFields) row\\storage)
                    if: Ownership\\destination_source_scratch_plan_slot_to_int\\word(destination source scratch plan (cast: (@@) fields\\key)) != 0
                        return: 1
                    row := (cast: (@KernelLmx) (fields\\next)@)
"""),
])

# ---------------------------------------------------------------- the tests that read the rows
mend(os.path.join(tests, "join_index.lm2"), [("(roots\\names_index)@", "(roots\\names)@", 2)])
mend(os.path.join(tests, "sljit_places.lm2"), [("""            wrong += asked\\differs(lowered "KernelRootFields" "names_index" (cast: (size_t) ((cast: (@byte) @(one\\names_index)) - base)))
""", "")])
mend(os.path.join(tests, "names_index.lm2"), [
    ("""            if: Names\\arena_to_size_t\\rows(arena) < 6000U
""", """            if: Names\\arena_to_size_t\\rows(arena) < 3000U
"""),
    ("""            fresh :@KernelLmx Names\\arena_bytes_count\\intern(arena "a fresh spelling" 16U)
            if: fresh = 0 || Names\\arena_bytes_count\\intern(arena "a fresh spelling" 16U) != fresh
                return: 21
""", """            before :size_t Names\\arena_to_size_t\\rows(arena)
            fresh :@KernelLmx Names\\arena_bytes_count\\intern(arena "a fresh spelling" 16U)
            if: fresh = 0 || Names\\arena_bytes_count\\intern(arena "a fresh spelling" 16U) != fresh
                return: 21
            # a string names itself, and has no entry of its own in the table of names
            if: Names\\arena_to_size_t\\rows(arena) != before || Names\\arena_address\\lookup(arena (cast: (@) fresh)) != fresh
                return: 23
""")])
mend(os.path.join(tests, "name_identity.lm2"), [("""            row :@KernelLmx (cast: (@KernelLmx) (roots\\names)@)
            while: row != 0
                fields :@KernelAssociationFields (cast: (@KernelAssociationFields) row\\storage)
                value :@KernelLmx (cast: (@KernelLmx) fields\\value)
                if: value != 0 && (fields\\key)@ = (cast: (@) value) && Records\\value\\type_of((cast: (@byte) value)) = Types\\arena_to_ref_lmx\\characters(parent)
                    if: length(value) = 4U && Memory\\left_right_count\\compare(value\\storage "name" 4U) = 0
                        selves += 1U
                row := (cast: (@KernelLmx) (fields\\next)@)
""", """            table :@KernelLmx (cast: (@KernelLmx) (roots\\spellings_index)@)
            size_t: at := 0U, places := RowTable\\table_width_to_size_t\\capacity(table 1U)
            while: at < places
                cell :@@ RowTable\\table_width_row_column_to_ref_ref\\cell(table 1U at 0U)
                value :@KernelLmx (cast: (@KernelLmx) cell@)
                if: value != 0 && length(value) = 4U
                    if: Memory\\left_right_count\\compare(value\\storage "name" 4U) = 0
                        selves += 1U
                at := at + 1U
""")])
# `equals` of a name read the letters before it knew that the record is a string: the interpreter asks it of a written literal too (`sizeof(9LL)`), whose record has no
# letters, and whether it crashed hung on what lay behind it. The TYPE is asked first
mend(k("printer.lm2"), [("""                letters :@char (cast: (@char) name\\storage)
                if: length(name) != 0U && letters[0] != word[0]
                    return: 0
                if: Records\\value\\type_of((cast: (@byte) name)) != Types\\arena_to_ref_lmx\\characters(arena)
                    return: 0
""", """                if: Records\\value\\type_of((cast: (@byte) name)) != Types\\arena_to_ref_lmx\\characters(arena)
                    return: 0
                letters :@char (cast: (@char) name\\storage)
                if: length(name) != 0U && letters[0] != word[0]
                    return: 0
""")])
# a collection walks only where something was allocated since the last one: the case counted on the index of names being made again between its two walks, so it
# allocates itself
mend(os.path.join(tests, "memory.lm2"), [("""            if: Collection\\arena_thread\\collect(arena 0) != 0 || Arena\\arena_address\\owns_value(arena, (cast: (@byte) continuation)) != 0
                return: 52
""", """            if: Graph\\arena_parent_count\\create(arena 0 0U) = 0
                return: 51
            if: Collection\\arena_thread\\collect(arena 0) != 0 || Arena\\arena_address\\owns_value(arena, (cast: (@byte) continuation)) != 0
                return: 52
""")])
# a compact start makes no door (kernel/stub.lm2 stops by words where one is found set): what stands in the field there is the program's own write, and the collection
# that runs before that word is said must not read a record behind it (tests/door_road.lm2; whether it survived hung on what lay behind the program's variable)
mend(k("collection.lm2"), [("""                        if: arena\\door != 0
                            input :@DoorInput (cast: (@DoorInput) arena\\door)
""", """                        if: arena\\door != 0 && arena\\kernel_end != 0U
                            input :@DoorInput (cast: (@DoorInput) arena\\door)
""")])
# `sizeof` of a written number: its record is no TYPE word (its bytes are a value), and the readers of a word by its bytes must not get it
mend(k("interpreter.lm2"), [("""                    if: Printer\\arena_place\\field(arena cells) != Printer\\field\\atom
                        arrayed_type := Interpreter\\state_word_to_ref_lmx\\typed(state (cast: (@KernelLmx) cells[0]))
""", """                    if: Printer\\arena_place\\field(arena cells) != Printer\\field\\atom && Printer\\arena_place\\field(arena cells) != Printer\\field\\literal
                        arrayed_type := Interpreter\\state_word_to_ref_lmx\\typed(state (cast: (@KernelLmx) cells[0]))
""")])
print("ok the names are a table: names, layout, types, stub, checkpoint, child, graph_transfer, collection, ownership, three tests")
