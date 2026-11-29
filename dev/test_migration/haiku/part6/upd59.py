import csv
from pathlib import Path
BS = chr(92)
def fix(s):
    return s.replace("%B%", BS)
ROW = {
 "received_structure_values.lm3": ("B", fix("правило 18: Own%B%data%B%held, call(D; Code) — DATA вызова и group-роли; значения расходятся с .expected (-59)"), "call(D; Code)", "run 3"),
 "reference_alias.lm3": ("B", fix("правило 18: f1%B%data%B%calls и h%B%data%B%calls — DATA вызываемого читается; база PASS, попытка 3 (-59)"), fix("c1 := f1%B%data%B%calls"), "run 3"),
 "reference_int_work.lm3": ("B", fix("правило 18: @(data%B%x) — DATA sub как место ссылки; база 3, попытка 4 (-59)"), fix("q := @(data%B%y)"), "run 4"),
 "reference_model_refused.lm3": ("B", fix("правило 18: call(data; F) — DATA вызова как фактический аргумент; база 5, попытка 3 (-59)"), fix("call(data; F)"), "run 3"),
 "reference_state_in_frame.lm3": ("B", "правило 9/22: прежние записи Box:, sub: build (корень) не переписаны; ответ build 2, база PASS (-59)", "Box: в sub build", "build 2"),
 "reference_work.lm3": ("B", fix("правило 18: main%B%data%B%pending := main%B%data%B%A из sub reset (DATA main пишется извне); ответы совпадают (3), значения не сверяются (-59)"), fix("main%B%data%B%pending := main%B%data%B%A"), "run 3"),
 "requirement_at_use_ok.lm3": ("B", fix("правило 18: C(data%B%entered := 1; ...; data%B%x := x) — DATA вызова пишется из тела; база PASS, попытка 3 (-59)"), fix("data%B%entered := 1"), "run 3"),
 "requirement_at_use_refused.lm3": ("B", fix("правило 18: то же, DATA вызова пишется из тела; ответы совпадают (4) (-59)"), fix("data%B%x := x"), "run 4"),
 "root_computed_namespace.lm3": ("B", fix("PASS и значения совпали с .expected, но старые формы остаются: name:, args:, data:, code:, make%B%data%B%calls — не A (правило 1–3, 18) (-59)"), fix("make%B%data%B%calls"), "PASS"),
 "root_occurrence_index.lm3": ("B", fix("правило 18: @: shared data[0] и data%B%[1]x — индексированный DATA; база PASS, попытка 3, значения расходятся (-59)"), fix("int: seen data%B%[1]x"), "run 3"),
}
p = Path("attempts/g5/decision.tsv")
rows = list(csv.reader(p.open(encoding="utf-8"), delimiter=chr(9)))
hdr, body = rows[0], rows[1:]
done = 0
for r in body:
    if r[1] in ROW:
        cls, route, ex, att = ROW[r[1]]
        r[3], r[5], r[6], r[7] = att, cls, route, ex
        done += 1
with p.open("w", encoding="utf-8", newline="\n") as f:
    for r in [hdr] + body:
        f.write("\t".join(r) + "\n")
print("g5 set", done)
