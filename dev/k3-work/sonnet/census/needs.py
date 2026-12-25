"""What each method's L1 uses that the emitter's plain entry does not write, from the dumped L1 texts, checked against the census."""
import collections, glob, itertools, os, re
INTS = {"size_t", "uint", "char", "uchar", "byte", "ubyte", "short", "ushort", "ulong", "longlong", "ulonglong", "uint64_t", "uint32_t", "int64_t", "int32_t", "uintptr_t", "bool", "schar"}
HELD = {"int", "long", "ptrdiff_t"}
STRING = re.compile(r'"(?:[^"\\]|\\.)*"|\'(?:[^\'\\]|\\.)*\'')
def typed(t):
    """the bundle a TYPE word needs"""
    base = t.lstrip("@"); stars = len(t) - len(base)
    if base.startswith("[]"): return "arrays"
    if stars == 0:
        if base in HELD: return None
        if base in ("float", "double", "ldouble", "real"): return "reals"
        if base in INTS: return "integer widths"
        return "other TYPE"
    if base in HELD: return None
    return "pointer TYPEs"
def tree(lines):
    root = []; stack = [(-1, root)]
    for line in lines:
        if not line.strip(): continue
        depth = len(line) - len(line.lstrip(" "))
        while stack[-1][0] >= depth: stack.pop()
        node = (line.strip(), [])
        stack[-1][1].append(node); stack.append((depth, node[1]))
    return root
def lines_of(nodes):
    for text, kids in nodes:
        yield text
        yield from lines_of(kids)
def child(nodes, name):
    for text, kids in nodes:
        if text == name + ":": return kids
def needs(group, body, protos):
    out = set(); formals = 0
    words = set(re.findall(r"\w+", STRING.sub('""', "\n".join(lines_of(body)))))
    for text, kids in group:
        m = re.match(r"^(\w+) :(?!=)(\S+)", text)
        if m and not kids and m.group(1) in words:
            formals += 1
            out.add(typed(m.group(2)))
        m = re.match(r"^return: (\S+)$", text)
        if m: out.add(typed(m.group(1)))
    if formals > 4: out.add("more than 4 formals")
    for raw in lines_of(body):
        if STRING.search(raw): out.add("string literals")
        line = STRING.sub('""', raw)
        m = re.match(r"^(\w+) :(?!=)(\S+)", line)
        if m: out.add(typed(m.group(2)))
        for t in re.findall(r"\(cast: \(([^()]+)\)", line): out.add(typed(t.strip()))
        for call in re.findall(r"\b(l_\w+)\(", line):
            out.add("call of a compiled method" if call in protos else "call inside the unit")
        if re.search(r"\bc\.\w+\(", line): out.add("c.* call")
        elif re.search(r"\bc\.\w+", line): out.add("c.* constant")
        if re.search(r"\w\\[A-Za-z_]", line) or re.search(r"\)\\[A-Za-z_]", line): out.add("record field")
        if "sizeof(" in line: out.add("sizeof")
    out.discard(None)
    return frozenset(out)
verdict = {}
for row in open("/tmp/k3-sonnet-census-bymethod.tsv", encoding="utf-8"):
    f = row.rstrip("\n").split("\t"); verdict.setdefault(f[1], []).append(f[2])
methods = []; texts = 0; lost = 0
for dump in sorted(glob.glob("/tmp/k3-sonnet-census-l1/*.l1")):
    name = os.path.basename(dump)[:-3]
    l1 = open(dump, encoding="utf-8", errors="replace").read()
    if not l1: continue
    texts += 1
    top = tree(l1.split("\n"))
    protos = set()
    for text, kids in top:
        if text == "prototype:":
            protos |= {t[:-1] for t, _ in kids if t.endswith(":")}
    out = open("/tmp/k3-sonnet-census-corpus/%s/census.out" % name, encoding="utf-8", errors="replace").read()
    for line in out.split("\n"):
        if line.startswith("--stderr--"): break
        m = re.match(r"^(.+) written$", line) or re.match(r"^(.+) fault (\d+)$", line)
        if not m: continue
        path = m.group(1).split("\\")
        node = top
        for part in path[:-1]:
            node = child(node, part) if node is not None else None
        body = child(node, path[-1]) if node is not None else None
        if body is None: lost += 1; continue
        methods.append((name, m.group(1), line.endswith(" written"), needs(node, body, protos)))
print("texts", texts, "methods", len(methods), "not found in L1", lost)
w = [m for m in methods if m[2]]; u = [m for m in methods if not m[2]]
print("written by the census", len(w), "; of them with a need by this count:", sum(1 for m in w if m[3]))
print("not written", len(u), "; of them with no need by this count:", sum(1 for m in u if not m[3]))
print("not written with no need, examples:", [m[0] + ":" + m[1] for m in u if not m[3]][:6])
print("\nneed, and how many unwritten methods have it / have only it")
all_needs = collections.Counter(n for m in u for n in m[3])
for n, c in all_needs.most_common(): print("%5d %5d  %s" % (c, sum(1 for m in u if m[3] == frozenset([n])), n))
have = set(); left = list(u); opened = 0
print("\ngreedy: the next needs that open the most (up to three at once)")
while len(have) < len(all_needs):
    best = None
    rest = [n for n in all_needs if n not in have]
    for k in (1, 2, 3):
        for combo in itertools.combinations(rest, k):
            new = have | set(combo)
            gain = sum(1 for m in left if m[3] <= new) / k
            if best is None or gain > best[0] + 1e-9: best = (gain, combo)
    gain, combo = best
    have |= set(combo)
    now = [m for m in left if m[3] <= have]
    left = [m for m in left if not m[3] <= have]
    opened += len(now)
    print("+ %-70s -> %4d more, %4d of %d" % (" + ".join(combo), len(now), opened, len(u)))
    if not left: break

print("\n-- written methods: needs by this count")
c = collections.Counter(n for m in w for n in m[3])
for n, k in c.most_common(): print("%5d  %s" % (k, n))
seen = set()
for m in w:
    for n in m[3]:
        if n not in seen:
            seen.add(n); print("example", n, ":", m[0], m[1])

print("\n-- with integer widths alone: what opens, by text")
o = collections.Counter(m[0] for m in u if m[3] and m[3] <= {"integer widths"})
print("methods", sum(o.values()), "in texts", len(o), o.most_common(8))
fam = sum(k for t, k in o.items() if re.search("family|calls_c|c[0-9]", t))
print("outside the three largest texts:", sum(o.values()) - sum(k for _, k in o.most_common(3)))

texts_all = {}
for m in methods: texts_all.setdefault(m[0], []).append(m)
def score(have):
    share = sum(sum(1 for m in v if m[2] or (m[3] and m[3] <= have)) / len(v) for v in texts_all.values()) / len(texts_all)
    whole = sum(1 for v in texts_all.values() if all(m[2] or (m[3] and m[3] <= have) for m in v))
    n = sum(1 for m in u if m[3] and m[3] <= have)
    return share, whole, n
print("\n== each program weighs one: average share of a program's methods written; programs written whole; unwritten methods opened")
print("now: %.0f%%, %d programs of %d" % (100 * score(set())[0], score(set())[1], len(texts_all)))
W = {"integer widths"}; P = {"pointer TYPEs"}; C = {"call inside the unit"}; K = {"call of a compiled method"}; L = {"string literals"}
for label, have in [("widths", W), ("pointers", P), ("calls in unit", C), ("widths+calls in unit", W | C), ("widths+pointers", W | P), ("pointers+calls in unit", P | C),
                    ("widths+pointers+calls in unit", W | P | C), ("pointers+compiled calls+strings", P | K | L), ("widths+pointers+both calls+strings", W | P | C | K | L),
                    ("the same + record field + sizeof", W | P | C | K | L | {"record field", "sizeof"}), ("the same + reals", W | P | C | K | L | {"record field", "sizeof", "reals"})]:
    s = score(have)
    print("%-42s %3.0f%%  %3d programs  %4d methods" % (label, 100 * s[0], s[1], s[2]))
