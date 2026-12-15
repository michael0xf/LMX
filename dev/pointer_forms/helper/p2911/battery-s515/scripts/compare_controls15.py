import re
import sys

# battery-s515 item 3: mechanical join of the s5-15 controls table against
# battery-str11's own summary.tsv (both in the same four-column format).
S11 = "/mnt/c/Nyasha_Planet/LMX/dev/pointer_forms/helper/p2911/battery-str11/item4/summary.tsv"
S15 = "/home/mtk/bats515/item3/summary.tsv"


def read(path, obs_re):
    table = {}
    with open(path, encoding="utf-8") as f:
        head = f.readline()
        for line in f:
            cols = line.rstrip("\n").split("\t")
            name, answer, observed = cols[0], cols[2], cols[3]
            vals = re.findall(obs_re, observed)
            table[name] = (vals, answer)
    return table


s11 = read(S11, r"int: ([A-Za-z0-9_]+) (-?[0-9]+)")
s15 = read(S15, r"int: ([A-Za-z0-9_]+) (-?[0-9]+)")

bad = 0
for name in sorted(set(s11) | set(s15)):
    v11, a11 = s11.get(name, ([], "<missing>"))
    v15, a15 = s15.get(name, ([], "<missing>"))
    ok = (v11 == v15) and (a11 == a15)
    if not ok:
        bad += 1
        print("DIFF %s str11=%s %s | s515=%s %s" % (name, v11, a11, v15, a15))
print("controls compared: %d, differing: %d" % (len(set(s11) | set(s15)), bad))
sys.exit(1 if bad else 0)
