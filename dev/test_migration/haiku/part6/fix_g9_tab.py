import csv
from pathlib import Path
bs = chr(92)
p = Path("attempts/g9/decision.tsv")
rows = list(csv.reader(p.open(encoding="utf-8"), delimiter="\t"))
hdr = rows[0]
fixed = []
for r in rows[1:]:
    if len(r) > 8:
        head, tail = r[:6], r[6:]
        route = "\t".join(tail[:-2]) if len(tail) > 2 else tail[0]
        r = head + [route, tail[-2] + tail[-1] if False else tail[-1]]
        r = r[:8]
    fixed.append(r)
for r in fixed:
    if r[1] == "uninit_reference_wrong.lm3":
        r[7] = "take_case" + bs + "take(p := Wrong) при @int: p"
        r[6] = r[6].replace("\t", " ")
with p.open("w", encoding="utf-8", newline="\n") as f:
    for r in [hdr] + fixed:
        f.write("\t".join(r) + "\n")
print("rows fixed; field counts", sorted({len(r) for r in [hdr] + fixed}))
