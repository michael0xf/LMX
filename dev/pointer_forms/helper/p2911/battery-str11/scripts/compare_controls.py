import re
import sys

s10 = {}
with open("/home/mtk/bat10/item6/summary.tsv") as f:
    head = f.readline()
    for line in f:
        cols = line.rstrip("\n").split("\t")
        name, interp, answer = cols[0], cols[2], cols[3]
        vals = re.findall(r"([A-Za-z0-9_]+)=(-?[0-9]+)", interp)
        s10[name] = (vals, answer)

s11 = {}
with open("/home/mtk/bat11/item4/summary.tsv") as f:
    head = f.readline()
    for line in f:
        cols = line.rstrip("\n").split("\t")
        name, rc, answer, observed = cols[0], cols[1], cols[2], cols[3]
        vals = re.findall(r"int: ([A-Za-z0-9_]+) (-?[0-9]+)", observed)
        s11[name] = (vals, answer)

bad = 0
for name in sorted(set(s10) | set(s11)):
    v10, a10 = s10.get(name, ([], "<missing>"))
    v11, a11 = s11.get(name, ([], "<missing>"))
    ok = (v10 == v11) and (a10 == a11)
    if not ok:
        bad += 1
        print("DIFF %s str10=%s %s | str11=%s %s" % (name, v10, a10, v11, a11))
print("controls compared: %d, differing: %d" % (len(set(s10) | set(s11)), bad))
