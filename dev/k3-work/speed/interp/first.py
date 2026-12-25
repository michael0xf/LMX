# own time and time under each function of the first SECONDS of a run, then the run is killed. first.py SECONDS BINARY
import bisect, collections, os, re, subprocess, sys, threading
here = os.path.dirname(os.path.abspath(__file__))
source = open(here + "/../sample.py").read().split("table = []")[0]
source = source.replace("time.sleep(0.004)", "time.sleep(0.05)").replace("child = subprocess.Popen([binary], stdout=subprocess.DEVNULL)", "binary = sys.argv[2]\nchild = subprocess.Popen([binary], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)\nthreading.Timer(float(sys.argv[1]), child.kill).start()")
exec(source)
table = [(int(p[0], 16), re.sub(r"_[0-9a-f]{16}$", "", p[2])) for p in (l.split() for l in subprocess.run(["nm", "-n", binary], capture_output=True, text=True).stdout.splitlines()) if len(p) == 3 and p[1] in "tTwW"]
starts = [a for a, _ in table]
def named(a):
    at = bisect.bisect_right(starts, a) - 1
    return table[at][1][2:][:70] if at >= 0 and a < starts[-1] + 65536 else "(library)"
own, under, pair = collections.Counter(), collections.Counter(), collections.Counter()
for leaf, chain in zip(samples, stacks):
    frames = [named(a) for a in [leaf] + chain]
    own[frames[0]] += 1
    for f in set(frames): under[f] += 1
    if len(frames) > 2: pair[(frames[0], frames[1] + " < " + frames[2])] += 1
n = len(samples); print("samples", n, "deepest", max((len(c) for c in stacks), default=0))
print("-- own"); [print("%5.1f%% %s" % (100 * c / n, f)) for f, c in own.most_common(10)]
print("-- own with askers"); [print("%5.1f%% %s < %s" % (100 * c / n, f, a)) for (f, a), c in pair.most_common(8)]
print("-- under"); [print("%5.1f%% %s" % (100 * c / n, f)) for f, c in under.most_common(30)]
