# doors (Walk methods the Interpreter calls) of the new tool that the old one lacks, and what is left when only those are shut. newdoors.py OLD_C NEW_C
import re, sys
def load(p):
    s = open(p, errors="replace").read()
    d = {m[1]: m[2] for m in re.finditer(r"^static [^\n;]*?\b(l_\w+)\([^;\n]*\)\n\{\n(.*?)^\}\n", s, re.M | re.S)}
    short = lambda n: re.sub(r"_[0-9a-f]{16}$", "", n)[2:]
    uses = {short(n): {short(x) for x in re.findall(r"\bl_\w+", b) if x in d} for n, b in d.items()}
    return uses
a, b = load(sys.argv[1]), load(sys.argv[2])
def doors(u): return {y for n, ys in u.items() if n.startswith("Interpreter_") for y in ys if y.startswith("Walk_")}
def reach(u, shut):
    q = [n for n in u if n.startswith("Interpreter_")]; seen = set(q)
    while q:
        n = q.pop()
        for y in u[n]:
            if y not in seen and not (n.startswith("Interpreter_") and y in shut): seen.add(y); q.append(y)
    return seen
old, new = doors(a), doors(b)
fresh = new - old
for k, u, s in (("old tool, all doors", a, set()), ("new tool, all doors", b, set()), ("new tool, new doors shut", b, fresh)):
    r = reach(u, s); print("%s: %d methods, walk %d" % (k, len(r), sum(x.startswith("Walk_") for x in r)))
print("doors %d -> %d, new %d:" % (len(old), len(new), len(fresh)))
for d in sorted(fresh): print("  " + d[:80])
