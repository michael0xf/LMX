# the parts of a run by the stacks of sample.py: which function of the start (under main and under the unit's entry) each sample is in.
# under.py BINARY [args...]; every 2 ms. Prints the tree of the first levels from the outermost frame.
import bisect, collections, ctypes, os, re, subprocess, sys, time
here = os.path.dirname(os.path.abspath(__file__))
source = open(here + "/../sample.py").read().split("table = []")[0]
source = source.replace("child = subprocess.Popen([binary], stdout=subprocess.DEVNULL)", "child = subprocess.Popen([binary] + sys.argv[2:], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)").replace("time.sleep(0.004)", "time.sleep(0.002)")
exec(source)
table = [(int(p[0], 16), re.sub(r"_[0-9a-f]{16}$", "", p[2])) for p in (l.split() for l in subprocess.run(["nm", "-n", binary], capture_output=True, text=True).stdout.splitlines()) if len(p) == 3 and p[1] in "tTwW"]
starts = [a for a, _ in table]
def named(a):
    at = bisect.bisect_right(starts, a) - 1
    return table[at][1][:70] if at >= 0 and a < starts[-1] + 65536 else "(library)"
paths = collections.Counter()
for leaf, chain in zip(samples, stacks):
    whole = [named(a) for a in chain][::-1] + [named(leaf)]
    whole = [n for n in whole if n != "(library)"]
    for depth in range(1, 6):
        paths[tuple(whole[:depth])] += 1 if len(whole) >= depth else 0
total = len(samples)
print("samples", total)
def show(prefix, indent):
    kids = sorted((p for p in paths if len(p) == len(prefix) + 1 and p[:len(prefix)] == prefix), key=lambda p: -paths[p])
    for p in kids:
        if paths[p] * 100 >= total * 4:
            print("  " * indent + "%5.1f%% %s" % (100 * paths[p] / total, p[-1]))
            show(p, indent + 1)
show((), 0)
