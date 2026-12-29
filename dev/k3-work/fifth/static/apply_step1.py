# apply_step1.py TREE (over refs/opus/233D): 72.1, first step (PAGE-72-1.md, point 11a) — the system's text is read the same way by the start of a product and by
# the tool that translates it: one method, pieces of whole root items, at least 256 KiB each. Judges: generations equal; the tool built with this step, translating the tree WITHOUT
# it, writes the same C and text as the tool without it (the graph read in pieces is the graph read at once).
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


# 1. the method, beside the splitter of the root's items
splice, nl = load("splice.lm2")
anchor = "        text_count_to_size_t:\n            text :@char\n            count :size_t\n            return: size_t\n"
splice = one(splice, anchor, """        # THE TEXT OF THE SYSTEM, read the same way by the start of a product and by the tool that translates it (work_plan.md, item 72.1): pieces of whole root items,
        # at least 256 KiB each, of which the builder holds one at a time. The first makes the root, the others continue it; the cells that wait are settled once, after
        # the last, when every cell of the root stands. 0 where the reader or the builder refuses (refusal) or memory is short
        arena_text_count_refusal_to_ref_lmx:
            arena :@KernelArena
            const: text :@char
            count :size_t
            refusal :@@P0Document
            return: @KernelLmx
            pieces:
                size_t: taken := 0U, piece := 0U, least := 262144U
                while: taken < count && taken < least
                    taken := Splice\\text_count_start_to_size_t_item\\item((cast: (@char) text) count taken)
                loaded :@KernelLmx L1Graph\\arena_bytes_count_refusal\\read(arena text taken refusal)
                first_cells :size_t 0U
                if: loaded != 0
                    first_cells := length(loaded)
                if: loaded != 0 && taken < count
                    arena\\owing_held := 1
                while: loaded != 0 && taken < count
                    piece := taken
                    while: piece < count && piece - taken < least
                        piece := Splice\\text_count_start_to_size_t_item\\item((cast: (@char) text) count piece)
                    more_settled :size_t 0U
                    if: Builder\\arena_root_bytes_count_refusal\\continued(arena loaded text + taken piece - taken refusal @more_settled) != 0
                        loaded := 0
                    taken := piece
                # the cells that wait, once: every cell of the root stands, and the names of the pieces after the first are the brought ones
                if: arena\\owing_held != 0
                    arena\\owing_held := 0
                    if: loaded != 0 && arena\\waiting_lost = 0
                        late :size_t 0U
                        arena\\owing_from := first_cells
                        if: Builder\\arena_root_from\\owing(arena loaded length(loaded) @late) != 0
                            loaded := 0
                        arena\\owing_from := 0U
                return: loaded
        ---
""" + anchor, "splice")
store("splice.lm2", splice, nl)

# 2. the start takes it
stub, nl = load("stub.lm2")
rows = stub.split("\n")
a = next(i for i, r in enumerate(rows) if r.strip() == "size_t: taken := 0U, piece := 0U, least := 262144U")
b = next(i for i in range(a, len(rows)) if rows[i].strip() == "arena\\owing_from := 0U")
while rows[a - 1].strip().startswith("#"):
    a -= 1
pad = rows[b - 0][: len(rows[a]) - len(rows[a].lstrip())]
pad = " " * (len(rows[a]) - len(rows[a].lstrip()))
rows[a : b + 1] = [pad + "kernel :@KernelLmx Splice\\arena_text_count_refusal_to_ref_lmx\\pieces(arena text split @refusal)"]
store("stub.lm2", "\n".join(rows), nl)

# 3. the tool reads the components the same way; a refusal is read again at once, so that its place is told in the lines of the whole text
tool, nl = load("tool.lm2")
tool = one(tool, """                        root := L1Graph\\arena_bytes_count_refusal\\read(arena whole\\bytes + started whole\\used - started @refusal)
""", """                        root := Splice\\arena_text_count_refusal_to_ref_lmx\\pieces(arena whole\\bytes + started whole\\used - started @refusal)
                        if: root = 0 && refusal != 0
                            Document\\document\\close(refusal)
                            refusal := 0
                            root := L1Graph\\arena_bytes_count_refusal\\read(arena whole\\bytes + started whole\\used - started @refusal)
""", "tool")
store("tool.lm2", tool, nl)
print("applied step 1 of 72.1: the start and the tool read the system's text by one method, in the same pieces")
