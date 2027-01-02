# apply_places_prog.py TREE (a CHECK BUILD only, never a release; over in234; work_plan.md 72 «б», the program): how far the places of a PROGRAM's graph differ between
# the translation and the start. Adds to kernel/tool.lm2 a method that writes the records of root from `from` on: `depth index address structured` (the index at the
# first level counted from `from`), then the chunks of the arena (`chunk sealed|ordinary bytes capacity`) and `from F length L base B`. The tool writes, before each
# compile, with LMX_PLACES_PROG=<file>, from its kernel's count of items; kernel/stub.lm2 writes, once the graph of the product is read, with
# LMX_PLACES_PROG_START=<file>, from the same count (0 for a product whose text is its own). places_prog_cmp.py compares two such files.
import io, os, sys

tree = sys.argv[1]
kernel = os.path.join(tree, "lmx-dev", "kernel-3", "kernel")


def load(name):
    raw = io.open(os.path.join(kernel, name), encoding="utf-8", newline="").read()
    return raw.replace("\r\n", "\n"), "\r\n" if "\r\n" in raw else "\n"


def store(name, text, nl):
    io.open(os.path.join(kernel, name), "w", encoding="utf-8", newline="").write(text.replace("\n", nl))


def one(text, old, new, what):
    assert text.count(old) == 1, (what, text.count(old), old)
    return text.replace(old, new)


METHOD = """        # THE PLACES OF A PROGRAM'S GRAPH (a check build only; work_plan.md 72): the items of root from `from` on, each record in the order of its cells, an owned
        # Structure walked down: `depth index address structured`, the index at the first level counted from `from`; then the chunks of the arena
        arena_root_from_path_to_int:
            arena :@KernelArena
            root :@KernelLmx
            from :size_t
            const: path :@char
            return: int
            dumped:
                if: arena = 0 || root = 0 || path = 0 || from > length(root)
                    return: 1
                stream :@ Platform\\path_mode\\open((cast: (@char) path) "w")
                if: stream = 0
                    return: 1
                nodes :@@ (cast: (@@) Memory\\count_size\\allocate(65536U sizeof(@)))
                ats :@size_t (cast: (@size_t) Memory\\count_size\\allocate(65536U sizeof(size_t)))
                if: nodes = 0 || ats = 0
                    return: 1
                nodes[0] := (cast: (@) root)
                ats[0] := from
                depth :size_t 1U
                while: depth != 0U
                    node :@KernelLmx (cast: (@KernelLmx) nodes[depth - 1U])
                    at :size_t ats[depth - 1U]
                    if: at >= length(node)
                        depth := depth - 1U
                        continue
                    ats[depth - 1U] := at + 1U
                    shown :size_t at
                    if: depth = 1U
                        shown := at - from
                    cells :@@ (cast: (@@) node\\storage)
                    held :@ cells[at]
                    if: held = 0
                        c.fprintf(stream "%lu %lu none\\n" (cast: (ulong) depth) (cast: (ulong) shown))
                        continue
                    value :@byte (cast: (@byte) held)
                    structured :int (cast: (int) (Records\\value\\type_of(value) = Types\\arena_to_ref_lmx\\structure(arena)))
                    label :@KernelLmx Names\\arena_slot\\lookup(arena cells + at)
                    c.fprintf(stream "%lu %lu %lu %d" (cast: (ulong) depth) (cast: (ulong) shown) (cast: (ulong) (cast: (uintptr_t) value)) structured)
                    if: label != 0 && label\\storage != 0
                        c.fprintf(stream " name=%.*s" (cast: (int) length(label)) (cast: (@char) label\\storage))
                    if: Records\\value\\type_of(value) = Types\\arena_to_ref_lmx\\characters(arena)
                        words :@KernelLmx (cast: (@KernelLmx) held)
                        shown_length :size_t length(words)
                        if: shown_length > 40U
                            shown_length := 40U
                        c.fprintf(stream " text=%.*s" (cast: (int) shown_length) (cast: (@char) words\\storage))
                    c.fprintf(stream "\\n")
                    if: structured != 0 && depth < 65536U
                        child :@KernelLmx (cast: (@KernelLmx) held)
                        if: child\\parent = node
                            nodes[depth] := held
                            ats[depth] := 0U
                            depth := depth + 1U
                chunk :@KernelChunk arena\\eternal_first
                while: chunk != 0
                    c.fprintf(stream "chunk sealed %lu %lu\\n" (cast: (ulong) (cast: (uintptr_t) chunk\\bytes)) (cast: (ulong) chunk\\capacity))
                    chunk := chunk\\next
                chunk := arena\\first
                while: chunk != 0
                    c.fprintf(stream "chunk ordinary %lu %lu\\n" (cast: (ulong) (cast: (uintptr_t) chunk\\bytes)) (cast: (ulong) chunk\\capacity))
                    chunk := chunk\\next
                c.fprintf(stream "from %lu length %lu base %lu\\n" (cast: (ulong) from) (cast: (ulong) length(root)) (cast: (ulong) (cast: (uintptr_t) arena\\graph_base)))
                c.fclose(stream)
                Memory\\address\\free(nodes)
                Memory\\address\\free(ats)
                return: 0
        ---
"""

tool, nl = load("tool.lm2")
assert "LMX_PLACES_PROG" not in tool
tool = one(tool, "        arena_launch:\n", METHOD + "        arena_launch:\n", "the method")
rows = tool.split("\n")
done = 0
for i in range(len(rows) - 1, -1, -1):
    r = rows[i].strip()
    if r.startswith("result := Tool\\arena_root_made\\compile(home root unchanged @made_read"):
        pad = rows[i][: len(rows[i]) - len(rows[i].lstrip())]
        name = "prog_to" if done == 0 else "prog_again"
        rows[i:i] = [pad + "%s :@char c.getenv(\"LMX_PLACES_PROG\")" % name,
                     pad + "if: %s != 0 && root != 0" % name,
                     pad + "    Tool\\arena_root_from_path_to_int\\dumped(home root home\\kernel_end %s)" % name]
        done += 1
assert done >= 1, "no compile call"
store("tool.lm2", "\n".join(rows), nl)

stub, nl = load("stub.lm2")
anchor = "                Memory\\address\\free(text)\n                Memory\\address\\free(name)\n                return: root\n"
start = ("                prog_start :@char c.getenv(\"LMX_PLACES_PROG_START\")\n"
         "                if: prog_start != 0 && root != 0\n"
         "                    Tool\\arena_root_from_path_to_int\\dumped(arena root arena\\kernel_end prog_start)\n")
stub = one(stub, anchor, start + anchor, "the start of a product")
store("stub.lm2", stub, nl)
print("applied places_prog: %d compile call(s) in the tool, one read in the stub (a check build only)" % done)
