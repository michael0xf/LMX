# apply_cache.py KERNELFOLDER, after apply_table.py and apply_names.py: a look of a name pays nothing for the table being a Structure (the order through fable_pc and
# opus, 28 December): the arena's own record keeps the storage and the mask of its table of names and of the sealed one behind it, written again wherever the table or
# its Array is replaced (the first bind, a growth, the reserve at the start, the seal, a checkpoint's return). A sweep keeps the Array
import io, os, sys

kernel = sys.argv[1]
if not os.path.exists(os.path.join(kernel, "row_table.lm2")):
    sys.exit("apply_cache.py: apply_table.py and apply_names.py lie first: " + kernel)


def mend(name, pairs):
    path = os.path.join(kernel, name)
    raw = io.open(path, encoding="utf-8", newline="").read()
    nl = "\r\n" if "\r\n" in raw else "\n"
    text = raw.replace("\r\n", "\n")
    for old, new in pairs:
        assert text.count(old) == 1, (name, text.count(old), old)
        text = text.replace(old, new)
    io.open(path, "w", encoding="utf-8", newline="").write(text.replace("\n", nl))


mend("layout.lm2", [("""            journal :@
""", """            journal :@
            # the storage and the mask of the table of names (the root's `names`) and of the sealed one behind it, so that a look goes to the entries at once (kernel/names.lm2
            # arena_names_to_int cached); 0 where there is none
            names_slots :@@
            names_mask :size_t
            sealed_slots :@@
            sealed_mask :size_t
""")])
mend("arena.lm2", [("""                arena\\journal := 0
""", """                arena\\journal := 0
                arena\\names_slots := 0
                arena\\names_mask := 0U
                arena\\sealed_slots := 0
                arena\\sealed_mask := 0U
""")])

path = os.path.join(kernel, "names.lm2")
names = io.open(path, encoding="utf-8", newline="").read()
nl = "\r\n" if "\r\n" in names else "\n"
names = names.replace("\r\n", "\n")


def sub(old, new):
    global names
    assert names.count(old) == 1, (names.count(old), old)
    names = names.replace(old, new)


# the look by an address is the look of a slot that holds it
sub("""            lookup:
                if: arena = 0 || arena\\root = 0 || address = 0
                    return: 0
                roots :@KernelRootFields (cast: (@KernelRootFields) arena\\root\\storage)
                found :@@ RowTable\\table_width_key_to_ref_ref\\find((cast: (@KernelLmx) (roots\\names)@) 2U address)
                if: found != 0
                    return: (cast: (@KernelLmx) found@)
                return: Names\\arena_address_spelled\\itself(arena address)
""", """            lookup:
                return: Names\\arena_slot\\lookup(arena @address)
""")
a = names.index("        arena_slot:\n")
b = names.index("            lookup:\n", a)
c = names.index("                return: Names\\arena_address_spelled\\itself(arena address)\n", b) + len("                return: Names\\arena_address_spelled\\itself(arena address)\n")
names = names[:b] + """            lookup:
                if: slot = 0
                    return: 0
                address :@ slot@
                if: arena = 0 || arena\\root = 0 || address = 0
                    return: 0
                word :size_t ((cast: (size_t) (cast: (uintptr_t) address)) / sizeof(@))
                mixed :size_t (word * 2654435761U)
                hashed :size_t (mixed ^ (mixed >> 15U) ^ (mixed >> 31U))
                slots :@@ arena\\names_slots
                mask :size_t arena\\names_mask
                while: slots != 0
                    at :size_t (hashed & mask)
                    while: slots[2U * at] != 0
                        if: slots[2U * at] = address
                            return: (cast: (@KernelLmx) slots[2U * at + 1U])
                        at := (at + 1U) & mask
                    if: slots = arena\\sealed_slots
                        break
                    slots := arena\\sealed_slots
                    mask := arena\\sealed_mask
                return: Names\\arena_address_spelled\\itself(arena address)
""" + names[c:]
sub("""                if: RowTable\\arena_table_width_key_word_to_int\\put(arena table 2U address (cast: (@) record)) != 0
                    return: 1
                return: Names\\arena_spelled_to_int\\noted(arena record)
""", """                if: RowTable\\arena_table_width_key_word_to_int\\put(arena table 2U address (cast: (@) record)) != 0
                    return: 1
                # a new table or a grown one has another Array
                cells :@@ (cast: (@@) table\\storage)
                rows :@KernelLmx (cast: (@KernelLmx) cells[0])
                if: (cast: (@@) rows\\storage) != arena\\names_slots
                    Names\\arena_names_to_int\\cached(arena)
                return: Names\\arena_spelled_to_int\\noted(arena record)
""")
sub("""                while: RowTable\\table_width_to_size_t\\capacity(table 2U) < 2U * rows
                    if: RowTable\\arena_table_width_to_int\\grow(arena table 2U) != 0
                        return: 1
                return: 0
""", """                while: RowTable\\table_width_to_size_t\\capacity(table 2U) < 2U * rows
                    if: RowTable\\arena_table_width_to_int\\grow(arena table 2U) != 0
                        return: 1
                return: Names\\arena_names_to_int\\cached(arena)
""")
sub("""                    (roots\\spellings_index)@ := (cast: (@) own_strings)
                return: 0
""", """                    (roots\\spellings_index)@ := (cast: (@) own_strings)
                return: Names\\arena_names_to_int\\cached(arena)
""")
sub("""        # the table of the names of an arena, made where there is none, with room for room entries at least
""", """        # the arena's record keeps the storage and the mask of its table of names and of the sealed one behind it: written again from the table that the root has
        arena_names_to_int:
            arena :@KernelArena
            return: int
            cached:
                if: arena = 0 || arena\\root = 0
                    return: 0
                arena\\names_slots := 0
                arena\\names_mask := 0U
                arena\\sealed_slots := 0
                arena\\sealed_mask := 0U
                roots :@KernelRootFields (cast: (@KernelRootFields) arena\\root\\storage)
                table :@KernelLmx (cast: (@KernelLmx) (roots\\names)@)
                if: table = 0
                    return: 0
                cells :@@ (cast: (@@) table\\storage)
                rows :@KernelLmx (cast: (@KernelLmx) cells[0])
                arena\\names_slots := (cast: (@@) rows\\storage)
                arena\\names_mask := (length(rows) >> 1U) - 1U
                if: length(table) > 2U
                    behind :@KernelLmx (cast: (@KernelLmx) cells[2])
                    behind_cells :@@ (cast: (@@) behind\\storage)
                    behind_rows :@KernelLmx (cast: (@KernelLmx) behind_cells[0])
                    arena\\sealed_slots := (cast: (@@) behind_rows\\storage)
                    arena\\sealed_mask := (length(behind_rows) >> 1U) - 1U
                return: 0
        ---
        # the table of the names of an arena, made where there is none, with room for room entries at least
""")
io.open(path, "w", encoding="utf-8", newline="").write(names.replace("\n", nl))

mend("checkpoint.lm2", [("""                (roots\\opened)@ := (saved\\opened)@
""", """                (roots\\opened)@ := (saved\\opened)@
                Names\\arena_names_to_int\\cached(arena)
""")])
print("ok a look of a name goes to the entries at once: names, layout, arena, checkpoint")
