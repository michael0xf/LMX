# apply_cachefix.py KERNELFOLDER (a tree that holds apply_cache.py, refs/opus/232g): the arena no longer keeps the Array of the table behind its own, only the table: that
# table may grow (the builder's arena has the owner's growing table behind its own, and the old Array goes back to the system at once), and behind it may stand a third
# (the kernel's sealed one). On a miss in its own the look goes down the chain table by table and reads each table's Array as it is now
import io, os, sys

kernel = sys.argv[1]


def mend(name, pairs):
    path = os.path.join(kernel, name)
    raw = io.open(path, encoding="utf-8", newline="").read()
    nl = "\r\n" if "\r\n" in raw else "\n"
    text = raw.replace("\r\n", "\n")
    for old, new in pairs:
        assert text.count(old) == 1, (name, text.count(old), old)
        text = text.replace(old, new)
    io.open(path, "w", encoding="utf-8", newline="").write(text.replace("\n", nl))


mend("layout.lm2", [("""            sealed_slots :@@
            sealed_mask :size_t
""", """            # the table behind that one, 0 where there is none: its Array is read at the look, for it may grow
            names_behind :@KernelLmx
""")])
mend("arena.lm2", [("""                arena\\sealed_slots := 0
                arena\\sealed_mask := 0U
""", """                arena\\names_behind := 0
""")])
mend("names.lm2", [
    ("""                arena\\sealed_slots := 0
                arena\\sealed_mask := 0U
""", """                arena\\names_behind := 0
"""),
    ("""                if: length(table) > 2U
                    behind :@KernelLmx (cast: (@KernelLmx) cells[2])
                    behind_cells :@@ (cast: (@@) behind\\storage)
                    behind_rows :@KernelLmx (cast: (@KernelLmx) behind_cells[0])
                    arena\\sealed_slots := (cast: (@@) behind_rows\\storage)
                    arena\\sealed_mask := (length(behind_rows) >> 1U) - 1U
""", """                if: length(table) > 2U
                    arena\\names_behind := (cast: (@KernelLmx) cells[2])
"""),
    ("""                while: slots != 0
                    at :size_t (hashed & mask)
                    while: slots[2U * at] != 0
                        if: slots[2U * at] = address
                            return: (cast: (@KernelLmx) slots[2U * at + 1U])
                        at := (at + 1U) & mask
                    if: slots = arena\\sealed_slots
                        break
                    slots := arena\\sealed_slots
                    mask := arena\\sealed_mask
""", """                behind :@KernelLmx arena\\names_behind
                while: slots != 0
                    at :size_t (hashed & mask)
                    while: slots[2U * at] != 0
                        if: slots[2U * at] = address
                            return: (cast: (@KernelLmx) slots[2U * at + 1U])
                        at := (at + 1U) & mask
                    slots := 0
                    if: behind != 0
                        cells :@@ (cast: (@@) behind\\storage)
                        rows :@KernelLmx (cast: (@KernelLmx) cells[0])
                        slots := (cast: (@@) rows\\storage)
                        mask := (length(rows) >> 1U) - 1U
                        if: length(behind) > 2U
                            behind := (cast: (@KernelLmx) cells[2])
                        else:
                            behind := 0
"""),
])
# a names table may grow by a put that does not go through `bind` (the Emit writes names into the owner's table itself): every growth passes `given_back`, so there the
# arena's own words are read again where the old Array is the one they name
mend("row_table.lm2", [("""            given_back:
                if: Types\\arena_to_ref_KernelArena\\canonical(arena) = arena
""", """            given_back:
                if: arena\\names_slots != 0 && (cast: (@@) old\\storage) = arena\\names_slots
                    Names\\arena_names_to_int\\cached(arena)
                if: Types\\arena_to_ref_KernelArena\\canonical(arena) = arena
""")])
# a donor's string is noted only where the arena has its text NOWHERE down its chain (opus, 29 December): `noted` looks in the arena's own table alone, so a word that
# stands in a table behind was added again from the letter and hid the arena's own string: the letter's names were no longer the method's (post_named)
mend("names.lm2", [("""                        if: cell@ != 0 && Names\\arena_spelled_to_int\\noted(arena (cast: (@KernelLmx) cell@)) != 0
                            return: 1
""", """                        if: cell@ != 0
                            said :@KernelLmx (cast: (@KernelLmx) cell@)
                            if: Names\\arena_bytes_count\\find(arena (cast: (@char) said\\storage) length(said)) = 0 && Names\\arena_spelled_to_int\\noted(arena said) != 0
                                return: 1
""")])
print("ok the look goes down the chain of tables, each Array read as it is now, and a growth of its own refreshes the words: layout, arena, names, row_table")
