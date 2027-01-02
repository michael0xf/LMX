# the climbs read by index_input_to_ref_read and not compared: how high they go and which cells are read there. tops.py lmx.c
import sys, re, collections
s = open(sys.argv[1], encoding="utf-8", errors="replace").read(); c = collections.Counter()
for m in re.finditer(r"l_Records_owner_index_input_to_ref_read_[0-9a-f]+\(((?:l_Records_owner_above_to_ref_up_[0-9a-f]+\()+)lm0_graph\)+, (\d+)U", s):
    c[(m.group(1).count("above_to_ref_up"), int(m.group(2)))] += 1
d = collections.Counter(); cells = collections.Counter()
for (up, idx), n in c.items(): d[up] += n; cells[idx] += n
print("uncompared reads:", sum(c.values()), "by ups:", sorted(d.items()), "cells:", cells.most_common(8))
