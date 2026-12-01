"""Writes receipt-35.md for SONNET-HAIKU-TESTMIG-20261129-31/32 with SHA-256 of the batch 31 drafts and scripts.

Outcome per source of the 58 (C = draft prepared, B = class B with the cause). Read-only except the receipt itself.
Usage: python -I -B make_receipt31.py
"""
import hashlib
from pathlib import Path

HERE = Path(__file__).resolve().parent
HAIKU = HERE.parent
DRAFTS = HAIKU / "batches" / "s2"
RECEIPT = HAIKU / "receipt-35.md"

ROWS = [
    # runs (21): from batches 01/02/06 of part 5 and batch s1 (receipt-30)
    ("bits/bit_values", "C", "черновик s1; прогон FAIL 4 (run-306), битовые операторы не исполняются"),
    ("cdoor/c_call_one_actual", "C", "черновик s1; не прогоняется: скалярные ссылки после правила 12"),
    ("cdoor/define_struct_tm", "C", "черновик s1; не прогоняется: define:"),
    ("cdoor/clock_machine", "B", "машина cdoor, класс B по правилу 30 (Q-P5-2)"),
    ("cdoor/deadline_machine", "B", "машина cdoor, класс B по правилу 30 (Q-P5-2)"),
    ("cdoor/schedule_machine", "B", "машина cdoor, класс B по правилу 30 (Q-P5-2)"),
    ("os/os_bodies", "C", "черновик s1; не прогоняется: os:"),
    ("os/os_callable_result", "B", "callable формал/результат, правила 32 и 38 (Q17)"),
    ("os/os_implements", "C", "черновик s1; не прогоняется: os:"),
    ("os/os_requirements", "B", "callable формал, правила 32 и 38 (Q17)"),
    ("os/os_select_only", "C", "черновик s1; не прогоняется: os:"),
    ("os/os_signatures_differ", "C", "черновик s1; не прогоняется: os:"),
    ("os/os_throws", "C", "черновик s1; не прогоняется: os:"),
    ("os/os_unselected_invalid", "C", "черновик s1; не прогоняется: os: и define:"),
    ("os/os_walk_values", "C", "черновик s1; не прогоняется: os:"),
    ("os/unit_os_prologue", "C", "черновик s1; не прогоняется: os: (класс A, Q-P5-3)"),
    ("rr2/unit_rr2_qualified_merge_callable", "B", "callable, правила 32, 38 (Q17, Q22)"),
    ("rr2/unit_rr2_qualified_merge_immutable", "B", "класс B по S1 (слияние с immutable)"),
    ("sha/sha256_vectors", "C", "черновик s1; прогон FAIL 3 (run-307): внешний sha256_bytes, O-3"),
    ("suite/entry_large", "C", "черновик s1; прогон PASS, выход 1011 (run-308)"),
    ("suite/entry_negative", "C", "черновик s1; прогон PASS, выход -12 (run-309)"),
    # refuses (9)
    ("os/os_item_refused", "C", "черновик s2; позиция 4:9 совпала; отказ на фазе translate здесь не проверен"),
    ("os/os_implements_refused", "B", "позиция: реестр 21:23 (tests/l2/suite: 21:30); вызов переписан, строка не найдена"),
    ("os/os_unknown_name_refused", "B", "позиция 6:21 -> 8:25 (сдвиг переноса); строка реестра не совпадает"),
    ("os/os_duplicate_refused", "B", "позиция 8:9 (заголовок fn) переписана в область; строки нет в черновике"),
    ("os/os_branch_head_refused", "B", "позиция 7:5 -> 10:5 (сдвиг переноса)"),
    ("os/os_branch_twice_refused", "B", "позиция 7:5; строка win: встречается дважды, точная позиция не определена"),
    ("os/os_second_block_refused", "B", "позиция 12:1; строка os: встречается дважды, точная позиция не определена"),
    ("bits/bit_reference_refused", "B", "позиция 3:5 -> 6:9 (сдвиг переноса); не прогоняется: битовые операторы"),
    ("bits/bit_mixed_refused", "B", "позиция 5:9 -> 7:13 (сдвиг переноса); не прогоняется: битовые операторы"),
    # links (5)
    ("lib/lib_owner", "B", "callable формал (nullary), правила 32 и 38; связка LIBS не прогоняется run_texts"),
    ("lib/lib_a", "B", "node в библиотеке, правило 21: путь не определён; связка не прогоняется"),
    ("lib/lib_b", "B", "node в библиотеке, правило 21: путь не определён; связка не прогоняется"),
    ("lib/lib_c", "B", "node в библиотеке, правило 21: путь не определён; связка не прогоняется"),
    ("lib/lib_m", "B", "callable формал (unary), правила 32 и 38"),
    # native (1)
    ("native_closure_values", "B", "predef: машинный модуль (правило 30), callable; строки ожидания нет"),
    # twins: os side (11 incl. callable)
    ("os_twins/callable_value_os", "B", "callable формал, правила 32 и 38 (Q17, Q18)"),
    ("os_twins/calls_unit_below_os", "B", "node (правило 21), не прогоняется: os:"),
    ("os_twins/forward_header_os", "C", "черновик s2; не прогоняется: os:"),
    ("os_twins/hidden_input_os", "C", "черновик s2; не прогоняется: os:"),
    ("os_twins/method_above_os", "B", "ранний вызов os_twice_case выше объявления (правила 37, 39), порядок не меняется"),
    ("os_twins/named_call_below_os", "B", "node (правило 21), не прогоняется: os:"),
    ("os_twins/recursion_os", "C", "черновик s2; не прогоняется: os:"),
    ("os_twins/root_colon_above_os", "B", "node (правило 21), не прогоняется: os:"),
    ("os_twins/root_path_read_os", "C", "черновик s2; не прогоняется: os:"),
    ("os_twins/root_vertical_above_os", "B", "node (правило 21), не прогоняется: os:"),
    ("os_twins/sub_call_os", "C", "правило 16: Observed\hits; не прогоняется: os:; ожидание win 7, default 9 (правило 46)"),
    # twins: unit side (11 incl. callable)
    ("os_twins/callable_value_unit", "B", "callable формал и вызов placed(os_note 3), правила 32 и 38"),
    ("os_twins/calls_unit_below_unit", "B", "регрессия: exit 3 (база PASS); node из перенесённого тела (правило 25)"),
    ("os_twins/forward_header_unit", "C", "черновик s2; прогон PASS (exit 7)"),
    ("os_twins/hidden_input_unit", "C", "черновик s2; прогон PASS (exit 7)"),
    ("os_twins/method_above_unit", "B", "ранний вызов os_twice_case выше объявления (правила 37, 39); прогон был PASS, до приёмки -33"),
    ("os_twins/named_call_below_unit", "B", "база даёт exit 3 без переноса; не проходит ни в базе, ни в черновике"),
    ("os_twins/recursion_unit", "C", "черновик s2; прогон PASS (exit 7)"),
    ("os_twins/root_colon_above_unit", "B", "регрессия: exit 3 (база PASS); node из перенесённого тела (правило 25)"),
    ("os_twins/root_path_read_unit", "C", "черновик s2; прогон PASS (exit 7); корневое объявление с вызовом, правило 44"),
    ("os_twins/root_vertical_above_unit", "B", "регрессия: exit 3 (база PASS); node из перенесённого тела (правило 25)"),
    ("os_twins/sub_call_unit", "C", "правило 16: Observed\hits (named record); прогон PASS exit 7 (база PASS 7)"),
]

DRAFT_FILES = sorted(DRAFTS.rglob("*.lm2"))
SCRIPTS = [HERE / "convert_s2.py", HERE / "accept_s2.py", HERE / "make_receipt35.py"]


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


ROUTES = {
    "cdoor/clock_machine": [("машина (predef)", "30")],
    "cdoor/deadline_machine": [("машина (predef)", "30")],
    "cdoor/schedule_machine": [("машина (predef)", "30")],
    "os/os_callable_result": [("callable", "32, 38; Q17")],
    "os/os_requirements": [("callable", "32, 38; Q17")],
    "rr2/unit_rr2_qualified_merge_callable": [("callable", "32, 38; Q17, Q22")],
    "rr2/unit_rr2_qualified_merge_immutable": [("S1 (ожидание карточки)", "без номера")],
    "os/os_implements_refused": [("позиция отказа", "C; Q-P5-5")],
    "os/os_unknown_name_refused": [("позиция отказа", "C")],
    "os/os_duplicate_refused": [("позиция отказа", "C")],
    "os/os_branch_head_refused": [("позиция отказа", "C")],
    "os/os_branch_twice_refused": [("позиция отказа", "C")],
    "os/os_second_block_refused": [("позиция отказа", "C")],
    "bits/bit_reference_refused": [("позиция отказа", "C")],
    "bits/bit_mixed_refused": [("позиция отказа", "C")],
    "lib/lib_owner": [("callable", "32, 38")],
    "lib/lib_a": [("node", "21")],
    "lib/lib_b": [("node", "21")],
    "lib/lib_c": [("node", "21")],
    "lib/lib_m": [("callable", "32, 38")],
    "native_closure_values": [("машина (predef)", "30")],
    "os_twins/callable_value_os": [("callable", "32, 38; Q17, Q18")],
    "os_twins/calls_unit_below_os": [("ранний вызов", "37, 39"), ("node", "21")],
    "os_twins/named_call_below_os": [("ранний вызов", "37, 39"), ("node", "21")],
    "os_twins/root_colon_above_os": [("ранний вызов", "37, 39"), ("node", "21")],
    "os_twins/root_vertical_above_os": [("ранний вызов", "37, 39"), ("node", "21")],
    "os_twins/callable_value_unit": [("callable", "32, 38; Q18")],
    "os_twins/calls_unit_below_unit": [("ранний вызов", "37, 39"), ("node", "21, 25")],
    "os_twins/named_call_below_unit": [("ранний вызов", "37, 39"), ("база без переноса", "без номера")],
    "os_twins/root_colon_above_unit": [("ранний вызов", "37, 39"), ("node", "21, 25")],
    "os_twins/root_vertical_above_unit": [("ранний вызов", "37, 39"), ("node", "21, 25")],
    "os_twins/method_above_os": [("ранний вызов", "37, 39")],
    "os_twins/method_above_unit": [("ранний вызов", "37, 39")],
}


def route_table(rows):
    b = [r for r in rows if r[1] == "B"]
    assert set(ROUTES) == {r[0] for r in b}, (set(ROUTES) ^ {r[0] for r in b})
    lines = ["## Таблица: строка, класс B, причины по маршрутам (номер правила)", "",
             "| строка | класс | маршрут (первый) | правило | прочие маршруты |", "| --- | --- | --- | --- | --- |"]
    for src, _, _ in b:
        rs = ROUTES[src]
        first, rule = rs[0]
        others = "; ".join(f"{m} ({n})" for m, n in rs[1:]) or "—"
        lines.append(f"| {src} | B | {first} | {rule} | {others} |")
    lines += ["", "## Сводка: сколько строк класса B открывает каждый маршрут", "",
              "| маршрут | строк B (любой причиной) | номер правила |", "| --- | --- | --- |"]
    cats = {}
    for src in ROUTES:
        for m, n in ROUTES[src]:
            key = m.split(" (")[0]
            cats.setdefault(key, [set(), set()])
            cats[key][0].add(src)
            cats[key][1].update(x.strip() for x in n.split(";")[0].split(",") if x.strip())
    for key, (s, ns) in sorted(cats.items(), key=lambda kv: -len(kv[1][0])):
        lines.append(f"| {key} | {len(s)} | {', '.join(sorted(ns))} |")
    lines.append("")
    lines.append(f"Всего строк класса B: {len(b)}; класса C: {sum(1 for r in rows if r[1] == 'C')}.")
    lines.append("")
    return lines


def main():
    c = [r for r in ROWS if r[1] == "C"]
    b = [r for r in ROWS if r[1] == "B"]
    assert len(ROWS) == 58, len(ROWS)
    lines = [
        "# Расписка Haiku: партия -35 (SONNET-HAIKU-TESTMIG-20261129-35): sub_call_os по правилу 16, таблица причин B",
        "",
        "Итог по 58 исходникам владельца sonnet: черновик C - " + str(len(c)) + ", класс B с причиной - " + str(len(b)) + ".",
        "Изменения относительно расписки -31: method_above_os и method_above_unit C -> B (ранний вызов); sub_call_unit B -> C (правило 16). Строки списков не менялись.",
        "Файлы вне haiku не менялись, коммитов нет.",
        "",
        "## Правила 44-45 (e7172b03b)",
        "",
        "Классы строк не изменились. Корневое объявление с вызовом есть в calls_unit_below_unit (строка 14, вызов os_run),",
        "root_path_read_unit (строка 7, PASS) и callable_value_unit (строка 15, класс B по callable). Вызов переписан по правилу 6",
        "как area\\name(...) в тех же местах, что и в проходящем root_path_read_unit. calls_unit_below_unit остаётся B по",
        "правилу 25 (node из перенесённого тела пишет корневое поле hits). named_call_below_unit и calls_unit_below_unit вызывают",
        "функции, объявленные ниже; база named_call_below_unit даёт exit 3 без переноса, порядок выбора по правилу 45 этот",
        "результат не меняет: класс B с причиной базы.",
        "",
        "## Приёмка (accept_s2.py, 32 черновика)",
        "",
        "- F формалы первыми: 32 из 32. D объявление до использования: 32 из 32. C число вызовов прежних fn: 32 из 32.",
        "- O старые формы: 32 из 32 (fn:, sub:, sendMessage, receiveMessage, @: имя Тип вне областей не остались).",
        "- Разбор check_texts: 36 из 36 до удаления четырёх callable-черновиков (lib_m, lib_owner, callable_value_os/unit).",
        "- node в черновиках: количество совпадает с базой; пересчёт по правилу 21 отмечен в классе каждой строки.",
        "- private: в 58 базовых текстах 0 вхождений (поиск по самим файлам).",
        "",
        "## Раннее использование области выше её объявления (поиск -33 по всем текстам s2)",
        "",
        "- Поиск по строке имени области и по неквалифицированному вызову имени выше его объявления: 10 текстов.",
        "  method_above_os, method_above_unit (os_twice); calls_unit_below_os, calls_unit_below_unit (helper);",
        "  named_call_below_os, named_call_below_unit, root_colon_above_os, root_colon_above_unit,",
        "  root_vertical_above_os, root_vertical_above_unit (os_bump). Класс B по правилам 37 и 39, порядок не меняется.",
        "",
        "## Правило 16 (sub_call_unit)",
        "",
        "- Состояние вынесено в именованную запись @: Observed (int: hits 0) в DATA; запись и чтение явным путём Observed\hits.",
        "- Ожидание по правилам 46 и 16: два вызова os_tick пишут Observed\hits как элемент массива, count() = 2, выход 2 + 5 = 7.",
        "- Прогон: run_texts --exit 7, журнал build2/test_migration/run-360: 42 проверки, без ошибок (PASS).",
        "- База sub_call_unit даёт PASS (exit 7): журнал run-351.",
        "- Правило 16 применено только к sub_call_unit. Три других регрессии по node (calls_unit_below_unit, root_colon_above_unit,",
        "  root_vertical_above_unit) содержат вызов выше объявления; класс B остаётся по правилам 37 и 39 независимо от node.",
        "",
        "## Прогоны unit-близнецов с exit 7 (журналы run-337..346, run-360)",
        "",
        "- PASS: forward_header_unit (338), hidden_input_unit (339), recursion_unit (342), root_path_read_unit (344),",
        "  sub_call_unit (run-360, после правила 16).",
        "- method_above_unit (340): PASS, но класс B по правилам 37 и 39 (ранний вызов os_twice); прогон не засчитан.",
        "- FAIL exit 3: calls_unit_below_unit (337), named_call_below_unit (341), root_colon_above_unit (343),",
        "  root_vertical_above_unit (345). База: calls_unit_below_unit, root_colon_above_unit, root_vertical_above_unit PASS;",
        "  named_call_below_unit exit 3 и в базе.",
        "- Os-близнецы и refuses не прогонялись: os: не исполняется интерпретатором; отказы translate здесь недоступны.",
        "- os_item_refused: причину проверить нечем, translate недоступен; позиция 4:9 сохранена, класс C с этой пометкой.",
        "",
        "## Правило 46 (три общих правила плана v3)",
        "",
        "- Ожидания выведены из правила: DATA вызова — parent цели; namespace вводит имена по объявлениям; физический слот",
        "  пишут как элемент массива без проверки смысла. Сверка с прогонами выше. Конкретное противоречие с этими правилами:",
        "  на физическом слоте есть проверка формы модификатора (lmx_graph.lm2:2497-2498 и 1942-1943: операндов != 1, код 2);",
        "  она уже записана в каталоге const-write-guards как класс К. Остальное в расписке противоречий не выявило.",
        "",
        "## Итог по 58 исходникам",
        "",
        "| исходник | класс | причина или примечание |",
        "| --- | --- | --- |",
    ]
    for src, cls, note in ROWS:
        lines.append(f"| {src} | {cls} | {note} |")
    lines += [
        "",
        *route_table(ROWS),
        "## Хэши (SHA-256)",
        "",
    ]
    for p in DRAFT_FILES:
        rel = p.relative_to(HAIKU).as_posix()
        lines.append(f"- {sha(p)}  {rel}")
    for p in SCRIPTS:
        lines.append(f"- {sha(p)}  {p.relative_to(HAIKU).as_posix()}")
    text = "\n".join(lines) + "\n"
    RECEIPT.write_text(text, encoding="utf-8", newline="\n")
    print("receipt", RECEIPT.name, "C", len(c), "B", len(b), "drafts", len(DRAFT_FILES))
    print("receipt sha256", sha(RECEIPT))


if __name__ == "__main__":
    main()
