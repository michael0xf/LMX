# what each compiled method that receives lm0_graph does with it: 1 nothing, 2 only hands a graph (its own or a climbed one) to a callee, 3 reads through it, 4 hands it
# as a value (not a first actual). Then the closure: who NEEDS it (3 or 4, or hands it to a callee that needs). graphuse.py lmx.c
import sys, re, collections
s = open(sys.argv[1], encoding="utf-8", errors="replace").read()
def short(n): return re.sub(r"_[0-9a-f]{16}$", "", n)[2:]
funcs = {}
for m in re.finditer(r"^static [^\n;=]*?\b(l_[A-Za-z0-9_]+)\(([^\n;]*)\)\n\{\n(.*?)\n\}\n", s, re.M | re.S):
    name, params, body = m.group(1), m.group(2), m.group(3)
    if "lm0_graph" in params: funcs[name] = body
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
                k = re.search(r"([A-Za-z_][A-Za-z0-9_]*)$", t[:i])
                if k and not k.group(1).startswith(("l_Records_owner", "sizeof", "if", "while", "return")): return k.group(1), t[i + 1:at]
        i -= 1
    return None, ""
cls = {}; hands = collections.defaultdict(set); why = {}; seen4 = collections.Counter()
for name, body in funcs.items():
    level = 1
    for line in body.split("\n"):
        t = re.sub(r'"(\\.|[^"\\])*"', '""', line)
        for m in re.finditer(r"\blm0_graph\b", t):
            after = t[m.end():m.end() + 12]
            callee, between = consumer(t, m.start())
            plain_chain = re.search(r"owner_(above_to_ref_up|index_to_ref_read|to_ref_lmx_present)", t[max(0, m.start() - 400):m.start()]) is not None
            read_through = after.startswith("->") or re.search(r"\*\s*\(\(\(\(?(int|size_t|char|unsigned|KernelLmx)\b[^;]{0,120}$", t[:m.start()]) is not None
            first = outer_commas(between) == 0
            before_level = level
            if callee and callee in funcs and first: hands[name].add(callee); level = max(level, 2)
            elif callee and callee.startswith("l_") and first: level = max(level, 2)
            elif read_through and not (callee and first): level = max(level, 3)
            elif callee: level = max(level, 4)
            else: level = max(level, 3 if plain_chain or read_through else 4)
            if level > before_level and level >= 3: why[name] = (level, callee or "-", re.sub(r"_[0-9a-f]{16}", "", t[max(0, m.start() - 160):m.start() + 90]).strip())
    cls[name] = level
need = {n for n, v in cls.items() if v >= 3}
while True:
    more = {n for n in funcs if n not in need and hands[n] & need}
    if not more: break
    need |= more
c = collections.Counter(cls.values())
print("methods receiving lm0_graph: %d" % len(funcs))
for k, what in ((1, "nothing"), (2, "only hands a graph to a callee"), (3, "reads through it"), (4, "hands it as a value")): print("  class %d %-32s %d" % (k, what, c[k]))
print("need it after the closure: %d of %d" % (len(need), len(funcs)))
shown = collections.Counter()
for n, (lv, callee, text) in why.items():
    if shown[lv] < 4: shown[lv] += 1; print("WHY", lv, short(n), "callee=" + short(callee) if callee != "-" else "", "::", text)
for k in ():
    names = sorted(short(n) for n in cls if cls[n] == k)
    print("class %d (%d): %s" % (k, len(names), ", ".join(names[:40]) + (" …" if len(names) > 40 else "")))
