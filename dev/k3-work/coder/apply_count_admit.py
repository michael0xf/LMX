# apply_count_admit.py TREE: counting only, never into the kernel. At every admission of a Structure that is not the Model itself, and at every view bound at a declaration, the
# translator prints one line `DBG-ADMIT <model> <- <offered> lacks <0|1>` or `DBG-VIEW <model> <- <candidate>` (WALK-NOTES 117: the count of who takes a Structure of another layout, before slice 1a)
import io, os, sys

tree = sys.argv[1]
path = os.path.join(tree, "lmx-dev", "kernel-3", "kernel", "walk.lm2")
s = io.open(path, "r", encoding="utf-8", newline="").read()
assert "\r" not in s


def swap(old, new, where):
    global s
    assert s.count(old) == 1, (where, s.count(old))
    s = s.replace(old, new)


swap(r'''                if: offered != model && (offered = 0 || Walk\state_layout_to_int\lacks(state model offered) != 0)
                    return: 0
''', r'''                if: offered != 0 && offered != model
                    counted_model :@KernelLmx Names\arena_address\lookup(arena (cast: (@) model))
                    counted_offered :@KernelLmx Names\arena_address\lookup(arena (cast: (@) offered))
                    c.printf("DBG-ADMIT %.*s <- %.*s lacks %d\n" (cast: (int) (counted_model != 0 ? length(counted_model) : 1U)) (counted_model != 0 ? (cast: (@char) counted_model\storage) : "?") (cast: (int) (counted_offered != 0 ? length(counted_offered) : 1U)) (counted_offered != 0 ? (cast: (@char) counted_offered\storage) : "?") (cast: (int) (Walk\state_layout_to_int\lacks(state model offered) != 0)))
                    c.fflush(c.stdout)
                if: offered != model && (offered = 0 || Walk\state_layout_to_int\lacks(state model offered) != 0)
                    return: 0
''', "admits")
swap(r'''                if: Walk\state_layout_to_int\lacks(state model offered) != 0
                    state\views_seen := 1
                    return: shown\type
''', r'''                if: Walk\state_layout_to_int\lacks(state model offered) != 0
                    c.printf("DBG-VIEW %zu <- %zu fields\n" length(model) length(offered))
                    c.fflush(c.stdout)
                    state\views_seen := 1
                    return: shown\type
''', "view")
io.open(path, "w", encoding="utf-8", newline="").write(s)
print("ok counting prints")
