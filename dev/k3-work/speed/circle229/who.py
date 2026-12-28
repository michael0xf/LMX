# perf script on stdin: the callers of the lookup, by the number of samples; the two frames above it
import sys, re, collections
frames, one, two, total = [], collections.Counter(), collections.Counter(), 0
def short(n): return re.sub(r"_[0-9a-f]{16}$", "", n)[2:]
for line in sys.stdin:
    if not line.strip():
        if len(frames) > 2 and "arena_slot_lookup" in frames[0]:
            total += 1; one[short(frames[1])] += 1; two[short(frames[1]) + " < " + short(frames[2])] += 1
        frames = []
    elif line[0] in " \t":
        p = line.split()
        if len(p) > 1: frames.append(p[1].split("+")[0])
print("samples in lookup", total)
for c in (one, two):
    for k, v in c.most_common(9): print("%5.1f %% %s" % (100.0 * v / max(total, 1), k))
