# the methods of the walk that the interpreter's calls drag into a product: closure over the calls of the tool's own C. closure.py TOOL_C
import re, sys, collections
s = open(sys.argv[1], errors="replace").read()
defs = {}
for m in re.finditer(r"^static [^\n;]*?\b(l_\w+)\([^;\n]*\)\n\{\n(.*?)^\}\n", s, re.M | re.S):
    defs[m[1]] = m[2]
short = lambda n: re.sub(r"_[0-9a-f]{16}$", "", n)[2:]
uses = {n: {x for x in re.findall(r"\bl_\w+", b) if x in defs} for n, b in defs.items()}
def closure(start, seen):
    q = [x for x in start if x not in seen]; seen.update(q)
    while q:
        for y in uses[q.pop()]:
            if y not in seen: seen.add(y); q.append(y)
    return seen
interp = [n for n in defs if short(n).startswith("Interpreter_")]
walk = lambda n: short(n).startswith("Walk_")
doors = collections.defaultdict(set)
for n in interp:
    for y in uses[n]:
        if walk(y): doors[y].add(short(n))
# what stands without any door: the interpreter and all it calls that is not the walk
base = set(); q = list(interp); base.update(q)
while q:
    for y in uses[q.pop()]:
        if y not in base and not walk(y): base.add(y); q.append(y)
full = closure([d for d in doors], set(base))
print("interpreter methods %d, without doors %d methods, with all doors %d (walk among them %d)" % (len(interp), len(base), len(full), sum(map(walk, full))))
rows = []
for d in doors:
    alone = closure([d], set(base)); others = closure([x for x in doors if x != d], set(base))
    rows.append((len(alone) - len(base), len(full) - len(others), short(d)))
print("door: methods it drags alone / methods only it drags")
for a, o, d in sorted(rows, reverse=True): print("  %4d %4d  %s" % (a, o, d[:80]))
