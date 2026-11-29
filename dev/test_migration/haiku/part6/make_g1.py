"""Batch g1 of part 6 (SONNET-HAIKU-TESTMIG-20261129-36): cards for the first 20 graph candidates with names n-z.

Writes part6/cards.tsv (one row per candidate of g1) and receipt-g1.md with SHA-256 of the cards and examples.
Classes: A = mechanical draft (none in g1), B = question by group (rules 21, 22, 5), C = refusal, draft in examples/.
Usage: python -I -B make_g1.py
"""
import csv
import hashlib
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
HAIKU = HERE.parent
REPO = Path("C:/Nyasha_Planet/LMX")
GRAPH = REPO / "selfbuild/tests/graph"
FILES = list(csv.DictReader(open(REPO / "dev/test_migration/sonnet/files.tsv", encoding="utf-8"), delimiter="\t"))
REGISTERED = {r["path"].rsplit("/", 1)[1]: r["registered"] for r in FILES if "tests/graph/" in r["path"] and r["kind"] == "source"}

G1 = [
    ("named_admission_order.lm3", "B", "Q-E", "-", "вход sub: main, DATA Point (правило 22)"),
    ("named_arguments.lm3", "B", "Q-N", "-", "node, вход sub: main, корневой блок (правила 21, 22)"),
    ("named_duplicate.lm3", "C", "Q-R", "touch_case, tst_case", "отказ: повторный именованный аргумент c"),
    ("named_mixed_duplicate.lm3", "C", "Q-R", "touch_case, tst_case", "отказ: позиционный аргумент и повтор c"),
    ("named_positional_after.lm3", "C", "Q-R", "touch_case, tst_case", "отказ: позиционный аргумент после именованного"),
    ("named_required.lm3", "B", "Q-M", "-", "тело fn required: имя совпадает с меткой модификатора (правило 5)"),
    ("named_unknown.lm3", "C", "Q-R", "touch_case, tst_case", "отказ: неизвестное имя аргумента z"),
    ("nested_expressions.lm3", "B", "Q-N", "-", "node, вход sub: main, корневой блок (правила 21, 22)"),
    ("nested_missing.lm3", "B", "Q-E", "-", "вход sub: main, DATA Inner (правило 22)"),
    ("node_assign.lm3", "B", "Q-N", "-", "node := 5 в теле (правило 21)"),
    ("node_bare_local.lm3", "B", "Q-N", "-", "node\\x и локальный x (правило 21)"),
    ("node_fn_name.lm3", "B", "Q-N", "-", "fn: node, имя зарезервировано (правило 21)"),
    ("node_formal.lm3", "B", "Q-N", "-", "формал node (правило 21)"),
    ("node_if_body.lm3", "B", "Q-N", "-", "node\\hits в if (правило 21)"),
    ("node_inner_read.lm3", "B", "Q-N", "-", "вложенная fn читает node\\total (правило 21)"),
    ("node_inner_write.lm3", "B", "Q-N", "-", "вложенная sub пишет node\\total (правила 21, 25)"),
    ("node_read.lm3", "B", "Q-N", "-", "node\\hits в fn read (правило 21)"),
    ("node_record.lm3", "B", "Q-N", "-", "node: 5 как поле записи (правило 21)"),
    ("node_structure.lm3", "B", "Q-N", "-", "node\\hits в Bump внутри sub main (правила 21, 22)"),
    ("node_structure_given.lm3", "B", "Q-N", "-", "node\\hits в Bump, D с полем hits (правила 21, 22)"),
]

FORM_PATTERNS = [
    ("fn", r"^\s*fn:"),
    ("sub", r"^\s*sub:"),
    ("node", r"\bnode\b"),
    ("data", r"\bdata\\"),
    ("main", r"^\s*sub:\s*main\b|^\s*main\("),
    ("root_block", r"^\(\s*$"),
]

COLS = ["path", "base_sha256", "registration", "expected", "forms", "class", "area_names", "question", "batch"]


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


def main():
    cards = []
    for name, cls, question, areas, note in G1:
        p = GRAPH / name
        text = p.read_text(encoding="utf-8")
        exp = (GRAPH / name.replace(".lm3", ".expected"))
        expected = exp.relative_to(REPO).as_posix() if exp.exists() else "нет .expected; ожидание: текст или реестр"
        cards.append([
            p.relative_to(REPO).as_posix(),
            sha(p),
            REGISTERED.get(name, "-"),
            expected,
            forms(text),
            cls,
            areas,
            question + ": " + note,
            "g1",
        ])
    cards_path = HERE / "cards.tsv"
    with cards_path.open("w", encoding="utf-8", newline="\n") as f:
        f.write("\t".join(COLS) + "\n")
        for c in cards:
            assert not any("\t" in x for x in c), c
            f.write("\t".join(c) + "\n")
    counts = {k: sum(1 for c in cards if c[5] == k) for k in ("A", "B", "C")}
    ex = sorted((HERE / "examples").glob("*.lm3"))
    lines = [
        "# Расписка Haiku: part 6, партия g1 (SONNET-HAIKU-TESTMIG-20261129-36)",
        "",
        f"Карточки: {len(cards)} (A {counts['A']}, B {counts['B']}, C {counts['C']}). Файлы: part6/cards.tsv.",
        "Класс A в партии нет: batches/g1 пуст. Примеры класса C с контролями — part6/examples/.",
        "",
        "Прогоны: не выполнены. lmx-dev sandbox-build вернул execution unavailable, result notRun:",
        "«Insufficient available RAM/commit for a sandbox build» (build2/test_migration/run-388). Проверка разбора —",
        "check_texts: 8 из 8 примеров (check-65). Отказы примеров и значения контролей не проверены.",
        "",
        "## Вопросы класса B по группам",
        "",
        "- Q-N (правило 21, node из перенесённого тела): 13 текстов с node; группа включает named_arguments и nested_expressions.",
        "- Q-E (правило 22, вход sub: main и корневой блок): named_admission_order, nested_missing.",
        "- Q-M (имя тела совпадает с меткой модификатора): named_required. Вопрос: можно ли назвать тело словом required.",
        "- Q-R (класс C, отказ по именованным аргументам): ожидаемый код отказа не записан ни в .expected, ни в реестре;",
        "  inputs.list перечисляет только входы. Нужно значение кода для каждого отказа и подтверждение контроля.",
        "",
        "## Карточки",
        "",
        "| путь | класс | вопрос | формы (номера строк) |",
        "| --- | --- | --- | --- |",
    ]
    for c in cards:
        lines.append(f"| {c[0].rsplit('/', 1)[1]} | {c[5]} | {c[7].split(':')[0]} | {c[4]} |")
    lines += ["", "## Хэши (SHA-256)", ""]
    lines.append(f"- {sha(cards_path)}  dev/test_migration/haiku/part6/cards.tsv")
    for p in ex:
        lines.append(f"- {sha(p)}  dev/test_migration/haiku/part6/examples/{p.name}")
    lines.append(f"- {sha(Path(__file__))}  dev/test_migration/haiku/part6/make_g1.py")
    text = "\n".join(lines) + "\n"
    (HERE / "receipt-g1.md").write_text(text, encoding="utf-8", newline="\n")
    print("cards", len(cards), counts, "examples", len(ex))
    print("receipt sha256", sha(HERE / "receipt-g1.md"))


if __name__ == "__main__":
    main()
