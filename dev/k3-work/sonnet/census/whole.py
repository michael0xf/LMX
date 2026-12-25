import glob, os, re, collections
def read(path):
    out = {}; form = None
    for line in open(path, encoding="utf-8", errors="replace"):
        line = line.rstrip("\n")
        if line.startswith("--stderr--"): break
        if line.startswith("form "): form = line[5:]; continue
        m = re.match(r"^(.+) written$", line)
        if m: out[m.group(1)] = (True, None); form = None; continue
        m = re.match(r"^(.+) fault (\d+)$", line)
        if m: out[m.group(1)] = (False, form); form = None
    return out
programs = whole_old = whole_new = 0; names = []; short = collections.Counter(); left = collections.Counter(); shares = []
for d in sorted(glob.glob("/tmp/k3-sonnet-census-again/*")):
    c = os.path.basename(d)
    old = read("/tmp/k3-sonnet-census-corpus/%s/census.out" % c); new = read(d + "/census.out")
    if not old: continue
    programs += 1
    whole_old += all(v[0] for v in old.values())
    missing = [(k, v[1]) for k, v in new.items() if not v[0]]
    shares.append(1 - len(missing) / len(new))
    if not missing: whole_new += 1; names.append(c)
    else:
        short["1" if len(missing) == 1 else "2" if len(missing) == 2 else "3-5" if len(missing) <= 5 else "more"] += 1
        if len(missing) <= 2:
            for _, f in missing:
                m = re.match(r"^(\S+) kind (\d+)$", f or "")
                word = m.group(1) if m else (f or "(none)")
                if word.startswith("l_"): word = "call of a compiled method (or a method the unit does not take)"
                elif m and m.group(2) in ("4", "14"): word = "local declaration"
                left[word] += 1
print("programs with methods", programs, "| written whole before", whole_old, "now", whole_new)
print("share of a program's methods written, each program weighing one: %.0f%%" % (100 * sum(shares) / len(shares)))
print("not whole, by how many methods short:", dict(short))
print("first refusal in those one or two short:", left.most_common(8))
print("whole now:", " ".join(names))
