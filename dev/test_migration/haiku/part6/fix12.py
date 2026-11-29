import csv
from pathlib import Path
p = Path("attempts/g8/decision.tsv")
rows = list(csv.reader(p.open(encoding="utf-8"), delimiter="\t"))
hdr, body = rows[0], rows[1:]
for r in body:
    if r[1] == "slot_typed_rhs_refused.lm3":
        r[6] = "код 3 не локализован: правило 12 проверено (@A: p дает тот же 3); корневые записи и дубликат не меняют ответ (открытый вопрос)"
        r[7] = "не найден"
with p.open("w", encoding="utf-8", newline="\n") as f:
    for r in [hdr] + body:
        f.write("\t".join(r) + "\n")
print("route fixed")
