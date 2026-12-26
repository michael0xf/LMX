# one program's run by what it is doing: reading its text, building the graph, the rest of the start, the program itself. astra.py SECONDS BINARY (stdin passed on)
import os, sys, collections, re
here = os.path.dirname(os.path.abspath(__file__))
exec(open(here + "/start.py").read().split("part, own, pair, names, n =")[0])
part, own, n = collections.Counter(), collections.defaultdict(collections.Counter), 0
for leaf, chain in zip(every, chains):
    f = [named(a) for a in [leaf] + chain]; n += 1
    if any(x.startswith("Stub_program_to_ref") or x.startswith("Stub_load") for x in f):
        k = "start: reading the text (Reader)" if any(x.startswith("Reader_") for x in f) else "start: building the graph (Builder)" if any(x.startswith("Builder_") for x in f) else "start: the rest (files, roots, tables)"
    elif any(x.startswith("Stub_") for x in f): k = "start: after the graph, before the program"
    else: k = "not under the start (the program, its library calls)"
    part[k] += 1; own[k][f[0]] += 1
print("runs", runs, "samples", n)
for k, c in part.most_common():
    print("%5.1f%% %s" % (100 * c / n, k))
    print("        " + ", ".join("%s %.0f%%" % (f[:40], 100 * v / c) for f, v in own[k].most_common(4)))
