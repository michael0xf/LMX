# speed, 28 December, over 229 (96304a03b): `is the asker of the kernel's text` walks the kernel's cells of the root and was asked at every resolution of a name,
# though one rare condition reads it: it is asked there, after the cheap questions. And kernel_cell of the root's-order edge is asked only where its answer is
# read (both readers of `below` want `inside = 0`). The same answers. apply.py KERNEL_FOLDER
import sys
d = sys.argv[1] + "/"
def edit(name, a, b):
    p = d + name; s = open(p, encoding="utf-8", newline="").read(); nl = "\r\n" if "\r\n" in s else "\n"; s = s.replace("\r\n", "\n")
    assert s.count(a) == 1, (name, a[:80], s.count(a))
    open(p, "w", encoding="utf-8", newline="").write(s.replace(a, b).replace("\n", nl))
edit("builder.lm2", "                system :int Builder\\arena_asker_to_int\\systems(arena level position)\n", "")
edit("builder.lm2", "here\\parent = 0 && arena\\system_end != 0U && system = 0 && matches != 0U",
     "here\\parent = 0 && arena\\system_end != 0U && matches != 0U && Builder\\arena_asker_to_int\\systems(arena level position) = 0")
edit("walk.lm2", "if: below != 0 && Walk\\state_node_root_to_int\\kernel_cell(state found) != 0 && Walk\\state_node_root_to_int\\kernel_cell(state owner) = 0",
     "if: below != 0 && inside = 0 && found != owner && Walk\\state_node_root_to_int\\kernel_cell(state found) != 0 && Walk\\state_node_root_to_int\\kernel_cell(state owner) = 0")
print("ok")
