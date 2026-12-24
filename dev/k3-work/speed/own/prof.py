# own TIME of a run: the functions the samples stand in, and for each who asks it (the caller and the caller's caller). prof.py BINARY [args...]
import bisect, collections, os, re, subprocess, sys
here = os.path.dirname(os.path.abspath(__file__))
source = open(here + "/../sample.py").read().split("table = []")[0]
source = source.replace("child = subprocess.Popen([binary], stdout=subprocess.DEVNULL)", "child = subprocess.Popen([binary] + sys.argv[2:], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)")
exec(source)
table = [(int(p[0], 16), re.sub(r"_[0-9a-f]{16}$", "", p[2])) for p in (l.split() for l in subprocess.run(["nm", "-n", binary], capture_output=True, text=True).stdout.splitlines()) if len(p) == 3 and p[1] in "tTwW"]
starts = [a for a, _ in table]
def named(a):
    at = bisect.bisect_right(starts, a) - 1
    return table[at][1][:75] if at >= 0 and a < starts[-1] + 65536 else "(library)"
own, one, two = collections.Counter(), collections.Counter(), collections.Counter()
for leaf, chain in zip(samples, stacks):
    n = named(leaf)
    up = [named(a) for a in chain[:3]]
    own[n] += 1
    if up:
        one[(n, up[0])] += 1
        two[(n, " < ".join(up[:2]))] += 1
total = len(samples)
print("samples", total, "status", child.wait() if child.poll() is None else child.returncode)
for n, c in own.most_common(20):
    print("%5.1f%% %s" % (100 * c / total, n))
    for (m, path), k in sorted(((key, v) for key, v in two.items() if key[0] == n), key=lambda kv: -kv[1])[:3]:
        print("         %4.1f%% < %s" % (100 * k / total, path))
print("callers of value_type_of (share of all):")
for (m, caller), k in sorted(((key, v) for key, v in one.items() if key[0] == "l_Records_value_type_of"), key=lambda kv: -kv[1])[:8]:
    print("  %4.1f%% %s" % (100 * k / total, caller))
