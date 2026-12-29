# speed, 29 December, for Astra's finding (lmx-dev/review/astra/sljit/ordering.md): C does not order the two sides of a comparison, and both calls of two comparisons
# have effects. The left is taken into a local first, then the right: the order as written. apply.py TREE
import sys
d = sys.argv[1] + "/lmx-dev/kernel-3/kernel/"
def edit(name, a, b):
    p = d + name; s = open(p, encoding="utf-8", newline="").read(); nl = "\r\n" if "\r\n" in s else "\n"; s = s.replace("\r\n", "\n")
    assert s.count(a) == 1, (name, a[:90], s.count(a)); open(p, "w", encoding="utf-8", newline="").write(s.replace(a, b).replace("\n", nl))
edit("walk.lm2", """                if: Walk\\state_many_slot_to_size_t\\shaped(state cell) != Walk\\state_many_slot_to_size_t\\shaped(state cell + 1U)
""", """                # the left shape, then the right one: each sets `state\\wanted`, and C does not order the two sides of `!=`
                left_shape :size_t Walk\\state_many_slot_to_size_t\\shaped(state cell)
                right_shape :size_t Walk\\state_many_slot_to_size_t\\shaped(state cell + 1U)
                if: left_shape != right_shape
""")
edit("unit.lm2", """                return: Unit\\left_right_to_int\\written(Unit\\state_holder_to_ref_lmx\\printed(state left\\parent) Unit\\state_holder_to_ref_lmx\\printed(state right\\parent))
""", """                # the left text, then the right one: each is allocated in the arena, and C does not order the two arguments of a call
                left_text :@KernelLmx Unit\\state_holder_to_ref_lmx\\printed(state left\\parent)
                right_text :@KernelLmx Unit\\state_holder_to_ref_lmx\\printed(state right\\parent)
                return: Unit\\left_right_to_int\\written(left_text right_text)
""")
print("ok")
