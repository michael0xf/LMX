"""The census counted by methods: a method is (the text of its module, its path), counted once however many programs carry it."""
import collections, glob, hashlib, os, re, sys
def modules(text):
    blocks, name, buf = {}, None, []
    for line in text.split("\n"):
        if line and not line[0].isspace() and line[0] != "#" and not line.startswith("---"):
            if name is not None: blocks.setdefault(name, "\n".join(buf))
            m = re.match(r"^([A-Za-z_][A-Za-z0-9_]*):\s*$", line)
            name, buf = (m.group(1) if m else None), [line]
        elif name is not None: buf.append(line)
    if name is not None: blocks.setdefault(name, "\n".join(buf))
    return blocks
TYPE = re.compile(r"^(int|uint|long|ulong|longlong|ulonglong|short|ushort|char|uchar|byte|ubyte|double|float|real|decimal|bigint|size_t|bool)$|^@|^\[\]")
def formals(listing):
    count = collections.Counter()
    for line in listing.split("\n"):
        m = re.match(r"^frame (.+) (\S+) (\d+)$", line)
        if m and TYPE.search(m.group(2)): count[m.group(1)] += int(m.group(3))
        m = re.match(r"^formal (.+) (\S+) (\d+)$", line)
        if m: count[m.group(1)] += 1
    return count
def family(form, group_formals):
    if form is None or form == "(method)":
        return "entry: more than 4 formals" if group_formals > 4 else "entry: a formal or result TYPE"
    m = re.match(r"^(\S+) kind (\d+)$", form)
    name, kind = (m.group(1), int(m.group(2))) if m else (form, 0)
    if name == "cast": return "cast"
    if name.startswith("l_"): return "call by translator label"
    if kind in (4, 14): return "local declaration"
    return "form `%s` (kind %d)" % (name, kind)
found = {}
for folder in sorted(glob.glob("/tmp/k3-sonnet-census-corpus/*")):
    try:
        out = open(folder + "/census.out", encoding="utf-8", errors="replace").read()
        text = open(folder + "/text.lm2", encoding="utf-8", errors="replace").read()
        listing = open(folder + "/list.out", encoding="utf-8", errors="replace").read()
    except OSError: continue
    kind = "kernel" if os.path.basename(folder).startswith("kernel_") else "acceptance"
    blocks, group_formals, pending = modules(text), formals(listing), None
    for line in out.split("\n"):
        if line.startswith("--stderr--"): break
        if line.startswith("form "): pending = line[5:]; continue
        m = re.match(r"^(.+) written$", line) or re.match(r"^(.+) fault (\d+)$", line)
        if not m: continue
        path = m.group(1)
        top = path.split("\\")[0]
        key = (hashlib.sha1(blocks.get(top, text).encode()).hexdigest(), path)
        if line.endswith(" written"): result = ("written", None)
        elif m.group(2) == "15": result = ("15", family(pending, group_formals.get(path.rsplit("\\", 1)[0], 0)))
        else: result = ("fault " + m.group(2), None)
        found.setdefault(key, (kind, result, pending, path))
        pending = None
for kind in ("acceptance", "kernel", None):
    rows = [v for v in found.values() if kind is None or v[0] == kind]
    n = len(rows); w = sum(1 for v in rows if v[1][0] == "written")
    print("\n== %s: %d methods, written %d (%.0f%%)" % (kind or "both", n, w, 100.0 * w / max(n, 1)))
    c = collections.Counter(v[1][1] or v[1][0] for v in rows if v[1][0] != "written")
    for name, count in c.most_common(12): print("%6d  %s" % (count, name))
if len(sys.argv) > 1:
    with open(sys.argv[1], "w", encoding="utf-8") as h:
        for kind, result, form, path in found.values():
            h.write("\t".join([kind, path, result[0], result[1] or "", form or ""]) + "\n")
