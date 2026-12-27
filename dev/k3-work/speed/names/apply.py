# speed, 26 December: the answers of Names arena_slot lookup kept in the address table: 1024 pairs `address, name` in front of the slots. A translation asks the
# name of the same cells again and again (of 290 million asks of tools/astra_mcp 24 % ask the address just asked, 75 % one of those a table of 1024 keeps). A key is
# cleared wherever its name can change: put_address, bind, the replacing of a spelling by an equal one; the table dropped takes the answers with it.
# apply.py KERNEL_FOLDER (over the kernel of a705e6c4e)
import sys

D = sys.argv[1] + "/"
def edit(f, old, new, count=1):
    s = open(D + f, encoding="utf-8", newline="").read()
    nl = "\r\n" if "\r\n" in s else "\n"
    s = s.replace("\r\n", "\n")
    assert s.count(old) == count, (f, old[:90], s.count(old))
    open(D + f, "w", encoding="utf-8", newline="").write(s.replace(old, new).replace("\n", nl))

edit("layout.lm2", """            count :size_t, mask :size_t
            # the table asked where this one does not hold the key: the kernel's, built once in the sealed chain; 0 where there is none
            kernel_table :@
""", """            count :size_t, mask :size_t
            # the table asked where this one does not hold the key: the kernel's, built once in the sealed chain; 0 where there is none
            kernel_table :@
            # the answers of lookup kept, 1024 pairs `address, name` (0 as a name is an answer too); 0 where the table has none
            kept :@@
""")
# the address table is made with them; a small one (a Message's, a young Thread's) goes without
edit("names.lm2", """                Memory\\destination_value_count\\fill(index\\slots, 0, 2U * slots * sizeof(@))
                index\\count := 0U
                index\\mask := slots - 1U
                index\\kernel_table := 0
""", """                Memory\\destination_value_count\\fill(index\\slots, 0, 2U * slots * sizeof(@))
                index\\count := 0U
                index\\mask := slots - 1U
                index\\kernel_table := 0
                index\\kept := 0
                if: slots >= 4096U
                    index\\kept := (cast: (@@) Arena\\arena_count_alignment\\allocate(arena, 2048U * sizeof(@), sys.alignof(@)))
                    if: index\\kept != 0
                        Memory\\destination_value_count\\fill(index\\kept, 0, 2048U * sizeof(@))
""")
edit("names.lm2", """                index\\count := 0U
                index\\mask := slots - 1U
                index\\kernel_table := 0
                return: index
            # a table of slot pairs""", """                index\\count := 0U
                index\\mask := slots - 1U
                index\\kernel_table := 0
                index\\kept := 0
                return: index
            # a table of slot pairs""")
# the lookup
edit("names.lm2", """                hashed :size_t (mixed ^ (mixed >> 15U) ^ (mixed >> 31U))
                while: table != 0
                    at :size_t (hashed & table\\mask)
                    tries :size_t 0U
""", """                hashed :size_t (mixed ^ (mixed >> 15U) ^ (mixed >> 31U))
                kept :@@ table\\kept
                pair :size_t 2U * (hashed & 1023U)
                if: kept != 0 && kept[pair] = address
                    return: (cast: (@KernelLmx) kept[pair + 1U])
                while: table != 0
                    at :size_t (hashed & table\\mask)
                    tries :size_t 0U
""")
edit("names.lm2", """                        if: table\\slots[2U * at] = address
                            fields :@KernelAssociationFields (cast: (@KernelAssociationFields) held\\storage)
                            return: (cast: (@KernelLmx) fields\\value)
""", """                        if: table\\slots[2U * at] = address
                            fields :@KernelAssociationFields (cast: (@KernelAssociationFields) held\\storage)
                            if: kept != 0
                                kept[pair] := address
                                kept[pair + 1U] := fields\\value
                            return: (cast: (@KernelLmx) fields\\value)
""")
edit("names.lm2", """                    table := (cast: (@KernelNameIndex) table\\kernel_table)
                return: 0
            held:""", """                    table := (cast: (@KernelNameIndex) table\\kernel_table)
                if: kept != 0
                    kept[pair] := address
                    kept[pair + 1U] := 0
                return: 0
            held:""")
# the writers: put_address, bind (found and put), the replacing of a spelling
edit("names.lm2", """                # the key and the row are the two words of one slot, in one array: a probe compares the key beside the row, and reads the row only where it is set
                key :@ (fields\\key)@
""", """                # the key and the row are the two words of one slot, in one array: a probe compares the key beside the row, and reads the row only where it is set
                key :@ (fields\\key)@
                Names\\name_index_kept\\forget(index key)
""")
edit("names.lm2", """                if: table != 0
                    at :size_t (Names\\address_to_size_t\\hash(address) & table\\mask)""", """                if: table != 0
                    Names\\name_index_kept\\forget(table address)
                    at :size_t (Names\\address_to_size_t\\hash(address) & table\\mask)""")
edit("names.lm2", """                        if: existing != 0 && existing != value
                            fields\\value := existing
                        previous := fields\\next
""", """                        if: existing != 0 && existing != value
                            fields\\value := existing
                            roots :@KernelRootFields (cast: (@KernelRootFields) arena\\root\\storage)
                            Names\\name_index_kept\\forget((cast: (@KernelNameIndex) (roots\\names_index)@) (fields\\key)@)
                        previous := fields\\next
""")
# the method
edit("names.lm2", """        name_index_row:
            arena :@KernelArena""", """        name_index_kept:
            index :@KernelNameIndex
            address :@
            return: int
            # the answer kept for address, if one is, is forgotten
            forget:
                if: index = 0 || index\\kept = 0
                    return: 0
                pair :size_t 2U * (Names\\address_to_size_t\\hash(address) & 1023U)
                if: index\\kept[pair] = address
                    index\\kept[pair] := 0
                return: 0
        ---
        name_index_row:
            arena :@KernelArena""")
print("ok")
