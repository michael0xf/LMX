# speed, 28 December (opus): a root that declares an Array and then calls a method translated for minutes. The question of the ROOT'S ORDER (root_order_to_int
# first: must this declaration run before that statement?) closed the table of needed places over the whole kernel, which lies under the root too. For that
# question alone, in a table of its own, what lies in the kernel's cells makes no edge (a method of the kernel reads no place of the program's root); every
# other question keeps the table it had (the edges decide more than the order: the start mode of block_address turned). apply.py KERNEL_FOLDER
import sys
d = sys.argv[1] + "/"
def edit(name, a, b):
    p = d + name; s = open(p, encoding="utf-8", newline="").read(); nl = "\r\n" if "\r\n" in s else "\n"; s = s.replace("\r\n", "\n")
    assert s.count(a) == 1, (name, a[:80], s.count(a))
    open(p, "w", encoding="utf-8", newline="").write(s.replace(a, b).replace("\n", nl))
edit("layout.lm2", """            queue :@size_t, seen :@char
""", """            queue :@size_t, seen :@char
            # 1 in the table made for the root's order alone: it has no edge into the kernel
            rooted :int
""")
edit("layout.lm2", "            need_count :size_t, need_room :size_t\n", """            need_count :size_t, need_room :size_t
            # 1 while the root's order asks what a statement needs
            need_rooted :int
""")
edit("walk.lm2", """                    if: (cast: (@byte) entry\\owner) = (cast: (@byte) owner)
                        table := entry
""", """                    if: (cast: (@byte) entry\\owner) = (cast: (@byte) owner) && entry\\rooted = state\\need_rooted
                        table := entry
""")
edit("walk.lm2", "                    table\\owner := owner\n", "                    table\\owner := owner\n                    table\\rooted := state\\need_rooted\n")
edit("walk.lm2", "                    if: (cast: (@byte) entry\\owner) != (cast: (@byte) owner) || entry\\overflow != 0\n",
     "                    if: (cast: (@byte) entry\\owner) != (cast: (@byte) owner) || entry\\overflow != 0 || entry\\rooted != 0\n")
edit("walk.lm2", """                                    if: above != 0
                                        below := 1
                                    # a method that stands in the owner itself""", """                                    if: above != 0
                                        below := 1
                                    # the kernel stands under the root too: in the table of the root's order what lies there makes no edge
                                    if: below != 0 && table\\rooted != 0 && Walk\\state_node_root_to_int\\kernel_cell(state found) != 0 && Walk\\state_node_root_to_int\\kernel_cell(state owner) = 0
                                        below := 0
                                    # a method that stands in the owner itself""")
edit("walk.lm2", "                    if: Walk\\state_owner_to_int\\needed(state body held place) = 0\n                        continue\n",
     "                    kept_rooted :int state\\need_rooted\n                    state\\need_rooted := 1\n                    due :int Walk\\state_owner_to_int\\needed(state body held place)\n                    state\\need_rooted := kept_rooted\n                    if: due = 0\n                        continue\n")
print("ok")
