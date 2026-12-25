# the samples that stand in a shared library: which function of it, and which method of ours called (the word on the top of the stack, then the frame
# chain). lib.py SECONDS START_ONLY BINARY args...
import bisect, collections, os, re, subprocess, sys, time
here = os.path.dirname(os.path.abspath(__file__))
source = open(here + "/../sample.py").read().split("table = []")[0]
source = source.replace("child = subprocess.Popen([binary], stdout=subprocess.DEVNULL)", "binary = sys.argv[3]\nchild = subprocess.Popen(sys.argv[3:], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)")
mark = "        samples.append(registers[16])  # rip\n"
assert mark in source
source = source.replace(mark, mark + "        if not maps: maps.append(open('/proc/%d/maps' % child.pid).read())\n        tops.append(libc.ptrace(PEEK, child.pid, ctypes.c_void_p(registers[19]), None) & 0xffffffffffffffff)\n")
every, chains, tops_all, runs, until = [], [], [], 0, time.time() + float(sys.argv[1])
while time.time() < until:
    scope = {"__name__": "s", "__file__": here + "/../sample.py", "maps": [], "tops": []}
    exec(source, scope); every += [(a, scope["maps"][0] if scope["maps"] else "") for a in scope["samples"]]; chains += scope["stacks"]; tops_all += scope["tops"]; runs += 1
binary = sys.argv[3]
def symbols(path, dyn):
    out = subprocess.run(["nm", "-n"] + (["-D"] if dyn else []) + [path], capture_output=True, text=True).stdout.splitlines()
    return [(int(p[0], 16), p[2].split("@")[0]) for p in (l.split() for l in out) if len(p) == 3 and p[1] in "tTwWi"]
ours = symbols(binary, False); starts = [a for a, _ in ours]
def named(a):
    at = bisect.bisect_right(starts, a) - 1
    return re.sub(r"_[0-9a-f]{16}$", "", ours[at][1])[2:][:70] if at >= 0 and a < starts[-1] + 65536 else None
libs = {}
def library(a, maps):
    for line in maps.split("\n"):
        p = line.split()
        if len(p) < 6 or "x" not in p[1]: continue
        lo, hi = (int(x, 16) for x in p[0].split("-"))
        if lo <= a < hi:
            path = p[5]
            if path not in libs: libs[path] = symbols(path, True)
            off = a - lo + int(p[2], 16); t = libs[path]; at = bisect.bisect_right([x for x, _ in t], off) - 1
            return "%s:%s" % (os.path.basename(path), t[at][1] if at >= 0 else "?")
    return "?"
start_only = sys.argv[2] == "1"
total, inside, who, pair = 0, 0, collections.Counter(), collections.Counter()
for (leaf, maps), chain, top in zip(every, chains, tops_all):
    f = [named(a) for a in [leaf] + chain]
    if start_only and not any(x and (x.startswith("Stub_program_to_ref") or x.startswith("Stub_load")) for x in f): continue
    total += 1
    if f[0] is not None: continue
    inside += 1
    lib = library(leaf, maps)
    callers = [n for n in [named(top)] + f[1:] if n]
    who[lib] += 1; pair[(lib, " < ".join(callers[:2]))] += 1
print("runs", runs, "samples", total, "in a library %.1f%%" % (100 * inside / max(total, 1)))
for k, c in who.most_common(8): print("%5.1f%% %s" % (100 * c / total, k))
print("-- with the caller")
for (k, a), c in pair.most_common(14): print("%5.1f%% %s <- %s" % (100 * c / total, k, a))
