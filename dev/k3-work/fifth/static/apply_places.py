# apply_places.py TREE (over a tree with apply_sealed.py, e.g. opus's cm234): the judge of 72.1 as a check the kernel writes itself. With LMX_PLACES=<file> the tool
# writes, before it translates, the places of the kernel's graph it built; with LMX_PLACES_START=<file> a product writes the places of the graph it starts with. One
# line a record, in the order of the cells: depth, index, offset in the graph's chunk, structure or not. The two files are equal where the places agree; the first
# differing line names the record. Without the variables nothing is written.
import io, os, sys

tree = sys.argv[1]
kernel = os.path.join(tree, "lmx-dev", "kernel-3", "kernel")


def load(name):
    raw = io.open(os.path.join(kernel, name), encoding="utf-8", newline="").read()
    return raw.replace("\r\n", "\n"), "\r\n" if "\r\n" in raw else "\n"


def store(name, text, nl):
    io.open(os.path.join(kernel, name), "w", encoding="utf-8", newline="").write(text.replace("\n", nl))


def one(text, old, new, where):
    assert text.count(old) == 1, (where, text.count(old), old)
    return text.replace(old, new)


METHOD = """        # THE PLACES OF THE KERNEL'S GRAPH, to compare the translation's with the start's (work_plan.md, item 72.1): the first count items of root, each record in the
        # order of its cells, an owned Structure walked down. A line `depth index offset structure`, the offset from the beginning of the graph's chunk, `out` where the
        # record does not lie in it. 0, or 1 where it cannot be written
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

splice, nl = load("splice.lm2")
anchor = "        text_count_to_size_t:\n            text :@char\n            count :size_t\n            return: size_t\n"
splice = one(splice, anchor, METHOD + anchor, "splice")
store("splice.lm2", splice, nl)


def call(pad, var, arena, root):
    return [pad + "%s :@char c.getenv(\"%s\")" % (var, "LMX_PLACES" if var == "places_to" else "LMX_PLACES_START"),
            pad + "if: %s != 0 && %s != 0" % (var, root),
            pad + "    Splice\\arena_root_count_path_to_int\\places(%s %s %s\\kernel_end %s)" % (arena, root, arena, var)]


tool, nl = load("tool.lm2")
rows = tool.split("\n")
found = [i for i, r in enumerate(rows) if r.strip().startswith("result := Tool\\arena_root_made\\compile(home root unchanged @made_read 1)")]
assert len(found) == 1, found
pad = rows[found[0]][: len(rows[found[0]]) - len(rows[found[0]].lstrip())]
rows[found[0]:found[0]] = call(pad, "places_to", "home", "root")
store("tool.lm2", "\n".join(rows), nl)

stub, nl = load("stub.lm2")
rows = stub.split("\n")
found = [i for i, r in enumerate(rows) if r.strip().startswith("root := Splice\\arena_text_split_bound_refusal_to_ref_lmx\\sealed(arena text split 1")]
assert len(found) == 1, found
pad = rows[found[0]][: len(rows[found[0]]) - len(rows[found[0]].lstrip())]
rows[found[0] + 1 : found[0] + 1] = call(pad, "places_start", "arena", "root")
store("stub.lm2", "\n".join(rows), nl)
print("applied places: the tool and a product write the places of the kernel's graph where LMX_PLACES and LMX_PLACES_START say")
