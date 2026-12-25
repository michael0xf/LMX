# the START of the tool alone: samples under Stub_program_to_ref_lmx_read over several runs, by what is being done. start.py SECONDS BINARY args...
import bisect, collections, os, re, subprocess, sys, time
here = os.path.dirname(os.path.abspath(__file__))
source = open(here + "/../sample.py").read().split("table = []")[0]
source = source.replace("child = subprocess.Popen([binary], stdout=subprocess.DEVNULL)", "binary = sys.argv[2]\nchild = subprocess.Popen(sys.argv[2:], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)")
every, chains, runs, until = [], [], 0, time.time() + float(sys.argv[1])
while time.time() < until:
    scope = {"__name__": "s", "__file__": here + "/../sample.py"}
    exec(source, scope); every += scope["samples"]; chains += scope["stacks"]; runs += 1
binary = sys.argv[2]
table = [(int(p[0], 16), re.sub(r"_[0-9a-f]{16}$", "", p[2])) for p in (l.split() for l in subprocess.run(["nm", "-n", binary], capture_output=True, text=True).stdout.splitlines()) if len(p) == 3 and p[1] in "tTwW"]
starts = [a for a, _ in table]
def named(a):
    at = bisect.bisect_right(starts, a) - 1
    return table[at][1][2:][:70] if at >= 0 and a < starts[-1] + 65536 else "(library)"
part, own, pair, names, n = collections.Counter(), collections.Counter(), collections.Counter(), collections.Counter(), 0
for leaf, chain in zip(every, chains):
    f = [named(a) for a in [leaf] + chain]
    if not any(x.startswith("Stub_program_to_ref") or x.startswith("Stub_load") for x in f): continue
    n += 1
    if any(x.startswith("Reader_") for x in f): k = "reading the letters (Reader)"
    elif any(x.startswith("Builder_") for x in f): k = "making the graph (Builder)"
    else: k = "the rest of the start"
    part[k] += 1; own[f[0]] += 1
    if len(f) > 1: pair[(f[0], f[1])] += 1
    if any(x.startswith("Names_") for x in f): names[k] += 1
print("runs", runs, "samples in the start", n, "of all", len(every))
for k, c in part.most_common(): print("%5.1f%% %s (of them under Names %5.1f%%)" % (100 * c / n, k, 100 * names[k] / n))
print("-- own"); [print("%5.1f%% %s" % (100 * c / n, f)) for f, c in own.most_common(18)]
print("-- own with asker"); [print("%5.1f%% %s < %s" % (100 * c / n, f, a)) for (f, a), c in pair.most_common(16)]
