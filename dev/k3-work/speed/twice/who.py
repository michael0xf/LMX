# the doors into the methods one output has and the other lacks. who.py OLD_C NEW_C
import re, sys
def defs(p):
    s = open(p, errors="replace").read(); d = {}
    for m in re.finditer(r"^(?:static )?[A-Za-z_][\w \*]*?\b(l_\w+)\([^;\n]*\)\n\{\n(.*?)^\}\n", s, re.M | re.S):
        d[re.sub(r"_[0-9a-f]{16}$", "", m[1])] = m[2]
    return s, d
_, a = defs(sys.argv[1]); s, b = defs(sys.argv[2])
new = set(b) - set(a)
call = re.compile(r"\b(l_\w+?)(?:_[0-9a-f]{16})?\b(?=[^\w]|$)")
uses = {n: {re.sub(r"_[0-9a-f]{16}$", "", x) for x in re.findall(r"\bl_\w+", body)} & set(b) for n, body in b.items()}
doors = [(n, sorted(u & new)) for n, u in uses.items() if n not in new and u & new]
print("new definitions", len(new), "doors", len(doors))
for n, u in sorted(doors, key=lambda t: -len(t[1]))[:10]: print("  %s -> %d: %s" % (n[:70], len(u), ", ".join(x[2:60] for x in u[:4])))
called = set().union(*uses.values())
roots = [n for n in new if n not in called]
print("new ones nobody calls by name (taken by address or tables):", len(roots), [r[2:60] for r in sorted(roots)[:8]])
