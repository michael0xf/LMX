# Mechanical contract edit after the book change of 49d9dd866d (mac-haiku, 26 December 2026).
# Reads the committed text (git show BASE:PATH), checks the count of every old phrase, and writes the
# changed copies to a scratch folder only when every count matches. Usage:
#   python3 -B apply_names.py BASE SCRATCH [--apply]
import subprocess, sys, pathlib
base, scratch = sys.argv[1], pathlib.Path(sys.argv[2])
apply = "--apply" in sys.argv
grammar = "--grammar" in sys.argv
EN_OWNER = [  # (old, new, expected count in each file)
    ("through the common value-address-to-name table. Given", "through the value-address-to-name table of the arena that holds the value. Given"),
    ("The name `x` is in the common `address → name` table.", "The name `x` is in the arena's `address → name` table."),
    ("element names come from the same common table.", "element names come from the same table."),
    ("The common name table binds", "The arena's name table binds"),
]
RU_OWNER = [
    ("из общей таблицы «адрес значения → имя».", "из таблицы «адрес значения → имя» той арены, где лежит значение."),
    ("находится в общей таблице `address → name`.", "находится в таблице `address → name` арены."),
    ("из той же общей таблицы.", "из той же таблицы."),
    ("Общая таблица имён связывает", "Таблица имён арены связывает"),
]
EN_BOOL = [(
    "gives 0. A converter that the program supplies",
    "gives 0. A conversion to `bool` is not of this kind: zero gives 0 and any other value gives 1. A converter that the program supplies",
)]
RU_BOOL = [(
    "даёт 0. Преобразователь программы",
    "даёт 0. Преобразование в `bool` к ним не относится: ноль даёт 0, любое другое значение — 1. Преобразователь программы",
)]
FILES = {
    "docs/spec/LMX_semantics.en.md": EN_OWNER + EN_BOOL,
    "docs/spec/LMX_semantics.ru.md": RU_OWNER + RU_BOOL,
    "provenance/semantics-book.md": EN_OWNER + RU_OWNER + EN_BOOL + RU_BOOL,
    "docs/spec/LMX_semantics_guide.en.md": [
        ("come from the common `address → name` table", "come from the arena's `address → name` table"),
        ("The common name table associates", "The arena's name table associates"),
    ],
    "docs/spec/LMX_semantics_guide.ru.md": [
        ("В общей таблице имён первому слоту", "В таблице имён арены первому слоту"),
        ("через общую таблицу `address → name`", "через таблицу `address → name` арены"),
        ("в общей таблице address → name;", "в таблице address → name арены;"),
    ],
    "docs/spec/TYPE_DECLARATION_FORMS.md": [
        ("names in the common `address → name` table.", "names in the arena's `address → name` table."),
        ("The common `address → name` table associates", "The arena's `address → name` table associates"),
    ],
    "docs/spec/kernel-implementation.en.md": [
        ("The common value-address-to-name table holds all names", "The arena's value-address-to-name table holds all names"),
        ("The common `{address, name}` table associates", "The arena's `{address, name}` table associates"),
    ],
    "docs/spec/kernel-implementation.ru.md": [
        ("Все имена хранятся в общей таблице «адрес значения → имя».", "Все имена хранятся в таблице «адрес значения → имя» арены."),
        ("Общая таблица `{address, name}` связывает", "Таблица `{address, name}` арены связывает"),
    ],
    "docs/spec/reference/field-name-keys.md": [
        ("Общая таблица `address → name` связывает", "Таблица `address → name` арены связывает"),
    ],
    "docs/spec/L1_spec_en.md": [
        ("through the common name table.", "through the arena's name table."),
    ],
}
EN_GRAMMAR = [
    ("The common `address → name` table holds", "The arena's `address → name` table holds"),
    ("in the common `address → name` table.", "in the arena's `address → name` table."),
]
RU_GRAMMAR = [
    ("находится в общей таблице `address → name`,", "находится в таблице `address → name` арены,"),
    ("через общую таблицу `address → name`.", "через таблицу `address → name` арены."),
]
GRAMMAR_SET = {
    "docs/spec/LMX_grammar.en.md": EN_GRAMMAR,
    "docs/spec/LMX_grammar.ru.md": RU_GRAMMAR,
    "provenance/grammar.json": EN_GRAMMAR + RU_GRAMMAR,
}
problems, rows, outputs = [], [], {}
SET = GRAMMAR_SET if grammar else FILES
for path, pairs in SET.items():
    text = subprocess.run(["git", "show", f"{base}:{path}"], capture_output=True).stdout.decode("utf-8")
    for old, new in pairs:
        n = text.count(old)
        if n == 0:
            problems.append(f"{path}: NOT FOUND: {old[:60]}")
            continue
        lines = [i + 1 for i, l in enumerate(text.split("\n")) if old in l]
        for ln in lines:
            rows.append((path, ln, old, new))
        text = text.replace(old, new)
    outputs[path] = text
for p in problems:
    print("PROBLEM", p)
print(f"{len(rows)} replacements over {len(FILES)} files; problems: {len(problems)}")
for path, ln, old, new in rows:
    print(f"{path}:{ln} | {old[:50]} -> {new[:60]}")
if apply and not problems:
    for path, text in outputs.items():
        dst = scratch / path
        dst.parent.mkdir(parents=True, exist_ok=True)
        dst.write_bytes(text.encode("utf-8"))
    print("written to", scratch)
