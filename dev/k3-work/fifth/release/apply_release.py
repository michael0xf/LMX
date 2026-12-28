# apply_release.py KERNELFOLDER (over refs/opus/graph2x): a table that grows gives its old storage back at once (opus, and the form of fable_pc, 28 December: «Арена не
# должна быть мусоркой»). A request larger than a chunk has a chunk of its own already; that chunk is marked, takes nothing else, and goes back to the heap when the
# table lets its old Array go. While a checkpoint is open the old storage may be returned to: it waits in the journal and goes at the end of the last point. The canonical
# arena's tables are read by other threads and are left to what the collection does. Small storages inside a common chunk stay as before
import io, os, sys

kernel = sys.argv[1]
if not os.path.exists(os.path.join(kernel, "row_table.lm2")):
    sys.exit("apply_release.py: no kernel folder with row_table.lm2: " + kernel)


def mend(name, pairs):
    path = os.path.join(kernel, name)
    raw = io.open(path, encoding="utf-8", newline="").read()
    nl = "\r\n" if "\r\n" in raw else "\n"
    text = raw.replace("\r\n", "\n")
    for old, new, times in [(p[0], p[1], p[2] if len(p) > 2 else 1) for p in pairs]:
        assert text.count(old) == times, (name, text.count(old), times, old)
        text = text.replace(old, new)
    io.open(path, "w", encoding="utf-8", newline="").write(text.replace("\n", nl))


mend("layout.lm2", [("""            sealed :int
            # the Arrays whose storage lies in the chunk, as entries at its end, in the order of their storage
""", """            sealed :int
            # 1 where the chunk was made for one large object: it takes nothing else and may go back when that object's only holder lets it go (kernel/arena.lm2 arena_storage)
            own :int
            # the Arrays whose storage lies in the chunk, as entries at its end, in the order of their storage
""")])

mend("arena.lm2", [
    ("""                if: tail != 0 && large = 0
""", """                if: tail != 0 && large = 0 && tail\\own = 0
"""),
    ("""                        tail := tail\\next
                        arena\\last := tail
                        available := Arena\\arena_count_alignment_owner_behind\\chunk\\take(tail)
""", """                        tail := tail\\next
                        arena\\last := tail
                        available := 0
                        if: tail\\own = 0
                            available := Arena\\arena_count_alignment_owner_behind\\chunk\\take(tail)
"""),
    ("""                chunk\\sealed := (cast: (int) (arena\\run != 0))
""", """                chunk\\sealed := (cast: (int) (arena\\run != 0))
                chunk\\own := large
"""),
    ("""        chunk:
            chunk :@KernelChunk
            release:
""", """        # THE CHUNK OF ONE LARGE OBJECT goes back at once when its only holder lets the object go. A chunk that a rewind's mark holds stays for the collection. 0 released
        arena_storage:
            arena :@KernelArena
            storage :@byte
            return: int
            released:
                if: arena = 0 || storage = 0
                    return: 1
                chunk :@KernelChunk Arena\\arena_address_count_to_ref_KernelChunk\\probe(arena storage 1U)
                if: chunk = 0 || chunk\\own = 0 || chunk = arena\\mark || chunk = arena\\mark_first
                    return: 1
                previous :@KernelChunk 0
                at :@KernelChunk arena\\first
                eternal :int 0
                while: at != 0 && at != chunk
                    previous := at
                    at := at\\next
                if: at = 0
                    eternal := 1
                    previous := 0
                    at := arena\\eternal_first
                    while: at != 0 && at != chunk
                        previous := at
                        at := at\\next
                if: at = 0
                    return: 1
                if: previous != 0
                    Memory\\cell_value\\release(@(previous\\next) chunk\\next)
                else:
                    if: eternal = 0
                        Memory\\cell_value\\release(@(arena\\first) chunk\\next)
                    else:
                        Memory\\cell_value\\release(@(arena\\eternal_first) chunk\\next)
                if: arena\\last = chunk
                    arena\\last := previous
                if: arena\\eternal_last = chunk
                    arena\\eternal_last := previous
                Memory\\address\\free(chunk\\bytes)
                Memory\\address\\free(chunk)
                Arena\\arena\\reindex(arena)
                return: 0
        ---
        chunk:
            chunk :@KernelChunk
            release:
"""),
])

mend("row_table.lm2", [
    ("""                held[0] := (cast: (@) grown)
                return: 0
            # after an owner""", """                held[0] := (cast: (@) grown)
                return: RowTable\\arena_array_to_int\\given_back(arena old)
            # after an owner"""),
    ("""                    held[0] := (cast: (@) grown)
                column :size_t 0U
""", """                    held[0] := (cast: (@) grown)
                    if: RowTable\\arena_array_to_int\\given_back(arena old) != 0
                        return: -1L
                column :size_t 0U
"""),
    ("""                Memory\\destination_source_count\\copy(grown\\storage old\\storage length(old) * sizeof(@))
                held[0] := (cast: (@) grown)
                return: 0
""", """                Memory\\destination_source_count\\copy(grown\\storage old\\storage length(old) * sizeof(@))
                held[0] := (cast: (@) grown)
                return: RowTable\\arena_array_to_int\\given_back(arena old)
"""),
    ("""        # a hashed table: a new row of key and word""", """        # THE OLD ARRAY OF A GROWN TABLE: nothing else holds it. Its chunk goes back at once, or at the end of the last open point, which may still return to it (the
        # entry of the journal with no table). 0, or 1 where memory is short
        arena_array_to_int:
            arena :@KernelArena
            old :@KernelLmx
            return: int
            given_back:
                if: Types\\arena_to_ref_KernelArena\\canonical(arena) = arena
                    return: 0
                if: arena\\journal != 0
                    return: noted()
                return: freed()
            freed:
                if: Arena\\arena_storage\\released(arena (cast: (@byte) old\\storage)) = 0
                    old\\storage := 0
                    old\\length := 0U
                return: 0
            noted:
                journal :@KernelTableJournal (cast: (@KernelTableJournal) arena\\journal)
                if: journal\\count = journal\\room
                    wider :size_t 2U * journal\\room + 64U
                    grown :@@ (cast: (@@) Memory\\count_size\\allocate(wider * 4U sizeof(@)))
                    if: grown = 0
                        return: 1
                    if: journal\\count != 0U
                        Memory\\destination_source_count\\copy(grown journal\\entries journal\\count * 4U * sizeof(@))
                    Memory\\address\\free(journal\\entries)
                    journal\\entries := grown
                    journal\\room := wider
                entry :@@ journal\\entries + 4U * journal\\count
                entry[0] := 0
                entry[1] := (cast: (@) old)
                entry[2] := 0
                entry[3] := 0
                journal\\count := journal\\count + 1U
                return: 0
        ---
        # a hashed table: a new row of key and word"""),
    ("""                    table :@KernelLmx (cast: (@KernelLmx) entry[0])
                    rows :@KernelLmx (cast: (@KernelLmx) ((cast: (@@) table\\storage))[0])
""", """                    table :@KernelLmx (cast: (@KernelLmx) entry[0])
                    # a storage that waited: the header is back and it is the table's again
                    if: table = 0
                        continue
                    rows :@KernelLmx (cast: (@KernelLmx) ((cast: (@@) table\\storage))[0])
"""),
])

mend("names.lm2", [("""                cells[0] := (cast: (@) grown)
                return: 0
""", """                cells[0] := (cast: (@) grown)
                return: RowTable\\arena_array_to_int\\given_back(arena old)
""")])

mend("checkpoint.lm2", [("""                Memory\\address\\free(journal\\entries)
                Memory\\address\\free(journal)
                arena\\journal := 0
""", """                # the storages that waited for the last point go back now
                arena\\journal := 0
                at :size_t 0U
                while: at < journal\\count
                    entry :@@ journal\\entries + 4U * at
                    if: entry[0] = 0
                        old :@KernelLmx (cast: (@KernelLmx) entry[1])
                        if: Arena\\arena_storage\\released(arena (cast: (@byte) old\\storage)) = 0
                            old\\storage := 0
                            old\\length := 0U
                    at := at + 1U
                Memory\\address\\free(journal\\entries)
                Memory\\address\\free(journal)
""")])
# the case that grows a table inside a point, returned to and kept, beside the tree's tests and in its table (where the tree has them)
here = os.path.dirname(os.path.abspath(sys.argv[0]))
tests = os.path.join(os.path.dirname(os.path.abspath(kernel)), "tests")
case = os.path.join(here, "tests", "names_checkpoint.lm2")
if os.path.isdir(tests) and os.path.exists(case):
    io.open(os.path.join(tests, "names_checkpoint.lm2"), "wb").write(io.open(case, "rb").read())
    table = os.path.join(kernel, "..", "..", "..", "tools", "lmx_dev", "acceptance_cases.tsv")
    if os.path.exists(table):
        row = "names_checkpoint\tnames_checkpoint.lm2\tNamesCheckpoint\\run\t0\ta table of names grows inside an open checkpoint and returns, and inside a kept one\n"
        text = io.open(table, encoding="utf-8", newline="").read()
        if "\nnames_checkpoint\t" not in text:
            io.open(table, "w", encoding="utf-8", newline="").write(text + ("" if text.endswith("\n") else "\n") + row)
print("ok a grown table gives its old storage back: layout, arena, row_table, names, checkpoint")
