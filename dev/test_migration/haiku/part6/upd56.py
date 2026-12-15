import csv, os
from pathlib import Path
bs = chr(92)
HIST = "история: перегрузка по сигнатуре под одним именем снята (правило 29, -56): тест выбора между объявлениями f не переписывается переименованием; черновик удалён"
def upd(batch, name, cls, route, ex, values, att):
    p = Path("attempts") / batch / "decision.tsv"
    rows = list(csv.reader(p.open(encoding="utf-8"), delimiter=chr(9)))
    hdr, body = rows[0], rows[1:]
    hit = False
    for r in body:
        if r[1] == name:
            r[3], r[4], r[5], r[6], r[7] = att, values, cls, route, ex
            hit = True
    assert hit, (batch, name)
    with p.open("w", encoding="utf-8", newline="\n") as f:
        for r in [hdr] + body:
            f.write("\t".join(r) + "\n")
upd("g3", "physical_reference_int_refused.lm3", "B",
    "код 4 совпадает с pin (graph-full: 1 1 4) и с комментарием базы; контроль не найден (варианты Bad @int: p 99 дают 3, @int: q @Bad" + bs + "p дают 4); дамп = .expected (-56)",
    "Types: @int: p (d55/phys_int.lm3)", "дамп совпадает с .expected", "run answered 4")
upd("g3", "physical_reference_structure_refused.lm3", "B",
    "ответ 3 против pin 4 (graph-full: 1 1 4); дамп = .expected (before 1, after 0, touches 1, p_checked 1, s 99) -- B (-56)",
    "Bad" + bs + "Types() при @A: s (d55/phys_struct.lm3)", "дамп совпадает с .expected", "run answered 3")
hist = [("g7", "select_required_hidden.lm3"), ("g6", "select_named_whole.lm3"), ("g6", "select_nested_carried.lm3"),
        ("g6", "select_nested_inner_ambiguous.lm3"), ("g6", "select_opened_value_field.lm3"), ("g7", "select_w_e_two_decls.lm3")]
for b, n in hist:
    upd(b, n, "D", HIST, "-", "история", "история (черновик удалён)")
    d = Path("attempts") / b / n
    if d.exists():
        os.remove(d)
        print("removed draft", b, n)
print("g3 and history rows set")
