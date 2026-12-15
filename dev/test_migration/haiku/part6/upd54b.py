import csv
from pathlib import Path
bs = chr(92)
def upd(batch, name, cls, route, ex, values, att):
    p = Path("attempts") / batch / "decision.tsv"
    rows = list(csv.reader(p.open(encoding="utf-8"), delimiter=chr(9)))
    hdr, body = rows[0], rows[1:]
    for r in body:
        if r[1] == name:
            r[3], r[4], r[5], r[6], r[7] = att, values, cls, route, ex
    with p.open("w", encoding="utf-8", newline="\n") as f:
        for r in [hdr] + body:
            f.write("\t".join(r) + "\n")
upd("g3", "physical_reference_int_refused.lm3", "B",
    "вопрос к набору: перевод даёт отказ 4 (как в комментарии базы; база 3 из-за старой формы); дамп совпадает с .expected (before 1, after 0, calls 0); вердикт exit 1 ans3 (-54/-55)",
    "Bad" + bs + "Types() при @int: p (d55/phys_int.lm3)", "run answered 4", "дамп совпадает с .expected", "run 4")
upd("g3", "physical_reference_structure_refused.lm3", "B",
    "вопрос к набору: перевод даёт отказ 3 (как база и вердикт); дамп совпадает с .expected (before 1, after 0, touches 1, p_checked 1, s 99); решение о ожидании набора",
    "Bad" + bs + "Types() при @A: s (d55/phys_struct.lm3)", "run answered 3", "дамп совпадает с .expected", "run 3")
upd("g7", "select_required_hidden.lm3", "A",
    "-", "-", "значения совпали с .expected: seen 5 (второй f переименован в f2_case, правило 29)", "PASS")
print("set")
