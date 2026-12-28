# who calls whom: calls and inclusive cost of the edges into and out of the functions that hold the given text. edges.py FILE TEXT…
import sys, re, collections
calls = collections.Counter(); cost = collections.Counter(); fn = None; target = None; n = None
for line in open(sys.argv[1], errors="replace"):
    line = line.rstrip("\n")
    if line.startswith("fn="): fn = line[3:]
    elif line.startswith("cfn="): target = line[4:]
    elif line.startswith("calls="): n = int(line[6:].split()[0])
    elif n is not None and line[:1] and (line[0].isdigit() or line[0] in "+-*"):
        calls[(fn, target)] += n; cost[(fn, target)] += int(line.split()[1]); n = None
def short(x): return re.sub(r"_[0-9a-f]{16}", "", x or "?")[2:]
for text in sys.argv[2:]:
    for way, i in (("callers of", 1), ("callees of", 0)):
        rows = sorted((e for e in calls if e[i] and text in e[i]), key=lambda e: -cost[e])[:5]
        print("==", way, text)
        for e in rows: print("%10d %8.1f M  %s" % (calls[e], cost[e] / 1e6, short(e[1 - i])))
