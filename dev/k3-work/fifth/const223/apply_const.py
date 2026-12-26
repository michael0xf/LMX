# apply_const.py KERNEL_FOLDER: a declaration of the root under a modifier's block (`const: N :int 5`, `const: Nil :@ @Cursor`) is declared for the
# method that reads it, as one written without the modifier (fifth, 26 December; opus: the method's C named `lm_w_N` / `Nil` and nothing declared it).
# The loop over the cells of the root goes into the block of a modifier. By anchors over main 18faae8e54 (221) or later.
import io, sys
K = sys.argv[1]
p = K + "/walk.lm2"
raw = io.open(p, encoding="utf-8", newline="").read()
nl = "\r\n" if "\r\n" in raw else "\n"
s = raw.replace("\r\n", "\n")
head = """                cells :@@ (cast: (@@) root\\storage)
                at :size_t state\\arena\\system_end
                while: at < length(root)
                    label :@KernelLmx Names\\arena_slot\\lookup(arena cells + at)
"""
tail = """                    at := at + 1U
                # the names a `merge` gives"""
assert s.count(head) == 1 and s.count(tail) == 1, (s.count(head), s.count(tail))
a = s.index(head)
b = s.index(tail)
body = s[a + len(head):b]
new_loop = """                cells :@@ (cast: (@@) root\\storage)
                at :size_t state\\arena\\system_end
                while: at < length(root)
                    if: Walk\\state_root_cell_to_int\\opened(state cells + at root indent text) != 0
                        return: 1
"""
moved = "\n".join((x[4:] if x.startswith("                    ") else x) for x in body.split("\n"))
assert moved.count("state cells + at indent text") == 1
moved = moved.replace("state cells + at indent text", "state slot indent text")
group = """        state_root_cell_to_int:
            state :@WalkState
            slot :@@
            root :@KernelLmx
            indent :size_t
            text :@LowerText
            return: int
            # one cell of the root: a declaration whose name the method reads is declared at its start; the block of a modifier (`const:`) holds cells of
            # the root itself and is gone into
            opened:
                arena :@KernelArena state\\arena
                label :@KernelLmx Names\\arena_slot\\lookup(arena slot)
                if: label != 0 && Modifiers\\arena_name_to_int\\modifier(arena label) != 0 && Records\\value\\type_of((cast: (@byte) slot@)) = Types\\arena_to_ref_lmx\\structure(arena)
                    block :@KernelLmx (cast: (@KernelLmx) slot@)
                    inner :@@ (cast: (@@) block\\storage)
                    i :size_t 0U
                    while: i < length(block)
                        if: Walk\\state_root_cell_to_int\\opened(state inner + i root indent text) != 0
                            return: 1
                        i := i + 1U
                    return: 0
""" + moved + """                return: 0
        ---
"""
s = s[:a] + new_loop + s[b:]
anchor = "        state_root_places_to_int:\n"
assert s.count(anchor) == 1
s = s.replace(anchor, group + anchor)
io.open(p, "w", encoding="utf-8", newline="").write(s.replace("\n", nl))
print("ok walk: the root's cells are gone over through the modifiers' blocks")
