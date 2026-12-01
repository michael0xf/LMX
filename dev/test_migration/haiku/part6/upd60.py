import csv
from pathlib import Path
BS = chr(92)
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
upd("g4", "reference_alias.lm3", "A", "-", "-", "значения совпали со значениями из -60: r1 21, r2 33, c1 3, c2 3, m_a 7 (.expected без разбираемых записей)", "PASS")
upd("g5", "reference_state_in_frame.lm3", "B", "правило 9/22 применено (Box, build в DATA области build_case); отказ 4 вместо PASS базы; не локализовано (-60)", "build_case\build()", "не сравнивались", "run 4")
for name, batch in [("reference_int_work.lm3","g4"),("reference_work.lm3","g5"),("received_structure_values.lm3","g4"),("root_occurrence_index.lm3","g5"),("requirement_at_use_ok.lm3","g5"),("slot_fact_growth.lm3","g8")]:
    rows = list(csv.reader((Path("attempts")/batch/"decision.tsv").open(encoding="utf-8"), delimiter=chr(9)))
    cur = next(r for r in rows[1:] if r[1]==name)
    upd(batch, name, "B", "расширенное правило 48 (-60) не применено: нет образца, перевод не сделан; прежняя причина: " + cur[6][:80], cur[7], cur[4], cur[3])
print("set")
