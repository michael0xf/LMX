# shares of samples by function over several runs of one program, the samples of its START dropped. many.py SECONDS BINARY
import bisect, collections, os, re, subprocess, sys, time
here = os.path.dirname(os.path.abspath(__file__))
source = open(here + "/../sample.py").read().split("table = []")[0]
source = source.replace("child = subprocess.Popen([binary], stdout=subprocess.DEVNULL)", "binary = sys.argv[2]\nchild = subprocess.Popen([binary], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)")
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
own, under, n, dropped = collections.Counter(), collections.Counter(), 0, 0
for leaf, chain in zip(every, chains):
    frames = [named(a) for a in [leaf] + chain]
    if any(f.startswith("Stub_") for f in frames): dropped += 1; continue
    n += 1; own[frames[0]] += 1
    for f in set(frames): under[f] += 1
print("runs", runs, "samples after start", n, "of start", dropped)
print("-- own"); [print("%5.1f%% %s" % (100 * c / n, f)) for f, c in own.most_common(16)]
print("-- under (of interest)")
for f, c in under.most_common():
    if re.search(r"Names_arena|place_field|type_of|holder_name_to_ref_lmx_level|code_deep|levels|allocat|head_key|Collection|group_method_to_ref", f) and c * 50 > n: print("%5.1f%% %s" % (100 * c / n, f))
