import csv
from pathlib import Path
bs = chr(92)
def upd(batch, name, cls, route, ex, att):
    p = Path("attempts") / batch / "decision.tsv"
    rows = list(csv.reader(p.open(encoding="utf-8"), delimiter=chr(9)))
    hdr, body = rows[0], rows[1:]
    hit = False
    for r in body:
        if r[1] == name:
            r[3], r[5], r[6], r[7] = att, cls, route, ex
            hit = True
    assert hit, (batch, name)
    with p.open("w", encoding="utf-8", newline="\n") as f:
        for r in [hdr] + body:
            f.write("\t".join(r) + "\n")
SHADOW = "повторное имя области (f_case дважды): правило 29 затеняет перегрузку; перевод не выбирает нужную (-54); вердикт: "
upd("g6", "select_named_whole.lm3", "B", SHADOW + "exit 0 ok; попытка 4, переименование 5", "f_case повторно (d55/select_named_whole.rn.lm3)", "run answered 4")
upd("g6", "select_opened_value_field.lm3", "B", SHADOW + "exit 0 ok; попытка 4, переименование 4", "f_case повторно", "run answered 4")
upd("g6", "select_nested_carried.lm3", "B", SHADOW + "k_case, h_case, g_case повторно; вердикт exit 0 ok (-54)", "k_case, h_case, g_case повторно", "run answered 5")
upd("g6", "select_nested_inner_ambiguous.lm3", "B", SHADOW + "h_case, g_case повторно; вердикт exit 0 ans3 (отказ 3 ожидается) (-54)", "h_case, g_case повторно", "run answered 5")
upd("g6", "select_opened_name_field.lm3", "B", "вердикт exit 0 ans3 (отказ 3 ожидается); попытка 4, не локализовано (-54)", "не найден", "run answered 4")
upd("g7", "select_w_e_two_decls.lm3", "B", SHADOW + "f_case повторно; вердикт exit 0 ans3 (отказ 3 ожидается); попытка PASS (-54)", "f_case повторно", "PASS")
upd("g7", "select_receiver_sole_ref.lm3", "B", "вердикт exit 1 ans3 (успех ожидается с .expected); попытка 5, не локализовано (-54)", "не найден", "run answered 5")
upd("g7", "select_receiver_two_ref.lm3", "B", "вердикт exit 0 ok (успех); попытка 5, не локализовано (-54)", "не найден", "run answered 5")
upd("g7", "select_required_none.lm3", "B", "вердикт exit 0 ans5 (отказ 5 ожидается); попытка PASS, не локализовано (-54)", "не найден", "PASS")
upd("g7", "select_whole_w.lm3", "B", "вердикт exit 0 ok (успех); попытка 5, не локализовано (-54)", "не найден", "run answered 5")
upd("g7", "selector_collision.lm3", "B", "вердикт exit 0 ok (успех); попытка 3, не локализовано (-54)", "не найден", "run answered 3")
upd("g9", "trailer_return_fn_structure_type.lm3", "B", "вердикт exit 0 ok (успех); попытка 5, не локализовано (-54)", "не найден", "run answered 5")
print("updated")
