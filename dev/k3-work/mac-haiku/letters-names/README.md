# letters-names

Строки для opus: имена с греческими и русскими буквами. Правило: grammar 1.2, html/LMX_grammar.ru.md:146 («Все остальные символы, включая символы вне ASCII, разрешены в именах»). Пробы `greek_name.lm2` и `russian_name.lm2` взяты из origin/main (dev/k3-actors/fable/probes/) без изменений.

ACCEPTANCE-ROWS.tsv: L01–L13. Каждая строка идёт короткой и длинной дорогой (LMX_CASE_WAY=short и long) на released 229 (build/mac/g229/3/lmx, копия поколения — build/mac-haiku/letters-gen).

- L01, L02 — пробы как есть.
- L03 — вход — метод с греческой буквой (`Probe\α`); L04 — метод с русским словом (`Probe\число`).
- L05 — группа с греческой заглавной буквой (`Ψ\run`).
- L06, L07 — вход с греческой буквой: по имени (`ε := 3`) и по пути (`twice(3)`).
- L08 — поле группы с русским словом, чтение по пути.
- L09 — отказ с греческой буквой в `throws:`, перехват в корне.
- L10 — `π` как double-поле в арифметике без bigint: 314.
- L11 — метка цикла русским словом: `continue` и `break` выбирают внешний цикл.
- L12 — константа в группе с греческой буквой: `const:` с полем π.
- L13 — `sys.toLmx` и `sys.fromLmx` группы с русскими и греческими именами: второй текст совпадает с первым.

Формы L11–L13 взяты из образцов mac-finder: lmx-dev/kernel-3/programs/label_loops_interpreted.lm2, lmx-dev/kernel-3/tests/const_binding.lm2, lmx-dev/kernel-3/tests/shared_ref_1.lm2 (без поиска по ним, только чтение строк).
