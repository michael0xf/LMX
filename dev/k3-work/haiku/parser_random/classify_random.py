import re, sys, collections
raw = open(sys.argv[1], encoding="utf-8", errors="replace").read().replace("\r", "")
lines = raw.split("\n")
blocks = []; i = 0
while i < len(lines):
    if lines[i] == "@@MISMATCH":
        j = i + 1; fam = None
        if lines[j].startswith("family "): fam = int(lines[j].split()[1]); j += 1
        assert lines[j] == "expected:"; j += 1; exp = []
        while lines[j] != "read:": exp.append(lines[j]); j += 1
        j += 1; rd = []
        while lines[j] != "@@END": rd.append(lines[j]); j += 1
        blocks.append((fam, exp, rd)); i = j + 1
    else: i += 1
print("mismatch blocks:", len(blocks), "by family:", dict(sorted(collections.Counter(f for f, _, _ in blocks).items())))
def first_diff(exp, rd):
    for k in range(max(len(exp), len(rd))):
        a = exp[k] if k < len(exp) else "<end>"; b = rd[k] if k < len(rd) else "<end>"
        if a != b: return k, a, b
    return None
def kind(s):
    t = s.strip(); m = re.match(r'(frame head="[^"]*"|Square structure|MIX structure|structure|atom|comment|\S+)', t)
    return m.group(1) if m else t[:12]
cls = collections.defaultdict(list)
for fam, exp, rd in blocks:
    fd = first_diff(exp, rd)
    if fd is None: cls[("no diff",)].append((fam, "", "", "")); continue
    k, a, b = fd
    cls[(kind(a), kind(b))].append((fam, k, a.strip()[:80], b.strip()[:80]))
for key, items in sorted(cls.items(), key=lambda x: -len(x[1])):
    print(f"{len(items):4d} {key}  families {sorted(set(x[0] for x in items))[:12]}")
for key, items in sorted(cls.items(), key=lambda x: -len(x[1]))[:int(sys.argv[2]) if len(sys.argv) > 2 else 6]:
    it = items[0]; print("EX", key, "fam", it[0], "line", it[1], "\n   expected:", it[2], "\n   read:    ", it[3])
