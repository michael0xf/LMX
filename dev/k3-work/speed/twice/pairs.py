# the growth of the callers of the methods that grew most between two tools; counts under 20000 a pair are not in the raw files
import sys, bisect, re, collections
d = sys.argv[1] + "/"
def read(k):
    t = sorted((int(l[0], 16), l[1]) for l in (x.split() for x in open(d + k + ".nm")) if len(l) == 2); at = [a for a, b in t]
    name = lambda a: re.sub(r"_[0-9a-f]{16}$", "", t[bisect.bisect_right(at, a) - 1][1])[2:]
    c = collections.Counter()
    for l in open(d + k + ".raw"):
        a, f, n = l.split(); c[(name(int(a, 16)), name(int(f, 16)))] += int(n)
    return c
a, b = read("225d"), read("226")
for m in (sys.argv[2:] or ["Records_value_type_of", "Types_arena_to_ref_lmx_structure", "Printer_arena_place_field", "Names_arena_slot_lookup"]):
    rows = sorted(((b[k] - a[k], a[k], b[k], k[1]) for k in set(a) | set(b) if k[0] == m), reverse=True)
    print("==", m); [print("   +%.1f M  %.1f -> %.1f  from %s" % (x / 1e6, y / 1e6, z / 1e6, c[:80])) for x, y, z, c in rows[:5]]
