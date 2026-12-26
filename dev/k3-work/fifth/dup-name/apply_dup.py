# apply_dup.py KERNEL_FOLDER: a path that names a field and a method of one name is refused (LMX_semantics :2275: all fields of one name are counted,
# none is chosen): the translator counted only the methods and blocks, chose the method and put its address into an int. Over 80b4601155 or later.
import io, sys
K = sys.argv[1]
p = K + "/walk.lm2"
raw = io.open(p, encoding="utf-8", newline="").read()
nl = "\r\n" if "\r\n" in raw else "\n"
s = raw.replace("\r\n", "\n")
old = """                        if: Walk\\state_holder_name_to_size_t\\occurrence(state out\\container name (cast: (size_t) -1) 0 1 0 0) > 1U
"""
new = """                        # the fields of one name are all counted: the methods and blocks, and the places of values
                        if: Walk\\state_holder_name_to_size_t\\occurrence(state out\\container name (cast: (size_t) -1) 0 1 0 0) + Walk\\state_holder_name_to_size_t\\occurrence(state out\\container name (cast: (size_t) -1) 0 2 0 0) > 1U
"""
assert s.count(old) == 1, s.count(old)
s = s.replace(old, new)
io.open(p, "w", encoding="utf-8", newline="").write(s.replace("\n", nl))
print("ok walk: a field and a method of one name")
