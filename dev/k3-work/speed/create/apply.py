# speed, 29 December, over the 234 stack (/tmp/k3-tree-opus-bm234): the making of a Structure asks once what is the same every time. The header of a Structure
# is written straight (its TYPE's size and alignment are checked at the top of create already), and the TYPE `characters` is asked once. apply.py TREE
import sys
p = sys.argv[1] + "/lmx-dev/kernel-3/kernel/records.lm2"
s = open(p, encoding="utf-8", newline="").read(); nl = "\r\n" if "\r\n" in s else "\n"; s = s.replace("\r\n", "\n")
def edit(a, b):
    global s
    assert s.count(a) == 1, (a[:90], s.count(a)); s = s.replace(a, b)
edit("""                if: fields\\family = Types\\arena_to_ref_lmx\\characters(arena)
                    # []Model stores pointers, as in reserve and transfer.
""", """                characters_type :@KernelLmx Types\\arena_to_ref_lmx\\characters(arena)
                if: fields\\family = characters_type
                    # []Model stores pointers, as in reserve and transfer.
""")
edit("""                result :@KernelLmx (cast: (@KernelLmx) arena_description_source\\write(arena description 0))
                if: result = 0
                    return: 0
                if: count != 0U
                    # the storage of an Array is entered as its own""", """                result :@KernelLmx 0
                # the header of a Structure: its TYPE was checked above (size and alignment of KernelLmx), its prefix is one pointer
                if: arena\\ready != 0 && fields\\family != characters_type && sys.alignof(KernelLmx) <= sys.alignof(@)
                    header :@byte Arena\\arena_count_alignment\\allocate(arena, sizeof(@) + sizeof(KernelLmx), sys.alignof(@))
                    if: header = 0
                        return: 0
                    Memory\\destination_value_count\\fill(header 0 sizeof(@) + sizeof(KernelLmx))
                    prefix :@@ (cast: (@@) header)
                    prefix@ := description
                    result := (cast: (@KernelLmx) (header + sizeof(@)))
                else:
                    result := (cast: (@KernelLmx) arena_description_source\\write(arena description 0))
                    if: result = 0
                        return: 0
                if: count != 0U
                    # the storage of an Array is entered as its own""")
open(p, "w", encoding="utf-8", newline="").write(s.replace("\n", nl))
print("ok")
