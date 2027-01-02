# apply_chunked.py TREE (over apply_one_road.py): a program's text read into a chunk of its own, for the places of its records (plan 72 for programs, fifth's
# dev/k3-work/fifth/static/PAGE-72-PROG.md; fable_pc, 2 January 2027: the program is read as ONE text on both sides, by one method).
#
# `Splice\arena_root_text_count_refusal_base_to_int\chunked` reserves a chunk in the arena by the text's length (as the kernel's chain is reserved), gives its start as
# `base`, continues the root with the text and gives the chunk's unused pages back. A record larger than a chunk of the arena takes a chunk of its own, as the kernel's
# large objects do. The places of the text's records are the same for the start and the tool where the arena's history before the call is the same.
import io, os, sys

tree = sys.argv[1]
path = os.path.join(tree, "lmx-dev", "kernel-3", "kernel", "splice.lm2")
raw = io.open(path, encoding="utf-8", newline="").read()
nl = "\r\n" if "\r\n" in raw else "\n"
text = raw.replace("\r\n", "\n")

anchor = "        # THE KERNEL'S ITEMS, READ INTO THE SEALED CHAIN, one way"
method = (
    "        # A PROGRAM'S TEXT, READ INTO A CHUNK OF ITS OWN, one way for the start of a product and for the tool that translates it (work_plan.md, item 72.1, for programs):\n"
    "        # the chunk is reserved by the text's length, its start is the base of the program's places; the root is continued with the text, and what the chunk does not\n"
    "        # use is given back. A record larger than a chunk of the arena takes a chunk of its own. The answer of `continued`: 0; 1 memory; 2 the Reader refuses the text\n"
    "        arena_root_text_count_refusal_base_to_int:\n"
    "            arena :@KernelArena\n"
    "            root :@KernelLmx\n"
    "            const: text :@char\n"
    "            count :size_t\n"
    "            refusal :@@P0Document\n"
    "            base :@@byte\n"
    "            settled :@size_t\n"
    "            return: int\n"
    "            chunked:\n"
    "                base@ := 0\n"
    "                if: arena = 0 || Arena\\arena_bytes_to_int\\reserve(arena 8U * count + Arena\\chunks\\system) != 0\n"
    "                    return: 1\n"
    "                base@ := arena\\last\\bytes\n"
    "                status :int Builder\\arena_root_bytes_count_refusal\\continued(arena root text count refusal settled)\n"
    "                Arena\\arena\\trim(arena)\n"
    "                return: status\n"
    "        ---\n")
assert text.count(anchor) == 1, text.count(anchor)
assert "arena_root_text_count_refusal_base_to_int" not in text
text = text.replace(anchor, method + anchor)
io.open(path, "w", encoding="utf-8", newline="").write(text.replace("\n", nl))
print("applied chunked: a program's text read into a chunk of its own")
