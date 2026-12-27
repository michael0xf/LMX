# apply_start.py CHECKOUT (the folder that holds lmx-dev and tools): the recipe's word `start`: `full` or `compact` (docs/DECISIONS.md#kernel-start-has-two-modes,
# kernel-implementation#start-modes). full: the product holds the kernel's whole graph whatever the walk found; compact: a program whose product would need it is refused
# by words at the first of its methods that asks; no word: the rule of item 31, as today. The table gives the word by a row's note `start: full;` or `start: compact;`.
import io, sys
C = sys.argv[1]
def edit(path, pairs):
    p = C + "/" + path
    raw = io.open(p, encoding="utf-8", newline="").read()
    nl = "\r\n" if "\r\n" in raw else "\n"
    s = raw.replace("\r\n", "\n")
    for old, new in pairs:
        assert s.count(old) == 1, (path, old[:70], s.count(old))
        s = s.replace(old, new)
    io.open(p, "w", encoding="utf-8", newline="").write(s.replace("\n", nl))
K = "lmx-dev/kernel-3/kernel/"
edit(K + "layout.lm2", [("""            own_product :int, own_candidate :int
""", """            own_product :int, own_candidate :int
            # the recipe's `start`: 0 none (the walk decides), 1 full, 2 compact
            start_mode :int
""")])
edit(K + "arena.lm2", [("""                arena\\own_candidate := 0
                arena\\rows_sealed := 0
""", """                arena\\own_candidate := 0
                arena\\start_mode := 0
                arena\\rows_sealed := 0
""")])
edit(K + "recipe.lm2", [("""            catalogue:
                return: Recipe\\arena_root_name_to_lmx\\field(arena Recipe\\arena_root_to_lmx\\recipe(arena root) "catalogue")
            ---
""", """            catalogue:
                return: Recipe\\arena_root_name_to_lmx\\field(arena Recipe\\arena_root_to_lmx\\recipe(arena root) "catalogue")
            ---
            # the Structure of the optional field `start`: `full` or `compact`; 0 where the field is absent
            start:
                return: Recipe\\arena_root_name_to_lmx\\field(arena Recipe\\arena_root_to_lmx\\recipe(arena root) "start")
            ---
""")])
edit(K + "tool.lm2", [("""                        home\\catalogue := catalogue
                # 3. THE PROGRAM COMPILED""", """                        home\\catalogue := catalogue
                # the start mode the recipe names
                if: result = 0
                    started :@KernelLmx Recipe\\arena_root\\start(arena recipe)
                    if: started != 0
                        result := 6
                        if: length(started) = 1U
                            starting :@@ (cast: (@@) started\\storage)
                            if: Printer\\arena_name_word\\equals(arena Names\\arena_slot\\lookup(arena starting) "full") != 0
                                home\\start_mode := 1
                                result := 0
                            if: Printer\\arena_name_word\\equals(arena Names\\arena_slot\\lookup(arena starting) "compact") != 0
                                home\\start_mode := 2
                                result := 0
                        if: result != 0
                            Platform\\text\\line("tool: the recipe: `start` holds `full` or `compact`")
                # 3. THE PROGRAM COMPILED"""),
("""                home\\catalogue := 0
""", """                home\\catalogue := 0
                home\\start_mode := 0
""")])
edit(K + "unit.lm2", [("""                arena\\own_candidate := own
                Memory\\address\\free(asked)
""", """                # the recipe's start mode: full holds the kernel's whole graph; compact refuses a program that would need it, at the first of its methods that asks
                if: arena\\start_mode = 1
                    own := 0
                if: arena\\start_mode = 2 && own = 0
                    asker :@KernelLmx state\\code_root
                    n := 1U
                    while: n < count && asker = state\\code_root
                        if: asked[n] != 0 && kernel[n] = 0
                            asker := (cast: (@KernelLmx) state\\reach[n - 1U])
                        n := n + 1U
                    refusal :@LowerText LowerOut\\to_ref_text\\new()
                    if: refusal = 0 || LowerOut\\text_word_to_int\\add(refusal "the recipe says start: compact, and here the program asks the graph of the kernel") != 0
                        return: 1
                    if: Unit\\arena_refused_text_node_to_int\\note(state\\arena Unit\\state_to_ref_array\\list(state) refusal asker) != 0
                        return: 1
                    LowerOut\\text_to_int\\release(refusal)
                arena\\own_candidate := own
                Memory\\address\\free(asked)
""")])
edit("tools/lmx_dev/acceptance_by_tool_wsl.sh", [("""prep "$SOURCES" "$folder/sources" "$SOURCES/tests/$file" "$entry" 2> "$folder/prepare.err" || { not_prepared; exit 0; }
""", """prep "$SOURCES" "$folder/sources" "$SOURCES/tests/$file" "$entry" 2> "$folder/prepare.err" || { not_prepared; exit 0; }
# a row whose note says `start: full;` or `start: compact;` gives its recipe that start mode
case "${5:-}" in
    *"start: full;"*) sed -i 's/^recipe:$/recipe:\\n    start: full/' "$folder/sources/recipe.lm2" ;;
    *"start: compact;"*) sed -i 's/^recipe:$/recipe:\\n    start: compact/' "$folder/sources/recipe.lm2" ;;
esac
""")])
print("ok the recipe's start mode")
