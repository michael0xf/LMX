# apply_t1.py TREE (over refs/opus/232r + apply_s1 + apply_texts): A PROBE of T1 (fable_pc's page WHO-BUILDS-WHOSE-GRAPH, variant (a); fable_pc decides the final form).
# A tool without components builds the program no longer on its own root: in an arena of its own, with the tool's tables of names and spellings behind its own and its
# natives and reserved sizes chained behind, and a root of its own whose first cells are the tool's kernel cells. For the translation those cells take the program's root
# for their parent and get the tool's root back after it; the arena is released when the result is out. The tool's root, its count of cells and its names are untouched.
import io, os, sys

tree = sys.argv[1]
kernel = os.path.join(tree, "lmx-dev", "kernel-3", "kernel")


def load(name):
    raw = io.open(os.path.join(kernel, name), encoding="utf-8", newline="").read()
    return raw.replace("\r\n", "\n"), "\r\n" if "\r\n" in raw else "\n"


def one(text, old, new, where):
    assert text.count(old) == 1, (where, text.count(old), old)
    return text.replace(old, new)


text, nl = load("tool.lm2")
# 1. the arena of the program, made where the tool would cut its own root
old = """                    if: items = 0U || items > length(onto)
                        Platform\\text\\line("tool: the recipe names no components, and this tool cannot tell its own kernel in its graph (the first line of the C beside it)")
                        result := 10
                    else:
                        onto\\length := items
"""
new = """                    if: items = 0U || items > length(onto)
                        Platform\\text\\line("tool: the recipe names no components, and this tool cannot tell its own kernel in its graph (the first line of the C beside it)")
                        result := 10
                    else:
                        program_arena := Tool\\arena_root_count_to_ref_KernelArena\\apart(home onto items)
                        if: program_arena = 0
                            result := 3
                        else:
                            kernel_home := home
                            kernel_root := onto
                            onto := (cast: (@KernelLmx) program_arena\\program_graph)
                            home := program_arena
"""
text = one(text, old, new, "the cut")
old = """                root_read :@ 0
                home :@KernelArena arena
                onto :@KernelLmx 0
"""
new = """                root_read :@ 0
                home :@KernelArena arena
                onto :@KernelLmx 0
                @KernelArena: program_arena := 0, kernel_home := 0
                kernel_root :@KernelLmx 0
"""
text = one(text, old, new, "the locals")
# 2. given back at the end: the parents first, then the arena
old = """                # what was taken is given back; the graphs stay in the arena, which the stub releases
                Memory\\address\\free(recipe_text)
"""
new = """                # the kernel's cells have the tool's root for their parent again, and the program's arena goes
                if: program_arena != 0
                    Tool\\arena_root_count_to_int\\back(program_arena kernel_root items)
                # what was taken is given back; the graphs stay in the arena, which the stub releases
                Memory\\address\\free(recipe_text)
"""
text = one(text, old, new, "the end")
# 3. the two methods
old = """        arena_components_folder_path_whole_index_root:
            arena :@KernelArena
"""
new = """        arena_root_count_to_ref_KernelArena:
            arena :@KernelArena
            root :@KernelLmx
            count :size_t
            return: @KernelArena
            # the program's arena: the kernel's tables behind, the kernel's cells first in its root and, while the program is translated, under it
            apart:
                program :@KernelArena Message\\canonical_chunk_size\\open(Types\\arena_to_ref_KernelArena\\canonical(arena) arena\\chunk_size)
                if: program = 0
                    return: 0
                program\\system_end := arena\\system_end
                program\\kernel_end := arena\\kernel_end
                program\\natives_sealed := arena\\natives_sealed
                program\\door := arena\\door
                program\\platforms := arena\\platforms
                program\\import_met := arena\\import_met
                owner :@KernelRootFields (cast: (@KernelRootFields) arena\\root\\storage)
                own :@KernelRootFields (cast: (@KernelRootFields) program\\root\\storage)
                own\\decimal_written := owner\\decimal_written
                own\\real_written := owner\\real_written
                own\\bigint_written := owner\\bigint_written
                if: Names\\arena_next_to_int\\fronted(program (cast: (@KernelLmx) (owner\\names)@) (cast: (@KernelLmx) (owner\\spellings_index)@)) != 0
                    Arena\\arena\\release(program)
                    return: 0
                older_native :@KernelLmx (cast: (@KernelLmx) (owner\\native)@)
                if: older_native != 0
                    (own\\native)@ := (cast: (@) RowTable\\arena_kind_parent_next_width_room_to_ref_lmx\\made(program Types\\arena_to_ref_lmx\\pointer_array(program) program\\root older_native 2U 64U))
                older_reserves :@KernelLmx (cast: (@KernelLmx) (owner\\reserves)@)
                if: older_reserves != 0
                    (own\\reserves)@ := (cast: (@) RowTable\\arena_kind_parent_next_width_room_to_ref_lmx\\made(program Types\\arena_to_ref_lmx\\pointer_array(program) program\\root older_reserves 2U 16U))
                top :@KernelLmx Graph\\arena_parent_count\\create(program 0 count)
                if: top = 0
                    Arena\\arena\\release(program)
                    return: 0
                if: count != 0U
                    Memory\\destination_source_count\\copy(top\\storage root\\storage count * sizeof(@))
                cells :@@ (cast: (@@) top\\storage)
                at :size_t 0U
                while: at < count
                    child :@KernelLmx (cast: (@KernelLmx) cells[at])
                    if: child != 0 && Records\\value\\type_of((cast: (@byte) child)) = Types\\arena_to_ref_lmx\\structure(program) && child\\parent = root
                        child\\parent := top
                    at := at + 1U
                program\\program_graph := top
                return: program
        ---
        arena_root_count_to_int:
            arena :@KernelArena
            root :@KernelLmx
            count :size_t
            return: int
            back:
                top :@KernelLmx arena\\program_graph
                cells :@@ (cast: (@@) root\\storage)
                at :size_t 0U
                while: at < count
                    child :@KernelLmx (cast: (@KernelLmx) cells[at])
                    if: child != 0 && Records\\value\\type_of((cast: (@byte) child)) = Types\\arena_to_ref_lmx\\structure(arena) && child\\parent = top
                        child\\parent := root
                    at := at + 1U
                Arena\\arena\\release(arena)
                return: 0
        ---
        arena_components_folder_path_whole_index_root:
            arena :@KernelArena
"""
text = one(text, old, new, "the methods")
# A TRIAL ONLY (--switch): with LMX_NOAPART set the tool cuts its own root as before, so that one tool gives both products to compare
if "--switch" in sys.argv:
    text = one(text, """                        program_arena := Tool\\arena_root_count_to_ref_KernelArena\\apart(home onto items)
                        if: program_arena = 0
                            result := 3
                        else:
                            kernel_home := home
""", """                        if: c.getenv("LMX_NOAPART") != 0
                            onto\\length := items
                        else:
                            program_arena := Tool\\arena_root_count_to_ref_KernelArena\\apart(home onto items)
                        if: program_arena = 0 && c.getenv("LMX_NOAPART") = 0
                            result := 3
                        if: program_arena != 0
                            kernel_home := home
""", "switch")
    text = one(text, """                            kernel_root := onto
                            onto := (cast: (@KernelLmx) program_arena\\program_graph)
                            home := program_arena
""", """                            kernel_root := onto
                            onto := (cast: (@KernelLmx) program_arena\\program_graph)
                            home := program_arena
""", "switch body")
io.open(os.path.join(kernel, "tool.lm2"), "w", encoding="utf-8", newline="").write(text.replace("\n", nl))
print("applied T1 probe: the program in an arena of its own (tool.lm2)")
