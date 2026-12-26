# the calls that stop the programs: for each program not whole whose first refusal is a call, the method called; how many programs and methods each stops
import glob, os, re, collections
def read(path):
    out, form = [], None
    for line in open(path, encoding="utf-8", errors="replace"):
        line = line.rstrip("\n")
        if line.startswith("--stderr--"): break
        m = re.match(r"^form (.+) kind (\d+)$", line)
        if m: form = m.group(1); continue
        m = re.match(r"^(.+) written$", line)
        if m: out.append((m.group(1), True, None)); form = None; continue
        m = re.match(r"^(.+) fault (\d+)$", line)
        if m: out.append((m.group(1), False, form)); form = None
    return out
kernel = set()
for f in glob.glob("/mnt/c/Nyasha_Planet/LMX/lmx-dev/kernel-3/kernel/*.lm2"):
    for line in open(f, encoding="utf-8", errors="replace"):
        m = re.match(r"^([A-Z]\w*):\s*$", line)
        if m: kernel.add(m.group(1))
def name(label): return re.sub(r"_[0-9a-f]{16}$", "", label)[2:]
def whose(label): return "kernel" if name(label).split("_")[0] in kernel else "program"
first = collections.Counter(); methods = collections.Counter(); ex = {}
for d in sorted(glob.glob("/tmp/k3-sonnet-census-again/*")):
    seen = read(d + "/census.out")
    missing = [(p, f) for p, ok, f in seen if not ok]
    for p, f in missing:
        if f and f.startswith("l_"): methods[f] += 1
    if missing and missing[0][1] and missing[0][1].startswith("l_"):
        first[missing[0][1]] += 1; ex.setdefault(missing[0][1], os.path.basename(d))
kinds = collections.Counter()
for k, n in first.items(): kinds[whose(k)] += n
print("programs stopped first by a call:", sum(first.values()), dict(kinds), "different callees:", len(first))
for k, n in first.most_common(14): print("%3d programs, %3d methods  %-7s %s   e.g. %s" % (n, methods[k], whose(k), name(k), ex[k]))
