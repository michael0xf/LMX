# letters-names

Строки для opus: имена с греческими и русскими буквами. Правило: grammar 1.2, html/LMX_grammar.ru.md:146 («Все остальные символы, включая символы вне ASCII, разрешены в именах»). Пробы `greek_name.lm2` и `russian_name.lm2` взяты из origin/main (dev/k3-actors/fable/probes/) без изменений.

Две дороги каждой программы (по решению opus): компилируемая — строка `Группа\run` в ACCEPTANCE-ROWS.tsv (L01–L13); интерпретаторная — строка `…_letter` с входом `-` в ACCEPTANCE-LETTER-ROWS.tsv: та же программа с хвостом BookDriver (образец: lmx-dev/kernel-3/programs/canonical_lazy_branch_letter.lm2), который просит метод `me\Группа\run()` через `post`. Ожидаемое число одинаково.

Программы с входом по букве (L03 `Probe\α`, L04 `Probe\число`, L05 `Ψ\run`, L12 `Ω\run`) — только компилируемая дорога.

Компилируемая дорога: released 229 (build/mac/g229/3/lmx), копия поколения build/mac-haiku/letters-gen, 13 строк. Интерпретаторная: build/mac-haiku/letters-gen2, 8 строк (L01, L02, L06, L07, L08, L10, L11, L13).

- L01, L02 — пробы; L06, L07 — вход с греческой буквой по имени (`ε := 3`) и по пути (`twice(3)`).
- L08 — поле группы с русским словом, чтение по пути.
- L09 — отказ с греческой буквой в `throws:`, перехват в корне (вход `-` уже интерпретаторный).
- L10 — `π` как double-поле в арифметике без bigint: 314.
- L11 — метка цикла русским словом: `continue` и `break` выбирают внешний цикл.
- L13 — `sys.toLmx` и `sys.fromLmx` группы с русскими и греческими именами.

Формы метки, const: и sys.toLmx взяты из образцов mac-finder: lmx-dev/kernel-3/programs/label_loops_interpreted.lm2, lmx-dev/kernel-3/tests/const_binding.lm2, lmx-dev/kernel-3/tests/shared_ref_1.lm2.
