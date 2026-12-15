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
upd("g8", "slot_atom_lexical.lm3", "A", "-", "-", "значения совпали с .expected: seen 7 (data\seen в теле -> Observed\seen, -59)", "PASS")
SAME3 = "ответ совпал с базой (3); контроль не построен, C не выставлен (-59)"
upd("g8", "slot_atom_copy.lm3", "B", SAME3 + "; правило 23 (copied_number, copied_length, source_length)", "-", "не сравнивались", "run 3")
upd("g8", "slot_atom_replace.lm3", "B", SAME3 + "; правило 23 (first, second, third)", "-", "не сравнивались", "run 3")
upd("g8", "struct_index.lm3", "B", SAME3 + "; правило 23 (многие поля main)", "-", "не сравнивались", "run 3")
upd("g8", "struct_index_admit.lm3", "B", SAME3 + "; main%B%data%B%S%B%j", "-", "не сравнивались", "run 3")
upd("g8", "struct_index_range.lm3", "B", "ответ 7 совпал с базой 7; контроль не построен, C не выставлен (-59)", "-", "не сравнивались", "run 7")
upd("g8", "struct_launch_args.lm3", "B", "ответ 5 совпал с базой 5; контроль не построен, C не выставлен (-59)", "-", "не сравнивались", "run 5")
upd("g7", "self_record_dispatch.lm3", "B", SAME3 + "; main%B%data%B%seen и main%B%data%B%D%B%Step%B%n", "-", "не сравнивались", "run 3")
upd("g7", "selector_colon.lm3", "B", SAME3 + "; data%B%effects в корне", "-", "не сравнивались", "run 3")
print("set")
