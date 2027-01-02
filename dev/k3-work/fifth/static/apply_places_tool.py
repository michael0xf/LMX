# apply_places_tool.py TREE (work_plan.md, item 72, step «б»; over gn234, to go in after 234): the places of the kernel's graph are compared with every build of the
# generations, so that the agreement of the translation and the start cannot be lost unseen. The writing is in the tool's own code alone (kernel/tool.lm2): nothing
# is added to what every product runs at its start. With LMX_PLACES=<file> the tool writes, before it translates its kernel, the places of the graph it built; with
# LMX_PLACES_START=<file> the tool writes, as it is started, the places of the graph it started with. generations_wsl.sh sets the first for the translation of
# generation 3, starts generation 3's tool once with the second and asks the two files to be equal (=== PLACES AGREE); else the step is red, and the first differing
# record is named. One line a record: depth, index, offset in the graph's chunk, structure or not.
import io, os, sys

tree = sys.argv[1]
TOOL = os.path.join(tree, "lmx-dev", "kernel-3", "kernel", "tool.lm2")
GENERATIONS = os.path.join(tree, "tools", "lmx_dev", "generations_wsl.sh")


def load(path):
    raw = io.open(path, encoding="utf-8", newline="").read()
    return raw.replace("\r\n", "\n"), "\r\n" if "\r\n" in raw else "\n"


def store(path, text, nl):
    io.open(path, "w", encoding="utf-8", newline="").write(text.replace("\n", nl))


def one(text, old, new, where):
    assert text.count(old) == 1, (where, text.count(old), old)
    return text.replace(old, new)


METHOD = """        # THE PLACES OF THE KERNEL'S GRAPH, to compare the translation's with the start's (work_plan.md, item 72): the first count items of root, each record in the order
        # of its cells, an owned Structure walked down. A line `depth index offset structure`, the offset from the beginning of the graph's chunk, `out` where the record
        # does not lie in it. 0, or 1 where it cannot be written
        arena_root_count_path_to_int:
            arena :@KernelArena
            root :@KernelLmx
            count :size_t
            const: path :@char
            return: int
            places:
                if: arena = 0 || root = 0 || arena\\graph_base = 0 || path = 0
                    return: 1
                chunk :@KernelChunk arena\\eternal_first
                while: chunk != 0 && chunk\\bytes != arena\\graph_base
                    chunk := chunk\\next
                if: chunk = 0
                    return: 1
                stream :@ Platform\\path_mode\\open((cast: (@char) path) "w")
                if: stream = 0
                    return: 1
                nodes :@@ (cast: (@@) Memory\\count_size\\allocate(65536U sizeof(@)))
                ats :@size_t (cast: (@size_t) Memory\\count_size\\allocate(65536U sizeof(size_t)))
                if: nodes = 0 || ats = 0
                    return: 1
                nodes[0] := (cast: (@) root)
                ats[0] := 0U
                depth :size_t 1U
                while: depth != 0U
                    node :@KernelLmx (cast: (@KernelLmx) nodes[depth - 1U])
                    at :size_t ats[depth - 1U]
                    limit :size_t length(node)
                    if: depth = 1U && count < limit
                        limit := count
                    if: at >= limit
                        depth := depth - 1U
                        continue
                    ats[depth - 1U] := at + 1U
                    cells :@@ (cast: (@@) node\\storage)
                    held :@ cells[at]
                    if: held = 0
                        c.fprintf(stream "%lu %lu none\\n" (cast: (ulong) depth) (cast: (ulong) at))
                        continue
                    value :@byte (cast: (@byte) held)
                    structured :int (cast: (int) (Records\\value\\type_of(value) = Types\\arena_to_ref_lmx\\structure(arena)))
                    if: value >= chunk\\bytes && value < chunk\\bytes + chunk\\capacity
                        c.fprintf(stream "%lu %lu %lu %d\\n" (cast: (ulong) depth) (cast: (ulong) at) (cast: (ulong) (value - chunk\\bytes)) structured)
                    else:
                        c.fprintf(stream "%lu %lu out %d\\n" (cast: (ulong) depth) (cast: (ulong) at) structured)
                    if: structured != 0 && depth < 65536U
                        child :@KernelLmx (cast: (@KernelLmx) held)
                        if: child\\parent = node
                            nodes[depth] := held
                            ats[depth] := 0U
                            depth := depth + 1U
                c.fclose(stream)
                Memory\\address\\free(nodes)
                Memory\\address\\free(ats)
                return: 0
        ---
"""

tool, nl = load(TOOL)
assert "LMX_PLACES" not in tool, "the tool writes its places already"
tool = one(tool, "        arena_launch:\n", METHOD + "        arena_launch:\n", "the method")
anchor = "                settings :@ExecutorSettingsFields (cast: (@ExecutorSettingsFields) launch\\storage)\n"
start = ("                places_start :@char c.getenv(\"LMX_PLACES_START\")\n"
         "                if: places_start != 0\n"
         "                    Tool\\arena_root_count_path_to_int\\places(arena Thread\\item_to_ref_lmx\\graph(Thread\\ref_lmx\\current()) arena\\kernel_end places_start)\n")
tool = one(tool, anchor, start + anchor, "the start's half")
rows = tool.split("\n")
found = [i for i, r in enumerate(rows) if r.strip().startswith("result := Tool\\arena_root_made\\compile(home root unchanged @made_read 1)")]
assert len(found) == 1, ("the translation's half", found)
pad = rows[found[0]][: len(rows[found[0]]) - len(rows[found[0]].lstrip())]
rows[found[0]:found[0]] = [pad + "places_to :@char c.getenv(\"LMX_PLACES\")",
                          pad + "if: places_to != 0 && root != 0",
                          pad + "    Tool\\arena_root_count_path_to_int\\places(home root home\\kernel_end places_to)"]
store(TOOL, "\n".join(rows), nl)

gen, nl = load(GENERATIONS)
for what in ('translate "$B/3/lmx" "$B/4" "product 3, by product 2"', 'translate "$B/3/lmx" "$B/4" "product 4, by product 3"'):
    indent = "    " if "product 4" in what else ""
    gen = one(gen, indent + what + "\n",
              indent + 'export LMX_PLACES="$OUT/places.translation"\n' + indent + what + "\n" + indent + "unset LMX_PLACES\n", what)
anchor = '    echo "verdict=GENERATIONS DIFFER" >> "$OUT/verdict.txt"; code=1\nfi\n'
CHECK = """# THE PLACES OF THE GRAPH (work_plan.md, 72): every record of the kernel's graph lies at the same place when generation 3's tool translated the kernel and when
# that tool starts; a change that shifts a record on one side only makes the step red. A kernel whose tool writes no places is not asked
if grep -q LMX_PLACES "$SOURCES/kernel/tool.lm2"; then
    d=$(mktemp -d); cp "$B/3/lmx" "$B/3/lmx.lmx" "$d/"
    ( cd "$d" && LMX_PLACES_START="$OUT/places.start" timeout 120 ./lmx > /dev/null 2>&1 ); rm -rf "$d"
    records=0; [ -f "$OUT/places.translation" ] && records=$(wc -l < "$OUT/places.translation")
    if [ "$records" -gt 100000 ] && [ -f "$OUT/places.start" ] && cmp -s "$OUT/places.translation" "$OUT/places.start"; then
        echo "=== PLACES AGREE: $records records"; echo "verdict=PLACES AGREE $records" >> "$OUT/verdict.txt"
    else
        line=0; [ -f "$OUT/places.translation" ] && [ -f "$OUT/places.start" ] && line=$(paste -d'|' "$OUT/places.translation" "$OUT/places.start" | awk -F'|' '$1 != $2 { print NR; exit }')
        echo "=== PLACES DIFFER: $records records translated, the first difference in line $line (depth index offset structure)"
        [ "$line" != 0 ] && echo "    translation: $(sed -n "${line}p" "$OUT/places.translation")" && echo "    start:       $(sed -n "${line}p" "$OUT/places.start")"
        echo "verdict=PLACES DIFFER at line $line" >> "$OUT/verdict.txt"; code=1
    fi
fi
"""
gen = one(gen, anchor, anchor + CHECK, "the verdict")
store(GENERATIONS, gen, nl)
print("applied places: the tool writes its places; generations_wsl.sh compares the translation's with the start's")
