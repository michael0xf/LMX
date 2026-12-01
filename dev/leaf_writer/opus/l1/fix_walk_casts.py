"""opus, 2026-11-30: cast the field arguments of the calls to haiku's new walker helpers (lw12d stopped at L2:
"assignment value has unknown type", atom=value, lmx_walk_values.lm2:636 -- a field of a C struct passed to a
function of the same unit is not typed; the kernel casts such arguments).

    python -I fix_walk_casts.py FILE
"""
import io
import sys

p = sys.argv[1]
s = io.open(p, encoding="utf-8", newline="").read()
pairs = [
    ("lmx_walk_is_leaf(arena, value\\ref)", "lmx_walk_is_leaf(arena, (cast: (@) value\\ref))"),
    ("lmx_walk_leaf_description(value\\ref)", "lmx_walk_leaf_description((cast: (@) value\\ref))"),
    ("lmx_walk_is_leaf(arena, item\\ref)", "lmx_walk_is_leaf(arena, (cast: (@) item\\ref))"),
    ("lmx_walk_is_leaf(arena, slot[0])", "lmx_walk_is_leaf(arena, (cast: (@) slot[0]))"),
    ("lmx_walk_is_leaf(arena, place\\address)", "lmx_walk_is_leaf(arena, (cast: (@) place\\address))"),
    ("lmx_walk_leaf_store(arena, place\\address, value)", "lmx_walk_leaf_store(arena, (cast: (@) place\\address), value)"),
]
for old, new in pairs:
    n = s.count(old)
    if n == 0:
        raise SystemExit("not found: %s" % old)
    s = s.replace(old, new)
    print("%d x %s" % (n, old))
io.open(p, "w", encoding="utf-8", newline="").write(s)
