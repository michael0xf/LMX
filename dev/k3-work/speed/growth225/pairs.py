# names the `address caller count` lines and prints the growth of callers for a few methods. pairs.py nm223 raw223 nm225 raw225
import sys, bisect, re, collections
def read(nm, raw):
    t = sorted((int(l[0], 16), l[1]) for l in (x.split() for x in open(nm)) if len(l) == 2); at = [a for a, b in t]
    name = lambda a: re.sub(r"_[0-9a-f]{16}$", "", t[bisect.bisect_right(at, a) - 1][1])[2:]
    c = collections.Counter()
    for l in open(raw):
        a, f, n = l.split(); c[(name(int(a, 16)), name(int(f, 16)))] += int(n)
    return c
a, b = read(sys.argv[1], sys.argv[2]), read(sys.argv[3], sys.argv[4])
for m in ("Records_value_type_of", "Names_arena_slot_lookup", "Modifiers_arena_name_to_int_modifier", "Types_arena_to_ref_lmx_structure", "Types_arena_to_ref_lmx_characters"):
    rows = sorted(((b[k] - a[k], a[k], b[k], k[1]) for k in set(a) | set(b) if k[0] == m), reverse=True)
    print("==", m); [print("   +%.1f M  %.1f -> %.1f  from %s" % (d / 1e6, x / 1e6, y / 1e6, c[:70])) for d, x, y, c in rows[:4]]
