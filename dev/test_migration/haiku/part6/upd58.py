import csv
from pathlib import Path
BS = chr(92)
def fix(s):
    return s.replace("%B%", BS)
ROW = {
 "point_fields.lm3": ("A", "-", "-", "run answered 3", "проверял: перестановка аргументов (Reordered), значение по умолчанию (OnlyUsed), вложенный bump, формал @: p Point; осталось: значения совпали с .expected (58: порядок образца)"),
 "point_take.lm3": ("A", "-", "-", "PASS", "проверял: take(Point, 1) пишет r в Observed; осталось: значения совпали с .expected (y 0, x 0)"),
 "point_missing.lm3": ("C", fix("контроль point_missing.control.lm3 (Candidate с полем y) PASS; отказ 4 — отсутствует поле y (база 4)"), "Candidate с одним x", "run answered 4", None),
 "point_required.lm3": ("C", fix("контроль point_required.control.lm3 (take(Point, 1)) PASS; отказ 5 — не передан q (база 5)"), "take(Point)", "run answered 5", None),
 "place_reference_launch.lm3": ("B", fix("правило 18: q(data := D) — DATA вызова подставляется фактическим аргументом (тест проверяет подстановку, -58)"), fix("q(data := D) в теле f"), "run answered 3", None),
 "place_missing_selector_reached.lm3": ("B", fix("правило 18: named-актуал v := data%B%other — подстановка DATA родителя (-58)"), fix("p(v := data%B%other)"), "run answered 3", None),
 "place_reference_unknown.lm3": ("B", fix("правило 18: named-актуал v := data%B%other (-58)"), fix("p(v := data%B%other)"), "run answered 3", None),
 "post_loop.lm3": ("B", fix("правило 18: condition%B%data%B%calls и RepeatOwn%B%data%B%x читают DATA вызова (-58)"), fix("own_before := RepeatOwn%B%data%B%x"), "build answered 2", None),
 "physical_reference_records.lm3": ("B", fix("правило 18/23: DATA вызова читается в теле (%B%(data%B%ip), data%B%p%B%v) (-58)"), fix("first_i := %B%(data%B%ip)"), "run answered 4", None),
 "received_assignment_snapshots.lm3": ("B", fix("правило 18: State%B%data%B%k — DATA вызываемой State подставляется (-58)"), fix("State%B%data%B%k := 5"), "run answered 5", None),
}
p = Path("attempts/g3/decision.tsv")
rows = list(csv.reader(p.open(encoding="utf-8"), delimiter=chr(9)))
hdr, body = rows[0], rows[1:]
for r in body:
    if r[1] in ROW:
        cls, route, ex, att, note = ROW[r[1]]
        r[3], r[5], r[6], r[7] = att, cls, route, ex
        if note:
            r[4] = note
with p.open("w", encoding="utf-8", newline="\n") as f:
    for r in [hdr] + body:
        f.write("\t".join(r) + "\n")
print("set", sum(1 for r in body if r[1] in ROW))
