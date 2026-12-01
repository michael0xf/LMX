import csv
from pathlib import Path
bs = chr(92)
p = Path("attempts/g9/decision.tsv")
rows = list(csv.reader(p.open(encoding="utf-8"), delimiter="\t"))
hdr, body = rows[0], rows[1:]
for r in body:
    if r[1] == "struct_launch_two.lm3":
        r[5] = "B"
        r[6] = "правило 23 применено (Observed" + bs + "seen); отказ 5 остаётся; контроль с Bump(A) тоже 5: не локализован (открыто)"
        r[7] = "не найден"
with p.open("w", encoding="utf-8", newline="\n") as f:
    for r in [hdr] + body:
        f.write("\t".join(r) + "\n")
print("g9 struct_launch_two set to B")
