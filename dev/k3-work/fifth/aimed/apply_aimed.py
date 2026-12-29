# apply_aimed.py TREE (over refs/opus/233B): the records the Builder makes for an address stand in one table of the roots (opus, 29 December: the two chains of raw
# pieces were marked by nobody, a collection could free them, and they were read after). key the record; value serial * 4 + kind: 1 an address the Builder computed,
# 2 a method named as a value and not yet bound to its code, 3 bound. The table is marked and swept with the others. The serial keeps the order the chains had
# (the translator takes the methods newest first, so the C it writes is the same). The package cache of a search is dropped at a collection.
import io, os, sys

tree = sys.argv[1]
kernel = os.path.join(tree, "lmx-dev", "kernel-3", "kernel")


def load(name):
    raw = io.open(os.path.join(kernel, name), encoding="utf-8", newline="").read()
    return raw.replace("\r\n", "\n"), "\r\n" if "\r\n" in raw else "\n"


def store(name, text, nl):
    io.open(os.path.join(kernel, name), "w", encoding="utf-8", newline="").write(text.replace("\n", nl))


def one(text, old, new, where):
    assert text.count(old) == 1, (where, text.count(old), old)
    return text.replace(old, new)


def block(text, first, last, lines, where, after=None, lead=0):
    """replace the lines from the one that reads `first` (stripped), up to the first later one that reads `last`, by `lines` at the indent of `first`; `lead` lines
    before `first` go too (comments)"""
    rows = text.split("\n")
    begin = 0
    if after is not None:
        begin = next(i for i, r in enumerate(rows) if r.strip() == after)
    starts = [i for i in range(begin, len(rows)) if rows[i].strip() == first]
    assert len(starts) == 1 or (after is not None and starts), (where, "first", len(starts), first)
    a = starts[0]
    b = next(i for i in range(a, len(rows)) if rows[i].strip() == last)
    pad = rows[a][: len(rows[a]) - len(rows[a].lstrip())]
    rows[a - lead : b + 1] = [(pad + l) if l else l for l in lines]
    return "\n".join(rows)


def mend(name, fn):
    text, nl = load(name)
    store(name, fn(text), nl)


# 1. the field of the roots and the arena's serial
def layout(text):
    text = one(text, "            common_built :@@\n", """            common_built :@@
            # the records of the graph that were made for an address: key the record, value serial * 4 + kind: 1 an address the Builder computed, 2 a method named as
            # a value and not yet bound to its code, 3 bound (kernel/builder.lm2 noted and ordered; unit.lm2 takes kind 2; native_rows.lm2 binds)
            aimed :@@
            # the addresses of the code of methods that take places of the levels around them, key the address (kernel/native_rows.lm2; coder's step puts it here)
            code_hidden :@@
""", "layout roots")
    rows = text.split("\n")
    a = next(i for i, r in enumerate(rows) if r.strip() == "aimed_methods :@")
    b = next(i for i, r in enumerate(rows) if r.strip() == "aimed_addresses :@")
    c = a
    while rows[c - 1].strip().startswith("#"):
        c -= 1
    pad = rows[a][: len(rows[a]) - len(rows[a].lstrip())]
    rows[c : b + 1] = [pad + "# the serial of the last row of roots\\aimed: the order the rows were made in", pad + "aimed_serial :size_t"]
    return "\n".join(rows)


mend("layout.lm2", layout)


def arena(text):
    text = one(text, "                arena\\aimed_methods := 0\n                arena\\aimed_addresses := 0\n", "                arena\\aimed_serial := 0U\n", "arena")
    return text


mend("arena.lm2", arena)


def types(text):
    text = one(text, """                    roots\\common_built := 0
""", """                    roots\\common_built := 0
                    roots\\aimed := (cast: (@@) Records\\arena_description_bytes_alignment_source\\write(arena pointer sizeof(@) sys.alignof(@) @empty))
                    if: roots\\aimed = 0
                        return: 0
                    roots\\code_hidden := (cast: (@@) Records\\arena_description_bytes_alignment_source\\write(arena pointer sizeof(@) sys.alignof(@) @empty))
                    if: roots\\code_hidden = 0
                        return: 0
""", "types roots")
    rows = text.split("\n")
    found = [i for i, r in enumerate(rows) if r.strip().startswith("into\\reserves := (cast: (@@) Records\\arena_description_bytes_alignment_source\\write(")]
    assert len(found) == 1, found
    k = found[0]
    pad = rows[k][: len(rows[k]) - len(rows[k].lstrip())]
    made = []
    for field in ("into\\aimed", "into\\code_hidden"):
        made += [pad + rows[k].strip().replace("into\\reserves", field), pad + "if: " + field + " = 0", pad + "    return: 1"]
    rows[k:k] = made
    return "\n".join(rows)


mend("types.lm2", types)


# 2. the builder writes rows, and the look and the listing
def builder(text):
    text = block(text, "link :@@ (cast: (@@) Arena\\arena_count_alignment\\allocate(arena 2U * sizeof(@) sys.alignof(@)))", "arena\\aimed_addresses := (cast: (@) computed_method)",
                 ["if: method_record = 0 || Builder\\arena_address_record_int_to_int\\noted(arena (cast: (@) method_record) 2) != 0", "    return: 1"], "method value")
    # the two computed addresses, by their exact text
    text = one(text, """                    computed :@@ (cast: (@@) Arena\\arena_count_alignment\\allocate(arena 3U * sizeof(@) sys.alignof(@)))
                    if: computed = 0
                        return: 1
                    computed[0] := (cast: (@) record)
                    computed[1] := arena\\aimed_addresses
                    computed[2] := (cast: (@) (cast: (uintptr_t) 1U))
                    arena\\aimed_addresses := (cast: (@) computed)
""", """                    if: Builder\\arena_address_record_int_to_int\\noted(arena (cast: (@) record) 1) != 0
                        return: 1
""", "bare computed")
    text = one(text, """                computed :@@ (cast: (@@) Arena\\arena_count_alignment\\allocate(arena 3U * sizeof(@) sys.alignof(@)))
                if: record = 0 || computed = 0
                    return: 1
                group\\parent := structure
                slot@ := (cast: (@) record)
                computed[0] := (cast: (@) record)
                computed[1] := arena\\aimed_addresses
                computed[2] := (cast: (@) (cast: (uintptr_t) 1U))
                arena\\aimed_addresses := (cast: (@) computed)
""", """                if: record = 0 || Builder\\arena_address_record_int_to_int\\noted(arena (cast: (@) record) 1) != 0
                    return: 1
                group\\parent := structure
                slot@ := (cast: (@) record)
""", "group computed")
    text = one(text, """            aimed:
                link :@@ (cast: (@@) arena\\aimed_addresses)
                while: link != 0
                    if: link[0] = (cast: (@) record)
                        return: (cast: (int) (cast: (uintptr_t) link[2]))
                    link := (cast: (@@) link[1])
                return: 0
        ---
""", """            aimed:
                if: arena = 0 || arena\\root = 0
                    return: 0
                roots :@KernelRootFields (cast: (@KernelRootFields) arena\\root\\storage)
                if: roots\\aimed = 0 || (roots\\aimed)@ = 0
                    return: 0
                found :@@ RowTable\\table_width_key_to_ref_ref\\find((cast: (@KernelLmx) (roots\\aimed)@) 2U (cast: (@) record))
                if: found = 0
                    return: 0
                kind :int (cast: (int) ((cast: (uintptr_t) found@) % 4U))
                if: kind = 3
                    kind := 2
                return: kind
        ---
        # a record of an address noted with its kind, in the order of its making; 1 where memory is short
        arena_address_record_int_to_int:
            arena :@KernelArena
            record :@
            kind :int
            return: int
            noted:
                roots :@KernelRootFields (cast: (@KernelRootFields) arena\\root\\storage)
                if: roots\\aimed = 0
                    return: 1
                table :@KernelLmx (cast: (@KernelLmx) (roots\\aimed)@)
                if: table = 0
                    table := RowTable\\arena_kind_parent_next_width_room_to_ref_lmx\\made(arena Types\\arena_to_ref_lmx\\pointer_array(arena) arena\\root 0 2U 16U)
                    if: table = 0
                        return: 1
                    (roots\\aimed)@ := (cast: (@) table)
                arena\\aimed_serial := arena\\aimed_serial + 1U
                return: RowTable\\arena_table_width_key_word_to_int\\put(arena table 2U record (cast: (@) (cast: (uintptr_t) (arena\\aimed_serial * 4U + (cast: (size_t) kind)))))
        ---
        # the rows of one kind (0: every kind), oldest first: {record, value} pairs the caller frees; 0 with no rows, the count -1 where memory is short
        arena_int_count_to_ref_ref:
            arena :@KernelArena
            kind :int
            count :@size_t
            return: @@
            ordered:
                count@ := 0U
                if: arena = 0 || arena\\root = 0
                    return: 0
                roots :@KernelRootFields (cast: (@KernelRootFields) arena\\root\\storage)
                if: roots\\aimed = 0 || (roots\\aimed)@ = 0
                    return: 0
                table :@KernelLmx (cast: (@KernelLmx) (roots\\aimed)@)
                last :size_t arena\\aimed_serial
                pairs :@@ (cast: (@@) Memory\\count_size\\allocate(2U * (last + 1U) sizeof(@)))
                if: pairs = 0
                    count@ := (cast: (size_t) -1)
                    return: 0
                Memory\\destination_value_count\\fill(pairs 0 2U * (last + 1U) * sizeof(@))
                places :size_t RowTable\\table_width_to_size_t\\capacity(table 2U)
                at :size_t 0U
                while: at < places
                    slot :@@ RowTable\\table_width_row_column_to_ref_ref\\cell(table 2U at 0U)
                    if: slot@ != 0
                        serial :size_t (cast: (size_t) ((cast: (uintptr_t) slot[1]) / 4U))
                        if: serial <= last
                            pairs[2U * serial] := slot[0]
                            pairs[2U * serial + 1U] := slot[1]
                    at := at + 1U
                # packed: the serials that stand, of the kind asked
                n :size_t 0U
                s :size_t 0U
                while: s <= last
                    if: pairs[2U * s] != 0 && (kind = 0 || (cast: (int) ((cast: (uintptr_t) pairs[2U * s + 1U]) % 4U)) = kind)
                        pairs[2U * n] := pairs[2U * s]
                        pairs[2U * n + 1U] := pairs[2U * s + 1U]
                        n := n + 1U
                    s := s + 1U
                count@ := n
                return: pairs
        ---
""", "the look")
    return text


mend("builder.lm2", builder)


# 3. the Emit walks the rows and makes them anew in the graph's arena, in order
def emit(text):
    text = one(text, """                aimed :@@ (cast: (@@) from\\aimed_methods)
                while: aimed != 0 && emit\\failed = 0
                    Emit\\emit_value_to_int\\met(emit (cast: (@byte) aimed[0]))
                    contained()
                    aimed := (cast: (@@) aimed[1])
                aimed := (cast: (@@) from\\aimed_addresses)
                while: aimed != 0 && emit\\failed = 0
                    Emit\\emit_value_to_int\\met(emit (cast: (@byte) aimed[0]))
                    contained()
                    aimed := (cast: (@@) aimed[1])
""", """                aimed_count :size_t 0U
                aimed :@@ Builder\\arena_int_count_to_ref_ref\\ordered(from 0 @aimed_count)
                if: aimed_count = (cast: (size_t) -1)
                    Emit\\emit_text_to_int\\fail(emit "no memory for the rows of addresses")
                    aimed_count := 0U
                while: aimed_count != 0U && emit\\failed = 0
                    aimed_count := aimed_count - 1U
                    Emit\\emit_value_to_int\\met(emit (cast: (@byte) aimed[2U * aimed_count]))
                    contained()
                Memory\\address\\free(aimed)
""", "emit met")
    rows = text.split("\n")
    a = [i for i, r in enumerate(rows) if r.strip() == "node :@@ (cast: (@@) from\\aimed_methods)"]
    assert len(a) == 1, a
    s = a[0]
    while rows[s].strip() != "aimed:":
        s -= 1
    e = next(i for i in range(a[0], len(rows)) if rows[i].strip() == "to\\aimed_addresses := (cast: (@) first)")
    e = next(i for i in range(e, len(rows)) if rows[i].strip() == "return: 0")
    pad = rows[s][: len(rows[s]) - len(rows[s].lstrip())]
    body = ["aimed:", "    from :@KernelArena emit\\from", "    to :@KernelArena emit\\to", "    count :size_t 0U",
            "    pairs :@@ Builder\\arena_int_count_to_ref_ref\\ordered(from 0 @count)", "    if: count = (cast: (size_t) -1)", "        return: 1",
            "    i :size_t 0U", "    while: i < count && emit\\failed = 0",
            "        key :@byte Emit\\emit_value_to_ref_byte\\mapped(emit (cast: (@byte) pairs[2U * i]))",
            "        kind :int (cast: (int) ((cast: (uintptr_t) pairs[2U * i + 1U]) % 4U))",
            "        if: emit\\failed = 0 && Builder\\arena_address_record_int_to_int\\noted(to (cast: (@) key) kind) != 0",
            "            Memory\\address\\free(pairs)", "            return: 1", "        i := i + 1U", "    Memory\\address\\free(pairs)", "    return: 0"]
    rows[s : e + 1] = [pad + l for l in body]
    text = "\n".join(rows)
    # the waiting cells are bound to the owner's list only where every one of them was mapped
    text = one(text, """                if: first != 0
                    last[1] := to\\waiting_cells
""", """                if: first != 0 && emit\\failed = 0
                    last[1] := to\\waiting_cells
""", "waited")
    return text


mend("emit.lm2", emit)


# 4. the start binds what is not bound, and the rows stay
def native_rows(text):
    text = one(text, """                link :@@ (cast: (@@) arena\\aimed_methods)
""", """                count :size_t 0U
                pairs :@@ Builder\\arena_int_count_to_ref_ref\\ordered(arena 2 @count)
                if: count = (cast: (size_t) -1)
                    Platform\\no_local_memory\\end()
""", "completed list")
    text = one(text, """                if: link != 0
                    kernel :@c.lm_native_row""", """                if: count != 0U
                    kernel :@c.lm_native_row""", "completed range")
    text = one(text, """                while: link != 0
                    place :@@ (cast: (@@) link[0])
""", """                while: count != 0U
                    count := count - 1U
                    place :@@ (cast: (@@) pairs[2U * count])
""", "completed loop")
    text = one(text, """                        place[0] := code
                    link := (cast: (@@) link[1])
                arena\\aimed_methods := 0
""", """                        place[0] := code
                        # bound: the row stays, a fact of the graph, and the translator no longer takes it
                        bound_roots :@KernelRootFields (cast: (@KernelRootFields) arena\\root\\storage)
                        bound_table :@KernelLmx (cast: (@KernelLmx) (bound_roots\\aimed)@)
                        bound_word :@@ RowTable\\table_width_key_to_ref_ref\\find(bound_table 2U (cast: (@) place))
                        if: bound_word != 0 && RowTable\\arena_table_cell_word_to_int\\written(arena bound_table bound_word (cast: (@) ((cast: (uintptr_t) bound_word@) + 1U))) != 0
                            Platform\\no_local_memory\\end()
                Memory\\address\\free(pairs)
""", "completed end")
    return text


mend("native_rows.lm2", native_rows)


# 5. the translator takes the methods that are not bound, newest first, from its own copy
def unit(text):
    head = """                link :@@ (cast: (@@) arena\\aimed_methods)
                program_top :@KernelLmx state\\code_root
"""
    text = one(text, head, """                count :size_t 0U
                pairs :@@ Builder\\arena_int_count_to_ref_ref\\ordered(arena 2 @count)
                if: count = (cast: (size_t) -1)
                    return: 1
                program_top :@KernelLmx state\\code_root
""", "listed head")
    text = one(text, """                kept :@KernelLmx state\\callee
                while: link != 0
                    record :@@ (cast: (@@) link[0])
""", """                kept :@KernelLmx state\\callee
                while: count != 0U
                    count := count - 1U
                    record :@@ (cast: (@@) pairs[2U * count])
""", "listed loop")
    text = one(text, """                        if: Walk\\state_to_int\\reached(state) != 0 || Walk\\state_entry_to_int\\address(state one) != 0
                            return: 1
                    link := (cast: (@@) link[1])
                state\\callee := kept
""", """                        if: Walk\\state_to_int\\reached(state) != 0 || Walk\\state_entry_to_int\\address(state one) != 0
                            Memory\\address\\free(pairs)
                            return: 1
                Memory\\address\\free(pairs)
                state\\callee := kept
""", "listed end")
    text = one(text, """                link :@@ (cast: (@@) arena\\aimed_methods)
                more :int 0
                while: link != 0
                    record :@@ (cast: (@@) link[0])
""", """                count :size_t 0U
                pairs :@@ Builder\\arena_int_count_to_ref_ref\\ordered(arena 2 @count)
                if: count = (cast: (size_t) -1)
                    return: 1
                more :int 0
                while: count != 0U
                    count := count - 1U
                    record :@@ (cast: (@@) pairs[2U * count])
""", "left loop")
    text = one(text, """                        if: kept = 0
                            return: 1
                        kept[0] := record[0]
""", """                        if: kept = 0
                            Memory\\address\\free(pairs)
                            return: 1
                        kept[0] := record[0]
""", "left short")
    text = one(text, """                        more := 1
                    link := (cast: (@@) link[1])
                if: more = 0
""", """                        more := 1
                Memory\\address\\free(pairs)
                if: more = 0
""", "left end")
    text = one(text, "(arena aimed_methods, made by the Builder)", "(the rows of kind 2 of roots\\aimed, made by the Builder)", "comment")
    return text


mend("unit.lm2", unit)


# 6. the collection marks and sweeps the table, and drops the package cache (its entries are refused after a collection, so keeping it buys nothing)
def collection(text):
    def before(text, needle, lines, where):
        rows = text.split("\n")
        found = [i for i, r in enumerate(rows) if needle in r]
        assert len(found) == 1, (where, len(found))
        i = found[0]
        pad = rows[i][: len(rows[i]) - len(rows[i].lstrip())]
        rows[i:i] = [pad + l for l in lines]
        return "\n".join(rows)

    text = before(text, "state_table_to_int\\named(state (cast: (@KernelLmx) (roots\\native)@) 2U) != 0",
                  ["if: state_table_to_int\\marked(state (cast: (@KernelLmx) (roots\\aimed)@) 2U) != 0", "    return: 1"], "mark")
    text = before(text, "if: state_table_to_int\\swept(state (cast: (@KernelLmx) (roots\\native)@) 2U) != 0",
                  ["if: state_table_to_int\\swept(state (cast: (@KernelLmx) (roots\\aimed)@) 2U) != 0", "    return: 1"], "sweep")
    text = one(text, """                    arena\\waiting_cells := 0
                    if: arena\\waiting_arena != 0
""", """                    arena\\waiting_cells := 0
                    arena\\packages_found := 0
                    if: arena\\waiting_arena != 0
""", "cache")
    return text


mend("collection.lm2", collection)


def transfer(text):
    old = "                    own_maker :@KernelRootFields (cast: (@KernelRootFields) source\\root\\storage)\n"
    return one(text, old, """                    # a destination where this fails is thrown away whole by its caller: the revert does not put these fields back, so nobody may keep such an arena
""" + old, "transfer")


mend("graph_transfer.lm2", transfer)


# 7. the tests that write the layout down: the two fields of the arena are one serial, and the roots hold `aimed`
def places(text):
    rows = text.split("\n")
    a = [i for i, r in enumerate(rows) if '"KernelArena" "aimed_methods"' in r]
    b = [i for i, r in enumerate(rows) if '"KernelArena" "aimed_addresses"' in r]
    assert len(a) == 1 and b == [a[0] + 1], (a, b)
    rows[a[0] : b[0] + 1] = [rows[a[0]].replace('"aimed_methods"', '"aimed_serial"').replace("one\\aimed_methods", "one\\aimed_serial")]
    c = [i for i, r in enumerate(rows) if '"KernelRootFields" "common_built"' in r]
    assert len(c) == 1, c
    rows[c[0] + 1 : c[0] + 1] = [rows[c[0]].replace('"common_built"', '"aimed"').replace("one\\common_built", "one\\aimed"),
                                 rows[c[0]].replace('"common_built"', '"code_hidden"').replace("one\\common_built", "one\\code_hidden")]
    return "\n".join(rows)


def tests(name, fn):
    path = os.path.join(tree, "lmx-dev", "kernel-3", "tests", name)
    if not os.path.exists(path):
        return
    raw = io.open(path, encoding="utf-8", newline="").read()
    nl = "\r\n" if "\r\n" in raw else "\n"
    io.open(path, "w", encoding="utf-8", newline="").write(fn(raw.replace("\r\n", "\n")).replace("\n", nl))


tests("sljit_places.lm2", places)
tests("sljit_call_index.lm2", lambda t: one(t, "\\n    aimed_methods :@ 0\\n    aimed_addresses :@ 0", "\\n    aimed_serial :size_t 0", "call index"))
print("applied aimed: the records of addresses in one table of the roots, marked and swept; the package cache dropped at a collection")
