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
# and the read of such a cell goes through the block that holds it: the root's storage does not hold it
W1 = """                    state\\callee := 0
                    spot_skip :size_t 0U
                    # the source of a copy is no owner above the method: its node is named by the graph
                    if: copied_place != 0
"""
N1 = """                    state\\callee := 0
                    # a declaration under a modifier's block is a cell of the block: the block is read from its holder first, the cell from the block
                    holding :@KernelLmx met\\owner
                    nested :int (cast: (int) (copied_place = 0 && holding != 0 && holding != owner && holding\\parent = owner))
                    if: nested != 0
                        if: LowerOut\\text_word_to_int\\add(text "(cast: (@KernelLmx) ") != 0
                            return: 2
                        state\\callee := read_call
                        if: Walk\\state_slot_text_to_int\\named_path(state 0 text) != 0 || LowerOut\\text_char_to_int\\put(text '(') != 0
                            return: 2
                        state\\callee := 0
                    spot_skip :size_t 0U
                    # the source of a copy is no owner above the method: its node is named by the graph
                    if: copied_place != 0
"""
W2 = """                    if: LowerOut\\text_word_to_int\\add(text ", ") != 0 || LowerOut\\text_number_to_int\\write(text Walk\\state_step_to_size_t\\written(state owner Records\\arena_list_slot_to_size_t\\index(arena owner met\\cell))) != 0"""
N2 = """                    if: nested != 0
                        cells_of :@@ (cast: (@@) owner\\storage)
                        through :size_t 0U
                        while: through < length(owner) && (cast: (@) cells_of[through]) != (cast: (@) holding)
                            through := through + 1U
                        if: through >= length(owner)
                            return: Walk\\state_form_to_int\\note(state "graph_place_read" "Reading this place of the graph through a path is not written yet.")
                        if: LowerOut\\text_word_to_int\\add(text ", ") != 0 || LowerOut\\text_number_to_int\\write(text Walk\\state_step_to_size_t\\written(state owner through)) != 0 || LowerOut\\text_word_to_int\\add(text "U, \\"\\", \\"") != 0 || LowerOut\\text_lmx_to_int\\add(text Names\\arena_address\\lookup(arena (cast: (@) holding))) != 0 || LowerOut\\text_word_to_int\\add(text "\\"))") != 0
                            return: 2
                        owner := holding
""" + W2
for old, new in ((W1, N1), (W2, N2)):
    assert s.count(old) == 1, (s.count(old), old[:100])
    s = s.replace(old, new)
# a pointer the Builder settled into a record (`const: Nil :@ @Cursor`) holds the address computed once: the method takes it from the graph
W3 = """                if: label != 0 && Walk\\state_head_place_to_int\\held(state label 0U) != 0
                    state\\wanted := label
                    state\\found := 0
                    met :c.NameHit sys.c\\zero(c.NameHit)
                    met\\level := 2
                    Walk\\state_container_limit_into_to_int\\scan(state root (cast: (size_t) -1) @met)
                    if: met\\hits = 1 && met\\type != 0 && Walk\\arena_type_to_int\\pointer(arena met\\type) != 0
"""
N3 = """                if: label != 0 && Walk\\state_head_place_to_int\\held(state label 0U) != 0
                    state\\wanted := label
                    state\\found := 0
                    met :c.NameHit sys.c\\zero(c.NameHit)
                    met\\level := 2
                    Walk\\state_container_limit_into_to_int\\scan(state root (cast: (size_t) -1) @met)
                    if: met\\hits = 1 && met\\type != 0 && Walk\\arena_type_to_int\\pointer(arena met\\type) != 0 && Printer\\arena_place\\field(arena slot) = Printer\\field\\record
                        LowerOut\\text_count_to_int\\spaces(text indent)
                        if: LowerOut\\text_lmx_to_int\\add(text label) != 0 || LowerOut\\text_word_to_int\\add(text " :") != 0 || Walk\\state_model_text_to_int\\spelled(state met\\type text) != 0 || LowerOut\\text_char_to_int\\put(text ' ') != 0
                            return: 1
                        state\\root_cell := 1
                        state\\wanted := label
                        held_written :int Walk\\state_met_text_to_int\\spot(state @met text)
                        state\\root_cell := 0
                        if: held_written != 0 || LowerOut\\text_char_to_int\\put(text '\\n') != 0
                            return: 1
                        return: 0
                    if: met\\hits = 1 && met\\type != 0 && Walk\\arena_type_to_int\\pointer(arena met\\type) != 0
"""
assert s.count(W3) == 1, s.count(W3)
s = s.replace(W3, N3)
io.open(p, "w", encoding="utf-8", newline="").write(s.replace("\n", nl))
print("ok walk: the root's cells are gone over through the modifiers' blocks")
