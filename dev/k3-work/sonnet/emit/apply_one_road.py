# apply_one_road.py TREE: plan 78, first slice: ONE road for every text appended to a graph (opus, 2 January 2027: «the direct road after a collection is to go»).
# Base: hn234 + dev/k3-work/fifth/static/apply_libname.py; it applies unchanged over in234, the final tree of 234.
#
# Before: a text appended after a collection was read and built straight in the owner's arena (`direct`), because the owner's list of waiting cells is gone then and
# only the whole pass of the Builder walks the old cells. Now every text is built in the builder's arena and made in the owner's by the Emit; where the list is gone,
# the pass of the Builder goes after that over the cells that stood before the text, and over nothing else: `arena_root_from` takes `last`, the number of the root's
# cells it goes over, and where that is short of the root's length the root itself is neither settled nor marked (the road with the list does neither).
import io, os, sys

tree = sys.argv[1]
kernel = os.path.join(tree, "lmx-dev", "kernel-3", "kernel")


def edit(name, steps):
    path = os.path.join(kernel, name)
    raw = io.open(path, encoding="utf-8", newline="").read()
    nl = "\r\n" if "\r\n" in raw else "\n"
    text = raw.replace("\r\n", "\n")
    for what, old, new in steps:
        assert text.count(old) == 1, (name, what, text.count(old))
        text = text.replace(old, new)
    io.open(path, "w", encoding="utf-8", newline="").write(text.replace("\n", nl))


path = os.path.join(kernel, "builder.lm2")
whole = io.open(path, encoding="utf-8", newline="").read().replace("\r\n", "\n")
a = whole.index("            direct:\n                refusal@ := 0\n")
b = whole.index("            apart:\n                refusal@ := 0\n", a)
direct = whole[a:b]
c = whole.index("            continued:\n                # after a collection the owner's list of waiting cells is gone", b)
d = whole.index("        ---\n", c)
wrapper = whole[c:d]

edit("builder.lm2", [
    ("the direct road", direct, ""),
    ("the choice of the road", wrapper, ""),
    ("the one road's name", "            apart:\n                refusal@ := 0\n", "            continued:\n                refusal@ := 0\n"),
    ("what the entry says",
     "The Reader reads the text into the\n            # same arena, so a spelling is the one the root's cells have; its cells move under root and the pass of the Builder goes over them, and over the cells\n"
     "            # root held before it takes the one step a new name can change (arena_root_from).",
     "The Reader reads the text into the\n            # builder's own arena, with the owner's names behind it, so a spelling the owner has is the owner's; the pass of the Builder goes over the text there, the Emit makes the\n"
     "            # new cells in the owner's arena, and the cells root held before take the one step a new name can change (arena_root_from)."),
    ("where it fails", "Where the Builder fails, which is where memory is short, root has its own cells again\n",
     "Where the Builder or the Emit fails, which is where memory is short, root is as it was\n"),
    ("the pass's number of root cells",
     "            from :size_t\n            settled_out :@size_t\n            return: int\n            # the same over a root whose cells before `from`",
     "            from :size_t\n            last :size_t\n            settled_out :@size_t\n            return: int\n"
     "            # `last`: the root's cells the pass goes over, its length as a rule. Short of it (the old cells alone, after a collection) the root itself is neither settled nor marked.\n"
     "            # the same over a root whose cells before `from`"),
    ("the whole graph", "return: Builder\\arena_root_from\\graph(arena root 0U @settled)", "return: Builder\\arena_root_from\\graph(arena root 0U length(root) @settled)"),
    ("the walk down",
     "                    if: step\\next < length(at)\n                        declaring :int step\\declaring\n",
     "                    size_t: top := length(at)\n                    if: count = 1U && last < top\n                        top := last\n"
     "                    if: step\\next < top\n                        declaring :int step\\declaring\n"),
    ("the level just left: is it gone over whole", "                    count := count - 1U\n",
     "                    count := count - 1U\n                    entire :int (cast: (int) (count != 0U || top = length(at)))\n"),
    ("its settle", "                    if: step\\declaring != 2 && step\\declares != 0\n",
     "                    if: entire != 0 && step\\declaring != 2 && step\\declares != 0\n"),
    ("its cells", "                    while: failed = 0 && declared_at < length(at)\n", "                    while: failed = 0 && declared_at < top\n"),
    ("the marks of the level",
     "                    if: failed = 0 && arena\\emits = 0\n                        failed := ModifierMarks\\arena_block_to_int\\laid(arena at)\n                Memory\\address\\free(steps)",
     "                    if: failed = 0 && entire != 0 && arena\\emits = 0\n                        failed := ModifierMarks\\arena_block_to_int\\laid(arena at)\n                Memory\\address\\free(steps)"),
    ("the builder's own pass",
     "if: Builder\\arena_root_from\\graph(builder shadow old settled_out) = 0", "if: Builder\\arena_root_from\\graph(builder shadow old length(shadow) settled_out) = 0"),
    ("the owner's waiting cells",
     "                # the owner's cells that waited for a name that this text brings\n                settled :size_t 0U\n"
     "                if: arena\\owing_held = 0 && Builder\\arena_root_from\\owing(arena root old @settled) != 0\n                    return: 1\n",
     "                # the owner's cells that waited for a name that this text brings: by the list of waiting cells, or, after a collection, which drops the list, by the pass\n"
     "                # over the cells that stood before the text, which lists those that still wait\n"
     "                settled :size_t 0U\n"
     "                if: arena\\waiting_lost != 0 && old != 0U\n"
     "                    if: Builder\\arena_root_from\\graph(arena root old old @settled) != 0\n                        return: 1\n"
     "                else:\n"
     "                    if: arena\\owing_held = 0 && Builder\\arena_root_from\\owing(arena root old length(root) @settled) != 0\n                        return: 1\n"),
])
edit("splice.lm2", [("the one look after the pieces", "Builder\\arena_root_from\\owing(arena loaded length(loaded) @late)",
                     "Builder\\arena_root_from\\owing(arena loaded length(loaded) length(loaded) @late)")])

# THE CASE OF THIS ROAD (no case of the table appended after a collection; finder, 2 January 2027; the steps are haiku's): builder_continue with what a collection does to
# the list of waiting cells done between the first text and the second. With the pass over the old cells switched off its third comparison fails (haiku's control, run on the same steps).
tests = os.path.join(tree, "lmx-dev", "kernel-3", "tests")
case = io.open(os.path.join(tests, "builder_continue.lm2"), encoding="utf-8", newline="").read()
nl = "\r\n" if "\r\n" in case else "\n"
case = case.replace("\r\n", "\n")
anchor = ("            if: Builder\\arena_root_bytes_count_refusal\\continued(arena two second ")
steps = ("            # what a collection does to the list of waiting cells (kernel/collection.lm2)\n"
         "            Names\\arena_to_int\\forget(arena)\n"
         "            roots :@KernelRootFields (cast: (@KernelRootFields) arena\\root\\storage)\n"
         "            (roots\\type_index)@ := 0\n"
         "            arena\\waiting_cells := 0\n"
         "            if: arena\\waiting_arena != 0\n"
         "                Arena\\arena\\release(arena\\waiting_arena)\n"
         "                arena\\waiting_arena := 0\n"
         "            arena\\waiting_lost := 1\n")
assert case.count(anchor) == 1, ("the case", case.count(anchor))
case = case.replace(anchor, steps + anchor).replace("BuilderContinueCheck", "BuilderContinueCollected")
case = "# builder_continue, each text appended after what a collection does to the list of waiting cells (apply_one_road.py).\n" + case
io.open(os.path.join(tests, "builder_continue_collected.lm2"), "w", encoding="utf-8", newline="").write(case.replace("\n", nl))
table = os.path.join(tree, "tools", "lmx_dev", "acceptance_cases.tsv")
rows = io.open(table, encoding="utf-8", newline="").read()
nl = "\r\n" if "\r\n" in rows else "\n"
assert "builder_continue_collected" not in rows
if not rows.endswith(nl):
    rows += nl
rows += "\t".join(["builder_continue_collected", "builder_continue_collected.lm2", "BuilderContinueCollected\\run", "0",
                   "a root continued after a collection has dropped the list of waiting cells is the graph of the two texts read as one"]) + nl
io.open(table, "w", encoding="utf-8", newline="").write(rows)
print("applied one road: a text appended is built in the builder's arena after a collection too; case builder_continue_collected")
