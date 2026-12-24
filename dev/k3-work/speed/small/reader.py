# the Reader of the start by function: of the samples with Reader_arena_source_count_read on the stack, the function each stands in (own) and
# the functions on the stack (inclusive). reader.py BINARY [args...]; every 2 ms, over several runs (RUNS).
import bisect, collections, os, re, subprocess, sys
here = os.path.dirname(os.path.abspath(__file__))
source = open(here + "/../sample.py").read().split("table = []")[0]
source = source.replace("child = subprocess.Popen([binary], stdout=subprocess.DEVNULL)", "child = subprocess.Popen([binary] + sys.argv[2:], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)").replace("time.sleep(0.004)", "time.sleep(0.002)")
own, incl, inside, total = collections.Counter(), collections.Counter(), 0, 0
paths = collections.Counter()
watched = tuple(os.environ.get("WATCH", "(library),address_record_bind,alignment_owner_behind,description_bytes_alignmen").split(","))
table = None
for run in range(int(os.environ.get("RUNS", "4"))):
    exec(source)
    if table is None:
        table = [(int(p[0], 16), re.sub(r"_[0-9a-f]{16}$", "", p[2])) for p in (l.split() for l in subprocess.run(["nm", "-n", binary], capture_output=True, text=True).stdout.splitlines()) if len(p) == 3 and p[1] in "tTwW"]
        starts = [a for a, _ in table]
    def named(a):
        at = bisect.bisect_right(starts, a) - 1
        return table[at][1][:80] if at >= 0 and a < starts[-1] + 65536 else "(library)"
    total += len(samples)
    for leaf, chain in zip(samples, stacks):
        whole = [named(leaf)] + [named(a) for a in chain]
        hit = [i for i, n in enumerate(whole) if "Reader_arena_source_count_read" in n]
        if hit:
            inside += 1
            own[whole[0]] += 1
            for w in watched:
                if w in whole[0]:
                    paths[(w, " < ".join(n[:52] for n in whole[1:4]))] += 1
            for n in set(whole[: hit[-1] + 1]):
                incl[n] += 1
print("samples", total, "inside the Reader", inside, "(%.1f%%)" % (100 * inside / total))
print("own, share of the Reader:")
for n, c in own.most_common(16):
    print("  %5.1f%% %s" % (100 * c / inside, n))
print("inclusive, share of the Reader:")
for n, c in incl.most_common(22):
    print("  %5.1f%% %s" % (100 * c / inside, n))
for w in watched:
    print("who calls", w, "(share of the Reader):")
    for (x, path), c in sorted(((k, v) for k, v in paths.items() if k[0] == w), key=lambda kv: -kv[1])[:4]:
        print("  %5.1f%% %s" % (100 * c / inside, path))
