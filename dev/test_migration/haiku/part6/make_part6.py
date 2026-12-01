"""Part 6 (SONNET-HAIKU-TESTMIG-20261129-36): cards for all 183 graph candidates with names n-z, batches g1..g10.

Inputs: part6_candidates.tsv (alphabetical list of candidates, from sonnet/files.tsv counters), part6_flags.json
(risk flags per text), and the manual class overrides below. Outputs: cards.tsv (all rows), receipt-gN.md per batch.
Class A texts are drafted in batches/gN/<repo path>; class C examples live in examples/; nothing else is written.
Usage: python -I -B make_part6.py
"""
import csv
import hashlib
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
HAIKU = HERE.parent
REPO = Path("C:/Nyasha_Planet/LMX")
GRAPH = REPO / "selfbuild/tests/graph"
COLS = ["path", "base_sha256", "registration", "expected", "forms", "class", "area_names", "question", "batch"]

QUESTIONS = {
    "Q-N": "node из перенесённого тела (правило 21)",
    "Q-E": "вход sub: main или main() (правило 22)",
    "Q-K": "корневой блок DATA `(` (правила 9, 22)",
    "Q-D": "путь data\\ с неоднозначным Structure (правило 18; класс B по данным правила B)",
    "Q-P": "private или dynamic (правила 13, 17, 20)",
    "Q-F": "callable или вызов с callable (правила 32, 38)",
    "Q-R": "отказ: ожидание = наблюдаемая база прежнего текста на run_texts (класс C)",
    "Q-S": "код отказа тот же, фаза сместилась: build стал run (правило C, класс B)",
    "Q-O": "публикация при ошибке: наблюдение в тексте не записано",
    "Q-M": "имя тела совпадает с меткой модификатора (правило 5)",
    "Q-A": "механический перенос fn: в область (класс A)",
    "Q-X": "база не проходит; назначение положительное или неясно (класс B)",
}

# manual overrides: name -> (class, question, area_names, note)
OVERRIDE = {
    # batch g1 after -37: base observed on run_texts (BASE_OBS); rule 22 (e649da82e): sub: main without entry name transfers
    "named_admission_order.lm3": ("C", "Q-R", "-", "база build answered 5; вход sub: main переносится по правилу 22"),
    "named_arguments.lm3": ("B", "Q-N", "-", "node в шаге пути; правило 16 не применено: тест проверяет node"),
    "named_duplicate.lm3": ("B", "Q-S", "touch_case, tst_case", "база build 5; черновик run 5: фаза сместилась"),
    "named_mixed_duplicate.lm3": ("B", "Q-S", "touch_case, tst_case", "база build 5; черновик run 5: фаза сместилась"),
    "named_positional_after.lm3": ("B", "Q-S", "touch_case, tst_case", "база build 5; черновик run 5: фаза сместилась"),
    "named_required.lm3": ("B", "Q-M", "-", "база run 5; имя тела required остаётся (правило 5)"),
    "named_unknown.lm3": ("B", "Q-S", "touch_case, tst_case", "база build 5; черновик run 5: фаза сместилась"),
    "nested_expressions.lm3": ("B", "Q-N", "-", "node, вход main, корневой блок; правило 16 не применено"),
    "nested_missing.lm3": ("C", "Q-R", "-", "база run answered 4; отказ при исполнении"),
    "node_assign.lm3": ("C", "Q-R", "f_case", "node := 5 отказ код 2; черновик build 2 совпал"),
    "node_bare_local.lm3": ("B", "Q-N", "-", "node и локальный x (правило 21); правило 16 не применено"),
    "node_fn_name.lm3": ("C", "Q-R", "node_case", "fn: node отказ код 2; черновик build 2 совпал"),
    "node_formal.lm3": ("C", "Q-R", "put_case", "формал node отказ код 2; черновик build 2 совпал"),
    "node_if_body.lm3": ("B", "Q-N", "-", "node в if-теле (правило 21); правило 16 не применено"),
    "node_inner_read.lm3": ("B", "Q-N", "-", "node внутри вложенной fn (правило 21)"),
    "node_inner_write.lm3": ("B", "Q-N", "-", "node в вложенной sub (правило 21, 25)"),
    "node_read.lm3": ("B", "Q-N", "-", "node hits в fn read (правило 21); правило 16 не применено"),
    "node_record.lm3": ("C", "Q-R", "f_case", "поле node отказ код 2; черновик build 2 совпал"),
    "node_structure.lm3": ("B", "Q-N", "-", "node в Bump внутри main; накопление после call — кандидат правила 16, путь main data не определён"),
    "node_structure_given.lm3": ("B", "Q-N", "-", "node в Bump, D с полем hits; путь main data не определён"),
    # batch g2 (base observed after -37)
    "node_unexecuted.lm3": ("B", "Q-N", "-", "node в невыполненной ветви (правило 21)"),
    "node_vs_dynamic.lm3": ("B", "Q-N", "-", "node и dynamic (правила 17, 21)"),
    "node_write.lm3": ("B", "Q-N", "-", "node записан в теле (правило 21)"),
    "occurrence_bare_refused.lm3": ("C", "Q-R", "-", "отказ по замыслу теста: код 3 назван в тексте"),
    "occurrence_index.lm3": ("B", "Q-N", "-", "node, data, корневой блок"),
    "open_data_missing.lm3": ("C", "Q-R", "-", "отказ по замыслу теста: код 3 назван в тексте"),
    "ordinary_nested_duplicate_refused.lm3": ("C", "Q-R", "-", "отказ: два fn leaf, база код 3"),
    "ordinary_nested_methods.lm3": ("B", "Q-X", "-", "данные data и значения закреплены; база код 3"),
    "own_effects.lm3": ("B", "Q-N", "-", "node, data, корневой блок"),
    "own_error.lm3": ("B", "Q-O", "-", "база код 6 (1/0); наблюдение поля x в тексте не записано"),
    "send_exit.lm3": ("A", "Q-A", "two_case", "send exit 1 из двух областей"),
    "send_in_fn.lm3": ("A", "Q-A", "two_case, leave_case", "send в теле fn, код 1"),
    "sub_void_value.lm3": ("C", "Q-R", "-", "отказ: sub как значение"),
    "receiver_colon_refused.lm3": ("C", "Q-R", "-", "отказ: старая форма colon-фрейма"),
    "post_error.lm3": ("B", "Q-O", "-", "ошибка 1/0 в until; наблюдение в тексте не записано"),
    # batch g3 (base observed after -37)
    "physical_reference_int_refused.lm3": ("C", "Q-R", "-", "отказ по имени; база run answered 3"),
    "physical_reference_records.lm3": ("B", "Q-X", "-", "положительное назначение; база код 3"),
    "physical_reference_structure_refused.lm3": ("C", "Q-R", "-", "отказ по имени; база run answered 3"),
    "place_missing_selector_reached.lm3": ("C", "Q-R", "-", "намеренный сбой запуска по заголовку; база код 3"),
    "place_reference_unknown.lm3": ("C", "Q-R", "-", "отказ по имени; база код 3"),
    "point_missing.lm3": ("B", "Q-X", "-", "назначение неясно (заголовок про DATA main); база код 4"),
    "point_required.lm3": ("B", "Q-X", "-", "назначение неясно (заголовок про DATA main); база код 5"),
    "post_loop.lm3": ("B", "Q-X", "-", "положительное назначение (результаты сохраняются); база код 5"),
    "received_assignment_preflight_refused.lm3": ("C", "Q-R", "-", "отказ по имени; база код 3"),
    "own_initializer.lm3": ("B", "Q-X", "-", "инициализатор данных; база код 5"),
    "own_publication.lm3": ("B", "Q-N", "-", "node, data, корневой блок"),
    "p0_argument_structure.lm3": ("B", "Q-N", "-", "node, data, корневой блок"),
    "p0_method_data.lm3": ("B", "Q-N", "-", "node, data, корневой блок"),
    "path_context_alias_after_call.lm2": ("B", "Q-N", "-", "node, путь контекста"),
    "path_context_alias_chain.lm2": ("B", "Q-N", "-", "node, путь контекста"),
    "path_context_alias_reassigned.lm2": ("B", "Q-N", "-", "node, путь контекста"),
    "path_context_rhs_call_once.lm2": ("B", "Q-N", "-", "node, путь контекста"),
    "path_write.lm3": ("B", "Q-N", "-", "node, путь записи"),
    "path_write_double_field.lm3": ("B", "Q-X", "-", "запись поля double; база код 4"),
}
BASE_OBS = {
    "named_admission_order.lm3": "база: build answered 5",
    "named_arguments.lm3": "база: PASS, дамп = .expected",
    "named_duplicate.lm3": "база: build answered 5; черновик examples: run answered 5; контроль 55 PASS",
    "named_mixed_duplicate.lm3": "база: build answered 5; черновик run answered 5; контроль 55 PASS",
    "named_positional_after.lm3": "база: build answered 5; черновик run answered 5; контроль 55 PASS",
    "named_required.lm3": "база: run answered 5",
    "named_unknown.lm3": "база: build answered 5; черновик run answered 5; контроль 52 PASS",
    "nested_expressions.lm3": "база: PASS, дамп = .expected",
    "nested_missing.lm3": "база: run answered 4",
    "node_assign.lm3": "база: build answered 2; черновик build answered 2",
    "node_bare_local.lm3": "база: PASS, дамп = .expected",
    "node_fn_name.lm3": "база: build answered 2; черновик build answered 2",
    "node_formal.lm3": "база: build answered 2; черновик build answered 2",
    "node_if_body.lm3": "база: PASS, дамп = .expected",
    "node_inner_read.lm3": "база: PASS, дамп = .expected",
    "node_inner_write.lm3": "база: PASS, дамп = .expected",
    "node_read.lm3": "база: PASS, дамп = .expected",
    "node_record.lm3": "база: build answered 2; черновик build answered 2",
    "node_structure.lm3": "база: PASS, дамп = .expected",
    "node_structure_given.lm3": "база: PASS, дамп = .expected",
}
BASE_OBS.update({
    "physical_reference_int_refused.lm3": "база: run answered 3",
    "physical_reference_records.lm3": "база: run answered 3",
    "physical_reference_structure_refused.lm3": "база: run answered 3",
    "place_missing_selector_reached.lm3": "база: run answered 3",
    "place_reference_unknown.lm3": "база: run answered 3",
    "point_missing.lm3": "база: run answered 4",
    "point_required.lm3": "база: run answered 5",
    "post_error.lm3": "база: run answered 6",
    "post_loop.lm3": "база: run answered 5",
    "received_assignment_preflight_refused.lm3": "база: run answered 3",
})
C_REFUS_ONLY = {"physical_reference_int_refused.lm3", "physical_reference_structure_refused.lm3",
                "receiver_args_refused.lm3", "receiver_code_refused.lm3", "receiver_data_refused.lm3",
                "receiver_name_refused.lm3", "receiving_unknown_door.lm2"}

FORM_PATTERNS = [
    ("fn", r"^\s*fn:"), ("sub", r"^\s*sub:"), ("node", r"\bnode\b"), ("data", r"\bdata\\"),
    ("main", r"^\s*sub:\s*main\b|^\s*main\("), ("root_block", r"^\(\s*$"),
    ("private", r"\bprivate\b"), ("dynamic", r"\bdynamic\b"),
]


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def forms(text):
    out = []
    lines = text.split("\n")
    for name, pat in FORM_PATTERNS:
        hits = [str(i) for i, l in enumerate(lines, 1) if re.search(pat, l)]
        if hits:
            out.append(f"{name}:{','.join(hits)}")
    return " ".join(out)


def classify(name, flags):
    if name in OVERRIDE:
        return OVERRIDE[name]
    if name in C_REFUS_ONLY:
        return ("C", "Q-R", "-", "отказ по имени: ожидание кода не записано")
    if "node" in flags:
        return ("B", "Q-N", "-", "node")
    if "main" in flags or "entry" in flags:
        return ("B", "Q-E", "-", "вход main")
    if "root_block" in flags:
        return ("B", "Q-K", "-", "корневой блок DATA")
    if "data" in flags:
        return ("B", "Q-D", "-", "путь data\\")
    if "private" in flags or "dynamic" in flags:
        return ("B", "Q-P", "-", "private или dynamic")
    if "callable" in flags:
        return ("B", "Q-F", "-", "callable")
    return ("B", "Q-K", "-", "проверить вручную")


def main():
    cand = list(csv.DictReader(open(HERE / "part6_candidates.tsv", encoding="utf-8"), delimiter="\t"))
    flags = {p[0]: set(p[2].split(",")) if p[2] else set() for p in json.load(open(HERE / "part6_flags.json", encoding="utf-8"))}
    reg = {r["path"].rsplit("/", 1)[1]: r["registered"] for r in csv.DictReader(open(REPO / "dev/test_migration/sonnet/files.tsv", encoding="utf-8"), delimiter="\t") if "tests/graph/" in r["path"] and r["kind"] == "source"}
    rows = []
    for i, c in enumerate(cand):
        name = c["name"]
        p = GRAPH / name
        text = p.read_text(encoding="utf-8")
        cls, q, areas, note = classify(name, flags.get(name, set()))
        batch = f"g{i // 20 + 1}"
        exp = GRAPH / name.rsplit(".", 1)[0]
        expected = (exp.name + ".expected") if (GRAPH / (name.rsplit(".", 1)[0] + ".expected")).exists() else "нет .expected"
        if name in BASE_OBS:
            expected = BASE_OBS[name] + "; " + expected
        rows.append([p.relative_to(REPO).as_posix(), sha(p), reg.get(name, "-"), expected, forms(text), cls, areas, f"{q}: {note}", batch])
    with (HERE / "cards.tsv").open("w", encoding="utf-8", newline="\n") as f:
        f.write("\t".join(COLS) + "\n")
        for r in rows:
            assert not any("\t" in x for x in r), r
            f.write("\t".join(r) + "\n")
    batches = sorted({r[8] for r in rows}, key=lambda b: int(b[1:]))
    for b in batches:
        part = [r for r in rows if r[8] == b]
        counts = {k: sum(1 for r in part if r[5] == k) for k in "ABC"}
        lines = [
            f"# Расписка Haiku: part 6, партия {b} (SONNET-HAIKU-TESTMIG-20261129-36)",
            "",
            f"Карточки: {len(part)} (A {counts['A']}, B {counts['B']}, C {counts['C']}); строки в part6/cards.tsv.",
            "Прогоны базы: run_texts на прежних текстах, наблюдения в колонке expected (база: ...).",
            "Черновики класса A: разбор check_texts и прогон run_texts с ожиданием строки (см. ниже).",
            "",
            "| путь | класс | вопрос | формы (номера строк) |",
            "| --- | --- | --- | --- |",
        ]
        for r in part:
            lines.append(f"| {r[0].rsplit('/', 1)[1]} | {r[5]} | {r[7].split(':')[0]} | {r[4]} |")
        drafts = sorted((HAIKU / "batches" / b).rglob("*.lm3")) if (HAIKU / "batches" / b).exists() else []
        lines += ["", "## Хэши (SHA-256)", "", f"- {sha(HERE / 'cards.tsv')}  dev/test_migration/haiku/part6/cards.tsv"]
        for r in part:
            lines.append(f"- {r[1]}  {r[0]}")
        for d in drafts:
            lines.append(f"- {sha(d)}  dev/test_migration/haiku/batches/{b}/{d.relative_to(HAIKU / 'batches' / b).as_posix()}")
        lines += ["", "## Вопросы группами", ""]
        used = sorted({r[7].split(':')[0] for r in part})
        for q in used:
            lines.append(f"- {q}: {QUESTIONS.get(q, '')}")
        (HERE / f"receipt-{b}.md").write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
        print(b, counts, "drafts", len(drafts))
    print("cards", len(rows))


if __name__ == "__main__":
    main()
