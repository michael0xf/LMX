"""Rule 41 for the 20 lowering controls of tests/parser/current (SONNET-HAIKU-TESTMIG-20261129-26).

Each control checks the old internal form of the wrapper (fn:/sub:, suffix T@, T@@, bare @). For each one the table
names the checked operation, its current-syntax analogue, and whether an active contract exists (rule numbers from
sonnet/RULES.md). Verdict:
  R    a contract exists in docs/spec (searched by return: and by TYPE, see the contract column): the record is the
       replacement in DATA; the line stays in current until the replacement is accepted
  L    no contract after searching the named places (the record lists them): the line stays as evidence
  R+L  the part with a contract is replaced (R); the part without one is L with its places
Writes part2/rule41-lowering.tsv (LF). Usage: python -I -B build_rule41.py
"""
import csv
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROWS = [
    # path, removed form, checked operation, contract (docs/spec evidence), verdict, record
    # record: for R and R+L the replacement in DATA; for L the places searched and not found
    ("t236_a09_in_function.lmx", "fn: f (int@: p) int; int@: q p; return: \\q",
     "локальная типизированная ссылка q на формал p",
     "префикс @int: (LMX_semantics.ru.md:628 «@int: left», 1206; 101 объявление @int: в docs/spec); TYPE @int = адрес int (693)",
     "R", "@int: q p (локальная ссылка); формал @int: p"),
    ("t236_b01_const_formal.lmx", "fn: f (const: (char@: text)) char",
     "формал const-ссылка на char и чтение text[0]",
     "TYPE @char (693: любой нативный тип); const — принимающее выражение (1566); const: (int: x 10) объявляет x (implementation-notes.ru.md:612)",
     "R", "const: (@char: text) как формал области"),
    ("t236_b02_formals.lmx", "fn: f (const: (char@: text); size_t: n; size_t@: out) size_t",
     "три формала: const-ссылка char, значение size_t, ссылка size_t",
     "префикс @int: (628, 1206); значение size_t: n — правило 3; TYPE @size_t (693)",
     "R", "const: (@char: text); size_t: n; @size_t: out"),
    ("t236_b03_result.lmx", "fn: f (int@: p) int@", "результат-ссылка int@",
     "return: @ даёт ссылку (LMX_semantics.ru.md:1202; L2_spec_ru.md:1179); TYPE @int = адрес int (693); return: @Тип в docs/spec — 60 мест (LMX_semantics.en.md:1284)",
     "R", "return: @int (запись по общему механизму TYPE @int; готового примера return: @int в docs нет)"),
    ("t236_b04_result_depth2.lmx", "fn: f (int@@: pp) int@@", "результат глубины 2 (int@@)",
     "n префиксов @ = n уровней указателя (CORE_SEQUENCES_REGEX.ru.md:280); @@int: объявления (CORE_SEQUENCES_REGEX.en.md:290; 23 вхождения); глубина любая конечная одним механизмом (693)",
     "R", "return: @@int"),
    ("t236_b05_result_void.lmx", "fn: f (int@: p) void@", "результат void-указатель (void@)",
     "void-указатель — @ без типа (LMX_semantics.ru.md:693: «@: ptr myModel … void-указатель»); return: @ — ссылка (1202)",
     "R", "return: @ (void-указатель)"),
    ("t236_b06_const_result.lmx", "fn: f (const: (char@: text)) const: char@",
     "const-результат-ссылка",
     "контракт не найден: return:\\s*const: — 0 мест; const: @ — 38 объявлений (GENERIC_OPERATIONS.md:113 и др.), не результат; общее правило квалификаторов (1566) не называет форму результата",
     "L", "места поиска: docs/spec, все .md/.lm2/.lm3/.lmx: return: const: (0); const: @ (38, все объявления); LMX_semantics.ru.md:1566 (общее правило)"),
    ("t236_b07_sub.lmx", "sub: s (int@: p; int@@: pp)", "sub без результата с формалами-ссылками",
     "sub без return (правило 2) и формалы @int: / @@int: (628, 290)",
     "R", "область без return: @int: p; @@int: pp (правило 2)"),
    ("t236_b08_result_c_type.lmx", "fn: f () c.LmP0Node@", "результат-ссылка на нативный C-тип",
     "TYPE для любого нативного типа (693); объявленный C-тип — правило 33 (@c.L2Tm: t); в docs/spec @c.Тип: объявлений 0",
     "R", "return: @c.LmP0Node (по 693 и правилу 33; приёмкой не проверено, docs/spec примера нет)"),
    ("t236_b09_two_functions.lmx", "fn: f () int@; fn: g () char@@", "два результата-ссылки, глубины 1 и 2",
     "как b03 и b04: return: @ (1202); TYPE @int (693); @@ (280, 290)",
     "R", "return: @int (f); return: @@char (g)"),
    ("t236_b10_c_formal_and_result.lmx", "fn: f (c.LmP0Node@: n; c.FILE@@: out) c.LmP0Text@",
     "C-ссылки формалов и C-результат-ссылка",
     "как b08 (693; правило 33); c.FILE без define — правило 42; глубина 2 (280, 290)",
     "R", "@c.LmP0Node: n; @@c.FILE: out; return: @c.LmP0Text"),
    ("t236_d01_internal_form.lmx", "@: p int @ cell; @@: pp int @ p; fn: f (const: (@: text char)) @: int",
     "внутренняя форма с кандидатом после @ и глубина 2",
     "@Тип: имя кандидат (правило 12; 628); @@: глубина 2 (290); запись кандидата с ведущим @ в docs не названа",
     "R", "@int: p cell; @@int: pp p (уточнить запись кандидата `@ cell`)"),
    ("t236_g06_path_base_formal.lmx", "fn: f (Holder\\f@: p) int",
     "формал с типом-путём Holder\\f",
     "контракта не найдено: TYPE @Name\\x в объявлениях — 0; (@D\\field) — только VALUE-адрес (L2_spec_ru.md:235)",
     "L", "места поиска: docs/spec (.md, .lm2, .lm3, .lmx): объявление @Name\\x: (0); return: @Name\\ (0)"),
    ("t236_h02_result_path.lmx", "fn: f () Holder\\f@",
     "результат с типом-путём Holder\\f",
     "контракта не найдено: return: @Name\\ — 0; return: @Тип — 60, все без пути",
     "L", "места поиска: как t236_g06 (return: @Name\\ — 0)"),
    ("t236_i01_result_bare.lmx", "fn: f (@: p int) @",
     "формал @: p int без кандидата и голый результат @",
     "@: p int — формал @int: p (628, 1206); голый результат — return: @ (1202)",
     "R", "@int: p; return: @"),
    ("t236_i02_result_bare_depth2.lmx", "fn: f () @@",
     "голый результат глубины 2",
     "глубина 2: @@ (280, 290); return: @ (1202)",
     "R", "return: @@"),
    ("t236_i05_all_places.lmx", "fn: f (@: p int) @; sizeof(@); (cast: (const: @) p)",
     "голый @ в sizeof, в cast и в результате",
     "cast: (@) — в docs/spec/tools (register_expression_slices_examples.lm2:1070, 1094; verify_manifest.lm2:212); return: @ (1202); формал @int: p (628)",
     "R+L", "R: @int: p; return: @; (cast: (@) p). L: sizeof(@) — docs/spec: sizeof\\(@ (0); (cast: (const: @) p) — docs/spec: cast:\\s*\\(const:\\s*@ (0)"),
    ("t236_i06_qualifier_group.lmx", "const: (@: q int 5) в CODE",
     "const-группа локального места в CODE",
     "const — принимающее выражение (1566); const: (int: x 10) объявляет x (612); в CODE тела метода примера нет",
     "L", "места поиска: `const: \\(` (4: LMX_semantics.ru.md:1566, implementation-notes.ru.md:612 и :665 en); `^        const: ` (17) — блоки DATA примеров (Operators:, operands:); return: const: (0)"),
    ("t236_i08_formals_not_result.lmx", "fn: f (@: a int; @: b int) int",
     "формалы @: a int, @: b int без кандидата",
     "@: a int = @int: a (628, 1206); результат int — значение (правило 1)",
     "R", "@int: a; @int: b; return: int"),
    ("t237_a12_flags_lowered_cast_result.lmx", "fn: f (int@: p) @; return: (cast: (@) p)",
     "формал int@: p, голый @ в результате и в cast",
     "@int: p (628); return: @ (1202); cast: (@) (register_expression_slices_examples.lm2:1070)",
     "R", "@int: p; return: @; return: (cast: (@) p)"),
]
COLS = ["path", "removed_form", "checked_operation", "contract", "verdict", "record"]


def main():
    out = HERE / "rule41-lowering.tsv"
    with out.open("w", encoding="utf-8", newline="\n") as fh:
        w = csv.writer(fh, delimiter="\t", lineterminator="\n")
        w.writerow(COLS)
        for r in ROWS:
            w.writerow(["tests/parser/current/" + r[0]] + list(r[1:]))
    counts = {}
    for r in ROWS:
        counts[r[4]] = counts.get(r[4], 0) + 1
    print("rows", len(ROWS), counts)


if __name__ == "__main__":
    main()
