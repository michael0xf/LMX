import csv
from pathlib import Path
BS = chr(92)
def fix(s):
    return s.replace("%B%", BS)
ROW = {
 "struct_launch_given.lm3": ("g8", "B", "ответ 3 совпал с базой; контроль не построен, C не выставлена (-59)", "-", "run 3", "не сравнивались"),
 "struct_launch_method.lm3": ("g8", "B", fix("правило 18: launch метода с DATA вызова; база PASS, попытка 3; значения расходятся (2 совпали, 2 нет) (-59)"), "-", "run 3", "расходятся (SAME 2, DIFF 2)"),
 "struct_launch_operand_root.lm3": ("g9", "B", fix("правило 18: main%B%data%B%S%B%k в корне (DATA launch); база 5, попытка 3 (-59)"), fix("int: after main%B%data%B%S%B%k"), "run 3", "совпали (без записей)"),
 "sub_calls.lm3": ("g9", "B", fix("правило 18: add%B%data%B%sum — DATA sub; база 5, попытка 3 (-59)"), fix("int: first add%B%data%B%sum"), "run 3", "совпали (SAME 1)"),
 "sub_error.lm3": ("g9", "B", fix("правило 18: fails%B%data%B%count — DATA sub как значение; база 6, попытка 3 (-59)"), fix("seen := fails%B%data%B%count"), "run 3", "совпали (без записей)"),
 "trailer_return_fn_data.lm3": ("g9", "B", fix("правило 18: data%B%value := data%B%value + 1 в fn (DATA вызова); база PASS, попытка 5 (-59)"), fix("data%B%value := data%B%value + 1"), "run 5", "расходятся (DIFF 2)"),
 "typeof.lm3": ("g9", "B", fix("правило 18/16: typeof(main%B%data%B%Box) — DATA main как тип; ошибка сборки 2; база PASS (-59)"), fix("int: t_box typeof(main%B%data%B%Box)"), "build 2", "расходятся (DIFF 1)"),
 "uninit_reference_merge.lm3": ("g9", "B", fix("правило 18: ran data%B%calls — DATA sub; база 5, попытка 3 (-59)"), fix("int: ran data%B%calls"), "run 3", "расходятся (SAME 1, DIFF 1)"),
 "uninit_reference_places.lm3": ("g9", "B", fix("правило 18: @int: p @(data%B%x) — ссылка на DATA sub; база 5, попытка сборка 2 (-59)"), fix("@int: p @(data%B%x)"), "build 2", "совпали (без записей)"),
 "uninit_reference_visibility.lm3": ("g9", "B", fix("правило 18: data%B%before_write := ... в теле sub (DATA sub); база PASS, попытка 4 (-59)"), fix("data%B%before_write := typeof(D[0])"), "run 4", "расходятся (DIFF 2)"),
}
for batch in ["g8", "g9"]:
    p = Path("attempts") / batch / "decision.tsv"
    rows = list(csv.reader(p.open(encoding="utf-8"), delimiter=chr(9)))
    hdr, body = rows[0], rows[1:]
    n = 0
    for r in body:
        if r[1] in ROW and ROW[r[1]][0] == batch:
            _, cls, route, ex, att, vals = ROW[r[1]]
            r[3], r[4], r[5], r[6], r[7] = att, vals, cls, route, ex
            n += 1
    with p.open("w", encoding="utf-8", newline="\n") as f:
        for r in [hdr] + body:
            f.write("\t".join(r) + "\n")
    print(batch, "set", n)
