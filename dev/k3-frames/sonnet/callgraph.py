"""The static call graph of the kernel-3 sources at one revision, and its cyclic components (strongly connected components of two or more methods, or one that calls itself).

    python callgraph.py REVISION OUT.json

REVISION is any commit-ish known to the repository of C:/Nyasha_Planet/LMX (worktrees share its object database); the script reads `lmx-dev/kernel-3/kernel/*.lm2` of that revision with
`git show`, so it needs no checkout and changes nothing. It prints `<rev>: <methods> methods, <edges> edges, <components> cyclic components` and writes the components, each a list of
`Module\\group\\method`, to OUT.json. To show that a change adds no cycle, run it on the base and on the changed revision and compare the two JSON files as sets of sets: the counts must be
equal and so must the components. A method is found by its place in the layout (Module: at column 0, group at 4 spaces, method at 8) and a call by its full path `Module\\group\\method(`, so a call
written in another form (a bare local name, a path through a variable) is not an edge: the graph is a lower bound of the real one, equal on both sides of a comparison.
"""
import sys, re, subprocess, collections
rev = sys.argv[1]
def git(*a):
    return subprocess.run(["git", "-C", "C:/Nyasha_Planet/LMX"] + list(a), capture_output=True, text=True, encoding="utf-8", errors="replace").stdout
files = [f for f in git("ls-tree", "-r", "--name-only", rev, "lmx-dev/kernel-3/kernel").split("\n") if f.endswith(".lm2")]
defs = {}   # (module, group, method) -> body text
call_re = re.compile(r"\b([A-Z][A-Za-z0-9_]*)\\([a-z][a-z0-9_]*)\\([a-z][a-z0-9_]*)\(")
for f in files:
    text = git("show", "%s:%s" % (rev, f))
    mod = grp = meth = None; buf = []
    for line in text.split("\n"):
        if re.match(r"^[A-Z][A-Za-z0-9_]*:\s*$", line):
            if meth: defs[(mod, grp, meth)] = "\n".join(buf)
            mod = line.strip()[:-1]; grp = meth = None; buf = []; continue
        g = re.match(r"^    ([a-z][a-z0-9_]*):\s*$", line)
        if g and mod:
            if meth: defs[(mod, grp, meth)] = "\n".join(buf)
            grp = g.group(1); meth = None; buf = []; continue
        m = re.match(r"^        ([a-z][a-z0-9_]*):\s*$", line)
        if m and mod and grp:
            if meth: defs[(mod, grp, meth)] = "\n".join(buf)
            meth = m.group(1); buf = []; continue
        if meth is not None:
            if line.lstrip().startswith("#"): continue
            buf.append(line)
    if meth: defs[(mod, grp, meth)] = "\n".join(buf)
graph = collections.defaultdict(set)
for k, body in defs.items():
    for m in call_re.finditer(body):
        t = (m.group(1), m.group(2), m.group(3))
        if t in defs: graph[k].add(t)
# Tarjan SCC (iterative)
index = {}; low = {}; onstack = set(); stack = []; sccs = []; counter = [0]
def strong(v):
    work = [(v, iter(graph[v]))]
    index[v] = low[v] = counter[0]; counter[0] += 1; stack.append(v); onstack.add(v)
    while work:
        node, it = work[-1]
        advanced = False
        for w in it:
            if w not in index:
                index[w] = low[w] = counter[0]; counter[0] += 1; stack.append(w); onstack.add(w)
                work.append((w, iter(graph[w]))); advanced = True; break
            elif w in onstack:
                low[node] = min(low[node], index[w])
        if advanced: continue
        work.pop()
        if work: low[work[-1][0]] = min(low[work[-1][0]], low[node])
        if low[node] == index[node]:
            comp = []
            while True:
                w = stack.pop(); onstack.discard(w); comp.append(w)
                if w == node: break
            if len(comp) > 1 or node in graph[node]: sccs.append(sorted(comp))
for v in list(defs):
    if v not in index: strong(v)
print("%s: %d methods, %d edges, %d cyclic components" % (rev, len(defs), sum(len(v) for v in graph.values()), len(sccs)))
import json
json.dump([["\\".join(x) for x in c] for c in sccs], open(sys.argv[2], "w"), indent=0)
