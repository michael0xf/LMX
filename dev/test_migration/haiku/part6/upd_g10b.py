import csv
from pathlib import Path
bs = chr(92)
p = Path("attempts/g10/decision.tsv")
rows = list(csv.reader(p.open(encoding="utf-8"), delimiter="\t"))
hdr, body = rows[0], rows[1:]
upd = {
 "whole_kind.lm3": ("C", "правило 23: результат main читается через Observed" + bs + "result; контроль (Wrong с полями c и a) PASS: отказ 4 — вид структуры", "Wrong с c(int: x 1) (вид)", "run 4"),
 "whole_missing.lm3": ("C", "правило 23: результат через Observed" + bs + "result; контроль (OnlyC с полем a) PASS: отказ 5 — отсутствует поле a", "OnlyC с одним c", "run 5"),
 "whole_empty.lm3": ("B", "правило 18: путь zero" + bs + "data (DATA вызова как фактический аргумент) даёт 3; z0 и d0 без zero" + bs + "data проходят", "int: z1 zero_case" + bs + "zero(zero" + bs + "data) при Observed и zero_case", "run 3"),
}
for r in body:
    if r[1] in upd:
        cls, route, ex, att = upd[r[1]][0], upd[r[1]][1], upd[r[1]][2], upd[r[1]][3]
        r[3], r[5], r[6], r[7] = att, cls, route, ex
with p.open("w", encoding="utf-8", newline="\n") as f:
    for r in [hdr] + body:
        f.write("\t".join(r) + "\n")
print("g10 rows updated; field counts", sorted({len(r) for r in [hdr] + body}))
