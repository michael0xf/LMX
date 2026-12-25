import glob, os, re, collections, runpy, contextlib, io
with contextlib.redirect_stdout(io.StringIO()):
    g = runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "whole.py"))
read = g["read"]
def family(f):
    m = re.match(r"^(\S+) kind (\d+)$", f or "")
    if not m: return f or "(none)"
    w, k = m.group(1), m.group(2)
    if w == "\\": return "a path `x\\field` (record field)"
    if w.startswith("l_"): return "a call (compiled with what the unit does not take, or a method it cannot emit)"
    if k in ("4", "14"): return "a local declaration"
    return "`%s`" % w
first = collections.Counter(); any_of = collections.Counter(); texts = collections.defaultdict(list)
for d in sorted(glob.glob("/tmp/k3-sonnet-census-again/*")):
    v = read(d + "/census.out")
    missing = [family(f) for ok, f in v.values() if not ok]
    if not missing: continue
    first[missing[0]] += 1
    for name in set(missing): any_of[name] += 1
    texts[missing[0]].append(os.path.basename(d))
print("programs not whole:", sum(first.values()))
for name, n in first.most_common(10): print("%3d first, %3d have it at all  %s   e.g. %s" % (n, any_of[name], name, texts[name][0]))
total = after = 0
for d in glob.glob("/tmp/k3-sonnet-census-again/*"):
    v = read(d + "/census.out"); total += len(v); after += sum(ok for ok, f in v.values())
print("methods", after, "of", total)
