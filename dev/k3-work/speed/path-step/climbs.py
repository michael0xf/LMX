# every climb chain of the C: the function it stands in, how many ups, the cell numbers read, what the chain is used for. climbs.py lmx.c
import sys, re, collections
s = open(sys.argv[1], encoding="utf-8", errors="replace").read()
fn = None; rows = []
for line in s.split("\n"):
    m = re.match(r"^static [^;=]*?\bl_([A-Za-z0-9_]+?)_[0-9a-f]{16}\(.*\)$", line)
    if m: fn = m.group(1); continue
    if line.startswith("static ") or line.startswith("/*"): continue
    t = re.sub(r'"(\\.|[^"\\])*"', '""', line)
    for m in re.finditer(r"owner_above_to_ref_up_[0-9a-f]+\((?!l_Records_owner_above)", t):
        start = m.start(); ups = len(re.findall(r"owner_above_to_ref_up_", t[max(0, t.rfind("l_Records_owner_index", 0, start) if False else 0):]))
        pre = t[:start]; k = len(re.findall(r"owner_above_to_ref_up_[0-9a-f]+\(", pre.rsplit(" ", 1)[-1])) + 1
        idx = re.findall(r", (\d+)U\)", t[start:start + 600])[:3]
        head = re.search(r"(l_[A-Za-z0-9_]+?)_[0-9a-f]{16}\(\(\(KernelLmx \*\)l_Records_owner_index", t)
        use = head.group(1)[2:] if head else t.strip()[:60]
        rows.append((fn, k, ",".join(idx), use))
print("chains", len(rows))
print("by use:", collections.Counter(r[3] for r in rows).most_common(20))
print("by ups:", sorted(collections.Counter(r[1] for r in rows).items()))
print("by function (top 25):", collections.Counter(r[0] for r in rows).most_common(25))
for r in rows[:6]: print(r)

kinds = collections.Counter(); ex = collections.defaultdict(list); fn = None
def outer_commas(x):
    d = 0; n = 0
    for ch in x:
        if ch == "(": d += 1
        elif ch == ")": d -= 1
        elif ch == "," and d == 0: n += 1
    return n
def consumer(t, at):
    depth = 0; i = at - 1
    while i >= 0:
        ch = t[i]
        if ch == ")": depth += 1
        elif ch == "(":
            if depth: depth -= 1
            else:
                m = re.search(r"([A-Za-z_][A-Za-z0-9_]*)$", t[:i])
                if m and not m.group(1).startswith(("l_Records_owner", "sizeof", "if", "while", "return")): return m.group(1), t[i + 1:at]
        i -= 1
    return None, ""
for line in s.split("\n"):
    m = re.match(r"^static [^;=]*?\bl_([A-Za-z0-9_]+?)_[0-9a-f]{16}\(.*\)$", line)
    if m: fn = m.group(1); continue
    if line.startswith("static ") or line.startswith("/*"): continue
    t = re.sub(r'"(\\.|[^"\\])*"', '""', line)
    for m in re.finditer(r"l_Records_owner_above_to_ref_up_[0-9a-f]+\((?!l_Records_owner_above)", t):
        name, between = consumer(t, m.start())
        head = t[:m.start()]
        deref = re.search(r"\(\*\(\(\(\([A-Za-z_ ]+\*", head[-200:]) is not None
        first = outer_commas(between) == 0
        if name and first: k = "the graph of a callee, the first actual of its call"
        elif name: k = "an actual of a call that is not the first"
        elif deref: k = "a value of an outer place read or written"
        else: k = "a pointer taken into a local or compared"
        kinds[k] += 1
        if len(ex[k]) < 3: ex[k].append("%s -> %s" % (fn, (name or head.strip()[:50])[:70]))
print(sum(kinds.values()))
for k, v in kinds.most_common(): print(v, k, ex[k])
