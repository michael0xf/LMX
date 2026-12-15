import csv
from pathlib import Path
bs = chr(92)
HIST = "история снятой формы (правило 41): терминальный return на уровне заголовка fn/sub; перевод в область его убирает (-48)"
names_hist = ["trailer_return_fn_body.lm3", "trailer_return_fn_empty.lm3", "trailer_return_sub.lm3"]
d = Path("attempts/g9/decision.tsv")
rows = list(csv.reader(d.open(encoding="utf-8"), delimiter="\t"))
hdr, body = rows[0], rows[1:]
for r in body:
    if r[1] in names_hist:
        r[5], r[6], r[7] = "D", HIST, "-"
with d.open("w", encoding="utf-8", newline="\n") as f:
    for r in [hdr] + body:
        f.write("\t".join(r) + "\n")
for n in names_hist:
    x = Path("../batches/g9/selfbuild/tests/graph") / n
    if x.exists():
        x.unlink()
        print("removed draft", n)
c = Path("cards.tsv")
crows = list(csv.reader(c.open(encoding="utf-8"), delimiter="\t"))
ch, cb = crows[0], crows[1:]
ci = {k: i for i, k in enumerate(ch)}
print("card columns", ch)
