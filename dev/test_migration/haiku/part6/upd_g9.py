import csv
from pathlib import Path
p = Path("attempts/g9/decision.tsv")
rows = list(csv.reader(p.open(encoding="utf-8"), delimiter="\t"))
hdr, body = rows[0], rows[1:]
upd = {
 "trailer_return_fn_body.lm3": ("A", "-", "-", "значения совпали (.expected); концевой return перенесён в конец тела"),
 "trailer_return_fn_empty.lm3": ("A", "-", "-", "значения совпали (.expected); корневой return перенесён в тело add_terminal"),
 "struct_launch_operand.lm3": ("C", "контроль struct_launch_operand.control.lm3 (int: r 3 вместо launch в операнде) PASS; отказ 5 из-за launch без результата", "int: r S() в теле main"),
 "sub_void_value.lm3": ("C", "контроль sub_void_value.control.lm3 (effect() вместо sink()) PASS; отказ 5 из-за sub без значения как фактического аргумента", "int: wrong sink_case\sink(effect_case\effect())"),
 "uninit_reference_wrong.lm3": ("C", "контроль uninit_reference_wrong.control.lm3 (вызов take удалён) PASS; пара @int: p и фактический аргумент даёт 4 (контроль с адресом @before тоже 4; контроль со значением в формале PASS)", "take_case\take(p := Wrong) при @int: p"),
 "trailer_return_fn_structure_type.lm3": ("B", "код 5 после переноса концевого return в тело остаётся; не локализован (формал int(x) и строка int: в области)", "не локализован"),
}
for r in body:
    if r[1] in upd:
        cls, route, example = upd[r[1]][0], upd[r[1]][1], upd[r[1]][2]
        if cls == "A":
            r[3], r[4], r[5], r[6], r[7] = r[3], "значения совпали (.expected)", "A", "-", "-"
        else:
            r[5], r[6], r[7] = cls, route, example
    elif r[5] == "B" and "data" in r[6]:
        r[6] = "старая форма data\ или main\data\ не переписана (правило 18): переписывание открыто"
with p.open("w", encoding="utf-8", newline="\n") as f:
    for r in [hdr] + body:
        f.write("\t".join(r) + "\n")
print("g9 decisions set")
