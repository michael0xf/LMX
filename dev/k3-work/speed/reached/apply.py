# speed, 28 December, over 230 (be5e0b91d): `package reached` walked all the cells of the root by name at every dotted name whose module stands (13.7 % of the
# Commander's name lookups). The found slot of (root, name) is kept in a small table of the arena while the root's length and the collections stand.
# apply.py KERNEL_FOLDER [check]
import sys
d = sys.argv[1] + "/"
check = len(sys.argv) > 2
def edit(name, a, b):
    p = d + name; s = open(p, encoding="utf-8", newline="").read(); nl = "\r\n" if "\r\n" in s else "\n"; s = s.replace("\r\n", "\n")
    assert s.count(a) == 1, (name, a[:80], s.count(a))
    open(p, "w", encoding="utf-8", newline="").write(s.replace(a, b).replace("\n", nl))
edit("layout.lm2", "            aimed_addresses :@\n", """            aimed_addresses :@
            # the last answers of the root's search by a package's name (kernel/builder.lm2 reached): 16 entries of (root, name, length and collections, slot)
            packages_found :@@
""")
edit("arena.lm2", "                arena\\aimed_addresses := 0\n", "                arena\\aimed_addresses := 0\n                arena\\packages_found := 0\n")
hit = """                    if: kept != 0 && kept[4U * entry] = (cast: (@) top) && kept[4U * entry + 1U] = (cast: (@) name) && kept[4U * entry + 2U] = (cast: (@) (cast: (uintptr_t) stamp))
                        slot := (cast: (@@) kept[4U * entry + 3U])
                    else:
                        slot := Walk\\arena_named_to_ref_ref\\found(arena top name)
"""
if check:
    hit = """                    slot := Walk\\arena_named_to_ref_ref\\found(arena top name)
                    if: kept != 0 && kept[4U * entry] = (cast: (@) top) && kept[4U * entry + 1U] = (cast: (@) name) && kept[4U * entry + 2U] = (cast: (@) (cast: (uintptr_t) stamp)) && kept[4U * entry + 3U] != (cast: (@) slot)
                        Platform\\text\\line("kept answer differs: package reached")
"""
edit("builder.lm2", "                slot :@@ Walk\\arena_named_to_ref_ref\\found(arena top name)\n                if: slot != 0 && Records\\value\\type_of((cast: (@byte) slot@)) = Types\\arena_to_ref_lmx\\structure(arena)\n                    module", """                if: arena\\packages_found = 0
                    made_table :@@ (cast: (@@) Arena\\arena_count_alignment\\allocate(arena 64U * sizeof(@) sys.alignof(@)))
                    if: made_table != 0
                        Memory\\destination_value_count\\fill(made_table 0 64U * sizeof(@))
                        arena\\packages_found := made_table
                kept :@@ arena\\packages_found
                entry :size_t (((cast: (size_t) (cast: (uintptr_t) name)) >> 4) % 16U)
                stamp :size_t length(top) + arena\\collections * 1000003U
                slot :@@ 0
                if: 1
""" + hit + """                    if: kept != 0 && slot != 0
                        kept[4U * entry] := (cast: (@) top)
                        kept[4U * entry + 1U] := (cast: (@) name)
                        kept[4U * entry + 2U] := (cast: (@) (cast: (uintptr_t) stamp))
                        kept[4U * entry + 3U] := (cast: (@) slot)
                if: slot != 0 && Records\\value\\type_of((cast: (@byte) slot@)) = Types\\arena_to_ref_lmx\\structure(arena)
                    module""")
print("ok")
