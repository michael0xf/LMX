# apply_joined.py TREE (over a tree holding apply_cachefix, e.g. refs/opus/232r): a donor's string is noted only where the arena has its text NOWHERE down its chain.
# `noted` looks in the arena's own table alone, so a word that stands in a table behind was added again from the donor and hid the arena's own string (post_named).
# With the note that S1's Emit makes for an appended text no program row needs this; the case is white-box (names_join_behind).
import io, os, shutil, sys

tree = sys.argv[1]
name = os.path.join(tree, "lmx-dev", "kernel-3", "kernel", "names.lm2")
raw = io.open(name, encoding="utf-8", newline="").read()
nl = "\r\n" if "\r\n" in raw else "\n"
text = raw.replace("\r\n", "\n")
old = """                        if: cell@ != 0 && Names\\arena_spelled_to_int\\noted(arena (cast: (@KernelLmx) cell@)) != 0
                            return: 1
"""
new = """                        if: cell@ != 0
                            said :@KernelLmx (cast: (@KernelLmx) cell@)
                            if: Names\\arena_bytes_count\\find(arena (cast: (@char) said\\storage) length(said)) = 0 && Names\\arena_spelled_to_int\\noted(arena said) != 0
                                return: 1
"""
assert text.count(old) == 1, text.count(old)
io.open(name, "w", encoding="utf-8", newline="").write(text.replace(old, new).replace("\n", nl))
here = os.path.dirname(os.path.abspath(__file__))
shutil.copy(os.path.join(here, "tests", "names_join_behind.lm2"), os.path.join(tree, "lmx-dev", "kernel-3", "tests", "names_join_behind.lm2"))
table = os.path.join(tree, "tools", "lmx_dev", "acceptance_cases.tsv")
if os.path.exists(table):
    rows = io.open(table, encoding="utf-8", newline="").read()
    if "\nnames_join_behind\t" not in "\n" + rows:
        end = "\r\n" if "\r\n" in rows else "\n"
        row = "names_join_behind\tnames_join_behind.lm2\tNamesJoinBehind\\run\t0\ta donor joined into an arena whose word stands in a table behind keeps the arena's own string"
        io.open(table, "a", encoding="utf-8", newline="").write(("" if rows.endswith("\n") else end) + row + end)
print("applied joined: a donor's string is noted only where the arena has its text nowhere")
