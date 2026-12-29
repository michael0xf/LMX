# apply_selfown.py TREE (over apply_t1form.py and apply_step1.py): 72.1, the graph in its own arena for a build FROM COMPONENTS too. T1 gives the program of an
# application an arena behind the tool's; a self-build still read the product's graph into the tool's own arena, where the tool's spellings already stand, so the
# places in it could not be those of the start. It is read into a fresh arena with tables of its own.
import io, os, sys

tree = sys.argv[1]
path = os.path.join(tree, "lmx-dev", "kernel-3", "kernel", "tool.lm2")
raw = io.open(path, encoding="utf-8", newline="").read()
nl = "\r\n" if "\r\n" in raw else "\n"
text = raw.replace("\r\n", "\n")
old = "                # before the sources are read: the reader counts their constants\n"
assert text.count(old) == 1, text.count(old)
text = text.replace(old, """                # a build from components reads the product's graph into an arena of its own: nothing of the tool stands in it, so its places are those of the start
                if: result = 0 && components != 0
                    home := Message\\canonical_chunk_size\\open(Types\\arena_to_ref_KernelArena\\canonical(arena) arena\\chunk_size)
                    if: home = 0
                        result := 3
""" + old)
io.open(path, "w", encoding="utf-8", newline="").write(text.replace("\n", nl))
print("applied selfown: a build from components reads the product's graph into a fresh arena")
