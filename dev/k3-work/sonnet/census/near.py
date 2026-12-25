# the programs one or two methods short of whole (the census of 190 texts): what their missing methods use, from the dumped L1
import glob, os, re, collections, runpy, contextlib, io
with contextlib.redirect_stdout(io.StringIO()):
    g = runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "needs.py"))
def verdicts(path):
    out = {}
    for line in open(path, encoding="utf-8", errors="replace"):
        line = line.rstrip("\n")
        if line.startswith("--stderr--"): break
        m = re.match(r"^(.+) written$", line)
        if m: out[m.group(1)] = True; continue
        m = re.match(r"^(.+) fault (\d+)$", line)
        if m: out[m.group(1)] = False
    return out
kinds = collections.Counter(); needs_of = collections.Counter(); types = collections.Counter(); calls = collections.Counter(); progs = 0
tree, child, needs, lines_of, STRING = g["tree"], g["child"], g["needs"], g["lines_of"], g["STRING"]
for d in sorted(glob.glob("/tmp/k3-sonnet-census-again/*")) or []:
    pass
for dump in sorted(glob.glob("/tmp/k3-sonnet-census-l1/*.l1")):
    c = os.path.basename(dump)[:-3]
    again = "/tmp/k3-sonnet-census-again/%s/census.out" % c
    v = verdicts(again if os.path.exists(again) else "/tmp/k3-sonnet-census-corpus/%s/census.out" % c)
    missing = [k for k, ok in v.items() if not ok]
    if not missing or len(missing) > 2: continue
    progs += 1
    top = tree(open(dump, encoding="utf-8", errors="replace").read().split("\n"))
    protos = set()
    for text, kids in top:
        if text == "prototype:": protos |= {t[:-1] for t, _ in kids if t.endswith(":")}
    together = set()
    for path in missing:
        parts = path.split("\\"); node = top
        for part in parts[:-1]: node = child(node, part) if node is not None else None
        body = child(node, parts[-1]) if node is not None else None
        if body is None: continue
        need = needs(node, body, protos) - {"integer widths", "call inside the unit"}
        together |= need
        for raw in lines_of(body):
            line = STRING.sub('""', raw)
            m = re.match(r"^\w+ :(?!=)(@\S*)", line)
            if m: types["local " + m.group(1)] += 1
            for t in re.findall(r"\(cast: \((@[^()]*)\)", line): types["cast " + t] += 1
            for call in re.findall(r"\b(l_\w+?)_[0-9a-f]{16}\(", line):
                if any(p.startswith(call) for p in protos): calls[call[2:40]] += 1
    needs_of[frozenset(together)] += 1
print("programs one or two short:", progs, "(with a dump)")
print("the sets of needs that would make them whole:")
for k, n in needs_of.most_common(8): print("  %3d  %s" % (n, ", ".join(sorted(k)) or "(none by this count)"))
print("pointer TYPEs written in their missing methods:", types.most_common(10))
print("compiled methods they call:", calls.most_common(10))
