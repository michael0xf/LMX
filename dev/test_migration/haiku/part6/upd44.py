import csv
from pathlib import Path
path = Path("attempts/g7/decision.tsv")
rows = list(csv.reader(path.open(encoding="utf-8"), delimiter="\t"))
hdr, body = rows[0], rows[1:]
for r in body:
    if r[1] == "selector_call_heads.lm3":
        r[3] = "PASS"
        r[4] = "значения совпали: 11, 12, 13"
        r[5] = "A"
        r[6] = "правило 1 (fn: → область), 6 (путь area\name), 9 (область в DATA записи Box); прежний A был ошибкой: fn: внутри скобок не проверялся"
        r[7] = "-"
        print("row updated")
with path.open("w", encoding="utf-8", newline="\n") as f:
    for r in [hdr] + body:
        f.write("\t".join(r) + "\n")
