import csv
from pathlib import Path
path = Path("attempts/g8/decision.tsv")
rows = list(csv.reader(path.open(encoding="utf-8"), delimiter="\t"))
hdr, body = rows[0], rows[1:]
upd = {
 "slot_atom_rhs.lm3": ("B", "код 3 не локализован: удаление корневых путевых записей, дубля calls и объявления Holder ответа не меняет (открытый вопрос)", "не найден"),
 "slot_bounds_rhs_refused.lm3": ("B", "правило 22: путевая запись в корне Holder\Slots[1] := … (код вне тела) даёт 3; без неё PASS (контроль slot_bounds_rhs_refused.nohold.lm3); в теле main PASS, граница не наблюдается", "строка 11: Holder\Slots[1] := merge(Holder\Choices[rhs_case\rhs()])"),
 "slot_typed_refused.lm3": ("B", "правило 18: индексная запись State\Typed[0] := @j в теле main даёт 3 (проверено по отдельности; State\B тоже 3); корневые записи тоже 3", "в теле: State\Typed[0] := @j (файл slot_typed_refused.only_addr.lm3)"),
}
for r in body:
    if r[1] in upd:
        cls, route, example = upd[r[1]]
        r[5], r[6], r[7] = cls, route, example
path_out = path
with path_out.open("w", encoding="utf-8", newline="\n") as f:
    for r in [hdr] + body:
        f.write("\t".join(r) + "\n")
print("g8 rows updated")
PY
