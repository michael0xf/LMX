# samples of one command over several runs: the share under each of the names' methods (all it calls counted). under.py SECONDS BINARY args...
import os, sys
here = os.path.dirname(os.path.abspath(__file__))
exec(open(here + "/start.py").read().split("part, own, pair, names, n =")[0])
import collections
want = ["Names_arena_bytes_count_intern", "Names_arena_address_record_bind", "Names_arena_slot_record_rename", "Names_arena_slot_lookup", "Names_arena_address_lookup", "Names_arena_", "Reader_", "Builder_", "Records_arena_description", "Records_arena_association", "Operations_"]
u, inside, n = collections.Counter(), collections.Counter(), 0
for leaf, chain in zip(every, chains):
    f = [named(a) for a in [leaf] + chain]; n += 1
    for w in want:
        if any(x.startswith(w) for x in f): u[w] += 1
    if any(x.startswith("Names_arena_bytes_count_intern") for x in f): inside[f[0]] += 1
print("samples", n)
for w in want: print("%5.1f%% under %s" % (100 * u[w] / n, w))
print("-- inside intern, own"); [print("%5.1f%% %s" % (100 * c / n, f)) for f, c in inside.most_common(5)]
