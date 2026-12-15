import csv
from pathlib import Path
bs = chr(92)
p = Path("attempts/g10/decision.tsv")
rows = list(csv.reader(p.open(encoding="utf-8"), delimiter="\t"))
hdr, body = rows[0], rows[1:]
upd = {
 "whole_empty.lm3": ("run 3", "код 3 при базе PASS; удаление строк с zero" + bs + "data не меняет ответ; не локализован (открыто)", "не найден"),
 "whole_kind.lm3": ("run 4", "правило 18: старая форма main" + bs + "data" + bs + "result в корне; замена на main_case" + bs + "result не меняет код 4 (открыто)", "root: int: result main" + bs + "data" + bs + "result"),
 "whole_missing.lm3": ("run 5", "правило 18: старая форма main" + bs + "data" + bs + "result в корне; замена на main_case" + bs + "result не меняет код 5 (открыто)", "root: int: result main" + bs + "data" + bs + "result"),
}
for r in body:
    if r[1] in upd:
        att, route, ex = upd[r[1]][0], upd[r[1]][1], upd[r[1]][2]
        r[3] = att
        r[6] = route
        r[7] = ex
with p.open("w", encoding="utf-8", newline="\n") as f:
    for r in [hdr] + body:
        f.write("\t".join(r) + "\n")
print("g10 rows set; field counts", sorted({len(r) for r in [hdr] + body}))
