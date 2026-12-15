"""Writes receipt-31.md for SONNET-HAIKU-TESTMIG-20261129-31/32 with SHA-256 of the batch 31 drafts and scripts.

Outcome per source of the 58 (C = draft prepared, B = class B with the cause). Read-only except the receipt itself.
Usage: python -I -B make_receipt31.py
"""
import hashlib
from pathlib import Path

HERE = Path(__file__).resolve().parent
HAIKU = HERE.parent
DRAFTS = HAIKU / "batches" / "s2"
RECEIPT = HAIKU / "receipt-31.md"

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
    ("os_twins/method_above_os", "C", "черновик s2; не прогоняется: os:"),
    ("os_twins/named_call_below_os", "B", "node (правило 21), не прогоняется: os:"),
    ("os_twins/recursion_os", "C", "черновик s2; не прогоняется: os:"),
    ("os_twins/root_colon_above_os", "B", "node (правило 21), не прогоняется: os:"),
    ("os_twins/root_path_read_os", "C", "черновик s2; не прогоняется: os:"),
    ("os_twins/root_vertical_above_os", "B", "node (правило 21), не прогоняется: os:"),
    ("os_twins/sub_call_os", "B", "node (правило 21), не прогоняется: os:"),
    # twins: unit side (11 incl. callable)
    ("os_twins/callable_value_unit", "B", "callable формал и вызов placed(os_note 3), правила 32 и 38"),
    ("os_twins/calls_unit_below_unit", "B", "регрессия: exit 3 (база PASS); node из перенесённого тела (правило 25)"),
    ("os_twins/forward_header_unit", "C", "черновик s2; прогон PASS (exit 7)"),
    ("os_twins/hidden_input_unit", "C", "черновик s2; прогон PASS (exit 7)"),
    ("os_twins/method_above_unit", "C", "черновик s2; прогон PASS (exit 7)"),
    ("os_twins/named_call_below_unit", "B", "база даёт exit 3 без переноса; не проходит ни в базе, ни в черновике"),
    ("os_twins/recursion_unit", "C", "черновик s2; прогон PASS (exit 7)"),
    ("os_twins/root_colon_above_unit", "B", "регрессия: exit 3 (база PASS); node из перенесённого тела (правило 25)"),
    ("os_twins/root_path_read_unit", "C", "черновик s2; прогон PASS (exit 7); корневое объявление с вызовом, правило 44"),
    ("os_twins/root_vertical_above_unit", "B", "регрессия: exit 3 (база PASS); node из перенесённого тела (правило 25)"),
    ("os_twins/sub_call_unit", "B", "регрессия: exit 3 (база PASS); node из перенесённого тела (правило 25)"),
]

DRAFT_FILES = sorted(DRAFTS.rglob("*.lm2"))
SCRIPTS = [HERE / "convert_s2.py", HERE / "accept_s2.py", HERE / "make_receipt31.py"]


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    c = [r for r in ROWS if r[1] == "C"]
    b = [r for r in ROWS if r[1] == "B"]
    assert len(ROWS) == 58, len(ROWS)
    lines = [
        "# Расписка Haiku: партия -31/-32 (SONNET-HAIKU-TESTMIG-20261129-31, правила 44-45 из -32)",
        "",
        "Итог по 58 исходникам владельца sonnet: черновик C - " + str(len(c)) + ", класс B с причиной - " + str(len(b)) + ".",
        "Порядок: refuses, затем links и twins, затем итог по runs и native из партии -30. Строки списков не менялись.",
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
        "## Прогоны unit-близнецов (run_texts --exit 7, журналы run-337..346)",
        "",
        "- PASS (exit 0): forward_header_unit (338), hidden_input_unit (339), method_above_unit (340), recursion_unit (342),",
        "  root_path_read_unit (344).",
        "- FAIL (exit 3): calls_unit_below_unit (337), named_call_below_unit (341), root_colon_above_unit (343),",
        "  root_vertical_above_unit (345), sub_call_unit (346).",
        "- Базовые тексты (тот же exit 7): calls_unit_below_unit, root_colon_above_unit, root_vertical_above_unit, sub_call_unit",
        "  дают PASS; named_call_below_unit дает exit 3. Регрессия у первых четырёх: node из перенесённого тела.",
        "- Os-близнецы и refuses не прогонялись: os: не исполняется интерпретатором; отказы фазы translate здесь недоступны.",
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
