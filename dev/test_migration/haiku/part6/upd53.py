import csv
from pathlib import Path
bs = chr(92)
RB = "ограничение: "
upd = {
 "g3": {"path_write_native_level2.lm2": ("B", "ограничение интерпретатора: присваивание адреса в ссылочное поле записи через путь (Source" + bs + "p := @(Target" + bs + "y)) даёт 3; объявление @int: p @Target" + bs + "y в записи проходит (d53/ref_decl_record.min.lm3); старая база PASS", "Source" + bs + "p := @(Target" + bs + "y) в main (d53/loc/m1.lm3)")},
 "g4": {"receiver_code_refused.lm3": ("A", "значения совпали с .expected: база 3 — старая форма; перевод проходит (-53)", "-"),
        "receiver_data_refused.lm3": ("A", "значения совпали с .expected: база 3 — старая форма; перевод проходит (-53)", "-")},
 "g5": {"root_callable_before_line.lm3": ("B", "раннее обращение из R0 (-51): P_case объявлен ниже вызова int: got P_case" + bs + "P(); при переносе области выше вызова PASS (d53/root_callable_above.check.lm3)", "int: got P_case" + bs + "P() выше @: P_case"),
        "saved_address.lm3": ("B", "ограничение: корневое объявление ссылочного места @int: p (с @i или 0) даёт 3; в записи R проходит (d53/ref_decl_record.min.lm3); база PASS со старой формой @: p int @i", "@int: p 0 в корне (d53/ref_decl_root.min.lm3)"),
        "scan_callable_below_call.lm3": ("B", "раннее обращение внутри main (-51): later_case объявлен ниже вызова; при переносе выше PASS (d53/scan_callable_above.check.lm3)", "a later_case" + bs + "later() выше @: later_case"),
        "scan_free_name_address_assigned.lm3": ("B", "ограничение: ссылочное место @int: p в CODE области (3) и чтение " + bs + "p; как saved_address", "@int: p в CODE функции"),
        "scan_free_name_address_first_use.lm3": ("B", "ограничение: @int: p @x в CODE функции (3); как saved_address", "@int: p @x в CODE функции")},
 "g6": {"select_both_one_decl.lm3": ("B", "перевод правила 12 исправлен (S(@A: s; @B: t)); код 5 остаётся, не локализован (старая база 3)", "не найден"),
        "select_both_one_field.lm3": ("B", "перевод правила 12 исправлен (S(@A: s)); код 5 остаётся, не локализован (старая база 3)", "не найден")},
}
for b, items in upd.items():
    p = Path("attempts") / b / "decision.tsv"
    rows = list(csv.reader(p.open(encoding="utf-8"), delimiter=chr(9)))
    hdr, body = rows[0], rows[1:]
    for r in body:
        if r[1] in items:
            cls, route, ex = items[r[1]]
            r[5], r[6], r[7] = cls, route, ex
    with p.open("w", encoding="utf-8", newline="\n") as f:
        for r in [hdr] + body:
            f.write("\t".join(r) + "\n")
    print(b, "updated", len(items))
