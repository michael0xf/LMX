# speed, 28 December (opus): a root that declares an Array and then calls a method translated for minutes. The owner there is the program's root, and the
# kernel lies under it: the table of needed places made edges into the kernel and closed over all of it. A method of the kernel never reads a place of the
# program's root, so what lies in the kernel's cells makes no edge for an owner that is not the kernel's own. apply.py KERNEL_FOLDER
import sys
d = sys.argv[1] + "/"
def edit(name, a, b):
    p = d + name; s = open(p, encoding="utf-8", newline="").read(); nl = "\r\n" if "\r\n" in s else "\n"; s = s.replace("\r\n", "\n")
    assert s.count(a) == 1, (name, a[:80], s.count(a))
    open(p, "w", encoding="utf-8", newline="").write(s.replace(a, b).replace("\n", nl))
edit("walk.lm2", """                                    if: above != 0
                                        below := 1
                                    # a method that stands in the owner itself""", """                                    if: above != 0
                                        below := 1
                                    # the kernel stands under the root too: a method of it reads no place of the program's root (kernel_end)
                                    if: below != 0 && Walk\\state_node_root_to_int\\kernel_cell(state found) != 0 && Walk\\state_node_root_to_int\\kernel_cell(state owner) = 0
                                        below := 0
                                    # a method that stands in the owner itself""")
print("ok")
