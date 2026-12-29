# apply_t1form.py TREE [--switch] (over refs/opus/232r + apply_s1 + apply_texts): T1 in fable_pc's form (WHO-BUILDS-WHOSE-GRAPH, the end of the last section). The program
# of a tool without components is built in an arena of its own, with the tool's tables behind its own; its root has parent 0 and its first cells are the tool's kernel
# cells, whose parent stays the tool's root (nobody's parent changes). The arena keeps that root behind (behind_root), and one method answers "the root of this cell as
# this unit sees it": a climb that ends at the root behind answers the unit's root. A second one answers "is this cell of the top level". The root cells of the unit's
# root are the whole level (the kernel's, then the program's), so an enumeration of them needs no chain. Twelve climbs are turned (VERDICT-ROOTS.md). The arena behind
# another is opened by Message\arena_to_ref_KernelArena\behind (T2's working arena takes it too).
import io, os, sys

tree = sys.argv[1]
kernel = os.path.join(tree, "lmx-dev", "kernel-3", "kernel")
trial = "--switch" in sys.argv


def load(name):
    raw = io.open(os.path.join(kernel, name), encoding="utf-8", newline="").read()
    return raw.replace("\r\n", "\n"), "\r\n" if "\r\n" in raw else "\n"


def store(name, text, nl):
    io.open(os.path.join(kernel, name), "w", encoding="utf-8", newline="").write(text.replace("\n", nl))


def one(text, old, new, where, times=1):
    assert text.count(old) == times, (where, text.count(old), times, old)
    return text.replace(old, new)


def mend(name, pairs):
    text, nl = load(name)
    for old, new in pairs:
        text = one(text, old, new, name)
    store(name, text, nl)


mend("layout.lm2", [("""            shadow_of :@KernelLmx
""", """            shadow_of :@KernelLmx
            # the root of the level behind this arena's own root (the tool's root behind a program's), 0 where there is none (kernel/walk.lm2 arena_cell_to_ref_lmx)
            behind_root :@KernelLmx
""")])
mend("arena.lm2", [("""                arena\\shadow_of := 0
""", """                arena\\shadow_of := 0
                arena\\behind_root := 0
""")])

# the pair, in front of the first group of walk.lm2 that asks it, and the five climbs
text, nl = load("walk.lm2")
pair = """        # THE ROOT OF A CELL AS THE UNIT SEES IT: the top its `parent` chain ends at; where that top is the root behind the unit's (a tool's kernel cells behind a program's
        # root), the unit's root. No place compares with a root by itself
        arena_cell_to_ref_lmx:
            arena :@KernelArena
            cell :@KernelLmx
            return: @KernelLmx
            unit_root:
                top :@KernelLmx cell
                while: top != 0 && top\\parent != 0
                    top := top\\parent
                if: top != 0 && arena\\behind_root != 0 && top = arena\\behind_root
                    return: arena\\program_graph
                return: top
        ---
        # 1 where the cell is of the top level: its `parent` is a root (the unit's or one behind it)
        arena_cell_to_int:
            arena :@KernelArena
            cell :@KernelLmx
            return: int
            top_level:
                if: cell = 0 || cell\\parent = 0
                    return: 0
                over :@KernelLmx cell\\parent
                return: (cast: (int) (over\\parent = 0))
        ---
"""
head = text.index("\nimmutable:\n")
first = text.index("\n    Walk:\n", head)
start = text.index("\n        ", text.index("\n        import: @layout\n", first) + 1) + 1
text = text[:start] + pair + text[start:]
# system_method and kernel_method: the root compared with
text = one(text, """                root :@KernelLmx top\\parent
                cells :@@ (cast: (@@) root\\storage)
                answer :int 0
                at :size_t 0U
                while: at < state\\arena\\system_end && at < length(root) && answer = 0
""", """                root :@KernelLmx Walk\\arena_cell_to_ref_lmx\\unit_root(state\\arena top\\parent)
                cells :@@ (cast: (@@) root\\storage)
                answer :int 0
                at :size_t 0U
                while: at < state\\arena\\system_end && at < length(root) && answer = 0
""", "system_method")
text = one(text, """                root :@KernelLmx top\\parent
                cells :@@ (cast: (@@) root\\storage)
                at :size_t 0U
                while: at < state\\arena\\kernel_end && at < length(root)
""", """                root :@KernelLmx Walk\\arena_cell_to_ref_lmx\\unit_root(state\\arena top\\parent)
                cells :@@ (cast: (@@) root\\storage)
                at :size_t 0U
                while: at < state\\arena\\kernel_end && at < length(root)
""", "kernel_method")
# gathered, elsewhere, looked_for: the level whose names are asked
text = one(text, """            gathered:
                top :@KernelLmx state\\method
                while: top != 0 && top\\parent != 0
                    top := top\\parent
                if: top = 0
""", """            gathered:
                top :@KernelLmx Walk\\arena_cell_to_ref_lmx\\unit_root(state\\arena state\\method)
                if: top = 0
""", "gathered")
text = one(text, """            elsewhere:
                top :@KernelLmx state\\form_group
                while: top\\parent != 0
                    top := top\\parent
""", """            elsewhere:
                top :@KernelLmx Walk\\arena_cell_to_ref_lmx\\unit_root(state\\arena state\\form_group)
""", "elsewhere")
text = one(text, """                    top :@KernelLmx state\\method
                    while: top != 0 && top\\parent != 0
                        top := top\\parent
                    if: pass = 1
""", """                    top :@KernelLmx Walk\\arena_cell_to_ref_lmx\\unit_root(state\\arena state\\method)
                    if: pass = 1
""", "looked_for")
# THE REMAINING PLACES (judged by meaning from finder's ROOT-CLIMBS, VERDICT-ROOTS.md): a climb whose top is compared with a root, or whose top's cells are scanned
text = one(text, """                while: top\\parent != 0 && top\\parent != root
                    top := top\\parent
""", """                while: top\\parent != 0 && top\\parent != root && Walk\\arena_cell_to_int\\top_level(state\\arena top) = 0
                    top := top\\parent
""", "kernel_to_int holds")
text = one(text, "(owner != state\\group && owner\\parent = 0 && (owner != state\\code_root ||", "(Walk\\arena_cell_to_ref_lmx\\unit_root(state\\arena owner) != state\\group && owner\\parent = 0 && (Walk\\arena_cell_to_ref_lmx\\unit_root(state\\arena owner) != state\\code_root ||", "met spot")
text = one(text, """                while: root\\parent != 0
                    root := root\\parent
                items :@@ (cast: (@@) root\\storage)
                at :size_t state\\kept_items
""", """                root := Walk\\arena_cell_to_ref_lmx\\unit_root(state\\arena root)
                items :@@ (cast: (@@) root\\storage)
                at :size_t state\\kept_items
""", "referred read")
text = one(text, """                root :@KernelLmx state\\method
                while: root\\parent != 0
                    root := root\\parent
                cells :@@ (cast: (@@) root\\storage)
                at :size_t state\\arena\\system_end
""", """                root :@KernelLmx Walk\\arena_cell_to_ref_lmx\\unit_root(state\\arena state\\method)
                cells :@@ (cast: (@@) root\\storage)
                at :size_t state\\arena\\system_end
""", "root places opened")
text = one(text, """                root :@KernelLmx state\\method
                while: root\\parent != 0
                    root := root\\parent
                room :size_t 64U
""", """                root :@KernelLmx Walk\\arena_cell_to_ref_lmx\\unit_root(state\\arena state\\method)
                room :size_t 64U
""", "supplied above")
store("walk.lm2", text, nl)

mend("unit.lm2", [("""                while: root != 0 && root\\parent != 0
                    root := root\\parent
                # the text of the kernel is left out""", """                root := Walk\\arena_cell_to_ref_lmx\\unit_root(arena root)
                # the text of the kernel is left out""")])
# the look of a package from the top: S1 (233) added the shadow to the condition, so the climb is found by either form
_builder_text = io.open(os.path.join(kernel, "builder.lm2"), encoding="utf-8", newline="").read()
_climb = "                while: top\\parent != 0 && top\\parent != root && (root != arena\\shadow || top\\parent != arena\\shadow_of)\n" \
    if "top\\parent != arena\\shadow_of" in _builder_text else "                while: top\\parent != 0 && top\\parent != root\n"
_after = "                    top := top\\parent\n                k :size_t 0U\n                while: k < arena\\system_end && k < length(root)\n"
mend("builder.lm2", [(_climb + _after, _climb[:-1] + " && Walk\\arena_cell_to_int\\top_level(arena top) = 0\n" + _after)])

# a module of the kernel reached by name from the program: the climb to its root-level Structure stops at the top level (a kernel cell's parent is the tool's root,
# never the program's: without this `Thread` was not found, and 63 letter and interpreted programs of 116 were refused)
mend("builder.lm2", [("""                    while: outer\\parent != 0 && outer\\parent != top
                        outer := outer\\parent
""", """                    while: outer\\parent != 0 && outer\\parent != top && Walk\\arena_cell_to_int\\top_level(arena outer) = 0
                        outer := outer\\parent
""")])

# an arena behind another (the program's behind the tool's; T2's working arena behind the program's)
mend("message.lm2", [("""        arena_item_view:
""", """        # An arena behind `arena`: the same limits, doors and written TYPEs; its names and spellings stand in front of `arena`'s, its natives and reserved sizes are
        # chained behind; what it makes is its own and goes with it. The root level behind is `arena`'s, unless the caller sets its own (kernel/walk.lm2)
        arena_to_ref_KernelArena:
            arena :@KernelArena
            return: @KernelArena
            behind:
                made :@KernelArena Message\\canonical_chunk_size\\open(Types\\arena_to_ref_KernelArena\\canonical(arena) arena\\chunk_size)
                if: made = 0
                    return: 0
                made\\system_end := arena\\system_end
                made\\kernel_end := arena\\kernel_end
                made\\natives_sealed := arena\\natives_sealed
                made\\door := arena\\door
                made\\platforms := arena\\platforms
                made\\import_met := arena\\import_met
                made\\behind_root := arena\\behind_root
                made\\program_graph := arena\\program_graph
                owner :@KernelRootFields (cast: (@KernelRootFields) arena\\root\\storage)
                own :@KernelRootFields (cast: (@KernelRootFields) made\\root\\storage)
                own\\decimal_written := owner\\decimal_written
                own\\real_written := owner\\real_written
                own\\bigint_written := owner\\bigint_written
                if: Names\\arena_next_to_int\\fronted(made (cast: (@KernelLmx) (owner\\names)@) (cast: (@KernelLmx) (owner\\spellings_index)@)) != 0
                    Arena\\arena\\release(made)
                    return: 0
                older_native :@KernelLmx (cast: (@KernelLmx) (owner\\native)@)
                if: older_native != 0
                    (own\\native)@ := (cast: (@) RowTable\\arena_kind_parent_next_width_room_to_ref_lmx\\made(made Types\\arena_to_ref_lmx\\pointer_array(made) made\\root older_native 2U 64U))
                older_reserves :@KernelLmx (cast: (@KernelLmx) (owner\\reserves)@)
                if: older_reserves != 0
                    (own\\reserves)@ := (cast: (@) RowTable\\arena_kind_parent_next_width_room_to_ref_lmx\\made(made Types\\arena_to_ref_lmx\\pointer_array(made) made\\root older_reserves 2U 16U))
                return: made
        ---
        arena_item_view:
""")])

# the tool: the program in its own arena
text, nl = load("tool.lm2")
text = one(text, """                    if: items = 0U || items > length(onto)
                        Platform\\text\\line("tool: the recipe names no components, and this tool cannot tell its own kernel in its graph (the first line of the C beside it)")
                        result := 10
                    else:
                        onto\\length := items
""", """                    if: items = 0U || items > length(onto)
                        Platform\\text\\line("tool: the recipe names no components, and this tool cannot tell its own kernel in its graph (the first line of the C beside it)")
                        result := 10
                    else:
                        program_arena := Tool\\arena_root_count_to_ref_KernelArena\\apart(home onto items)
                        if: program_arena = 0
                            result := 3
                        else:
                            onto := (cast: (@KernelLmx) program_arena\\program_graph)
                            home := program_arena
""", "the cut")
text = one(text, """                root_read :@ 0
                home :@KernelArena arena
                onto :@KernelLmx 0
""", """                root_read :@ 0
                home :@KernelArena arena
                onto :@KernelLmx 0
                program_arena :@KernelArena 0
""", "the locals")
text = one(text, """                # what was taken is given back; the graphs stay in the arena, which the stub releases
                Memory\\address\\free(recipe_text)
""", """                # the program's arena goes with its graph
                if: program_arena != 0
                    Arena\\arena\\release(program_arena)
                # what was taken is given back; the graphs stay in the arena, which the stub releases
                Memory\\address\\free(recipe_text)
""", "the end")
text = one(text, """        arena_components_folder_path_whole_index_root:
            arena :@KernelArena
""", """        arena_root_count_to_ref_KernelArena:
            arena :@KernelArena
            root :@KernelLmx
            count :size_t
            return: @KernelArena
            # the program's arena: an arena behind the tool's (Message), the tool's kernel cells first in its root, the tool's root behind it; nothing of the tool's changes
            apart:
                program :@KernelArena Message\\arena_to_ref_KernelArena\\behind(arena)
                if: program = 0
                    return: 0
                program\\behind_root := root
                top :@KernelLmx Graph\\arena_parent_count\\create(program 0 count)
                if: top = 0
                    Arena\\arena\\release(program)
                    return: 0
                if: count != 0U
                    Memory\\destination_source_count\\copy(top\\storage root\\storage count * sizeof(@))
                program\\program_graph := top
                return: program
        ---
        arena_components_folder_path_whole_index_root:
            arena :@KernelArena
""", "the method")
if trial:
    text = one(text, """                        program_arena := Tool\\arena_root_count_to_ref_KernelArena\\apart(home onto items)
                        if: program_arena = 0
                            result := 3
                        else:
""", """                        if: c.getenv("LMX_NOAPART") != 0
                            onto\\length := items
                        else:
                            program_arena := Tool\\arena_root_count_to_ref_KernelArena\\apart(home onto items)
                        if: program_arena = 0 && c.getenv("LMX_NOAPART") = 0
                            result := 3
                        if: program_arena != 0
""", "switch")
# A TRIAL ONLY (--switch): the tool's arena before the program is read and after the translation: its root's cells, its name and spelling rows, its allocations
if trial:
    text = one(text, """                    if: items = 0U || items > length(onto)
""", """                    if: home != 0 && onto != 0
                        judged_arena := home
                        judged_root := onto
                        Tool\\arena_root_word_to_int\\judged(judged_arena judged_root "before")
                    if: items = 0U || items > length(onto)
""", "judge before")
    text = one(text, """                # the program's arena goes with its graph
""", """                if: judged_arena != 0
                    Tool\\arena_root_word_to_int\\judged(judged_arena judged_root "after")
                if: program_arena != 0
                    Tool\\arena_root_word_to_int\\judged(program_arena (cast: (@KernelLmx) program_arena\\program_graph) "program")
                # the program's arena goes with its graph
""", "judge after")
    text = one(text, """                program_arena :@KernelArena 0
""", """                program_arena :@KernelArena 0
                judged_arena :@KernelArena 0
                judged_root :@KernelLmx 0
""", "judge locals")
    text = one(text, """        arena_root_count_to_ref_KernelArena:
""", """        arena_root_word_to_int:
            arena :@KernelArena
            root :@KernelLmx
            word :@char
            return: int
            judged:
                roots :@KernelRootFields (cast: (@KernelRootFields) arena\\root\\storage)
                c.printf("T1JUDGE %s root=%lu names=%lu spellings=%lu allocations=%lu\\n" word (cast: (ulong) length(root)) (cast: (ulong) RowTable\\table_to_size_t\\counted((cast: (@KernelLmx) (roots\\names)@))) (cast: (ulong) RowTable\\table_to_size_t\\counted((cast: (@KernelLmx) (roots\\spellings_index)@))) (cast: (ulong) arena\\allocated))
                return: 0
        ---
        arena_root_count_to_ref_KernelArena:
""", "judge method")
store("tool.lm2", text, nl)
print("applied T1 form: behind_root, the pair, twelve climbs, the program's arena" + (" (trial switch LMX_NOAPART)" if trial else ""))
