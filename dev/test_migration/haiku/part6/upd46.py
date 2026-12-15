import csv
from pathlib import Path
p = Path("attempts/g8/decision.tsv")
rows = list(csv.reader(p.open(encoding="utf-8"), delimiter="\t"))
hdr, body = rows[0], rows[1:]
upd = {
 "struct_actual_default_suppressed.lm3": ("run 3", "PASS", "значения совпали (.expected)", "A", "-", "-"),
 "struct_actual_named_data.lm3": ("run 3", "PASS", "значения совпали (.expected)", "A", "-", "-"),
 "struct_launch_literal.lm3": ("run 3", "PASS", "значения совпали (.expected)", "A", "-", "-"),
 "struct_actual_declaration.lm3": ("run 3", "run 4", "код 4 как в комментарии; контроль PASS", "B",
     "правило 9/27: именованная Structure переписана под R0; декларация в фактическом аргументе даёт отказ 4 (контроль с значением PASS)",
     "Sum\add(int: b bump_case\bump()) (контроль: Sum\add(7) проходит)"),
 "struct_actual_named_unknown_refused.lm3": ("run 3", "run 5", "код 5 как в комментарии; контроль PASS", "B",
     "правило 9/27: именованный фактический аргумент data без входа даёт отказ 5 (контроль с x проходит)",
     "Step\add(data := bump_case\bump()) (контроль: имя x проходит)"),
 "slot_atom_rhs.lm3": ("run 3", "run 3", "нет .expected", "B",
     "правило 18: индексная запись в слот Structure (Holder\Slots[0] := …) даёт 3; без неё PASS",
     "slot_atom_rhs.min_nomerge.lm3: @: Holder (A(int: value 1); Choices((int: value 7)); Slots(A)) и Holder\Slots[0] := Holder\Choices[0] в main; база slot_atom_rhs.lm3"),
}
for r in body:
    if r[1] in upd:
        base, att, vals, cls, route, ex = upd[r[1]]
        r[2], r[3], r[4], r[5], r[6], r[7] = base, att, vals, cls, route, ex
with p.open("w", encoding="utf-8", newline="\n") as f:
    for r in [hdr] + body:
        f.write("\t".join(r) + "\n")
print("g8 decisions for struct rows and slot_atom_rhs set")
