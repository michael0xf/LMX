# the callers of the two heaviest leaves in the kept perf profile
P=/usr/lib/linux-tools/5.15.0-217-generic/perf
$P script -i /tmp/k3-speed-ro.perf -F ip,sym 2>/dev/null | python3 -I -c '
import sys, re, collections
frames = []; c = collections.defaultdict(collections.Counter)
def short(n): return re.sub(r"_[0-9a-f]{16}$", "", n)[2:]
def take():
    if frames:
        for leaf in ("Names_arena_slot_lookup", "Printer_arena_place_field"):
            if frames[0].startswith("l_" + leaf):
                c[leaf][" < ".join(short(f) for f in frames[1:4])] += 1
for line in sys.stdin:
    if not line.strip(): take(); frames = []
    elif line[0] in " \t":
        p = line.split()
        if len(p) > 1: frames.append(p[1].split("+")[0])
take()
for leaf, d in c.items():
    n = sum(d.values()); print(leaf, n); [print("  %5.1f %% %s" % (100.0 * v / n, k[:170])) for k, v in d.most_common(5)]
'
