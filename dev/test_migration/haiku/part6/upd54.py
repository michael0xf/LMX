import csv
from pathlib import Path
bs = chr(92)
p = Path("attempts/g4/decision.tsv")
rows = list(csv.reader(p.open(encoding="utf-8"), delimiter=chr(9)))
hdr, body = rows[0], rows[1:]
upd = {
 "receiver_code_refused.lm3": ("run 3", "run 3", "фрагмент сохранён: неизвестный код missing_code() в теле f; вызов f_case" + bs + "f() добавлен, иначе код не вычисляется; отказ 3 сохранён; контроль (return: 7) PASS (-54)", "C", "тело f: missing_code() (attempts/g4/receiver_code_refused.lm3)"),
 "receiver_data_refused.lm3": ("run 3", "PASS", "ограничение: неизвестное именованное значение в DATA области не вычисляется (PASS); корневой вариант отказывает 3, но фрагмент другой (-54)", "B", "int: d missing_data() в DATA области f_case: PASS (d54/v_data2.lm3); база 3"),
}
for r in body:
    if r[1] in upd:
        base, att, vals, cls, ex = upd[r[1]][0], upd[r[1]][1], upd[r[1]][2], upd[r[1]][3], upd[r[1]][4]
        r[2], r[3], r[4], r[5], r[6], r[7] = base, att, "", cls, vals, ex
with p.open("w", encoding="utf-8", newline="\n") as f:
    for r in [hdr] + body:
        f.write("\t".join(r) + "\n")
print("g4 rows set")
