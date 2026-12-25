# share of a run's samples that stand under each of some functions (by name anywhere on the stack). phase.py BINARY [args...]
import os, sys
here = os.path.dirname(os.path.abspath(__file__))
src = open(here + "/../sample.py").read().split("table = []")[0]
src = src.replace("child = subprocess.Popen([binary], stdout=subprocess.DEVNULL)", "child = subprocess.Popen([binary] + sys.argv[2:], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)")
exec(src)
table = [(int(p[0], 16), re.sub(r"_[0-9a-f]{16}$", "", p[2])) for p in (l.split() for l in subprocess.run(["nm", "-n", binary], capture_output=True, text=True).stdout.splitlines()) if len(p) == 3 and p[1] in "tTwW"]
starts = [a for a, _ in table]
def named(a):
    at = bisect.bisect_right(starts, a) - 1
    return table[at][1] if at >= 0 and a < starts[-1] + 65536 else "(library)"
under = collections.Counter()
for leaf, chain in zip(samples, stacks):
    for n in {named(x) for x in [leaf] + chain}:
        under[n] += 1
print("samples", len(samples))
for n, c in under.most_common(400):
    if c * 100 > 3 * len(samples) and ("Writer" in n or "Splice" in n or "Tool_" in n or "Unit" in n or "Graph_arena" in n or "text" in n.lower() or "GraphWalk" in n):
        print("%5.1f%% %s" % (100 * c / len(samples), n))
