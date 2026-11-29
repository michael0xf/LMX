import csv
from pathlib import Path
BS = chr(92)
def fix(s):
    return s.replace("%B%", BS)
R23 = "правило 23 применено (d57/<name>.r23.lm3): "
ROW = {
 "physical_reference_records.lm3": ("B", fix("правило 18/23: внутри тела читается DATA вызова (%B%(data%B%ip), data%B%p%B%v) и корневые main%B%data%B%first_i; не локализовано (-57)"), fix("first_i := %B%(data%B%ip) в теле main"), "run 4"),
 "place_missing_selector_reached.lm3": ("B", fix("правило 18: named-актуал v := data%B%other — подстановка DATA родителя (тест проверяет её), -57"), fix("p(v := data%B%other) в теле записи"), "run 3"),
 "place_reference_launch.lm3": ("B", R23 + "seen, model_v, d_v в Observed; ответ 3 против базы PASS и вердикта ok; не локализовано (-57)", "не найден", "run 3"),
 "place_reference_unknown.lm3": ("B", fix("правило 18: named-актуал v := data%B%other (подстановка DATA), -57"), fix("p(v := data%B%other) в теле записи"), "run 3"),
 "point_fields.lm3": ("B", R23 + "reordered, defaulted, nested в Observed; ответ 5 против базы PASS и вердикта ok; не локализовано (-57)", "не найден", "run 5"),
 "point_missing.lm3": ("B", R23 + "r в Observed; ответ 5 против базы 4; не локализовано (-57)", "не найден", "run 5"),
 "point_required.lm3": ("B", R23 + "r в Observed; ответ 4 против базы 5; не локализовано (-57)", "не найден", "run 4"),
 "point_take.lm3": ("B", R23 + "r в Observed; ответ 5 против базы PASS и вердикта ok; не локализовано (-57)", "не найден", "run 5"),
 "post_loop.lm3": ("B", fix("правило 18: condition%B%data%B%calls и RepeatOwn%B%data%B%x читают DATA вызова (подстановка), -57"), fix("own_before := RepeatOwn%B%data%B%x"), "build 2"),
 "received_assignment_snapshots.lm3": ("B", fix("путь State%B%data%B%k (явный путь к полю записи) заменён на State%B%k: ответ 5 против базы PASS и вердикта ok; не локализовано (-57)"), fix("State%B%data%B%k := 5"), "run 5"),
}
p = Path("attempts/g3/decision.tsv")
rows = list(csv.reader(p.open(encoding="utf-8"), delimiter=chr(9)))
hdr, body = rows[0], rows[1:]
for r in body:
    if r[1] in ROW:
        cls, route, ex, att = ROW[r[1]]
        r[3], r[5], r[6], r[7] = att, cls, route, ex
with p.open("w", encoding="utf-8", newline="\n") as f:
    for r in [hdr] + body:
        f.write("\t".join(r) + "\n")
print("set", sum(1 for r in body if r[1] in ROW))
