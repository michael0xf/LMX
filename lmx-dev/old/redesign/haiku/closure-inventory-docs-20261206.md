# Инвентаризация: документы со старыми правилами закрытия блоков

- Request ID: OPUS-CLOSURE-INV-20261206-H1 (от opus). Только чтение; ничего не исправлено.
- Ревизия: HEAD `main` = `f3d9a59c5`, в нём уже есть правка `f3d9a59c5`. Старые формулировки ищутся в тексте HEAD.
- Область: все tracked `*.md` и `READ.ME` (кроме `build2/`, корневого `build/`, `docs/tasks/`, `steps/handoff/`, `LMX_blog/` кроме `LMX_blog/q/current/`, `lmx-dev/kernel-draft/`), `tools/lmx_dev/catalogue.json`, `provenance/**/*.json|*.txt`, примеры `docs/**/*.lm2|*.lmx|*.lm3`. Отдельный раздел — `lmx-dev/kernel-draft/`. Файлы `html/*.html` (отрисовка) не входят.
- Категории: I — живые документы, которые описывают старый `lmx-dev.exe` как действующий сервер (`lmx-dev.exe`, `lmx-dev permit`, `close-window` с exe, `native/verify.py`, «L2-сервер»); после f3d9a59c5 действующий сервер — Python (`tools/lmx_dev/entry.py serve`). A — термин «трейлер» / trailer / закрытие по голове и т.п.; B — `return` как закрывающий; C — обязательное закрытие при спуске на несколько уровней, резцы, «ошибка 13»; D — `end:` описан как закрытие парсером; E — `until:` в позиции завершения; F — пример с `return:` на уровне головы `if:`/`else:`/`while:` сразу после более глубокого тела (эвристика, см. ниже); F-low — `end:` и `---` после спуска на 2+ уровня в примерах (низкий приоритет); G — старые названия разделов и ссылки на них; H — строка без соответствия в RU/EN-двойнике или в двойнике, который не менялся коммитом `f3d9a59c5`, в то время как второй двойник менялся.
- Знак `~` в категории — строка содержит слово отрицания (`не`, `нет`, `без`, `not`, `no longer`, `исчез…` и т.п.); это механический флаг, а не оценка: такие строки могут уже описывать новое правило.
- Цитата — до 112 символов вокруг первого совпадения; трубы экранированы.
- Колонка «двойник» — парный RU/EN файл и строка с тем же ближайшим якорем; «—» значит, что совпадения рядом с тем же якорем нет (тогда строка помечена H).
- Колонка «генерировано из» — для `docs/spec/LMX_semantics.{en,ru}.md` указан источник `provenance/semantics-book.md` (тулза `tools/build_semantics.py`); строки-источники из `provenance/semantics-book.md` перечислены отдельными строками того же файла.
- Эвристика F: `return:` на отступе того же уровня, что и ближайшая строка-заголовок `if:`/`else:`/`while:`/…, если между ними есть более глубокое тело. Смысл не проверен.
- F-low: `end:` в примерах — все строки; `---` — только если сразу после более глубокой строки (спуск на 4+ пробелов). Примеры из `.lm2`/`.lmx` в `docs/core_catalog/` дают тысячи строк `end:`; для них в таблице стоит только сводка по файлу, построчно не перечислено.

## Счётчики по категориям

| категория | строк |
| --- | ---: |
| A | 1020 |
| B | 179 |
| C | 396 |
| D | 255 |
| E | 22 |
| I | 22 |
| F | 1329 |
| F-low | 30295 |
| G | 17 |
| H | 51 |
| строк всего (в таблице ниже) | 3223 |

## Счётчики по файлам

| файл | A | B | C | D | E | I | F | F-low | G | H | всего |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `provenance/parser-tests.json` | 166 | 0 | 39 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 205 |
| `provenance/semantics-sources/l1.txt` | 88 | 9 | 41 | 51 | 2 | 0 | 0 | 0 | 1 | 0 | 192 |
| `provenance/semantics-sources/older.txt` | 88 | 9 | 39 | 51 | 2 | 0 | 0 | 0 | 1 | 0 | 190 |
| `docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 155 | 0 | 0 | 0 | 155 |
| `steps/current.md` | 47 | 8 | 21 | 10 | 0 | 0 | 0 | 0 | 0 | 0 | 86 |
| `steps/defects.md` | 50 | 11 | 9 | 3 | 0 | 0 | 1 | 1 | 0 | 0 | 75 |
| `steps/review-log.md` | 43 | 14 | 9 | 2 | 2 | 0 | 0 | 0 | 0 | 0 | 70 |
| `steps/fable-continuation-20261003.md` | 45 | 4 | 13 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 63 |
| `provenance/grammar.json` | 16 | 1 | 8 | 12 | 2 | 0 | 0 | 0 | 4 | 0 | 43 |
| `docs/spec/patterns/examples/perl_comparison/library_comparisons/shared_dependencies.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 39 | 0 | 0 | 0 | 39 |
| `docs/com.mtk.map/src/collections.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 37 | 0 | 0 | 0 | 37 |
| `docs/spec/LMX_grammar.en.md` | 7 | 4 | 3 | 7 | 1 | 0 | 1 | 2 | 0 | 10 | 35 |
| `html/LMX_grammar.en.md` | 3 | 3 | 2 | 4 | 1 | 0 | 1 | 10 | 2 | 8 | 34 |
| `steps/q54-trailer.md` | 19 | 0 | 5 | 5 | 5 | 0 | 0 | 0 | 0 | 0 | 34 |
| `work_plan.md` | 15 | 7 | 1 | 3 | 1 | 1 | 1 | 0 | 0 | 0 | 29 |
| `provenance/semantics-book.md` | 5 | 2 | 5 | 6 | 0 | 0 | 2 | 8 | 0 | 0 | 28 |
| `dev/pointer_forms/helper/p2911/TEXT-CYCLE-INVENTORY.md` | 17 | 2 | 6 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 26 |
| `docs/com.mtk.map/src/bytes.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 26 | 0 | 0 | 0 | 26 |
| `docs/spec/patterns/LMX_regression_examples.to_fable.en.md` | 0 | 0 | 1 | 0 | 0 | 0 | 15 | 9 | 0 | 0 | 25 |
| `docs/spec/examples/data_frames/README.md` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 23 | 0 | 0 | 24 |
| `steps/named-struct-exec.md` | 12 | 9 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 23 |
| `steps/critical-graph-pointer-fix-20261002.md` | 15 | 2 | 4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 21 |
| `docs/spec/LMX_semantics.en.md` | 1 | 2 | 4 | 4 | 0 | 0 | 2 | 4 | 0 | 3 | 20 |
| `docs/spec/patterns/examples/SBCL_comparison/source/implementations/lmx/shared_dependencies.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 20 | 0 | 0 | 0 | 20 |
| `docs/spec/patterns/examples/julia_comparison/library_comparisons/shared_dependencies.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 20 | 0 | 0 | 0 | 20 |
| `provenance/parser-verification.json` | 14 | 0 | 6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 20 |
| `dev/pointer_forms/haiku/INVENTORY-B.md` | 17 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 19 |
| `html/LMX_grammar.ru.md` | 1 | 0 | 0 | 5 | 0 | 0 | 1 | 10 | 2 | 0 | 19 |
| `steps/named-struct-audit.md` | 8 | 5 | 1 | 4 | 1 | 0 | 0 | 0 | 0 | 0 | 19 |
| `to_sol.archive-2026-12-03.md` | 11 | 1 | 3 | 2 | 2 | 0 | 0 | 0 | 0 | 0 | 19 |
| `docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 17 | 0 | 0 | 0 | 17 |
| `dev/from_build2/sol-opened-admission-sonnet/SYS-TRANSLATE.md` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 16 | 0 | 0 | 16 |
| `docs/com.mtk.map/src/api.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 16 | 0 | 0 | 0 | 16 |
| `docs/spec/LMX_grammar.ru.md` | 6 | 0 | 0 | 7 | 0 | 0 | 1 | 2 | 0 | 0 | 16 |
| `html/LMX_semantics.en.md` | 0 | 3 | 0 | 2 | 0 | 0 | 3 | 5 | 0 | 3 | 16 |
| `steps/critical-graph-namespace-source-layout-20261003.md` | 13 | 2 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 16 |
| `docs/com.mtk.map/src/cursor.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 14 | 0 | 0 | 0 | 14 |
| `steps/witnesses/one-graph-terminal-return-20261117/notes.md` | 9 | 4 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 14 |
| `docs/spec/LMX_semantics.ru.md` | 1 | 1 | 1 | 4 | 0 | 0 | 2 | 4 | 0 | 0 | 13 |
| `docs/spec/patterns/LMX_Fn_Receivers/src/regex/primitives.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 13 | 0 | 0 | 0 | 13 |
| `provenance/grammar-level-audit-20261006.md` | 6 | 0 | 6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 12 |
| `dev/pointer_forms/helper/p2911/TEXT-CYCLE-B.md` | 7 | 2 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 11 |
| `dev/test_migration/haiku/part6/receipt-g9.md` | 11 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 11 |
| `docs/com.mtk.map/src/factory.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 11 | 0 | 0 | 0 | 11 |
| `docs/com.mtk.map/src/values.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 11 | 0 | 0 | 0 | 11 |
| `docs/spec/GENERIC_OPERATIONS.md` | 0 | 0 | 0 | 0 | 0 | 0 | 9 | 2 | 0 | 0 | 11 |
| `docs/spec/patterns/LMX_Design_Patterns19-23.ru.md` | 2 | 2 | 1 | 0 | 0 | 0 | 2 | 2 | 0 | 2 | 11 |
| `lmx-dev/redesign/haiku/FIRST-BUILD-FORMS.md` | 4 | 0 | 2 | 2 | 0 | 0 | 0 | 0 | 3 | 0 | 11 |
| `docs/com.mtk.map/src/scope.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 10 | 0 | 0 | 0 | 10 |
| `docs/com.mtk.map/src/storage.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 10 | 0 | 0 | 0 | 10 |
| `docs/com.mtk.map/src/tags.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 10 | 0 | 0 | 0 | 10 |
| `docs/spec/patterns/LMX_Design_Patterns19-23.en.md` | 2 | 2 | 0 | 0 | 0 | 0 | 2 | 2 | 0 | 2 | 10 |
| `docs/spec/patterns/LMX_Fn_Receivers/src/array_expression_ops.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 10 | 0 | 0 | 0 | 10 |
| `docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardLisp.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 10 | 0 | 0 | 0 | 10 |
| `docs/spec/patterns/examples/julia_comparison/library_comparisons/JI01.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 10 | 0 | 0 | 0 | 10 |
| `docs/spec/patterns/examples/julia_comparison/library_comparisons/JI01_comparision.md` | 0 | 0 | 0 | 0 | 0 | 0 | 10 | 0 | 0 | 0 | 10 |
| `html/LMX_semantics.ru.md` | 0 | 0 | 0 | 2 | 0 | 0 | 3 | 5 | 0 | 0 | 10 |
| `steps/gate-measure-20260927.md` | 8 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 10 |
| `steps/witnesses/node-closers-construction-refusal-20261111/notes.md` | 5 | 0 | 1 | 4 | 0 | 0 | 0 | 0 | 0 | 0 | 10 |
| `tools/lmx_dev/previous-lmx-implementation/README.md` | 0 | 0 | 0 | 0 | 0 | 10 | 0 | 0 | 0 | 0 | 10 |
| `docs/spec/L2_L3_CODING_INSTRUCTION.md` | 2 | 4 | 0 | 1 | 0 | 0 | 2 | 0 | 0 | 0 | 9 |
| `docs/spec/patterns/05_cloud_and_resilience/extended_comparisons/097_retry_library_implementation_generalized_comparision.md` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 9 | 0 | 0 | 9 |
| `docs/spec/patterns/LMX_Design_Patterns10-18.en.md` | 1 | 1 | 0 | 0 | 0 | 0 | 4 | 2 | 0 | 1 | 9 |
| `docs/spec/patterns/LMX_Design_Patterns10-18.ru.md` | 1 | 1 | 0 | 0 | 0 | 0 | 4 | 2 | 0 | 1 | 9 |
| `steps/d105-native.md` | 6 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 9 |
| `dev/from_build2/sol-signature-sonnet/RESPONSE.md` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 8 | 0 | 0 | 8 |
| `docs/com.mtk.map/examples/storage_cases.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 8 | 0 | 0 | 0 | 8 |
| `docs/spec/patterns/LMX_Fn_Receivers/src/adapter_frames.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 8 | 0 | 0 | 0 | 8 |
| `docs/spec/patterns/LMX_Fn_Receivers/src/collections.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 8 | 0 | 0 | 0 | 8 |
| `docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardNumeric.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 8 | 0 | 0 | 0 | 8 |
| `docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 8 | 0 | 0 | 0 | 8 |
| `docs/spec/patterns/LMX_Fn_Receivers/src/sequences.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 8 | 0 | 0 | 0 | 8 |
| `lmx-dev/bootstrap/VERIFICATION.md` | 4 | 3 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 8 |
| `steps/prepared-primary-bodies-20261022.md` | 7 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 8 |
| `steps/witnesses/m8-preparation-20261113/notes.md` | 6 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 8 |
| `steps/witnesses/p0-unified-documents-20261113/notes.md` | 5 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 8 |
| `READ.ME` | 5 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 7 |
| `dev/pointer_forms/helper/p2911/SQUARE-INVENTORY.md` | 5 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 7 |
| `dev/pointer_forms/helper/p2911/TEXT-CYCLE-D.md` | 5 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 7 |
| `dev/test_migration/haiku/part6/receipt-summary-70.md` | 7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 7 |
| `docs/com.mtk.map/examples/tag_cases.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 7 | 0 | 0 | 0 | 7 |
| `docs/com.mtk.map/p0/incremental.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 7 | 0 | 0 | 0 | 7 |
| `docs/com.mtk.map/src/dictionary.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 7 | 0 | 0 | 0 | 7 |
| `docs/short/GRAMMAR.md` | 2 | 1 | 1 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 7 |
| `steps/working-state-7b.md` | 7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 7 |
| `dev/build_policy/haiku/build-host-inventory-20261206.md` | 4 | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 6 |
| `dev/pointer_forms/helper/p2911/strings2-two-fixture-trees.md` | 3 | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 6 |
| `docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardObjects.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 6 | 0 | 0 | 0 | 6 |
| `docs/spec/patterns/LMX_Fn_Receivers/src/regex/combinators.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 6 | 0 | 0 | 0 | 6 |
| `docs/spec/patterns/LMX_examples_and_analogies.ru.md` | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 3 | 0 | 0 | 6 |
| `docs/spec/patterns/examples/julia_comparison/library_comparisons/JI02_comparision.md` | 0 | 0 | 0 | 0 | 0 | 0 | 5 | 1 | 0 | 0 | 6 |
| `docs/spec/patterns/examples/perl_comparison/library_comparisons/PI01_comparision.md` | 0 | 0 | 0 | 0 | 0 | 0 | 6 | 0 | 0 | 0 | 6 |
| `docs/spec/patterns/examples/perl_comparison/library_comparisons/PI02_comparision.md` | 0 | 0 | 0 | 0 | 0 | 0 | 4 | 2 | 0 | 0 | 6 |
| `docs/spec/patterns/examples/perl_comparison/library_comparisons/source/lmx/PI01.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 6 | 0 | 0 | 0 | 6 |
| `html/LMX_semantics_guide.en.md` | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 1 | 6 |
| `lmx-dev/bootstrap/README.md` | 1 | 0 | 0 | 3 | 0 | 0 | 1 | 1 | 0 | 0 | 6 |
| `provenance/s2_entry_sites_checklist.md` | 3 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 6 |
| `steps/merge-parts-193.md` | 4 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 6 |
| `steps/tickets/used-path-inventory-20261020.md` | 1 | 0 | 5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 6 |
| `steps/witnesses/blank-line-block-border-20261121/notes.md` | 3 | 0 | 1 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 6 |
| `dev/pointer_forms/helper/p2911/GATE-LANGUAGE-WORDS.md` | 3 | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 5 |
| `dev/test_migration/helper/sprint40_status.md` | 1 | 0 | 1 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 5 |
| `docs/spec/patterns/09_functional_computation/084_execute_around_comparision.en.md` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 4 | 0 | 0 | 5 |
| `docs/spec/patterns/09_functional_computation/084_execute_around_comparision.md` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 4 | 0 | 0 | 5 |
| `docs/spec/patterns/LMX_Fn_Receivers/src/generic_functions.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 5 | 0 | 0 | 0 | 5 |
| `docs/spec/patterns/examples/SBCL_comparison/S24_comparision.md` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 5 | 0 | 0 | 5 |
| `docs/spec/patterns/examples/julia_comparison/library_comparisons/JI02.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 5 | 0 | 0 | 0 | 5 |
| `docs/spec/patterns/examples/perl_comparison/library_comparisons/PI07_comparision.md` | 0 | 0 | 0 | 0 | 0 | 0 | 4 | 1 | 0 | 0 | 5 |
| `from_coder.md` | 2 | 1 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 5 |
| `steps/array-receiver-20261011.md` | 0 | 0 | 5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 5 |
| `steps/k03-head-roles-20261001.md` | 3 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 5 |
| `steps/local-method-declaration-collection-20261009.md` | 4 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 5 |
| `steps/receiver-routes-census-20261010.md` | 2 | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 5 |
| `steps/t7-lexical-projection-20261008.md` | 5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 5 |
| `steps/table-receiver.md` | 5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 5 |
| `steps/witnesses/m10-call-launch-20261116/notes.md` | 0 | 0 | 3 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 5 |
| `docs/com.mtk.map/p0/cases.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 4 | 0 | 0 | 0 | 4 |
| `docs/core_catalog/help/FORMAT.md` | 1 | 2 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 4 |
| `docs/spec/LMX_semantics_guide.en.md` | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 1 | 4 |
| `docs/spec/implementation-notes.en.md` | 1 | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 4 |
| `docs/spec/implementation-notes.ru.md` | 1 | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 4 |
| `docs/spec/patterns/10_algorithms/102_topological_sort_comparision.en.md` | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 1 | 0 | 0 | 4 |
| `docs/spec/patterns/10_algorithms/102_topological_sort_comparision.md` | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 1 | 0 | 0 | 4 |
| `docs/spec/patterns/LMX_Fn_Receivers/src/generic_runtime.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 4 | 0 | 0 | 0 | 4 |
| `docs/spec/patterns/LMX_Fn_Receivers/src/regex/operations.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 4 | 0 | 0 | 0 | 4 |
| `docs/spec/patterns/LMX_Fn_Receivers/src/sequences_core.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 4 | 0 | 0 | 0 | 4 |
| `docs/spec/patterns/LMX_Fn_Receivers/src/sequences_selection.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 4 | 0 | 0 | 0 | 4 |
| `docs/spec/patterns/examples/SBCL_comparison/library_comparisons/SI01_comparision.md` | 0 | 0 | 0 | 0 | 0 | 0 | 4 | 0 | 0 | 0 | 4 |
| `docs/spec/patterns/examples/SBCL_comparison/source/implementations/lmx/SI01.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 4 | 0 | 0 | 0 | 4 |
| `docs/spec/patterns/examples/perl_comparison/library_comparisons/source/lmx/PI02.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 4 | 0 | 0 | 0 | 4 |
| `docs/spec/patterns/examples/perl_comparison/library_comparisons/source/lmx/PI07.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 4 | 0 | 0 | 0 | 4 |
| `html/LMX_semantics_guide.ru.md` | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | 4 |
| `html/operators/basic.ru.md` | 1 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 1 | 1 | 4 |
| `html/operators/code-jit.en.md` | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 4 |
| `html/operators/os-path.en.md` | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 4 |
| `plan_critical_graph_bug_critical_pointer_to_struct_bug_fix.md` | 3 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 4 |
| `steps/docs-edits-log.md` | 1 | 1 | 1 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 4 |
| `steps/fable-checkpoint-20261003.md` | 4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 4 |
| `steps/generated-diagnostic-migration-20260930.md` | 2 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 4 |
| `steps/load-dirty-type-vs-spec.md` | 3 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 4 |
| `steps/native-selfbuild-20260930.md` | 2 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 4 |
| `steps/qualifier-receivers-20261010.md` | 4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 4 |
| `steps/send-ref-172.md` | 0 | 0 | 4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 4 |
| `steps/source-defining-identity-20261009.md` | 4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 4 |
| `steps/witnesses/fix276-20261104/notes.md` | 3 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 4 |
| `steps/witnesses/fix307-20261108/notes.md` | 2 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 4 |
| `steps/witnesses/graph-fixtures-into-data-20261111/notes.md` | 2 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 4 |
| `steps/witnesses/m14-no-place-signs-20261117/notes.md` | 1 | 0 | 2 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 4 |
| `dev/pointer_forms/helper/p2911/SQUARE-A.md` | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 |
| `dev/pointer_forms/helper/p2911/TEXT-CYCLE-A.md` | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 |
| `dev/pointer_forms/helper/p2911/TEXT-CYCLE-C.md` | 0 | 0 | 2 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 3 |
| `dev/pointer_forms/helper/p2911/l2-forms-probes.md` | 0 | 0 | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 3 |
| `dev/structural_call/sonnet/TRACES-S1.md` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | 3 |
| `dev/test_migration/haiku/part6/d68/receipt-68-1.md` | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 |
| `dev/test_migration/haiku/part6/d69/receipt-69-1.md` | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 |
| `dev/test_migration/haiku/part6/d71/receipt-71-2.md` | 2 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 3 |
| `dev/test_migration/haiku/part6/summary_nz.md` | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 |
| `docs/com.mtk.map/p0/README.md` | 1 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 3 |
| `docs/com.mtk.map/src/concurrency.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | 0 | 3 |
| `docs/com.mtk.map/src/io.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | 0 | 3 |
| `docs/com.mtk.map/src/transfer.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | 0 | 3 |
| `docs/core_catalog/GROUPED_ADAPTERS.ru.md` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | 3 |
| `docs/core_catalog/help/README.md` | 1 | 1 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 3 |
| `docs/core_catalog/validation/README.ru.md` | 0 | 0 | 2 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 3 |
| `docs/spec/CORE.md` | 1 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 |
| `docs/spec/patterns/02_architecture_and_boundaries/014_blackboard_comparision.en.md` | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | 0 | 3 |
| `docs/spec/patterns/02_architecture_and_boundaries/014_blackboard_comparision.md` | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | 0 | 3 |
| `docs/spec/patterns/02_architecture_and_boundaries/examples/lmx/014_blackboard.lm3` | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | 0 | 3 |
| `docs/spec/patterns/09_functional_computation/082_monad_comparision.en.md` | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | 0 | 3 |
| `docs/spec/patterns/09_functional_computation/082_monad_comparision.md` | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | 0 | 3 |
| `docs/spec/patterns/09_functional_computation/083_trampoline_comparision.en.md` | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 1 | 0 | 0 | 3 |
| `docs/spec/patterns/09_functional_computation/083_trampoline_comparision.md` | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 1 | 0 | 0 | 3 |
| `docs/spec/patterns/10_algorithms/100_lower_bound_comparision.md` | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 1 | 0 | 0 | 3 |
| `docs/spec/patterns/10_algorithms/105_dijkstra_comparision.en.md` | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 1 | 0 | 0 | 3 |
| `docs/spec/patterns/10_algorithms/105_dijkstra_comparision.md` | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 1 | 0 | 0 | 3 |
| `docs/spec/patterns/10_algorithms/examples/lmx/common/102_topological_sort.lm3` | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | 0 | 3 |
| `docs/spec/patterns/11_chain_of_responsibility_comparison.en.md` | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | 0 | 3 |
| `docs/spec/patterns/11_chain_of_responsibility_comparison.md` | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | 0 | 3 |
| `docs/spec/patterns/11_state_and_simulation_patterns/106_double_buffer_comparision.en.md` | 0 | 0 | 1 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 3 |
| `docs/spec/patterns/11_state_and_simulation_patterns/107_dirty_flag_comparision.en.md` | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | 0 | 3 |
| `docs/spec/patterns/11_state_and_simulation_patterns/107_dirty_flag_comparision.md` | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | 0 | 3 |
| `docs/spec/patterns/LMX_Design_Patterns.en.md` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | 3 |
| `docs/spec/patterns/LMX_Design_Patterns.ru.md` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | 3 |
| `docs/spec/patterns/LMX_Fn_Receivers/src/coreComparisonGroups.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | 0 | 3 |
| `docs/spec/patterns/LMX_Fn_Receivers/src/generic_combinators.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | 0 | 3 |
| `docs/spec/patterns/LMX_Fn_Receivers/src/generic_wrappers.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | 0 | 3 |
| `docs/spec/patterns/examples/SBCL_comparison/library_comparisons/SI02_comparision.md` | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | 0 | 3 |
| `docs/spec/patterns/examples/SBCL_comparison/library_comparisons/SI04_comparision.md` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 2 | 0 | 0 | 3 |
| `docs/spec/patterns/examples/SBCL_comparison/source/implementations/lmx/SI02.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | 0 | 3 |
| `docs/spec/patterns/examples/SBCL_comparison/tools/verify_manifest.lm2` | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | 0 | 3 |
| `docs/spec/patterns/examples/julia_comparison/library_comparisons/JI03_comparision.md` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 2 | 0 | 0 | 3 |
| `docs/spec/patterns/examples/julia_comparison/library_comparisons/JI04_comparision.md` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 2 | 0 | 0 | 3 |
| `docs/spec/patterns/examples/perl_comparison/P20_comparision.md` | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | 0 | 3 |
| `docs/spec/patterns/examples/perl_comparison/P24_comparision.md` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 2 | 0 | 0 | 3 |
| `html/operators/image-gpu--drawing-01.en.md` | 0 | 0 | 1 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 3 |
| `steps/free-names.md` | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 |
| `steps/interpreters-callable-parity-t6t7.md` | 2 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 |
| `steps/named-actuals.md` | 2 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 |
| `steps/native-call-context-20261021.md` | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 |
| `steps/next-phase-195.md` | 1 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 |
| `steps/witnesses/fix255-20261102/notes.md` | 0 | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 |
| `steps/witnesses/fix260-20261102/notes.md` | 0 | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 |
| `steps/witnesses/graph-explicit-paths-20261116/notes.md` | 0 | 0 | 2 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 3 |
| `steps/witnesses/l2-retype-command-20261123/notes.md` | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 |
| `steps/witnesses/whole-empty-20261109/notes.md` | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 |
| `third_party/lmx_c99_compact/vendor/pdfio/CHANGES.md` | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 |
| `AGENTS.md` | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 |
| `design/astra/redesign.md` | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 |
| `design/text-cycle/DESIGN-TEXT-CYCLE.md` | 1 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 2 |
| `dev/application_sandboxes/check_coverage/README.md` | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 0 | 2 |
| `dev/documentation/astra/2026-12-04-documentation-check.md` | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 2 |
| `dev/graph_interp/BODY_NODES.md` | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 |
| `dev/physical_write/sonnet/controls2/visibility/README.md` | 0 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 |
| `dev/pointer_forms/helper/p2911/SIGNATURE-CONSTRUCTOR-INVENTORY.md` | 0 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 |
| `dev/pointer_forms/helper/p2911/SQUARE-G.md` | 0 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 |
| `dev/pointer_forms/helper/p2911/TRIPLE-QUOTES-INVENTORY.md` | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 |
| `dev/pointer_forms/helper/p2911/battery-str07/item10/REPORT.md` | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 2 |
| `dev/pointer_forms/helper/p2911/converter-walker-findings.md` | 0 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 |
| `dev/pointer_forms/helper/p2911/l1-removal-list.md` | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 |
| `dev/pointer_forms/helper/p2911/old-abi-architecture.md` | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 |
| `dev/pointer_forms/helper/p2911/registry-unit-probes.md` | 1 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 2 |
| `dev/pointer_forms/helper/p2911/strings2-four-records.md` | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 |
| `dev/script_ports/haiku/p10/receipts/RECEIPT-item10-tests.md` | 0 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 |
| `docs/com.mtk.map/p0/adapter.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 2 |
| `docs/com.mtk.map/src/anchors.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 2 |
| `docs/com.mtk.map/validation/README.md` | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 2 |
| `docs/core_catalog/types/native_adapters/abi_bool.lm2` | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 2 |
| `docs/core_catalog/types/native_adapters/abi_char.lm2` | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 2 |
| `docs/core_catalog/types/native_adapters/abi_fast16.lm2` | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 2 |
| `docs/core_catalog/types/native_adapters/abi_fast32.lm2` | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 2 |
| `docs/core_catalog/types/native_adapters/abi_fast64.lm2` | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 2 |
| `docs/core_catalog/types/native_adapters/abi_fast8.lm2` | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 2 |
| `docs/core_catalog/types/native_adapters/abi_i16.lm2` | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 2 |
| `docs/core_catalog/types/native_adapters/abi_i32.lm2` | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 2 |
| `docs/core_catalog/types/native_adapters/abi_i64.lm2` | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 2 |
| `docs/core_catalog/types/native_adapters/abi_i8.lm2` | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 2 |
| `docs/core_catalog/types/native_adapters/abi_int.lm2` | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 2 |
| `docs/core_catalog/types/native_adapters/abi_intmax.lm2` | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 2 |
| `docs/core_catalog/types/native_adapters/abi_intptr.lm2` | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 2 |
| `docs/core_catalog/types/native_adapters/abi_least16.lm2` | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 2 |
| `docs/core_catalog/types/native_adapters/abi_least32.lm2` | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 2 |
| `docs/core_catalog/types/native_adapters/abi_least64.lm2` | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 2 |
| `docs/core_catalog/types/native_adapters/abi_least8.lm2` | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 2 |
| `docs/core_catalog/types/native_adapters/abi_llong.lm2` | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 2 |
| `docs/core_catalog/types/native_adapters/abi_long.lm2` | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 2 |
| `docs/core_catalog/types/native_adapters/abi_ptrdiff.lm2` | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 2 |
| `docs/core_catalog/types/native_adapters/abi_schar.lm2` | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 2 |
| `docs/core_catalog/types/native_adapters/abi_short.lm2` | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 2 |
| `docs/core_catalog/types/native_adapters/abi_sig_atomic.lm2` | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 2 |
| `docs/core_catalog/types/native_adapters/abi_size.lm2` | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 2 |
| `docs/core_catalog/types/native_adapters/abi_u16.lm2` | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 2 |
| `docs/core_catalog/types/native_adapters/abi_u32.lm2` | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 2 |
| `docs/core_catalog/types/native_adapters/abi_u64.lm2` | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 2 |
| `docs/core_catalog/types/native_adapters/abi_u8.lm2` | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 2 |
| `docs/core_catalog/types/native_adapters/abi_uchar.lm2` | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 2 |
| `docs/core_catalog/types/native_adapters/abi_ufast16.lm2` | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 2 |
| `docs/core_catalog/types/native_adapters/abi_ufast32.lm2` | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 2 |
| `docs/core_catalog/types/native_adapters/abi_ufast64.lm2` | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 2 |
| `docs/core_catalog/types/native_adapters/abi_ufast8.lm2` | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 2 |
| `docs/core_catalog/types/native_adapters/abi_uint.lm2` | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 2 |
| `docs/core_catalog/types/native_adapters/abi_uintmax.lm2` | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 2 |
| `docs/core_catalog/types/native_adapters/abi_uintptr.lm2` | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 2 |
| `docs/core_catalog/types/native_adapters/abi_uleast16.lm2` | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 2 |
| `docs/core_catalog/types/native_adapters/abi_uleast32.lm2` | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 2 |
| `docs/core_catalog/types/native_adapters/abi_uleast64.lm2` | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 2 |
| `docs/core_catalog/types/native_adapters/abi_uleast8.lm2` | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 2 |
| `docs/core_catalog/types/native_adapters/abi_ullong.lm2` | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 2 |
| `docs/core_catalog/types/native_adapters/abi_ulong.lm2` | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 2 |
| `docs/core_catalog/types/native_adapters/abi_ushort.lm2` | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 2 |
| `docs/core_catalog/types/native_adapters/abi_wchar.lm2` | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 2 |
| `docs/core_catalog/types/native_adapters/abi_wint.lm2` | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 2 |
| `docs/short/SEMANTICS.md` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 2 |
| `docs/spec/L2_spec_en.md` | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 2 |
| `docs/spec/LMX_semantics_guide.ru.md` | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 2 |
| `docs/spec/patterns/04_events_and_consistency/012_event_sourcing_comparision.en.md` | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 2 |
| `docs/spec/patterns/04_events_and_consistency/012_event_sourcing_comparision.md` | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 2 |
| `docs/spec/patterns/04_events_and_consistency/041_saga_comparision.en.md` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 2 |
| `docs/spec/patterns/04_events_and_consistency/041_saga_comparision.md` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 2 |
| `docs/spec/patterns/04_events_and_consistency/examples/lmx/012_event_sourcing.lm3` | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 2 |
| `docs/spec/patterns/05_cloud_and_resilience/054_competing_consumers_comparision.en.md` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 0 | 0 | 2 |
| `docs/spec/patterns/05_cloud_and_resilience/054_competing_consumers_comparision.md` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 0 | 0 | 2 |
| `docs/spec/patterns/09_functional_computation/examples/lmx/procedural/082_monad.lm3` | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 2 |
| `docs/spec/patterns/09_visitor_comparison.en.md` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 2 |
| `docs/spec/patterns/09_visitor_comparison.md` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 2 |
| `docs/spec/patterns/10_algorithms/100_lower_bound_comparision.en.md` | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 2 |
| `docs/spec/patterns/10_algorithms/101_breadth_first_search_comparision.en.md` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 0 | 0 | 2 |
| `docs/spec/patterns/10_algorithms/101_breadth_first_search_comparision.md` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 0 | 0 | 2 |
| `docs/spec/patterns/10_algorithms/103_union_find_comparision.en.md` | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 2 |
| `docs/spec/patterns/10_algorithms/103_union_find_comparision.md` | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 2 |
| `docs/spec/patterns/10_algorithms/104_edit_distance_comparision.en.md` | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 2 |
| `docs/spec/patterns/10_algorithms/104_edit_distance_comparision.md` | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 2 |
| `docs/spec/patterns/10_algorithms/examples/lmx/100_lower_bound.lm3` | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 2 |
| `docs/spec/patterns/11_state_and_simulation_patterns/106_double_buffer_comparision.md` | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 2 |
| `docs/spec/patterns/22_mediator_comparison.en.md` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 2 |
| `docs/spec/patterns/22_mediator_comparison.md` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 2 |
| `docs/spec/patterns/LMX_Fn_Receivers/src/coreGenericOperations.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 2 |
| `docs/spec/patterns/LMX_Fn_Receivers/src/fn_operand.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 2 |
| `docs/spec/patterns/LMX_Fn_Receivers/src/regex/source.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 2 |
| `docs/spec/patterns/LMX_Fn_Receivers/src/regex/support.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 2 |
| `docs/spec/patterns/LMX_Fn_Receivers/src/regex/text.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 2 |
| `docs/spec/patterns/OPERAND_LIBRARY_REVIEW.md` | 0 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 |
| `docs/spec/patterns/examples/SBCL_comparison/S03_comparision.md` | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 2 |
| `docs/spec/patterns/examples/SBCL_comparison/S21_comparision.md` | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 2 |
| `docs/spec/patterns/examples/SBCL_comparison/library_comparisons/SI03_comparision.md` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 2 |
| `docs/spec/patterns/examples/haskell_comparision/V02_comparision.md` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 0 | 0 | 2 |
| `docs/spec/patterns/examples/julia_comparison/J06_comparision.md` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 0 | 0 | 2 |
| `docs/spec/patterns/examples/julia_comparison/J07_comparision.md` | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 2 |
| `docs/spec/patterns/examples/julia_comparison/J09_comparision.md` | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 2 |
| `docs/spec/patterns/examples/julia_comparison/J11_comparision.md` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 0 | 0 | 2 |
| `docs/spec/patterns/examples/julia_comparison/J14_comparision.md` | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 2 |
| `docs/spec/patterns/examples/julia_comparison/J17_comparision.md` | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 2 |
| `docs/spec/patterns/examples/julia_comparison/J18_comparision.md` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 0 | 0 | 2 |
| `docs/spec/patterns/examples/julia_comparison/J20_comparision.md` | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 2 |
| `docs/spec/patterns/examples/julia_comparison/J27_comparision.md` | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 2 |
| `docs/spec/patterns/examples/library_comparisons/h07_evaluation_modes_comparision.md` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 0 | 0 | 2 |
| `docs/spec/patterns/examples/perl_comparison/P07_comparision.md` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 0 | 0 | 2 |
| `docs/spec/patterns/examples/perl_comparison/P15_comparision.md` | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 2 |
| `docs/spec/patterns/examples/perl_comparison/library_comparisons/PI03_comparision.md` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 2 |
| `docs/spec/patterns/examples/perl_comparison/source/lmx/procedural/P15.lm3` | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 2 |
| `docs/spec/patterns/examples/perl_comparison/source/lmx/procedural/P20.lm3` | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 2 |
| `docs/spec/tools/register_expression_slices_examples.lm2` | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 2 |
| `html/introduction.en.md` | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 2 |
| `html/operators/basic.en.md` | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 2 |
| `html/operators/document-hdf5.en.md` | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 2 |
| `html/operators/hash.en.md` | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 2 |
| `html/operators/image--animation.en.md` | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 2 |
| `html/operators/image-gpu--synchronization.en.md` | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 2 |
| `html/operators/math-linear--bounds.en.md` | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 2 |
| `html/operators/net--sockets.en.md` | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 2 |
| `html/operators/net-discovery.ru.md` | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 2 |
| `html/operators/net-tls.en.md` | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 2 |
| `lmx-dev/redesign/fable/bootstrap-probe/REPORT.md` | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 |
| `lmx-dev/redesign/haiku/PLAN-V3-INVENTORY.md` | 1 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 2 |
| `next_core_tasks_v3_checklist.md` | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 |
| `provenance/semantics-inventory.json` | 0 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 |
| `selfbuild/README.md` | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 |
| `steps/gate-fallback-audit-20260926.md` | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 |
| `steps/implements-s7.md` | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 |
| `steps/interpreter-throw-20261010.md` | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 |
| `steps/l3-migration-inventory.md` | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 |
| `steps/native-result-producer-20261021.md` | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 |
| `steps/path-full-cursor-20261019.md` | 0 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 |
| `steps/root-walk-coverage.md` | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 |
| `steps/source-declaration-order-20261009.md` | 0 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 |
| `steps/tickets/parser_level_forms_research.md` | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 |
| `steps/witnesses/binding-callables-slice2-20261121/notes.md` | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 2 |
| `steps/witnesses/binding-callables-step1-20261119/notes.md` | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 |
| `steps/witnesses/fix221-20261025/notes.md` | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 |
| `steps/witnesses/fix224-20261025/notes.md` | 0 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 |
| `steps/witnesses/fix285-20261106/notes.md` | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 |
| `steps/witnesses/graph-machine-20261109/notes.md` | 0 | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 2 |
| `steps/witnesses/m10-code-places-step1-20261117/notes.md` | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 2 |
| `steps/witnesses/m10-data-first-20261117/notes.md` | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 2 |
| `steps/witnesses/m10-full-values-20261115/notes.md` | 0 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 |
| `steps/witnesses/m10-throws-graph-20261117/notes.md` | 0 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 |
| `steps/witnesses/m10-unified-data-20261115/notes.md` | 0 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 |
| `steps/witnesses/m8-preserved-groups-20261113/notes.md` | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 |
| `steps/witnesses/m8-whole-fields-20261113/notes.md` | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 |
| `steps/witnesses/one-graph-checks-module-20261118/notes.md` | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 2 |
| `steps/witnesses/one-graph-expression-analysis-20261118/notes.md` | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 2 |
| `steps/witnesses/one-graph-level2-record-20261118/notes.md` | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 2 |
| `steps/witnesses/one-graph-modifiers-data-20261118/notes.md` | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 2 |
| `steps/witnesses/one-graph-typed-literals-20261118/notes.md` | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 2 |
| `to_codex.md` | 0 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 |
| `AGENT_RULES.md` | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 1 |
| `design/astra/comparison.md` | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| `design/astra/work_plan.md` | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| `dev/application_sandboxes/sbcl_manifest/README.md` | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 1 |
| `dev/docs_short/haiku/FN-SUB-20261130-01.md` | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| `dev/from_build2/sol-compiled-compound-sonnet/notes.md` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 |
| `dev/from_build2/sol-opened-admission-sonnet/C9-ABI-INTERFACE.md` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 |
| `dev/from_build2/sol-scope-audit-6mQIUJ7R/current-checkpoint.md` | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 1 |
| `dev/from_build2/sol-sys-compile-haiku/index.md` | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 1 |
| `dev/l1src_sandbox/README.md` | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| `dev/leaf_writer/haiku/l1_2_sites/NOTES.md` | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| `dev/linux_bootstrap/seed_recovery/FRONTEND_FOREIGN_ACTUALS.md` | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| `dev/names_p1_2/sonnet/NOTE.md` | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| `dev/physical_write/sonnet/CONTROLS-BASE.md` | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 1 |
| `dev/pointer_forms/helper/p2911/GROUPING-A.md` | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| `dev/pointer_forms/helper/p2911/GROUPING-REMAINDERS.md` | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| `dev/pointer_forms/helper/p2911/HEAD-ROLE-MATRIX.md` | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| `dev/pointer_forms/helper/p2911/NAMES-KEYS-H.md` | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| `dev/pointer_forms/helper/p2911/NAMES-ROWS-BY-NORM.md` | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| `dev/pointer_forms/helper/p2911/SQUARE-B.md` | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| `dev/pointer_forms/helper/p2911/battery-str07/item-gamma.md` | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| `dev/pointer_forms/helper/p2911/frontend-prelude-facts.md` | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| `dev/pointer_forms/helper/p2911/k27b-stage-root-channel.md` | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| `dev/pointer_forms/helper/p2911/l1-constants-plan.md` | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| `dev/pointer_forms/helper/p2911/l1-live-headers-prototype.md` | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| `dev/pointer_forms/helper/p2911/l1-live-headers-shape.md` | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| `dev/pointer_forms/helper/p2911/strings2-p0-REPORT.md` | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| `dev/pointer_forms/helper/p2911/z4-windows-plan.md` | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 1 |
| `dev/structural_call/fable/helper/RESULT.md` | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| `dev/structural_call/fable/helper2/RESULT.md` | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| `dev/test_migration/haiku/open-questions.md` | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| `dev/test_migration/haiku/part4/RULES-509351e06.md` | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| `dev/test_migration/haiku/part4/questions-part4.md` | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| `dev/test_migration/haiku/part6/d54/receipt-54.md` | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| `dev/test_migration/haiku/part6/d66/receipt-66.md` | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| `dev/test_migration/haiku/receipt-rework-19.md` | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| `dev/test_migration/haiku/receipt-rework-22.md` | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| `dev/test_migration/haiku/rework/RULES-a48921a72.md` | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| `dev/test_migration/sonnet/RULES.md` | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| `docs/com.mtk.map/README.md` | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| `docs/com.mtk.map/p0/example.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/com.mtk.map/p0/subscriber.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/com.mtk.map/src/bunch_metadata.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/ARCHITECTURE.ru.md` | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/acoustic_jansson.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/acoustic_liquid_dsp.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/acoustic_quiet.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/archives_cmp.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/archives_kuba_zip.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/archives_lzma_sdk.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/archives_mpack.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/archives_nanopb.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/archives_zstd.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/base_cephes.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/base_cmpfit.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/base_cquadpack.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/base_curl.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/base_decnumber.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/base_kissfft.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/base_klib.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/base_libsodium.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/base_libtommath.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/base_linmath.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/base_mbedtls.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/base_mpdecimal.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/base_sljit.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/base_sobol.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/base_sparse_grid_hw.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/base_sqlite3.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/base_stb.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/base_stc.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/base_stroud_rule.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/base_tinyspline.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/base_wavelib.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/base_xoshiro.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/base_zlib.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/bundles_extra_cute_aseprite.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/bundles_extra_cute_c2.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/bundles_extra_cute_net.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/bundles_extra_cute_png.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/bundles_extra_cute_sound.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/bundles_extra_cute_spritebatch.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/bundles_extra_cute_sync.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/bundles_extra_cute_tiled.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/bundles_extra_ea_libc.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/bundles_extra_gb.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/channel_codes_libcorrect.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/control_extra_coremqtt.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/control_extra_fixkalman.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/control_extra_fusion.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/control_extra_libcanard.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/control_extra_lwip.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/control_extra_nanomodbus.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/control_extra_pid.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/core_helpers_ryu.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/core_helpers_tlsf.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/databases_hiredis.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/databases_mongo_c_driver.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/documents_cgltf.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/documents_ezxml.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/documents_fast_obj.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/documents_gumbo.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/documents_libyaml.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/documents_md4c.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/documents_pdfgen.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/documents_tomlc99.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/documents_yxml.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/embeddings_static_embeddings.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/extras_cglm.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/extras_qrcodegen.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/extras_quirc.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/extras_tiny_regex_c.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/extras_tinyfiledialogs.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/extras_whereami.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/genann_genann.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/geospatial_geodesic.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/geospatial_h3.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/geospatial_minmea.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/geospatial_rtree.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/geospatial_shapelib.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/graphics_gifdec.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/graphics_libspng.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/graphics_lodepng.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/graphics_microui.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/graphics_msf_gif.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/graphics_nanojpeg.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/graphics_nuklear.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/graphics_olive.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/graphics_qoi.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/graphics_sokol.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/graphics_tjpgdec.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/graphics_tpng.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/http_parser_llhttp.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/kann_kann.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/knowledge_extra_libdmtx.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/knowledge_extra_liblbfgs.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/knowledge_extra_libtiff.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/knowledge_extra_libxls.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/knowledge_extra_matio.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/knowledge_extra_pcre2.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/media_TinySoundFont.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/media_dr_flac.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/media_dr_mp3.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/media_dr_wav.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/media_h264bsd.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/media_jo_gif.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/media_jo_mp1.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/media_jo_mpeg.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/media_libwebp.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/media_miniaudio.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/media_minih264.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/media_minimp3.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/media_nestegg.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/media_pl_mpeg.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/micro_mlp_afan_neural_network.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/micro_mlp_tinn.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/netsurf_extra_libcss.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/netsurf_extra_libdom.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/netsurf_extra_libhubbub.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/netsurf_extra_libnsbmp.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/netsurf_extra_libnsgif.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/netsurf_extra_libparserutils.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/netsurf_extra_libsvgtiny.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/netsurf_extra_libwapcaplet.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/network_extra_cares.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/network_extra_libevent.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/network_extra_mdns.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/nnom_nnom.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/numeric_extra_cminpack.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/numeric_extra_fp16.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/numeric_extra_imath.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/numeric_extra_libbf.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/numeric_extra_libfixmath.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/numeric_extra_libfixmatrix.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/numeric_extra_libtomfloat.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/numeric_extra_pcg_c.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/numeric_extra_pffft.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/numeric_extra_softfloat.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/orbits_sgp4.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/pdf_extra_pdfio.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/platform_extra_apr.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/platform_extra_apr_util.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/platform_extra_sdl3.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/postgresql_postgresql_libpq.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/science_extra_erfa.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/science_extra_liblsoda.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/scientific_formats_hdf5.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/scientific_formats_libxml2.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/scientific_formats_netcdf.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/scientific_formats_pnetcdf.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/sqlite_vec_sqlite_vec.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/storage_extra_fatfs.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/storage_extra_flashdb.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/storage_extra_heatshrink.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/storage_extra_littlefs.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/storage_extra_qcbor.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/storage_extra_spiffs.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/storage_extra_tinycbor.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/systems_cjson.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/systems_dyad.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/systems_enet.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/systems_jsmn.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/systems_libssh2.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/systems_libvterm.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/systems_lz4.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/systems_microtar.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/systems_miniz.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/systems_monocypher.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/systems_tinycthread.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/systems_tinydir.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/tensors_mint.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/tensors_utensil.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/text_hash_extra_inih.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/text_hash_extra_isocline.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/text_hash_extra_libccd.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/text_hash_extra_libdivsufsort.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/text_hash_extra_libtess2.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/text_hash_extra_libunibreak.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/text_hash_extra_xxhash_modern.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/text_paths_cwalk.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/text_paths_utf8.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/xlsxio_expat.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/xlsxio_minizip.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/bindings/xlsxio_xlsxio.help.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/core_catalog/types/abi_types.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/runtime_server/examples/01_table_and_tree.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/runtime_server/examples/06_hot_replace.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/runtime_server/src/catalogue.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/GENERIC_EQUALITY.md` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/MONADIC_OPERATIONS.md` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/OPERATION_FORMS.md` | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| `docs/spec/REVIEW_NOTES.md` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 |
| `docs/spec/examples/catch_shared_handlers.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/examples/data_frames/004_recursive_own_data.lm3` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/examples/data_frames/doc_examples/src/data_frames__004_recursive_own_data.lm3` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/examples/dynamic_binding/008_frame_value_binding.lm3` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/examples/dynamic_binding/README.md` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/examples/dynamic_binding/doc_examples/src/dynamic_binding__008_frame_value_binding.lm3` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/01_iterator_comparison.en.md` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 |
| `docs/spec/patterns/01_iterator_comparison.md` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 |
| `docs/spec/patterns/01_ui_and_navigation/035_front_controller_comparision.en.md` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/01_ui_and_navigation/035_front_controller_comparision.md` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/01_ui_and_navigation/036_page_controller_comparision.en.md` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/01_ui_and_navigation/036_page_controller_comparision.md` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/01_ui_and_navigation/037_application_controller_comparision.en.md` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/01_ui_and_navigation/037_application_controller_comparision.md` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/01_ui_and_navigation/examples/lmx/035_front_controller.lm3` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/01_ui_and_navigation/examples/lmx/036_page_controller.lm3` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/01_ui_and_navigation/examples/lmx/037_application_controller.lm3` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/02_architecture_and_boundaries/007_clean_architecture_comparision.en.md` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/02_architecture_and_boundaries/007_clean_architecture_comparision.md` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/02_architecture_and_boundaries/013_pipe_and_filter_comparision.en.md` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/02_architecture_and_boundaries/013_pipe_and_filter_comparision.md` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/02_architecture_and_boundaries/047_strangler_fig_comparision.en.md` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/02_architecture_and_boundaries/047_strangler_fig_comparision.md` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/02_architecture_and_boundaries/093_pipe_implementation_comparision.en.md` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/02_architecture_and_boundaries/093_pipe_implementation_comparision.md` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/02_architecture_and_boundaries/examples/lmx/007_clean_architecture.lm3` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/02_architecture_and_boundaries/examples/lmx/013_pipe_and_filter.lm3` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/02_architecture_and_boundaries/examples/lmx/047_strangler_fig.lm3` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/02_architecture_and_boundaries/examples/lmx/093_pipe_implementation.lm3` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/03_domain_and_persistence/016_repository_comparision.en.md` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 |
| `docs/spec/patterns/03_domain_and_persistence/016_repository_comparision.md` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 |
| `docs/spec/patterns/03_domain_and_persistence/017_unit_of_work_comparision.en.md` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 |
| `docs/spec/patterns/03_domain_and_persistence/017_unit_of_work_comparision.md` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 |
| `docs/spec/patterns/03_domain_and_persistence/026_table_module_comparision.en.md` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/03_domain_and_persistence/026_table_module_comparision.md` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/03_domain_and_persistence/028_identity_map_comparision.en.md` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/03_domain_and_persistence/028_identity_map_comparision.md` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/03_domain_and_persistence/029_lazy_load_comparision.en.md` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/03_domain_and_persistence/029_lazy_load_comparision.md` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/03_domain_and_persistence/030_query_object_comparision.en.md` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/03_domain_and_persistence/030_query_object_comparision.md` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/03_domain_and_persistence/094_find_by_id_implementation_comparision.en.md` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/03_domain_and_persistence/094_find_by_id_implementation_comparision.md` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/03_domain_and_persistence/095_specification_combinator_implementation_comparision.en.md` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/03_domain_and_persistence/095_specification_combinator_implementation_comparision.md` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/03_domain_and_persistence/examples/lmx/026_table_module.lm3` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/03_domain_and_persistence/examples/lmx/028_identity_map.lm3` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/03_domain_and_persistence/examples/lmx/029_lazy_load.lm3` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/03_domain_and_persistence/examples/lmx/030_query_object.lm3` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/03_domain_and_persistence/examples/lmx/094_find_by_id_implementation.lm3` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/03_domain_and_persistence/examples/lmx/095_specification_combinator_implementation.lm3` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/03_domain_and_persistence/extended_comparisons/094_find_by_id_implementation_generalized_comparision.md` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/03_domain_and_persistence/extended_comparisons/095_specification_combinator_implementation_generalized_comparision.md` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/03_domain_and_persistence/extended_comparisons/096_money_value_equality_implementation_generalized_comparision.md` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/03_domain_and_persistence/extended_comparisons/source/lmx/094_find_by_id_implementation_generalized.lm3` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/03_domain_and_persistence/extended_comparisons/source/lmx/095_specification_combinator_implementation_generalized.lm3` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/03_domain_and_persistence/extended_comparisons/source/lmx/096_money_value_equality_implementation_generalized.lm3` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/04_events_and_consistency/086_idempotent_consumer_inbox_comparision.en.md` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 |
| `docs/spec/patterns/04_events_and_consistency/086_idempotent_consumer_inbox_comparision.md` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 |
| `docs/spec/patterns/05_cloud_and_resilience/038_circuit_breaker_comparision.en.md` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/05_cloud_and_resilience/038_circuit_breaker_comparision.md` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/05_cloud_and_resilience/039_retry_comparision.en.md` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 |
| `docs/spec/patterns/05_cloud_and_resilience/039_retry_comparision.md` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 |
| `docs/spec/patterns/05_cloud_and_resilience/042_api_gateway_comparision.en.md` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/05_cloud_and_resilience/042_api_gateway_comparision.md` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/05_cloud_and_resilience/049_cache_aside_comparision.en.md` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/05_cloud_and_resilience/049_cache_aside_comparision.md` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/05_cloud_and_resilience/056_health_endpoint_monitoring_comparision.en.md` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/05_cloud_and_resilience/056_health_endpoint_monitoring_comparision.md` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/05_cloud_and_resilience/087_backpressure_comparision.en.md` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 |
| `docs/spec/patterns/05_cloud_and_resilience/087_backpressure_comparision.md` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 |
| `docs/spec/patterns/05_cloud_and_resilience/examples/lmx/038_circuit_breaker.lm3` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/05_cloud_and_resilience/examples/lmx/042_api_gateway.lm3` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/05_cloud_and_resilience/examples/lmx/049_cache_aside.lm3` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/05_cloud_and_resilience/examples/lmx/054_competing_consumers.lm3` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/05_cloud_and_resilience/examples/lmx/056_health_endpoint_monitoring.lm3` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/05_cloud_and_resilience/extended_comparisons/039_retry_async_comparision.md` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/05_cloud_and_resilience/extended_comparisons/045_ambassador_async_comparision.md` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/05_cloud_and_resilience/extended_comparisons/source/lmx/039_retry_async.lm3` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/05_cloud_and_resilience/extended_comparisons/source/lmx/045_ambassador_async.lm3` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/07_state_coordination/066_double_checked_locking_comparision.en.md` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/07_state_coordination/066_double_checked_locking_comparision.md` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/07_state_coordination/examples/lmx/066_double_checked_locking.lm3` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/08_objects_and_composition/073_service_locator_comparision.en.md` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/08_objects_and_composition/073_service_locator_comparision.md` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/08_objects_and_composition/076_simple_factory_comparision.en.md` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/08_objects_and_composition/076_simple_factory_comparision.md` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/08_objects_and_composition/077_multiton_comparision.en.md` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/08_objects_and_composition/077_multiton_comparision.md` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/08_objects_and_composition/examples/lmx/073_service_locator.lm3` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/08_objects_and_composition/examples/lmx/076_simple_factory.lm3` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/08_objects_and_composition/examples/lmx/077_multiton.lm3` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/09_functional_computation/092_trampoline_container_and_runner_implementation_comparision.en.md` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/09_functional_computation/092_trampoline_container_and_runner_implementation_comparision.md` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/09_functional_computation/098_execute_around_implementation_comparision.en.md` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/09_functional_computation/098_execute_around_implementation_comparision.md` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/09_functional_computation/examples/lmx/082_monad.lm3` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/09_functional_computation/examples/lmx/083_trampoline.lm3` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/09_functional_computation/examples/lmx/092_trampoline_container_and_runner_implementation.lm3` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/09_functional_computation/examples/lmx/098_execute_around_implementation.lm3` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/09_functional_computation/examples/lmx/procedural/083_trampoline.lm3` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/09_functional_computation/examples/lmx/procedural/084_execute_around.lm3` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/10_algorithms/examples/lmx/common/101_breadth_first_search.lm3` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/10_algorithms/examples/lmx/common/103_union_find.lm3` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/10_algorithms/examples/lmx/common/104_edit_distance.lm3` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/10_algorithms/examples/lmx/common/105_dijkstra.lm3` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/10_algorithms/examples/lmx/procedural/103_union_find.lm3` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/10_algorithms/examples/lmx/procedural/104_edit_distance.lm3` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/10_algorithms/examples/lmx/procedural/105_dijkstra.lm3` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/11_state_and_simulation_patterns/108_fixed_timestep_comparision.en.md` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/11_state_and_simulation_patterns/108_fixed_timestep_comparision.md` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/11_state_and_simulation_patterns/examples/lmx/107_dirty_flag.lm3` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/11_state_and_simulation_patterns/examples/lmx/procedural/106_double_buffer.lm3` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/11_state_and_simulation_patterns/examples/lmx/procedural/107_dirty_flag.lm3` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/11_state_and_simulation_patterns/examples/lmx/procedural/108_fixed_timestep.lm3` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/11_state_and_simulation_patterns/examples/lmx/shared/106_double_buffer.lm3` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/11_state_and_simulation_patterns/examples/lmx/shared/107_dirty_flag.lm3` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/13_proxy_comparison.en.md` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/13_proxy_comparison.md` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/15_builder_comparison.en.md` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 |
| `docs/spec/patterns/15_builder_comparison.md` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 |
| `docs/spec/patterns/17_memento_comparison.en.md` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 |
| `docs/spec/patterns/17_memento_comparison.md` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 |
| `docs/spec/patterns/21_flyweight_comparison.en.md` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/21_flyweight_comparison.md` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/LMX_Fn_Receivers/ADAPTER_IMPLEMENTATION.md` | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/LMX_Fn_Receivers/GENERIC_IMPLEMENTATION.md` | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/LMX_Fn_Receivers/INTEGRATION_COVERAGE.md` | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/LMX_Fn_Receivers/KERNEL_REQUIREMENTS.md` | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/LMX_Fn_Receivers/README.md` | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/LMX_Fn_Receivers/REGEX_IMPLEMENTATION.md` | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/LMX_Fn_Receivers/SEQUENCES_IMPLEMENTATION.md` | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/LMX_Fn_Receivers/TENSOR_OPERATIONS_IMPLEMENTATION.md` | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/LMX_Fn_Receivers/examples/generic_callable_examples.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/LMX_Fn_Receivers/examples/value_generic_examples.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/LMX_Fn_Receivers/src/containers.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/LMX_Fn_Receivers/src/coreComparisonExamples.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/LMX_Fn_Receivers/src/fill.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/LMX_Fn_Receivers/src/last.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/LMX_Fn_Receivers/src/monadic_forms.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/LMX_Fn_Receivers/src/reflection.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/LMX_Fn_Receivers/src/regex/operands.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/LMX_Fn_Receivers/src/sequence_profiles.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/LMX_Fn_Receivers/src/sequences_mutation.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/LMX_Fn_Receivers/src/structures.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/LMX_Fn_Receivers/tests/ACCEPTANCE.md` | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/LMX_Fn_Receivers/tests/adapter_semantics.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/LMX_Fn_Receivers/tests/generic_operations.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/README.md` | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/examples/SBCL_comparison/S01_comparision.md` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/examples/SBCL_comparison/S04_comparision.md` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/examples/SBCL_comparison/S05_comparision.md` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/examples/SBCL_comparison/S08_comparision.md` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 |
| `docs/spec/patterns/examples/SBCL_comparison/S09_comparision.md` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/examples/SBCL_comparison/S11_comparision.md` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/examples/SBCL_comparison/S14_comparision.md` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 |
| `docs/spec/patterns/examples/SBCL_comparison/S15_comparision.md` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/examples/SBCL_comparison/S17_comparision.md` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/examples/SBCL_comparison/S23_comparision.md` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/examples/SBCL_comparison/alternatives/lmx/S03_core.lm3` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/examples/SBCL_comparison/library_comparisons/SI06_comparision.md` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/examples/SBCL_comparison/source/implementations/lmx/SI04.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/examples/SBCL_comparison/source/implementations/lmx/SI06.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/examples/SBCL_comparison/source/lmx/S03.lm3` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/examples/SBCL_comparison/source/lmx/S21.lm3` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/examples/SBCL_comparison/source/lmx/procedural/S01.lm3` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/examples/SBCL_comparison/source/lmx/procedural/S03.lm3` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/examples/SBCL_comparison/source/lmx/procedural/S04.lm3` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/examples/SBCL_comparison/source/lmx/procedural/S05.lm3` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/examples/SBCL_comparison/source/lmx/procedural/S09.lm3` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/examples/SBCL_comparison/source/lmx/procedural/S11.lm3` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/examples/SBCL_comparison/source/lmx/procedural/S15.lm3` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/examples/SBCL_comparison/source/lmx/procedural/S17.lm3` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/examples/SBCL_comparison/source/lmx/procedural/S21.lm3` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/examples/SBCL_comparison/source/lmx/procedural/S23.lm3` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/examples/haskell_comparision/H08_comparision.md` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 |
| `docs/spec/patterns/examples/haskell_comparision/H09_comparision.md` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 |
| `docs/spec/patterns/examples/haskell_comparision/V03_comparision.md` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/examples/haskell_comparision/V05_comparision.md` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/examples/haskell_comparision/source/lmx/V05.lm3` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/examples/haskell_comparision/source/lmx/procedural/V02.lm3` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/examples/haskell_comparision/source/lmx/procedural/V03.lm3` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/examples/julia_comparison/J01_comparision.md` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/examples/julia_comparison/J02_comparision.md` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/examples/julia_comparison/J03_comparision.md` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 |
| `docs/spec/patterns/examples/julia_comparison/J04_comparision.md` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/examples/julia_comparison/J05_comparision.md` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/examples/julia_comparison/J08_comparision.md` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/examples/julia_comparison/J10_comparision.md` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/examples/julia_comparison/J12_comparision.md` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/examples/julia_comparison/J13_comparision.md` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/examples/julia_comparison/J15_comparision.md` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/examples/julia_comparison/J19_comparision.md` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/examples/julia_comparison/J22_comparision.md` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/examples/julia_comparison/J23_comparision.md` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/examples/julia_comparison/J24_comparision.md` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/examples/julia_comparison/J26_comparision.md` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/examples/julia_comparison/library_comparisons/JI03.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/examples/julia_comparison/library_comparisons/JI04.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/examples/julia_comparison/source/lmx/J07.lm3` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/examples/julia_comparison/source/lmx/J09.lm3` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/examples/julia_comparison/source/lmx/J14.lm3` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/examples/julia_comparison/source/lmx/J17.lm3` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/examples/julia_comparison/source/lmx/J20.lm3` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/examples/julia_comparison/source/lmx/J27.lm3` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/examples/julia_comparison/source/lmx/procedural/J01.lm3` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/examples/julia_comparison/source/lmx/procedural/J02.lm3` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/examples/julia_comparison/source/lmx/procedural/J04.lm3` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/examples/julia_comparison/source/lmx/procedural/J05.lm3` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/examples/julia_comparison/source/lmx/procedural/J06.lm3` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/examples/julia_comparison/source/lmx/procedural/J07.lm3` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/examples/julia_comparison/source/lmx/procedural/J08.lm3` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/examples/julia_comparison/source/lmx/procedural/J09.lm3` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/examples/julia_comparison/source/lmx/procedural/J10.lm3` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/examples/julia_comparison/source/lmx/procedural/J11.lm3` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/examples/julia_comparison/source/lmx/procedural/J12.lm3` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/examples/julia_comparison/source/lmx/procedural/J13.lm3` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/examples/julia_comparison/source/lmx/procedural/J14.lm3` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/examples/julia_comparison/source/lmx/procedural/J15.lm3` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/examples/julia_comparison/source/lmx/procedural/J17.lm3` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/examples/julia_comparison/source/lmx/procedural/J18.lm3` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/examples/julia_comparison/source/lmx/procedural/J19.lm3` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/examples/julia_comparison/source/lmx/procedural/J20.lm3` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/examples/julia_comparison/source/lmx/procedural/J22.lm3` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/examples/julia_comparison/source/lmx/procedural/J23.lm3` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/examples/julia_comparison/source/lmx/procedural/J24.lm3` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/examples/julia_comparison/source/lmx/procedural/J26.lm3` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/examples/julia_comparison/source/lmx/procedural/J27.lm3` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/examples/library_comparisons/h01_apply_comparision.md` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/examples/library_comparisons/h09_iterator_comparision.md` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 |
| `docs/spec/patterns/examples/library_comparisons/v02_character_range_comparision.md` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/examples/perl_comparison/P01_comparision.md` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/examples/perl_comparison/P02_comparision.md` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/examples/perl_comparison/P03_comparision.md` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/examples/perl_comparison/P04_comparision.md` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/examples/perl_comparison/P05_comparision.md` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/examples/perl_comparison/P06_comparision.md` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/examples/perl_comparison/P09_comparision.md` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/examples/perl_comparison/P10_comparision.md` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/examples/perl_comparison/P11_comparision.md` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/examples/perl_comparison/P13_comparision.md` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/examples/perl_comparison/P16_comparision.md` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/examples/perl_comparison/P17_comparision.md` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 |
| `docs/spec/patterns/examples/perl_comparison/P18_comparision.md` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 |
| `docs/spec/patterns/examples/perl_comparison/P19_comparision.md` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 |
| `docs/spec/patterns/examples/perl_comparison/P21_comparision.md` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/examples/perl_comparison/library_comparisons/PI04_comparision.md` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/examples/perl_comparison/library_comparisons/PI06_comparision.md` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/examples/perl_comparison/library_comparisons/source/lmx/PI04.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/examples/perl_comparison/library_comparisons/source/lmx/PI06.lmx` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/examples/perl_comparison/source/lmx/P20.lm3` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/examples/perl_comparison/source/lmx/procedural/P01.lm3` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/examples/perl_comparison/source/lmx/procedural/P02.lm3` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/examples/perl_comparison/source/lmx/procedural/P03.lm3` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/examples/perl_comparison/source/lmx/procedural/P04.lm3` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/examples/perl_comparison/source/lmx/procedural/P05.lm3` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/examples/perl_comparison/source/lmx/procedural/P06.lm3` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/examples/perl_comparison/source/lmx/procedural/P07.lm3` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/examples/perl_comparison/source/lmx/procedural/P09.lm3` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/examples/perl_comparison/source/lmx/procedural/P10.lm3` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/examples/perl_comparison/source/lmx/procedural/P11.lm3` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/examples/perl_comparison/source/lmx/procedural/P13.lm3` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/examples/perl_comparison/source/lmx/procedural/P16.lm3` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/examples/perl_comparison/source/lmx/procedural/P21.lm3` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/patterns/examples/perl_comparison/source/lmx/procedural/P24.lm3` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `docs/spec/reviews/2026-12-02-drafts/DOCS_DRAFTS.md` | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| `from_fable.md` | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| `html/operators/image-gpu--drawing-01.ru.md` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| `html/operators/math.en.md` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 |
| `html/operators/math.ru.md` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 |
| `html/operators/net--http-transfer.en.md` | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| `html/operators/net--http-transfer.ru.md` | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| `lmx-dev/redesign/haiku/PLAN-RENAME-INVENTORY.md` | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 1 |
| `lmx-dev/redesign/opus/HANDOVER-CHECKS.md` | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 1 |
| `optimization_design_from_fable.md` | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| `optimization_proposal_from_opus.md` | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| `steps/array-graph-header-20261019.md` | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| `steps/callable-actual-projection-20260930.md` | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| `steps/checkpoint-2-6-20260927.md` | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| `steps/final-copy-map-20261021.md` | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| `steps/implements-runtime-cases-20261111.md` | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| `steps/k01-selector-identity-20261001.md` | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| `steps/k02-merge-values-20261001.md` | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| `steps/l1-l2-migration.md` | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| `steps/l3-activation-plan.md` | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| `steps/native-place-store-20261021.md` | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| `steps/plan-audit-20260927.md` | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| `steps/predef-result-type-inventory.md` | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| `steps/prepared-application-actuals-20261022.md` | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| `steps/prepared-index-analysis-20261022.md` | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| `steps/raw-index-store-20261021.md` | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| `steps/receiving-coordinate-refinement-20261020.md` | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| `steps/root-putof-mul-183.md` | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| `steps/source-context-status-20261021.md` | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| `steps/source-owned-program-part-20261009.md` | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| `steps/witnesses/declaration-form-name-not-looked-up-20261123/notes.md` | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| `steps/witnesses/docs-edition-20261121/notes.md` | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| `steps/witnesses/fix176-20261023/notes.md` | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| `steps/witnesses/fix177-20261023/notes.md` | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| `steps/witnesses/fix179-20261024/notes.md` | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| `steps/witnesses/fix244-20261031/records/OPUS-CODEX-85FIND-20261031T1310Z.md` | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| `steps/witnesses/fix251-20261101/notes.md` | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| `steps/witnesses/fix258-20261102/notes.md` | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| `steps/witnesses/fix263-20261103/notes.md` | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| `steps/witnesses/fix277-20261104/notes.md` | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| `steps/witnesses/fix278-20261104/notes.md` | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| `steps/witnesses/fix294-20261107/notes.md` | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| `steps/witnesses/fix308-20261108/notes.md` | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| `steps/witnesses/kernel-types-context-20261123/notes.md` | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| `steps/witnesses/l2-typed-notation-20261123/notes.md` | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| `steps/witnesses/l2-typed-notation-bases-20261123/notes.md` | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| `steps/witnesses/m10-local-address-20261116/notes.md` | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| `steps/witnesses/m10-path-leaf-20261116/notes.md` | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| `steps/witnesses/m10-pending-actuals-20261115/notes.md` | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| `steps/witnesses/m10-reserved-data-20261117/notes.md` | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| `steps/witnesses/m11-computed-body-20261114/notes.md` | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| `steps/witnesses/m11-construction-paths-20261114/notes.md` | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| `steps/witnesses/m11-declared-facts-20261114/notes.md` | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| `steps/witnesses/m11-place-sites-20261114/notes.md` | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| `steps/witnesses/m13-execution-roots-20261115/notes.md` | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| `steps/witnesses/m13-public-scalars-20261115/notes.md` | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| `steps/witnesses/m13-scalar-receiving-20261115/notes.md` | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| `steps/witnesses/m8-received-values-20261114/notes.md` | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| `steps/witnesses/one-graph-declaration-selection-20261118/notes.md` | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| `steps/witnesses/one-graph-entry-scan-removed-20261118/notes.md` | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| `steps/witnesses/one-graph-refusal-dump-20261120/notes.md` | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| `steps/witnesses/one-graph-send-20261117/notes.md` | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| `steps/witnesses/opus-2912-code-word-20261202/README.md` | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| `steps/witnesses/opus-2912-integrated-20261202/README.md` | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| `steps/witnesses/own-graph-reference-place-20261124/notes.md` | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| `steps/witnesses/parse-composed-heads-20261123/notes.md` | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| `steps/witnesses/parse-terminal-return-20261123/notes.md` | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| `steps/witnesses/r0-data-idiom-20261123/notes.md` | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| `steps/witnesses/receiver-word-satisfies-20261123/notes.md` | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| `steps/witnesses/root-without-data-20261123/notes.md` | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| `steps/witnesses/used-scope-20261020/storage168-notes.md` | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| `third_party/lmx_c99_compact/examples/checks/INDEX_RU.md` | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| `third_party/lmx_c99_compact/vendor/libnsgif/README.md` | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| `third_party/lmx_c99_compact/vendor/sdl3/src/hidapi/README.md` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 1 |

## Строки

| место (файл:строка) | категория | цитата | двойник (файл:строка) | генерировано из |
| --- | --- | --- | --- | --- |
| `AGENTS.md:9` | AB~+ | «…» in DATA, return action in CODE, with no trailer role. P0 preserves `end` as an ordinary node for its semantic «…» | — | — |
| `AGENT_RULES.md:196` | I | проекта окно компилятора открывает сам командой lmx-dev permit на нужное время с указанием причины, после провер «…» | — | — |
| `READ.ME:12` | C+ | обязательного закрывающего маркера. `---` из 3–80 дефисов сохраняет своё структурное действие. | — | — |
| `READ.ME:14` | A~+ | Роли trailer у него нет. P0 сохраняет обычный узел `end`, который обрабатывается семантическим | — | — |
| `READ.ME:494` | A | **Граф один, 2026-11-17 — терминальный `return` в построителе чистого графа; code gates PASS.** Построитель | — | — |
| `READ.ME:496` | A~ | другого тела становился интерфейсом без кода, вызов отвечал5. Теперь трейлер `return` читается тем же | — | — |
| `READ.ME:513` | A | теряет терминальный `return` на уровне открытия `fn` (грамматика, §17) — следующий срез. | — | — |
| `READ.ME:975` | C+ | число уровней и в DATA, и в CODE; явный закрывающий маркер необязателен. Линия из 3–80 дефисов сохраняет | — | — |
| `READ.ME:977` | A~+ | в CODE. У него нет роли trailer. Parser сохраняет end как обычный узел; обработку написанного end | — | — |
| `design/astra/comparison.md:42` | A~+ | только на написанном месте, роли trailer у него нет. Обычный узел `end` обрабатывает семантика. | — | — |
| `design/astra/redesign.md:33` | C~+ | принимается без обязательного закрывающего маркера. `---` из 3–80 дефисов сохраняет структурную роль. | — | — |
| `design/astra/redesign.md:34` | A | `return` действует на написанном месте: описание результата в DATA либо возврат в CODE. Роли trailer | — | — |
| `design/astra/work_plan.md:206` | A~ | в CODE или описывает результат в DATA; trailer-роли у него нет. Написанный `end` обрабатывает | — | — |
| `design/text-cycle/DESIGN-TEXT-CYCLE.md:34` | A | флаги), смещений трейлеров. Норма при этом прямая: [грамматика](../../docs/spec/LMX_grammar.ru.md#comments) — | — | — |
| `design/text-cycle/DESIGN-TEXT-CYCLE.md:59` | D~ | «…» формой, закрывается снятием отступа, без `end:`; Frame, чьё | — | — |
| `dev/application_sandboxes/check_coverage/README.md:24` | I | `toolchain.json`, GCC 13.1 из Qt и собранного `lmx-dev.exe`. Перед сборкой | — | — |
| `dev/application_sandboxes/check_coverage/README.md:33` | I | $dev = "$root/build2/lmx_dev/native/lmx-dev.exe" | — | — |
| `dev/application_sandboxes/sbcl_manifest/README.md:14` | I | и собранном `lmx-dev.exe` выполните: | — | — |
| `dev/build_policy/haiku/build-host-inventory-20261206.md:1007` | A | «…» required/selected callable contracts,body/trailer semantics,old copy/held- reference RED positives and full «…» | — | — |
| `dev/build_policy/haiku/build-host-inventory-20261206.md:1009` | A | «…» Defaults/complete callable contracts,body/trailer semantics,old copy/held-reference RED positives, full kernel/ «…» | — | — |
| `dev/build_policy/haiku/build-host-inventory-20261206.md:1142` | A | ### `steps/q54-trailer.md` | — | — |
| `dev/build_policy/haiku/build-host-inventory-20261206.md:1146` | D | \| 1159 \| 27. Тикет 18: `f:` + `end: f` — явно закрытое пустое вертикальное тело \| 2 \| — \| Самосборка L1 (`tools/ «…» | — | — |
| `dev/build_policy/haiku/build-host-inventory-20261206.md:1439` | AB | «…» -1`; канал зарезервирован и для `return`-трейлера. \| | — | — |
| `dev/docs_short/haiku/FN-SUB-20261130-01.md:639` | A | «...теряет терминальный `return` на уровне открытия `[fn]` (грамматика, §17) — следующий срез....» | — | — |
| `dev/documentation/astra/2026-12-04-documentation-check.md:7` | D | Обычный `end: head` выбирает написанную голову открытой структуры: `dataset: harvest` закрывается через `end: «…» | — | — |
| `dev/documentation/astra/2026-12-04-documentation-check.md:17` | D~ | «…» текущих примерах парсера исправлены 35 целей `end:`; обновлены только их `source_sha256` в `pending.json`. Эти «…» | — | — |
| `dev/from_build2/sol-compiled-compound-sonnet/notes.md:92` | F-low | end: lmx_graph_admit_static | — | — |
| `dev/from_build2/sol-opened-admission-sonnet/C9-ABI-INTERFACE.md:24` | F-low | end: physical | — | — |
| `dev/from_build2/sol-opened-admission-sonnet/SYS-TRANSLATE.md:70` | F-low | end: Observed | — | — |
| `dev/from_build2/sol-opened-admission-sonnet/SYS-TRANSLATE.md:75` | F-low | end: produce | — | — |
| `dev/from_build2/sol-opened-admission-sonnet/SYS-TRANSLATE.md:82` | F-low | end: Target | — | — |
| `dev/from_build2/sol-opened-admission-sonnet/SYS-TRANSLATE.md:83` | F-low | end: Outer | — | — |
| `dev/from_build2/sol-opened-admission-sonnet/SYS-TRANSLATE.md:88` | F-low | end: once | — | — |
| `dev/from_build2/sol-opened-admission-sonnet/SYS-TRANSLATE.md:89` | F-low | end: Trial | — | — |
| `dev/from_build2/sol-opened-admission-sonnet/SYS-TRANSLATE.md:101` | F-low | end: Observed | — | — |
| `dev/from_build2/sol-opened-admission-sonnet/SYS-TRANSLATE.md:106` | F-low | end: pick | — | — |
| `dev/from_build2/sol-opened-admission-sonnet/SYS-TRANSLATE.md:110` | F-low | end: Box | — | — |
| `dev/from_build2/sol-opened-admission-sonnet/SYS-TRANSLATE.md:114` | F-low | end: need | — | — |
| `dev/from_build2/sol-opened-admission-sonnet/SYS-TRANSLATE.md:119` | F-low | end: uses_outer | — | — |
| `dev/from_build2/sol-opened-admission-sonnet/SYS-TRANSLATE.md:122` | F-low | end: wrong | — | — |
| `dev/from_build2/sol-opened-admission-sonnet/SYS-TRANSLATE.md:123` | F-low | end: Cases | — | — |
| `dev/from_build2/sol-opened-admission-sonnet/SYS-TRANSLATE.md:128` | F-low | end: caller | — | — |
| `dev/from_build2/sol-opened-admission-sonnet/SYS-TRANSLATE.md:134` | F-low | end: run | — | — |
| `dev/from_build2/sol-opened-admission-sonnet/SYS-TRANSLATE.md:135` | F-low | end: Trial | — | — |
| `dev/from_build2/sol-scope-audit-6mQIUJ7R/current-checkpoint.md:249` | I | Preview 8 auxiliary suites all passed: declaration scope 85, call sources 52, call chain 20, selected admission «…» | — | — |
| `dev/from_build2/sol-signature-sonnet/RESPONSE.md:75` | F-low | end: sum | — | — |
| `dev/from_build2/sol-signature-sonnet/RESPONSE.md:76` | F-low | end: Context | — | — |
| `dev/from_build2/sol-signature-sonnet/RESPONSE.md:82` | F-low | end: one | — | — |
| `dev/from_build2/sol-signature-sonnet/RESPONSE.md:83` | F-low | end: Wrong | — | — |
| `dev/from_build2/sol-signature-sonnet/RESPONSE.md:90` | F-low | end: run | — | — |
| `dev/from_build2/sol-signature-sonnet/RESPONSE.md:91` | F-low | end: Accept | — | — |
| `dev/from_build2/sol-signature-sonnet/RESPONSE.md:96` | F-low | end: run | — | — |
| `dev/from_build2/sol-signature-sonnet/RESPONSE.md:97` | F-low | end: Refuse | — | — |
| `dev/from_build2/sol-sys-compile-haiku/index.md:27` | I~ | - **Фактическая проверка** — `python -I -B dev/pointer_forms/codex/p2911/check_selected_admission.py GRAPH NEW_D «…» | — | — |
| `dev/graph_interp/BODY_NODES.md:155` | A~ | «…» чекпоинтом (`l2trans.lm1:13664-13680`), трейлер — нет (`:1950-1971`). В прототипе опроса нет нигде. | — | — |
| `dev/graph_interp/BODY_NODES.md:157` | A~ | 5. **Форма без тела с трейлером** (`fn: ten () int` + `return:`; `l2trans.lm1:9686-9687`, `tests/entry_ret_tr.lm «…» | — | — |
| `dev/l1src_sandbox/README.md:9` | A~+ | «…» owner. This covers ordinary Frames and colon trailers. It does not remove the subsequent missing-argument valid «…» | — | — |
| `dev/leaf_writer/haiku/l1_2_sites/NOTES.md:104` | C | - Dedents of two or more levels use `---` at each level; one-level `if:` blocks close as in the base. | — | — |
| `dev/linux_bootstrap/seed_recovery/FRONTEND_FOREIGN_ACTUALS.md:33` | B | declaration and that the final field type equals the callee's scalar formal. | — | — |
| `dev/names_p1_2/sonnet/NOTE.md:33` | C~ | Static checks only: no new level drop over one step, no blank line inside a block, no new binding name that is a | — | — |
| `dev/physical_write/sonnet/CONTROLS-BASE.md:18` | I | `build2/lmx_dev/native/lmx-dev.exe --root C:/Nyasha_Planet/LMX sandbox-build --cwd <out>/<label> -- <graph tool> «…» | — | — |
| `dev/physical_write/sonnet/controls2/visibility/README.md:22` | C~ | «…» тела `second` уровень падает на два шага («source level decrease | — | — |
| `dev/physical_write/sonnet/controls2/visibility/README.md:23` | C | must be one step unless a tail cutter is used», build answered 2). Во все три программы добавлен `end:`. | — | — |
| `dev/pointer_forms/haiku/INVENTORY-B.md:1923` | A | \| selfbuild/tests/graph/trailer_return_fn_body.lm3 \| 1 \| 1 \| 1 \| 1 \| 0 \| | — | — |
| `dev/pointer_forms/haiku/INVENTORY-B.md:1924` | A | \| selfbuild/tests/graph/trailer_return_fn_data.lm3 \| 1 \| 1 \| 1 \| 1 \| 0 \| | — | — |
| `dev/pointer_forms/haiku/INVENTORY-B.md:1925` | A | \| selfbuild/tests/graph/trailer_return_fn_empty.lm3 \| 2 \| 1 \| 2 \| 1 \| 0 \| | — | — |
| `dev/pointer_forms/haiku/INVENTORY-B.md:1926` | A | \| selfbuild/tests/graph/trailer_return_fn_structure_type.lm3 \| 1 \| 1 \| 1 \| 1 \| 0 \| | — | — |
| `dev/pointer_forms/haiku/INVENTORY-B.md:1927` | A | \| selfbuild/tests/graph/trailer_return_named.lm3 \| 0 \| 1 \| 0 \| 1 \| 0 \| | — | — |
| `dev/pointer_forms/haiku/INVENTORY-B.md:1928` | A | \| selfbuild/tests/graph/trailer_return_sub.lm3 \| 0 \| 2 \| 0 \| 2 \| 0 \| | — | — |
| `dev/pointer_forms/haiku/INVENTORY-B.md:2063` | A | \| tests/parser/history/call_data_revision_2026-11-30/empty_parenthesized_trailer.lmx \| 1 \| 0 \| 1 \| 0 \| 0 \| | — | — |
| `dev/pointer_forms/haiku/INVENTORY-B.md:2064` | A | \| tests/parser/history/call_data_revision_2026-11-30/empty_vertical_trailer.lmx \| 1 \| 0 \| 1 \| 0 \| 0 \| | — | — |
| `dev/pointer_forms/haiku/INVENTORY-B.md:2103` | C | \| tests/parser/history/call_data_revision_2026-11-30/t237_a05_flags_tail_cutter.lmx \| 1 \| 0 \| 1 \| 0 \| 0 \| | — | — |
| `dev/pointer_forms/haiku/INVENTORY-B.md:2111` | A | «…» tests/parser/imported/01-old-worked/tests/p0_tree_contract/return_bare_comment_trailer.lmx \| 0 \| 0 \| 0 \| 0 \| «…» | — | — |
| `dev/pointer_forms/haiku/INVENTORY-B.md:2112` | A | \| tests/parser/imported/01-old-worked/tests/p0_tree_contract/return_bare_trailer.lmx \| 0 \| 0 \| 0 \| 0 \| 1 \| | — | — |
| `dev/pointer_forms/haiku/INVENTORY-B.md:2113` | A | «…» tests/parser/imported/01-old-worked/tests/p0_tree_contract/return_colon_comment_trailer.lmx \| 0 \| 0 \| 0 \| 0 «…» | — | — |
| `dev/pointer_forms/haiku/INVENTORY-B.md:2114` | A | «…» tests/parser/imported/01-old-worked/tests/p0_tree_contract/return_colon_empty_trailer.lmx \| 0 \| 0 \| 0 \| 0 \| «…» | — | — |
| `dev/pointer_forms/haiku/INVENTORY-B.md:2121` | C | \| tests/parser/imported/01-old-worked/tests/tail_multilevel_cutters.lmx \| 0 \| 0 \| 0 \| 0 \| 1 \| | — | — |
| `dev/pointer_forms/haiku/INVENTORY-B.md:2144` | A | \| tests/parser/imported/02-lingvamyxa/tests/p0_tree_contract/F_mixed_trailer.lmx \| 0 \| 0 \| 0 \| 0 \| 2 \| | — | — |
| `dev/pointer_forms/haiku/INVENTORY-B.md:2146` | A | \| tests/parser/imported/02-lingvamyxa/tests/return_bare_comment_trailer.lmx \| 0 \| 0 \| 0 \| 0 \| 1 \| | — | — |
| `dev/pointer_forms/haiku/INVENTORY-B.md:2147` | A | \| tests/parser/imported/02-lingvamyxa/tests/return_bare_trailer.lmx \| 0 \| 0 \| 0 \| 0 \| 1 \| | — | — |
| `dev/pointer_forms/haiku/INVENTORY-B.md:2148` | A | \| tests/parser/imported/02-lingvamyxa/tests/return_colon_comment_trailer.lmx \| 0 \| 0 \| 0 \| 0 \| 1 \| | — | — |
| `dev/pointer_forms/haiku/INVENTORY-B.md:2149` | A | \| tests/parser/imported/02-lingvamyxa/tests/return_colon_empty_trailer.lmx \| 0 \| 0 \| 0 \| 0 \| 1 \| | — | — |
| `dev/pointer_forms/helper/p2911/GATE-LANGUAGE-WORDS.md:29` | AB~ | «…» inline tail and a vertical body --; the terminal return is appended to its body and closes it. After a call «…» | — | — |
| `dev/pointer_forms/helper/p2911/GATE-LANGUAGE-WORDS.md:80` | A | - return \| Г:719; С:1417 \| «Терминальный `return` ... добавляет возврат ... и закрывает её Frame». | — | — |
| `dev/pointer_forms/helper/p2911/GATE-LANGUAGE-WORDS.md:81` | AD~ | - end (трейлер `end: head`) \| Г:706; Г:1109; Г:721 \| «`end: head` закрывает открытую структуру с головой `head`» «…» | — | — |
| `dev/pointer_forms/helper/p2911/GROUPING-A.md:92` | D~ | присваиванием обязана закрываться `end:` (иначе поле, не тело); для refusal-строк graph-check ожидаемый ответ | — | — |
| `dev/pointer_forms/helper/p2911/GROUPING-REMAINDERS.md:160` | D~ | присваиванием обязана закрываться `end:` (иначе поле, не тело); для refusal-строк graph-check ожидаемый ответ | — | — |
| `dev/pointer_forms/helper/p2911/HEAD-ROLE-MATRIX.md:38` | B~ | «…» ЗАПИСИ, без веток по строкам головы; тест на уровне головы ненадёжен из-за неоднозначности `@j` (адрес) и `@T` «…» | — | — |
| `dev/pointer_forms/helper/p2911/NAMES-KEYS-H.md:26` | D~ | «…» GATE-LANGUAGE-WORDS.md :229, «другой слой»); `end: foo` — ok 7 (проходит); `` end: `foo` `` — ok 7 (ОТКЛОНЕНИЕ: «…» | — | — |
| `dev/pointer_forms/helper/p2911/NAMES-ROWS-BY-NORM.md:43` | D~ | «…» структура с таким именем не объявлена; (2) `end: identity` против fn `` `identity` `` — цель end по написанию «…» | — | — |
| `dev/pointer_forms/helper/p2911/SIGNATURE-CONSTRUCTOR-INVENTORY.md:350` | C | «…» `fence length exceeds 80 characters`, `source level decrease must be one step…` \| | — | — |
| `dev/pointer_forms/helper/p2911/SIGNATURE-CONSTRUCTOR-INVENTORY.md:351` | C | «…» `docs/spec/patterns/06_async…` (4) \| 29 \| `source level decrease must be one step…`, `unexpected dot before «…» | — | — |
| `dev/pointer_forms/helper/p2911/SQUARE-A.md:47` | A | «…» colon inside any bounded form is skipped (trailer items, :5645) \| code read \| | — | — |
| `dev/pointer_forms/helper/p2911/SQUARE-A.md:104` | A | \| trailer texts (`lm_p0_parse_trailer_item` :5645) \| `find_colon` re-walks the text with bracket depth counting «…» | — | — |
| `dev/pointer_forms/helper/p2911/SQUARE-A.md:149` | A | bracket-aware colon pass over trailer texts (:5645). | — | — |
| `dev/pointer_forms/helper/p2911/SQUARE-B.md:28` | A~ | «…» head starts `@` or `[`, COLON frame, no trailer, width ≥ 2, bare `[]` excluded :1767-1771) are copied into a «…» | — | — |
| `dev/pointer_forms/helper/p2911/SQUARE-G.md:17` | C | visible cutter at all, the fence closes only what the drop closes anyway, and both completion events are idempot «…» | — | — |
| `dev/pointer_forms/helper/p2911/SQUARE-G.md:94` | C~ | closed `fn` (the one-level drop that needs no cutter at all) and `y` attaches to the root exactly as in | — | — |
| `dev/pointer_forms/helper/p2911/SQUARE-INVENTORY.md:26` | A~ | «…» line and a bracket-aware colon pass over trailer texts (:5645). So the norm's single wrapper (BRACKET_SUBPARSER «…» | — | — |
| `dev/pointer_forms/helper/p2911/SQUARE-INVENTORY.md:112` | A | «…» colon inside any bounded form is skipped (trailer items, :5645) \| code read \| | — | — |
| `dev/pointer_forms/helper/p2911/SQUARE-INVENTORY.md:169` | A | \| trailer texts (`lm_p0_parse_trailer_item` :5645) \| `find_colon` re-walks the text with bracket depth counting «…» | — | — |
| `dev/pointer_forms/helper/p2911/SQUARE-INVENTORY.md:214` | A | bracket-aware colon pass over trailer texts (:5645). | — | — |
| `dev/pointer_forms/helper/p2911/SQUARE-INVENTORY.md:262` | A~ | «…» head starts `@` or `[`, COLON frame, no trailer, width ≥ 2, bare `[]` excluded :1767-1771) are copied into a «…» | — | — |
| `dev/pointer_forms/helper/p2911/SQUARE-INVENTORY.md:920` | C | visible cutter at all, the fence closes only what the drop closes anyway, and both completion events are idempot «…» | — | — |
| `dev/pointer_forms/helper/p2911/SQUARE-INVENTORY.md:997` | C~ | closed `fn` (the one-level drop that needs no cutter at all) and `y` attaches to the root exactly as in | — | — |
| `dev/pointer_forms/helper/p2911/TEXT-CYCLE-A.md:94` | A | «…» `flags`: adds ` ##` + node flags `[…]` + Frame/trailer flags `{…}`; 2 `nodes`: adds the span `@offset+length «…» | — | — |
| `dev/pointer_forms/helper/p2911/TEXT-CYCLE-A.md:96` | A | «…» flags head` of every sole group (frame/trailer with one plain field), Mix payload counted as metadata; last «…» | — | — |
| `dev/pointer_forms/helper/p2911/TEXT-CYCLE-A.md:109` | A~ | \| Blank lines and `---`/trailer boundaries of the source — nothing between the printed fields \| probe `tc_ad_das «…» | — | — |
| `dev/pointer_forms/helper/p2911/TEXT-CYCLE-B.md:29` | A | \| `LmP0Structure` \| `first_field`, `last_field`, `field_count`, `trailer` \| `p0.h.lm1:146–151` \| | — | — |
| `dev/pointer_forms/helper/p2911/TEXT-CYCLE-B.md:31` | A | \| `LmP0Frame` \| `head` (text), `flags`, `body`, `trailer` \| `p0.h.lm1:159–164` \| | — | — |
| `dev/pointer_forms/helper/p2911/TEXT-CYCLE-B.md:32` | A~ | \| `LmP0Trailer` \| `spelling` (text), `flags`, `body` — «a trailer is no node» \| `p0.h.lm1:153–157`; the no-offse «…» | — | — |
| `dev/pointer_forms/helper/p2911/TEXT-CYCLE-B.md:47` | ABC | \| **Trailer flags** (table 2): `TAIL_CUTTER COLON DELIMITER_CLOSED SOLE_GROUP`; the trailer spelling text (`end` «…» | — | — |
| `dev/pointer_forms/helper/p2911/TEXT-CYCLE-B.md:54` | ABC | \| **Trailers with roles** (for the bounds mode): `end` / `return` / `until` / dash cutter, `LM_P0_TRAILER_ROLE_* «…» | — | — |
| `dev/pointer_forms/helper/p2911/TEXT-CYCLE-B.md:67` | A~ | \| **Trailer positions**: «a trailer is no node: its spelling is a copy in the document, so the tree keeps no «…» | — | — |
| `dev/pointer_forms/helper/p2911/TEXT-CYCLE-B.md:73` | A | The tree can give a printer: field order, raw token bytes, frame/trailer shapes, separator and Mix marks, | — | — |
| `dev/pointer_forms/helper/p2911/TEXT-CYCLE-C.md:52` | C | «…» group_two_level_drop_refused.lmx \| REFUSED \| 1 \| — \| — \| `P0 parse error 13 at 5:5: source level decrease must «…» | — | — |
| `dev/pointer_forms/helper/p2911/TEXT-CYCLE-C.md:73` | D~ | «…» lines/CRLF, comment text, `===` block fence, `end:` target name, `%` byte, `,`/`;` distinction, `---` closer «…» | — | — |
| `dev/pointer_forms/helper/p2911/TEXT-CYCLE-C.md:79` | C~ | «…» trees of 4 769 files under five roots read by two Graph producers, word for word, 94 697 readings, 0 difference «…» | — | — |
| `dev/pointer_forms/helper/p2911/TEXT-CYCLE-D.md:33` | A | «…» `push_node` / `push_structure` / `push_trailer` \| `:8562–8607` \| parser.lm1:4580–4611 \| the explicit stack (`LM «…» | — | — |
| `dev/pointer_forms/helper/p2911/TEXT-CYCLE-D.md:44` | AC | «…» first, then its fields indented, then its trailer indented (pushed before the structure, so the trailer prints «…» | — | — |
| `dev/pointer_forms/helper/p2911/TEXT-CYCLE-D.md:53` | AC | \| **Trailer line**: `Tail cutter trailer spelling="<text>" fields=<N>` when `TAIL_CUTTER`, else `Trailer spellin «…» | — | — |
| `dev/pointer_forms/helper/p2911/TEXT-CYCLE-D.md:63` | A | «…» `---`, the `,`/`;` byte, indent/dot numbers, trailer offsets — the tree has none of them (TEXT-CYCLE-B §3) \| «…» | — | — |
| `dev/pointer_forms/helper/p2911/TEXT-CYCLE-D.md:64` | A | «…» ##`, the node flags in `[]` and the Frame/trailer flags in `{}` — names from the three tables (`lm_graph_flag_n «…» | — | — |
| `dev/pointer_forms/helper/p2911/TEXT-CYCLE-INVENTORY.md:31` | A | вовсе — сбрасываются при сканировании); пустые строки и границы `---`/трейлеров (флаг `BLANK_AFTER` снимается | — | — |
| `dev/pointer_forms/helper/p2911/TEXT-CYCLE-INVENTORY.md:38` | A~ | числа отступа, смещения трейлеров (B §2–§3) — раскладку исходника из одного дерева не восстановить. | — | — |
| `dev/pointer_forms/helper/p2911/TEXT-CYCLE-INVENTORY.md:161` | A | «…» `flags`: adds ` ##` + node flags `[…]` + Frame/trailer flags `{…}`; 2 `nodes`: adds the span `@offset+length «…» | — | — |
| `dev/pointer_forms/helper/p2911/TEXT-CYCLE-INVENTORY.md:163` | A | «…» flags head` of every sole group (frame/trailer with one plain field), Mix payload counted as metadata; last «…» | — | — |
| `dev/pointer_forms/helper/p2911/TEXT-CYCLE-INVENTORY.md:176` | A~ | \| Blank lines and `---`/trailer boundaries of the source — nothing between the printed fields \| probe `tc_ad_das «…» | — | — |
| `dev/pointer_forms/helper/p2911/TEXT-CYCLE-INVENTORY.md:235` | A | \| `LmP0Structure` \| `first_field`, `last_field`, `field_count`, `trailer` \| `p0.h.lm1:146–151` \| | — | — |
| `dev/pointer_forms/helper/p2911/TEXT-CYCLE-INVENTORY.md:237` | A | \| `LmP0Frame` \| `head` (text), `flags`, `body`, `trailer` \| `p0.h.lm1:159–164` \| | — | — |
| `dev/pointer_forms/helper/p2911/TEXT-CYCLE-INVENTORY.md:238` | A~ | \| `LmP0Trailer` \| `spelling` (text), `flags`, `body` — «a trailer is no node» \| `p0.h.lm1:153–157`; the no-offse «…» | — | — |
| `dev/pointer_forms/helper/p2911/TEXT-CYCLE-INVENTORY.md:253` | ABC | \| **Trailer flags** (table 2): `TAIL_CUTTER COLON DELIMITER_CLOSED SOLE_GROUP`; the trailer spelling text (`end` «…» | — | — |
| `dev/pointer_forms/helper/p2911/TEXT-CYCLE-INVENTORY.md:260` | ABC | \| **Trailers with roles** (for the bounds mode): `end` / `return` / `until` / dash cutter, `LM_P0_TRAILER_ROLE_* «…» | — | — |
| `dev/pointer_forms/helper/p2911/TEXT-CYCLE-INVENTORY.md:273` | A~ | \| **Trailer positions**: «a trailer is no node: its spelling is a copy in the document, so the tree keeps no «…» | — | — |
| `dev/pointer_forms/helper/p2911/TEXT-CYCLE-INVENTORY.md:279` | A | The tree can give a printer: field order, raw token bytes, frame/trailer shapes, separator and Mix marks, | — | — |
| `dev/pointer_forms/helper/p2911/TEXT-CYCLE-INVENTORY.md:341` | C | «…» group_two_level_drop_refused.lmx \| REFUSED \| 1 \| — \| — \| `P0 parse error 13 at 5:5: source level decrease must «…» | — | — |
| `dev/pointer_forms/helper/p2911/TEXT-CYCLE-INVENTORY.md:362` | D~ | «…» lines/CRLF, comment text, `===` block fence, `end:` target name, `%` byte, `,`/`;` distinction, `---` closer «…» | — | — |
| `dev/pointer_forms/helper/p2911/TEXT-CYCLE-INVENTORY.md:368` | C~ | «…» trees of 4 769 files under five roots read by two Graph producers, word for word, 94 697 readings, 0 difference «…» | — | — |
| `dev/pointer_forms/helper/p2911/TEXT-CYCLE-INVENTORY.md:412` | A | «…» `push_node` / `push_structure` / `push_trailer` \| `:8562–8607` \| parser.lm1:4580–4611 \| the explicit stack (`LM «…» | — | — |
| `dev/pointer_forms/helper/p2911/TEXT-CYCLE-INVENTORY.md:423` | AC | «…» first, then its fields indented, then its trailer indented (pushed before the structure, so the trailer prints «…» | — | — |
| `dev/pointer_forms/helper/p2911/TEXT-CYCLE-INVENTORY.md:432` | AC | \| **Trailer line**: `Tail cutter trailer spelling="<text>" fields=<N>` when `TAIL_CUTTER`, else `Trailer spellin «…» | — | — |
| `dev/pointer_forms/helper/p2911/TEXT-CYCLE-INVENTORY.md:442` | A | «…» `---`, the `,`/`;` byte, indent/dot numbers, trailer offsets — the tree has none of them (TEXT-CYCLE-B §3) \| «…» | — | — |
| `dev/pointer_forms/helper/p2911/TEXT-CYCLE-INVENTORY.md:443` | A | «…» ##`, the node flags in `[]` and the Frame/trailer flags in `{}` — names from the three tables (`lm_graph_flag_n «…» | — | — |
| `dev/pointer_forms/helper/p2911/TRIPLE-QUOTES-INVENTORY.md:35` | AC | 18. там же :79-81 (lm_p0_trailer_role) и :5885 \| валидная тире-линия (тот же статус) = DASH_CUTTER / событие «…» | — | — |
| `dev/pointer_forms/helper/p2911/battery-str07/item-gamma.md:109` | C | tail cutter `end: harvest`) matches the golden on both builds. | — | — |
| `dev/pointer_forms/helper/p2911/battery-str07/item10/REPORT.md:49` | AG | **Row 7 — the level marker of `-`: length 3–80, closing per the trailer rules.** `quotes_dash_lengths` (markers | — | — |
| `dev/pointer_forms/helper/p2911/converter-walker-findings.md:30` | C | a `---` is measured again (one step). A deep last line followed by a shallower | — | — |
| `dev/pointer_forms/helper/p2911/converter-walker-findings.md:31` | C | statement needs `---` chains: one cutter per level (a-4 … b+4). | — | — |
| `dev/pointer_forms/helper/p2911/frontend-prelude-facts.md:96` | C~ | - Today's gaps the design must close (from C/D): a machine module refuses root statements (12551) and refuses «…» | — | — |
| `dev/pointer_forms/helper/p2911/k27b-stage-root-channel.md:5` | C | `k27b-env-receipt.md` (the env channel). Every claim below carries file:line; verified by two | — | — |
| `dev/pointer_forms/helper/p2911/l1-constants-plan.md:152` | A~ | «…» `LM_P0_NODE_BLANK_AFTER`, `LM_P0_{FRAME,TRAILER}_SOLE_GROUP` (p0), `LMX_TYPE_CTOR_*` (types), `LMX_DOMAIN_{ROLE «…» | — | — |
| `dev/pointer_forms/helper/p2911/l1-live-headers-prototype.md:27` | D~ | «…» LmxProcessDeadline` / `@: void event` … / `end: LmxProcessDeadline` \| refused `:7:1: end target does not match «…» | — | — |
| `dev/pointer_forms/helper/p2911/l1-live-headers-shape.md:175` | A | «…» "<stddef.h>"`; 87 `define:` (LM_P0_* node/frame/trailer/stream/field constants), 30 `struct:`, 10 `type:`, 2 «…» | — | — |
| `dev/pointer_forms/helper/p2911/l1-removal-list.md:78` | C | «…» `l2src/lmx_graph_copy_owned.h.lm1` \| predef'd by two root fixtures: `l2src/tests/library_sizeof_ptr_forms.lm2` «…» | — | — |
| `dev/pointer_forms/helper/p2911/l1-removal-list.md:380` | A | l2src/trailer_role_abi.lm1 | — | — |
| `dev/pointer_forms/helper/p2911/l2-forms-probes.md:33` | D | «…» base` / `size_t: n` / `unsigned: class`, `end: LmxArenaBlock` \| fields + close parse; next refusal at the fn «…» | — | — |
| `dev/pointer_forms/helper/p2911/l2-forms-probes.md:39` | D~ | «…» `Model: LmxArenaBlock` + fields, close tried `end: LmxArenaBlock` \| `3:1: end target does not match close targe «…» | — | — |
| `dev/pointer_forms/helper/p2911/l2-forms-probes.md:40` | D~ | \| P2 close `end: Model` \| same block, then fn param `(@LmxArenaBlock: blk)` \| `9:12: unknown type`, detail `fram «…» | — | — |
| `dev/pointer_forms/helper/p2911/old-abi-architecture.md:64` | AC | (second copy with parser constants `LM_P0_NODE_STRUCTURE 1 … LM_P0_TRAILER_TAIL_CUTTER 1U`, | — | — |
| `dev/pointer_forms/helper/p2911/registry-unit-probes.md:20` | D~ | «…» order A, B, C` + `fn: f1 (int: x1) int` … `end: f1` (returns `x1`), `fn: f2 (int: x1; int: x2) int` … (returns «…» | — | — |
| `dev/pointer_forms/helper/p2911/registry-unit-probes.md:22` | A | «…» `LM_P0_NODE_ATOM` (:693-694, the refusal above); a trailer after the name gives `unsupported argument` (:689-69 «…» | — | — |
| `dev/pointer_forms/helper/p2911/strings2-four-records.md:22` | AC | The `frame head="doc"` + cutter-trailer shape and every other byte of the four records are | — | — |
| `dev/pointer_forms/helper/p2911/strings2-p0-REPORT.md:110` | A | `l2_eternal_driver` trailer line and normalizing the Windows CRLF), checked over 15 quoted fixtures: | — | — |
| `dev/pointer_forms/helper/p2911/strings2-two-fixture-trees.md:17` | AC~ | No MIX constructs inside. The rest of the tree (frame doc, the `end` cutter trailer, frame x) | — | — |
| `dev/pointer_forms/helper/p2911/strings2-two-fixture-trees.md:27` | AC | Tail cutter trailer spelling="end" fields=1 | — | — |
| `dev/pointer_forms/helper/p2911/strings2-two-fixture-trees.md:41` | AC | Tail cutter trailer spelling="end" fields=1 | — | — |
| `dev/pointer_forms/helper/p2911/z4-windows-plan.md:70` | I~ | - The lmx-dev permit is not consumed by lw builds; the MCP check operations stay available. | — | — |
| `dev/script_ports/haiku/p10/receipts/RECEIPT-item10-tests.md:52` | C | \| `test_root_cutter_before_exactly_one_blank_with_comments` \| `23_root_cutter_one_blank_with_comments` \| | — | — |
| `dev/script_ports/haiku/p10/receipts/RECEIPT-item10-tests.md:53` | C | \| `test_root_cutter_with_comments_before_eof` \| `24_root_cutter_with_comments_before_eof` \| | — | — |
| `dev/structural_call/fable/helper/RESULT.md:374` | A | «…» selfbuild/src/l2src/l2_frontend_values.lm2 \| 2892 \| lm_compiler_mad_trailer_return \| Trailer-возврат: поле-«fn» «…» | — | — |
| `dev/structural_call/fable/helper2/RESULT.md:211` | A | «…» `lm_graph_build_application(g, parent, scope, value, body, trailer, out)` (1317). \| | — | — |
| `dev/structural_call/sonnet/TRACES-S1.md:28` | F-low | end: Observed | — | — |
| `dev/structural_call/sonnet/TRACES-S1.md:34` | F-low | end: Lone | — | — |
| `dev/structural_call/sonnet/TRACES-S1.md:99` | F-low | end: f | — | — |
| `dev/test_migration/haiku/open-questions.md:33` | D | \| Q-P4-3 (`end: code` в `09_functional_computation__084_execute_around_comparision.b02.lm3`, строка 29) \| закрыт «…» | — | — |
| `dev/test_migration/haiku/part4/RULES-509351e06.md:75` | D | 14. Строка `end: name` относится к снятому заголовку. Блоки закрываются отступом, как в образцах. | — | — |
| `dev/test_migration/haiku/part4/questions-part4.md:34` | D | `end: code`. Правило 14 относит `end:` к снятому заголовку. Вопрос: это закрытие действующего заголовка (оставит «…» | — | — |
| `dev/test_migration/haiku/part6/d54/receipt-54.md:25` | A~ | \| trailer_return_fn_structure_type (g9) \| exit 0 PASS, ok \| PASS \| 5 \| B \| не локализовано \| | — | — |
| `dev/test_migration/haiku/part6/d66/receipt-66.md:13` | A~ | \| trailer_return_fn_data (g9) \| PASS \| 5 \| не строился \| B, код 5 \| проба: ни одна строка не даёт PASS \| | — | — |
| `dev/test_migration/haiku/part6/d68/receipt-68-1.md:9` | A | \| trailer_return_fn_data \| PASS \| PASS \| seen 8 совпало с .expected \| A \| - \| | — | — |
| `dev/test_migration/haiku/part6/d68/receipt-68-1.md:11` | A | Классы A и C: A 1 (trailer_return_fn_data), C 2 (sub_error, struct_launch_operand_root), B 2 (var_copy_nesting, «…» | — | — |
| `dev/test_migration/haiku/part6/d68/receipt-68-1.md:19` | A | - bcbbac1b93e9ead1b128a4de46b572448646721488ac5afaba6cd9bf259eeb9c  part6/attempts/g9/trailer_return_fn_data.lm3 | — | — |
| `dev/test_migration/haiku/part6/d69/receipt-69-1.md:1` | A | # Расписка Haiku: -69, перенос trailer и три uninit_reference (SONNET-HAIKU-TESTMIG-20261129-69) | — | — |
| `dev/test_migration/haiku/part6/d69/receipt-69-1.md:5` | A~ | \| trailer_return_fn_data \| PASS \| PASS (перенос) \| seen 8 совпало, но назначение не сохранено \| D \| история (пра «…» | — | — |
| `dev/test_migration/haiku/part6/d69/receipt-69-1.md:10` | A | «…» A 1 (uninit_reference_visibility), D 1 (trailer_return_fn_data, история), B 2 (uninit_reference_merge, uninit_r «…» | — | — |
| `dev/test_migration/haiku/part6/d71/receipt-71-2.md:6` | A~ | \| trailer_return_named.lm3 \| g9 \| PASS (ok) \| PASS \| y 7 совпало с .expected (Point_case\y := x + 4 и вызов Poin «…» | — | — |
| `dev/test_migration/haiku/part6/d71/receipt-71-2.md:9` | D | «…» f_case переписан на Observed\hits; if закрыт end: if \| | — | — |
| `dev/test_migration/haiku/part6/d71/receipt-71-2.md:21` | A | - a97921f7196e16b51e58db02461302321b9355b89e041ed45e71b8e2b132e914  part6/attempts/g9/trailer_return_named.lm3 | — | — |
| `dev/test_migration/haiku/part6/receipt-g9.md:16` | A | \| trailer_return_fn_body.lm3 \| PASS \| run 5 \| значения совпали (.expected) \| D \| история снятой формы (правило «…» | — | — |
| `dev/test_migration/haiku/part6/receipt-g9.md:17` | A~ | \| trailer_return_fn_data.lm3 \| PASS \| PASS \| seen 8 совпало, но это не сохранённое назначение \| D \| история (пра «…» | — | — |
| `dev/test_migration/haiku/part6/receipt-g9.md:18` | A | \| trailer_return_fn_empty.lm3 \| PASS \| run 5 \| значения совпали (.expected) \| D \| история снятой формы (правило «…» | — | — |
| `dev/test_migration/haiku/part6/receipt-g9.md:19` | A~ | \| trailer_return_fn_structure_type.lm3 \| PASS \| run answered 5 \| нет .expected \| B \| вердикт exit 0 ok (успех); «…» | — | — |
| `dev/test_migration/haiku/part6/receipt-g9.md:20` | A~ | \| trailer_return_named.lm3 \| PASS \| PASS \| y 7 совпало с .expected (Point_case\y := x + 4 и вызов Point_case\Poi «…» | — | — |
| `dev/test_migration/haiku/part6/receipt-g9.md:21` | A | \| trailer_return_sub.lm3 \| PASS \| PASS \| значения совпали \| D \| история снятой формы (правило 41): терминальный «…» | — | — |
| `dev/test_migration/haiku/part6/receipt-g9.md:52` | A | «…» 63803ad1ffcf723e8b9cf323fb2f6084f38b1e27482d2d20c4f2a6ee259a84e7  part6/attempts/g9/trailer_return_fn_body.lm3 «…» | — | — |
| `dev/test_migration/haiku/part6/receipt-g9.md:53` | A | «…» 4e21e4a313dc43805f1e1ebc950698127c72359f2ce7723c3e2d1049998fc8fd  part6/attempts/g9/trailer_return_fn_empty.lm3 «…» | — | — |
| `dev/test_migration/haiku/part6/receipt-g9.md:54` | A | «…» c59b61425ddbc109fb66b52e5f6aacdbd4c83c2747ff3b7db5ce648de0afda8f  part6/attempts/g9/trailer_return_fn_structure «…» | — | — |
| `dev/test_migration/haiku/part6/receipt-g9.md:55` | A | «…» a97921f7196e16b51e58db02461302321b9355b89e041ed45e71b8e2b132e914  part6/attempts/g9/trailer_return_named.lm3 «…» | — | — |
| `dev/test_migration/haiku/part6/receipt-g9.md:56` | A | «…» bf6709c137218ac52953c5ed9446066d0a4beefaf059dc6ba13cf143775b0f5d  part6/attempts/g9/trailer_return_sub.lm3 «…» | — | — |
| `dev/test_migration/haiku/part6/receipt-summary-70.md:73` | A | - g9 trailer_return_named.lm3 | — | — |
| `dev/test_migration/haiku/part6/receipt-summary-70.md:245` | A | \| g9 \| trailer_return_fn_body.lm3 \| D \| | — | — |
| `dev/test_migration/haiku/part6/receipt-summary-70.md:246` | A | \| g9 \| trailer_return_fn_data.lm3 \| D \| | — | — |
| `dev/test_migration/haiku/part6/receipt-summary-70.md:247` | A | \| g9 \| trailer_return_fn_empty.lm3 \| D \| | — | — |
| `dev/test_migration/haiku/part6/receipt-summary-70.md:248` | A | \| g9 \| trailer_return_fn_structure_type.lm3 \| B \| | — | — |
| `dev/test_migration/haiku/part6/receipt-summary-70.md:249` | A | \| g9 \| trailer_return_named.lm3 \| B \| | — | — |
| `dev/test_migration/haiku/part6/receipt-summary-70.md:250` | A | \| g9 \| trailer_return_sub.lm3 \| D \| | — | — |
| `dev/test_migration/haiku/part6/summary_nz.md:73` | A | - trailer_return_fn_body.lm3 (g9) | — | — |
| `dev/test_migration/haiku/part6/summary_nz.md:74` | A | - trailer_return_fn_empty.lm3 (g9) | — | — |
| `dev/test_migration/haiku/part6/summary_nz.md:75` | A | - trailer_return_sub.lm3 (g9) | — | — |
| `dev/test_migration/haiku/receipt-rework-19.md:9` | C | - Прежние отказы «source level decrease must be one step» устранены: дочерние тела — колонные блоки `имя:` с «…» | — | — |
| `dev/test_migration/haiku/receipt-rework-22.md:40` | C~ | «…» текст без `end: os` (q7): ошибка разбора `source level decrease must be one step`, то есть `end: os` нужен | — | — |
| `dev/test_migration/haiku/rework/RULES-a48921a72.md:76` | D | хвоста ([уровни](../../../docs/spec/LMX_grammar.ru.md#close)). `end: имя`, относящийся к снятому | — | — |
| `dev/test_migration/helper/sprint40_status.md:125` | A | slot, struct, trailer, uninit, whole. Хэш cards после чистки: 31fd7f60... | — | — |
| `dev/test_migration/helper/sprint40_status.md:270` | D~ | СЛЕДУЮЩАЯ ПАРТИЯ (не начата): close_* — 10 файлов; отказы-формы end: (пины 2: decl_target, | — | — |
| `dev/test_migration/helper/sprint40_status.md:272` | D | two_levels) + close_if_word — ПОЗИТИВ (внешний end: закрывает через открытый внутренний if: | — | — |
| `dev/test_migration/helper/sprint40_status.md:286` | D | НАБЛЮДЕНИЕ: формы-слова Name:...end: Name — рабочая форма областей, закрываемых по имени; | — | — |
| `dev/test_migration/helper/sprint40_status.md:645` | C | admit_value); предложил вернуть прежний отказ, если ломает 21.8. Сборка lw12g; ошибка 13 из | — | — |
| `dev/test_migration/sonnet/RULES.md:76` | D | хвоста ([уровни](../../../docs/spec/LMX_grammar.ru.md#close)). `end: имя`, относящийся к снятому | — | — |
| `docs/com.mtk.map/README.md:103` | D | - `{end:red}` закрывает последнее открытие с close-value `red`, независимо от имени head: после `{style:red}`, «…» | — | — |
| `docs/com.mtk.map/examples/storage_cases.lmx:18` | F | return: 1 | — | — |
| `docs/com.mtk.map/examples/storage_cases.lmx:32` | F | return: 1 | — | — |
| `docs/com.mtk.map/examples/storage_cases.lmx:47` | F | return: 1 | — | — |
| `docs/com.mtk.map/examples/storage_cases.lmx:71` | F | return: 1 | — | — |
| `docs/com.mtk.map/examples/storage_cases.lmx:81` | F | return: 1 | — | — |
| `docs/com.mtk.map/examples/storage_cases.lmx:101` | F | return: 1 | — | — |
| `docs/com.mtk.map/examples/storage_cases.lmx:119` | F | return: 1 | — | — |
| `docs/com.mtk.map/examples/storage_cases.lmx:136` | F | return: 1 | — | — |
| `docs/com.mtk.map/examples/tag_cases.lmx:39` | F | return: 1 | — | — |
| `docs/com.mtk.map/examples/tag_cases.lmx:58` | F | return: 1 | — | — |
| `docs/com.mtk.map/examples/tag_cases.lmx:70` | F | return: 1 | — | — |
| `docs/com.mtk.map/examples/tag_cases.lmx:97` | F | return: 1 | — | — |
| `docs/com.mtk.map/examples/tag_cases.lmx:111` | F | return: 1 | — | — |
| `docs/com.mtk.map/examples/tag_cases.lmx:123` | F | return: 1 | — | — |
| `docs/com.mtk.map/examples/tag_cases.lmx:145` | F | return: 1 | — | — |
| `docs/com.mtk.map/p0/README.md:53` | A~ | не является trailer и не переносится в предшествующую Structure: в DATA он | — | — |
| `docs/com.mtk.map/p0/README.md:56` | C~ | отступами родителя и не вводит обязательного закрытия каждого блока. | — | — |
| `docs/com.mtk.map/p0/README.md:258` | D | - `{end: red}` выбирает последнее активное открытие с close value `red`, | — | — |
| `docs/com.mtk.map/p0/adapter.lmx:18` | F | return: result | — | — |
| `docs/com.mtk.map/p0/adapter.lmx:74` | F | return: MapTree\length(reader\document) | — | — |
| `docs/com.mtk.map/p0/cases.lmx:36` | F | return: 1 | — | — |
| `docs/com.mtk.map/p0/cases.lmx:45` | F | return: 1 | — | — |
| `docs/com.mtk.map/p0/cases.lmx:53` | F | return: 1 | — | — |
| `docs/com.mtk.map/p0/cases.lmx:74` | F | return: 1 | — | — |
| `docs/com.mtk.map/p0/example.lmx:184` | F | return: MapAnchors\scan(session\document, scope := markBinding\childDocument) | — | — |
| `docs/com.mtk.map/p0/incremental.lmx:18` | F | return: edit\begin | — | — |
| `docs/com.mtk.map/p0/incremental.lmx:64` | F | return: result | — | — |
| `docs/com.mtk.map/p0/incremental.lmx:134` | F | return: revision | — | — |
| `docs/com.mtk.map/p0/incremental.lmx:163` | F | return: 1 | — | — |
| `docs/com.mtk.map/p0/incremental.lmx:187` | F | return: 1 | — | — |
| `docs/com.mtk.map/p0/incremental.lmx:203` | F | return: result | — | — |
| `docs/com.mtk.map/p0/incremental.lmx:304` | F | return: P0MixApply\changed(session) | — | — |
| `docs/com.mtk.map/p0/subscriber.lmx:28` | F | return: receipt | — | — |
| `docs/com.mtk.map/src/anchors.lmx:182` | F | return: MapNil | — | — |
| `docs/com.mtk.map/src/anchors.lmx:264` | F | return: result | — | — |
| `docs/com.mtk.map/src/api.lmx:17` | F | return: 1 | — | — |
| `docs/com.mtk.map/src/api.lmx:40` | F | return: result | — | — |
| `docs/com.mtk.map/src/api.lmx:53` | F | return: -1 | — | — |
| `docs/com.mtk.map/src/api.lmx:78` | F | return: result | — | — |
| `docs/com.mtk.map/src/api.lmx:108` | F | return: result | — | — |
| `docs/com.mtk.map/src/api.lmx:126` | F | return: actual\tag | — | — |
| `docs/com.mtk.map/src/api.lmx:135` | F | return: value | — | — |
| `docs/com.mtk.map/src/api.lmx:146` | F | return: MapValueSame\same(MapItem\value(item create), value) | — | — |
| `docs/com.mtk.map/src/api.lmx:163` | F | return: result | — | — |
| `docs/com.mtk.map/src/api.lmx:257` | F | return: result | — | — |
| `docs/com.mtk.map/src/api.lmx:276` | F | return: MapVector\get(active, MapVector\size(active) - 1) | — | — |
| `docs/com.mtk.map/src/api.lmx:305` | F | return: lower | — | — |
| `docs/com.mtk.map/src/api.lmx:374` | F | return: MapTag\resize(tag begin end) | — | — |
| `docs/com.mtk.map/src/api.lmx:437` | F | return: result | — | — |
| `docs/com.mtk.map/src/api.lmx:453` | F | return: key\dictionary | — | — |
| `docs/com.mtk.map/src/api.lmx:467` | F | return: MapItem\setValue(item value 0) | — | — |
| `docs/com.mtk.map/src/bunch_metadata.lmx:183` | F | return: target | — | — |
| `docs/com.mtk.map/src/bytes.lmx:47` | F | return: MapBytes\view(units 0 count utf16) | — | — |
| `docs/com.mtk.map/src/bytes.lmx:62` | F | return: MapBytes\view(units) | — | — |
| `docs/com.mtk.map/src/bytes.lmx:72` | F | return: \bytes\units[bytes\begin + index] | — | — |
| `docs/com.mtk.map/src/bytes.lmx:83` | F | return: value | — | — |
| `docs/com.mtk.map/src/bytes.lmx:107` | F | return: MapBytes\view(bytes\units, bytes\begin + begin, end - begin, bytes\utf16) | — | — |
| `docs/com.mtk.map/src/bytes.lmx:190` | F | return: bytes | — | — |
| `docs/com.mtk.map/src/bytes.lmx:224` | F | return: count | — | — |
| `docs/com.mtk.map/src/bytes.lmx:233` | F | return: value | — | — |
| `docs/com.mtk.map/src/bytes.lmx:255` | F | return: 1 | — | — |
| `docs/com.mtk.map/src/bytes.lmx:266` | F | return: MapBytes\matches(left right 0 fold) | — | — |
| `docs/com.mtk.map/src/bytes.lmx:283` | F | return: 1 | — | — |
| `docs/com.mtk.map/src/bytes.lmx:303` | F | return: -1 | — | — |
| `docs/com.mtk.map/src/bytes.lmx:334` | F | return: -1 | — | — |
| `docs/com.mtk.map/src/bytes.lmx:374` | F | return: -1 | — | — |
| `docs/com.mtk.map/src/bytes.lmx:450` | F | return: amount | — | — |
| `docs/com.mtk.map/src/bytes.lmx:562` | F | return: 0 - result | — | — |
| `docs/com.mtk.map/src/bytes.lmx:590` | F | return: result | — | — |
| `docs/com.mtk.map/src/bytes.lmx:607` | F | return: value | — | — |
| `docs/com.mtk.map/src/bytes.lmx:646` | F | return: result | — | — |
| `docs/com.mtk.map/src/bytes.lmx:691` | F | return: result | — | — |
| `docs/com.mtk.map/src/bytes.lmx:745` | F | return: result | — | — |
| `docs/com.mtk.map/src/bytes.lmx:769` | F | return: result | — | — |
| `docs/com.mtk.map/src/bytes.lmx:798` | F | return: result | — | — |
| `docs/com.mtk.map/src/bytes.lmx:884` | F | return: result | — | — |
| `docs/com.mtk.map/src/bytes.lmx:916` | F | return: begin + found | — | — |
| `docs/com.mtk.map/src/bytes.lmx:981` | F | return: -1 | — | — |
| `docs/com.mtk.map/src/collections.lmx:13` | F | return: left + right | — | — |
| `docs/com.mtk.map/src/collections.lmx:36` | F | return: vector[index] | — | — |
| `docs/com.mtk.map/src/collections.lmx:102` | F | return: -1 | — | — |
| `docs/com.mtk.map/src/collections.lmx:127` | F | return: out | — | — |
| `docs/com.mtk.map/src/collections.lmx:188` | F | return: count | — | — |
| `docs/com.mtk.map/src/collections.lmx:213` | F | return: count | — | — |
| `docs/com.mtk.map/src/collections.lmx:248` | F | return: MapVector\remove(vector, length(vector) - 1) | — | — |
| `docs/com.mtk.map/src/collections.lmx:257` | F | return: vector[0] | — | — |
| `docs/com.mtk.map/src/collections.lmx:266` | F | return: vector[length(vector) - 1] | — | — |
| `docs/com.mtk.map/src/collections.lmx:277` | F | return: at | — | — |
| `docs/com.mtk.map/src/collections.lmx:288` | F | return: MapVector\push(vector value) | — | — |
| `docs/com.mtk.map/src/collections.lmx:396` | F | return: MapVector\indexOf(table\keys key) | — | — |
| `docs/com.mtk.map/src/collections.lmx:407` | F | return: table\values[at] | — | — |
| `docs/com.mtk.map/src/collections.lmx:462` | F | return: -1 | — | — |
| `docs/com.mtk.map/src/collections.lmx:473` | F | return: table\values[at] | — | — |
| `docs/com.mtk.map/src/collections.lmx:527` | F | return: iterator | — | — |
| `docs/com.mtk.map/src/collections.lmx:536` | F | return: iterator\position > iterator\begin | — | — |
| `docs/com.mtk.map/src/collections.lmx:560` | F | return: iterator | — | — |
| `docs/com.mtk.map/src/collections.lmx:692` | F | return: vector[index] | — | — |
| `docs/com.mtk.map/src/collections.lmx:724` | F | return: -1 | — | — |
| `docs/com.mtk.map/src/collections.lmx:735` | F | return: MapVector\push(vector value) | — | — |
| `docs/com.mtk.map/src/collections.lmx:746` | F | return: at | — | — |
| `docs/com.mtk.map/src/collections.lmx:789` | F | return: index\values[at] | — | — |
| `docs/com.mtk.map/src/collections.lmx:800` | F | return: index\values[at] | — | — |
| `docs/com.mtk.map/src/collections.lmx:841` | F | return: MapNil | — | — |
| `docs/com.mtk.map/src/collections.lmx:869` | F | return: MapIndex\put(index newCode value uniqueCode) | — | — |
| `docs/com.mtk.map/src/collections.lmx:883` | F | return: 1 | — | — |
| `docs/com.mtk.map/src/collections.lmx:933` | F | return: MapVector\insertArray(destination, staged, 0, length(destination), length(staged)) | — | — |
| `docs/com.mtk.map/src/collections.lmx:952` | F | return: value | — | — |
| `docs/com.mtk.map/src/collections.lmx:997` | F | return: value | — | — |
| `docs/com.mtk.map/src/collections.lmx:1009` | F | return: length(table\keys) | — | — |
| `docs/com.mtk.map/src/collections.lmx:1066` | F | return: -1 | — | — |
| `docs/com.mtk.map/src/collections.lmx:1077` | F | return: at | — | — |
| `docs/com.mtk.map/src/collections.lmx:1112` | F | return: end - begin | — | — |
| `docs/com.mtk.map/src/collections.lmx:1130` | F | return: end - begin | — | — |
| `docs/com.mtk.map/src/collections.lmx:1167` | F | return: MapLive\remove(entry\vector entry\index) | — | — |
| `docs/com.mtk.map/src/collections.lmx:1299` | F | return: -1 | — | — |
| `docs/com.mtk.map/src/concurrency.lmx:68` | F | return: notice | — | — |
| `docs/com.mtk.map/src/concurrency.lmx:98` | F | return: events | — | — |
| `docs/com.mtk.map/src/concurrency.lmx:239` | F | return: MapSnapshot\export(node\document, end := MapTree\length(node\document)) | — | — |
| `docs/com.mtk.map/src/cursor.lmx:25` | F | return: cursor | — | — |
| `docs/com.mtk.map/src/cursor.lmx:38` | F | return: position | — | — |
| `docs/com.mtk.map/src/cursor.lmx:47` | F | return: MapCursor\position(cursor) | — | — |
| `docs/com.mtk.map/src/cursor.lmx:82` | F | return: cursor | — | — |
| `docs/com.mtk.map/src/cursor.lmx:108` | F | return: MapNil | — | — |
| `docs/com.mtk.map/src/cursor.lmx:149` | F | return: 0 | — | — |
| `docs/com.mtk.map/src/cursor.lmx:189` | F | return: 0 | — | — |
| `docs/com.mtk.map/src/cursor.lmx:200` | F | return: MapCursor\compare(head cursor) <= 0 && MapCursor\compare(cursor tail) <= 0 | — | — |
| `docs/com.mtk.map/src/cursor.lmx:214` | F | return: MapTree\snapshot(cursor\document begin finish) | — | — |
| `docs/com.mtk.map/src/cursor.lmx:287` | F | return: result | — | — |
| `docs/com.mtk.map/src/cursor.lmx:343` | F | return: span | — | — |
| `docs/com.mtk.map/src/cursor.lmx:363` | F | return: MapSize\sum(MapCursor\position(span\head), position, span\document\scope\limit) | — | — |
| `docs/com.mtk.map/src/cursor.lmx:399` | F | return: at - begin | — | — |
| `docs/com.mtk.map/src/cursor.lmx:422` | F | return: MapTree\erase(span\document first last) | — | — |
| `docs/com.mtk.map/src/dictionary.lmx:44` | F | return: result | — | — |
| `docs/com.mtk.map/src/dictionary.lmx:76` | F | return: item | — | — |
| `docs/com.mtk.map/src/dictionary.lmx:90` | F | return: index | — | — |
| `docs/com.mtk.map/src/dictionary.lmx:95` | F | return: index | — | — |
| `docs/com.mtk.map/src/dictionary.lmx:121` | F | return: result | — | — |
| `docs/com.mtk.map/src/dictionary.lmx:144` | F | return: dictionary\calculator | — | — |
| `docs/com.mtk.map/src/dictionary.lmx:246` | F | return: result | — | — |
| `docs/com.mtk.map/src/factory.lmx:32` | F | return: MapItem\terminal(found create) | — | — |
| `docs/com.mtk.map/src/factory.lmx:61` | F | return: MapFactoryInvoke\run(branch) | — | — |
| `docs/com.mtk.map/src/factory.lmx:86` | F | return: MapNil | — | — |
| `docs/com.mtk.map/src/factory.lmx:91` | F | return: MapItem\remove(attribute) | — | — |
| `docs/com.mtk.map/src/factory.lmx:129` | F | return: MapFactoryInvoke\run(next) | — | — |
| `docs/com.mtk.map/src/factory.lmx:140` | F | return: MapFactoryInvoke\run(target, MapKeys\intern(target\document, MapItem\string(named))) | — | — |
| `docs/com.mtk.map/src/factory.lmx:207` | F | return: count | — | — |
| `docs/com.mtk.map/src/factory.lmx:279` | F | return: count | — | — |
| `docs/com.mtk.map/src/factory.lmx:314` | F | return: MapFactory\run(target) | — | — |
| `docs/com.mtk.map/src/factory.lmx:319` | F | return: MapFactory\run(target, MapKeys\intern(target\document step\name)) | — | — |
| `docs/com.mtk.map/src/factory.lmx:337` | F | return: count | — | — |
| `docs/com.mtk.map/src/io.lmx:251` | F | return: 1 | — | — |
| `docs/com.mtk.map/src/io.lmx:428` | F | return: reader\root | — | — |
| `docs/com.mtk.map/src/io.lmx:511` | F | return: tag | — | — |
| `docs/com.mtk.map/src/scope.lmx:35` | F | return: MapQuery\lookup(context, MapKeys\intern(cursor\document name), mode, create) | — | — |
| `docs/com.mtk.map/src/scope.lmx:48` | F | return: MapItem\value(item create) | — | — |
| `docs/com.mtk.map/src/scope.lmx:61` | F | return: MapItem\integer(item create) | — | — |
| `docs/com.mtk.map/src/scope.lmx:74` | F | return: MapItem\string(item create) | — | — |
| `docs/com.mtk.map/src/scope.lmx:87` | F | return: accept(value) | — | — |
| `docs/com.mtk.map/src/scope.lmx:104` | F | return: MapItem\setValue(item value) | — | — |
| `docs/com.mtk.map/src/scope.lmx:134` | F | return: result | — | — |
| `docs/com.mtk.map/src/scope.lmx:145` | F | return: MapFactory\run(item) | — | — |
| `docs/com.mtk.map/src/scope.lmx:162` | F | return: a >= c && b <= d | — | — |
| `docs/com.mtk.map/src/scope.lmx:217` | F | return: MapBytes\toText(bytes) | — | — |
| `docs/com.mtk.map/src/storage.lmx:106` | F | return: page | — | — |
| `docs/com.mtk.map/src/storage.lmx:128` | F | return: parent | — | — |
| `docs/com.mtk.map/src/storage.lmx:175` | F | return: removed | — | — |
| `docs/com.mtk.map/src/storage.lmx:234` | F | return: result | — | — |
| `docs/com.mtk.map/src/storage.lmx:250` | F | return: result | — | — |
| `docs/com.mtk.map/src/storage.lmx:441` | F | return: MapTree\begin(document) | — | — |
| `docs/com.mtk.map/src/storage.lmx:672` | F | return: result | — | — |
| `docs/com.mtk.map/src/storage.lmx:688` | F | return: a = b | — | — |
| `docs/com.mtk.map/src/storage.lmx:857` | F | return: (octet record) | — | — |
| `docs/com.mtk.map/src/storage.lmx:871` | F | return: admitted | — | — |
| `docs/com.mtk.map/src/tags.lmx:77` | F | return: MapNil | — | — |
| `docs/com.mtk.map/src/tags.lmx:265` | F | return: result | — | — |
| `docs/com.mtk.map/src/tags.lmx:291` | F | return: best | — | — |
| `docs/com.mtk.map/src/tags.lmx:304` | F | return: result | — | — |
| `docs/com.mtk.map/src/tags.lmx:443` | F | return: MapTagSetAttribute\set(tag key MapNil 1) | — | — |
| `docs/com.mtk.map/src/tags.lmx:492` | F | return: MapTagSetAttribute\set(root key MapNil 0) | — | — |
| `docs/com.mtk.map/src/tags.lmx:493` | F | return: MapTagSetAttribute\set(tag key MapNil 0) | — | — |
| `docs/com.mtk.map/src/tags.lmx:518` | F | return: MapNil | — | — |
| `docs/com.mtk.map/src/tags.lmx:520` | F | return: current | — | — |
| `docs/com.mtk.map/src/tags.lmx:548` | F | return: changed | — | — |
| `docs/com.mtk.map/src/transfer.lmx:153` | F | return: envelope | — | — |
| `docs/com.mtk.map/src/transfer.lmx:172` | F | return: MapNil | — | — |
| `docs/com.mtk.map/src/transfer.lmx:179` | F | return: existing | — | — |
| `docs/com.mtk.map/src/values.lmx:67` | F | return: 1 | — | — |
| `docs/com.mtk.map/src/values.lmx:84` | F | return: out | — | — |
| `docs/com.mtk.map/src/values.lmx:104` | F | return: out | — | — |
| `docs/com.mtk.map/src/values.lmx:156` | F | return: current | — | — |
| `docs/com.mtk.map/src/values.lmx:167` | F | return: trieNode\key | — | — |
| `docs/com.mtk.map/src/values.lmx:229` | F | return: link | — | — |
| `docs/com.mtk.map/src/values.lmx:245` | F | return: text | — | — |
| `docs/com.mtk.map/src/values.lmx:259` | F | return: current\value | — | — |
| `docs/com.mtk.map/src/values.lmx:303` | F | return: \value | — | — |
| `docs/com.mtk.map/src/values.lmx:317` | F | return: MapValueText\convert(value) | — | — |
| `docs/com.mtk.map/src/values.lmx:432` | F | return: result | — | — |
| `docs/com.mtk.map/validation/README.md:10` | AG | `---` закрывает вложенные блоки на целевом уровне; тела и терминальные формы | — | — |
| `docs/core_catalog/ARCHITECTURE.ru.md:47` | C | «…» дерева используются комментарии и штатные cutters; вставлять пустые строки между его дочерними методами нельзя. «…» | — | — |
| `docs/core_catalog/GROUPED_ADAPTERS.ru.md:20` | F-low | --- | — | — |
| `docs/core_catalog/GROUPED_ADAPTERS.ru.md:23` | F-low | --- | — | — |
| `docs/core_catalog/GROUPED_ADAPTERS.ru.md:27` | F-low | --- | — | — |
| `docs/core_catalog/bindings/acoustic_jansson.help.lmx:70` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/acoustic_liquid_dsp.help.lmx:75` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/acoustic_quiet.help.lmx:78` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/archives_cmp.help.lmx:75` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/archives_kuba_zip.help.lmx:78` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/archives_lzma_sdk.help.lmx:96` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/archives_mpack.help.lmx:78` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/archives_nanopb.help.lmx:112` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/archives_zstd.help.lmx:64` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/base_cephes.help.lmx:61` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/base_cmpfit.help.lmx:107` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/base_cquadpack.help.lmx:66` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/base_curl.help.lmx:87` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/base_decnumber.help.lmx:82` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/base_kissfft.help.lmx:64` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/base_klib.help.lmx:63` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/base_libsodium.help.lmx:64` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/base_libtommath.help.lmx:65` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/base_linmath.help.lmx:79` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/base_mbedtls.help.lmx:64` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/base_mpdecimal.help.lmx:79` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/base_sljit.help.lmx:91` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/base_sobol.help.lmx:64` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/base_sparse_grid_hw.help.lmx:64` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/base_sqlite3.help.lmx:64` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/base_stb.help.lmx:86` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/base_stc.help.lmx:78` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/base_stroud_rule.help.lmx:62` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/base_tinyspline.help.lmx:78` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/base_wavelib.help.lmx:61` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/base_xoshiro.help.lmx:78` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/base_zlib.help.lmx:82` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/bundles_extra_cute_aseprite.help.lmx:92` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/bundles_extra_cute_c2.help.lmx:80` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/bundles_extra_cute_net.help.lmx:80` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/bundles_extra_cute_png.help.lmx:110` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/bundles_extra_cute_sound.help.lmx:78` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/bundles_extra_cute_spritebatch.help.lmx:93` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/bundles_extra_cute_sync.help.lmx:78` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/bundles_extra_cute_tiled.help.lmx:66` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/bundles_extra_ea_libc.help.lmx:61` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/bundles_extra_gb.help.lmx:79` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/channel_codes_libcorrect.help.lmx:64` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/control_extra_coremqtt.help.lmx:93` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/control_extra_fixkalman.help.lmx:143` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/control_extra_fusion.help.lmx:65` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/control_extra_libcanard.help.lmx:78` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/control_extra_lwip.help.lmx:78` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/control_extra_nanomodbus.help.lmx:86` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/control_extra_pid.help.lmx:88` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/core_helpers_ryu.help.lmx:102` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/core_helpers_tlsf.help.lmx:61` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/databases_hiredis.help.lmx:131` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/databases_mongo_c_driver.help.lmx:75` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/documents_cgltf.help.lmx:77` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/documents_ezxml.help.lmx:91` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/documents_fast_obj.help.lmx:96` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/documents_gumbo.help.lmx:80` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/documents_libyaml.help.lmx:89` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/documents_md4c.help.lmx:139` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/documents_pdfgen.help.lmx:78` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/documents_tomlc99.help.lmx:78` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/documents_yxml.help.lmx:81` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/embeddings_static_embeddings.help.lmx:131` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/extras_cglm.help.lmx:70` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/extras_qrcodegen.help.lmx:77` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/extras_quirc.help.lmx:78` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/extras_tiny_regex_c.help.lmx:99` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/extras_tinyfiledialogs.help.lmx:77` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/extras_whereami.help.lmx:91` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/genann_genann.help.lmx:85` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/geospatial_geodesic.help.lmx:138` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/geospatial_h3.help.lmx:78` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/geospatial_minmea.help.lmx:77` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/geospatial_rtree.help.lmx:79` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/geospatial_shapelib.help.lmx:78` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/graphics_gifdec.help.lmx:81` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/graphics_libspng.help.lmx:100` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/graphics_lodepng.help.lmx:78` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/graphics_microui.help.lmx:80` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/graphics_msf_gif.help.lmx:136` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/graphics_nanojpeg.help.lmx:77` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/graphics_nuklear.help.lmx:77` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/graphics_olive.help.lmx:85` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/graphics_qoi.help.lmx:98` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/graphics_sokol.help.lmx:77` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/graphics_tjpgdec.help.lmx:104` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/graphics_tpng.help.lmx:119` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/http_parser_llhttp.help.lmx:78` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/kann_kann.help.lmx:81` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/knowledge_extra_libdmtx.help.lmx:77` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/knowledge_extra_liblbfgs.help.lmx:112` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/knowledge_extra_libtiff.help.lmx:65` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/knowledge_extra_libxls.help.lmx:82` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/knowledge_extra_matio.help.lmx:97` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/knowledge_extra_pcre2.help.lmx:78` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/media_TinySoundFont.help.lmx:92` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/media_dr_flac.help.lmx:97` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/media_dr_mp3.help.lmx:105` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/media_dr_wav.help.lmx:77` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/media_h264bsd.help.lmx:83` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/media_jo_gif.help.lmx:154` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/media_jo_mp1.help.lmx:108` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/media_jo_mpeg.help.lmx:138` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/media_libwebp.help.lmx:61` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/media_miniaudio.help.lmx:82` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/media_minih264.help.lmx:109` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/media_minimp3.help.lmx:81` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/media_nestegg.help.lmx:81` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/media_pl_mpeg.help.lmx:78` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/micro_mlp_afan_neural_network.help.lmx:72` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/micro_mlp_tinn.help.lmx:104` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/netsurf_extra_libcss.help.lmx:78` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/netsurf_extra_libdom.help.lmx:78` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/netsurf_extra_libhubbub.help.lmx:119` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/netsurf_extra_libnsbmp.help.lmx:118` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/netsurf_extra_libnsgif.help.lmx:103` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/netsurf_extra_libparserutils.help.lmx:81` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/netsurf_extra_libsvgtiny.help.lmx:141` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/netsurf_extra_libwapcaplet.help.lmx:126` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/network_extra_cares.help.lmx:132` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/network_extra_libevent.help.lmx:79` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/network_extra_mdns.help.lmx:78` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.help.lmx:67` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/nnom_nnom.help.lmx:79` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/numeric_extra_cminpack.help.lmx:83` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/numeric_extra_fp16.help.lmx:78` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/numeric_extra_imath.help.lmx:78` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/numeric_extra_libbf.help.lmx:82` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/numeric_extra_libfixmath.help.lmx:79` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/numeric_extra_libfixmatrix.help.lmx:93` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/numeric_extra_libtomfloat.help.lmx:82` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/numeric_extra_pcg_c.help.lmx:78` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/numeric_extra_pffft.help.lmx:79` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/numeric_extra_softfloat.help.lmx:81` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/orbits_sgp4.help.lmx:64` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/pdf_extra_pdfio.help.lmx:79` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/platform_extra_apr.help.lmx:79` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/platform_extra_apr_util.help.lmx:79` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/platform_extra_sdl3.help.lmx:66` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/postgresql_postgresql_libpq.help.lmx:83` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/science_extra_erfa.help.lmx:63` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/science_extra_liblsoda.help.lmx:118` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/scientific_formats_hdf5.help.lmx:78` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/scientific_formats_libxml2.help.lmx:78` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/scientific_formats_netcdf.help.lmx:89` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/scientific_formats_pnetcdf.help.lmx:86` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/sqlite_vec_sqlite_vec.help.lmx:101` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/storage_extra_fatfs.help.lmx:130` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/storage_extra_flashdb.help.lmx:86` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/storage_extra_heatshrink.help.lmx:116` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/storage_extra_littlefs.help.lmx:87` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/storage_extra_qcbor.help.lmx:87` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/storage_extra_spiffs.help.lmx:119` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/storage_extra_tinycbor.help.lmx:101` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/systems_cjson.help.lmx:83` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/systems_dyad.help.lmx:79` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/systems_enet.help.lmx:79` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/systems_jsmn.help.lmx:195` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/systems_libssh2.help.lmx:79` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/systems_libvterm.help.lmx:112` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/systems_lz4.help.lmx:72` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/systems_microtar.help.lmx:82` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/systems_miniz.help.lmx:86` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/systems_monocypher.help.lmx:82` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/systems_tinycthread.help.lmx:83` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/systems_tinydir.help.lmx:82` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/tensors_mint.help.lmx:80` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/tensors_utensil.help.lmx:86` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/text_hash_extra_inih.help.lmx:86` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/text_hash_extra_isocline.help.lmx:83` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/text_hash_extra_libccd.help.lmx:86` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/text_hash_extra_libdivsufsort.help.lmx:115` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/text_hash_extra_libtess2.help.lmx:79` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/text_hash_extra_libunibreak.help.lmx:86` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/text_hash_extra_xxhash_modern.help.lmx:98` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/text_paths_cwalk.help.lmx:116` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/text_paths_utf8.help.lmx:79` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/xlsxio_expat.help.lmx:79` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/xlsxio_minizip.help.lmx:85` | F | return: 1 | — | — |
| `docs/core_catalog/bindings/xlsxio_xlsxio.help.lmx:92` | F | return: 1 | — | — |
| `docs/core_catalog/help/FORMAT.md:50` | F-low | --- | — | — |
| `docs/core_catalog/help/FORMAT.md:111` | AB~ | `return` is never a trailer. Its DATA form describes a result, and its CODE | — | — |
| `docs/core_catalog/help/FORMAT.md:125` | B~ | belongs to their enclosing body; it is not the final field of the `else` | — | — |
| `docs/core_catalog/help/README.md:57` | AB~ | `return` never serves as a trailer and never attaches to the preceding | — | — |
| `docs/core_catalog/help/README.md:73` | F | return: 0 | — | — |
| `docs/core_catalog/types/abi_types.lmx:93` | F | return: 1 | — | — |
| `docs/core_catalog/types/native_adapters/abi_bool.lm2:15` | F | return: value | — | — |
| `docs/core_catalog/types/native_adapters/abi_bool.lm2:40` | F | return: BridgeAbiIntegerMake\make(text) | — | — |
| `docs/core_catalog/types/native_adapters/abi_char.lm2:15` | F | return: value | — | — |
| `docs/core_catalog/types/native_adapters/abi_char.lm2:40` | F | return: BridgeAbiIntegerMake\make(text) | — | — |
| `docs/core_catalog/types/native_adapters/abi_fast16.lm2:15` | F | return: value | — | — |
| `docs/core_catalog/types/native_adapters/abi_fast16.lm2:40` | F | return: BridgeAbiIntegerMake\make(text) | — | — |
| `docs/core_catalog/types/native_adapters/abi_fast32.lm2:15` | F | return: value | — | — |
| `docs/core_catalog/types/native_adapters/abi_fast32.lm2:40` | F | return: BridgeAbiIntegerMake\make(text) | — | — |
| `docs/core_catalog/types/native_adapters/abi_fast64.lm2:15` | F | return: value | — | — |
| `docs/core_catalog/types/native_adapters/abi_fast64.lm2:40` | F | return: BridgeAbiIntegerMake\make(text) | — | — |
| `docs/core_catalog/types/native_adapters/abi_fast8.lm2:15` | F | return: value | — | — |
| `docs/core_catalog/types/native_adapters/abi_fast8.lm2:40` | F | return: BridgeAbiIntegerMake\make(text) | — | — |
| `docs/core_catalog/types/native_adapters/abi_i16.lm2:15` | F | return: value | — | — |
| `docs/core_catalog/types/native_adapters/abi_i16.lm2:40` | F | return: BridgeAbiIntegerMake\make(text) | — | — |
| `docs/core_catalog/types/native_adapters/abi_i32.lm2:15` | F | return: value | — | — |
| `docs/core_catalog/types/native_adapters/abi_i32.lm2:40` | F | return: BridgeAbiIntegerMake\make(text) | — | — |
| `docs/core_catalog/types/native_adapters/abi_i64.lm2:15` | F | return: value | — | — |
| `docs/core_catalog/types/native_adapters/abi_i64.lm2:40` | F | return: BridgeAbiIntegerMake\make(text) | — | — |
| `docs/core_catalog/types/native_adapters/abi_i8.lm2:15` | F | return: value | — | — |
| `docs/core_catalog/types/native_adapters/abi_i8.lm2:40` | F | return: BridgeAbiIntegerMake\make(text) | — | — |
| `docs/core_catalog/types/native_adapters/abi_int.lm2:15` | F | return: value | — | — |
| `docs/core_catalog/types/native_adapters/abi_int.lm2:40` | F | return: BridgeAbiIntegerMake\make(text) | — | — |
| `docs/core_catalog/types/native_adapters/abi_intmax.lm2:15` | F | return: value | — | — |
| `docs/core_catalog/types/native_adapters/abi_intmax.lm2:40` | F | return: BridgeAbiIntegerMake\make(text) | — | — |
| `docs/core_catalog/types/native_adapters/abi_intptr.lm2:15` | F | return: value | — | — |
| `docs/core_catalog/types/native_adapters/abi_intptr.lm2:40` | F | return: BridgeAbiIntegerMake\make(text) | — | — |
| `docs/core_catalog/types/native_adapters/abi_least16.lm2:15` | F | return: value | — | — |
| `docs/core_catalog/types/native_adapters/abi_least16.lm2:40` | F | return: BridgeAbiIntegerMake\make(text) | — | — |
| `docs/core_catalog/types/native_adapters/abi_least32.lm2:15` | F | return: value | — | — |
| `docs/core_catalog/types/native_adapters/abi_least32.lm2:40` | F | return: BridgeAbiIntegerMake\make(text) | — | — |
| `docs/core_catalog/types/native_adapters/abi_least64.lm2:15` | F | return: value | — | — |
| `docs/core_catalog/types/native_adapters/abi_least64.lm2:40` | F | return: BridgeAbiIntegerMake\make(text) | — | — |
| `docs/core_catalog/types/native_adapters/abi_least8.lm2:15` | F | return: value | — | — |
| `docs/core_catalog/types/native_adapters/abi_least8.lm2:40` | F | return: BridgeAbiIntegerMake\make(text) | — | — |
| `docs/core_catalog/types/native_adapters/abi_llong.lm2:15` | F | return: value | — | — |
| `docs/core_catalog/types/native_adapters/abi_llong.lm2:40` | F | return: BridgeAbiIntegerMake\make(text) | — | — |
| `docs/core_catalog/types/native_adapters/abi_long.lm2:15` | F | return: value | — | — |
| `docs/core_catalog/types/native_adapters/abi_long.lm2:40` | F | return: BridgeAbiIntegerMake\make(text) | — | — |
| `docs/core_catalog/types/native_adapters/abi_ptrdiff.lm2:15` | F | return: value | — | — |
| `docs/core_catalog/types/native_adapters/abi_ptrdiff.lm2:40` | F | return: BridgeAbiIntegerMake\make(text) | — | — |
| `docs/core_catalog/types/native_adapters/abi_schar.lm2:15` | F | return: value | — | — |
| `docs/core_catalog/types/native_adapters/abi_schar.lm2:40` | F | return: BridgeAbiIntegerMake\make(text) | — | — |
| `docs/core_catalog/types/native_adapters/abi_short.lm2:15` | F | return: value | — | — |
| `docs/core_catalog/types/native_adapters/abi_short.lm2:40` | F | return: BridgeAbiIntegerMake\make(text) | — | — |
| `docs/core_catalog/types/native_adapters/abi_sig_atomic.lm2:15` | F | return: value | — | — |
| `docs/core_catalog/types/native_adapters/abi_sig_atomic.lm2:40` | F | return: BridgeAbiIntegerMake\make(text) | — | — |
| `docs/core_catalog/types/native_adapters/abi_size.lm2:15` | F | return: value | — | — |
| `docs/core_catalog/types/native_adapters/abi_size.lm2:40` | F | return: BridgeAbiIntegerMake\make(text) | — | — |
| `docs/core_catalog/types/native_adapters/abi_u16.lm2:15` | F | return: value | — | — |
| `docs/core_catalog/types/native_adapters/abi_u16.lm2:40` | F | return: BridgeAbiIntegerMake\make(text) | — | — |
| `docs/core_catalog/types/native_adapters/abi_u32.lm2:15` | F | return: value | — | — |
| `docs/core_catalog/types/native_adapters/abi_u32.lm2:40` | F | return: BridgeAbiIntegerMake\make(text) | — | — |
| `docs/core_catalog/types/native_adapters/abi_u64.lm2:15` | F | return: value | — | — |
| `docs/core_catalog/types/native_adapters/abi_u64.lm2:40` | F | return: BridgeAbiIntegerMake\make(text) | — | — |
| `docs/core_catalog/types/native_adapters/abi_u8.lm2:15` | F | return: value | — | — |
| `docs/core_catalog/types/native_adapters/abi_u8.lm2:40` | F | return: BridgeAbiIntegerMake\make(text) | — | — |
| `docs/core_catalog/types/native_adapters/abi_uchar.lm2:15` | F | return: value | — | — |
| `docs/core_catalog/types/native_adapters/abi_uchar.lm2:40` | F | return: BridgeAbiIntegerMake\make(text) | — | — |
| `docs/core_catalog/types/native_adapters/abi_ufast16.lm2:15` | F | return: value | — | — |
| `docs/core_catalog/types/native_adapters/abi_ufast16.lm2:40` | F | return: BridgeAbiIntegerMake\make(text) | — | — |
| `docs/core_catalog/types/native_adapters/abi_ufast32.lm2:15` | F | return: value | — | — |
| `docs/core_catalog/types/native_adapters/abi_ufast32.lm2:40` | F | return: BridgeAbiIntegerMake\make(text) | — | — |
| `docs/core_catalog/types/native_adapters/abi_ufast64.lm2:15` | F | return: value | — | — |
| `docs/core_catalog/types/native_adapters/abi_ufast64.lm2:40` | F | return: BridgeAbiIntegerMake\make(text) | — | — |
| `docs/core_catalog/types/native_adapters/abi_ufast8.lm2:15` | F | return: value | — | — |
| `docs/core_catalog/types/native_adapters/abi_ufast8.lm2:40` | F | return: BridgeAbiIntegerMake\make(text) | — | — |
| `docs/core_catalog/types/native_adapters/abi_uint.lm2:15` | F | return: value | — | — |
| `docs/core_catalog/types/native_adapters/abi_uint.lm2:40` | F | return: BridgeAbiIntegerMake\make(text) | — | — |
| `docs/core_catalog/types/native_adapters/abi_uintmax.lm2:15` | F | return: value | — | — |
| `docs/core_catalog/types/native_adapters/abi_uintmax.lm2:40` | F | return: BridgeAbiIntegerMake\make(text) | — | — |
| `docs/core_catalog/types/native_adapters/abi_uintptr.lm2:15` | F | return: value | — | — |
| `docs/core_catalog/types/native_adapters/abi_uintptr.lm2:40` | F | return: BridgeAbiIntegerMake\make(text) | — | — |
| `docs/core_catalog/types/native_adapters/abi_uleast16.lm2:15` | F | return: value | — | — |
| `docs/core_catalog/types/native_adapters/abi_uleast16.lm2:40` | F | return: BridgeAbiIntegerMake\make(text) | — | — |
| `docs/core_catalog/types/native_adapters/abi_uleast32.lm2:15` | F | return: value | — | — |
| `docs/core_catalog/types/native_adapters/abi_uleast32.lm2:40` | F | return: BridgeAbiIntegerMake\make(text) | — | — |
| `docs/core_catalog/types/native_adapters/abi_uleast64.lm2:15` | F | return: value | — | — |
| `docs/core_catalog/types/native_adapters/abi_uleast64.lm2:40` | F | return: BridgeAbiIntegerMake\make(text) | — | — |
| `docs/core_catalog/types/native_adapters/abi_uleast8.lm2:15` | F | return: value | — | — |
| `docs/core_catalog/types/native_adapters/abi_uleast8.lm2:40` | F | return: BridgeAbiIntegerMake\make(text) | — | — |
| `docs/core_catalog/types/native_adapters/abi_ullong.lm2:15` | F | return: value | — | — |
| `docs/core_catalog/types/native_adapters/abi_ullong.lm2:40` | F | return: BridgeAbiIntegerMake\make(text) | — | — |
| `docs/core_catalog/types/native_adapters/abi_ulong.lm2:15` | F | return: value | — | — |
| `docs/core_catalog/types/native_adapters/abi_ulong.lm2:40` | F | return: BridgeAbiIntegerMake\make(text) | — | — |
| `docs/core_catalog/types/native_adapters/abi_ushort.lm2:15` | F | return: value | — | — |
| `docs/core_catalog/types/native_adapters/abi_ushort.lm2:40` | F | return: BridgeAbiIntegerMake\make(text) | — | — |
| `docs/core_catalog/types/native_adapters/abi_wchar.lm2:15` | F | return: value | — | — |
| `docs/core_catalog/types/native_adapters/abi_wchar.lm2:40` | F | return: BridgeAbiIntegerMake\make(text) | — | — |
| `docs/core_catalog/types/native_adapters/abi_wint.lm2:15` | F | return: value | — | — |
| `docs/core_catalog/types/native_adapters/abi_wint.lm2:40` | F | return: BridgeAbiIntegerMake\make(text) | — | — |
| `docs/core_catalog/validation/README.ru.md:117` | C~ | \| Статический LMX-текст \| Отступы, cutters, границы форм и расположение `c.*`; без ошибок и неподдержанных форм «…» | — | — |
| `docs/core_catalog/validation/README.ru.md:118` | CD | «…» переходу, пустой строке или EOF; необходимые cutters и маркеры групп сохранены \| [closer_normalization.json](cl «…» | — | — |
| `docs/runtime_server/examples/01_table_and_tree.lmx:30` | F | return: result | — | — |
| `docs/runtime_server/examples/06_hot_replace.lmx:16` | F | return: LmxServerDispatch\execute(runtime := runtime; scope := scope; sourceKind := sourceKind; source := source «…» | — | — |
| `docs/runtime_server/src/catalogue.lmx:188` | F | return: LmxCatalogueDrain\collect(port := port, scope := scope, cursor := cursor, maxFacts := maxFacts) | — | — |
| `docs/short/GRAMMAR.md:68` | CD | «…» или `---`. Отсекатель закрывает только перескок глубже чем на один уровень; снижение на один уровень закрываетс «…» | — | — |
| `docs/short/GRAMMAR.md:69` | AB | \| `return` в позиции трейлера \| Закрывает все открытые уровни и метод целиком. \| | — | — |
| `docs/short/GRAMMAR.md:70` | A | \| Пустая физическая строка \| Трейлер уровня 0: закрывает все открытые блоки, кроме самого уровня 0. \| | — | — |
| `docs/short/GRAMMAR.md:73` | D | закрывается через `end: dataset`, а `[]: matrix` — через `end: []`. Поля | — | — |
| `docs/short/GRAMMAR.md:74` | D~ | `harvest` и `matrix` не задают цель закрытия. Уровень строки `end:` определяет, | — | — |
| `docs/short/SEMANTICS.md:319` | F-low | --- | — | — |
| `docs/short/SEMANTICS.md:322` | F-low | --- | — | — |
| `docs/spec/CORE.md:188` | B+ | In CODE an ordinary Structure form is a call; a following sibling return acts in that enclosing CODE. | — | — |
| `docs/spec/CORE.md:189` | AB~+ | A return written in DATA describes a result. Return has no trailer role: the action that returns from | — | — |
| `docs/spec/GENERIC_EQUALITY.md:66` | F | return: \first = \second | — | — |
| `docs/spec/GENERIC_OPERATIONS.md:247` | F | return: -1 | — | — |
| `docs/spec/GENERIC_OPERATIONS.md:260` | F | return: FxSequenceDifference\find( | — | — |
| `docs/spec/GENERIC_OPERATIONS.md:304` | F-low | --- | — | — |
| `docs/spec/GENERIC_OPERATIONS.md:308` | F-low | --- | — | — |
| `docs/spec/GENERIC_OPERATIONS.md:310` | F | return: -1 | — | — |
| `docs/spec/GENERIC_OPERATIONS.md:462` | F | return: heldPosition + count | — | — |
| `docs/spec/GENERIC_OPERATIONS.md:492` | F | return: heldPosition + 1 | — | — |
| `docs/spec/GENERIC_OPERATIONS.md:519` | F | return: operation | — | — |
| `docs/spec/GENERIC_OPERATIONS.md:549` | F | return: heldPosition + 1 | — | — |
| `docs/spec/GENERIC_OPERATIONS.md:601` | F | return: heldPosition + 1 | — | — |
| `docs/spec/GENERIC_OPERATIONS.md:682` | F | return: FxSeqConcat\concat(FxStdReplicate\replicate(items count)) | — | — |
| `docs/spec/L2_L3_CODING_INSTRUCTION.md:138` | F | return: reserve\extend(arena refs need) | — | — |
| `docs/spec/L2_L3_CODING_INSTRUCTION.md:196` | F | return: total | — | — |
| `docs/spec/L2_L3_CODING_INSTRUCTION.md:305` | B | `if/else/return` example parses, translates and runs with the return in the enclosing block | — | — |
| `docs/spec/L2_L3_CODING_INSTRUCTION.md:308` | B+ | An ordinary Structure form in CODE is a call, so a following sibling `return` belongs to the enclosing | — | — |
| `docs/spec/L2_L3_CODING_INSTRUCTION.md:309` | AB~+ | CODE. In DATA a return describes the result. Return has no trailer role: an executable return from a | — | — |
| `docs/spec/L2_L3_CODING_INSTRUCTION.md:451` | D+ | P0 stores `end: head` at its written level. The semantic consumer gives it the completion meaning | — | — |
| `docs/spec/L2_L3_CODING_INSTRUCTION.md:457` | B | return action is written in its body. A sibling return after a call remains in the enclosing CODE; | — | — |
| `docs/spec/L2_L3_CODING_INSTRUCTION.md:458` | A~+ | it has no trailer role for the preceding Structure. | — | — |
| `docs/spec/L2_spec_en.md:130` | C~,H | to the document root, as a cutter at virtual level −1. It creates no graph field or instruction and | docs/spec/L2_spec_ru.md (нет совпадения у якоря «interpretable-tree») | — |
| `docs/spec/LMX_grammar.en.md:45` | B,H | «…» result contract. In CODE, it performs the return from the enclosing callable. A written `end` receives its opti «…» | docs/spec/LMX_grammar.ru.md (нет совпадения у якоря «parser-semantic-boundary») | — |
| `docs/spec/LMX_grammar.en.md:55` | F | return: 0 | — | — |
| `docs/spec/LMX_grammar.en.md:58` | B,H | Both branches continue to `return: 0` in the enclosing method. A headed Structure in CODE calls its target; the «…» | docs/spec/LMX_grammar.ru.md (нет совпадения у якоря «parser-semantic-boundary») | — |
| `docs/spec/LMX_grammar.en.md:66` | F-low | end: heading | — | — |
| `docs/spec/LMX_grammar.en.md:263` | C,H | A larger raw passage is enclosed by two pure lines containing the same number N of `=` characters, where 3 ≤ «…» | docs/spec/LMX_grammar.ru.md (нет совпадения у якоря «block-text») | — |
| `docs/spec/LMX_grammar.en.md:461` | AD~ | «…» return to the opener level. `end:` and terminal closers do not replace missing `)`/`]`. | docs/spec/LMX_grammar.ru.md:461 | — |
| `docs/spec/LMX_grammar.en.md:538` | B~,H | «…» levels \| Complete the intervening blocks and return to the indicated established level; no explicit closing «…» | docs/spec/LMX_grammar.ru.md (нет совпадения у якоря «levels») | — |
| `docs/spec/LMX_grammar.en.md:541` | D~ | «…» semantics. Naming a Frame does not require `end:`. | docs/spec/LMX_grammar.ru.md:541 | — |
| `docs/spec/LMX_grammar.en.md:549` | C~,H | «…» completed physical line's level can be only one step. The number of colons on the preceding line therefore does «…» | docs/spec/LMX_grammar.ru.md (нет совпадения у якоря «levels») | — |
| `docs/spec/LMX_grammar.en.md:585` | D~+ | «…» following example includes an optional `end: Point` as an ordinary sibling Frame; its closing-head meaning is «…» | docs/spec/LMX_grammar.ru.md:541 | — |
| `docs/spec/LMX_grammar.en.md:638` | A~ | «…» are completed; there is no «an additional trailer is needed» error. \| | docs/spec/LMX_grammar.ru.md:585 | — |
| `docs/spec/LMX_grammar.en.md:682` | A | .                               # trailer of previous + head of next anonymous Structure | docs/spec/LMX_grammar.ru.md:585 | — |
| `docs/spec/LMX_grammar.en.md:684` | A | .                               # trailer | docs/spec/LMX_grammar.ru.md:585 | — |
| `docs/spec/LMX_grammar.en.md:731` | D+ | A written `end: head` is an ordinary Frame at its source level. Its optional completion role belongs to the sema «…» | docs/spec/LMX_grammar.ru.md:731 | — |
| `docs/spec/LMX_grammar.en.md:738` | F-low | end: Point | — | — |
| `docs/spec/LMX_grammar.en.md:758` | B~,H | «…» does not supply square's final action. A return after a call, if or else at the same body level acts in the «…» | docs/spec/LMX_grammar.ru.md (нет совпадения у якоря «close») | — |
| `docs/spec/LMX_grammar.en.md:760` | E~,H | `until: condition` is an ordinary form whose postcondition-loop meaning is supplied by its consuming semantic «…» | docs/spec/LMX_grammar.ru.md (нет совпадения у якоря «close») | — |
| `docs/spec/LMX_grammar.en.md:782` | D~+ | «…» remains an ordinary atom; it is not the `end: head` semantic completion form. | docs/spec/LMX_grammar.ru.md:811 | — |
| `docs/spec/LMX_grammar.en.md:811` | D | «…» is parsed as a separate document. In `{end: blue}`, the parser retains a separate Structure headed by `end` «…» | docs/spec/LMX_grammar.ru.md:811 | — |
| `docs/spec/LMX_grammar.en.md:842` | D~ | «…» closes the latest active explicit mark; `{end: name}` closes the latest active mark with that close value regar «…» | docs/spec/LMX_grammar.ru.md:842 | — |
| `docs/spec/LMX_grammar.en.md:983` | A~ | «…» admitting EOF closure. No final blank line or trailer is required, and one final LF need not be treated as a «…» | docs/spec/LMX_grammar.ru.md:983 | — |
| `docs/spec/LMX_grammar.en.md:1037` | C,H | blank-line root termination and explicit tail cutters. A reference sequence is | docs/spec/LMX_grammar.ru.md (нет совпадения у якоря «receiver-library-syntax») | — |
| `docs/spec/LMX_grammar.en.md:1668` | A~,H | // Physical newline is not a short-form trailer; after newline, the next | docs/spec/LMX_grammar.ru.md (нет совпадения у якоря «ebnf») | — |
| `docs/spec/LMX_grammar.en.md:1704` | A,H | // trailer by itself; the following source level determines continuation | docs/spec/LMX_grammar.ru.md (нет совпадения у якоря «ebnf») | — |
| `docs/spec/LMX_grammar.ru.md:55` | F | return: 0 | — | — |
| `docs/spec/LMX_grammar.ru.md:66` | F-low | end: heading | — | — |
| `docs/spec/LMX_grammar.ru.md:461` | AD~ | «…» соответствующая закрывающая скобка. `end:` и терминальные закрытия не заменяют недостающие `)`/`]`. | docs/spec/LMX_grammar.en.md:461 | — |
| `docs/spec/LMX_grammar.ru.md:541` | D~ | «…» объявления. Именованность Frame не требует `end:`. | docs/spec/LMX_grammar.en.md:541 | — |
| `docs/spec/LMX_grammar.ru.md:585` | AD~+ | «…» Point` записан обычным соседним Frame; смысл закрытия по голове обрабатывается семантически. Пропуск поля end «…» | docs/spec/LMX_grammar.en.md:541 | — |
| `docs/spec/LMX_grammar.ru.md:638` | A~ | «…» завершены; ошибка «нужен дополнительный трейлер» отсутствует. \| | docs/spec/LMX_grammar.en.md:638 | — |
| `docs/spec/LMX_grammar.ru.md:682` | A | .                               # trailer of previous + head of next anonymous Structure | docs/spec/LMX_grammar.en.md:638 | — |
| `docs/spec/LMX_grammar.ru.md:684` | A | .                               # trailer | docs/spec/LMX_grammar.en.md:638 | — |
| `docs/spec/LMX_grammar.ru.md:731` | D+ | Запись `end: head` — обычный Frame на своём уровне исходника. Его необязательная роль завершения принадлежит «…» | docs/spec/LMX_grammar.en.md:731 | — |
| `docs/spec/LMX_grammar.ru.md:738` | F-low | end: Point | — | — |
| `docs/spec/LMX_grammar.ru.md:742` | D | «…» же вложенность валидна при пропуске поля end: само снижение отступа завершает промежуточные блоки и в DATA, «…» | docs/spec/LMX_grammar.en.md:731 | — |
| `docs/spec/LMX_grammar.ru.md:811` | D | «…» разбирается как самостоятельный документ. В `{end: blue}` парсер сохраняет отдельную структуру с головой `end` «…» | docs/spec/LMX_grammar.en.md:811 | — |
| `docs/spec/LMX_grammar.ru.md:842` | D~ | «…» закрывает последнюю активную явную метку, `{end: name}` — последнюю активную метку с таким значением закрытия «…» | docs/spec/LMX_grammar.en.md:842 | — |
| `docs/spec/LMX_grammar.ru.md:983` | A~ | «…» требуется ни завершающая пустая строка, ни трейлер, и один финальный LF не обязан рассматриваться как пустая «…» | docs/spec/LMX_grammar.en.md:983 | — |
| `docs/spec/LMX_semantics.en.md:1238` | D~+ | «…» that DATA's result contract. A written `end: Head` has only the optional completion meaning assigned by its «…» | docs/spec/LMX_semantics.ru.md:1153 | provenance/semantics-book.md (tools/build_semantics.py) |
| `docs/spec/LMX_semantics.en.md:1505` | B | In CODE, a return at the same body level as `if` and `else` is the next statement of the enclosing method. Both «…» | docs/spec/LMX_semantics.ru.md:1433 | provenance/semantics-book.md (tools/build_semantics.py) |
| `docs/spec/LMX_semantics.en.md:1513` | F | return: 0 | — | provenance/semantics-book.md (tools/build_semantics.py) |
| `docs/spec/LMX_semantics.en.md:1516` | AB~ | «…» context determines the role; return is not a trailer for a preceding Structure. | docs/spec/LMX_semantics.ru.md:1433 | provenance/semantics-book.md (tools/build_semantics.py) |
| `docs/spec/LMX_semantics.en.md:1518` | D+ | «…» semantic handler interprets an optional `end: head` against the complete head, source position and applicable «…» | docs/spec/LMX_semantics.ru.md:1435 | provenance/semantics-book.md (tools/build_semantics.py) |
| `docs/spec/LMX_semantics.en.md:1569` | F-low | --- | — | provenance/semantics-book.md (tools/build_semantics.py) |
| `docs/spec/LMX_semantics.en.md:1632` | C~,H | \| A11 \| Two reads of `item` after one step \| They do not call `next` again \| | docs/spec/LMX_semantics.ru.md (нет совпадения у якоря «declaration-observations») | provenance/semantics-book.md (tools/build_semantics.py) |
| `docs/spec/LMX_semantics.en.md:1719` | D~ | «…» executor's reading). Structural closing with `end: f` adds no implicit value return; the result is passed by «…» | docs/spec/LMX_semantics.ru.md:1636 | provenance/semantics-book.md (tools/build_semantics.py) |
| `docs/spec/LMX_semantics.en.md:2278` | F | return: value | — | provenance/semantics-book.md (tools/build_semantics.py) |
| `docs/spec/LMX_semantics.en.md:2288` | F-low | --- | — | provenance/semantics-book.md (tools/build_semantics.py) |
| `docs/spec/LMX_semantics.en.md:2290` | F-low | --- | — | provenance/semantics-book.md (tools/build_semantics.py) |
| `docs/spec/LMX_semantics.en.md:2294` | F-low | --- | — | provenance/semantics-book.md (tools/build_semantics.py) |
| `docs/spec/LMX_semantics.en.md:2598` | C~ | «…» `bigint`, `real`, `decimal`; these are not a mandatory closed language type list. GMP, MPFR and decNumber are «…» | docs/spec/LMX_semantics.ru.md:2507 | provenance/semantics-book.md (tools/build_semantics.py) |
| `docs/spec/LMX_semantics.en.md:2975` | D~ | «…» the latest still-active explicit mark; `{end: red}` closes the latest active entry with that close value, regar «…» | docs/spec/LMX_semantics.ru.md:2884 | provenance/semantics-book.md (tools/build_semantics.py) |
| `docs/spec/LMX_semantics.en.md:3795` | C,H | explicit tail cutters. Compilation stays explicit; a copied or rebuilt callable | docs/spec/LMX_semantics.ru.md (нет совпадения у якоря «pattern-boundary-predicates») | provenance/semantics-book.md (tools/build_semantics.py) |
| `docs/spec/LMX_semantics.en.md:4125` | C~,H | «…» levels 1 and above to level 0; it emits cutters only where the boundary otherwise requires them, never a redund «…» | docs/spec/LMX_semantics.ru.md (нет совпадения у якоря «receiver-acceptance») | provenance/semantics-book.md (tools/build_semantics.py) |
| `docs/spec/LMX_semantics.ru.md:1153` | D~+ | «…» договор результата этой DATA. Записанный `end: Head` имеет только необязательный смысл завершения, который зада «…» | docs/spec/LMX_semantics.en.md:1238 | provenance/semantics-book.md (tools/build_semantics.py) |
| `docs/spec/LMX_semantics.ru.md:1430` | F | return: 0 | — | provenance/semantics-book.md (tools/build_semantics.py) |
| `docs/spec/LMX_semantics.ru.md:1433` | AB~ | «…» записанным контекстом; return не является трейлером предшествующей Structure. | docs/spec/LMX_semantics.en.md:1505 | provenance/semantics-book.md (tools/build_semantics.py) |
| `docs/spec/LMX_semantics.ru.md:1435` | D+ | Семантический обработчик толкует необязательный `end: head` по полной голове, исходной позиции и применимому «…» | docs/spec/LMX_semantics.en.md:1518 | provenance/semantics-book.md (tools/build_semantics.py) |
| `docs/spec/LMX_semantics.ru.md:1486` | F-low | --- | — | provenance/semantics-book.md (tools/build_semantics.py) |
| `docs/spec/LMX_semantics.ru.md:1636` | D~ | «…» чтение исполнителя). Структурное закрытие `end: f` не добавляет неявный возврат значения; результат передаёт «…» | docs/spec/LMX_semantics.en.md:1719 | provenance/semantics-book.md (tools/build_semantics.py) |
| `docs/spec/LMX_semantics.ru.md:2187` | F | return: value | — | provenance/semantics-book.md (tools/build_semantics.py) |
| `docs/spec/LMX_semantics.ru.md:2197` | F-low | --- | — | provenance/semantics-book.md (tools/build_semantics.py) |
| `docs/spec/LMX_semantics.ru.md:2199` | F-low | --- | — | provenance/semantics-book.md (tools/build_semantics.py) |
| `docs/spec/LMX_semantics.ru.md:2203` | F-low | --- | — | provenance/semantics-book.md (tools/build_semantics.py) |
| `docs/spec/LMX_semantics.ru.md:2507` | C~+ | «…» вещественные, `bigint`, `real`, `decimal`; это не обязательный закрытый список типов языка. GMP, MPFR и decNumb «…» | docs/spec/LMX_semantics.en.md:2598 | provenance/semantics-book.md (tools/build_semantics.py) |
| `docs/spec/LMX_semantics.ru.md:2884` | D~ | «…» закрывает последнюю ещё активную явную метку; `{end: red}` — последнюю активную запись с таким значением закрыт «…» | docs/spec/LMX_semantics.en.md:2975 | provenance/semantics-book.md (tools/build_semantics.py) |
| `docs/spec/LMX_semantics_guide.en.md:66` | B,H | «…» headed form in CODE calls its target, so a return following that call at the same body level acts in the enclos «…» | docs/spec/LMX_semantics_guide.ru.md (нет совпадения у якоря «source-level-completion») | — |
| `docs/spec/LMX_semantics_guide.en.md:91` | A~ | trailer. These are recognition/round-trip expectations, not a claim that a parser rewrite or runtime test has | docs/spec/LMX_semantics_guide.ru.md:96 | — |
| `docs/spec/LMX_semantics_guide.en.md:465` | F-low | end: const | — | — |
| `docs/spec/LMX_semantics_guide.ru.md:96` | A~ | блок без дополнительного trailer. Это ожидания распознавания и round-trip, а не утверждение о том, что переписыв «…» | docs/spec/LMX_semantics_guide.en.md:91 | — |
| `docs/spec/LMX_semantics_guide.ru.md:473` | F-low | end: const | — | — |
| `docs/spec/MONADIC_OPERATIONS.md:230` | F | return: none() | — | — |
| `docs/spec/OPERATION_FORMS.md:374` | D~ | \| `end:`, fences, разделители \| Существующая структурная обработка; их участие в аудите не создаёт произвольных «…» | — | — |
| `docs/spec/REVIEW_NOTES.md:294` | F-low | --- | — | — |
| `docs/spec/examples/catch_shared_handlers.lmx:37` | F | return: 0 | — | — |
| `docs/spec/examples/data_frames/004_recursive_own_data.lm3:15` | F | return: savedN + tail | — | — |
| `docs/spec/examples/data_frames/README.md:109` | F-low | end: write | — | — |
| `docs/spec/examples/data_frames/README.md:110` | F-low | end: Deep | — | — |
| `docs/spec/examples/data_frames/README.md:141` | F-low | end: step | — | — |
| `docs/spec/examples/data_frames/README.md:142` | F-low | end: LevelThree | — | — |
| `docs/spec/examples/data_frames/README.md:146` | F-low | end: step | — | — |
| `docs/spec/examples/data_frames/README.md:147` | F-low | end: LevelTwo | — | — |
| `docs/spec/examples/data_frames/README.md:151` | F-low | end: step | — | — |
| `docs/spec/examples/data_frames/README.md:152` | F-low | end: LevelOne | — | — |
| `docs/spec/examples/data_frames/README.md:173` | F-low | end: add | — | — |
| `docs/spec/examples/data_frames/README.md:174` | F-low | end: Deep | — | — |
| `docs/spec/examples/data_frames/README.md:177` | F-low | end: run | — | — |
| `docs/spec/examples/data_frames/README.md:178` | F-low | end: Left | — | — |
| `docs/spec/examples/data_frames/README.md:183` | F-low | end: add | — | — |
| `docs/spec/examples/data_frames/README.md:184` | F-low | end: Deep | — | — |
| `docs/spec/examples/data_frames/README.md:187` | F-low | end: run | — | — |
| `docs/spec/examples/data_frames/README.md:188` | F-low | end: Right | — | — |
| `docs/spec/examples/data_frames/README.md:217` | F | return: savedN + tail | — | — |
| `docs/spec/examples/data_frames/README.md:218` | F-low | end: step | — | — |
| `docs/spec/examples/data_frames/README.md:219` | F-low | end: Sum | — | — |
| `docs/spec/examples/data_frames/README.md:238` | F-low | end: add | — | — |
| `docs/spec/examples/data_frames/README.md:239` | F-low | end: Child | — | — |
| `docs/spec/examples/data_frames/README.md:278` | F-low | end: read | — | — |
| `docs/spec/examples/data_frames/README.md:279` | F-low | end: Deep | — | — |
| `docs/spec/examples/data_frames/README.md:280` | F-low | end: Middle | — | — |
| `docs/spec/examples/data_frames/doc_examples/src/data_frames__004_recursive_own_data.lm3:15` | F | return: savedN + tail | — | — |
| `docs/spec/examples/dynamic_binding/008_frame_value_binding.lm3:32` | F | return: 1 | — | — |
| `docs/spec/examples/dynamic_binding/README.md:272` | F | return: 1 | — | — |
| `docs/spec/examples/dynamic_binding/doc_examples/src/dynamic_binding__008_frame_value_binding.lm3:32` | F | return: 1 | — | — |
| `docs/spec/implementation-notes.en.md:476` | AB~ | fence of 3–80 dashes remains a boundary. `return` is never a trailer: DATA describes a result and | docs/spec/implementation-notes.ru.md:443 | — |
| `docs/spec/implementation-notes.en.md:1931` | D,H | closed by `end:` is read with an extra form `end: Name` -- this is the second part of sub-step 5б; P0 expands «…» | docs/spec/implementation-notes.ru.md (нет совпадения у якоря «—») | — |
| `docs/spec/implementation-notes.ru.md:443` | AB~ | остаётся явной границей. `return` никогда не служит trailer: DATA описывает результат, а CODE | docs/spec/implementation-notes.en.md:476 | — |
| `docs/spec/implementation-notes.ru.md:1772` | D,H | «…» часть `data` в скобках с блоком, закрытым `end:`, читается с лишней | docs/spec/implementation-notes.en.md (нет совпадения у якоря «—») | — |
| `docs/spec/patterns/01_iterator_comparison.en.md:52` | F-low | --- | — | — |
| `docs/spec/patterns/01_iterator_comparison.md:52` | F-low | --- | — | — |
| `docs/spec/patterns/01_ui_and_navigation/035_front_controller_comparision.en.md:25` | F | return: 404 | — | — |
| `docs/spec/patterns/01_ui_and_navigation/035_front_controller_comparision.md:25` | F | return: 404 | — | — |
| `docs/spec/patterns/01_ui_and_navigation/036_page_controller_comparision.en.md:22` | F | return: quantity * 10 | — | — |
| `docs/spec/patterns/01_ui_and_navigation/036_page_controller_comparision.md:22` | F | return: quantity * 10 | — | — |
| `docs/spec/patterns/01_ui_and_navigation/037_application_controller_comparision.en.md:23` | F | return: node\screen | — | — |
| `docs/spec/patterns/01_ui_and_navigation/037_application_controller_comparision.md:23` | F | return: node\screen | — | — |
| `docs/spec/patterns/01_ui_and_navigation/examples/lmx/035_front_controller.lm3:10` | F | return: 404 | — | — |
| `docs/spec/patterns/01_ui_and_navigation/examples/lmx/036_page_controller.lm3:7` | F | return: quantity * 10 | — | — |
| `docs/spec/patterns/01_ui_and_navigation/examples/lmx/037_application_controller.lm3:8` | F | return: node\screen | — | — |
| `docs/spec/patterns/02_architecture_and_boundaries/007_clean_architecture_comparision.en.md:29` | F | return: 422 | — | — |
| `docs/spec/patterns/02_architecture_and_boundaries/007_clean_architecture_comparision.md:29` | F | return: 422 | — | — |
| `docs/spec/patterns/02_architecture_and_boundaries/013_pipe_and_filter_comparision.en.md:26` | F | return: value | — | — |
| `docs/spec/patterns/02_architecture_and_boundaries/013_pipe_and_filter_comparision.md:26` | F | return: value | — | — |
| `docs/spec/patterns/02_architecture_and_boundaries/014_blackboard_comparision.en.md:28` | F | return: 0 | — | — |
| `docs/spec/patterns/02_architecture_and_boundaries/014_blackboard_comparision.en.md:33` | F | return: 0 | — | — |
| `docs/spec/patterns/02_architecture_and_boundaries/014_blackboard_comparision.en.md:40` | F | return: board\result | — | — |
| `docs/spec/patterns/02_architecture_and_boundaries/014_blackboard_comparision.md:28` | F | return: 0 | — | — |
| `docs/spec/patterns/02_architecture_and_boundaries/014_blackboard_comparision.md:33` | F | return: 0 | — | — |
| `docs/spec/patterns/02_architecture_and_boundaries/014_blackboard_comparision.md:40` | F | return: board\result | — | — |
| `docs/spec/patterns/02_architecture_and_boundaries/047_strangler_fig_comparision.en.md:31` | F | return: Backends\legacy(route) | — | — |
| `docs/spec/patterns/02_architecture_and_boundaries/047_strangler_fig_comparision.md:31` | F | return: Backends\legacy(route) | — | — |
| `docs/spec/patterns/02_architecture_and_boundaries/093_pipe_implementation_comparision.en.md:37` | F | return: current | — | — |
| `docs/spec/patterns/02_architecture_and_boundaries/093_pipe_implementation_comparision.md:37` | F | return: current | — | — |
| `docs/spec/patterns/02_architecture_and_boundaries/examples/lmx/007_clean_architecture.lm3:14` | F | return: 422 | — | — |
| `docs/spec/patterns/02_architecture_and_boundaries/examples/lmx/013_pipe_and_filter.lm3:7` | F | return: value | — | — |
| `docs/spec/patterns/02_architecture_and_boundaries/examples/lmx/014_blackboard.lm3:13` | F | return: 0 | — | — |
| `docs/spec/patterns/02_architecture_and_boundaries/examples/lmx/014_blackboard.lm3:18` | F | return: 0 | — | — |
| `docs/spec/patterns/02_architecture_and_boundaries/examples/lmx/014_blackboard.lm3:25` | F | return: board\result | — | — |
| `docs/spec/patterns/02_architecture_and_boundaries/examples/lmx/047_strangler_fig.lm3:16` | F | return: Backends\legacy(route) | — | — |
| `docs/spec/patterns/02_architecture_and_boundaries/examples/lmx/093_pipe_implementation.lm3:18` | F | return: current | — | — |
| `docs/spec/patterns/03_domain_and_persistence/016_repository_comparision.en.md:30` | F-low | --- | — | — |
| `docs/spec/patterns/03_domain_and_persistence/016_repository_comparision.md:30` | F-low | --- | — | — |
| `docs/spec/patterns/03_domain_and_persistence/017_unit_of_work_comparision.en.md:30` | F-low | --- | — | — |
| `docs/spec/patterns/03_domain_and_persistence/017_unit_of_work_comparision.md:30` | F-low | --- | — | — |
| `docs/spec/patterns/03_domain_and_persistence/026_table_module_comparision.en.md:26` | F | return: result | — | — |
| `docs/spec/patterns/03_domain_and_persistence/026_table_module_comparision.md:26` | F | return: result | — | — |
| `docs/spec/patterns/03_domain_and_persistence/028_identity_map_comparision.en.md:24` | F | return: cache\get(id) | — | — |
| `docs/spec/patterns/03_domain_and_persistence/028_identity_map_comparision.md:24` | F | return: cache\get(id) | — | — |
| `docs/spec/patterns/03_domain_and_persistence/029_lazy_load_comparision.en.md:26` | F | return: node\value | — | — |
| `docs/spec/patterns/03_domain_and_persistence/029_lazy_load_comparision.md:26` | F | return: node\value | — | — |
| `docs/spec/patterns/03_domain_and_persistence/030_query_object_comparision.en.md:25` | F | return: db\query("SELECT id,cents FROM account WHERE cents BETWEEN ? AND ?"; minimum; maximum) | — | — |
| `docs/spec/patterns/03_domain_and_persistence/030_query_object_comparision.md:25` | F | return: db\query("SELECT id,cents FROM account WHERE cents BETWEEN ? AND ?"; minimum; maximum) | — | — |
| `docs/spec/patterns/03_domain_and_persistence/094_find_by_id_implementation_comparision.en.md:39` | F | return: FxNone\none() | — | — |
| `docs/spec/patterns/03_domain_and_persistence/094_find_by_id_implementation_comparision.md:39` | F | return: FxNone\none() | — | — |
| `docs/spec/patterns/03_domain_and_persistence/095_specification_combinator_implementation_comparision.en.md:42` | F | return: (1 FxRecordOperands\record) | — | — |
| `docs/spec/patterns/03_domain_and_persistence/095_specification_combinator_implementation_comparision.md:42` | F | return: (1 FxRecordOperands\record) | — | — |
| `docs/spec/patterns/03_domain_and_persistence/examples/lmx/026_table_module.lm3:11` | F | return: result | — | — |
| `docs/spec/patterns/03_domain_and_persistence/examples/lmx/028_identity_map.lm3:9` | F | return: cache\get(id) | — | — |
| `docs/spec/patterns/03_domain_and_persistence/examples/lmx/029_lazy_load.lm3:11` | F | return: node\value | — | — |
| `docs/spec/patterns/03_domain_and_persistence/examples/lmx/030_query_object.lm3:10` | F | return: db\query("SELECT id,cents FROM account WHERE cents BETWEEN ? AND ?"; minimum; maximum) | — | — |
| `docs/spec/patterns/03_domain_and_persistence/examples/lmx/094_find_by_id_implementation.lm3:20` | F | return: FxNone\none() | — | — |
| `docs/spec/patterns/03_domain_and_persistence/examples/lmx/095_specification_combinator_implementation.lm3:23` | F | return: (1 FxRecordOperands\record) | — | — |
| `docs/spec/patterns/03_domain_and_persistence/extended_comparisons/094_find_by_id_implementation_generalized_comparision.md:35` | F | return: FxNone\none() | — | — |
| `docs/spec/patterns/03_domain_and_persistence/extended_comparisons/095_specification_combinator_implementation_generalized_comparision.md:38` | F | return: (1 FxRecordOperands\record) | — | — |
| `docs/spec/patterns/03_domain_and_persistence/extended_comparisons/096_money_value_equality_implementation_generalized_comparision.md:27` | F | return: FxSequenceDifference\find( | — | — |
| `docs/spec/patterns/03_domain_and_persistence/extended_comparisons/source/lmx/094_find_by_id_implementation_generalized.lm3:20` | F | return: FxNone\none() | — | — |
| `docs/spec/patterns/03_domain_and_persistence/extended_comparisons/source/lmx/095_specification_combinator_implementation_generalized.lm3:23` | F | return: (1 FxRecordOperands\record) | — | — |
| `docs/spec/patterns/03_domain_and_persistence/extended_comparisons/source/lmx/096_money_value_equality_implementation_generalized.lm3:12` | F | return: FxSequenceDifference\find( | — | — |
| `docs/spec/patterns/04_events_and_consistency/012_event_sourcing_comparision.en.md:28` | F | return: result | — | — |
| `docs/spec/patterns/04_events_and_consistency/012_event_sourcing_comparision.en.md:33` | F | return: balance() | — | — |
| `docs/spec/patterns/04_events_and_consistency/012_event_sourcing_comparision.md:28` | F | return: result | — | — |
| `docs/spec/patterns/04_events_and_consistency/012_event_sourcing_comparision.md:33` | F | return: balance() | — | — |
| `docs/spec/patterns/04_events_and_consistency/041_saga_comparision.en.md:30` | F-low | --- | — | — |
| `docs/spec/patterns/04_events_and_consistency/041_saga_comparision.en.md:36` | F-low | --- | — | — |
| `docs/spec/patterns/04_events_and_consistency/041_saga_comparision.md:30` | F-low | --- | — | — |
| `docs/spec/patterns/04_events_and_consistency/041_saga_comparision.md:36` | F-low | --- | — | — |
| `docs/spec/patterns/04_events_and_consistency/086_idempotent_consumer_inbox_comparision.en.md:25` | F-low | --- | — | — |
| `docs/spec/patterns/04_events_and_consistency/086_idempotent_consumer_inbox_comparision.md:25` | F-low | --- | — | — |
| `docs/spec/patterns/04_events_and_consistency/examples/lmx/012_event_sourcing.lm3:13` | F | return: result | — | — |
| `docs/spec/patterns/04_events_and_consistency/examples/lmx/012_event_sourcing.lm3:18` | F | return: balance() | — | — |
| `docs/spec/patterns/05_cloud_and_resilience/038_circuit_breaker_comparision.en.md:33` | F | return: 0 | — | — |
| `docs/spec/patterns/05_cloud_and_resilience/038_circuit_breaker_comparision.md:33` | F | return: 0 | — | — |
| `docs/spec/patterns/05_cloud_and_resilience/039_retry_comparision.en.md:29` | F-low | --- | — | — |
| `docs/spec/patterns/05_cloud_and_resilience/039_retry_comparision.md:29` | F-low | --- | — | — |
| `docs/spec/patterns/05_cloud_and_resilience/042_api_gateway_comparision.en.md:25` | F | return: 404 | — | — |
| `docs/spec/patterns/05_cloud_and_resilience/042_api_gateway_comparision.md:25` | F | return: 404 | — | — |
| `docs/spec/patterns/05_cloud_and_resilience/049_cache_aside_comparision.en.md:26` | F | return: node\cached | — | — |
| `docs/spec/patterns/05_cloud_and_resilience/049_cache_aside_comparision.md:26` | F | return: node\cached | — | — |
| `docs/spec/patterns/05_cloud_and_resilience/054_competing_consumers_comparision.en.md:22` | F | return: queue\pop() | — | — |
| `docs/spec/patterns/05_cloud_and_resilience/054_competing_consumers_comparision.en.md:35` | F-low | --- | — | — |
| `docs/spec/patterns/05_cloud_and_resilience/054_competing_consumers_comparision.md:22` | F | return: queue\pop() | — | — |
| `docs/spec/patterns/05_cloud_and_resilience/054_competing_consumers_comparision.md:35` | F-low | --- | — | — |
| `docs/spec/patterns/05_cloud_and_resilience/056_health_endpoint_monitoring_comparision.en.md:24` | F | return: 503 | — | — |
| `docs/spec/patterns/05_cloud_and_resilience/056_health_endpoint_monitoring_comparision.md:24` | F | return: 503 | — | — |
| `docs/spec/patterns/05_cloud_and_resilience/087_backpressure_comparision.en.md:31` | F-low | --- | — | — |
| `docs/spec/patterns/05_cloud_and_resilience/087_backpressure_comparision.md:31` | F-low | --- | — | — |
| `docs/spec/patterns/05_cloud_and_resilience/examples/lmx/038_circuit_breaker.lm3:18` | F | return: 0 | — | — |
| `docs/spec/patterns/05_cloud_and_resilience/examples/lmx/042_api_gateway.lm3:10` | F | return: 404 | — | — |
| `docs/spec/patterns/05_cloud_and_resilience/examples/lmx/049_cache_aside.lm3:11` | F | return: node\cached | — | — |
| `docs/spec/patterns/05_cloud_and_resilience/examples/lmx/054_competing_consumers.lm3:7` | F | return: queue\pop() | — | — |
| `docs/spec/patterns/05_cloud_and_resilience/examples/lmx/056_health_endpoint_monitoring.lm3:9` | F | return: 503 | — | — |
| `docs/spec/patterns/05_cloud_and_resilience/extended_comparisons/039_retry_async_comparision.md:18` | F | return: \outcome\value = 503 | — | — |
| `docs/spec/patterns/05_cloud_and_resilience/extended_comparisons/045_ambassador_async_comparision.md:24` | F | return: \outcome\value = 503 | — | — |
| `docs/spec/patterns/05_cloud_and_resilience/extended_comparisons/097_retry_library_implementation_generalized_comparision.md:60` | F-low | --- | — | — |
| `docs/spec/patterns/05_cloud_and_resilience/extended_comparisons/097_retry_library_implementation_generalized_comparision.md:70` | F-low | --- | — | — |
| `docs/spec/patterns/05_cloud_and_resilience/extended_comparisons/097_retry_library_implementation_generalized_comparision.md:84` | F-low | --- | — | — |
| `docs/spec/patterns/05_cloud_and_resilience/extended_comparisons/097_retry_library_implementation_generalized_comparision.md:95` | F-low | --- | — | — |
| `docs/spec/patterns/05_cloud_and_resilience/extended_comparisons/097_retry_library_implementation_generalized_comparision.md:105` | F-low | --- | — | — |
| `docs/spec/patterns/05_cloud_and_resilience/extended_comparisons/097_retry_library_implementation_generalized_comparision.md:126` | F-low | --- | — | — |
| `docs/spec/patterns/05_cloud_and_resilience/extended_comparisons/097_retry_library_implementation_generalized_comparision.md:160` | F-low | --- | — | — |
| `docs/spec/patterns/05_cloud_and_resilience/extended_comparisons/097_retry_library_implementation_generalized_comparision.md:165` | F-low | --- | — | — |
| `docs/spec/patterns/05_cloud_and_resilience/extended_comparisons/097_retry_library_implementation_generalized_comparision.md:180` | F-low | --- | — | — |
| `docs/spec/patterns/05_cloud_and_resilience/extended_comparisons/source/lmx/039_retry_async.lm3:7` | F | return: \outcome\value = 503 | — | — |
| `docs/spec/patterns/05_cloud_and_resilience/extended_comparisons/source/lmx/045_ambassador_async.lm3:13` | F | return: \outcome\value = 503 | — | — |
| `docs/spec/patterns/07_state_coordination/066_double_checked_locking_comparision.en.md:25` | F | return: node\value | — | — |
| `docs/spec/patterns/07_state_coordination/066_double_checked_locking_comparision.md:25` | F | return: node\value | — | — |
| `docs/spec/patterns/07_state_coordination/examples/lmx/066_double_checked_locking.lm3:10` | F | return: node\value | — | — |
| `docs/spec/patterns/08_objects_and_composition/073_service_locator_comparision.en.md:29` | F | return: Services\fallback | — | — |
| `docs/spec/patterns/08_objects_and_composition/073_service_locator_comparision.md:29` | F | return: Services\fallback | — | — |
| `docs/spec/patterns/08_objects_and_composition/076_simple_factory_comparision.en.md:28` | F | return: (merge(@Large; ())) | — | — |
| `docs/spec/patterns/08_objects_and_composition/076_simple_factory_comparision.md:28` | F | return: (merge(@Large; ())) | — | — |
| `docs/spec/patterns/08_objects_and_composition/077_multiton_comparision.en.md:28` | F | return: Second | — | — |
| `docs/spec/patterns/08_objects_and_composition/077_multiton_comparision.md:28` | F | return: Second | — | — |
| `docs/spec/patterns/08_objects_and_composition/examples/lmx/073_service_locator.lm3:14` | F | return: Services\fallback | — | — |
| `docs/spec/patterns/08_objects_and_composition/examples/lmx/076_simple_factory.lm3:13` | F | return: (merge(@Large; ())) | — | — |
| `docs/spec/patterns/08_objects_and_composition/examples/lmx/077_multiton.lm3:13` | F | return: Second | — | — |
| `docs/spec/patterns/09_functional_computation/082_monad_comparision.en.md:27` | F | return: none() | — | — |
| `docs/spec/patterns/09_functional_computation/082_monad_comparision.en.md:33` | F | return: half(\result\value) | — | — |
| `docs/spec/patterns/09_functional_computation/082_monad_comparision.en.md:48` | F | return: none() | — | — |
| `docs/spec/patterns/09_functional_computation/082_monad_comparision.md:27` | F | return: none() | — | — |
| `docs/spec/patterns/09_functional_computation/082_monad_comparision.md:33` | F | return: half(\result\value) | — | — |
| `docs/spec/patterns/09_functional_computation/082_monad_comparision.md:48` | F | return: none() | — | — |
| `docs/spec/patterns/09_functional_computation/083_trampoline_comparision.en.md:29` | F | return: value | — | — |
| `docs/spec/patterns/09_functional_computation/083_trampoline_comparision.en.md:49` | F | return: more(thunk := partial(next; (n - 1))) | — | — |
| `docs/spec/patterns/09_functional_computation/083_trampoline_comparision.en.md:50` | F-low | --- | — | — |
| `docs/spec/patterns/09_functional_computation/083_trampoline_comparision.md:29` | F | return: value | — | — |
| `docs/spec/patterns/09_functional_computation/083_trampoline_comparision.md:49` | F | return: more(thunk := partial(next; (n - 1))) | — | — |
| `docs/spec/patterns/09_functional_computation/083_trampoline_comparision.md:50` | F-low | --- | — | — |
| `docs/spec/patterns/09_functional_computation/084_execute_around_comparision.en.md:30` | F | return: action(resource := resource) | — | — |
| `docs/spec/patterns/09_functional_computation/084_execute_around_comparision.en.md:48` | F-low | end: code | — | — |
| `docs/spec/patterns/09_functional_computation/084_execute_around_comparision.en.md:66` | F-low | end: close | — | — |
| `docs/spec/patterns/09_functional_computation/084_execute_around_comparision.en.md:101` | F-low | end: code | — | — |
| `docs/spec/patterns/09_functional_computation/084_execute_around_comparision.en.md:119` | F-low | end: close | — | — |
| `docs/spec/patterns/09_functional_computation/084_execute_around_comparision.md:30` | F | return: action(resource := resource) | — | — |
| `docs/spec/patterns/09_functional_computation/084_execute_around_comparision.md:48` | F-low | end: code | — | — |
| `docs/spec/patterns/09_functional_computation/084_execute_around_comparision.md:66` | F-low | end: close | — | — |
| `docs/spec/patterns/09_functional_computation/084_execute_around_comparision.md:101` | F-low | end: code | — | — |
| `docs/spec/patterns/09_functional_computation/084_execute_around_comparision.md:119` | F-low | end: close | — | — |
| `docs/spec/patterns/09_functional_computation/092_trampoline_container_and_runner_implementation_comparision.en.md:51` | F | return: current\value | — | — |
| `docs/spec/patterns/09_functional_computation/092_trampoline_container_and_runner_implementation_comparision.md:51` | F | return: current\value | — | — |
| `docs/spec/patterns/09_functional_computation/098_execute_around_implementation_comparision.en.md:33` | F | return: FxApply\apply(useResource; FxAppend\append(resourceArgs; callArguments)) | — | — |
| `docs/spec/patterns/09_functional_computation/098_execute_around_implementation_comparision.md:33` | F | return: FxApply\apply(useResource; FxAppend\append(resourceArgs; callArguments)) | — | — |
| `docs/spec/patterns/09_functional_computation/examples/lmx/082_monad.lm3:8` | F | return: none() | — | — |
| `docs/spec/patterns/09_functional_computation/examples/lmx/083_trampoline.lm3:13` | F | return: more(thunk := partial(next; (n - 1))) | — | — |
| `docs/spec/patterns/09_functional_computation/examples/lmx/092_trampoline_container_and_runner_implementation.lm3:36` | F | return: current\value | — | — |
| `docs/spec/patterns/09_functional_computation/examples/lmx/098_execute_around_implementation.lm3:18` | F | return: FxApply\apply(useResource; FxAppend\append(resourceArgs; callArguments)) | — | — |
| `docs/spec/patterns/09_functional_computation/examples/lmx/procedural/082_monad.lm3:8` | F | return: none() | — | — |
| `docs/spec/patterns/09_functional_computation/examples/lmx/procedural/082_monad.lm3:14` | F | return: half(\result\value) | — | — |
| `docs/spec/patterns/09_functional_computation/examples/lmx/procedural/083_trampoline.lm3:10` | F | return: value | — | — |
| `docs/spec/patterns/09_functional_computation/examples/lmx/procedural/084_execute_around.lm3:11` | F | return: action(resource := resource) | — | — |
| `docs/spec/patterns/09_visitor_comparison.en.md:58` | F-low | --- | — | — |
| `docs/spec/patterns/09_visitor_comparison.en.md:83` | F-low | --- | — | — |
| `docs/spec/patterns/09_visitor_comparison.md:58` | F-low | --- | — | — |
| `docs/spec/patterns/09_visitor_comparison.md:83` | F-low | --- | — | — |
| `docs/spec/patterns/10_algorithms/100_lower_bound_comparision.en.md:73` | F | return: search(sourceItems; searchKey; comparator; begin; middle) | — | — |
| `docs/spec/patterns/10_algorithms/100_lower_bound_comparision.en.md:87` | F | return: LowerBoundStep\search(sourceItems; needle; less; 0; count) | — | — |
| `docs/spec/patterns/10_algorithms/100_lower_bound_comparision.md:64` | F-low | --- | — | — |
| `docs/spec/patterns/10_algorithms/100_lower_bound_comparision.md:94` | F | return: search(sourceItems; searchKey; comparator; begin; middle) | — | — |
| `docs/spec/patterns/10_algorithms/100_lower_bound_comparision.md:108` | F | return: LowerBoundStep\search(sourceItems; needle; less; 0; count) | — | — |
| `docs/spec/patterns/10_algorithms/101_breadth_first_search_comparision.en.md:79` | F | return: tail | — | — |
| `docs/spec/patterns/10_algorithms/101_breadth_first_search_comparision.en.md:101` | F-low | --- | — | — |
| `docs/spec/patterns/10_algorithms/101_breadth_first_search_comparision.md:79` | F | return: tail | — | — |
| `docs/spec/patterns/10_algorithms/101_breadth_first_search_comparision.md:101` | F-low | --- | — | — |
| `docs/spec/patterns/10_algorithms/102_topological_sort_comparision.en.md:63` | F | return: some(state\queue) | — | — |
| `docs/spec/patterns/10_algorithms/102_topological_sort_comparision.en.md:84` | F | return: vertex | — | — |
| `docs/spec/patterns/10_algorithms/102_topological_sort_comparision.en.md:97` | F | return: tail | — | — |
| `docs/spec/patterns/10_algorithms/102_topological_sort_comparision.en.md:129` | F-low | --- | — | — |
| `docs/spec/patterns/10_algorithms/102_topological_sort_comparision.md:63` | F | return: some(state\queue) | — | — |
| `docs/spec/patterns/10_algorithms/102_topological_sort_comparision.md:84` | F | return: vertex | — | — |
| `docs/spec/patterns/10_algorithms/102_topological_sort_comparision.md:97` | F | return: tail | — | — |
| `docs/spec/patterns/10_algorithms/102_topological_sort_comparision.md:129` | F-low | --- | — | — |
| `docs/spec/patterns/10_algorithms/103_union_find_comparision.en.md:82` | F | return: vertex | — | — |
| `docs/spec/patterns/10_algorithms/103_union_find_comparision.en.md:134` | F | return: count | — | — |
| `docs/spec/patterns/10_algorithms/103_union_find_comparision.md:82` | F | return: vertex | — | — |
| `docs/spec/patterns/10_algorithms/103_union_find_comparision.md:134` | F | return: count | — | — |
| `docs/spec/patterns/10_algorithms/104_edit_distance_comparision.en.md:77` | F | return: best | — | — |
| `docs/spec/patterns/10_algorithms/104_edit_distance_comparision.en.md:109` | F | return: state\previous[m] | — | — |
| `docs/spec/patterns/10_algorithms/104_edit_distance_comparision.md:77` | F | return: best | — | — |
| `docs/spec/patterns/10_algorithms/104_edit_distance_comparision.md:109` | F | return: state\previous[m] | — | — |
| `docs/spec/patterns/10_algorithms/105_dijkstra_comparision.en.md:78` | F-low | --- | — | — |
| `docs/spec/patterns/10_algorithms/105_dijkstra_comparision.en.md:92` | F | return: 0 | — | — |
| `docs/spec/patterns/10_algorithms/105_dijkstra_comparision.en.md:121` | F | return: 0 | — | — |
| `docs/spec/patterns/10_algorithms/105_dijkstra_comparision.md:78` | F-low | --- | — | — |
| `docs/spec/patterns/10_algorithms/105_dijkstra_comparision.md:92` | F | return: 0 | — | — |
| `docs/spec/patterns/10_algorithms/105_dijkstra_comparision.md:121` | F | return: 0 | — | — |
| `docs/spec/patterns/10_algorithms/examples/lmx/100_lower_bound.lm3:22` | F | return: search(sourceItems; searchKey; comparator; begin; middle) | — | — |
| `docs/spec/patterns/10_algorithms/examples/lmx/100_lower_bound.lm3:36` | F | return: LowerBoundStep\search(sourceItems; needle; less; 0; count) | — | — |
| `docs/spec/patterns/10_algorithms/examples/lmx/common/101_breadth_first_search.lm3:39` | F | return: tail | — | — |
| `docs/spec/patterns/10_algorithms/examples/lmx/common/102_topological_sort.lm3:23` | F | return: some(state\queue) | — | — |
| `docs/spec/patterns/10_algorithms/examples/lmx/common/102_topological_sort.lm3:44` | F | return: vertex | — | — |
| `docs/spec/patterns/10_algorithms/examples/lmx/common/102_topological_sort.lm3:57` | F | return: tail | — | — |
| `docs/spec/patterns/10_algorithms/examples/lmx/common/103_union_find.lm3:42` | F | return: vertex | — | — |
| `docs/spec/patterns/10_algorithms/examples/lmx/common/104_edit_distance.lm3:39` | F | return: best | — | — |
| `docs/spec/patterns/10_algorithms/examples/lmx/common/105_dijkstra.lm3:52` | F | return: 0 | — | — |
| `docs/spec/patterns/10_algorithms/examples/lmx/procedural/103_union_find.lm3:19` | F | return: count | — | — |
| `docs/spec/patterns/10_algorithms/examples/lmx/procedural/104_edit_distance.lm3:25` | F | return: state\previous[m] | — | — |
| `docs/spec/patterns/10_algorithms/examples/lmx/procedural/105_dijkstra.lm3:22` | F | return: 0 | — | — |
| `docs/spec/patterns/11_chain_of_responsibility_comparison.en.md:49` | F | return: 0 | — | — |
| `docs/spec/patterns/11_chain_of_responsibility_comparison.en.md:53` | F | return: 0 | — | — |
| `docs/spec/patterns/11_chain_of_responsibility_comparison.en.md:58` | F | return: second(value) | — | — |
| `docs/spec/patterns/11_chain_of_responsibility_comparison.md:49` | F | return: 0 | — | — |
| `docs/spec/patterns/11_chain_of_responsibility_comparison.md:53` | F | return: 0 | — | — |
| `docs/spec/patterns/11_chain_of_responsibility_comparison.md:58` | F | return: second(value) | — | — |
| `docs/spec/patterns/11_state_and_simulation_patterns/106_double_buffer_comparision.en.md:21` | C~ | **Reference observation.** `[1,0,0,0,0]`, one step → `[0,1,0,0,1]`; three steps → `[0,1,1,1,1]`. For `[1]`, one «…» | — | — |
| `docs/spec/patterns/11_state_and_simulation_patterns/106_double_buffer_comparision.en.md:65` | F | return: (source[left] + source[right]) % 2 | — | — |
| `docs/spec/patterns/11_state_and_simulation_patterns/106_double_buffer_comparision.en.md:95` | F | return: state\current | — | — |
| `docs/spec/patterns/11_state_and_simulation_patterns/106_double_buffer_comparision.md:65` | F | return: (source[left] + source[right]) % 2 | — | — |
| `docs/spec/patterns/11_state_and_simulation_patterns/106_double_buffer_comparision.md:95` | F | return: state\current | — | — |
| `docs/spec/patterns/11_state_and_simulation_patterns/107_dirty_flag_comparision.en.md:69` | F | return: state\cached | — | — |
| `docs/spec/patterns/11_state_and_simulation_patterns/107_dirty_flag_comparision.en.md:90` | F | return: result | — | — |
| `docs/spec/patterns/11_state_and_simulation_patterns/107_dirty_flag_comparision.en.md:105` | F | return: \maximum(values) | — | — |
| `docs/spec/patterns/11_state_and_simulation_patterns/107_dirty_flag_comparision.md:69` | F | return: state\cached | — | — |
| `docs/spec/patterns/11_state_and_simulation_patterns/107_dirty_flag_comparision.md:90` | F | return: result | — | — |
| `docs/spec/patterns/11_state_and_simulation_patterns/107_dirty_flag_comparision.md:105` | F | return: \maximum(values) | — | — |
| `docs/spec/patterns/11_state_and_simulation_patterns/108_fixed_timestep_comparision.en.md:90` | F | return: output | — | — |
| `docs/spec/patterns/11_state_and_simulation_patterns/108_fixed_timestep_comparision.md:90` | F | return: output | — | — |
| `docs/spec/patterns/11_state_and_simulation_patterns/examples/lmx/107_dirty_flag.lm3:8` | F | return: \maximum(values) | — | — |
| `docs/spec/patterns/11_state_and_simulation_patterns/examples/lmx/procedural/106_double_buffer.lm3:16` | F | return: state\current | — | — |
| `docs/spec/patterns/11_state_and_simulation_patterns/examples/lmx/procedural/107_dirty_flag.lm3:14` | F | return: result | — | — |
| `docs/spec/patterns/11_state_and_simulation_patterns/examples/lmx/procedural/108_fixed_timestep.lm3:18` | F | return: output | — | — |
| `docs/spec/patterns/11_state_and_simulation_patterns/examples/lmx/shared/106_double_buffer.lm3:38` | F | return: (source[left] + source[right]) % 2 | — | — |
| `docs/spec/patterns/11_state_and_simulation_patterns/examples/lmx/shared/107_dirty_flag.lm3:42` | F | return: state\cached | — | — |
| `docs/spec/patterns/13_proxy_comparison.en.md:49` | F | return: real(value) | — | — |
| `docs/spec/patterns/13_proxy_comparison.md:49` | F | return: real(value) | — | — |
| `docs/spec/patterns/15_builder_comparison.en.md:56` | F-low | --- | — | — |
| `docs/spec/patterns/15_builder_comparison.md:56` | F-low | --- | — | — |
| `docs/spec/patterns/17_memento_comparison.en.md:56` | F-low | --- | — | — |
| `docs/spec/patterns/17_memento_comparison.md:56` | F-low | --- | — | — |
| `docs/spec/patterns/21_flyweight_comparison.en.md:52` | F | return: thick | — | — |
| `docs/spec/patterns/21_flyweight_comparison.md:52` | F | return: thick | — | — |
| `docs/spec/patterns/22_mediator_comparison.en.md:47` | F-low | --- | — | — |
| `docs/spec/patterns/22_mediator_comparison.en.md:53` | F-low | --- | — | — |
| `docs/spec/patterns/22_mediator_comparison.md:47` | F-low | --- | — | — |
| `docs/spec/patterns/22_mediator_comparison.md:53` | F-low | --- | — | — |
| `docs/spec/patterns/LMX_Design_Patterns.en.md:57` | F-low | --- | — | — |
| `docs/spec/patterns/LMX_Design_Patterns.en.md:352` | F-low | --- | — | — |
| `docs/spec/patterns/LMX_Design_Patterns.en.md:377` | F-low | --- | — | — |
| `docs/spec/patterns/LMX_Design_Patterns.ru.md:63` | F-low | --- | — | — |
| `docs/spec/patterns/LMX_Design_Patterns.ru.md:358` | F-low | --- | — | — |
| `docs/spec/patterns/LMX_Design_Patterns.ru.md:383` | F-low | --- | — | — |
| `docs/spec/patterns/LMX_Design_Patterns10-18.en.md:19` | AB~,H | «…» written DATA or CODE position and is never a trailer. EOF can close the final block. | docs/spec/patterns/LMX_Design_Patterns10-18.ru.md (нет совпадения у якоря «—») | — |
| `docs/spec/patterns/LMX_Design_Patterns10-18.en.md:92` | F | return: 0 | — | — |
| `docs/spec/patterns/LMX_Design_Patterns10-18.en.md:96` | F | return: 0 | — | — |
| `docs/spec/patterns/LMX_Design_Patterns10-18.en.md:101` | F | return: second(value) | — | — |
| `docs/spec/patterns/LMX_Design_Patterns10-18.en.md:193` | F | return: real(value) | — | — |
| `docs/spec/patterns/LMX_Design_Patterns10-18.en.md:261` | F-low | --- | — | — |
| `docs/spec/patterns/LMX_Design_Patterns10-18.en.md:350` | F-low | --- | — | — |
| `docs/spec/patterns/LMX_Design_Patterns10-18.ru.md:19` | AB~,H | «…» месте в DATA или CODE и никогда не служит trailer. Последний блок может закончиться на EOF. | docs/spec/patterns/LMX_Design_Patterns10-18.en.md (нет совпадения у якоря «—») | — |
| `docs/spec/patterns/LMX_Design_Patterns10-18.ru.md:92` | F | return: 0 | — | — |
| `docs/spec/patterns/LMX_Design_Patterns10-18.ru.md:96` | F | return: 0 | — | — |
| `docs/spec/patterns/LMX_Design_Patterns10-18.ru.md:101` | F | return: second(value) | — | — |
| `docs/spec/patterns/LMX_Design_Patterns10-18.ru.md:193` | F | return: real(value) | — | — |
| `docs/spec/patterns/LMX_Design_Patterns10-18.ru.md:261` | F-low | --- | — | — |
| `docs/spec/patterns/LMX_Design_Patterns10-18.ru.md:352` | F-low | --- | — | — |
| `docs/spec/patterns/LMX_Design_Patterns19-23.en.md:19` | AB~,H | «…» written DATA or CODE position and is never a trailer. EOF can close the final block. | docs/spec/patterns/LMX_Design_Patterns19-23.ru.md (нет совпадения у якоря «—») | — |
| `docs/spec/patterns/LMX_Design_Patterns19-23.en.md:179` | F | return: thick | — | — |
| `docs/spec/patterns/LMX_Design_Patterns19-23.en.md:196` | AB~,H | «…» CODE and returns its result; it is not a trailer and needs no closing marker. `render(first 3)` supplies two «…» | docs/spec/patterns/LMX_Design_Patterns19-23.ru.md (нет совпадения у якоря «—») | — |
| `docs/spec/patterns/LMX_Design_Patterns19-23.en.md:218` | F | return: thick | — | — |
| `docs/spec/patterns/LMX_Design_Patterns19-23.en.md:242` | F-low | --- | — | — |
| `docs/spec/patterns/LMX_Design_Patterns19-23.en.md:248` | F-low | --- | — | — |
| `docs/spec/patterns/LMX_Design_Patterns19-23.ru.md:19` | AB~,H | «…» месте в DATA или CODE и никогда не служит trailer. Последний блок может закончиться на EOF. | docs/spec/patterns/LMX_Design_Patterns19-23.en.md (нет совпадения у якоря «—») | — |
| `docs/spec/patterns/LMX_Design_Patterns19-23.ru.md:179` | F | return: thick | — | — |
| `docs/spec/patterns/LMX_Design_Patterns19-23.ru.md:196` | ABC~,H | «…» `demo` и возвращает его результат; это не trailer, и маркер закрытия не требуется. `render(first 3)` передаёт «…» | docs/spec/patterns/LMX_Design_Patterns19-23.en.md (нет совпадения у якоря «—») | — |
| `docs/spec/patterns/LMX_Design_Patterns19-23.ru.md:218` | F | return: thick | — | — |
| `docs/spec/patterns/LMX_Design_Patterns19-23.ru.md:242` | F-low | --- | — | — |
| `docs/spec/patterns/LMX_Design_Patterns19-23.ru.md:248` | F-low | --- | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/ADAPTER_IMPLEMENTATION.md:185` | C~ | «…» Builder validation must permit this ordinary two-step graph wiring, while entry validates the completed bound «…» | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/GENERIC_IMPLEMENTATION.md:9` | B~ | Prefix type constructors return canonical TypeRef references to complete normalized type descriptions. Normaliza «…» | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/INTEGRATION_COVERAGE.md:50` | C | balanced literals/brackets, indentation/cutters, qualified root coverage, | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/KERNEL_REQUIREMENTS.md:411` | B | \| `frame(context depth inputs)` \| Return checked `singleResult,count,inputs,read,layout,write,allocate` with «…» | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx:336` | F | return: \output | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx:384` | F | return: out | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx:478` | F | return: FxSourcePolicy\make(operation; FxIndices\make(k; n - k); FxIndices\make(0; k); captured; (copy(()))) | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx:549` | F | return: out | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx:575` | F | return: outcome\value | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx:591` | F | return: FxKernel\enter(prepared; callFailures) | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx:603` | F | return: outcome\value | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx:629` | F | return: out | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx:671` | F | return: out | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx:781` | F | return: FxFormat\format(number) | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx:824` | F | return: out | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx:839` | F | return: FxSeqSlice\slice(source := values; begin := start; end := start + count) | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx:870` | F | return: FxKernel\callable(contract; shape\names; bodyGraph; state; failures; selectedPolicy) | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx:938` | F | return: captured | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx:1130` | F | return: FxSignatures\make(inputs := inputTypes; result := resultType) | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx:1174` | F | return: FxToTokens\`->`(tokens := tokens) | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx:1269` | F | return: FxCapturePrefix\capture(info\inputTypes; args) | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx:1280` | F | return: outcome\value | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx:1390` | F | return: \first = \second | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx:1408` | F | return: operation | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx:1599` | F | return: current\value | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx:1633` | F | return: current | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx:1730` | F | return: base + extra | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx:1742` | F | return: end - begin | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx:1793` | F | return: out | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx:1805` | F | return: \value | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx:1862` | F | return: heldTarget | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx:1910` | F | return: values | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx:1927` | F | return: FxArrayBuild\build(context; @FxArrayElementCell\at) | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx:1946` | F | return: FxApply\apply(heldContext\base; heldInputs) | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx:1975` | F | return: FxArrayBuild\build(frame; @FxArrayDepthCell\at) | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx:2016` | F | return: FxApply\apply(heldContext\finish; FxOne\make(state\value)) | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx:2025` | F | return: FxArrayBuild\build(context; @FxArrayIndexedCell\at) | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx:2110` | F | return: out | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx:2137` | F | return: heldContext\target | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx:2154` | F | return: FxArrayBuild\build(context; context\cell) | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx:2230` | F | return: checked | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx:2248` | F | return: out | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx:2313` | F | return: FxSeqSelection\copySelected(source; positions) | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx:2361` | F | return: out | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx:2423` | F | return: out | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx:2438` | F | return: out | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx:2485` | F | return: out | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx:2518` | F | return: out | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx:2539` | F | return: 0 | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx:2560` | F | return: 1 | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx:2581` | F | return: FxNone\none() | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx:2603` | F | return: matched | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx:2672` | F | return: target | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx:2733` | F | return: target | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx:2772` | F | return: FxStdCut\drop(items; length(items) - count) | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx:2801` | F | return: result | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx:2849` | F | return: accumulator | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx:2874` | F | return: result | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx:2900` | F | return: result | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx:2927` | F | return: result | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx:2951` | F | return: FxSome\some(value := result) | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx:2988` | F | return: result | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx:3032` | F | return: result | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx:3214` | F | return: out | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx:3384` | F | return: FxWrap\make(contract; @FxMemoEngine\run; state; failures; FxFullPolicy\make(operation)) | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx:3439` | F | return: FxApply\apply(activeState\after; afterArgs) | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx:3577` | F | return: FxApplyPlaces\apply(selected; activeFrame) | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx:3663` | F | return: FxOnce\once(operation := operation) | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx:3690` | F | return: result | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx:3767` | F | return: FxApply\apply(useResource; FxAppend\append(resourceArgs; callArguments)) | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx:3884` | F | return: FxApply\apply(projection; FxOne\make(value)) | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx:3919` | F | return: current | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx:4069` | F | return: FxNone\none() | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx:4086` | F | return: FxSequenceDifference\find( | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx:4115` | F | return: (1 FxRecordOperands\record) | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx:4527` | F | return: \bounds[0] <= \left && \left <= \bounds[1] | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx:4764` | F | return: FxNone\none() | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx:4838` | F | return: RxLiteral\literal(value := value) | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx:4899` | F | return: value | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx:5022` | F | return: \FxSeqSlice\slice(source\source; source\byteOffsets[begin]; source\byteOffsets[end]) | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx:5141` | F | return: FxSeqRead\read(units; 0) | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx:5162` | F | return: FxSeqSlice\slice(text\source; text\byteOffsets[begin]; text\byteOffsets[end]) | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx:5289` | F | return: FxSome\some(value := RxCandidateMake\make(end; heldState\captures)) | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx:5316` | F | return: heldPosition + count | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx:5360` | F | return: heldPosition + 1 | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx:5401` | F | return: heldPosition + 1 | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx:5434` | F | return: heldPosition + 1 | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx:5463` | F | return: -1 | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx:5494` | F | return: position + count | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx:5523` | F | return: -1 | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx:5538` | F | return: position + 1 | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx:5563` | F | return: -1 | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx:5574` | F | return: -1 | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx:5585` | F | return: -1 | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx:5676` | F | return: heldPosition + 1 | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx:5923` | F | return: RxPatternFactory\make(@RxSequenceOpen\open; config) | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx:5935` | F | return: RxPatternFactory\make(@RxChoiceOpen\open; config) | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx:6034` | F | return: FxNone\none() | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx:6066` | F | return: RxPatternFactory\make(@RxRepeatOpen\open; config) | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx:6143` | F | return: FxNone\none() | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx:6270` | F | return: -1 | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx:6346` | F | return: FxNone\none() | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx:6492` | F | return: 0 | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx:6534` | F | return: spans | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx:6573` | F | return: texts | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx:6685` | F | return: RxRepeated\repeated(pattern := left; maximum := right) | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx:6746` | F | return: count | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx:6781` | F | return: i | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx:6821` | F | return: FxStdPair\make(yes; no) | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx:6870` | F | return: out | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx:6884` | F | return: FxStdWindows\windows(items; size; size; 1) | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx:6911` | F | return: out | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx:6923` | F | return: FxSeqConcat\concat(FxStdIntersperse\intersperse(FxSeqRecords\make(parts); separator)) | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx:6940` | F | return: FxStdPair\make(first; second) | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx:6988` | F | return: out | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx:7031` | F | return: FxStdPair\make(accumulator; out) | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx:7084` | F | return: out | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx:7100` | F | return: out | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx:7116` | F | return: FxSeqConcat\concat(FxStdReplicate\replicate(items; count)) | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx:7135` | F | return: out | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx:7160` | F | return: out | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx:7185` | F | return: out | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx:7228` | F | return: out | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx:7288` | F | return: heldInput | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx:7299` | F | return: fallback | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx:7309` | F | return: FxApply\apply(fallback; ()) | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx:7397` | F | return: FxApply\apply(operation; FxOne\make(value)) | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx:7454` | F | return: FxNone\none() | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx:7472` | F | return: found\value | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx:7493` | F | return: size | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx:7530` | F | return: -1 | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx:7545` | F | return: FxSome\some(value := FxSeqRead\read(rows; i)) | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx:7570` | F | return: FxSome\some(value := FxSeqRead\read(properties; i + 1)) | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx:7584` | F | return: FxSeqReplaceRange\replaceRange(properties; i + 1; i + 2; FxOne\make(value)) | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx:7623` | F | return: FxNone\none() | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx:7662` | F | return: -1 | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx:7681` | F | return: FxSome\some(value := (i FxRecordOperands\record)) | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx:7698` | F | return: FxSome\some(value := (i FxRecordOperands\record)) | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx:7724` | F | return: result | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx:7891` | F | return: (\first > \second) - (\first < \second) | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx:7904` | F | return: (a > b) - (a < b) | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx:7924` | F | return: (length(first) > length(second)) - (length(first) < length(second)) | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx:7936` | F | return: FxKeyIndex\find(members; item; same) >= 0 | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx:8012` | F | return: FxSeqConcat\concat((extra; text)) | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx:8052` | F | return: out | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx:8126` | F | return: \FxSeqReverse\reverse(out) | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx:8156` | F | return: result | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx:8182` | F | return: total | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx:8219` | F | return: FxTwo\make(value; (at record)) | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx:8269` | F | return: first | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx:8292` | F | return: FxTwo\make(first; second) | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx:8303` | F | return: FxMin\min(FxMax\max(value; lower); upper) | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx:8326` | F | return: first | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx:8338` | F | return: result | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx:8354` | F | return: (quotient; remainder) | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx:8386` | F | return: out | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx:10046` | F | return: total | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx:10495` | F | return: FxSome\some(value := (value FxRecordOperands\record)) | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx:11086` | F | return: FxAdapterNextB\value | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/README.md:48` | C~ | «…» проверяют комплектность, литералы, скобки, cutters и зависимости. Это ограниченные source checks, не P0 и не «…» | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/REGEX_IMPLEMENTATION.md:234` | C~ | «…» validation nor a behavioral test. Explicit `---` cutters were inserted at multi-level decreases in the newly «…» | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/SEQUENCES_IMPLEMENTATION.md:382` | C | an explicit cutter, or unresolved qualified root names. The fixture source | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/TENSOR_OPERATIONS_IMPLEMENTATION.md:283` | C | is repeatedly divided by two with the C99 integer profile's truncation toward | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/examples/generic_callable_examples.lmx:26` | F | return: total | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/examples/value_generic_examples.lmx:25` | F | return: FxSome\some(value := (value FxRecordOperands\record)) | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/src/adapter_frames.lmx:29` | F | return: out | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/src/adapter_frames.lmx:123` | F | return: FxSourcePolicy\make(operation; FxIndices\make(k; n - k); FxIndices\make(0; k); captured; (copy(()))) | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/src/adapter_frames.lmx:194` | F | return: out | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/src/adapter_frames.lmx:220` | F | return: outcome\value | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/src/adapter_frames.lmx:236` | F | return: FxKernel\enter(prepared; callFailures) | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/src/adapter_frames.lmx:248` | F | return: outcome\value | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/src/adapter_frames.lmx:274` | F | return: out | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/src/adapter_frames.lmx:316` | F | return: out | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/src/array_expression_ops.lmx:44` | F | return: heldTarget | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/src/array_expression_ops.lmx:92` | F | return: values | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/src/array_expression_ops.lmx:109` | F | return: FxArrayBuild\build(context; @FxArrayElementCell\at) | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/src/array_expression_ops.lmx:128` | F | return: FxApply\apply(heldContext\base; heldInputs) | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/src/array_expression_ops.lmx:157` | F | return: FxArrayBuild\build(frame; @FxArrayDepthCell\at) | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/src/array_expression_ops.lmx:198` | F | return: FxApply\apply(heldContext\finish; FxOne\make(state\value)) | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/src/array_expression_ops.lmx:207` | F | return: FxArrayBuild\build(context; @FxArrayIndexedCell\at) | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/src/array_expression_ops.lmx:292` | F | return: out | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/src/array_expression_ops.lmx:319` | F | return: heldContext\target | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/src/array_expression_ops.lmx:336` | F | return: FxArrayBuild\build(context; context\cell) | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/src/collections.lmx:27` | F | return: result | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/src/collections.lmx:75` | F | return: accumulator | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/src/collections.lmx:100` | F | return: result | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/src/collections.lmx:126` | F | return: result | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/src/collections.lmx:153` | F | return: result | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/src/collections.lmx:177` | F | return: FxSome\some(value := result) | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/src/collections.lmx:214` | F | return: result | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/src/collections.lmx:258` | F | return: result | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/src/containers.lmx:137` | F | return: current\value | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/src/coreComparisonExamples.lmx:15` | F | return: \bounds[0] <= \left && \left <= \bounds[1] | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/src/coreComparisonGroups.lmx:24` | F | return: FxNone\none() | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/src/coreComparisonGroups.lmx:41` | F | return: FxSequenceDifference\find( | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/src/coreComparisonGroups.lmx:70` | F | return: (1 FxRecordOperands\record) | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/src/coreGenericOperations.lmx:13` | F | return: FxApply\apply(projection; FxOne\make(value)) | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/src/coreGenericOperations.lmx:48` | F | return: current | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx:30` | F | return: count | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx:65` | F | return: i | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx:105` | F | return: FxStdPair\make(yes; no) | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx:154` | F | return: out | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx:168` | F | return: FxStdWindows\windows(items; size; size; 1) | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx:195` | F | return: out | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx:207` | F | return: FxSeqConcat\concat(FxStdIntersperse\intersperse(FxSeqRecords\make(parts); separator)) | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx:224` | F | return: FxStdPair\make(first; second) | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx:272` | F | return: out | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx:315` | F | return: FxStdPair\make(accumulator; out) | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx:368` | F | return: out | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx:384` | F | return: out | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx:400` | F | return: FxSeqConcat\concat(FxStdReplicate\replicate(items; count)) | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx:419` | F | return: out | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx:444` | F | return: out | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx:469` | F | return: out | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx:512` | F | return: out | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardLisp.lmx:19` | F | return: size | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardLisp.lmx:56` | F | return: -1 | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardLisp.lmx:71` | F | return: FxSome\some(value := FxSeqRead\read(rows; i)) | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardLisp.lmx:96` | F | return: FxSome\some(value := FxSeqRead\read(properties; i + 1)) | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardLisp.lmx:110` | F | return: FxSeqReplaceRange\replaceRange(properties; i + 1; i + 2; FxOne\make(value)) | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardLisp.lmx:149` | F | return: FxNone\none() | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardLisp.lmx:188` | F | return: -1 | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardLisp.lmx:207` | F | return: FxSome\some(value := (i FxRecordOperands\record)) | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardLisp.lmx:224` | F | return: FxSome\some(value := (i FxRecordOperands\record)) | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardLisp.lmx:250` | F | return: result | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardNumeric.lmx:24` | F | return: total | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardNumeric.lmx:61` | F | return: FxTwo\make(value; (at record)) | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardNumeric.lmx:111` | F | return: first | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardNumeric.lmx:134` | F | return: FxTwo\make(first; second) | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardNumeric.lmx:145` | F | return: FxMin\min(FxMax\max(value; lower); upper) | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardNumeric.lmx:168` | F | return: first | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardNumeric.lmx:180` | F | return: result | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardNumeric.lmx:196` | F | return: (quotient; remainder) | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardObjects.lmx:30` | F | return: heldInput | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardObjects.lmx:41` | F | return: fallback | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardObjects.lmx:51` | F | return: FxApply\apply(fallback; ()) | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardObjects.lmx:139` | F | return: FxApply\apply(operation; FxOne\make(value)) | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardObjects.lmx:196` | F | return: FxNone\none() | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardObjects.lmx:214` | F | return: found\value | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx:72` | F | return: (\first > \second) - (\first < \second) | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx:85` | F | return: (a > b) - (a < b) | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx:105` | F | return: (length(first) > length(second)) - (length(first) < length(second)) | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx:117` | F | return: FxKeyIndex\find(members; item; same) >= 0 | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx:193` | F | return: FxSeqConcat\concat((extra; text)) | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx:233` | F | return: out | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx:307` | F | return: \FxSeqReverse\reverse(out) | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx:337` | F | return: result | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/src/fill.lmx:12` | F | return: target | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/src/fn_operand.lmx:17` | F | return: FxSignatures\make(inputs := inputTypes; result := resultType) | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/src/fn_operand.lmx:61` | F | return: FxToTokens\`->`(tokens := tokens) | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/src/generic_combinators.lmx:132` | F | return: FxWrap\make(contract; @FxMemoEngine\run; state; failures; FxFullPolicy\make(operation)) | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/src/generic_combinators.lmx:187` | F | return: FxApply\apply(activeState\after; afterArgs) | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/src/generic_combinators.lmx:325` | F | return: FxApplyPlaces\apply(selected; activeFrame) | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/src/generic_functions.lmx:100` | F | return: FxFormat\format(number) | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/src/generic_functions.lmx:143` | F | return: out | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/src/generic_functions.lmx:158` | F | return: FxSeqSlice\slice(source := values; begin := start; end := start + count) | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/src/generic_functions.lmx:189` | F | return: FxKernel\callable(contract; shape\names; bodyGraph; state; failures; selectedPolicy) | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/src/generic_functions.lmx:257` | F | return: captured | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/src/generic_runtime.lmx:60` | F | return: FxCapturePrefix\capture(info\inputTypes; args) | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/src/generic_runtime.lmx:71` | F | return: outcome\value | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/src/generic_runtime.lmx:181` | F | return: \first = \second | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/src/generic_runtime.lmx:199` | F | return: operation | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/src/generic_wrappers.lmx:59` | F | return: FxOnce\once(operation := operation) | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/src/generic_wrappers.lmx:86` | F | return: result | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/src/generic_wrappers.lmx:163` | F | return: FxApply\apply(useResource; FxAppend\append(resourceArgs; callArguments)) | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/src/last.lmx:10` | F | return: FxStdCut\drop(items; length(items) - count) | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/src/monadic_forms.lmx:32` | F | return: current | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/src/reflection.lmx:17` | F | return: \output | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/src/regex/combinators.lmx:37` | F | return: RxPatternFactory\make(@RxSequenceOpen\open; config) | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/src/regex/combinators.lmx:49` | F | return: RxPatternFactory\make(@RxChoiceOpen\open; config) | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/src/regex/combinators.lmx:148` | F | return: FxNone\none() | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/src/regex/combinators.lmx:180` | F | return: RxPatternFactory\make(@RxRepeatOpen\open; config) | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/src/regex/combinators.lmx:257` | F | return: FxNone\none() | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/src/regex/combinators.lmx:384` | F | return: -1 | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/src/regex/operands.lmx:41` | F | return: RxRepeated\repeated(pattern := left; maximum := right) | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/src/regex/operations.lmx:30` | F | return: FxNone\none() | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/src/regex/operations.lmx:176` | F | return: 0 | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/src/regex/operations.lmx:218` | F | return: spans | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/src/regex/operations.lmx:257` | F | return: texts | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/src/regex/primitives.lmx:54` | F | return: FxSome\some(value := RxCandidateMake\make(end; heldState\captures)) | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/src/regex/primitives.lmx:81` | F | return: heldPosition + count | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/src/regex/primitives.lmx:125` | F | return: heldPosition + 1 | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/src/regex/primitives.lmx:166` | F | return: heldPosition + 1 | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/src/regex/primitives.lmx:199` | F | return: heldPosition + 1 | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/src/regex/primitives.lmx:228` | F | return: -1 | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/src/regex/primitives.lmx:259` | F | return: position + count | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/src/regex/primitives.lmx:288` | F | return: -1 | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/src/regex/primitives.lmx:303` | F | return: position + 1 | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/src/regex/primitives.lmx:328` | F | return: -1 | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/src/regex/primitives.lmx:339` | F | return: -1 | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/src/regex/primitives.lmx:350` | F | return: -1 | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/src/regex/primitives.lmx:441` | F | return: heldPosition + 1 | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/src/regex/source.lmx:117` | F | return: FxSeqRead\read(units; 0) | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/src/regex/source.lmx:138` | F | return: FxSeqSlice\slice(text\source; text\byteOffsets[begin]; text\byteOffsets[end]) | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/src/regex/support.lmx:107` | F | return: FxNone\none() | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/src/regex/support.lmx:181` | F | return: RxLiteral\literal(value := value) | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/src/regex/text.lmx:19` | F | return: value | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/src/regex/text.lmx:142` | F | return: \FxSeqSlice\slice(source\source; source\byteOffsets[begin]; source\byteOffsets[end]) | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/src/sequence_profiles.lmx:30` | F | return: out | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/src/sequences.lmx:60` | F | return: out | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/src/sequences.lmx:75` | F | return: out | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/src/sequences.lmx:122` | F | return: out | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/src/sequences.lmx:155` | F | return: out | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/src/sequences.lmx:176` | F | return: 0 | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/src/sequences.lmx:197` | F | return: 1 | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/src/sequences.lmx:218` | F | return: FxNone\none() | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/src/sequences.lmx:240` | F | return: matched | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/src/sequences_core.lmx:68` | F | return: base + extra | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/src/sequences_core.lmx:80` | F | return: end - begin | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/src/sequences_core.lmx:131` | F | return: out | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/src/sequences_core.lmx:143` | F | return: \value | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/src/sequences_mutation.lmx:67` | F | return: target | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/src/sequences_selection.lmx:24` | F | return: checked | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/src/sequences_selection.lmx:42` | F | return: out | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/src/sequences_selection.lmx:107` | F | return: FxSeqSelection\copySelected(source; positions) | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/src/sequences_selection.lmx:155` | F | return: out | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/src/structures.lmx:180` | F | return: out | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/tests/ACCEPTANCE.md:5` | C~ | проверяет комплектность/сборку/скобки/явные cutters и не заменяет эту матрицу. | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/tests/adapter_semantics.lmx:128` | F | return: FxAdapterNextB\value | — | — |
| `docs/spec/patterns/LMX_Fn_Receivers/tests/generic_operations.lmx:28` | F | return: some(value / 2) | — | — |
| `docs/spec/patterns/LMX_examples_and_analogies.ru.md:722` | F-low | --- | — | — |
| `docs/spec/patterns/LMX_examples_and_analogies.ru.md:810` | F-low | --- | — | — |
| `docs/spec/patterns/LMX_examples_and_analogies.ru.md:1706` | F-low | --- | — | — |
| `docs/spec/patterns/LMX_examples_and_analogies.ru.md:1708` | F | return: candidate[2] = '-' | — | — |
| `docs/spec/patterns/LMX_examples_and_analogies.ru.md:1806` | F | return: node\calls = 1 | — | — |
| `docs/spec/patterns/LMX_examples_and_analogies.ru.md:2013` | F | return: 1 | — | — |
| `docs/spec/patterns/LMX_regression_examples.to_fable.en.md:525` | F-low | --- | — | — |
| `docs/spec/patterns/LMX_regression_examples.to_fable.en.md:644` | F-low | --- | — | — |
| `docs/spec/patterns/LMX_regression_examples.to_fable.en.md:676` | F | return: x | — | — |
| `docs/spec/patterns/LMX_regression_examples.to_fable.en.md:1100` | F | return: sys\eval(right[1]) | — | — |
| `docs/spec/patterns/LMX_regression_examples.to_fable.en.md:1338` | F | return: -1 | — | — |
| `docs/spec/patterns/LMX_regression_examples.to_fable.en.md:1347` | F | return: total * 100 + stream\reads * 10 + (c = -1) | — | — |
| `docs/spec/patterns/LMX_regression_examples.to_fable.en.md:1552` | F | return: 1 | — | — |
| `docs/spec/patterns/LMX_regression_examples.to_fable.en.md:1665` | F | return: 1 | — | — |
| `docs/spec/patterns/LMX_regression_examples.to_fable.en.md:1757` | F-low | --- | — | — |
| `docs/spec/patterns/LMX_regression_examples.to_fable.en.md:1915` | C | ### P08 — Template Method: replace one step, preserve the sequence | — | — |
| `docs/spec/patterns/LMX_regression_examples.to_fable.en.md:1956` | F-low | --- | — | — |
| `docs/spec/patterns/LMX_regression_examples.to_fable.en.md:1981` | F-low | --- | — | — |
| `docs/spec/patterns/LMX_regression_examples.to_fable.en.md:2024` | F | return: 0 | — | — |
| `docs/spec/patterns/LMX_regression_examples.to_fable.en.md:2029` | F | return: 0 | — | — |
| `docs/spec/patterns/LMX_regression_examples.to_fable.en.md:2034` | F | return: second(value) | — | — |
| `docs/spec/patterns/LMX_regression_examples.to_fable.en.md:2085` | F | return: real(value) | — | — |
| `docs/spec/patterns/LMX_regression_examples.to_fable.en.md:2135` | F-low | --- | — | — |
| `docs/spec/patterns/LMX_regression_examples.to_fable.en.md:2188` | F-low | --- | — | — |
| `docs/spec/patterns/LMX_regression_examples.to_fable.en.md:2296` | F | return: total | — | — |
| `docs/spec/patterns/LMX_regression_examples.to_fable.en.md:2311` | F | return: thick | — | — |
| `docs/spec/patterns/LMX_regression_examples.to_fable.en.md:2335` | F-low | --- | — | — |
| `docs/spec/patterns/LMX_regression_examples.to_fable.en.md:2341` | F-low | --- | — | — |
| `docs/spec/patterns/LMX_regression_examples.to_fable.en.md:2360` | F | return: on | — | — |
| `docs/spec/patterns/LMX_regression_examples.to_fable.en.md:2386` | F | return: zero + negative + positive | — | — |
| `docs/spec/patterns/LMX_regression_examples.to_fable.en.md:2699` | F | return: node\ticks | — | — |
| `docs/spec/patterns/OPERAND_LIBRARY_REVIEW.md:164` | C | «…» original retry/backoff algorithm shared by two consumers and is counted once separately. Supplied synchronous «…» | — | — |
| `docs/spec/patterns/OPERAND_LIBRARY_REVIEW.md:170` | C~ | «…» original retry/backoff algorithm shared by two consumers and is counted once separately. Supplied synchronous «…» | — | — |
| `docs/spec/patterns/README.md:117` | B~ | «…» `immutable: thin: int: width 2` и завершающий `return` на уровне объявления `demo`: он завершает тело `demo`. «…» | — | — |
| `docs/spec/patterns/examples/SBCL_comparison/S01_comparision.md:109` | F | return: (calibrated; total) | — | — |
| `docs/spec/patterns/examples/SBCL_comparison/S03_comparision.md:118` | F | return: (remaining; accepted; rejected) | — | — |
| `docs/spec/patterns/examples/SBCL_comparison/S03_comparision.md:136` | F | return: (remaining; accepted; rejected + 1) | — | — |
| `docs/spec/patterns/examples/SBCL_comparison/S04_comparision.md:136` | F | return: (totals; total; length(quantities) - count; length(prices) - count) | — | — |
| `docs/spec/patterns/examples/SBCL_comparison/S05_comparision.md:93` | F | return: (1 - wanted; i) | — | — |
| `docs/spec/patterns/examples/SBCL_comparison/S08_comparision.md:132` | F-low | --- | — | — |
| `docs/spec/patterns/examples/SBCL_comparison/S09_comparision.md:130` | F | return: (result; changed; delta) | — | — |
| `docs/spec/patterns/examples/SBCL_comparison/S11_comparision.md:99` | F | return: result | — | — |
| `docs/spec/patterns/examples/SBCL_comparison/S14_comparision.md:66` | F-low | --- | — | — |
| `docs/spec/patterns/examples/SBCL_comparison/S15_comparision.md:101` | F | return: (full; remainder; boxes; unused) | — | — |
| `docs/spec/patterns/examples/SBCL_comparison/S17_comparision.md:68` | F | return: total | — | — |
| `docs/spec/patterns/examples/SBCL_comparison/S21_comparision.md:54` | F | return: value * 2 | — | — |
| `docs/spec/patterns/examples/SBCL_comparison/S21_comparision.md:78` | F | return: value * 2 | — | — |
| `docs/spec/patterns/examples/SBCL_comparison/S23_comparision.md:110` | F | return: (result; state\calls) | — | — |
| `docs/spec/patterns/examples/SBCL_comparison/S24_comparision.md:65` | F-low | --- | — | — |
| `docs/spec/patterns/examples/SBCL_comparison/S24_comparision.md:80` | F-low | --- | — | — |
| `docs/spec/patterns/examples/SBCL_comparison/S24_comparision.md:116` | F-low | --- | — | — |
| `docs/spec/patterns/examples/SBCL_comparison/S24_comparision.md:118` | F-low | --- | — | — |
| `docs/spec/patterns/examples/SBCL_comparison/S24_comparision.md:135` | F-low | --- | — | — |
| `docs/spec/patterns/examples/SBCL_comparison/alternatives/lmx/S03_core.lm3:11` | F | return: (remaining; accepted; rejected + 1) | — | — |
| `docs/spec/patterns/examples/SBCL_comparison/library_comparisons/SI01_comparision.md:34` | F | return: result | — | — |
| `docs/spec/patterns/examples/SBCL_comparison/library_comparisons/SI01_comparision.md:94` | F | return: out | — | — |
| `docs/spec/patterns/examples/SBCL_comparison/library_comparisons/SI01_comparision.md:115` | F | return: accumulator | — | — |
| `docs/spec/patterns/examples/SBCL_comparison/library_comparisons/SI01_comparision.md:141` | F | return: result | — | — |
| `docs/spec/patterns/examples/SBCL_comparison/library_comparisons/SI02_comparision.md:35` | F | return: 0 | — | — |
| `docs/spec/patterns/examples/SBCL_comparison/library_comparisons/SI02_comparision.md:56` | F | return: 1 | — | — |
| `docs/spec/patterns/examples/SBCL_comparison/library_comparisons/SI02_comparision.md:77` | F | return: FxNone\none() | — | — |
| `docs/spec/patterns/examples/SBCL_comparison/library_comparisons/SI03_comparision.md:53` | F-low | --- | — | — |
| `docs/spec/patterns/examples/SBCL_comparison/library_comparisons/SI03_comparision.md:72` | F-low | --- | — | — |
| `docs/spec/patterns/examples/SBCL_comparison/library_comparisons/SI04_comparision.md:57` | F-low | --- | — | — |
| `docs/spec/patterns/examples/SBCL_comparison/library_comparisons/SI04_comparision.md:70` | F-low | --- | — | — |
| `docs/spec/patterns/examples/SBCL_comparison/library_comparisons/SI04_comparision.md:76` | F | return: target | — | — |
| `docs/spec/patterns/examples/SBCL_comparison/library_comparisons/SI06_comparision.md:66` | F | return: FxWrap\make(contract; @FxMemoEngine\run; state; failures; FxFullPolicy\make(operation)) | — | — |
| `docs/spec/patterns/examples/SBCL_comparison/source/implementations/lmx/SI01.lmx:19` | F | return: result | — | — |
| `docs/spec/patterns/examples/SBCL_comparison/source/implementations/lmx/SI01.lmx:79` | F | return: out | — | — |
| `docs/spec/patterns/examples/SBCL_comparison/source/implementations/lmx/SI01.lmx:100` | F | return: accumulator | — | — |
| `docs/spec/patterns/examples/SBCL_comparison/source/implementations/lmx/SI01.lmx:126` | F | return: result | — | — |
| `docs/spec/patterns/examples/SBCL_comparison/source/implementations/lmx/SI02.lmx:20` | F | return: 0 | — | — |
| `docs/spec/patterns/examples/SBCL_comparison/source/implementations/lmx/SI02.lmx:41` | F | return: 1 | — | — |
| `docs/spec/patterns/examples/SBCL_comparison/source/implementations/lmx/SI02.lmx:62` | F | return: FxNone\none() | — | — |
| `docs/spec/patterns/examples/SBCL_comparison/source/implementations/lmx/SI04.lmx:61` | F | return: target | — | — |
| `docs/spec/patterns/examples/SBCL_comparison/source/implementations/lmx/SI06.lmx:51` | F | return: FxWrap\make(contract; @FxMemoEngine\run; state; failures; FxFullPolicy\make(operation)) | — | — |
| `docs/spec/patterns/examples/SBCL_comparison/source/implementations/lmx/shared_dependencies.lmx:19` | F | return: outcome\value | — | — |
| `docs/spec/patterns/examples/SBCL_comparison/source/implementations/lmx/shared_dependencies.lmx:35` | F | return: FxKernel\callable(contract; shape\names; bodyGraph; state; failures; selectedPolicy) | — | — |
| `docs/spec/patterns/examples/SBCL_comparison/source/implementations/lmx/shared_dependencies.lmx:70` | F | return: captured | — | — |
| `docs/spec/patterns/examples/SBCL_comparison/source/implementations/lmx/shared_dependencies.lmx:88` | F | return: FxFormat\format(number) | — | — |
| `docs/spec/patterns/examples/SBCL_comparison/source/implementations/lmx/shared_dependencies.lmx:101` | F | return: FxSequenceDifference\find( | — | — |
| `docs/spec/patterns/examples/SBCL_comparison/source/implementations/lmx/shared_dependencies.lmx:167` | F | return: \FxSeqReverse\reverse(out) | — | — |
| `docs/spec/patterns/examples/SBCL_comparison/source/implementations/lmx/shared_dependencies.lmx:185` | F | return: outcome\value | — | — |
| `docs/spec/patterns/examples/SBCL_comparison/source/implementations/lmx/shared_dependencies.lmx:216` | F | return: out | — | — |
| `docs/spec/patterns/examples/SBCL_comparison/source/implementations/lmx/shared_dependencies.lmx:241` | F | return: out | — | — |
| `docs/spec/patterns/examples/SBCL_comparison/source/implementations/lmx/shared_dependencies.lmx:256` | F | return: out | — | — |
| `docs/spec/patterns/examples/SBCL_comparison/source/implementations/lmx/shared_dependencies.lmx:295` | F | return: FxSourcePolicy\make(operation; FxIndices\make(k; n - k); FxIndices\make(0; k); captured; (copy(()))) | — | — |
| `docs/spec/patterns/examples/SBCL_comparison/source/implementations/lmx/shared_dependencies.lmx:363` | F | return: end - begin | — | — |
| `docs/spec/patterns/examples/SBCL_comparison/source/implementations/lmx/shared_dependencies.lmx:410` | F | return: out | — | — |
| `docs/spec/patterns/examples/SBCL_comparison/source/implementations/lmx/shared_dependencies.lmx:427` | F | return: \value | — | — |
| `docs/spec/patterns/examples/SBCL_comparison/source/implementations/lmx/shared_dependencies.lmx:461` | F | return: out | — | — |
| `docs/spec/patterns/examples/SBCL_comparison/source/implementations/lmx/shared_dependencies.lmx:474` | F | return: base + extra | — | — |
| `docs/spec/patterns/examples/SBCL_comparison/source/implementations/lmx/shared_dependencies.lmx:491` | F | return: out | — | — |
| `docs/spec/patterns/examples/SBCL_comparison/source/implementations/lmx/shared_dependencies.lmx:537` | F | return: -1 | — | — |
| `docs/spec/patterns/examples/SBCL_comparison/source/implementations/lmx/shared_dependencies.lmx:561` | F | return: FxSeqSlice\slice(source := values; begin := start; end := start + count) | — | — |
| `docs/spec/patterns/examples/SBCL_comparison/source/implementations/lmx/shared_dependencies.lmx:815` | F | return: \first = \second | — | — |
| `docs/spec/patterns/examples/SBCL_comparison/source/lmx/S03.lm3:11` | F | return: (remaining; accepted; rejected + 1) | — | — |
| `docs/spec/patterns/examples/SBCL_comparison/source/lmx/S21.lm3:8` | F | return: value * 2 | — | — |
| `docs/spec/patterns/examples/SBCL_comparison/source/lmx/procedural/S01.lm3:17` | F | return: (calibrated; total) | — | — |
| `docs/spec/patterns/examples/SBCL_comparison/source/lmx/procedural/S03.lm3:17` | F | return: (remaining; accepted; rejected) | — | — |
| `docs/spec/patterns/examples/SBCL_comparison/source/lmx/procedural/S04.lm3:19` | F | return: (totals; total; length(quantities) - count; length(prices) - count) | — | — |
| `docs/spec/patterns/examples/SBCL_comparison/source/lmx/procedural/S05.lm3:11` | F | return: (1 - wanted; i) | — | — |
| `docs/spec/patterns/examples/SBCL_comparison/source/lmx/procedural/S09.lm3:22` | F | return: (result; changed; delta) | — | — |
| `docs/spec/patterns/examples/SBCL_comparison/source/lmx/procedural/S11.lm3:10` | F | return: result | — | — |
| `docs/spec/patterns/examples/SBCL_comparison/source/lmx/procedural/S15.lm3:13` | F | return: (full; remainder; boxes; unused) | — | — |
| `docs/spec/patterns/examples/SBCL_comparison/source/lmx/procedural/S17.lm3:12` | F | return: total | — | — |
| `docs/spec/patterns/examples/SBCL_comparison/source/lmx/procedural/S21.lm3:8` | F | return: value * 2 | — | — |
| `docs/spec/patterns/examples/SBCL_comparison/source/lmx/procedural/S23.lm3:35` | F | return: (result; state\calls) | — | — |
| `docs/spec/patterns/examples/SBCL_comparison/tools/verify_manifest.lm2:108` | F | return: value | — | — |
| `docs/spec/patterns/examples/SBCL_comparison/tools/verify_manifest.lm2:145` | F | return: 0 | — | — |
| `docs/spec/patterns/examples/SBCL_comparison/tools/verify_manifest.lm2:245` | F | return: text | — | — |
| `docs/spec/patterns/examples/haskell_comparision/H08_comparision.md:19` | F-low | --- | — | — |
| `docs/spec/patterns/examples/haskell_comparision/H09_comparision.md:23` | F-low | --- | — | — |
| `docs/spec/patterns/examples/haskell_comparision/V02_comparision.md:28` | F-low | --- | — | — |
| `docs/spec/patterns/examples/haskell_comparision/V02_comparision.md:30` | F | return: candidate[2] = '-' | — | — |
| `docs/spec/patterns/examples/haskell_comparision/V03_comparision.md:36` | F | return: node\calls = 1 | — | — |
| `docs/spec/patterns/examples/haskell_comparision/V05_comparision.md:36` | F | return: 1 | — | — |
| `docs/spec/patterns/examples/haskell_comparision/source/lmx/V05.lm3:23` | F | return: 1 | — | — |
| `docs/spec/patterns/examples/haskell_comparision/source/lmx/procedural/V02.lm3:19` | F | return: candidate[2] = '-' | — | — |
| `docs/spec/patterns/examples/haskell_comparision/source/lmx/procedural/V03.lm3:25` | F | return: node\calls = 1 | — | — |
| `docs/spec/patterns/examples/julia_comparison/J01_comparision.md:61` | F | return: out | — | — |
| `docs/spec/patterns/examples/julia_comparison/J02_comparision.md:61` | F | return: out | — | — |
| `docs/spec/patterns/examples/julia_comparison/J03_comparision.md:65` | F-low | --- | — | — |
| `docs/spec/patterns/examples/julia_comparison/J04_comparision.md:64` | F | return: out | — | — |
| `docs/spec/patterns/examples/julia_comparison/J05_comparision.md:51` | F | return: total | — | — |
| `docs/spec/patterns/examples/julia_comparison/J06_comparision.md:61` | F-low | --- | — | — |
| `docs/spec/patterns/examples/julia_comparison/J06_comparision.md:63` | F | return: out | — | — |
| `docs/spec/patterns/examples/julia_comparison/J07_comparision.md:52` | F | return: balance | — | — |
| `docs/spec/patterns/examples/julia_comparison/J07_comparision.md:68` | F | return: next | — | — |
| `docs/spec/patterns/examples/julia_comparison/J08_comparision.md:61` | F | return: out | — | — |
| `docs/spec/patterns/examples/julia_comparison/J09_comparision.md:55` | F | return: total | — | — |
| `docs/spec/patterns/examples/julia_comparison/J09_comparision.md:71` | F | return: 0 | — | — |
| `docs/spec/patterns/examples/julia_comparison/J10_comparision.md:64` | F | return: out | — | — |
| `docs/spec/patterns/examples/julia_comparison/J11_comparision.md:61` | F-low | --- | — | — |
| `docs/spec/patterns/examples/julia_comparison/J11_comparision.md:64` | F | return: out | — | — |
| `docs/spec/patterns/examples/julia_comparison/J12_comparision.md:75` | F | return: out | — | — |
| `docs/spec/patterns/examples/julia_comparison/J13_comparision.md:52` | F | return: 0 | — | — |
| `docs/spec/patterns/examples/julia_comparison/J14_comparision.md:56` | F | return: 1 | — | — |
| `docs/spec/patterns/examples/julia_comparison/J14_comparision.md:80` | F | return: all(range(0; length(required); 1); partial(@Fits\accepts; (required; available))) | — | — |
| `docs/spec/patterns/examples/julia_comparison/J15_comparision.md:54` | F | return: none() | — | — |
| `docs/spec/patterns/examples/julia_comparison/J17_comparision.md:86` | F | return: target | — | — |
| `docs/spec/patterns/examples/julia_comparison/J17_comparision.md:105` | F | return: target | — | — |
| `docs/spec/patterns/examples/julia_comparison/J18_comparision.md:88` | F-low | --- | — | — |
| `docs/spec/patterns/examples/julia_comparison/J18_comparision.md:96` | F | return: removed | — | — |
| `docs/spec/patterns/examples/julia_comparison/J19_comparision.md:80` | F | return: out | — | — |
| `docs/spec/patterns/examples/julia_comparison/J20_comparision.md:90` | F | return: out | — | — |
| `docs/spec/patterns/examples/julia_comparison/J20_comparision.md:115` | F | return: slice(ordered; 0; count) | — | — |
| `docs/spec/patterns/examples/julia_comparison/J22_comparision.md:53` | F | return: out | — | — |
| `docs/spec/patterns/examples/julia_comparison/J23_comparision.md:91` | F | return: out | — | — |
| `docs/spec/patterns/examples/julia_comparison/J24_comparision.md:72` | F | return: out | — | — |
| `docs/spec/patterns/examples/julia_comparison/J26_comparision.md:72` | F | return: out | — | — |
| `docs/spec/patterns/examples/julia_comparison/J27_comparision.md:71` | F | return: same | — | — |
| `docs/spec/patterns/examples/julia_comparison/J27_comparision.md:89` | F | return: values = before | — | — |
| `docs/spec/patterns/examples/julia_comparison/library_comparisons/JI01.lmx:19` | F | return: result | — | — |
| `docs/spec/patterns/examples/julia_comparison/library_comparisons/JI01.lmx:67` | F | return: accumulator | — | — |
| `docs/spec/patterns/examples/julia_comparison/library_comparisons/JI01.lmx:94` | F | return: result | — | — |
| `docs/spec/patterns/examples/julia_comparison/library_comparisons/JI01.lmx:119` | F | return: result | — | — |
| `docs/spec/patterns/examples/julia_comparison/library_comparisons/JI01.lmx:145` | F | return: result | — | — |
| `docs/spec/patterns/examples/julia_comparison/library_comparisons/JI01.lmx:184` | F | return: out | — | — |
| `docs/spec/patterns/examples/julia_comparison/library_comparisons/JI01.lmx:205` | F | return: 0 | — | — |
| `docs/spec/patterns/examples/julia_comparison/library_comparisons/JI01.lmx:226` | F | return: 1 | — | — |
| `docs/spec/patterns/examples/julia_comparison/library_comparisons/JI01.lmx:247` | F | return: FxNone\none() | — | — |
| `docs/spec/patterns/examples/julia_comparison/library_comparisons/JI01.lmx:269` | F | return: matched | — | — |
| `docs/spec/patterns/examples/julia_comparison/library_comparisons/JI01_comparision.md:32` | F | return: result | — | — |
| `docs/spec/patterns/examples/julia_comparison/library_comparisons/JI01_comparision.md:80` | F | return: accumulator | — | — |
| `docs/spec/patterns/examples/julia_comparison/library_comparisons/JI01_comparision.md:107` | F | return: result | — | — |
| `docs/spec/patterns/examples/julia_comparison/library_comparisons/JI01_comparision.md:132` | F | return: result | — | — |
| `docs/spec/patterns/examples/julia_comparison/library_comparisons/JI01_comparision.md:158` | F | return: result | — | — |
| `docs/spec/patterns/examples/julia_comparison/library_comparisons/JI01_comparision.md:197` | F | return: out | — | — |
| `docs/spec/patterns/examples/julia_comparison/library_comparisons/JI01_comparision.md:218` | F | return: 0 | — | — |
| `docs/spec/patterns/examples/julia_comparison/library_comparisons/JI01_comparision.md:239` | F | return: 1 | — | — |
| `docs/spec/patterns/examples/julia_comparison/library_comparisons/JI01_comparision.md:260` | F | return: FxNone\none() | — | — |
| `docs/spec/patterns/examples/julia_comparison/library_comparisons/JI01_comparision.md:282` | F | return: matched | — | — |
| `docs/spec/patterns/examples/julia_comparison/library_comparisons/JI02.lmx:57` | F | return: out | — | — |
| `docs/spec/patterns/examples/julia_comparison/library_comparisons/JI02.lmx:72` | F | return: out | — | — |
| `docs/spec/patterns/examples/julia_comparison/library_comparisons/JI02.lmx:105` | F | return: out | — | — |
| `docs/spec/patterns/examples/julia_comparison/library_comparisons/JI02.lmx:152` | F | return: out | — | — |
| `docs/spec/patterns/examples/julia_comparison/library_comparisons/JI02.lmx:187` | F | return: result | — | — |
| `docs/spec/patterns/examples/julia_comparison/library_comparisons/JI02_comparision.md:52` | F-low | --- | — | — |
| `docs/spec/patterns/examples/julia_comparison/library_comparisons/JI02_comparision.md:70` | F | return: out | — | — |
| `docs/spec/patterns/examples/julia_comparison/library_comparisons/JI02_comparision.md:85` | F | return: out | — | — |
| `docs/spec/patterns/examples/julia_comparison/library_comparisons/JI02_comparision.md:118` | F | return: out | — | — |
| `docs/spec/patterns/examples/julia_comparison/library_comparisons/JI02_comparision.md:165` | F | return: out | — | — |
| `docs/spec/patterns/examples/julia_comparison/library_comparisons/JI02_comparision.md:200` | F | return: result | — | — |
| `docs/spec/patterns/examples/julia_comparison/library_comparisons/JI03.lmx:61` | F | return: target | — | — |
| `docs/spec/patterns/examples/julia_comparison/library_comparisons/JI03_comparision.md:55` | F-low | --- | — | — |
| `docs/spec/patterns/examples/julia_comparison/library_comparisons/JI03_comparision.md:68` | F-low | --- | — | — |
| `docs/spec/patterns/examples/julia_comparison/library_comparisons/JI03_comparision.md:74` | F | return: target | — | — |
| `docs/spec/patterns/examples/julia_comparison/library_comparisons/JI04.lmx:134` | F | return: result | — | — |
| `docs/spec/patterns/examples/julia_comparison/library_comparisons/JI04_comparision.md:51` | F-low | --- | — | — |
| `docs/spec/patterns/examples/julia_comparison/library_comparisons/JI04_comparision.md:70` | F-low | --- | — | — |
| `docs/spec/patterns/examples/julia_comparison/library_comparisons/JI04_comparision.md:147` | F | return: result | — | — |
| `docs/spec/patterns/examples/julia_comparison/library_comparisons/shared_dependencies.lmx:19` | F | return: outcome\value | — | — |
| `docs/spec/patterns/examples/julia_comparison/library_comparisons/shared_dependencies.lmx:35` | F | return: FxKernel\callable(contract; shape\names; bodyGraph; state; failures; selectedPolicy) | — | — |
| `docs/spec/patterns/examples/julia_comparison/library_comparisons/shared_dependencies.lmx:70` | F | return: captured | — | — |
| `docs/spec/patterns/examples/julia_comparison/library_comparisons/shared_dependencies.lmx:88` | F | return: FxFormat\format(number) | — | — |
| `docs/spec/patterns/examples/julia_comparison/library_comparisons/shared_dependencies.lmx:101` | F | return: FxSequenceDifference\find( | — | — |
| `docs/spec/patterns/examples/julia_comparison/library_comparisons/shared_dependencies.lmx:167` | F | return: \FxSeqReverse\reverse(out) | — | — |
| `docs/spec/patterns/examples/julia_comparison/library_comparisons/shared_dependencies.lmx:185` | F | return: outcome\value | — | — |
| `docs/spec/patterns/examples/julia_comparison/library_comparisons/shared_dependencies.lmx:208` | F | return: out | — | — |
| `docs/spec/patterns/examples/julia_comparison/library_comparisons/shared_dependencies.lmx:223` | F | return: out | — | — |
| `docs/spec/patterns/examples/julia_comparison/library_comparisons/shared_dependencies.lmx:244` | F | return: total | — | — |
| `docs/spec/patterns/examples/julia_comparison/library_comparisons/shared_dependencies.lmx:302` | F | return: FxSourcePolicy\make(operation; FxIndices\make(k; n - k); FxIndices\make(0; k); captured; (copy(()))) | — | — |
| `docs/spec/patterns/examples/julia_comparison/library_comparisons/shared_dependencies.lmx:312` | F | return: FxApply\apply(projection; FxOne\make(value)) | — | — |
| `docs/spec/patterns/examples/julia_comparison/library_comparisons/shared_dependencies.lmx:382` | F | return: end - begin | — | — |
| `docs/spec/patterns/examples/julia_comparison/library_comparisons/shared_dependencies.lmx:399` | F | return: \value | — | — |
| `docs/spec/patterns/examples/julia_comparison/library_comparisons/shared_dependencies.lmx:410` | F | return: FxStdCut\drop(items; length(items) - count) | — | — |
| `docs/spec/patterns/examples/julia_comparison/library_comparisons/shared_dependencies.lmx:456` | F | return: base + extra | — | — |
| `docs/spec/patterns/examples/julia_comparison/library_comparisons/shared_dependencies.lmx:502` | F | return: -1 | — | — |
| `docs/spec/patterns/examples/julia_comparison/library_comparisons/shared_dependencies.lmx:526` | F | return: FxSeqSlice\slice(source := values; begin := start; end := start + count) | — | — |
| `docs/spec/patterns/examples/julia_comparison/library_comparisons/shared_dependencies.lmx:612` | F | return: count | — | — |
| `docs/spec/patterns/examples/julia_comparison/library_comparisons/shared_dependencies.lmx:825` | F | return: \first = \second | — | — |
| `docs/spec/patterns/examples/julia_comparison/source/lmx/J07.lm3:9` | F | return: next | — | — |
| `docs/spec/patterns/examples/julia_comparison/source/lmx/J09.lm3:9` | F | return: 0 | — | — |
| `docs/spec/patterns/examples/julia_comparison/source/lmx/J14.lm3:17` | F | return: all(range(0; length(required); 1); partial(@Fits\accepts; (required; available))) | — | — |
| `docs/spec/patterns/examples/julia_comparison/source/lmx/J17.lm3:12` | F | return: target | — | — |
| `docs/spec/patterns/examples/julia_comparison/source/lmx/J20.lm3:18` | F | return: slice(ordered; 0; count) | — | — |
| `docs/spec/patterns/examples/julia_comparison/source/lmx/J27.lm3:11` | F | return: values = before | — | — |
| `docs/spec/patterns/examples/julia_comparison/source/lmx/procedural/J01.lm3:20` | F | return: out | — | — |
| `docs/spec/patterns/examples/julia_comparison/source/lmx/procedural/J02.lm3:15` | F | return: out | — | — |
| `docs/spec/patterns/examples/julia_comparison/source/lmx/procedural/J04.lm3:16` | F | return: out | — | — |
| `docs/spec/patterns/examples/julia_comparison/source/lmx/procedural/J05.lm3:12` | F | return: total | — | — |
| `docs/spec/patterns/examples/julia_comparison/source/lmx/procedural/J06.lm3:17` | F | return: out | — | — |
| `docs/spec/patterns/examples/julia_comparison/source/lmx/procedural/J07.lm3:13` | F | return: balance | — | — |
| `docs/spec/patterns/examples/julia_comparison/source/lmx/procedural/J08.lm3:17` | F | return: out | — | — |
| `docs/spec/patterns/examples/julia_comparison/source/lmx/procedural/J09.lm3:13` | F | return: total | — | — |
| `docs/spec/patterns/examples/julia_comparison/source/lmx/procedural/J10.lm3:17` | F | return: out | — | — |
| `docs/spec/patterns/examples/julia_comparison/source/lmx/procedural/J11.lm3:21` | F | return: out | — | — |
| `docs/spec/patterns/examples/julia_comparison/source/lmx/procedural/J12.lm3:25` | F | return: out | — | — |
| `docs/spec/patterns/examples/julia_comparison/source/lmx/procedural/J13.lm3:11` | F | return: 0 | — | — |
| `docs/spec/patterns/examples/julia_comparison/source/lmx/procedural/J14.lm3:13` | F | return: 1 | — | — |
| `docs/spec/patterns/examples/julia_comparison/source/lmx/procedural/J15.lm3:12` | F | return: none() | — | — |
| `docs/spec/patterns/examples/julia_comparison/source/lmx/procedural/J17.lm3:31` | F | return: target | — | — |
| `docs/spec/patterns/examples/julia_comparison/source/lmx/procedural/J18.lm3:38` | F | return: removed | — | — |
| `docs/spec/patterns/examples/julia_comparison/source/lmx/procedural/J19.lm3:30` | F | return: out | — | — |
| `docs/spec/patterns/examples/julia_comparison/source/lmx/procedural/J20.lm3:25` | F | return: out | — | — |
| `docs/spec/patterns/examples/julia_comparison/source/lmx/procedural/J22.lm3:19` | F | return: out | — | — |
| `docs/spec/patterns/examples/julia_comparison/source/lmx/procedural/J23.lm3:38` | F | return: out | — | — |
| `docs/spec/patterns/examples/julia_comparison/source/lmx/procedural/J24.lm3:17` | F | return: out | — | — |
| `docs/spec/patterns/examples/julia_comparison/source/lmx/procedural/J26.lm3:25` | F | return: out | — | — |
| `docs/spec/patterns/examples/julia_comparison/source/lmx/procedural/J27.lm3:18` | F | return: same | — | — |
| `docs/spec/patterns/examples/library_comparisons/h01_apply_comparision.md:27` | F | return: outcome\value | — | — |
| `docs/spec/patterns/examples/library_comparisons/h07_evaluation_modes_comparision.md:39` | F-low | --- | — | — |
| `docs/spec/patterns/examples/library_comparisons/h07_evaluation_modes_comparision.md:67` | F | return: FxOnce\once(operation := operation) | — | — |
| `docs/spec/patterns/examples/library_comparisons/h09_iterator_comparision.md:27` | F-low | --- | — | — |
| `docs/spec/patterns/examples/library_comparisons/v02_character_range_comparision.md:27` | F | return: \bounds[0] <= \left && \left <= \bounds[1] | — | — |
| `docs/spec/patterns/examples/perl_comparison/P01_comparision.md:59` | F | return: (out; total) | — | — |
| `docs/spec/patterns/examples/perl_comparison/P02_comparision.md:62` | F | return: (out; total) | — | — |
| `docs/spec/patterns/examples/perl_comparison/P03_comparision.md:54` | F | return: (total; total < 0) | — | — |
| `docs/spec/patterns/examples/perl_comparison/P04_comparision.md:59` | F | return: out | — | — |
| `docs/spec/patterns/examples/perl_comparison/P05_comparision.md:59` | F | return: (negative; below) | — | — |
| `docs/spec/patterns/examples/perl_comparison/P06_comparision.md:72` | F | return: out | — | — |
| `docs/spec/patterns/examples/perl_comparison/P07_comparision.md:88` | F-low | --- | — | — |
| `docs/spec/patterns/examples/perl_comparison/P07_comparision.md:96` | F | return: (items; removed) | — | — |
| `docs/spec/patterns/examples/perl_comparison/P09_comparision.md:62` | F | return: (out; length(items) - length(out)) | — | — |
| `docs/spec/patterns/examples/perl_comparison/P10_comparision.md:72` | F | return: out | — | — |
| `docs/spec/patterns/examples/perl_comparison/P11_comparision.md:98` | F | return: out | — | — |
| `docs/spec/patterns/examples/perl_comparison/P13_comparision.md:95` | F | return: (out; sizes) | — | — |
| `docs/spec/patterns/examples/perl_comparison/P15_comparision.md:67` | F | return: 1 | — | — |
| `docs/spec/patterns/examples/perl_comparison/P15_comparision.md:82` | F | return: (out; length(items) - length(out)) | — | — |
| `docs/spec/patterns/examples/perl_comparison/P16_comparision.md:72` | F | return: (1; key; value) | — | — |
| `docs/spec/patterns/examples/perl_comparison/P17_comparision.md:73` | F-low | --- | — | — |
| `docs/spec/patterns/examples/perl_comparison/P18_comparision.md:66` | F-low | --- | — | — |
| `docs/spec/patterns/examples/perl_comparison/P19_comparision.md:66` | F-low | --- | — | — |
| `docs/spec/patterns/examples/perl_comparison/P20_comparision.md:68` | F | return: 1 | — | — |
| `docs/spec/patterns/examples/perl_comparison/P20_comparision.md:89` | F | return: (out; length(lines) - length(out)) | — | — |
| `docs/spec/patterns/examples/perl_comparison/P20_comparision.md:105` | F | return: captureValue(parsed\value; "word") | — | — |
| `docs/spec/patterns/examples/perl_comparison/P21_comparision.md:55` | F | return: out | — | — |
| `docs/spec/patterns/examples/perl_comparison/P24_comparision.md:55` | F-low | end: code | — | — |
| `docs/spec/patterns/examples/perl_comparison/P24_comparision.md:82` | F | return: Trace\Action\use(resource) | — | — |
| `docs/spec/patterns/examples/perl_comparison/P24_comparision.md:121` | F-low | end: code | — | — |
| `docs/spec/patterns/examples/perl_comparison/library_comparisons/PI01_comparision.md:41` | F | return: result | — | — |
| `docs/spec/patterns/examples/perl_comparison/library_comparisons/PI01_comparision.md:89` | F | return: accumulator | — | — |
| `docs/spec/patterns/examples/perl_comparison/library_comparisons/PI01_comparision.md:116` | F | return: result | — | — |
| `docs/spec/patterns/examples/perl_comparison/library_comparisons/PI01_comparision.md:137` | F | return: 0 | — | — |
| `docs/spec/patterns/examples/perl_comparison/library_comparisons/PI01_comparision.md:158` | F | return: 1 | — | — |
| `docs/spec/patterns/examples/perl_comparison/library_comparisons/PI01_comparision.md:188` | F | return: out | — | — |
| `docs/spec/patterns/examples/perl_comparison/library_comparisons/PI02_comparision.md:42` | F | return: checked | — | — |
| `docs/spec/patterns/examples/perl_comparison/library_comparisons/PI02_comparision.md:58` | F | return: out | — | — |
| `docs/spec/patterns/examples/perl_comparison/library_comparisons/PI02_comparision.md:84` | F | return: out | — | — |
| `docs/spec/patterns/examples/perl_comparison/library_comparisons/PI02_comparision.md:127` | F-low | --- | — | — |
| `docs/spec/patterns/examples/perl_comparison/library_comparisons/PI02_comparision.md:140` | F-low | --- | — | — |
| `docs/spec/patterns/examples/perl_comparison/library_comparisons/PI02_comparision.md:146` | F | return: target | — | — |
| `docs/spec/patterns/examples/perl_comparison/library_comparisons/PI03_comparision.md:60` | F-low | --- | — | — |
| `docs/spec/patterns/examples/perl_comparison/library_comparisons/PI03_comparision.md:79` | F-low | --- | — | — |
| `docs/spec/patterns/examples/perl_comparison/library_comparisons/PI04_comparision.md:65` | F | return: result | — | — |
| `docs/spec/patterns/examples/perl_comparison/library_comparisons/PI06_comparision.md:40` | F | return: FxApply\apply(useResource; FxAppend\append(resourceArgs; callArguments)) | — | — |
| `docs/spec/patterns/examples/perl_comparison/library_comparisons/PI07_comparision.md:101` | F | return: RxPatternFactory\make(@RxSequenceOpen\open; config) | — | — |
| `docs/spec/patterns/examples/perl_comparison/library_comparisons/PI07_comparision.md:133` | F | return: RxPatternFactory\make(@RxRepeatOpen\open; config) | — | — |
| `docs/spec/patterns/examples/perl_comparison/library_comparisons/PI07_comparision.md:187` | F | return: RxRepeated\repeated(pattern := left; maximum := right) | — | — |
| `docs/spec/patterns/examples/perl_comparison/library_comparisons/PI07_comparision.md:215` | F | return: FxNone\none() | — | — |
| `docs/spec/patterns/examples/perl_comparison/library_comparisons/PI07_comparision.md:264` | F-low | --- | — | — |
| `docs/spec/patterns/examples/perl_comparison/library_comparisons/shared_dependencies.lmx:19` | F | return: outcome\value | — | — |
| `docs/spec/patterns/examples/perl_comparison/library_comparisons/shared_dependencies.lmx:35` | F | return: FxKernel\callable(contract; shape\names; bodyGraph; state; failures; selectedPolicy) | — | — |
| `docs/spec/patterns/examples/perl_comparison/library_comparisons/shared_dependencies.lmx:70` | F | return: captured | — | — |
| `docs/spec/patterns/examples/perl_comparison/library_comparisons/shared_dependencies.lmx:88` | F | return: FxFormat\format(number) | — | — |
| `docs/spec/patterns/examples/perl_comparison/library_comparisons/shared_dependencies.lmx:101` | F | return: FxSequenceDifference\find( | — | — |
| `docs/spec/patterns/examples/perl_comparison/library_comparisons/shared_dependencies.lmx:167` | F | return: \FxSeqReverse\reverse(out) | — | — |
| `docs/spec/patterns/examples/perl_comparison/library_comparisons/shared_dependencies.lmx:185` | F | return: outcome\value | — | — |
| `docs/spec/patterns/examples/perl_comparison/library_comparisons/shared_dependencies.lmx:208` | F | return: out | — | — |
| `docs/spec/patterns/examples/perl_comparison/library_comparisons/shared_dependencies.lmx:243` | F | return: -1 | — | — |
| `docs/spec/patterns/examples/perl_comparison/library_comparisons/shared_dependencies.lmx:257` | F | return: size | — | — |
| `docs/spec/patterns/examples/perl_comparison/library_comparisons/shared_dependencies.lmx:272` | F | return: out | — | — |
| `docs/spec/patterns/examples/perl_comparison/library_comparisons/shared_dependencies.lmx:302` | F | return: total | — | — |
| `docs/spec/patterns/examples/perl_comparison/library_comparisons/shared_dependencies.lmx:360` | F | return: FxSourcePolicy\make(operation; FxIndices\make(k; n - k); FxIndices\make(0; k); captured; (copy(()))) | — | — |
| `docs/spec/patterns/examples/perl_comparison/library_comparisons/shared_dependencies.lmx:370` | F | return: FxApply\apply(projection; FxOne\make(value)) | — | — |
| `docs/spec/patterns/examples/perl_comparison/library_comparisons/shared_dependencies.lmx:458` | F | return: end - begin | — | — |
| `docs/spec/patterns/examples/perl_comparison/library_comparisons/shared_dependencies.lmx:491` | F | return: out | — | — |
| `docs/spec/patterns/examples/perl_comparison/library_comparisons/shared_dependencies.lmx:538` | F | return: out | — | — |
| `docs/spec/patterns/examples/perl_comparison/library_comparisons/shared_dependencies.lmx:560` | F | return: matched | — | — |
| `docs/spec/patterns/examples/perl_comparison/library_comparisons/shared_dependencies.lmx:585` | F | return: \value | — | — |
| `docs/spec/patterns/examples/perl_comparison/library_comparisons/shared_dependencies.lmx:633` | F | return: out | — | — |
| `docs/spec/patterns/examples/perl_comparison/library_comparisons/shared_dependencies.lmx:646` | F | return: base + extra | — | — |
| `docs/spec/patterns/examples/perl_comparison/library_comparisons/shared_dependencies.lmx:692` | F | return: -1 | — | — |
| `docs/spec/patterns/examples/perl_comparison/library_comparisons/shared_dependencies.lmx:716` | F | return: FxSeqSlice\slice(source := values; begin := start; end := start + count) | — | — |
| `docs/spec/patterns/examples/perl_comparison/library_comparisons/shared_dependencies.lmx:806` | F | return: out | — | — |
| `docs/spec/patterns/examples/perl_comparison/library_comparisons/shared_dependencies.lmx:833` | F | return: count | — | — |
| `docs/spec/patterns/examples/perl_comparison/library_comparisons/shared_dependencies.lmx:849` | F | return: FxSeqConcat\concat(FxStdReplicate\replicate(items; count)) | — | — |
| `docs/spec/patterns/examples/perl_comparison/library_comparisons/shared_dependencies.lmx:894` | F | return: out | — | — |
| `docs/spec/patterns/examples/perl_comparison/library_comparisons/shared_dependencies.lmx:920` | F | return: out | — | — |
| `docs/spec/patterns/examples/perl_comparison/library_comparisons/shared_dependencies.lmx:1107` | F | return: out | — | — |
| `docs/spec/patterns/examples/perl_comparison/library_comparisons/shared_dependencies.lmx:1154` | F | return: \first = \second | — | — |
| `docs/spec/patterns/examples/perl_comparison/library_comparisons/shared_dependencies.lmx:1219` | F | return: FxNone\none() | — | — |
| `docs/spec/patterns/examples/perl_comparison/library_comparisons/shared_dependencies.lmx:1297` | F | return: heldPosition + count | — | — |
| `docs/spec/patterns/examples/perl_comparison/library_comparisons/shared_dependencies.lmx:1323` | F | return: RxLiteral\literal(value := value) | — | — |
| `docs/spec/patterns/examples/perl_comparison/library_comparisons/shared_dependencies.lmx:1333` | F | return: value | — | — |
| `docs/spec/patterns/examples/perl_comparison/library_comparisons/shared_dependencies.lmx:1430` | F | return: FxSome\some(value := RxCandidateMake\make(end; heldState\captures)) | — | — |
| `docs/spec/patterns/examples/perl_comparison/library_comparisons/shared_dependencies.lmx:1493` | F | return: FxNone\none() | — | — |
| `docs/spec/patterns/examples/perl_comparison/library_comparisons/shared_dependencies.lmx:1512` | F | return: position + count | — | — |
| `docs/spec/patterns/examples/perl_comparison/library_comparisons/shared_dependencies.lmx:1744` | F | return: FxSeqRead\read(units; 0) | — | — |
| `docs/spec/patterns/examples/perl_comparison/library_comparisons/shared_dependencies.lmx:1756` | F | return: FxSeqSlice\slice(text\source; text\byteOffsets[begin]; text\byteOffsets[end]) | — | — |
| `docs/spec/patterns/examples/perl_comparison/library_comparisons/source/lmx/PI01.lmx:19` | F | return: result | — | — |
| `docs/spec/patterns/examples/perl_comparison/library_comparisons/source/lmx/PI01.lmx:67` | F | return: accumulator | — | — |
| `docs/spec/patterns/examples/perl_comparison/library_comparisons/source/lmx/PI01.lmx:94` | F | return: result | — | — |
| `docs/spec/patterns/examples/perl_comparison/library_comparisons/source/lmx/PI01.lmx:115` | F | return: 0 | — | — |
| `docs/spec/patterns/examples/perl_comparison/library_comparisons/source/lmx/PI01.lmx:136` | F | return: 1 | — | — |
| `docs/spec/patterns/examples/perl_comparison/library_comparisons/source/lmx/PI01.lmx:166` | F | return: out | — | — |
| `docs/spec/patterns/examples/perl_comparison/library_comparisons/source/lmx/PI02.lmx:20` | F | return: checked | — | — |
| `docs/spec/patterns/examples/perl_comparison/library_comparisons/source/lmx/PI02.lmx:36` | F | return: out | — | — |
| `docs/spec/patterns/examples/perl_comparison/library_comparisons/source/lmx/PI02.lmx:62` | F | return: out | — | — |
| `docs/spec/patterns/examples/perl_comparison/library_comparisons/source/lmx/PI02.lmx:124` | F | return: target | — | — |
| `docs/spec/patterns/examples/perl_comparison/library_comparisons/source/lmx/PI04.lmx:43` | F | return: result | — | — |
| `docs/spec/patterns/examples/perl_comparison/library_comparisons/source/lmx/PI06.lmx:18` | F | return: FxApply\apply(useResource; FxAppend\append(resourceArgs; callArguments)) | — | — |
| `docs/spec/patterns/examples/perl_comparison/library_comparisons/source/lmx/PI07.lmx:79` | F | return: RxPatternFactory\make(@RxSequenceOpen\open; config) | — | — |
| `docs/spec/patterns/examples/perl_comparison/library_comparisons/source/lmx/PI07.lmx:111` | F | return: RxPatternFactory\make(@RxRepeatOpen\open; config) | — | — |
| `docs/spec/patterns/examples/perl_comparison/library_comparisons/source/lmx/PI07.lmx:165` | F | return: RxRepeated\repeated(pattern := left; maximum := right) | — | — |
| `docs/spec/patterns/examples/perl_comparison/library_comparisons/source/lmx/PI07.lmx:193` | F | return: FxNone\none() | — | — |
| `docs/spec/patterns/examples/perl_comparison/source/lmx/P20.lm3:9` | F | return: captureValue(parsed\value; "word") | — | — |
| `docs/spec/patterns/examples/perl_comparison/source/lmx/procedural/P01.lm3:14` | F | return: (out; total) | — | — |
| `docs/spec/patterns/examples/perl_comparison/source/lmx/procedural/P02.lm3:14` | F | return: (out; total) | — | — |
| `docs/spec/patterns/examples/perl_comparison/source/lmx/procedural/P03.lm3:11` | F | return: (total; total < 0) | — | — |
| `docs/spec/patterns/examples/perl_comparison/source/lmx/procedural/P04.lm3:15` | F | return: out | — | — |
| `docs/spec/patterns/examples/perl_comparison/source/lmx/procedural/P05.lm3:19` | F | return: (negative; below) | — | — |
| `docs/spec/patterns/examples/perl_comparison/source/lmx/procedural/P06.lm3:13` | F | return: out | — | — |
| `docs/spec/patterns/examples/perl_comparison/source/lmx/procedural/P07.lm3:38` | F | return: (items; removed) | — | — |
| `docs/spec/patterns/examples/perl_comparison/source/lmx/procedural/P09.lm3:15` | F | return: (out; length(items) - length(out)) | — | — |
| `docs/spec/patterns/examples/perl_comparison/source/lmx/procedural/P10.lm3:18` | F | return: out | — | — |
| `docs/spec/patterns/examples/perl_comparison/source/lmx/procedural/P11.lm3:22` | F | return: out | — | — |
| `docs/spec/patterns/examples/perl_comparison/source/lmx/procedural/P13.lm3:41` | F | return: (out; sizes) | — | — |
| `docs/spec/patterns/examples/perl_comparison/source/lmx/procedural/P15.lm3:13` | F | return: 1 | — | — |
| `docs/spec/patterns/examples/perl_comparison/source/lmx/procedural/P15.lm3:28` | F | return: (out; length(items) - length(out)) | — | — |
| `docs/spec/patterns/examples/perl_comparison/source/lmx/procedural/P16.lm3:28` | F | return: (1; key; value) | — | — |
| `docs/spec/patterns/examples/perl_comparison/source/lmx/procedural/P20.lm3:15` | F | return: 1 | — | — |
| `docs/spec/patterns/examples/perl_comparison/source/lmx/procedural/P20.lm3:36` | F | return: (out; length(lines) - length(out)) | — | — |
| `docs/spec/patterns/examples/perl_comparison/source/lmx/procedural/P21.lm3:21` | F | return: out | — | — |
| `docs/spec/patterns/examples/perl_comparison/source/lmx/procedural/P24.lm3:45` | F | return: Trace\Action\use(resource) | — | — |
| `docs/spec/reviews/2026-12-02-drafts/DOCS_DRAFTS.md:192` | C | явный cutter закрывает вложенный `lib\f` перед соседним `evenStep`. | — | — |
| `docs/spec/tools/register_expression_slices_examples.lm2:1176` | F | return: text | — | — |
| `docs/spec/tools/register_expression_slices_examples.lm2:1228` | F | return: 0 | — | — |
| `from_coder.md:225` | AB | «…» `LMX_blog/2026-12-04-structural-close-and-expression.md`, раздел «Трейлеры и скобки вокруг аргументов `cast`»): «…» | — | — |
| `from_coder.md:227` | AC~ | «…» `l2_frontend_emit.lm2` снимается по правилу автора о трейлерах; патч пересобирается на новом HEAD (в нём был «…» | — | — |
| `from_coder.md:976` | D | 17. Уроки ночи: закрытия `---`/`end:` только при подъёме больше чем на один уровень; сравнивать строку диагности «…» | — | — |
| `from_fable.md:285` | D~ | пределов; закрыватель `---` только при спуске на два уровня; новых `end:` нет; пустых строк внутри блоков нет. | — | — |
| `html/LMX_grammar.en.md:15` | B,H | «…» result contract. In CODE, it performs the return from the enclosing callable. A written `end` receives its opti «…» | html/LMX_grammar.ru.md (нет совпадения у якоря «parser-semantic-boundary») | — |
| `html/LMX_grammar.en.md:25` | F | return: 0 | — | — |
| `html/LMX_grammar.en.md:28` | B,H | Both branches continue to `return: 0` in the enclosing method. A headed Structure in CODE calls its target; the «…» | html/LMX_grammar.ru.md (нет совпадения у якоря «parser-semantic-boundary») | — |
| `html/LMX_grammar.en.md:36` | F-low | end: heading | — | — |
| `html/LMX_grammar.en.md:59` | F-low | --- | — | — |
| `html/LMX_grammar.en.md:67` | F-low | end: dataset | — | — |
| `html/LMX_grammar.en.md:93` | F-low | --- {end: blue} | — | — |
| `html/LMX_grammar.en.md:102` | F-low | end: dataset | — | — |
| `html/LMX_grammar.en.md:258` | C,H | A larger raw passage is enclosed by two pure lines containing the same number N of `=` characters, where 3 ≤ «…» | html/LMX_grammar.ru.md (нет совпадения у якоря «block-text») | — |
| `html/LMX_grammar.en.md:429` | A | <a id="trailers"></a> | html/LMX_grammar.ru.md:429 | — |
| `html/LMX_grammar.en.md:457` | F-low | --- | — | — |
| `html/LMX_grammar.en.md:460` | F-low | --- | — | — |
| `html/LMX_grammar.en.md:468` | G+ | #### 2.6.2 Optional semantic end | html/LMX_grammar.ru.md:468 | — |
| `html/LMX_grammar.en.md:470` | D+ | A written `end: head` is an ordinary Frame at its source level. Its optional completion role belongs to the sema «…» | html/LMX_grammar.ru.md:470 | — |
| `html/LMX_grammar.en.md:477` | F-low | end: Point | — | — |
| `html/LMX_grammar.en.md:485` | G | #### 2.6.3 Return in DATA and CODE | html/LMX_grammar.ru.md:468 | — |
| `html/LMX_grammar.en.md:497` | B,H | «…» has the result-description role there. A return after a call, if or else at the same body level acts in the «…» | html/LMX_grammar.ru.md (нет совпадения у якоря «close») | — |
| `html/LMX_grammar.en.md:499` | E~,H | `until: condition` is an ordinary form whose postcondition-loop meaning is supplied by its consuming semantic «…» | html/LMX_grammar.ru.md (нет совпадения у якоря «close») | — |
| `html/LMX_grammar.en.md:557` | D | «…» is parsed as a separate document. In `{end: blue}`, the parser retains a separate Structure headed by `end` «…» | html/LMX_grammar.ru.md:557 | — |
| `html/LMX_grammar.en.md:574` | D | «…» mark with head `color` and value `red`. `{end: red}` closes the latest active mark with value `red`, regardless «…» | html/LMX_grammar.ru.md:574 | — |
| `html/LMX_grammar.en.md:584` | D | «…» braces; an outer Structure closes under the `end: head` rule. | html/LMX_grammar.ru.md:574 | — |
| `html/LMX_grammar.en.md:942` | F-low | end: Record | — | — |
| `html/LMX_grammar.en.md:948` | C,H | «…» each path, the square region and `x` form one step. | html/LMX_grammar.ru.md (нет совпадения у якоря «field-paths-and-updates») | — |
| `html/LMX_grammar.en.md:1051` | F-low | end: doc | — | — |
| `html/LMX_grammar.en.md:1300` | A~,H | // Physical newline is not a short-form trailer; after newline, the next | html/LMX_grammar.ru.md (нет совпадения у якоря «ebnf») | — |
| `html/LMX_grammar.en.md:1336` | A,H | // trailer by itself; the following source level determines continuation | html/LMX_grammar.ru.md (нет совпадения у якоря «ebnf») | — |
| `html/LMX_grammar.ru.md:25` | F | return: 0 | — | — |
| `html/LMX_grammar.ru.md:36` | F-low | end: heading | — | — |
| `html/LMX_grammar.ru.md:59` | F-low | --- | — | — |
| `html/LMX_grammar.ru.md:67` | F-low | end: dataset | — | — |
| `html/LMX_grammar.ru.md:93` | F-low | --- {end: blue} | — | — |
| `html/LMX_grammar.ru.md:102` | F-low | end: dataset | — | — |
| `html/LMX_grammar.ru.md:429` | A | <a id="trailers"></a> | html/LMX_grammar.en.md:429 | — |
| `html/LMX_grammar.ru.md:457` | F-low | --- | — | — |
| `html/LMX_grammar.ru.md:460` | F-low | --- | — | — |
| `html/LMX_grammar.ru.md:468` | G+ | #### 2.6.2 Необязательный семантический end | html/LMX_grammar.en.md:468 | — |
| `html/LMX_grammar.ru.md:470` | D+ | Запись `end: head` — обычный Frame на своём уровне исходника. Его необязательная роль завершения принадлежит «…» | html/LMX_grammar.en.md:470 | — |
| `html/LMX_grammar.ru.md:477` | F-low | end: Point | — | — |
| `html/LMX_grammar.ru.md:481` | D | «…» же вложенность валидна при пропуске поля end: само снижение отступа завершает промежуточные блоки и в DATA, «…» | html/LMX_grammar.en.md:470 | — |
| `html/LMX_grammar.ru.md:485` | G | #### 2.6.3 Return в DATA и CODE | html/LMX_grammar.en.md:468 | — |
| `html/LMX_grammar.ru.md:557` | D | «…» разбирается как самостоятельный документ. В `{end: blue}` парсер сохраняет отдельную структуру с головой `end` «…» | html/LMX_grammar.en.md:557 | — |
| `html/LMX_grammar.ru.md:574` | D | «…» с головой `color` и значением `red`. `{end: red}` закрывает последнюю активную метку со значением `red` независ «…» | html/LMX_grammar.en.md:574 | — |
| `html/LMX_grammar.ru.md:584` | D | «…» внешняя структура закрывается по правилу `end: head`. | html/LMX_grammar.en.md:574 | — |
| `html/LMX_grammar.ru.md:942` | F-low | end: Record | — | — |
| `html/LMX_grammar.ru.md:1051` | F-low | end: doc | — | — |
| `html/LMX_semantics.en.md:1107` | F-low | --- | — | — |
| `html/LMX_semantics.en.md:1163` | B,H | In CODE, a return at the same body level as `if` and `else` is the next statement of the enclosing method. Both «…» | html/LMX_semantics.ru.md (нет совпадения у якоря «completion-semantics») | — |
| `html/LMX_semantics.en.md:1171` | F | return: 0 | — | — |
| `html/LMX_semantics.en.md:1174` | B,H | «…» declarations belong to DATA. The following sibling return therefore acts in the enclosing callable. In DATA, «…» | html/LMX_semantics.ru.md (нет совпадения у якоря «completion-semantics») | — |
| `html/LMX_semantics.en.md:1176` | D+ | «…» semantic handler interprets an optional `end: head` against the complete head, source position and applicable «…» | html/LMX_semantics.ru.md:1176 | — |
| `html/LMX_semantics.en.md:1214` | F | return: -1 | — | — |
| `html/LMX_semantics.en.md:1613` | F | return: value | — | — |
| `html/LMX_semantics.en.md:1623` | F-low | --- | — | — |
| `html/LMX_semantics.en.md:1625` | F-low | --- | — | — |
| `html/LMX_semantics.en.md:1629` | F-low | --- | — | — |
| `html/LMX_semantics.en.md:1895` | B~,H | `typeof` and `sys\typeof` return a TypeRef, a reference to the shared immutable system description of the comple «…» | html/LMX_semantics.ru.md (нет совпадения у якоря «get-type-descriptor») | — |
| `html/LMX_semantics.en.md:2545` | F-low | end: Priorities | — | — |
| `html/LMX_semantics.en.md:2763` | D | «…» the latest still-active explicit entry. `{end: red}` closes the latest active entry whose close value is red, «…» | html/LMX_semantics.ru.md:2763 | — |
| `html/LMX_semantics.ru.md:1107` | F-low | --- | — | — |
| `html/LMX_semantics.ru.md:1171` | F | return: 0 | — | — |
| `html/LMX_semantics.ru.md:1176` | D+ | Семантический обработчик толкует необязательный `end: head` по полной голове, исходной позиции и применимому «…» | html/LMX_semantics.en.md:1176 | — |
| `html/LMX_semantics.ru.md:1214` | F | return: -1 | — | — |
| `html/LMX_semantics.ru.md:1613` | F | return: value | — | — |
| `html/LMX_semantics.ru.md:1623` | F-low | --- | — | — |
| `html/LMX_semantics.ru.md:1625` | F-low | --- | — | — |
| `html/LMX_semantics.ru.md:1629` | F-low | --- | — | — |
| `html/LMX_semantics.ru.md:2545` | F-low | end: Priorities | — | — |
| `html/LMX_semantics.ru.md:2763` | D | «…» последнюю ещё активную явную запись. `{end: red}` закрывает последнюю активную запись со значением закрытия «…» | html/LMX_semantics.en.md:2763 | — |
| `html/LMX_semantics_guide.en.md:192` | B,H | «…» headed form in CODE calls its target, so a return following that call at the same body level acts in the enclos «…» | html/LMX_semantics_guide.ru.md (нет совпадения у якоря «source-level-completion») | — |
| `html/LMX_semantics_guide.en.md:214` | A~ | «…» last ordinary block without an additional trailer. [Structural boundaries and nesting levels](LMX_grammar.en.md «…» | html/LMX_semantics_guide.ru.md:214 | — |
| `html/LMX_semantics_guide.en.md:707` | F-low | end: if | — | — |
| `html/LMX_semantics_guide.en.md:785` | F-low | --- | — | — |
| `html/LMX_semantics_guide.en.md:1086` | F-low | end: const | — | — |
| `html/LMX_semantics_guide.ru.md:214` | A~ | «…» последний обычный блок без дополнительного трейлера. [Структурные границы и уровни вложенности](LMX_grammar.ru. «…» | html/LMX_semantics_guide.en.md:214 | — |
| `html/LMX_semantics_guide.ru.md:707` | F-low | end: if | — | — |
| `html/LMX_semantics_guide.ru.md:785` | F-low | --- | — | — |
| `html/LMX_semantics_guide.ru.md:1086` | F-low | end: const | — | — |
| `html/introduction.en.md:13` | C,H | **Two levels of abstraction and hybrid execution.** The language combines two subsets: | html/introduction.ru.md (нет совпадения у якоря «—») | — |
| `html/operators/basic.en.md:127` | D,H | \| `end: head` \| Named closure by the Structure's head, for example `end: dataset` or `end: []`. \| | html/operators/basic.ru.md (нет совпадения у якоря «—») | — |
| `html/operators/basic.ru.md:127` | AGD,H | \| `end: head` \| Именованное закрытие по голове структуры; например `end: dataset` или `end: []`. \| | html/operators/basic.en.md (нет совпадения у якоря «—») | — |
| `html/operators/code-jit.en.md:32` | B,H | Branches are bound to labels or addresses; return completes a generated call. | html/operators/code-jit.ru.md (нет совпадения у якоря «purpose-instructions») | — |
| `html/operators/code-jit.en.md:121` | B,H | Branches are bound to labels or addresses; return completes a generated call. | html/operators/code-jit.ru.md (нет совпадения у якоря «purpose-flow») | — |
| `html/operators/document-hdf5.en.md:42` | C,H | «…» offset/length sequences; maxseq/maxelmts bounds one step. \| | html/operators/document-hdf5.ru.md (нет совпадения у якоря «purpose-dataspaces») | — |
| `html/operators/hash.en.md:149` | C,H | - [`hash\md5`](../../docs/core_catalog/bindings/hash.lm2#L73) — MD5 in one step | html/operators/hash.ru.md (нет совпадения у якоря «purpose-hashes») | — |
| `html/operators/image--animation.en.md:165` | A,H | Create a 16 by 16 GIF, append a frame, finalize it and check GIF89a header dimensions and trailer. | html/operators/image--animation.ru.md (нет совпадения у якоря «example-capi_004a3b6330597532») | — |
| `html/operators/image-gpu--drawing-01.en.md:32` | F | return: full | — | — |
| `html/operators/image-gpu--drawing-01.en.md:137` | C,H | «…» framebuffer states; event receives an extension completion marker. \| | html/operators/image-gpu--drawing-01.ru.md (нет совпадения у якоря «family-drawing-geometry») | — |
| `html/operators/image-gpu--drawing-01.ru.md:32` | F | return: full | — | — |
| `html/operators/image-gpu--synchronization.en.md:38` | C,H | «…» ranges in bytes and output storage for a completion marker. \| | html/operators/image-gpu--synchronization.ru.md (нет совпадения у якоря «family-synchronization-fence») | — |
| `html/operators/math-linear--bounds.en.md:41` | C,H | «…» `aabb1`, `aabb2` \| An AABB is specified by two corners: minimum and maximum, each with two or three coordinates «…» | html/operators/math-linear--bounds.ru.md (нет совпадения у якоря «family-boxes») | — |
| `html/operators/math.en.md:45` | F-low | --- | — | — |
| `html/operators/math.ru.md:45` | F-low | --- | — | — |
| `html/operators/net--http-transfer.en.md:76` | A | - [`net\Wcurl_easy_setopt_err_trailer_cb`](../../docs/core_catalog/bindings/net.lm2#L2491) | html/operators/net--http-transfer.ru.md:76 | — |
| `html/operators/net--http-transfer.ru.md:76` | A | - [`net\Wcurl_easy_setopt_err_trailer_cb`](../../docs/core_catalog/bindings/net.lm2#L2491) | html/operators/net--http-transfer.en.md:76 | — |
| `html/operators/net--sockets.en.md:191` | A+,H | «…» socket, along with optional headers and trailers | html/operators/net--sockets.ru.md (нет совпадения у якоря «example-capi_5d416440fd4f8901») | — |
| `html/operators/net-discovery.ru.md:153` | C,H | `sock` — mDNS socket, который требуется закрыть. | html/operators/net-discovery.en.md (нет совпадения у якоря «example-capi_37a84d2fbf02d1ca») | — |
| `html/operators/net-tls.en.md:240` | C,H | «…» handshake/renegotiation progress. Handshake_step performs one step and is_handshake_over checks completion. «…» | html/operators/net-tls.ru.md (нет совпадения у якоря «purpose-handshake») | — |
| `html/operators/os-path.en.md:35` | B,H | «…» including room for NUL. The change functions return the full required length excluding NUL even when truncated; «…» | html/operators/os-path.ru.md (нет совпадения у якоря «purpose-parts») | — |
| `html/operators/os-path.en.md:65` | B,H | «…» byte capacity including room for NUL. The return value is the complete result length excluding NUL; compare «…» | html/operators/os-path.ru.md (нет совпадения у якоря «purpose-compose») | — |
| `lmx-dev/bootstrap/README.md:108` | D+ | и отдельная семантическая обработка необязательного `end: head`. | — | — |
| `lmx-dev/bootstrap/README.md:125` | A | В CODE `return` выполняется на своём написанном месте; в DATA он описывает результат. Роли trailer | — | — |
| `lmx-dev/bootstrap/README.md:137` | F | return: 0 | — | — |
| `lmx-dev/bootstrap/README.md:145` | D+ | Необязательный обработчик `end: head` в компилируемом CODE сверяет написанную голову предыдущего | — | — |
| `lmx-dev/bootstrap/README.md:147` | D~ | Непотребляемый DATA Frame `end: missing` сохраняется без поиска закрываемого объекта. Полный MIX | — | — |
| `lmx-dev/bootstrap/README.md:201` | F-low | end: layout | — | — |
| `lmx-dev/bootstrap/VERIFICATION.md:8` | AB~+ | закрывающие формы не обязательны ни в DATA, ни в CODE; `return` больше не trailer; `end` остаётся | — | — |
| `lmx-dev/bootstrap/VERIFICATION.md:22` | AB~+ | «…» DATA/CODE, entry, вызовы, отсутствие return-trailer, необязательный end \| | — | — |
| `lmx-dev/bootstrap/VERIFICATION.md:36` | A~ | переход через несколько уровней без `---`, `end` или trailer также принят; нативная проба | — | — |
| `lmx-dev/bootstrap/VERIFICATION.md:41` | AB~ | - **Return не trailer.** [return_scope.lm2](tests/fixtures/return_scope.lm2) получает `49` через | — | — |
| `lmx-dev/bootstrap/VERIFICATION.md:63` | D+ | `end: if` в CODE принимается отдельным обработчиком; неверная голова отвергается семантически, | — | — |
| `lmx-dev/redesign/fable/bootstrap-probe/REPORT.md:68` | BC~ | «…» one step unless a tail cutter is used`. `return:` закрывает метод, но не объемлющие | — | — |
| `lmx-dev/redesign/haiku/FIRST-BUILD-FORMS.md:164` | C | ### 16. Резцы `---` и `end: head` | — | — |
| `lmx-dev/redesign/haiku/FIRST-BUILD-FORMS.md:167` | AGD | - trailer end: head — `html/LMX_grammar.en.md:440` (раздел: 2.6.2 Closing by head): «The trailer `end: head` «…» | — | — |
| `lmx-dev/redesign/haiku/FIRST-BUILD-FORMS.md:168` | AG | - раздел trailers — `html/LMX_grammar.en.md:400` (раздел: 2.6 Trailers: completing Structures): «A **trailer** «…» | — | — |
| `lmx-dev/redesign/haiku/FIRST-BUILD-FORMS.md:172` | C | «…» 2.4 One tree, two vertical notations): «\| Decrease by more than one \| Requires an admitted completion marker «…» | — | — |
| `lmx-dev/redesign/haiku/FIRST-BUILD-FORMS.md:202` | GD~ | «…» — `html/LMX_grammar.en.md:464` (раздел: 2.6.2 Closing by head): «`Name :: description` contains no Frame headed «…» | — | — |
| `lmx-dev/redesign/haiku/FIRST-BUILD-FORMS.md:240` | A | - Журнал (якорь `cast-and-trailers`, строка 108): `LMX_blog/2026-12-04-structural-close-and-expression.md:117`: «…» | — | — |
| `lmx-dev/redesign/haiku/FIRST-BUILD-FORMS.md:242` | A~ | «…» ([журнал](LMX_blog/2026-12-04-structural-close-and-expression.md#cast-and-trailers)): «в cast: (arg1) (arg2) «…» | — | — |
| `lmx-dev/redesign/haiku/PLAN-RENAME-INVENTORY.md:82` | I~ | \| `tools/lmx_dev/spec.py:76–97` (метод `SpecIndex.refresh`) и `tools/lmx_dev/catalogue.json:35` \| план берётся «…» | — | — |
| `lmx-dev/redesign/haiku/PLAN-V3-INVENTORY.md:328` | A | «…» 3789 \| 3241 (one-graph-plan) \| открытия \| «Терминальный `return` (sonnet, 2026-11-17): построитель читает `retu «…» | — | — |
| `lmx-dev/redesign/haiku/PLAN-V3-INVENTORY.md:410` | D~ | «…» закрытием \| «верное дерево по отступам, а `end: Point` оставляет записью с головой `end`, не закрытием).» \| | — | — |
| `lmx-dev/redesign/opus/HANDOVER-CHECKS.md:14` | I | \| `tools/lmx_dev/native/verify.py build2/lmx_dev/native/lmx-dev.exe` \| rc 0: `Live config: 623 spec lookups, «…» | — | — |
| `next_core_tasks_v3_checklist.md:288` | A | - [x] Терминальный `return` на уровне открытия именованной исполняемой Structure | — | — |
| `next_core_tasks_v3_checklist.md:289` | A | ([грамматика, §17](docs/spec/LMX_grammar.ru.md#close)) построитель чистого графа читает как трейлер и дописывает | — | — |
| `optimization_design_from_fable.md:847` | A~ | статуса (`trailer_throws`, `m_provider` S8.1 — это объявленные ABI-контракты, не вывод). | — | — |
| `optimization_proposal_from_opus.md:106` | A | `trailer_throws`, `m_provider`; :5839 — проверка, что machine-методы | — | — |
| `plan_critical_graph_bug_critical_pointer_to_struct_bug_fix.md:239` | A | `l2_rw_stmt_content`; его прямые дети и trailer проходят общий | — | — |
| `plan_critical_graph_bug_critical_pointer_to_struct_bug_fix.md:433` | A | Следующий bounded-срез оригинального namespace-trailer — GREEN15: | — | — |
| `plan_critical_graph_bug_critical_pointer_to_struct_bug_fix.md:695` | AB~ | «…» уровень отступа закрывается автоматически; trailer закрывает требуемую вложенность в разрешённой позиции; внутр «…» | — | — |
| `provenance/grammar-level-audit-20261006.md:41` | A | - [One-step cuts and scoped terminal return](https://gitlab.com/michael0xf/lmx/-/blob/b5ba91964caae3f48d49cb65f5c9fad8e255e1f6/LMX_blog/2026-10-02 «…» | — | — |
| `provenance/grammar-level-audit-20261006.md:50` | C | «…» the same tree; a first deeper column is one step. \| §15, first subsection; §14 \| | — | — |
| `provenance/grammar-level-audit-20261006.md:52` | A~ | «…» Structure; a newline separator alone is not a trailer; an inline/vertical transition retains its Structure boun «…» | — | — |
| `provenance/grammar-level-audit-20261006.md:54` | C~ | «…» larger decreases require an admitted tail cutter; names do not require explicit `end:`. \| §15, transition table «…» | — | — |
| `provenance/grammar-level-audit-20261006.md:55` | A~ | \| §4.5, 3391–3424 \| Head/body/trailer is an envelope; trailer means completion, not a mandatory token; a marker «…» | — | — |
| `provenance/grammar-level-audit-20261006.md:58` | C~ | «…» retain their context across newlines; tail cutters do not replace matching brackets; Mix uses its own local «…» | — | — |
| `provenance/grammar-level-audit-20261006.md:60` | A~ | «…» author's scoped-return clarification \| A terminal return is admitted at its executable definition's level, not «…» | — | — |
| `provenance/grammar-level-audit-20261006.md:78` | C | P0 error 13 at 2:5, “source level increase must be one step”. The old | — | — |
| `provenance/grammar-level-audit-20261006.md:81` | C~ | is not a general multi-level tail cutter. The extraction source at | — | — |
| `provenance/grammar-level-audit-20261006.md:83` | A | position; the author also confirmed multi-level admitted trailers. The | — | — |
| `provenance/grammar-level-audit-20261006.md:85` | A | 3. The working old close-instruction file calls comma a short-form trailer, | — | — |
| `provenance/grammar-level-audit-20261006.md:90` | C | ordinary decreases need an admitted cutter. It is historical evidence, | — | — |
| `provenance/grammar.json:157` | C~ | «…» larger raw passage is enclosed by two pure lines containing the same number N of `=` characters, where 3 ≤ N «…» | — | — |
| `provenance/grammar.json:303` | AD~ | «…» соответствующая закрывающая скобка. `end:` и терминальные закрытия не заменяют недостающие `)`/`]`.\n\nСтроки «…» | — | — |
| `provenance/grammar.json:307` | ACD~ | «…» to the opener level. `end:` and terminal closers do not replace missing `)`/`]`.\n\nDeeper lines and dots insid «…» | — | — |
| `provenance/grammar.json:327` | ABCD~ | «…» «голова — основная Structure тела — trailer» описывает открытие, содержимое и завершение. Trailer — событие «…» | — | — |
| `provenance/grammar.json:331` | ACD~ | «…» “head — primary body Structure — trailer” envelope describes opening, contents, and completion. A trailer is «…» | — | — |
| `provenance/grammar.json:344` | A | «…» # trailer of previous + head of next anonymous Structure\n    . . body2 «…» | — | — |
| `provenance/grammar.json:353` | A~ | «…» K − 1, допустимого именованного/терминального закрытия, полной границы по пустой строке или EOF. Пустая строка «…» | — | — |
| `provenance/grammar.json:376` | AG | "title": "Закрытие по голове и терминальные формы", | — | — |
| `provenance/grammar.json:377` | AGDE~ | «…» EOF. Голое `end` и `end <head>` трейлера не образуют.\n\n`return`, `return: value`, `until: condition` являются «…» | — | — |
| `provenance/grammar.json:380` | AG | "title": "Closing by head and terminal forms", | — | — |
| `provenance/grammar.json:381` | ACDE~ | «…» and `end <head>` do not form a trailer.\n\n`return`, `return: value`, and `until: condition` are terminal-form «…» | — | — |
| `provenance/grammar.json:428` | D~ | «…» как самостоятельный документ. В `{end: blue}` парсер сохраняет отдельную структуру с головой `end` и полем `blu «…» | — | — |
| `provenance/grammar.json:432` | D~ | «…» parsed as a separate document. In `{end: blue}`, the parser retains a separate Structure headed by `end` with «…» | — | — |
| `provenance/grammar.json:452` | D~ | «…» последнюю активную явную метку, `{end: name}` — последнюю активную метку с таким значением закрытия независимо «…» | — | — |
| `provenance/grammar.json:456` | D~ | «…» latest active explicit mark; `{end: name}` closes the latest active mark with that close value regardless of «…» | — | — |
| `provenance/grammar.json:532` | AC~ | «…» ни завершающая пустая строка, ни трейлер, и один финальный LF не обязан рассматриваться как пустая строка. Неза «…» | — | — |
| `provenance/grammar.json:536` | AC~ | «…» closure. No final blank line or trailer is required, and one final LF need not be treated as a blank line. Uncl «…» | — | — |
| `provenance/grammar.json:573` | C~ | «…» root termination and explicit tail cutters. A reference sequence is\nalready a Structure; it needs no additiona «…» | — | — |
| `provenance/grammar.json:647` | AD~ | «…» ]\n                          \| named_trailer [ comment_body ]\n                          \| comment_body\n «…» | — | — |
| `provenance/grammar.json:651` | AD~ | «…» ]\n                          \| named_trailer [ comment_body ]\n                          \| comment_body\n «…» | — | — |
| `provenance/grammar.json:660` | AG~ | «…» изменения уровня, пустая строка, EOF и закрытие по голове сохраняют свои причины завершения. Это описание храни «…» | — | — |
| `provenance/grammar.json:664` | A~ | «…» ::= Frame(Head, BodyStructure, FrameTrailer)\n\n    Head\n        ::= BareIdentifier\n         \|  ExactIdentifi «…» | — | — |
| `provenance/parser-tests.json:1405` | A | "path": "tests/parser/imported/01-old-worked/tests/invalid_dash_fence_trailer_word.lmx", | — | — |
| `provenance/parser-tests.json:1406` | A | "original_path": "tests/invalid_dash_fence_trailer_word.lmx", | — | — |
| `provenance/parser-tests.json:1414` | A | "path": "tests/invalid_dash_fence_trailer_word.lmx" | — | — |
| `provenance/parser-tests.json:1419` | A | "path": "tests/invalid_dash_fence_trailer_word.lmx" | — | — |
| `provenance/parser-tests.json:1424` | A | "path": "tests/invalid_dash_fence_trailer_word.lmx" | — | — |
| `provenance/parser-tests.json:1429` | A | "path": "tests/invalid_dash_fence_trailer_word.lmx" | — | — |
| `provenance/parser-tests.json:2101` | C | "path": "tests/parser/imported/01-old-worked/tests/invalid_tail_cutter_does_not_close_parenthesis.lmx", | — | — |
| `provenance/parser-tests.json:2102` | C | "original_path": "tests/invalid_tail_cutter_does_not_close_parenthesis.lmx", | — | — |
| `provenance/parser-tests.json:2110` | C | "path": "tests/invalid_tail_cutter_does_not_close_parenthesis.lmx" | — | — |
| `provenance/parser-tests.json:2115` | C | "path": "tests/invalid_tail_cutter_does_not_close_parenthesis.lmx" | — | — |
| `provenance/parser-tests.json:2120` | C | "path": "tests/invalid_tail_cutter_does_not_close_parenthesis.lmx" | — | — |
| `provenance/parser-tests.json:2125` | C | "path": "tests/invalid_tail_cutter_does_not_close_parenthesis.lmx" | — | — |
| `provenance/parser-tests.json:2561` | A | "path": "tests/parser/imported/01-old-worked/tests/p0_tree_contract/F_trailer_word.lmx", | — | — |
| `provenance/parser-tests.json:2562` | A | "original_path": "tests/p0_tree_contract/F_trailer_word.lmx", | — | — |
| `provenance/parser-tests.json:2570` | A | "path": "tests/p0_tree_contract/F_trailer_word.lmx" | — | — |
| `provenance/parser-tests.json:2575` | A | "path": "tests/p0_tree_contract/F_trailer_word.lmx" | — | — |
| `provenance/parser-tests.json:2668` | A | "path": "tests/parser/imported/01-old-worked/tests/p0_tree_contract/return_bare_comment_trailer.err.txt", | — | — |
| `provenance/parser-tests.json:2669` | A | "original_path": "tests/p0_tree_contract/return_bare_comment_trailer.err.txt", | — | — |
| `provenance/parser-tests.json:2677` | A | "path": "tests/p0_tree_contract/return_bare_comment_trailer.err.txt" | — | — |
| `provenance/parser-tests.json:2682` | A | "path": "tests/p0_tree_contract/return_bare_comment_trailer.err.txt" | — | — |
| `provenance/parser-tests.json:2687` | A | "path": "tests/parser/imported/01-old-worked/tests/p0_tree_contract/return_bare_comment_trailer.lmx", | — | — |
| `provenance/parser-tests.json:2688` | A | "original_path": "tests/p0_tree_contract/return_bare_comment_trailer.lmx", | — | — |
| `provenance/parser-tests.json:2696` | A | "path": "tests/p0_tree_contract/return_bare_comment_trailer.lmx" | — | — |
| `provenance/parser-tests.json:2701` | A | "path": "tests/p0_tree_contract/return_bare_comment_trailer.lmx" | — | — |
| `provenance/parser-tests.json:2706` | A | "path": "tests/p0_tree_contract/return_bare_comment_trailer.lmx" | — | — |
| `provenance/parser-tests.json:2712` | A | "path": "tests/parser/imported/01-old-worked/tests/p0_tree_contract/return_bare_comment_trailer.tree.txt", | — | — |
| `provenance/parser-tests.json:2713` | A | "original_path": "tests/p0_tree_contract/return_bare_comment_trailer.tree.txt", | — | — |
| `provenance/parser-tests.json:2721` | A | "path": "tests/p0_tree_contract/return_bare_comment_trailer.tree.txt" | — | — |
| `provenance/parser-tests.json:2726` | A | "path": "tests/p0_tree_contract/return_bare_comment_trailer.tree.txt" | — | — |
| `provenance/parser-tests.json:2732` | A | "path": "tests/parser/imported/01-old-worked/tests/p0_tree_contract/return_bare_trailer.err.txt", | — | — |
| `provenance/parser-tests.json:2733` | A | "original_path": "tests/p0_tree_contract/return_bare_trailer.err.txt", | — | — |
| `provenance/parser-tests.json:2741` | A | "path": "tests/p0_tree_contract/return_bare_trailer.err.txt" | — | — |
| `provenance/parser-tests.json:2746` | A | "path": "tests/p0_tree_contract/return_bare_trailer.err.txt" | — | — |
| `provenance/parser-tests.json:2751` | A | "path": "tests/parser/imported/01-old-worked/tests/p0_tree_contract/return_bare_trailer.lmx", | — | — |
| `provenance/parser-tests.json:2752` | A | "original_path": "tests/p0_tree_contract/return_bare_trailer.lmx", | — | — |
| `provenance/parser-tests.json:2760` | A | "path": "tests/p0_tree_contract/return_bare_trailer.lmx" | — | — |
| `provenance/parser-tests.json:2765` | A | "path": "tests/p0_tree_contract/return_bare_trailer.lmx" | — | — |
| `provenance/parser-tests.json:2770` | A | "path": "tests/p0_tree_contract/return_bare_trailer.lmx" | — | — |
| `provenance/parser-tests.json:2776` | A | "path": "tests/parser/imported/01-old-worked/tests/p0_tree_contract/return_bare_trailer.tree.txt", | — | — |
| `provenance/parser-tests.json:2777` | A | "original_path": "tests/p0_tree_contract/return_bare_trailer.tree.txt", | — | — |
| `provenance/parser-tests.json:2785` | A | "path": "tests/p0_tree_contract/return_bare_trailer.tree.txt" | — | — |
| `provenance/parser-tests.json:2790` | A | "path": "tests/p0_tree_contract/return_bare_trailer.tree.txt" | — | — |
| `provenance/parser-tests.json:2796` | A | "path": "tests/parser/imported/01-old-worked/tests/p0_tree_contract/return_colon_comment_trailer.err.txt", | — | — |
| `provenance/parser-tests.json:2797` | A | "original_path": "tests/p0_tree_contract/return_colon_comment_trailer.err.txt", | — | — |
| `provenance/parser-tests.json:2805` | A | "path": "tests/p0_tree_contract/return_colon_comment_trailer.err.txt" | — | — |
| `provenance/parser-tests.json:2810` | A | "path": "tests/p0_tree_contract/return_colon_comment_trailer.err.txt" | — | — |
| `provenance/parser-tests.json:2815` | A | "path": "tests/parser/imported/01-old-worked/tests/p0_tree_contract/return_colon_comment_trailer.lmx", | — | — |
| `provenance/parser-tests.json:2816` | A | "original_path": "tests/p0_tree_contract/return_colon_comment_trailer.lmx", | — | — |
| `provenance/parser-tests.json:2824` | A | "path": "tests/p0_tree_contract/return_colon_comment_trailer.lmx" | — | — |
| `provenance/parser-tests.json:2829` | A | "path": "tests/p0_tree_contract/return_colon_comment_trailer.lmx" | — | — |
| `provenance/parser-tests.json:2834` | A | "path": "tests/p0_tree_contract/return_colon_comment_trailer.lmx" | — | — |
| `provenance/parser-tests.json:2840` | A | "path": "tests/parser/imported/01-old-worked/tests/p0_tree_contract/return_colon_comment_trailer.tree.txt", | — | — |
| `provenance/parser-tests.json:2841` | A | "original_path": "tests/p0_tree_contract/return_colon_comment_trailer.tree.txt", | — | — |
| `provenance/parser-tests.json:2849` | A | "path": "tests/p0_tree_contract/return_colon_comment_trailer.tree.txt" | — | — |
| `provenance/parser-tests.json:2854` | A | "path": "tests/p0_tree_contract/return_colon_comment_trailer.tree.txt" | — | — |
| `provenance/parser-tests.json:2860` | A | "path": "tests/parser/imported/01-old-worked/tests/p0_tree_contract/return_colon_empty_trailer.err.txt", | — | — |
| `provenance/parser-tests.json:2861` | A | "original_path": "tests/p0_tree_contract/return_colon_empty_trailer.err.txt", | — | — |
| `provenance/parser-tests.json:2869` | A | "path": "tests/p0_tree_contract/return_colon_empty_trailer.err.txt" | — | — |
| `provenance/parser-tests.json:2874` | A | "path": "tests/p0_tree_contract/return_colon_empty_trailer.err.txt" | — | — |
| `provenance/parser-tests.json:2879` | A | "path": "tests/parser/imported/01-old-worked/tests/p0_tree_contract/return_colon_empty_trailer.lmx", | — | — |
| `provenance/parser-tests.json:2880` | A | "original_path": "tests/p0_tree_contract/return_colon_empty_trailer.lmx", | — | — |
| `provenance/parser-tests.json:2888` | A | "path": "tests/p0_tree_contract/return_colon_empty_trailer.lmx" | — | — |
| `provenance/parser-tests.json:2893` | A | "path": "tests/p0_tree_contract/return_colon_empty_trailer.lmx" | — | — |
| `provenance/parser-tests.json:2898` | A | "path": "tests/p0_tree_contract/return_colon_empty_trailer.lmx" | — | — |
| `provenance/parser-tests.json:2904` | A | "path": "tests/parser/imported/01-old-worked/tests/p0_tree_contract/return_colon_empty_trailer.tree.txt", | — | — |
| `provenance/parser-tests.json:2905` | A | "original_path": "tests/p0_tree_contract/return_colon_empty_trailer.tree.txt", | — | — |
| `provenance/parser-tests.json:2913` | A | "path": "tests/p0_tree_contract/return_colon_empty_trailer.tree.txt" | — | — |
| `provenance/parser-tests.json:2918` | A | "path": "tests/p0_tree_contract/return_colon_empty_trailer.tree.txt" | — | — |
| `provenance/parser-tests.json:3424` | A | "path": "tests/parser/imported/01-old-worked/tests/return_inside_block_body_not_trailer.lmx", | — | — |
| `provenance/parser-tests.json:3425` | A | "original_path": "tests/return_inside_block_body_not_trailer.lmx", | — | — |
| `provenance/parser-tests.json:3433` | A | "path": "tests/return_inside_block_body_not_trailer.lmx" | — | — |
| `provenance/parser-tests.json:3438` | A | "path": "tests/return_inside_block_body_not_trailer.lmx" | — | — |
| `provenance/parser-tests.json:3443` | A | "path": "tests/return_inside_block_body_not_trailer.lmx" | — | — |
| `provenance/parser-tests.json:3448` | A | "path": "tests/return_inside_block_body_not_trailer.lmx" | — | — |
| `provenance/parser-tests.json:3690` | C | "path": "tests/parser/imported/01-old-worked/tests/tail_cutters.lmx", | — | — |
| `provenance/parser-tests.json:3691` | C | "original_path": "tests/tail_cutters.lmx", | — | — |
| `provenance/parser-tests.json:3699` | C | "path": "tests/tail_cutters.lmx" | — | — |
| `provenance/parser-tests.json:3704` | C | "path": "tests/tail_cutters.lmx" | — | — |
| `provenance/parser-tests.json:3709` | C | "path": "tests/tail_cutters.lmx" | — | — |
| `provenance/parser-tests.json:3714` | C | "path": "tests/tail_cutters.lmx" | — | — |
| `provenance/parser-tests.json:3719` | C | "path": "tests/parser/imported/01-old-worked/tests/tail_multilevel_cutters.lmx", | — | — |
| `provenance/parser-tests.json:3720` | C | "original_path": "tests/tail_multilevel_cutters.lmx", | — | — |
| `provenance/parser-tests.json:3728` | C | "path": "tests/tail_multilevel_cutters.lmx" | — | — |
| `provenance/parser-tests.json:3733` | C | "path": "tests/tail_multilevel_cutters.lmx" | — | — |
| `provenance/parser-tests.json:3738` | C | "path": "tests/tail_multilevel_cutters.lmx" | — | — |
| `provenance/parser-tests.json:3743` | C | "path": "tests/tail_multilevel_cutters.lmx" | — | — |
| `provenance/parser-tests.json:3954` | A | "path": "tests/parser/imported/01-old-worked/tests/trailer_word.lmx", | — | — |
| `provenance/parser-tests.json:3955` | A | "original_path": "tests/trailer_word.lmx", | — | — |
| `provenance/parser-tests.json:3963` | A | "path": "tests/trailer_word.lmx" | — | — |
| `provenance/parser-tests.json:3968` | A | "path": "tests/trailer_word.lmx" | — | — |
| `provenance/parser-tests.json:3973` | A | "path": "tests/trailer_word.lmx" | — | — |
| `provenance/parser-tests.json:3978` | A | "path": "tests/trailer_word.lmx" | — | — |
| `provenance/parser-tests.json:5914` | A | "path": "tests/parser/imported/02-lingvamyxa/tests/p0_tree_contract/F_mixed_trailer.lmx", | — | — |
| `provenance/parser-tests.json:5915` | A | "original_path": "tests/p0_tree_contract/F_mixed_trailer.lmx", | — | — |
| `provenance/parser-tests.json:5923` | A | "path": "tests/p0_tree_contract/F_mixed_trailer.lmx" | — | — |
| `provenance/parser-tests.json:5928` | A | "path": "tests/p0_tree_contract/F_mixed_trailer.lmx" | — | — |
| `provenance/parser-tests.json:5934` | A | "path": "tests/parser/imported/02-lingvamyxa/tests/p0_tree_contract/F_mixed_trailer.meta.txt", | — | — |
| `provenance/parser-tests.json:5935` | A | "original_path": "tests/p0_tree_contract/F_mixed_trailer.meta.txt", | — | — |
| `provenance/parser-tests.json:5943` | A | "path": "tests/p0_tree_contract/F_mixed_trailer.meta.txt" | — | — |
| `provenance/parser-tests.json:5948` | A | "path": "tests/parser/imported/02-lingvamyxa/tests/p0_tree_contract/F_mixed_trailer.tree.txt", | — | — |
| `provenance/parser-tests.json:5949` | A | "original_path": "tests/p0_tree_contract/F_mixed_trailer.tree.txt", | — | — |
| `provenance/parser-tests.json:5957` | A | "path": "tests/p0_tree_contract/F_mixed_trailer.tree.txt" | — | — |
| `provenance/parser-tests.json:6045` | A | "path": "tests/parser/imported/02-lingvamyxa/tests/p0_tree_contract/F_trailer_word.meta.txt", | — | — |
| `provenance/parser-tests.json:6046` | A | "original_path": "tests/p0_tree_contract/F_trailer_word.meta.txt", | — | — |
| `provenance/parser-tests.json:6054` | A | "path": "tests/p0_tree_contract/F_trailer_word.meta.txt" | — | — |
| `provenance/parser-tests.json:6059` | A | "path": "tests/parser/imported/02-lingvamyxa/tests/p0_tree_contract/F_trailer_word.tree.txt", | — | — |
| `provenance/parser-tests.json:6060` | A | "original_path": "tests/p0_tree_contract/F_trailer_word.tree.txt", | — | — |
| `provenance/parser-tests.json:6068` | A | "path": "tests/p0_tree_contract/F_trailer_word.tree.txt" | — | — |
| `provenance/parser-tests.json:6375` | A | "path": "tests/parser/imported/02-lingvamyxa/tests/p0_tree_contract/return_bare_comment_trailer.meta.txt", | — | — |
| `provenance/parser-tests.json:6376` | A | "original_path": "tests/p0_tree_contract/return_bare_comment_trailer.meta.txt", | — | — |
| `provenance/parser-tests.json:6384` | A | "path": "tests/p0_tree_contract/return_bare_comment_trailer.meta.txt" | — | — |
| `provenance/parser-tests.json:6389` | A | "path": "tests/parser/imported/02-lingvamyxa/tests/p0_tree_contract/return_bare_trailer.meta.txt", | — | — |
| `provenance/parser-tests.json:6390` | A | "original_path": "tests/p0_tree_contract/return_bare_trailer.meta.txt", | — | — |
| `provenance/parser-tests.json:6398` | A | "path": "tests/p0_tree_contract/return_bare_trailer.meta.txt" | — | — |
| `provenance/parser-tests.json:6403` | A | "path": "tests/parser/imported/02-lingvamyxa/tests/p0_tree_contract/return_colon_comment_trailer.meta.txt", | — | — |
| `provenance/parser-tests.json:6404` | A | "original_path": "tests/p0_tree_contract/return_colon_comment_trailer.meta.txt", | — | — |
| `provenance/parser-tests.json:6412` | A | "path": "tests/p0_tree_contract/return_colon_comment_trailer.meta.txt" | — | — |
| `provenance/parser-tests.json:6417` | A | "path": "tests/parser/imported/02-lingvamyxa/tests/p0_tree_contract/return_colon_empty_trailer.meta.txt", | — | — |
| `provenance/parser-tests.json:6418` | A | "original_path": "tests/p0_tree_contract/return_colon_empty_trailer.meta.txt", | — | — |
| `provenance/parser-tests.json:6426` | A | "path": "tests/p0_tree_contract/return_colon_empty_trailer.meta.txt" | — | — |
| `provenance/parser-tests.json:6473` | A | "path": "tests/parser/imported/02-lingvamyxa/tests/return_bare_comment_trailer.lmx", | — | — |
| `provenance/parser-tests.json:6474` | A | "original_path": "tests/return_bare_comment_trailer.lmx", | — | — |
| `provenance/parser-tests.json:6482` | A | "path": "tests/return_bare_comment_trailer.lmx" | — | — |
| `provenance/parser-tests.json:6487` | A | "path": "tests/return_bare_comment_trailer.lmx" | — | — |
| `provenance/parser-tests.json:6493` | A | "path": "tests/parser/imported/02-lingvamyxa/tests/return_bare_trailer.lmx", | — | — |
| `provenance/parser-tests.json:6494` | A | "original_path": "tests/return_bare_trailer.lmx", | — | — |
| `provenance/parser-tests.json:6502` | A | "path": "tests/return_bare_trailer.lmx" | — | — |
| `provenance/parser-tests.json:6507` | A | "path": "tests/return_bare_trailer.lmx" | — | — |
| `provenance/parser-tests.json:6513` | A | "path": "tests/parser/imported/02-lingvamyxa/tests/return_colon_comment_trailer.lmx", | — | — |
| `provenance/parser-tests.json:6514` | A | "original_path": "tests/return_colon_comment_trailer.lmx", | — | — |
| `provenance/parser-tests.json:6522` | A | "path": "tests/return_colon_comment_trailer.lmx" | — | — |
| `provenance/parser-tests.json:6527` | A | "path": "tests/return_colon_comment_trailer.lmx" | — | — |
| `provenance/parser-tests.json:6533` | A | "path": "tests/parser/imported/02-lingvamyxa/tests/return_colon_empty_trailer.lmx", | — | — |
| `provenance/parser-tests.json:6534` | A | "original_path": "tests/return_colon_empty_trailer.lmx", | — | — |
| `provenance/parser-tests.json:6542` | A | "path": "tests/return_colon_empty_trailer.lmx" | — | — |
| `provenance/parser-tests.json:6547` | A | "path": "tests/return_colon_empty_trailer.lmx" | — | — |
| `provenance/parser-tests.json:8025` | A | «…» "tests/parser/imported/03-l1/tests/l1/goldens/printTree.lm0/tests_invalid_dash_fence_trailer_word.lmx.exit", | — | — |
| `provenance/parser-tests.json:8026` | A | "original_path": "tests/l1/goldens/printTree.lm0/tests_invalid_dash_fence_trailer_word.lmx.exit", | — | — |
| `provenance/parser-tests.json:8034` | A | "path": "tests/l1/goldens/printTree.lm0/tests_invalid_dash_fence_trailer_word.lmx.exit" | — | — |
| `provenance/parser-tests.json:8039` | A | «…» "tests/parser/imported/03-l1/tests/l1/goldens/printTree.lm0/tests_invalid_dash_fence_trailer_word.lmx.p0", | — | — |
| `provenance/parser-tests.json:8040` | A | "original_path": "tests/l1/goldens/printTree.lm0/tests_invalid_dash_fence_trailer_word.lmx.p0", | — | — |
| `provenance/parser-tests.json:8048` | A | "path": "tests/l1/goldens/printTree.lm0/tests_invalid_dash_fence_trailer_word.lmx.p0" | — | — |
| `provenance/parser-tests.json:8053` | A | «…» "tests/parser/imported/03-l1/tests/l1/goldens/printTree.lm0/tests_invalid_dash_fence_trailer_word.lmx.stdout", | — | — |
| `provenance/parser-tests.json:8054` | A | "original_path": "tests/l1/goldens/printTree.lm0/tests_invalid_dash_fence_trailer_word.lmx.stdout", | — | — |
| `provenance/parser-tests.json:8062` | A | "path": "tests/l1/goldens/printTree.lm0/tests_invalid_dash_fence_trailer_word.lmx.stdout" | — | — |
| `provenance/parser-tests.json:9089` | C | «…» "tests/parser/imported/03-l1/tests/l1/goldens/printTree.lm0/tests_invalid_tail_cutter_does_not_close_parenthesi «…» | — | — |
| `provenance/parser-tests.json:9090` | C | "original_path": "tests/l1/goldens/printTree.lm0/tests_invalid_tail_cutter_does_not_close_parenthesis.lmx.exit", | — | — |
| `provenance/parser-tests.json:9098` | C | "path": "tests/l1/goldens/printTree.lm0/tests_invalid_tail_cutter_does_not_close_parenthesis.lmx.exit" | — | — |
| `provenance/parser-tests.json:9103` | C | «…» "tests/parser/imported/03-l1/tests/l1/goldens/printTree.lm0/tests_invalid_tail_cutter_does_not_close_parenthesi «…» | — | — |
| `provenance/parser-tests.json:9104` | C | "original_path": "tests/l1/goldens/printTree.lm0/tests_invalid_tail_cutter_does_not_close_parenthesis.lmx.p0", | — | — |
| `provenance/parser-tests.json:9112` | C | "path": "tests/l1/goldens/printTree.lm0/tests_invalid_tail_cutter_does_not_close_parenthesis.lmx.p0" | — | — |
| `provenance/parser-tests.json:9117` | C | «…» "tests/parser/imported/03-l1/tests/l1/goldens/printTree.lm0/tests_invalid_tail_cutter_does_not_close_parenthesi «…» | — | — |
| `provenance/parser-tests.json:9118` | C | «…» "tests/l1/goldens/printTree.lm0/tests_invalid_tail_cutter_does_not_close_parenthesis.lmx.stdout", | — | — |
| `provenance/parser-tests.json:9126` | C | "path": "tests/l1/goldens/printTree.lm0/tests_invalid_tail_cutter_does_not_close_parenthesis.lmx.stdout" | — | — |
| `provenance/parser-tests.json:9475` | A | «…» "tests/parser/imported/03-l1/tests/l1/goldens/printTree.lm0/tests_p0_tree_contract_return_bare_comment_trailer. «…» | — | — |
| `provenance/parser-tests.json:9476` | A | "original_path": "tests/l1/goldens/printTree.lm0/tests_p0_tree_contract_return_bare_comment_trailer.lmx.exit", | — | — |
| `provenance/parser-tests.json:9484` | A | "path": "tests/l1/goldens/printTree.lm0/tests_p0_tree_contract_return_bare_comment_trailer.lmx.exit" | — | — |
| `provenance/parser-tests.json:9490` | A | «…» "tests/parser/imported/03-l1/tests/l1/goldens/printTree.lm0/tests_p0_tree_contract_return_bare_comment_trailer. «…» | — | — |
| `provenance/parser-tests.json:9491` | A | "original_path": "tests/l1/goldens/printTree.lm0/tests_p0_tree_contract_return_bare_comment_trailer.lmx.stdout", | — | — |
| `provenance/parser-tests.json:9499` | A | "path": "tests/l1/goldens/printTree.lm0/tests_p0_tree_contract_return_bare_comment_trailer.lmx.stdout" | — | — |
| `provenance/parser-tests.json:9505` | A | «…» "tests/parser/imported/03-l1/tests/l1/goldens/printTree.lm0/tests_p0_tree_contract_return_bare_trailer.lmx.exit «…» | — | — |
| `provenance/parser-tests.json:9506` | A | "original_path": "tests/l1/goldens/printTree.lm0/tests_p0_tree_contract_return_bare_trailer.lmx.exit", | — | — |
| `provenance/parser-tests.json:9514` | A | "path": "tests/l1/goldens/printTree.lm0/tests_p0_tree_contract_return_bare_trailer.lmx.exit" | — | — |
| `provenance/parser-tests.json:9520` | A | «…» "tests/parser/imported/03-l1/tests/l1/goldens/printTree.lm0/tests_p0_tree_contract_return_bare_trailer.lmx.stdo «…» | — | — |
| `provenance/parser-tests.json:9521` | A | "original_path": "tests/l1/goldens/printTree.lm0/tests_p0_tree_contract_return_bare_trailer.lmx.stdout", | — | — |
| `provenance/parser-tests.json:9529` | A | "path": "tests/l1/goldens/printTree.lm0/tests_p0_tree_contract_return_bare_trailer.lmx.stdout" | — | — |
| `provenance/parser-tests.json:9535` | A | «…» "tests/parser/imported/03-l1/tests/l1/goldens/printTree.lm0/tests_p0_tree_contract_return_colon_comment_trailer «…» | — | — |
| `provenance/parser-tests.json:9536` | A | "original_path": "tests/l1/goldens/printTree.lm0/tests_p0_tree_contract_return_colon_comment_trailer.lmx.exit", | — | — |
| `provenance/parser-tests.json:9544` | A | "path": "tests/l1/goldens/printTree.lm0/tests_p0_tree_contract_return_colon_comment_trailer.lmx.exit" | — | — |
| `provenance/parser-tests.json:9550` | A | «…» "tests/parser/imported/03-l1/tests/l1/goldens/printTree.lm0/tests_p0_tree_contract_return_colon_comment_trailer «…» | — | — |
| `provenance/parser-tests.json:9551` | A | «…» "tests/l1/goldens/printTree.lm0/tests_p0_tree_contract_return_colon_comment_trailer.lmx.stdout", | — | — |
| `provenance/parser-tests.json:9559` | A | "path": "tests/l1/goldens/printTree.lm0/tests_p0_tree_contract_return_colon_comment_trailer.lmx.stdout" | — | — |
| `provenance/parser-tests.json:9565` | A | «…» "tests/parser/imported/03-l1/tests/l1/goldens/printTree.lm0/tests_p0_tree_contract_return_colon_empty_trailer.l «…» | — | — |
| `provenance/parser-tests.json:9566` | A | "original_path": "tests/l1/goldens/printTree.lm0/tests_p0_tree_contract_return_colon_empty_trailer.lmx.exit", | — | — |
| `provenance/parser-tests.json:9574` | A | "path": "tests/l1/goldens/printTree.lm0/tests_p0_tree_contract_return_colon_empty_trailer.lmx.exit" | — | — |
| `provenance/parser-tests.json:9580` | A | «…» "tests/parser/imported/03-l1/tests/l1/goldens/printTree.lm0/tests_p0_tree_contract_return_colon_empty_trailer.l «…» | — | — |
| `provenance/parser-tests.json:9581` | A | "original_path": "tests/l1/goldens/printTree.lm0/tests_p0_tree_contract_return_colon_empty_trailer.lmx.stdout", | — | — |
| `provenance/parser-tests.json:9589` | A | "path": "tests/l1/goldens/printTree.lm0/tests_p0_tree_contract_return_colon_empty_trailer.lmx.stdout" | — | — |
| `provenance/parser-tests.json:10047` | A | «…» "tests/parser/imported/03-l1/tests/l1/goldens/printTree.lm0/tests_return_inside_block_body_not_trailer.lmx.exit «…» | — | — |
| `provenance/parser-tests.json:10048` | A | "original_path": "tests/l1/goldens/printTree.lm0/tests_return_inside_block_body_not_trailer.lmx.exit", | — | — |
| `provenance/parser-tests.json:10056` | A | "path": "tests/l1/goldens/printTree.lm0/tests_return_inside_block_body_not_trailer.lmx.exit" | — | — |
| `provenance/parser-tests.json:10062` | A | «…» "tests/parser/imported/03-l1/tests/l1/goldens/printTree.lm0/tests_return_inside_block_body_not_trailer.lmx.stdo «…» | — | — |
| `provenance/parser-tests.json:10063` | A | "original_path": "tests/l1/goldens/printTree.lm0/tests_return_inside_block_body_not_trailer.lmx.stdout", | — | — |
| `provenance/parser-tests.json:10071` | A | "path": "tests/l1/goldens/printTree.lm0/tests_return_inside_block_body_not_trailer.lmx.stdout" | — | — |
| `provenance/parser-tests.json:10309` | C | "path": "tests/parser/imported/03-l1/tests/l1/goldens/printTree.lm0/tests_tail_cutters.lmx.exit", | — | — |
| `provenance/parser-tests.json:10310` | C | "original_path": "tests/l1/goldens/printTree.lm0/tests_tail_cutters.lmx.exit", | — | — |
| `provenance/parser-tests.json:10318` | C | "path": "tests/l1/goldens/printTree.lm0/tests_tail_cutters.lmx.exit" | — | — |
| `provenance/parser-tests.json:10323` | C | "path": "tests/parser/imported/03-l1/tests/l1/goldens/printTree.lm0/tests_tail_cutters.lmx.stdout", | — | — |
| `provenance/parser-tests.json:10324` | C | "original_path": "tests/l1/goldens/printTree.lm0/tests_tail_cutters.lmx.stdout", | — | — |
| `provenance/parser-tests.json:10332` | C | "path": "tests/l1/goldens/printTree.lm0/tests_tail_cutters.lmx.stdout" | — | — |
| `provenance/parser-tests.json:10337` | C | "path": "tests/parser/imported/03-l1/tests/l1/goldens/printTree.lm0/tests_tail_multilevel_cutters.lmx.exit", | — | — |
| `provenance/parser-tests.json:10338` | C | "original_path": "tests/l1/goldens/printTree.lm0/tests_tail_multilevel_cutters.lmx.exit", | — | — |
| `provenance/parser-tests.json:10346` | C | "path": "tests/l1/goldens/printTree.lm0/tests_tail_multilevel_cutters.lmx.exit" | — | — |
| `provenance/parser-tests.json:10352` | C | "path": "tests/parser/imported/03-l1/tests/l1/goldens/printTree.lm0/tests_tail_multilevel_cutters.lmx.stdout", | — | — |
| `provenance/parser-tests.json:10353` | C | "original_path": "tests/l1/goldens/printTree.lm0/tests_tail_multilevel_cutters.lmx.stdout", | — | — |
| `provenance/parser-tests.json:10361` | C | "path": "tests/l1/goldens/printTree.lm0/tests_tail_multilevel_cutters.lmx.stdout" | — | — |
| `provenance/parser-tests.json:10569` | A | "path": "tests/parser/imported/03-l1/tests/l1/goldens/printTree.lm0/tests_trailer_word.lmx.exit", | — | — |
| `provenance/parser-tests.json:10570` | A | "original_path": "tests/l1/goldens/printTree.lm0/tests_trailer_word.lmx.exit", | — | — |
| `provenance/parser-tests.json:10578` | A | "path": "tests/l1/goldens/printTree.lm0/tests_trailer_word.lmx.exit" | — | — |
| `provenance/parser-tests.json:10583` | A | "path": "tests/parser/imported/03-l1/tests/l1/goldens/printTree.lm0/tests_trailer_word.lmx.stdout", | — | — |
| `provenance/parser-tests.json:10584` | A | "original_path": "tests/l1/goldens/printTree.lm0/tests_trailer_word.lmx.stdout", | — | — |
| `provenance/parser-tests.json:10592` | A | "path": "tests/l1/goldens/printTree.lm0/tests_trailer_word.lmx.stdout" | — | — |
| `provenance/parser-tests.json:11074` | A | "path": "tests/parser/imported/03-l1/tests/p0_tree_contract/F_trailer_word.lmx", | — | — |
| `provenance/parser-tests.json:11075` | A | "original_path": "tests/p0_tree_contract/F_trailer_word.lmx", | — | — |
| `provenance/parser-tests.json:11083` | A | "path": "tests/p0_tree_contract/F_trailer_word.lmx" | — | — |
| `provenance/parser-verification.json:220` | A | "name": "tests/p0_tree_contract/return_bare_trailer.lmx", | — | — |
| `provenance/parser-verification.json:226` | A | "name": "tests/p0_tree_contract/return_bare_comment_trailer.lmx", | — | — |
| `provenance/parser-verification.json:232` | A | "name": "tests/p0_tree_contract/return_colon_empty_trailer.lmx", | — | — |
| `provenance/parser-verification.json:238` | A | "name": "tests/p0_tree_contract/return_colon_comment_trailer.lmx", | — | — |
| `provenance/parser-verification.json:340` | A | "name": "tests/invalid_dash_fence_trailer_word.lmx", | — | — |
| `provenance/parser-verification.json:508` | C | "name": "tests/invalid_tail_cutter_does_not_close_parenthesis.lmx", | — | — |
| `provenance/parser-verification.json:653` | A | "name": "tests/return_inside_block_body_not_trailer.lmx", | — | — |
| `provenance/parser-verification.json:707` | C | "name": "tests/tail_cutters.lmx", | — | — |
| `provenance/parser-verification.json:713` | C | "name": "tests/tail_multilevel_cutters.lmx", | — | — |
| `provenance/parser-verification.json:761` | A | "name": "tests/trailer_word.lmx", | — | — |
| `provenance/parser-verification.json:1050` | A | "name": "tests/p0_tree_contract/return_bare_trailer.lmx", | — | — |
| `provenance/parser-verification.json:1056` | A | "name": "tests/p0_tree_contract/return_bare_comment_trailer.lmx", | — | — |
| `provenance/parser-verification.json:1062` | A | "name": "tests/p0_tree_contract/return_colon_empty_trailer.lmx", | — | — |
| `provenance/parser-verification.json:1069` | A | "name": "tests/p0_tree_contract/return_colon_comment_trailer.lmx", | — | — |
| `provenance/parser-verification.json:1172` | A | "name": "tests/invalid_dash_fence_trailer_word.lmx", | — | — |
| `provenance/parser-verification.json:1340` | C | "name": "tests/invalid_tail_cutter_does_not_close_parenthesis.lmx", | — | — |
| `provenance/parser-verification.json:1485` | A | "name": "tests/return_inside_block_body_not_trailer.lmx", | — | — |
| `provenance/parser-verification.json:1539` | C | "name": "tests/tail_cutters.lmx", | — | — |
| `provenance/parser-verification.json:1545` | C | "name": "tests/tail_multilevel_cutters.lmx", | — | — |
| `provenance/parser-verification.json:1593` | A | "name": "tests/trailer_word.lmx", | — | — |
| `provenance/s2_entry_sites_checklist.md:42` | AB~ | - [x] :12380 `return: l2_error(path, main_node, "unsupported trailer")` -- removed | — | — |
| `provenance/s2_entry_sites_checklist.md:45` | AB~ | - [x] :12386 `return: l2_error(path, main_node, "unsupported trailer")` -- removed | — | — |
| `provenance/s2_entry_sites_checklist.md:51` | AB~ | - [x] :12407 `return: l2_error(path, main_node, "unsupported trailer")` -- removed | — | — |
| `provenance/semantics-book.md:1527` | A~ | Ordinary indentation and explicit trailers close forms according to the [grammar](LMX_grammar.en.md#levels). «…» | — | — |
| `provenance/semantics-book.md:2115` | A~ | «…» достижении объявляющего метода. Скобки и trailer сохраняют тот же порядок. | — | — |
| `provenance/semantics-book.md:2153` | ABD~ | «…» уровне открытия `return` также может быть trailer любой callable-Structure по общему правилу грамматики; для «…» | — | — |
| `provenance/semantics-book.md:2464` | F-low | --- | — | — |
| `provenance/semantics-book.md:2614` | D~ | «…» чтение исполнителя). Структурное закрытие `end: f` не добавляет неявный возврат значения; результат передаёт «…» | — | — |
| `provenance/semantics-book.md:2672` | A~ | «…» reaches its declaring method. Parentheses and trailers preserve this order. | — | — |
| `provenance/semantics-book.md:2710` | ABD~ | «…» the opening level, `return` may also be a trailer for any callable Structure under the general grammar rule; «…» | — | — |
| `provenance/semantics-book.md:3019` | F-low | --- | — | — |
| `provenance/semantics-book.md:3082` | C~ | \| A11 \| Two reads of `item` after one step \| They do not call `next` again \| | — | — |
| `provenance/semantics-book.md:3169` | D~ | «…» executor's reading). Structural closing with `end: f` adds no implicit value return; the result is passed by «…» | — | — |
| `provenance/semantics-book.md:4164` | F | return: value | — | — |
| `provenance/semantics-book.md:4174` | F-low | --- | — | — |
| `provenance/semantics-book.md:4176` | F-low | --- | — | — |
| `provenance/semantics-book.md:4180` | F-low | --- | — | — |
| `provenance/semantics-book.md:4247` | F | return: value | — | — |
| `provenance/semantics-book.md:4257` | F-low | --- | — | — |
| `provenance/semantics-book.md:4259` | F-low | --- | — | — |
| `provenance/semantics-book.md:4263` | F-low | --- | — | — |
| `provenance/semantics-book.md:4844` | C~+ | «…» вещественные, `bigint`, `real`, `decimal`; это не обязательный закрытый список типов языка. GMP, MPFR и decNumb «…» | — | — |
| `provenance/semantics-book.md:4855` | C~ | «…» `bigint`, `real`, `decimal`; these are not a mandatory closed language type list. GMP, MPFR and decNumber are «…» | — | — |
| `provenance/semantics-book.md:5562` | D~ | «…» закрывает последнюю ещё активную явную метку; `{end: red}` — последнюю активную запись с таким значением закрыт «…» | — | — |
| `provenance/semantics-book.md:5581` | D~ | «…» the latest still-active explicit mark; `{end: red}` closes the latest active entry with that close value, regar «…» | — | — |
| `provenance/semantics-book.md:7143` | C | explicit tail cutters. Compilation stays explicit; a copied or rebuilt callable | — | — |
| `provenance/semantics-book.md:7473` | C~ | «…» levels 1 and above to level 0; it emits cutters only where the boundary otherwise requires them, never a redund «…» | — | — |
| `provenance/semantics-inventory.json:194` | C~ | «…» L3 Thread a postman for one step deciding by address\n «…» | — | — |
| `provenance/semantics-inventory.json:285` | C~ | «…» chain, every L3 Thread a postman for one step that\ndecides by the address whether to hand the Message to its «…» | — | — |
| `provenance/semantics-sources/l1.txt:259` | D | `{end}` closes the last still-active explicit mark. `{end: name}` closes the | — | — |
| `provenance/semantics-sources/l1.txt:272` | D~ | Here `{end: red}` closes `{color: red}`, not `{style: red}`. The close operand is | — | — |
| `provenance/semantics-sources/l1.txt:678` | D | `end: words` explicitly closes the `fn: words () iterator(Text)` definition. | — | — |
| `provenance/semantics-sources/l1.txt:680` | A | terminal return for that function definition. It appends the runtime return | — | — |
| `provenance/semantics-sources/l1.txt:682` | D | closed explicitly by `end: helloMain`. The `.lm3` file root supplies the | — | — |
| `provenance/semantics-sources/l1.txt:737` | AB | runtime return receiver, and at an admitted executable trailer position it | — | — |
| `provenance/semantics-sources/l1.txt:738` | D | may also close the executable definition. `end:` is different. It is only a | — | — |
| `provenance/semantics-sources/l1.txt:751` | C | Cutting more than one level at once is reserved for admitted tail-cutter | — | — |
| `provenance/semantics-sources/l1.txt:754` | A | Rule 4. A source-level cut is the ordinary trailer event. | — | — |
| `provenance/semantics-sources/l1.txt:757` | A | ordinary trailer event is the source-level cut when a following source item | — | — |
| `provenance/semantics-sources/l1.txt:761` | ABC | terminal return forms become tail-cutter trailers only in a valid | — | — |
| `provenance/semantics-sources/l1.txt:762` | C | source-level tail-cutter position. They may close source-level/block tails, | — | — |
| `provenance/semantics-sources/l1.txt:767` | C | tail-cutter position. | — | — |
| `provenance/semantics-sources/l1.txt:769` | A~ | Rule 5. `end: name`, `---` and terminal return forms are not competing block systems. | — | — |
| `provenance/semantics-sources/l1.txt:771` | C | `end: name` is an explicit named tail-cutter, useful in long or deeply | — | — |
| `provenance/semantics-sources/l1.txt:773` | AC | tail-cutter trailer only when it actually closes an open source-level frame. | — | — |
| `provenance/semantics-sources/l1.txt:780` | AB | A terminal return form is an executable-specific trailer when the semantic | — | — |
| `provenance/semantics-sources/l1.txt:789` | D~ | Use `end: name` when the closed target is long, important or not visually | — | — |
| `provenance/semantics-sources/l1.txt:797` | A | Structures, receivers, `end:`, `---` and terminal return forms are specified in the | — | — |
| `provenance/semantics-sources/l1.txt:1067` | C | L3 Thread a postman for one step deciding by address | — | — |
| `provenance/semantics-sources/l1.txt:2479` | C~ | «…» value. Source levels, comments, delimiters, cutters and ordinary structural syntax are not recognized until «…» | — | — |
| `provenance/semantics-sources/l1.txt:2560` | C~ | «…» commas, parentheses, dash delimiters, tail cutters and other structural syntax are not recognized inside the «…» | — | — |
| `provenance/semantics-sources/l1.txt:2883` | A | separator/trailer: inside an open short form it terminates that short form. | — | — |
| `provenance/semantics-sources/l1.txt:2909` | A~ | «…» source level N, but it is not by itself the trailer of the short form. The following source item determines «…» | — | — |
| `provenance/semantics-sources/l1.txt:2997` | A~ | physical newline separator            N + 1 -> N                   delimiter only; not a trailer | — | — |
| `provenance/semantics-sources/l1.txt:2999` | A | «…» item at N             visible item/trailer at N    completes the short form; the item is a sibling | — | — |
| `provenance/semantics-sources/l1.txt:3000` | C | following admitted tail-cutter         tail-cutter-specific         may close the admitted target | — | — |
| `provenance/semantics-sources/l1.txt:3002` | A | «…» scan-depth trailer           completes the current open short form immediately | — | — |
| `provenance/semantics-sources/l1.txt:3003` | A | «…» bounded-context trailer      closes the bounded form and any open short form inside it | — | — |
| `provenance/semantics-sources/l1.txt:3008` | A | following source item/trailer does. If the following source item is written at | — | — |
| `provenance/semantics-sources/l1.txt:3017` | C | semicolon, `)` or an admitted tail-cutter. This preserves one shared mechanism for | — | — |
| `provenance/semantics-sources/l1.txt:3052` | A~ | Physical newline is not a short-form trailer. It only performs the short-form | — | — |
| `provenance/semantics-sources/l1.txt:3089` | A | Semicolon is the explicit short-form separator/trailer: | — | — |
| `provenance/semantics-sources/l1.txt:3152` | A | 4.2.1.1. Short-Form Trailer Rule | — | — |
| `provenance/semantics-sources/l1.txt:3193` | A~ | source item/trailer at N or below, not by the newline character itself. If | — | — |
| `provenance/semantics-sources/l1.txt:3203` | C | INVALID. Expected P0 parse error 13 at 2:5: source level increase must be one | — | — |
| `provenance/semantics-sources/l1.txt:3215` | C~ | Each increase is one step and the decrease is one step. There is no need to | — | — |
| `provenance/semantics-sources/l1.txt:3312` | D~ | «…» level N + 1, or an explicit close through `end: <target>` when allowed by the open target policy. A line `head: «…» | — | — |
| `provenance/semantics-sources/l1.txt:3337` | D | The explicit close is an ordinary receiver form `end: f`. Closing validation is defined in section 7.5. | — | — |
| `provenance/semantics-sources/l1.txt:3352` | A~ | «…» source line, but it is not a short-form trailer. If the following source item is at level N + 1, it continues «…» | — | — |
| `provenance/semantics-sources/l1.txt:3477` | C~ | require an admitted tail-cutter layer. The cut is the level event, not the | — | — |
| `provenance/semantics-sources/l1.txt:3482` | CD | completed Structure. `end: name` is an explicit named tail-cutter, admitted | — | — |
| `provenance/semantics-sources/l1.txt:3504` | A | These forms belong to one closer/trailer family, but they are admitted in | — | — |
| `provenance/semantics-sources/l1.txt:3510` | CD | «…» valid structural tail-cutter position     the visible target named by the receiver's close target | — | — |
| `provenance/semantics-sources/l1.txt:3511` | AB | «…» value                     valid fn/fm terminal trailer position     runtime return plus executable source-frame «…» | — | — |
| `provenance/semantics-sources/l1.txt:3512` | AB~ | «…» admitted no-value executable trailer      runtime return plus executable source-frame close | — | — |
| `provenance/semantics-sources/l1.txt:3517` | D | Use `end: name` when an explicit checked or long-distance close is clearer. | — | — |
| `provenance/semantics-sources/l1.txt:3530` | A | trailer | — | — |
| `provenance/semantics-sources/l1.txt:3532` | C | Admitted `end`/terminal-return tail-cutters may close deeper block | — | — |
| `provenance/semantics-sources/l1.txt:3538` | A | A useful parser view is the head-body-trailer envelope: | — | — |
| `provenance/semantics-sources/l1.txt:3542` | A | trailer | — | — |
| `provenance/semantics-sources/l1.txt:3544` | A | The receiver consumes the body Structure; head and trailer are envelope roles, | — | — |
| `provenance/semantics-sources/l1.txt:3552` | A | .                               # trailer of previous + head of next anonymous Structure | — | — |
| `provenance/semantics-sources/l1.txt:3554` | A | .                               # trailer | — | — |
| `provenance/semantics-sources/l1.txt:3580` | AB~ | `return: a + 1` is an inner runtime return, not its source trailer; the level | — | — |
| `provenance/semantics-sources/l1.txt:3582` | A | is its terminal return. | — | — |
| `provenance/semantics-sources/l1.txt:3589` | C | cut needs an admitted tail-cutter. At the same level, anonymous/implicit | — | — |
| `provenance/semantics-sources/l1.txt:3593` | A | named trailer merely because it closes deeper open structure before it is read. | — | — |
| `provenance/semantics-sources/l1.txt:3599` | A | . trailer_word | — | — |
| `provenance/semantics-sources/l1.txt:3605` | A | items, the atom `trailer_word`, and an anonymous Structure containing the two | — | — |
| `provenance/semantics-sources/l1.txt:3606` | A~ | `block1` items. Because `trailer_word` has no `:`, it is not a receiver-form and | — | — |
| `provenance/semantics-sources/l1.txt:3607` | A~ | not a trailer form. | — | — |
| `provenance/semantics-sources/l1.txt:3622` | C | K - 1, an admitted `end:` or terminal-return tail-cutter, or EOF. | — | — |
| `provenance/semantics-sources/l1.txt:3706` | C | level K is an admitted tail-cutter close: it may skip N open levels down | — | — |
| `provenance/semantics-sources/l1.txt:3710` | D | Named `end: <target>` remains the readable closer; `---` is the short | — | — |
| `provenance/semantics-sources/l1.txt:3725` | C~ | K - 1, an admitted `end:` or terminal-return tail-cutter, or EOF. Without deeper | — | — |
| `provenance/semantics-sources/l1.txt:3730` | C~ | worded cutter such as `end: name`, it carries no target or payload. | — | — |
| `provenance/semantics-sources/l1.txt:3746` | A | --- trailer word | — | — |
| `provenance/semantics-sources/l1.txt:3752` | D | `---` may be used instead of `end: name` only when the close target is unambiguous and the receiver/profile perm «…» | — | — |
| `provenance/semantics-sources/l1.txt:3779` | D~ | The final `---` closes the open `match` ladder without naming it. The same position could also use `end: match`. | — | — |
| `provenance/semantics-sources/l1.txt:3924` | D | the frame. `end: []` is also a valid receiver/head close for the same frame when | — | — |
| `provenance/semantics-sources/l1.txt:3926` | D~ | `end: [] matrix`: `end:` consumes one close target, not the whole opening | — | — |
| `provenance/semantics-sources/l1.txt:3929` | D | 4.6. `end:` Close Receiver and Nameless Close | — | — |
| `provenance/semantics-sources/l1.txt:3937` | D~ | `end:` consumes its tail as a close target. The target names a visible frame, label block or entity block. This «…» | — | — |
| `provenance/semantics-sources/l1.txt:3951` | D | matrix` canonically closes as `end: matrix`, and why `fn: square ...` | — | — |
| `provenance/semantics-sources/l1.txt:3952` | D | canonically closes as `end: square`. The receiver/head key remains an admitted | — | — |
| `provenance/semantics-sources/l1.txt:3954` | D | ...` may also close as `end: fn`, and a table frame named `Users` may also close | — | — |
| `provenance/semantics-sources/l1.txt:3958` | D | is its own head spelling, so `if: ...` closes as `end: if` and `Label: ...` | — | — |
| `provenance/semantics-sources/l1.txt:3959` | D | closes as `end: Label`. A receiver may explicitly define a nameless/anonymous | — | — |
| `provenance/semantics-sources/l1.txt:3962` | CD~ | «…» jump. This makes `end:` a readable tail-cutter for deeply nested named vertical code. | — | — |
| `provenance/semantics-sources/l1.txt:3964` | D~ | `end:` is not the default close mechanism for all named frames. The default structural close is the ordinary «…» | — | — |
| `provenance/semantics-sources/l1.txt:3966` | ACD~ | «…» downward transition without an admitted trailer (`end:<target>`, terminal `return:`, or `---`) may decrease «…» | — | — |
| `provenance/semantics-sources/l1.txt:4158` | C~ | «…» integrity: source-level nesting, accepted tail-cutter lines, balanced parenthesized forms, quoted-token closure «…» | — | — |
| `provenance/semantics-sources/l1.txt:5910` | D | `end: <target>` against the receiver-exposed close target. A receiver that | — | — |
| `provenance/semantics-sources/l1.txt:6132` | C | delays production of sequence values. A consumer asks for one step at a | — | — |
| `provenance/semantics-sources/l1.txt:6326` | A | is `return: value`, including terminal return at the source level of the current | — | — |
| `provenance/semantics-sources/l1.txt:6336` | A | «…» expression position. The final `return:` line is terminal return and closes the function. | — | — |
| `provenance/semantics-sources/l1.txt:6486` | D | 7.5. `end:` as General Closing Receiver | — | — |
| `provenance/semantics-sources/l1.txt:6496` | D | `end:` validates `<target>` against the admitted close targets of a visible open | — | — |
| `provenance/semantics-sources/l1.txt:6510` | D~ | Therefore `end: someName` never means "evaluate `someName` and close whatever it | — | — |
| `provenance/semantics-sources/l1.txt:6512` | D | close target is exactly `someName`". In this sense `end:` has broader | — | — |
| `provenance/semantics-sources/l1.txt:6518` | D | body, `end: <target>` is valid only as a structural close from an admitted close | — | — |
| `provenance/semantics-sources/l1.txt:6525` | D | the `fn` receiver. Therefore `fn: myFunc ...` canonically closes as `end: | — | — |
| `provenance/semantics-sources/l1.txt:6528` | D | function may close as `end: fn` when that is clearer in context. | — | — |
| `provenance/semantics-sources/l1.txt:6530` | D~ | «…» one named close. A parser must reject `end: <target>` if the target is ambiguous, not visible or not valid for «…» | — | — |
| `provenance/semantics-sources/l1.txt:6532` | D~ | `end:` is not the default close mechanism for all named frames. The default structural close is the ordinary «…» | — | — |
| `provenance/semantics-sources/l1.txt:6558` | D | `end: fn` would also be a valid close of this frame by receiver/head key. | — | — |
| `provenance/semantics-sources/l1.txt:6573` | D | target. `end: fn` remains valid as the receiver/head close target. | — | — |
| `provenance/semantics-sources/l1.txt:6609` | D | end: world  # closes world #1 and also closes its still-open tail | — | — |
| `provenance/semantics-sources/l1.txt:6619` | D | . end: world  # closes world #2 | — | — |
| `provenance/semantics-sources/l1.txt:6620` | D | end: world    # closes world #1 | — | — |
| `provenance/semantics-sources/l1.txt:6632` | D | `end: <target>` validation uses it as the canonical named close target for that | — | — |
| `provenance/semantics-sources/l1.txt:6702` | E | Here `readLoop:` opens a labelled executable block. The `until:` receiver closes | — | — |
| `provenance/semantics-sources/l1.txt:6716` | A | 8. Runtime Return and Terminal Return | — | — |
| `provenance/semantics-sources/l1.txt:6722` | AD~ | «…» `return` exits executable control flow. In a terminal trailer position inside an open executable definition, «…» | — | — |
| `provenance/semantics-sources/l1.txt:6727` | A | trailer position. The same spelling inside the body is still an ordinary runtime | — | — |
| `provenance/semantics-sources/l1.txt:6772` | A | Example with early runtime return and terminal return: | — | — |
| `provenance/semantics-sources/l1.txt:6779` | A | «…» final `return: n * factorial(n - 1)` is terminal return for the surrounding `fn` definition. | — | — |
| `provenance/semantics-sources/l1.txt:6781` | A | 8.3. Terminal Return as Executable Structural Close | — | — |
| `provenance/semantics-sources/l1.txt:6783` | AB | A terminal return is a `return` source item written in a structural trailer position for an open executable defi «…» | — | — |
| `provenance/semantics-sources/l1.txt:6787` | A~ | N is not a sibling root item. It is parsed as terminal return for the currently | — | — |
| `provenance/semantics-sources/l1.txt:6791` | A~ | «…» at runtime, but it is not the structural trailer of the executable definition. | — | — |
| `provenance/semantics-sources/l1.txt:6793` | A | Terminal return is equivalent to appending the corresponding runtime `return` as | — | — |
| `provenance/semantics-sources/l1.txt:6799` | A~ | «…» definition itself, it may still act as the terminal trailer for the visible executable tail when the normal «…» | — | — |
| `provenance/semantics-sources/l1.txt:6831` | D | «…» `sub: helloMain` definition. The following `end: L3` closes only the enclosing level receiver. | — | — |
| `provenance/semantics-sources/l1.txt:6833` | A | Example where the same terminal return item is written at a lower source level: | — | — |
| `provenance/semantics-sources/l1.txt:6849` | AD~ | Terminal return may close the open executable tail in the same checked way as the executable's admitted `end:` «…» | — | — |
| `provenance/semantics-sources/l1.txt:6851` | AD | «…» its target level in the same structural-trailer sense as `end: <name>` or an allowed nameless delimiter, provid «…» | — | — |
| `provenance/semantics-sources/l1.txt:6862` | A~ | «…» executable-like receiver that explicitly admits terminal return. `return` does not replace `end:` for ordinary «…» | — | — |
| `provenance/semantics-sources/l1.txt:6864` | A | 8.4. Runtime Return vs Terminal Return | — | — |
| `provenance/semantics-sources/l1.txt:6875` | A~ | «…» `fn` source item. The final `return: x` is terminal return at the function level and closes the function. | — | — |
| `provenance/semantics-sources/l1.txt:6885` | B | This is equivalent to appending a body-level `return: harvest redApples greenApples` and closing the function. | — | — |
| `provenance/semantics-sources/l1.txt:6954` | D~ | «…» profile, an explicit structural close such as `end: f` does not append an implicit runtime return for a value-p «…» | — | — |
| `provenance/semantics-sources/l1.txt:6976` | A~ | A bare `return` exits a `sub` or no-value executable. In trailer position, | — | — |
| `provenance/semantics-sources/l1.txt:6977` | A~ | terminal return also closes the definition. Failure values without `throws` | — | — |
| `provenance/semantics-sources/l1.txt:8234` | C | Store `10` into the primitive cell reached by two address levels from `pp`. | — | — |
| `provenance/semantics-sources/l1.txt:8590` | A | terminal trailer position, `return: value` also closes the `fn` source frame. | — | — |
| `provenance/semantics-sources/l1.txt:8666` | C~ | cursor by two bytes, increments the line once, and the LF contributes neither | — | — |
| `provenance/semantics-sources/l1.txt:8735` | A | semicolon separator/trailer at the current scan depth. It may terminate | — | — |
| `provenance/semantics-sources/l1.txt:8747` | C | TAIL_CUTTER(candidate) | — | — |
| `provenance/semantics-sources/l1.txt:8758` | C | semicolons, colons, dots, indentation and tail-cutter words are payload | — | — |
| `provenance/semantics-sources/l1.txt:8788` | C | source event is consumed by a valid tail-cutter layer for that context. | — | — |
| `provenance/semantics-sources/l1.txt:8805` | A | itself the trailer of the short form. | — | — |
| `provenance/semantics-sources/l1.txt:8815` | AG | receiver-trailer rules. | — | — |
| `provenance/semantics-sources/l1.txt:8863` | C | Tail-cutter transitions: | — | — |
| `provenance/semantics-sources/l1.txt:8865` | C~ | Tail-cutters are not magic words in P0 by spelling alone. A token such as | — | — |
| `provenance/semantics-sources/l1.txt:8866` | C | `return` or `until` becomes a tail-cutter only when it appears at a source | — | — |
| `provenance/semantics-sources/l1.txt:8871` | D~ | `end: name` is a visible structural close form. Its argument is not | — | — |
| `provenance/semantics-sources/l1.txt:8878` | C | members of the same tail-cutter family, but each is admitted only in the | — | — |
| `provenance/semantics-sources/l1.txt:9023` | A~ | // Physical newline is not a short-form trailer; after newline, the next | — | — |
| `provenance/semantics-sources/l1.txt:9055` | A | // trailer by itself; the following source level determines continuation | — | — |
| `provenance/semantics-sources/l1.txt:9098` | AC~ | «…» source-level tail-cutter forms such as `end:` or terminal return where valid. The physical newline separator «…» | — | — |
| `provenance/semantics-sources/l1.txt:9102` | C~ | «…» P0 syntax and requires an admitted tail-cutter layer. | — | — |
| `provenance/semantics-sources/l1.txt:9132` | A | Colon-empty specialized trailers such as `return:` and `end:` are the | — | — |
| `provenance/semantics-sources/l1.txt:9143` | A~ | «…» tail. Semicolon is the explicit separator/trailer: for a short form, it terminates that short form and never «…» | — | — |
| `provenance/semantics-sources/l1.txt:9210` | A | ::= Frame(Head, BodyStructure, FrameTrailer) | — | — |
| `provenance/semantics-sources/l1.txt:9279` | A | FrameTrailer | — | — |
| `provenance/semantics-sources/l1.txt:9285` | A | \|  RECEIVER_TRAILER | — | — |
| `provenance/semantics-sources/l1.txt:9286` | A | \|  EOF_TRAILER | — | — |
| `provenance/semantics-sources/l1.txt:9288` | A | RECEIVER_TRAILER | — | — |
| `provenance/semantics-sources/l1.txt:9292` | A | \|  ProfileTrailer | — | — |
| `provenance/semantics-sources/l1.txt:9320` | A~ | Physical newline is not a short-form trailer. It ends the physical line. | — | — |
| `provenance/semantics-sources/l1.txt:9338` | C | ordinary one-step cut. Larger decreases require an admitted tail-cutter | — | — |
| `provenance/semantics-sources/l1.txt:9346` | A | Frame(Head, BodyStructure, FrameTrailer) is still only data after parsing. | — | — |
| `provenance/semantics-sources/l1.txt:9350` | A~ | trailers. The parser does not infer those meanings from spelling alone. | — | — |
| `provenance/semantics-sources/l1.txt:9397` | A | The final `return:` is terminal return. It supplies the default structural result and closes the function defini «…» | — | — |
| `provenance/semantics-sources/l1.txt:9417` | A | 16.3.1. Recursive Function with Terminal Return | — | — |
| `provenance/semantics-sources/l1.txt:9551` | AC | «…» ordinary one-step source-level cut/trailer; larger cuts require an admitted tail-cutter layer | — | — |
| `provenance/semantics-sources/l1.txt:9560` | CD~ | «…» explicit named tail-cutter for a visible frame/entity/label block; not the only close mechanism | — | — |
| `provenance/semantics-sources/l1.txt:9891` | E | In this example, `until:` closes the labelled executable block `readLoop`. The | — | — |
| `provenance/semantics-sources/l1.txt:10044` | AD~ | At a valid terminal trailer position for the open executable definition, an admitted return form is terminal «…» | — | — |
| `provenance/semantics-sources/l1.txt:10046` | AB | «…» level N is the common terminal structural trailer. The same return form at level N + 1 or deeper is an ordinary «…» | — | — |
| `provenance/semantics-sources/l1.txt:13020` | C | hop by hop along the chain, every L3 Thread a postman for one step that | — | — |
| `provenance/semantics-sources/l1.txt:15423` | AD | At a valid terminal trailer position for an open executable definition, an admitted return form may be terminal «…» | — | — |
| `provenance/semantics-sources/l1.txt:15827` | A | receiver, regardless of its name, control role or trailer | — | — |
| `provenance/semantics-sources/l1.txt:15839` | A | Arguments, including Structure-valued arguments, conditions and trailer | — | — |
| `provenance/semantics-sources/l1.txt:15881` | A~ | trailer position do not make it a separate executable-body host. Conversely, | — | — |
| `provenance/semantics-sources/l1.txt:15882` | A | any receiver, including a trailer, that consumes a Structure as a statement- | — | — |
| `provenance/semantics-sources/older.txt:259` | D | `{end}` closes the last still-active explicit mark. `{end: name}` closes the | — | — |
| `provenance/semantics-sources/older.txt:272` | D~ | Here `{end: red}` closes `{color: red}`, not `{style: red}`. The close operand is | — | — |
| `provenance/semantics-sources/older.txt:678` | D | `end: words` explicitly closes the `fn: words () iterator(Text)` definition. | — | — |
| `provenance/semantics-sources/older.txt:680` | A | terminal return for that function definition. It appends the runtime return | — | — |
| `provenance/semantics-sources/older.txt:682` | D | closed explicitly by `end: helloMain`. The `.lm3` file root supplies the | — | — |
| `provenance/semantics-sources/older.txt:737` | AB | runtime return receiver, and at an admitted executable trailer position it | — | — |
| `provenance/semantics-sources/older.txt:738` | D | may also close the executable definition. `end:` is different. It is only a | — | — |
| `provenance/semantics-sources/older.txt:751` | C | Cutting more than one level at once is reserved for admitted tail-cutter | — | — |
| `provenance/semantics-sources/older.txt:754` | A | Rule 4. A source-level cut is the ordinary trailer event. | — | — |
| `provenance/semantics-sources/older.txt:757` | A | ordinary trailer event is the source-level cut when a following source item | — | — |
| `provenance/semantics-sources/older.txt:761` | ABC | terminal return forms become tail-cutter trailers only in a valid | — | — |
| `provenance/semantics-sources/older.txt:762` | C | source-level tail-cutter position. They may close source-level/block tails, | — | — |
| `provenance/semantics-sources/older.txt:767` | C | tail-cutter position. | — | — |
| `provenance/semantics-sources/older.txt:769` | A~ | Rule 5. `end: name`, `---` and terminal return forms are not competing block systems. | — | — |
| `provenance/semantics-sources/older.txt:771` | C | `end: name` is an explicit named tail-cutter, useful in long or deeply | — | — |
| `provenance/semantics-sources/older.txt:773` | AC | tail-cutter trailer only when it actually closes an open source-level frame. | — | — |
| `provenance/semantics-sources/older.txt:780` | AB | A terminal return form is an executable-specific trailer when the semantic | — | — |
| `provenance/semantics-sources/older.txt:789` | D~ | Use `end: name` when the closed target is long, important or not visually | — | — |
| `provenance/semantics-sources/older.txt:797` | A | Structures, receivers, `end:`, `---` and terminal return forms are specified in the | — | — |
| `provenance/semantics-sources/older.txt:2346` | C~ | «…» value. Source levels, comments, delimiters, cutters and ordinary structural syntax are not recognized until «…» | — | — |
| `provenance/semantics-sources/older.txt:2427` | C~ | «…» commas, parentheses, dash delimiters, tail cutters and other structural syntax are not recognized inside the «…» | — | — |
| `provenance/semantics-sources/older.txt:2750` | A | separator/trailer: inside an open short form it terminates that short form. | — | — |
| `provenance/semantics-sources/older.txt:2776` | A~ | «…» source level N, but it is not by itself the trailer of the short form. The following source item determines «…» | — | — |
| `provenance/semantics-sources/older.txt:2864` | A~ | physical newline separator            N + 1 -> N                   delimiter only; not a trailer | — | — |
| `provenance/semantics-sources/older.txt:2866` | A | «…» item at N             visible item/trailer at N    completes the short form; the item is a sibling | — | — |
| `provenance/semantics-sources/older.txt:2867` | C | following admitted tail-cutter         tail-cutter-specific         may close the admitted target | — | — |
| `provenance/semantics-sources/older.txt:2869` | A | «…» scan-depth trailer           completes the current open short form immediately | — | — |
| `provenance/semantics-sources/older.txt:2870` | A | «…» bounded-context trailer      closes the bounded form and any open short form inside it | — | — |
| `provenance/semantics-sources/older.txt:2875` | A | following source item/trailer does. If the following source item is written at | — | — |
| `provenance/semantics-sources/older.txt:2884` | C | semicolon, `)` or an admitted tail-cutter. This preserves one shared mechanism for | — | — |
| `provenance/semantics-sources/older.txt:2919` | A~ | Physical newline is not a short-form trailer. It only performs the short-form | — | — |
| `provenance/semantics-sources/older.txt:2956` | A | Semicolon is the explicit short-form separator/trailer: | — | — |
| `provenance/semantics-sources/older.txt:3019` | A | 4.2.1.1. Short-Form Trailer Rule | — | — |
| `provenance/semantics-sources/older.txt:3060` | A~ | source item/trailer at N or below, not by the newline character itself. If | — | — |
| `provenance/semantics-sources/older.txt:3070` | C | INVALID. Expected P0 parse error 13 at 2:5: source level increase must be one | — | — |
| `provenance/semantics-sources/older.txt:3082` | C~ | Each increase is one step and the decrease is one step. There is no need to | — | — |
| `provenance/semantics-sources/older.txt:3179` | D~ | «…» level N + 1, or an explicit close through `end: <target>` when allowed by the open target policy. A line `head: «…» | — | — |
| `provenance/semantics-sources/older.txt:3204` | D | The explicit close is an ordinary receiver form `end: f`. Closing validation is defined in section 7.5. | — | — |
| `provenance/semantics-sources/older.txt:3219` | A~ | «…» source line, but it is not a short-form trailer. If the following source item is at level N + 1, it continues «…» | — | — |
| `provenance/semantics-sources/older.txt:3344` | C~ | require an admitted tail-cutter layer. The cut is the level event, not the | — | — |
| `provenance/semantics-sources/older.txt:3349` | CD | completed Structure. `end: name` is an explicit named tail-cutter, admitted | — | — |
| `provenance/semantics-sources/older.txt:3371` | A | These forms belong to one closer/trailer family, but they are admitted in | — | — |
| `provenance/semantics-sources/older.txt:3377` | CD | «…» valid structural tail-cutter position     the visible target named by the receiver's close target | — | — |
| `provenance/semantics-sources/older.txt:3378` | AB | «…» value                     valid fn/fm terminal trailer position     runtime return plus executable source-frame «…» | — | — |
| `provenance/semantics-sources/older.txt:3379` | AB~ | «…» admitted no-value executable trailer      runtime return plus executable source-frame close | — | — |
| `provenance/semantics-sources/older.txt:3384` | D | Use `end: name` when an explicit checked or long-distance close is clearer. | — | — |
| `provenance/semantics-sources/older.txt:3397` | A | trailer | — | — |
| `provenance/semantics-sources/older.txt:3399` | C | Admitted `end`/terminal-return tail-cutters may close deeper block | — | — |
| `provenance/semantics-sources/older.txt:3405` | A | A useful parser view is the head-body-trailer envelope: | — | — |
| `provenance/semantics-sources/older.txt:3409` | A | trailer | — | — |
| `provenance/semantics-sources/older.txt:3411` | A | The receiver consumes the body Structure; head and trailer are envelope roles, | — | — |
| `provenance/semantics-sources/older.txt:3419` | A | .                               # trailer of previous + head of next anonymous Structure | — | — |
| `provenance/semantics-sources/older.txt:3421` | A | .                               # trailer | — | — |
| `provenance/semantics-sources/older.txt:3447` | AB~ | `return: a + 1` is an inner runtime return, not its source trailer; the level | — | — |
| `provenance/semantics-sources/older.txt:3449` | A | is its terminal return. | — | — |
| `provenance/semantics-sources/older.txt:3456` | C | cut needs an admitted tail-cutter. At the same level, anonymous/implicit | — | — |
| `provenance/semantics-sources/older.txt:3460` | A | named trailer merely because it closes deeper open structure before it is read. | — | — |
| `provenance/semantics-sources/older.txt:3466` | A | . trailer_word | — | — |
| `provenance/semantics-sources/older.txt:3472` | A | items, the atom `trailer_word`, and an anonymous Structure containing the two | — | — |
| `provenance/semantics-sources/older.txt:3473` | A~ | `block1` items. Because `trailer_word` has no `:`, it is not a receiver-form and | — | — |
| `provenance/semantics-sources/older.txt:3474` | A~ | not a trailer form. | — | — |
| `provenance/semantics-sources/older.txt:3489` | C | K - 1, an admitted `end:` or terminal-return tail-cutter, or EOF. | — | — |
| `provenance/semantics-sources/older.txt:3573` | C | level K is an admitted tail-cutter close: it may skip N open levels down | — | — |
| `provenance/semantics-sources/older.txt:3577` | D | Named `end: <target>` remains the readable closer; `---` is the short | — | — |
| `provenance/semantics-sources/older.txt:3592` | C~ | K - 1, an admitted `end:` or terminal-return tail-cutter, or EOF. Without deeper | — | — |
| `provenance/semantics-sources/older.txt:3597` | C~ | worded cutter such as `end: name`, it carries no target or payload. | — | — |
| `provenance/semantics-sources/older.txt:3613` | A | --- trailer word | — | — |
| `provenance/semantics-sources/older.txt:3619` | D | `---` may be used instead of `end: name` only when the close target is unambiguous and the receiver/profile perm «…» | — | — |
| `provenance/semantics-sources/older.txt:3646` | D~ | The final `---` closes the open `match` ladder without naming it. The same position could also use `end: match`. | — | — |
| `provenance/semantics-sources/older.txt:3791` | D | the frame. `end: []` is also a valid receiver/head close for the same frame when | — | — |
| `provenance/semantics-sources/older.txt:3793` | D~ | `end: [] matrix`: `end:` consumes one close target, not the whole opening | — | — |
| `provenance/semantics-sources/older.txt:3796` | D | 4.6. `end:` Close Receiver and Nameless Close | — | — |
| `provenance/semantics-sources/older.txt:3804` | D~ | `end:` consumes its tail as a close target. The target names a visible frame, label block or entity block. This «…» | — | — |
| `provenance/semantics-sources/older.txt:3818` | D | matrix` canonically closes as `end: matrix`, and why `fn: square ...` | — | — |
| `provenance/semantics-sources/older.txt:3819` | D | canonically closes as `end: square`. The receiver/head key remains an admitted | — | — |
| `provenance/semantics-sources/older.txt:3821` | D | ...` may also close as `end: fn`, and a table frame named `Users` may also close | — | — |
| `provenance/semantics-sources/older.txt:3825` | D | is its own head spelling, so `if: ...` closes as `end: if` and `Label: ...` | — | — |
| `provenance/semantics-sources/older.txt:3826` | D | closes as `end: Label`. A receiver may explicitly define a nameless/anonymous | — | — |
| `provenance/semantics-sources/older.txt:3829` | CD~ | «…» jump. This makes `end:` a readable tail-cutter for deeply nested named vertical code. | — | — |
| `provenance/semantics-sources/older.txt:3831` | D~ | `end:` is not the default close mechanism for all named frames. The default structural close is the ordinary «…» | — | — |
| `provenance/semantics-sources/older.txt:3833` | ACD~ | «…» downward transition without an admitted trailer (`end:<target>`, terminal `return:`, or `---`) may decrease «…» | — | — |
| `provenance/semantics-sources/older.txt:4025` | C~ | «…» integrity: source-level nesting, accepted tail-cutter lines, balanced parenthesized forms, quoted-token closure «…» | — | — |
| `provenance/semantics-sources/older.txt:5767` | D | `end: <target>` against the receiver-exposed close target. A receiver that | — | — |
| `provenance/semantics-sources/older.txt:5989` | C | delays production of sequence values. A consumer asks for one step at a | — | — |
| `provenance/semantics-sources/older.txt:6183` | A | is `return: value`, including terminal return at the source level of the current | — | — |
| `provenance/semantics-sources/older.txt:6193` | A | «…» expression position. The final `return:` line is terminal return and closes the function. | — | — |
| `provenance/semantics-sources/older.txt:6343` | D | 7.5. `end:` as General Closing Receiver | — | — |
| `provenance/semantics-sources/older.txt:6353` | D | `end:` validates `<target>` against the admitted close targets of a visible open | — | — |
| `provenance/semantics-sources/older.txt:6367` | D~ | Therefore `end: someName` never means "evaluate `someName` and close whatever it | — | — |
| `provenance/semantics-sources/older.txt:6369` | D | close target is exactly `someName`". In this sense `end:` has broader | — | — |
| `provenance/semantics-sources/older.txt:6375` | D | body, `end: <target>` is valid only as a structural close from an admitted close | — | — |
| `provenance/semantics-sources/older.txt:6382` | D | the `fn` receiver. Therefore `fn: myFunc ...` canonically closes as `end: | — | — |
| `provenance/semantics-sources/older.txt:6385` | D | function may close as `end: fn` when that is clearer in context. | — | — |
| `provenance/semantics-sources/older.txt:6387` | D~ | «…» one named close. A parser must reject `end: <target>` if the target is ambiguous, not visible or not valid for «…» | — | — |
| `provenance/semantics-sources/older.txt:6389` | D~ | `end:` is not the default close mechanism for all named frames. The default structural close is the ordinary «…» | — | — |
| `provenance/semantics-sources/older.txt:6415` | D | `end: fn` would also be a valid close of this frame by receiver/head key. | — | — |
| `provenance/semantics-sources/older.txt:6430` | D | target. `end: fn` remains valid as the receiver/head close target. | — | — |
| `provenance/semantics-sources/older.txt:6466` | D | end: world  # closes world #1 and also closes its still-open tail | — | — |
| `provenance/semantics-sources/older.txt:6476` | D | . end: world  # closes world #2 | — | — |
| `provenance/semantics-sources/older.txt:6477` | D | end: world    # closes world #1 | — | — |
| `provenance/semantics-sources/older.txt:6489` | D | `end: <target>` validation uses it as the canonical named close target for that | — | — |
| `provenance/semantics-sources/older.txt:6559` | E | Here `readLoop:` opens a labelled executable block. The `until:` receiver closes | — | — |
| `provenance/semantics-sources/older.txt:6573` | A | 8. Runtime Return and Terminal Return | — | — |
| `provenance/semantics-sources/older.txt:6579` | AD~ | «…» `return` exits executable control flow. In a terminal trailer position inside an open executable definition, «…» | — | — |
| `provenance/semantics-sources/older.txt:6584` | A | trailer position. The same spelling inside the body is still an ordinary runtime | — | — |
| `provenance/semantics-sources/older.txt:6629` | A | Example with early runtime return and terminal return: | — | — |
| `provenance/semantics-sources/older.txt:6636` | A | «…» final `return: n * factorial(n - 1)` is terminal return for the surrounding `fn` definition. | — | — |
| `provenance/semantics-sources/older.txt:6638` | A | 8.3. Terminal Return as Executable Structural Close | — | — |
| `provenance/semantics-sources/older.txt:6640` | AB | A terminal return is a `return` source item written in a structural trailer position for an open executable defi «…» | — | — |
| `provenance/semantics-sources/older.txt:6644` | A~ | N is not a sibling root item. It is parsed as terminal return for the currently | — | — |
| `provenance/semantics-sources/older.txt:6648` | A~ | «…» at runtime, but it is not the structural trailer of the executable definition. | — | — |
| `provenance/semantics-sources/older.txt:6650` | A | Terminal return is equivalent to appending the corresponding runtime `return` as | — | — |
| `provenance/semantics-sources/older.txt:6656` | A~ | «…» definition itself, it may still act as the terminal trailer for the visible executable tail when the normal «…» | — | — |
| `provenance/semantics-sources/older.txt:6688` | D | «…» `sub: helloMain` definition. The following `end: L3` closes only the enclosing level receiver. | — | — |
| `provenance/semantics-sources/older.txt:6690` | A | Example where the same terminal return item is written at a lower source level: | — | — |
| `provenance/semantics-sources/older.txt:6706` | AD~ | Terminal return may close the open executable tail in the same checked way as the executable's admitted `end:` «…» | — | — |
| `provenance/semantics-sources/older.txt:6708` | AD | «…» its target level in the same structural-trailer sense as `end: <name>` or an allowed nameless delimiter, provid «…» | — | — |
| `provenance/semantics-sources/older.txt:6719` | A~ | «…» executable-like receiver that explicitly admits terminal return. `return` does not replace `end:` for ordinary «…» | — | — |
| `provenance/semantics-sources/older.txt:6721` | A | 8.4. Runtime Return vs Terminal Return | — | — |
| `provenance/semantics-sources/older.txt:6732` | A~ | «…» `fn` source item. The final `return: x` is terminal return at the function level and closes the function. | — | — |
| `provenance/semantics-sources/older.txt:6742` | B | This is equivalent to appending a body-level `return: harvest redApples greenApples` and closing the function. | — | — |
| `provenance/semantics-sources/older.txt:6811` | D~ | «…» profile, an explicit structural close such as `end: f` does not append an implicit runtime return for a value-p «…» | — | — |
| `provenance/semantics-sources/older.txt:6833` | A~ | A bare `return` exits a `sub` or no-value executable. In trailer position, | — | — |
| `provenance/semantics-sources/older.txt:6834` | A~ | terminal return also closes the definition. Failure values without `throws` | — | — |
| `provenance/semantics-sources/older.txt:8091` | C | Store `10` into the primitive cell reached by two address levels from `pp`. | — | — |
| `provenance/semantics-sources/older.txt:8447` | A | terminal trailer position, `return: value` also closes the `fn` source frame. | — | — |
| `provenance/semantics-sources/older.txt:8523` | C~ | cursor by two bytes, increments the line once, and the LF contributes neither | — | — |
| `provenance/semantics-sources/older.txt:8592` | A | semicolon separator/trailer at the current scan depth. It may terminate | — | — |
| `provenance/semantics-sources/older.txt:8604` | C | TAIL_CUTTER(candidate) | — | — |
| `provenance/semantics-sources/older.txt:8615` | C | semicolons, colons, dots, indentation and tail-cutter words are payload | — | — |
| `provenance/semantics-sources/older.txt:8645` | C | source event is consumed by a valid tail-cutter layer for that context. | — | — |
| `provenance/semantics-sources/older.txt:8662` | A | itself the trailer of the short form. | — | — |
| `provenance/semantics-sources/older.txt:8672` | AG | receiver-trailer rules. | — | — |
| `provenance/semantics-sources/older.txt:8720` | C | Tail-cutter transitions: | — | — |
| `provenance/semantics-sources/older.txt:8722` | C~ | Tail-cutters are not magic words in P0 by spelling alone. A token such as | — | — |
| `provenance/semantics-sources/older.txt:8723` | C | `return` or `until` becomes a tail-cutter only when it appears at a source | — | — |
| `provenance/semantics-sources/older.txt:8728` | D~ | `end: name` is a visible structural close form. Its argument is not | — | — |
| `provenance/semantics-sources/older.txt:8735` | C | members of the same tail-cutter family, but each is admitted only in the | — | — |
| `provenance/semantics-sources/older.txt:8880` | A~ | // Physical newline is not a short-form trailer; after newline, the next | — | — |
| `provenance/semantics-sources/older.txt:8912` | A | // trailer by itself; the following source level determines continuation | — | — |
| `provenance/semantics-sources/older.txt:8955` | AC~ | «…» source-level tail-cutter forms such as `end:` or terminal return where valid. The physical newline separator «…» | — | — |
| `provenance/semantics-sources/older.txt:8959` | C~ | «…» P0 syntax and requires an admitted tail-cutter layer. | — | — |
| `provenance/semantics-sources/older.txt:8989` | A | Colon-empty specialized trailers such as `return:` and `end:` are the | — | — |
| `provenance/semantics-sources/older.txt:9000` | A~ | «…» tail. Semicolon is the explicit separator/trailer: for a short form, it terminates that short form and never «…» | — | — |
| `provenance/semantics-sources/older.txt:9067` | A | ::= Frame(Head, BodyStructure, FrameTrailer) | — | — |
| `provenance/semantics-sources/older.txt:9136` | A | FrameTrailer | — | — |
| `provenance/semantics-sources/older.txt:9142` | A | \|  RECEIVER_TRAILER | — | — |
| `provenance/semantics-sources/older.txt:9143` | A | \|  EOF_TRAILER | — | — |
| `provenance/semantics-sources/older.txt:9145` | A | RECEIVER_TRAILER | — | — |
| `provenance/semantics-sources/older.txt:9149` | A | \|  ProfileTrailer | — | — |
| `provenance/semantics-sources/older.txt:9177` | A~ | Physical newline is not a short-form trailer. It ends the physical line. | — | — |
| `provenance/semantics-sources/older.txt:9195` | C | ordinary one-step cut. Larger decreases require an admitted tail-cutter | — | — |
| `provenance/semantics-sources/older.txt:9203` | A | Frame(Head, BodyStructure, FrameTrailer) is still only data after parsing. | — | — |
| `provenance/semantics-sources/older.txt:9207` | A~ | trailers. The parser does not infer those meanings from spelling alone. | — | — |
| `provenance/semantics-sources/older.txt:9254` | A | The final `return:` is terminal return. It supplies the default structural result and closes the function defini «…» | — | — |
| `provenance/semantics-sources/older.txt:9274` | A | 16.3.1. Recursive Function with Terminal Return | — | — |
| `provenance/semantics-sources/older.txt:9408` | AC | «…» ordinary one-step source-level cut/trailer; larger cuts require an admitted tail-cutter layer | — | — |
| `provenance/semantics-sources/older.txt:9417` | CD~ | «…» explicit named tail-cutter for a visible frame/entity/label block; not the only close mechanism | — | — |
| `provenance/semantics-sources/older.txt:9748` | E | In this example, `until:` closes the labelled executable block `readLoop`. The | — | — |
| `provenance/semantics-sources/older.txt:9901` | AD~ | At a valid terminal trailer position for the open executable definition, an admitted return form is terminal «…» | — | — |
| `provenance/semantics-sources/older.txt:9903` | AB | «…» level N is the common terminal structural trailer. The same return form at level N + 1 or deeper is an ordinary «…» | — | — |
| `provenance/semantics-sources/older.txt:14871` | AD | At a valid terminal trailer position for an open executable definition, an admitted return form may be terminal «…» | — | — |
| `provenance/semantics-sources/older.txt:15264` | A | receiver, regardless of its name, control role or trailer | — | — |
| `provenance/semantics-sources/older.txt:15276` | A | Arguments, including Structure-valued arguments, conditions and trailer | — | — |
| `provenance/semantics-sources/older.txt:15318` | A~ | trailer position do not make it a separate executable-body host. Conversely, | — | — |
| `provenance/semantics-sources/older.txt:15319` | A | any receiver, including a trailer, that consumes a Structure as a statement- | — | — |
| `selfbuild/README.md:332` | A~ | «…» reading signature payload. Nullable/end trailers preserve the primitive; | — | — |
| `selfbuild/README.md:423` | A | Structure, including empty ones, trailers and nested documents, and admits bare head:. | — | — |
| `steps/array-graph-header-20261019.md:364` | A | `l2_source_frame_room` — чистый checked upper bound по Frame/body/trailer, | — | — |
| `steps/array-receiver-20261011.md:26` | C | (`LMX_TYPE_ARRAY_OF_DESC`) constructed EMPTY (23502), the author's Q15 "two levels of independent | — | — |
| `steps/array-receiver-20261011.md:161` | C | carries a's two levels, `[]: c: a[1]` one level over a's element. The chain's levels must equal the carried ones «…» | — | — |
| `steps/array-receiver-20261011.md:192` | C | and `a[i]\[j]` are one step list, and the reader tells `[N]name` (a bracket group followed by a name) from `[exp «…» | — | — |
| `steps/array-receiver-20261011.md:201` | C | - **The representation.** One step reader from the P0 tokens, `l2_steps_read(first, avail, mi, @path)`, for the «…» | — | — |
| `steps/array-receiver-20261011.md:251` | C | «…» cut read `a[i][j]` and `a[i]\[j]` as one step list: wrong. The book (semantics "fields" 116 | — | — |
| `steps/callable-actual-projection-20260930.md:26` | A~ | «…» reported that, after correcting the root trailer of [unit_value_call_sub_refused](../dev/l2src_sandbox/tests/un «…» | — | — |
| `steps/checkpoint-2-6-20260927.md:20` | B | \| 241 \| P0: голый `return` закрывает sub/fm/Structure \| DONE \| `c8e52478`, D-16 `2bbe8a0e` \| | — | — |
| `steps/critical-graph-namespace-source-layout-20261003.md:96` | AB | Its real return trailer comes from its original namespace frame through | — | — |
| `steps/critical-graph-namespace-source-layout-20261003.md:213` | A~ | metadata-only certificate, not a test of the following trailer edits. | — | — |
| `steps/critical-graph-namespace-source-layout-20261003.md:295` | A | Its dormant positive carrier checks the complete IF/IF/trailer body, in | — | — |
| `steps/critical-graph-namespace-source-layout-20261003.md:313` | A | <a id="ns-source-trailer-evidence"></a> | — | — |
| `steps/critical-graph-namespace-source-layout-20261003.md:314` | AB | ### 5.4 Original namespace return trailer | — | — |
| `steps/critical-graph-namespace-source-layout-20261003.md:318` | A | loops, `l2_rw_trailer` and native `l2_emit_ret_tr` use that same selection. | — | — |
| `steps/critical-graph-namespace-source-layout-20261003.md:323` | A | `critical_graph_ns_source_trailer_02` is **GREEN15**, source SHA256 | — | — |
| `steps/critical-graph-namespace-source-layout-20261003.md:425` | A | both repaired merge rows, source trailers, restored located nested refusal and | — | — |
| `steps/critical-graph-namespace-source-layout-20261003.md:886` | A | The independent until/trailer07 gate is **GREEN11** on the same source, | — | — |
| `steps/critical-graph-namespace-source-layout-20261003.md:889` | A | It includes native/cleared trailer shape checks and effect-preserving | — | — |
| `steps/critical-graph-namespace-source-layout-20261003.md:890` | A | trailer-erasure mutants; the existing value-return refusal remains intact. | — | — |
| `steps/critical-graph-namespace-source-layout-20261003.md:933` | A | raw-pointer and until/trailer controls retained. Fresh exact address-set | — | — |
| `steps/critical-graph-namespace-source-layout-20261003.md:1655` | C~ | no new Lmx field/registry is authorized. Any encoding must close pointer | — | — |
| `steps/critical-graph-namespace-source-layout-20261003.md:1872` | A | each method's existing loop visits its own body and trailer. Synthetic namespace | — | — |
| `steps/critical-graph-pointer-fix-20261002.md:86` | AB~ | a return trailer. They no longer insert the shared RET role directly into | — | — |
| `steps/critical-graph-pointer-fix-20261002.md:186` | A~ | a trailer. It may omit machine work only when there is no trailer to consume; | — | — |
| `steps/critical-graph-pointer-fix-20261002.md:188` | A | this filler. Full trailer construction remains with its existing handlers. | — | — |
| `steps/critical-graph-pointer-fix-20261002.md:209` | A | attachments in statement emission, catch, trailers and Structure calls now | — | — |
| `steps/critical-graph-pointer-fix-20261002.md:332` | A | `unit_walk_trailer` previously required the next sibling to be a bare RET | — | — |
| `steps/critical-graph-pointer-fix-20261002.md:405` | C~ | «…» decrease lacked its required multi-level cutter; fixed without changing the parser \| | — | — |
| `steps/critical-graph-pointer-fix-20261002.md:410` | A | «…» producer/reader methods, plus all five walked trailer methods; each positive row executes 17 driver checks \| | — | — |
| `steps/critical-graph-pointer-fix-20261002.md:956` | A | runtime name resolver was added. Frame trailers use the shared source writer. | — | — |
| `steps/critical-graph-pointer-fix-20261002.md:961` | A | trailers and descriptor-only contracts remain distinct. Native-dependent source | — | — |
| `steps/critical-graph-pointer-fix-20261002.md:980` | A | the same resolved actual producer. Existing trailer and payload checking remains | — | — |
| `steps/critical-graph-pointer-fix-20261002.md:992` | C~ | «…» parse failure: missing multi-level tail cutter in the new branch \| | — | — |
| `steps/critical-graph-pointer-fix-20261002.md:1108` | C | the new local-model producer omitted the explicit cutter when returning two | — | — |
| `steps/critical-graph-pointer-fix-20261002.md:1110` | C~ | The cutter is restored; `_07` is the subsequent fresh run, not a rewritten | — | — |
| `steps/critical-graph-pointer-fix-20261002.md:1157` | A | trailer recognition. Renaming that local to `root_end` removes the empty loop. | — | — |
| `steps/critical-graph-pointer-fix-20261002.md:1217` | A | physical field projection, schema/merge coordinates and trailers must agree. | — | — |
| `steps/critical-graph-pointer-fix-20261002.md:1275` | A | «…» unchanged. The later [original namespace trailer slice](critical-graph-namespace-source-layout-20261003.md#ns-s «…» | — | — |
| `steps/critical-graph-pointer-fix-20261002.md:1280` | A~ | All five new trailer rows pass; independent comparison finds no shared outcome | — | — |
| `steps/critical-graph-pointer-fix-20261002.md:1517` | AB~ | «…» zero; that is a root operation, not a sub trailer \| | — | — |
| `steps/critical-graph-pointer-fix-20261002.md:1531` | A~ | The fixture trailer was corrected without changing the parser. | — | — |
| `steps/current.md:50` | AB~+ | У return нет роли trailer. Одноуровневый `return:` после `if/else` остаётся в окружающем блоке | — | — |
| `steps/current.md:53` | AB | Записи ниже описывают прежнюю линию на вечер 5 декабря. Датированные наблюдения о return-trailer | — | — |
| `steps/current.md:1552` | A | **Терминальный `return` в построителе чистого графа (код — sonnet).** `return`, написанный на уровне открытия | — | — |
| `steps/current.md:1553` | A | именованной исполняемой Structure, построитель читает как трейлер и дописывает в конец тела (грамматика, §17); | — | — |
| `steps/current.md:1647` | A | [свидетельство терминального `return`](witnesses/one-graph-terminal-return-20261117/notes.md), | — | — |
| `steps/current.md:1709` | D~ | Блок, закрытый уходом на один уровень, не получает ни `---`, ни `end: имя`; отсекатель ставится только там, где | — | — |
| `steps/current.md:1713` | D | lm_compiler_emit_body_statements и lm_compiler_emit_body_with_position закрыты лишним `end:`; владельцы | — | — |
| `steps/current.md:2039` | A | Source13 отказал на неверном трейлере теста; Source14 с исправленным --- строится | — | — |
| `steps/current.md:2194` | C | focused02 wrong test int_ref_of projection (126),03 unisolated shared chunk (128),04 missing tail cutter. | — | — |
| `steps/current.md:3423` | C | Bridge01 PASS; Frame.lexical_scope и Run52. Runtime01–03 исправлены tail cutters,04 — C-type casts; | — | — |
| `steps/current.md:3925` | AB | Пропуск return-трейлера построителем чистого графа и legacy written_form остаются M11; | — | — |
| `steps/current.md:4093` | A | Команда groups принимает явный список входов; Frame, трейлер и Mix различаются в отчёте. | — | — |
| `steps/current.md:4097` | A~ | Проверено: 139 случаев P0 без изменения ожиданий; отчёт для Frame/трейлера/Mix с точными координатами; | — | — |
| `steps/current.md:4122` | A | close_stray_end проверяет настоящий лишний трейлер, новая p0_method_data даёт 6 и 6. | — | — |
| `steps/current.md:4164` | D~ | `end:` относится к оформлению, не к парсеру. Дословные реплики — [журнал](https://github.com/michael0xf/LMX/blob «…» | — | — |
| `steps/current.md:4224` | D | `close_stray_end`, добавить фикстуру многострочной части `data` с блоком, закрытым `end:`, снять из документов | — | — |
| `steps/current.md:4332` | C~ | перескок на два уровня без отсекателя принимается. В фигурных скобках и старая версия, и нынешний парсер читают | — | — |
| `steps/current.md:4337` | C~ | скобок: ошибка 13 при перескоке более чем на один уровень без отсекателя, распознавание `end:`, `---` и | — | — |
| `steps/current.md:4338` | A | терминальных форм. Сначала проект (`steps/handoff/m11-p0-brackets-design-20261111.md`): вести многострочное | — | — |
| `steps/current.md:4390` | D | «…» среза 356: вопросы автора о цели закрытия `end:`; правка парсера остановлена; открыт вопрос о скобках | — | — |
| `steps/current.md:4406` | A | [все трейлеры закрывают и более чем один уровень; о парсере](https://gitlab.com/michael0xf/lmx/-/blob/6fed1308ba1c662c1f75aa0765a2cb85fb1c3edd «…» | — | — |
| `steps/current.md:4412` | C~ | «…» закрытия не требует; закрытие нужно при перескоке более чем на один уровень](https://github.com/michael0xf/LMX/ «…» | — | — |
| `steps/current.md:4428` | AC | отсекатель (`end: имя`, `---`, терминальная форма) нужен только при перескоке более чем на один уровень; один | — | — |
| `steps/current.md:4429` | A | трейлер закрывает и несколько уровней — вносится в [READ.ME](../READ.ME), инструкцию по коду, грамматику (§15), «…» | — | — |
| `steps/current.md:4433` | D | **Что выяснено.** Находку помощника «`end: Other` закрывает блок `Point`» исполнитель перепроверил своими пробам «…» | — | — |
| `steps/current.md:4438` | A | ([ответы](https://gitlab.com/michael0xf/lmx/-/blob/6fed1308ba1c662c1f75aa0765a2cb85fb1c3edd/LMX_blog/q/fable-self-answers-20261110.md)). Закры «…» | — | — |
| `steps/current.md:4443` | D | «…» положительные фикстуры. Правка P0, после которой `end:` и `---` закрывали бы | — | — |
| `steps/current.md:4448` | C~ | «…» нужно (ответ автора — в журнале). Пробы на перескок в | — | — |
| `steps/current.md:4450` | C~ | с `end: имя` или `---` — принято), внутри скобок перескок принимается без отсекателя, а написанный отсекатель не | — | — |
| `steps/current.md:4452` | C | [перескок более чем на один уровень внутри скобок](https://gitlab.com/michael0xf/lmx/-/blob/6fed1308ba1c662c1f75aa0765a2cb85fb1c3edd/LMX_blog/ «…» | — | — |
| `steps/current.md:5208` | A~ | «…» Empty`) построитель не строит: P0 не ставит trailer пустому телу, построитель делает | — | — |
| `steps/current.md:6166` | C | fix02 — tail cutter, fix03 — приём по указуемому, fix04 — outer_ptr), один rebuild tool, два `build-runtime`, «…» | — | — |
| `steps/current.md:6526` | C~ | `os_paths.lm2:162:13: tail-cutter target is not valid for this receiver (P0 13)`. Изолированные фикстуры | — | — |
| `steps/current.md:6527` | C | (`witnesses/p0-tailcutter-probe01/t1…t8`, записи probe01/02/03/06/07: каждая фикстура переведена warm40 FE и «…» | — | — |
| `steps/current.md:6529` | C | «…» внутренней головы) и t2/t3 приняты обоими. Tail cutters в P0 — | — | — |
| `steps/current.md:6530` | A~ | «…» `until` (p0_parser.lm2:389/`lm_p0_legacy_trailer_role` = parser.lm1), `else:`/`if:` ими не | — | — |
| `steps/current.md:6533` | D | `---`/`end:`; grep связываний слов языка): os_paths.lm2:162/356, docs_check_links.lm2:33/55, docs_check_parser.l «…» | — | — |
| `steps/current.md:6539` | C~ | варианты вместо семи файлов candidate40, выходы в `witnesses/p0-tailcutter-probe01/`). | — | — |
| `steps/current.md:6549` | A | «…» отказ `docs_pairs.lm2:46:9: unsupported trailer (frame=if)` — присваивания локалу `end` | — | — |
| `steps/current.md:6550` | AD | «…» (docs_pairs.lm2:48/61/63/88/211/213; у языка `end:` всегда трейлер, и он закрывал `if:` 46) и `end` в | — | — |
| `steps/current.md:6553` | A~ | формах (слово, конец строки, шесть присваиваний `end_at:`; трейлеры на нулевом отступе 8/8 без изменений); diff | — | — |
| `steps/current.md:6637` | C | `witnesses/p0-tailcutter-probe01/overwritten-by-probe13-slip/`, запись исправлена (все имена warm41/seed13) и «…» | — | — |
| `steps/current.md:7667` | A | двеgenuinecompilerwritesсоздаютcheckedOPcellсactualtargetprofile;3-cellqualifiertrailerсогласованскомпилятором/m «…» | — | — |
| `steps/current.md:7785` | C | GNU replay from main d8a89b41 --fuzz0/rawSHA0. ПервыйC9B1B311 parse refusal сохранён; исправлены5 tailcutters. | — | — |
| `steps/current.md:9799` | A | contracts/body/trailers,full-letter/asserted positives,copy/held-reference REDs | — | — |
| `steps/current.md:9823` | A~ | a failed held operand never retries source fields. Inert type/trailer source | — | — |
| `steps/current.md:9873` | A | claim their fresh full reexecution. Defaults,body/trailer semantics,complete | — | — |
| `steps/current.md:9966` | A~ | visitors onto their complete prepared body/trailer parts,not a cast-only fix | — | — |
| `steps/current.md:9972` | A | contracts,body/trailer semantics,old copy/held-reference REDs,letter REDs and | — | — |
| `steps/current.md:10052` | A | settling loop. Defaults,complete callable contracts,body/trailer semantics, | — | — |
| `steps/current.md:10129` | A | required/selected callable contracts,body/trailer semantics,old copy/held- | — | — |
| `steps/current.md:10200` | A | callable contracts,body/trailer semantics,old copy/held-reference RED positives, | — | — |
| `steps/current.md:10221` | A | Frame trailers. Ordinary and held CHECK/native/retained calls borrow the | — | — |
| `steps/current.md:10284` | A | required callable contracts;Structure/body-trailer semantics remain under audit. | — | — |
| `steps/current.md:10307` | C | out because L1 treats assignment to `end` as a block cutter;cursor fixes it. | — | — |
| `steps/current.md:10333` | A | application headers change,278inputs unchanged. General Frame body/trailer | — | — |
| `steps/current.md:10342` | AB | refusals;real return trailer and separate ordinary else Frame are covered. | — | — |
| `steps/current.md:10356` | A | call-body consumers still have raw routes;Structure/body-level trailer | — | — |
| `steps/current.md:10405` | A~ | scope/trailer handling;already owned children never re-enter its raw boundary. | — | — |
| `steps/current.md:10459` | C~ | general receiving/conversion/call-actual plans must close it,not a backend | — | — |
| `steps/current.md:11168` | B | load/store. Final field after INDEX also returns a physical place. Address-of | — | — |
| `steps/current.md:11225` | C | old prefix/path parsers must be closed through SAME retained Value/Place | — | — |
| `steps/current.md:11336` | B~ | actual/hidden/receiving/return/uniform channel use complete context,not two fields. | — | — |
| `steps/current.md:11518` | A~ | trailer worker wired,без нового runtime-selected trailer witness. | — | — |
| `steps/current.md:13491` | C~ | tail cutters, не меняя oracle. Новая проекция пока используется только | — | — |
| `steps/current.md:13681` | C~ | tail-cutters; не выдавать syntax-only25 за C build или runtime proof. | — | — |
| `steps/current.md:14017` | A~ | «…» `dev/l2src_sandbox/tests/graph_p0_method_order_oracle.c`: он перечисляет поля, вложения и trailer в порядке «…» | — | — |
| `steps/current.md:14021` | A~ | «…» неверный OWN, общий адрес изменяемых полей и trailer, прошли. Общее включение обоих видов G1-оракула через мета «…» | — | — |
| `steps/current.md:14145` | AB | Метод с потенциально изменяемым числовым OP, в том числе в `return`-трейлере, | — | — |
| `steps/current.md:14231` | A~ | Узкий срез `MAD-TRAILER-WRITE` (2026-10-15): транслятор больше не удаляет | — | — |
| `steps/current.md:14232` | AB | `return`-trailer у исходного P0 Frame при разборе вложенного self-return и | — | — |
| `steps/current.md:14234` | A | трансляционную маску уже потреблённого trailer; конструктор T7 создаёт | — | — |
| `steps/current.md:14235` | A | владельца корневого source-вхождения и для модели, у которой есть trailer, | — | — |
| `steps/current.md:14243` | A | раньше транслятор неявно выбирал последний, а сохранённый исходный trailer | — | — |
| `steps/current.md:14753` | A | - хвост Frame, кроме `end: call`, — «unsupported trailer». `end: call` только | — | — |
| `steps/current.md:14754` | D | закрывает Frame: блок `call: / S / end: call` — тот же вызов (-25). | — | — |
| `steps/current.md:16396` | A | «…» на канал статуса (`l2_body_throws`/`l2_trailer_throws` → `l2_m_throws`, native ABI) | — | — |
| `steps/current.md:17344` | A~ | верхний предел места по P0 body/trailer без выбора роли; это не сканер | — | — |
| `steps/d105-native.md:136` | A~ | `l2_d105_emit_slot`; пропинено мутантами (n4, n7 ниже): без проверки потребителя или без обхода трейлера дыра | — | — |
| `steps/d105-native.md:141` | AB~ | каждого источника. **D-110**: обход использований не читал повисший `return:` метода (трейлер P0) — у `rd`, чей | — | — |
| `steps/d105-native.md:142` | AB~ | «…» использований не было; теперь — тело и трейлер (`l2_uses_walk_body`). Перепись | — | — |
| `steps/d105-native.md:143` | A~ | класса (обходы тела без трейлера) — в строке D-110. | — | — |
| `steps/d105-native.md:165` | A~ | \| n7 — обход использований без трейлера \| `_d110` переводится, исполнение — страж дыры \| | — | — |
| `steps/d105-native.md:199` | AB | `return:`), в трейлере и в теле. | — | — |
| `steps/defects.md:687` | A | «…» ([журнал](../LMX_blog/2026-12-04-structural-close-and-expression.md#cast-and-trailers)): «в cast: (arg1) (arg2) «…» | — | — |
| `steps/defects.md:757` | AB | ### GRAPH-FN-RETURN-TRAILER-IGNORED — 2026-11-13, Codex, OPEN | — | — |
| `steps/defects.md:759` | AB | Чистый граф пропускает return-трейлер определения fn. Минимальный | — | — |
| `steps/defects.md:760` | AB~ | [пример](witnesses/p0-unified-documents-20261113/fn-return-trailer.lm2): fn value без внутреннего | — | — |
| `steps/defects.md:761` | AB~ | тела закрывается return: 7; P0 правильно хранит трейлер, но построитель не переносит его | — | — |
| `steps/defects.md:766` | A~ | терминального return в граф кода, без исключения по имени метода. | — | — |
| `steps/defects.md:785` | F | return: 0 | — | — |
| `steps/defects.md:786` | F-low | end: fnptr_assign_probe | — | — |
| `steps/defects.md:1123` | C | библиотека `witnesses/p0-tailcutter-probe01/t9.lm2` (`os: win:/default: fn: pick`, `--library --machine lib_main «…» | — | — |
| `steps/defects.md:1141` | C | фикстурами `witnesses/p0-tailcutter-probe01/t1…t8` (записи probe01/02/03/06/07, обе двери на каждой): (1) норма «…» | — | — |
| `steps/defects.md:1142` | C~ | «source level decrease must be one step unless a tail cutter is used» / «tail-cutter target is not valid for «…» | — | — |
| `steps/defects.md:1143` | C~ | (p0_parser.lm2:4050/3313 = parser.lm1:3482; tail cutters — только `---`, `end`, `return` для fn, `until`; `else: «…» | — | — |
| `steps/defects.md:1156` | A | «…» (docs_pairs.lm2:48/61/63/88/211/213) — `end:` у языка всегда трейлер (probe10: «docs_pairs.lm2:46:9: | — | — |
| `steps/defects.md:1157` | A | unsupported trailer», frame=if). Вариант tailcut13: `check(`→`tool_check(` в suite.lm2, `end`→`end_at` во всех «…» | — | — |
| `steps/defects.md:1500` | A | - При обходе это шаг RECEPTION после трейлера тела (`l2_rw_receptions`). Его исполняет вход активации | — | — |
| `steps/defects.md:2756` | A~ | включая body/trailer, без выбора роли и регистрации имён, с проверками | — | — |
| `steps/defects.md:3132` | A | свидетеле отказывает уже в `T:` (6:9, «unsupported trailer»), то есть | — | — |
| `steps/defects.md:4428` | A | «…» (`h\ref\v`); метод, весь текст которого — его trailer (`fn: pick (Holder: h) int` / `return: h\buf[1]`, висящий | — | — |
| `steps/defects.md:4429` | AB~ | «…» читается циклами разметки как тело (`l2_trailer_throws`; до этого у него не было узла тела и цикл его | — | — |
| `steps/defects.md:4446` | A~ | «…» (gcc: l2_out_throw undeclared); M6 (l2_trailer_throws reads nothing): unit_arr_path_read fails to compile; M7 «…» | — | — |
| `steps/defects.md:4952` | A | independent until/trailer07 gate GREEN11 on source3B903EC6. Exact tracing | — | — |
| `steps/defects.md:6813` | A~ | «…» результата, не нативный протокол возврата. Frame/trailer-пути уже различают эти случаи. Evidence — `build/l2_ha «…» | — | — |
| `steps/defects.md:6817` | A | ### EMPTY-SUB-TRAILER-ATTACHMENT — 2026-09-30, Codex, OPEN | — | — |
| `steps/defects.md:6819` | AB~ | «…» отдельным оператором верхнего тела вместо trailer процедуры. Сохранённый замер: `return_abi_empty_20260930_02/s «…» | — | — |
| `steps/defects.md:6890` | ABC | «…» 7); `sub` в значение — указатель как int; trailer `return: m` колонки 0 — ссылка как int; `return: s` (sub) «…» | — | — |
| `steps/defects.md:6931` | A | \| F-08 \| Trailer `return: X` у throw-ABI метода эмитировался как СТАТУС \| `1abafa4` (-133) \| | — | — |
| `steps/defects.md:6947` | AB | «…» в значение/`return: s` — located-отказ, trailer `return: m` — путь тела (`l2_emit_nullary_call` удалён), `f()` «…» | — | — |
| `steps/defects.md:6955` | A | «…» (`lm_p0_*registry*` в трёх копиях парсера + `parser_trailer_role.lm2`/`trailer_role_abi.lm1` + 6 инструментов), «…» | — | — |
| `steps/defects.md:6974` | C~ | «…» L1-синтаксис ловушки по пути (ladder-indentation cutter; отсутствующий `fputs(ind, l2_out)` перед типом — обе «…» | — | — |
| `steps/defects.md:7041` | A~ | «…» переменной, результата вызова и одного поля; trailer и тело — одно правило. `unit_s7_ret_field` (`return: h\p`, «…» | — | — |
| `steps/defects.md:7052` | AB~ | «…» построения — под knob обход строил хвост ДО трейлерного построения узла, и вызов или `return` в хвосте ломали «…» | — | — |
| `steps/defects.md:7062` | A~ | «…» `LM_P0_FRAME_DELIMITER_CLOSED` (16U) и `LM_P0_TRAILER_DELIMITER_CLOSED` (4U), а её `p0.h.lm1` их не определяет «…» | — | — |
| `steps/defects.md:7068` | AB~ | «…» только тело метода: повисший `return:` (трейлер P0) не обходился. У `rd`, чей единственный доступ — `return: «…» | — | — |
| `steps/defects.md:7069` | A~ | «…» (`l2_admit_return`) и как значение не проверяется: трейлер возвращает после допуска, тело проверяет поля только «…» | — | — |
| `steps/defects.md:8193` | A | <a id="t7-trailer-only-model-crash"></a> | — | — |
| `steps/defects.md:8194` | A | ### T7-TRAILER-ONLY-MODEL-CRASH — 2026-10-05, Opus, FIXED 2026-10-05 (Opus); было падение транслятора | — | — |
| `steps/defects.md:8228` | A | Свидетели, нативно, с обходом корня и с обходом методов. `unit_t7_trailer_only_never_invoked` — | — | — |
| `steps/defects.md:8229` | A | программа дефекта: транслируется и идёт. `unit_t7_trailer_only_copy`: у `make` свой `k` 50, копия | — | — |
| `steps/defects.md:8231` | A | даёт. `unit_t7_trailer_only_copy_indented` — та же программа с `return:` в теле, те же значения. | — | — |
| `steps/defects.md:8232` | A | `unit_t7_trailer_only_formals`: связанный и данный формалы рядом со свободным именем. Отказ | — | — |
| `steps/defects.md:8238` | A | ([журнал §78](fable-continuation-20261003.md#t7-trailer-only)). Гейты на этих байтах: ядро | — | — |
| `steps/defects.md:8279` | A | скрытого графа замыкания ([журнал §78](fable-continuation-20261003.md#t7-trailer-only)). | — | — |
| `steps/defects.md:9551` | A | `Type: name` по Q57, трейлеры P0, конструкция merge). Ограничение с позицией: имени, которое связывает | — | — |
| `steps/defects.md:10394` | A | COUNT сначала измеряет тело/trailer; добавленные ячейки получают координаты | — | — |
| `steps/defects.md:10410` | A | с trailer. Подробности — [журнал T7](t7-lexical-projection-20261008.md). | — | — |
| `steps/defects.md:10836` | A | <a id="mad-trailer-write"></a> | — | — |
| `steps/defects.md:10837` | A | ### MAD-TRAILER-WRITE — 2026-10-06, Opus (перепись K03 S1), OPEN | — | — |
| `steps/defects.md:10839` | A | `l2_mad_take_nested` (две записи `frw\trailer: 0`) стирает в исходном дереве написанный trailer вложенного `fn:` «…» | — | — |
| `steps/defects.md:10843` | A~ | применения читает голову и тело кадра, не trailer. | — | — |
| `steps/defects.md:10845` | A | Что нужно (ограниченный шаг): держать оба факта — самовозврат и trailer merge — в таблицах `l2_mad`, читатели | — | — |
| `steps/defects.md:10846` | A | `l2_ret_tr` пропускают такой trailer по ним, запись удалить. Свидетели: строки callable merge (`unit_t7_*`, | — | — |
| `steps/defects.md:11002` | C~ | L1 не разбирается (`source level decrease must be one step`), при сорока отступ шага — 324 пробела, | — | — |
| `steps/defects.md:11984` | A | ### TRAILER-CALL-THROW — 2026-11-04, Opus (срез 276), OPEN | — | — |
| `steps/defects.md:11986` | AB~ | `return: g()` в trailer на уровне открытия, `g` объявляет `throws: Bad`, а `catch: Bad ()` есть только в теле. «…» | — | — |
| `steps/defects.md:12397` | A | отказывает «stray trailer: the frame above is already closed»); ограда `---` читается двумя атомами `--` и `-`; | — | — |
| `steps/defects.md:12398` | C~ | перескок более чем на один уровень без отсекателя принимается (вне скобок и в фигурных скобках — ошибка разбора «…» | — | — |
| `steps/defects.md:12399` | C | «source level decrease must be one step unless a tail cutter is used»); пустой `Имя:` со строкой `end: Имя` даёт | — | — |
| `steps/defects.md:12418` | AD~ | Построитель чистого графа не сверяет цель трейлера `end:` с блоком, который тот закрывает, и не отвергает лишнюю | — | — |
| `steps/defects.md:12423` | D~ | как она написана, — это не дефект парсера. `end: Other` на уровне самого `Other` при открытом внутри `Point` | — | — |
| `steps/defects.md:12425` | A | [все трейлеры закрывают и более чем один уровень](https://gitlab.com/michael0xf/lmx/-/blob/6fed1308ba1c662c1f75aa0765a2cb85fb1c3edd/LMX_blog/2 «…» | — | — |
| `steps/defects.md:12430` | D | [свидетельство](witnesses/node-closers-construction-refusal-20261111/notes.md)).** Построитель сверяет цель `end «…» | — | — |
| `steps/defects.md:12431` | A~ | и отказывает записи с головой `end` или `until`, которую парсер не сделал трейлером (`lm_graph_frame_admitted`), | — | — |
| `steps/docs-edits-log.md:35` | I | Проверка MCP для редакции `1b5e9d5de`. Из рабочего клиента `lmx_dev` вернул разделы `names.visibility` и `graph. «…» | — | — |
| `steps/docs-edits-log.md:331` | AB | блоков: терминальный `return` закрывает определение только на уровне его открытия, `return` на уровне тела — «…» | — | — |
| `steps/docs-edits-log.md:430` | C | (ошибка 13 грамматики, закрытие блоков): `used += 1` (отступ 20) и следом `i += 1` (отступ 12). Между ними встав «…» | — | — |
| `steps/fable-checkpoint-20261003.md:98` | A | «…» dev/l2src_sandbox/tests/entry_trailer.lm2 | — | — |
| `steps/fable-checkpoint-20261003.md:299` | A | «…» dev/l2src_sandbox/tests/graph_shape_ns_source_trailer.lm2 | — | — |
| `steps/fable-checkpoint-20261003.md:353` | A | «…» dev/l2src_sandbox/tests/unit_ns_source_trailer_value_refused.lm2 | — | — |
| `steps/fable-checkpoint-20261003.md:456` | A~ | parser_trailer_role	l2trans produced no L1; see the log | — | — |
| `steps/fable-continuation-20261003.md:179` | A | five run green; `parser_alloc_port` and `parser_trailer_role` moved on to | — | — |
| `steps/fable-continuation-20261003.md:230` | A | «…» `unit_uniform_foreign_results`, `unit_uniform_aggregate`, `parser_trailer_role` \| CALL producer for foreign «…» | — | — |
| `steps/fable-continuation-20261003.md:429` | A | `unit_uniform_aggregate`, `parser_alloc_port` and `parser_trailer_role` pass. | — | — |
| `steps/fable-continuation-20261003.md:485` | A | The eight recovered rows are `parser_alloc_port`, `parser_trailer_role`, | — | — |
| `steps/fable-continuation-20261003.md:1183` | C | followed by two names out of order, and the root's own call; the trace is | — | — |
| `steps/fable-continuation-20261003.md:1191` | AB | `return:` trailer and a sub called by the root. | — | — |
| `steps/fable-continuation-20261003.md:1199` | C | refusals of a coordinate past the formals, of one coordinate supplied by two | — | — |
| `steps/fable-continuation-20261003.md:4353` | C | \| Two levels of returned definitions; the held callable named bare \| stops \| 106; 208 \| | — | — |
| `steps/fable-continuation-20261003.md:4698` | AB~ | «…» statement of the method's body or return trailer reads or assigns its name: the method has it only because some «…» | — | — |
| `steps/fable-continuation-20261003.md:5356` | C | «…» `unit_held_actual_two_models`: definitions made by two methods, one reading `n` and one reading `m`, and two «…» | — | — |
| `steps/fable-continuation-20261003.md:5374` | C | - Two definitions made by two methods that form alike, each reading the one | — | — |
| `steps/fable-continuation-20261003.md:6632` | C | whole of a value, a path of more than one step, a write. | — | — |
| `steps/fable-continuation-20261003.md:6697` | C | «…» `nochain` \| the same at a path of more than one step only \| `_deep_none_refused` is refused, `unknown field «…» | — | — |
| `steps/fable-continuation-20261003.md:6754` | C | formal's uses; measured by two probes outside the gate, a positive and a | — | — |
| `steps/fable-continuation-20261003.md:7933` | A | Codex's review, [section 78](#t7-trailer-only); | — | — |
| `steps/fable-continuation-20261003.md:7980` | A | ([T7-TRAILER-ONLY-MODEL-CRASH](defects.md#t7-trailer-only-model-crash)): | — | — |
| `steps/fable-continuation-20261003.md:7997` | A | <a id="t7-trailer-only"></a> | — | — |
| `steps/fable-continuation-20261003.md:7998` | A | ## 78. A trailer-only model of a callable merge; the source of the view's model operands (Codex's review OPUS-CO «…» | — | — |
| `steps/fable-continuation-20261003.md:8007` | A+ | the written trailer by the same optional-body/trailer contract as | — | — |
| `steps/fable-continuation-20261003.md:8009` | A~ | source identities and ordering. Do not manufacture a body, require a trailer | — | — |
| `steps/fable-continuation-20261003.md:8012` | A~ | neither executable body nor trailer distinct: its direct invocation still | — | — |
| `steps/fable-continuation-20261003.md:8017` | A | A method whose only line is its trailer `return:` (`fn: r () int`, then | — | — |
| `steps/fable-continuation-20261003.md:8024` | A~ | own steps (`l2_rw_methods_count`) take the same method: no body, the trailer | — | — |
| `steps/fable-continuation-20261003.md:8026` | A~ | neither a body nor a trailer crashed as a model too, in both its spellings | — | — |
| `steps/fable-continuation-20261003.md:8032` | A~ | 1. **The trailer alone.** The count and frame passes take a model with no body | — | — |
| `steps/fable-continuation-20261003.md:8034` | A | the written trailer walked. Both passes decide by the one condition, | — | — |
| `steps/fable-continuation-20261003.md:8036` | A~ | number of steps they made. No body is made, no trailer is required, the | — | — |
| `steps/fable-continuation-20261003.md:8039` | A~ | trailer the model makes no step, and the merge is refused where it stands, | — | — |
| `steps/fable-continuation-20261003.md:8047` | A | \| `unit_t7_trailer_only_never_invoked`, walked twin \| The defect's program translates and runs. \| | — | — |
| `steps/fable-continuation-20261003.md:8048` | A~ | \| `unit_t7_trailer_only_copy`, walked twin \| `make`'s own `k` is 50; the copy reads the unit's 9 before and afte «…» | — | — |
| `steps/fable-continuation-20261003.md:8049` | A | \| `unit_t7_trailer_only_copy_indented`, walked twin \| The same program with the return in `r`'s body: the same «…» | — | — |
| `steps/fable-continuation-20261003.md:8050` | A | \| `unit_t7_trailer_only_formals`, walked twin \| A bound and a given formal beside the free name: 5 + 1 + 9 in «…» | — | — |
| `steps/fable-continuation-20261003.md:8063` | A~ | \| `f6a3d277` itself \| no fix \| every trailer-only program and the descriptor: the translator crashes (139); the «…» | — | — |
| `steps/fable-continuation-20261003.md:8064` | A | «…» crash turned into a refusal \| the three trailer-only programs refused; the indented twin runs \| | — | — |
| `steps/fable-continuation-20261003.md:8065` | A~ | «…» \| an empty step made where there is no trailer \| `unit_t7_descriptor_model_refused` translates and runs \| | — | — |
| `steps/fable-continuation-20261003.md:8066` | A | «…» the frame pass skips a body-less model's trailer \| "internal: a method's steps changed between the passes" on «…» | — | — |
| `steps/fable-continuation-20261003.md:8744` | A | That holds at a trailer's return (`l2_emit_ret_tr`) and at a `return:` | — | — |
| `steps/fable-continuation-20261003.md:8761` | A | «…» returns its opaque formal as a Model by its trailer: a Model 4; an Other 9, by name; a Thin refused where `back «…» | — | — |
| `steps/fable-continuation-20261003.md:8771` | A | inside a body still stopped the process, because only the trailer's emitter | — | — |
| `steps/fable-continuation-20261003.md:8779` | A | \| `notrailer` \| the trailer's refusal as `implements` \| natively the run stops at "lmx: invariant: an admission «…» | — | — |
| `steps/fable-continuation-20261003.md:8858` | AB | - **The admission.** At both return emitters, a trailer's and a body | — | — |
| `steps/fable-continuation-20261003.md:9240` | C~ | «…» loops \| at twenty the L1 does not parse ("source level decrease must be one step"); at forty the step's indenta «…» | — | — |
| `steps/fable-continuation-20261003.md:9652` | C | by two. | — | — |
| `steps/fable-continuation-20261003.md:10215` | C | unpublished cell. Nothing about two levels is a language restriction, and | — | — |
| `steps/fable-continuation-20261003.md:10332` | C | «…» `---` \| P0 error 13, "source level increase must be one step", at the level-2 item \| | — | — |
| `steps/fable-continuation-20261003.md:10632` | A~ | «…» `l2_mad_take_nested` (two sites) \| `frw\trailer: 0`: the written trailer of a nested `fn:` in a callable merge' «…» | — | — |
| `steps/fable-continuation-20261003.md:10664` | AE | \| boundary: P0 trailers (`end: t`, `until: c`, terminal return) \| 9 \| - \| | — | — |
| `steps/fable-continuation-20261003.md:10736` | A~ | «…» `break`/`continue` (no argument, inside a loop), the trailer words (a stray trailer), a run-time `table`, | — | — |
| `steps/fable-continuation-20261003.md:10771` | A | trailer and statement words, two type words, a callable with a formal, a nullary callable, a named Structure): «…» | — | — |
| `steps/fable-continuation-20261003.md:10888` | A | «…» \| the method `test` \| `mytest` (method, trailer, calls, paths `mytest\x`, the callable type of `test2 (mytest: «…» | — | — |
| `steps/fable-continuation-20261003.md:10890` | A~ | «…» `dev/l2src_sandbox/parser_text_heap.lm2`, `parser_trailer_role.lm2` \| the formal `size_t: length` \| `textLength «…» | — | — |
| `steps/fable-continuation-20261003.md:11154` | A~ | «…» immutable, independent (4) removed; the trailer's spelling `end` (1) kept, a boundary \| | — | — |
| `steps/fable-continuation-20261003.md:11155` | AB | «…» and its close (`fn`/`sub`, `return`/`end` trailers); a bare `fn`/`sub` meets the header's count \| | — | — |
| `steps/fable-continuation-20261003.md:11172` | A~ | «…» merge operand` at j); until, end: P0's trailers; fn, int, size_t, char: field declarations in x; return: x's «…» | — | — |
| `steps/fable-continuation-20261003.md:11361` | A | «…» `unit_k03_vis_unit_declares_tail` ("unsupported trailer" at Foo's definition) \| | — | — |
| `steps/fable-continuation-20261003.md:11468` | A | \| m11 the identifier-only clause back in l2_head_absent \| the two `Later:` refusals ("unsupported trailer") \| | — | — |
| `steps/fable-continuation-20261003.md:11615` | A~ | no head above it known; the shape of a tail, the number of arguments, parentheses or a trailer choose no later | — | — |
| `steps/fable-continuation-20261003.md:11910` | C | «…» an own fn inside a factory's if-block (parse error 13) or fm; same-named | — | — |
| `steps/final-copy-map-20261021.md:30` | C | Attempt01 lacked one L1 tail cutter (parse13 at2422);its log is preserved, | — | — |
| `steps/free-names.md:291` | A | - Этим же срезом сняты спуски `l2_bind_node`/`l2_bind_struct` в trailer — мёртвый код по M55 (REVIEW 3ed919e). | — | — |
| `steps/free-names.md:309` | A | - `unit_named_struct_guard_call_refused` — «unsupported trailer» 7:1. `q` теперь свободное имя, поэтому говорит | — | — |
| `steps/free-names.md:331` | A~ | - Спуски в trailer сняты без единого различия. | — | — |
| `steps/gate-fallback-audit-20260926.md:41` | A~ | Код типа `10` (LmP0TrailerRole, снят в `a2cf69eb`) ещё принимается как числовой (:6283, :6285, :15032) — никто «…» | — | — |
| `steps/gate-fallback-audit-20260926.md:45` | A~ | «…» пространстве типов формалов и результатов — `LmP0TrailerRole`; его писатели (`\out_ty: 10`, `l2_m_ret[…]: 10`) «…» | — | — |
| `steps/gate-measure-20260927.md:54` | A~ | «…» `parser_text_port`, `parser_text_views`, `parser_trailer_role`; чаще всего «unknown type» на голом `LmP0*` — «…» | — | — |
| `steps/gate-measure-20260927.md:101` | A | - **`parser_trailer_role.lm2`** — 3 голых `LmP0TrailerRole`/`LmP0Node`/… → `c.*`; переводится начисто. | — | — |
| `steps/gate-measure-20260927.md:164` | AB~ | «…» отвергнут ЕЩЁ раньше (:15875, «unsupported trailer»), так что разыменование `fr\body\first_field` на :15891 «…» | — | — |
| `steps/gate-measure-20260927.md:192` | A~ | «…» парсера — `parser_alloc_port`, `parser_trailer_role`, `parser_text_heap` — остаются в корне песочницы строками «…» | — | — |
| `steps/gate-measure-20260927.md:203` | AB~ | «…» тела (`l2_mad_is_return`); (б) висящий на трейлере хозяина или на трейлере вложенного `fn:` (`l2_mad_trailer_re «…» | — | — |
| `steps/gate-measure-20260927.md:205` | A~ | 4. **`l2_rw_trailer`** для T6/T6b-хозяина не строит обычный `[ret, V]` — делегирует новой `l2_rw_mad_trailer`/`l «…» | — | — |
| `steps/gate-measure-20260927.md:229` | A~ | «…» `len`, `read_only`, `m`, `twice`, `lm_p0_trailer_role` и др.), не патология и не сосредоточено в одном месте. | — | — |
| `steps/gate-measure-20260927.md:236` | A~ | «…» грепу — «check derived readings»): `parser_trailer_role.lm2:41` — `ch: text[i]`, чтение элемента массива (`l2_r «…» | — | — |
| `steps/generated-diagnostic-migration-20260930.md:174` | A | \| `unit_return_literal_trailer_overflow` \| `4:1` \| Int result literal range in trailer form, with another method «…» | — | — |
| `steps/generated-diagnostic-migration-20260930.md:176` | AB | «…» `fn`, retaining the respective profile/body/trailer/beside-another-method distinction, and invoke it from a «…» | — | — |
| `steps/generated-diagnostic-migration-20260930.md:283` | C | must remove and duplicate the driver-completion marker. Strict-product mutants must make either translator fail «…» | — | — |
| `steps/implements-runtime-cases-20261111.md:334` | C | доходит исполнение. При открытии namespace остаётся один проход по одному уровню чистого графа — только | — | — |
| `steps/implements-s7.md:76` | A~ | «…» поля `Plain`: та же фраза, frame=take. Trailer `return: h\p` эмиттер не диагностирует; `l2_check_ret_tr` отказы «…» | — | — |
| `steps/implements-s7.md:94` | A~ | «…» `l2_admit_implements(cand, req, req)`. Одно правило для trailer и для тела. cand — тип имени, тип связанной «…» | — | — |
| `steps/interpreter-throw-20261010.md:51` | A | «…» and a method whose whole text is its trailer, | — | — |
| `steps/interpreter-throw-20261010.md:52` | A | are marked (`l2_body_throws`, `l2_trailer_throws`). Witnesses | — | — |
| `steps/interpreters-callable-parity-t6t7.md:11` | C | вхождения: двухшаговый parent у материализованной части, две копии, явный | — | — |
| `steps/interpreters-callable-parity-t6t7.md:268` | A~ | КОНСТРУИРОВАНИЯ, не вызова) плюс новая ветка `l2_rw_may`/новая ветка в `l2_rw_trailer` для | — | — |
| `steps/interpreters-callable-parity-t6t7.md:310` | A~ | функция-конструктор + новая ветка `l2_rw_may`/`l2_rw_trailer`), не в теле хозяина. Т7 | — | — |
| `steps/k01-selector-identity-20261001.md:189` | A | `l2_p0_0 ->[0] x`. The trailer/return value of a number result goes | — | — |
| `steps/k02-merge-values-20261001.md:414` | C~ | "tail-cutter target is not valid for this receiver"), so the two spellings cannot be compared there. | — | — |
| `steps/k03-head-roles-20261001.md:189` | A | trailer is refused" — under Q58 it IS the definition of q holding the retained call, the block form | — | — |
| `steps/k03-head-roles-20261001.md:192` | AB~ | executing `q`; the frame is closed by the level cut alone (the "declarations without return/trailer" | — | — |
| `steps/k03-head-roles-20261001.md:205` | AB~ | still needed ("declarations without return/trailer" is covered by `unit_named_struct_call_body_retained`: | — | — |
| `steps/l1-l2-migration.md:72` | A~ | «…» colon Frame`, `unsupported statement atom`, trailer, `@(TYPE) name`) — recorded, not turned into L1 rules excep «…» | — | — |
| `steps/l3-activation-plan.md:109` | B~ | «…» through lexical child Structures to the final field slot (numbers allowed only as occurrence-relative indices). «…» | — | — |
| `steps/l3-migration-inventory.md:112` | A | \| `parser node already has a trailer` \| `l1src/parser.lm1:3380` \| | — | — |
| `steps/l3-migration-inventory.md:125` | A | «…» at 476:1) \| `parser node already has a trailer` \| Language / translator \| | — | — |
| `steps/load-dirty-type-vs-spec.md:31` | A~ | «…» graph fields merely by being arguments.» Trailer `return:` потребляет аргумент; indentation не делает его отдел «…» | — | — |
| `steps/load-dirty-type-vs-spec.md:33` | AB~ | «…» `lmx_call.h.lm1`). Отдельного слота «ссылка на аргумент trailer return» в записи нет. Интерпретатор, который «…» | — | — |
| `steps/load-dirty-type-vs-spec.md:35` | A~ | «…» интерпретатор должен читать те же узлы тела и trailer. Автор 2026-09-20 поручил добавить в граф поля, **ссылающ «…» | — | — |
| `steps/local-method-declaration-collection-20261009.md:96` | A~ | dedent lacked its required trailer. No C/binary was made; this is a failed | — | — |
| `steps/local-method-declaration-collection-20261009.md:97` | A~ | patch, not a language defect or a live mutant. The missing trailer was fixed. | — | — |
| `steps/local-method-declaration-collection-20261009.md:120` | A | Candidates06/07 missed a required L1 multi-level-dedent trailer in the new | — | — |
| `steps/local-method-declaration-collection-20261009.md:309` | A~ | sequence. No parser change, invented trailer or positional exception is added. | — | — |
| `steps/local-method-declaration-collection-20261009.md:364` | B~ | OPEN; this bounded return-cut repair does not certify a complete source codec. | — | — |
| `steps/merge-parts-193.md:122` | B | - At `return: addN` in makeAdder, the translator knows addN's free names from the enclosing | — | — |
| `steps/merge-parts-193.md:543` | AB | - the return trailer → the last step: `[ret, V]`, or the RET record for a `sub`'s bare `return`; | — | — |
| `steps/merge-parts-193.md:575` | A | - `unit_walk_trailer`: | — | — |
| `steps/merge-parts-193.md:576` | A | - trailers: a `sub`'s bare return, `return: one` (a call), `return: x + 1`; | — | — |
| `steps/merge-parts-193.md:587` | A | - the sub trailer's RET record; | — | — |
| `steps/named-actuals.md:28` | AB | «…» именованных Structure включительно) и `return`-trailer, а тела вложенных методов — как | — | — |
| `steps/named-actuals.md:109` | A | - `unit_named_actual_trailer` — именованный вызов в хвосте `return:` метода (P0 вешает хвост на кадр метода, «…» | — | — |
| `steps/named-struct-audit.md:3` | AB~ | «…» может закрывать именованную Structure как trailer; N5 — потребитель результата исполняет результатный callable; «…» | — | — |
| `steps/named-struct-audit.md:9` | ADE~ | \| (a) P0 `lm_p0_trailer_role_accepts_target` (`dev/l2src_sandbox/l1src/parser.lm1` :638; `l1src/parser.lm1` :637 «…» | — | — |
| `steps/named-struct-audit.md:12` | ABD~ | «…» не принимают Structure, закрытую return-trailer'ом. \| | — | — |
| `steps/named-struct-audit.md:15` | ABC~ | \| (f) trailer `return: m` колонки 0 vs `return: m` в теле \| trailer — расходится (ссылка как int: entry −1941991 «…» | — | — |
| `steps/named-struct-audit.md:20` | BD~ | - C1: какой Frame закрывает terminal `return` — P0 без имён: `S:` + вертикальное тело + `return: 9` совпадает «…» | — | — |
| `steps/named-struct-audit.md:26` | A~ | «…» callable without a result has no value». Trailer `return: m` идёт путём тела. Отказ `return: s` убирает эмиссию «…» | — | — |
| `steps/named-struct-audit.md:27` | A | 3. **P0 terminal return (после C1).** `lm_p0_trailer_role_accepts_target` берёт решённую таблицу; удалить шесть «…» | — | — |
| `steps/named-struct-audit.md:28` | AB~ | «…» `l2_unit_role` принимает sub/fm/S, закрытые return-trailer'ом; `fm` — либо пункт дизайна (N2 результат-структур «…» | — | — |
| `steps/named-struct-audit.md:36` | A~ | «…» реестр (6 заглушек, 3 места вызова, строки «trailer.*» в `lm_p0_trailer_role_from_payload`); fallback «fn» по «…» | — | — |
| `steps/named-struct-audit.md:37` | D~ | «…» формы «именованная Structure только с `end: S`»; `l2_fn_close` принимает return или `end: name/head`; ветка «…» | — | — |
| `steps/named-struct-exec.md:11` | B | Автор, `LMX_blog/2026-09-24.md`, «Q19.1: какой Frame закрывает terminal `return`» (чат fable 2026-09-24): | — | — |
| `steps/named-struct-exec.md:14` | B~ | любая структура не закрыввается return. Закрываеться return может только callable-структура (любая), без аргумен «…» | — | — |
| `steps/named-struct-exec.md:30` | AB~ | У именнованной структуры может быть только "return" без аргументов и в качестве trailer -- тоже | — | — |
| `steps/named-struct-exec.md:58` | AB~ | из трёх полей: кадр `size_t`, кадр `n`, **атом** `return`; trailer'а нет. | — | — |
| `steps/named-struct-exec.md:59` | AB | - тот же `Counter:` и `return` в колонке 0 — `frame "Counter"`, тело из двух полей и **trailer** | — | — |
| `steps/named-struct-exec.md:60` | AC | `Tail cutter trailer spelling="return" fields=0` — как `return: 0` в колонке 0 у `fn:`. | — | — |
| `steps/named-struct-exec.md:61` | A | - `Counter:` … `end: Counter` — trailer `spelling="end"`. | — | — |
| `steps/named-struct-exec.md:70` | AB | «…» оператор, `return` в колонке 0 \| «unsupported trailer» (1:1) \| роль 0: оператор E с trailer'ом \| | — | — |
| `steps/named-struct-exec.md:77` | ABD | 1. **Trailer голого `return` закрывает именованную Structure, как `end: Name`** — Q19.1 и уточнение («любая … | — | — |
| `steps/named-struct-exec.md:78` | A | включая тип "именованная структура"»). Роль 5 — и для кадра с этим trailer'ом. `return` с отступом — оператор | — | — |
| `steps/named-struct-exec.md:79` | AB~ | тела; у не-`fn` допустим только голый («может быть только "return" без аргументов … и в качестве trailer»). | — | — |
| `steps/named-struct-exec.md:113` | AB | \| 1. trailer `return` закрывает именованную Structure; тело принимает операторы \| `unit_named_struct_return_refu «…» | — | — |
| `steps/named-struct-exec.md:114` | A~ | ` следом — «unsupported trailer»), `unit_named_struct_stmt_refused` («a Structure reference field needs a name») «…» | — | — |
| `steps/named-struct-exec.md:122` | A~ | `l2_unit_role`: роль 5 и у кадра, закрытого trailer'ом голого `return` (`l2_ns_ret_closed`). P0 вешает `return` «…» | — | — |
| `steps/native-call-context-20261021.md:23` | A | An ordinary declared-Model statement/control-body/trailer return passes this | — | — |
| `steps/native-call-context-20261021.md:138` | A~ | runtime callable classes. Trailer code uses the same worker; no new dedicated | — | — |
| `steps/native-call-context-20261021.md:139` | A | runtime-selected trailer witness is claimed. | — | — |
| `steps/native-place-store-20261021.md:28` | B | cursor also returns the final field place when a path ends in NAME after | — | — |
| `steps/native-result-producer-20261021.md:24` | AB | Statement return, return from a control body, trailer and returned-construction | — | — |
| `steps/native-selfbuild-20260930.md:1522` | C | `catch_pointer_20260930_final` stopped on an L1 nested-body cutter syntax error | — | — |
| `steps/native-selfbuild-20260930.md:1786` | A | text-observer debt. Empty `sub` trailer attachment is also still OPEN in | — | — |
| `steps/native-selfbuild-20260930.md:1861` | A | `unit_walk_recursion`, `unit_walk_loop`, `unit_walk_trailer` and | — | — |
| `steps/native-selfbuild-20260930.md:2485` | C | A complete repair must close this runtime projection as well as native | — | — |
| `steps/next-phase-195.md:57` | AB | - :240–:244: the P0/native/interpreter gates for `return` trailers and the bare `f` executing a named | — | — |
| `steps/next-phase-195.md:121` | C~+ | «…» test headers compile, so they could go one step further to gcc (toolchain level); optional \| | — | — |
| `steps/path-full-cursor-20261019.md:244` | C~ | исправил prototype.15 дополнительно обнаружил отсутствующий tail cutter | — | — |
| `steps/path-full-cursor-20261019.md:246` | C | 16 добавляет явный cutter для обоих producer. | — | — |
| `steps/plan-audit-20260927.md:16` | B | \| 244 \| 241 \| P0: голый `return` закрывает sub/fm/Structure \| DONE \| `c8e52478`, D-16 `2bbe8a0e` \| | — | — |
| `steps/predef-result-type-inventory.md:60` | C | P0 shape, confirmed by TWO independent readings that agree exactly: the real method-registration | — | — |
| `steps/prepared-application-actuals-20261022.md:108` | A | trailers, nonnumeric receiving, own-storage ABI/descriptor/leaf projection, | — | — |
| `steps/prepared-index-analysis-20261022.md:29` | A | It preserves scopes,for-body hosts,independent call bodies and trailers. An | — | — |
| `steps/prepared-primary-bodies-20261022.md:4` | A | trailer before lexical or effect analysis selects the head's role. It builds | — | — |
| `steps/prepared-primary-bodies-20261022.md:13` | A | prepared field lists for a Frame's written body and trailer and borrows the | — | — |
| `steps/prepared-primary-bodies-20261022.md:26` | A | The common recursive copy operation covers the new body and trailer owners. | — | — |
| `steps/prepared-primary-bodies-20261022.md:42` | A | keeps the ordinary control-body scope and trailer handling rather than | — | — |
| `steps/prepared-primary-bodies-20261022.md:61` | AB | return trailer and an ordinary separate `else` Frame, and scope balance. | — | — |
| `steps/prepared-primary-bodies-20261022.md:66` | A | an incorrect one-root/trailer assumption, its bounded abort, and the | — | — |
| `steps/prepared-primary-bodies-20261022.md:98` | A | body-level trailer contracts also require that same complete plan; this | — | — |
| `steps/q54-trailer.md:1` | A~ | # Q54: `until` и объявление без замыкателя (OPUS-Q54-TRAILER-20260929-13) | — | — |
| `steps/q54-trailer.md:26` | ACE | - `readLoop:` + тело + `until: c` — Frame `readLoop` с хвостом `Tail cutter trailer spelling="until"`; | — | — |
| `steps/q54-trailer.md:37` | AE | - `readLoop:` + `until:` — отказ «unsupported trailer»; | — | — |
| `steps/q54-trailer.md:40` | A | - именованная Structure в теле метода отказана даже с `end:` («unsupported trailer») — прежний пробел (семейство | — | — |
| `steps/q54-trailer.md:78` | DE | (`l2_tail_is_structure`), чем бы её ни закрыли: `end: Name`, голый `return`, `until:`, отступ — граница P0. | — | — |
| `steps/q54-trailer.md:101` | A | 3 (прежде отказ «unsupported trailer»); | — | — |
| `steps/q54-trailer.md:112` | D | — форма «определения», закрытого `end:`). | — | — |
| `steps/q54-trailer.md:123` | A | root», «unsupported trailer»); | — | — |
| `steps/q54-trailer.md:141` | E | «…» §17 (RU/EN): анонимное тело, закрытое `until:`, — встроенный цикл с постусловием; именованный Frame, | — | — |
| `steps/q54-trailer.md:142` | E | закрытый `until:`, — обычная именованная Structure, чьё тело — этот цикл, исполняемый только явным вызовом. | — | — |
| `steps/q54-trailer.md:1099` | A | trailer» на блоке); | — | — |
| `steps/q54-trailer.md:1111` | A | `unit_root_struct_call2_refused` («unsupported trailer» на блоке, в режиме обхода — код 3221226356, STATUS_HEAP_ «…» | — | — |
| `steps/q54-trailer.md:1127` | D | ## 27. Тикет 18: `f:` + `end: f` — явно закрытое пустое вертикальное тело | — | — |
| `steps/q54-trailer.md:1131` | C | конце. Почему: строка `end: f` принимается хвостовым срезом (tail cutter) пустого кадра `f` — роль END, цель | — | — |
| `steps/q54-trailer.md:1132` | A | «…» (трассировка копии парсера) — и вешается ему трейлером `end` с одним атомом | — | — |
| `steps/q54-trailer.md:1133` | AC | `f`, флаги трейлера TAIL_CUTTER\|COLON. Флаг явного закрытия `LM_P0_FRAME_DELIMITER_CLOSED` ставит только раздели «…» | — | — |
| `steps/q54-trailer.md:1135` | A~ | «…» файла и отступ-возврат никакого события трейлера не дают: явное закрытие в | — | — |
| `steps/q54-trailer.md:1136` | C | потоке отличимо — это принятый tail cutter `end:` на самом пустом кадре. | — | — |
| `steps/q54-trailer.md:1141` | AC | «…» MIX-вложения. Пустой colon-кадр, чей трейлер — tail cutter `end:` (слово `end`, флаг COLON) ровно с | — | — |
| `steps/q54-trailer.md:1143` | A~ | `LM_P0_FRAME_DELIMITER_CLOSED` — тот флаг, что ставит `---`, — и трейлера не хранит: закрытие — синтаксис, не «…» | — | — |
| `steps/q54-trailer.md:1144` | A~ | значения. Разбор потока не изменён (трейлер вешается как у непустого тела). | — | — |
| `steps/q54-trailer.md:1145` | D | «…» Правило одно для любой головы и уровня; `end: h` с другой целью, голый `end`, `return` и незакрытый `f:` (конец «…» | — | — |
| `steps/q54-trailer.md:1146` | A | следующая строка) — по-прежнему 32. Непустое тело с `end: f` хранит трейлер, как раньше. | — | — |
| `steps/q54-trailer.md:1147` | A~ | - Слово роли в трейлере хранится без двоеточия (двоеточие — флаг COLON), поэтому `end` сверяется тем же сопостав «…» | — | — |
| `steps/q54-trailer.md:1148` | A | имён с разрешённым голым словом (`lm_p0_text_has_prefix_name(..., "end", 1)`); `lm_p0_trailer_role` читает всю | — | — |
| `steps/q54-trailer.md:1165` | D | «…» L2: транслятор с новым парсером (`d:` + `end: d` в методе и на корне) выдаёт L1 байт в байт как `d()`, `d: ()` | — | — |
| `steps/q54-trailer.md:1179` | A | «…» `LM_P0_FRAME_DELIMITER_CLOSED 16U` и `LM_P0_TRAILER_DELIMITER_CLOSED 4U`. Они добавлены на | — | — |
| `steps/q54-trailer.md:1190` | A | `LM_P0_TRAILER_DELIMITER_CLOSED` undeclared; после — 0 ошибок, в порождённом `p0.lm1.h` оба определения. | — | — |
| `steps/qualifier-receivers-20261010.md:271` | A | inputs and graph shape; after the ordinary inputs the record carries a trailer -- the result's leaf slots | — | — |
| `steps/qualifier-receivers-20261010.md:274` | A | the trailer and runs the merge (`lmx_walk_merge_run`, the former body of `lmx_walk_merge_map`) with the | — | — |
| `steps/qualifier-receivers-20261010.md:280` | A | `l2_rw_merge`) emits the trailer (`l2_rw_merge_qualify_trailer`) and its witnesses; the located refusal at | — | — |
| `steps/qualifier-receivers-20261010.md:296` | A~ | «…» unqualified PRIM entry while emitting the trailer -> the kernel's decode is off and unit_rr2_qualified_merge_ro «…» | — | — |
| `steps/raw-index-store-20261021.md:153` | C | Preparation failures are retained separately: build01/02 L1 tail cutters, | — | — |
| `steps/receiver-routes-census-20261010.md:90` | A | qualifier trailer, the hidden row written then returned -- at the root and in methods under `--walk-methods` | — | — |
| `steps/receiver-routes-census-20261010.md:456` | C~ | «…» the spelling; M6 (every kind-6 field has two levels): unit_arrarr_field_depth_merge_refused translates and unit «…» | — | — |
| `steps/receiver-routes-census-20261010.md:526` | A | (`unit_arr_path_bounds_refused`'s pattern). A body or a trailer with an index step below the first level marks «…» | — | — |
| `steps/receiver-routes-census-20261010.md:560` | C | «…» (`@ m\mainArgs[1][0]`, the address of a two-step element) and runs to exit 1 | — | — |
| `steps/receiver-routes-census-20261010.md:595` | C | one step of the walked root) reads the Array place -- an own Array of the body being built, seen and placed -- «…» | — | — |
| `steps/receiving-coordinate-refinement-20261020.md:102` | C~ | Runtime88 attempt01 не создал C из-за L1 multi-dedent;02 добавляет tail cutter. | — | — |
| `steps/review-log.md:624` | A~ | «…» больше не пропускает не-атом мимо допуска. Trailer/тело `return: h\p` при Structure-результате — located «a «…» | — | — |
| `steps/review-log.md:628` | AB~ | «…» переводится, exit 0, у старого и нового; trailer `return: mk()` с `mk () Plain` в `pass () Equatable` — тоже «…» | — | — |
| `steps/review-log.md:644` | A | «…» `l2_admit_implements(cand, req, req)`. Trailer и тело — одно правило. `unit_s7_ret_name` и `unit_s7_ret_call` «…» | — | — |
| `steps/review-log.md:650` | A~ | «…» (`l2_actual_ns` → `l2_nsf_ref`); одно правило для trailer (`l2_check_ret_tr` :2767) и тела (`l2_check_body` «…» | — | — |
| `steps/review-log.md:886` | C~ | «…» Sonnet, §GATE «tracked tree чист»: сняты пять маркеров закрытого чекпоинта (`OWNED_BY_GROK_C_DOOR_UNIFY-2026092 «…» | — | — |
| `steps/review-log.md:990` | A~ | «…» пространстве типов формалов/результатов (`LmP0TrailerRole`; писатели `\out_ty: 10`, `l2_m_ret[…]: 10` сняты «…» | — | — |
| `steps/review-log.md:994` | A~ | «…» отличается только снятой фразой заголовка «LmP0TrailerRole is that same header's typedef int (…), not intern16. «…» | — | — |
| `steps/review-log.md:1088` | A~ | «…» `a2cf69eb`, здесь пропущенная), `parser_trailer_role.lm2` (3 → `c.*`), `parser_text_heap.lm2` (4 → `c.LmP0Text` «…» | — | — |
| `steps/review-log.md:1092` | A~ | «…» `RootSource` — `parser_alloc_port`, `parser_trailer_role`, `parser_text_heap` — OK), L3 11/11 (имена 69/128), «…» | — | — |
| `steps/review-log.md:1154` | C~ | «…» (`[c.LM_P0_…]` → `[LM_P0_…]`), других строк 0; перескоков «перевод ↔ отказ» 0; 40 файлов не перевёл ни один «…» | — | — |
| `steps/review-log.md:1246` | C~ | «…» контролем ровно в одном файле — этой строке, перескок «отказ → принят»; остальные 684 тождественны. Ветвь слота «…» | — | — |
| `steps/review-log.md:1287` | AB~ | «…» возврат» (поле `return: model`; висящий на трейлере хозяина или вложенного `fn:`; вложенный `fn:` — единственно «…» | — | — |
| `steps/review-log.md:1295` | C~ | «…» ровно в 8 файлах — тех же восьми хозяевах (перескок «перевод → отказ»), без knob — в тех же 8 только текстом «…» | — | — |
| `steps/review-log.md:1323` | C~ | «…» ровно в одном файле без knob — этой строке (перескок «отказ → принят»), под knob — ни в одном (обходчик отказыв «…» | — | — |
| `steps/review-log.md:1347` | AB~ | «…» (`l2_check_body`, рядом с проверкой литерала) и в трейлере (`l2_check_ret_tr`), Structure-результат — admission «…» | — | — |
| `steps/review-log.md:1349` | A~ | «…» две — выпуска, обе пары симметричны телу/трейлеру; `l2_ret_ft` — единственное место, где код результата приводи «…» | — | — |
| `steps/review-log.md:1355` | A~ | «…» `l2_check_ret_tr`, то есть проверка возврата в трейлерной форме, эмиттер не тронут): корпус в обоих режимах «…» | — | — |
| `steps/review-log.md:1361` | A~ | 3. Трейлерная форма `return: v` (колонка 0) с непомещающимся значением свидетеля не имеет: `_range` и `_catch` «…» | — | — |
| `steps/review-log.md:1365` | AB~ | «…» вызывающего, Entry 7; `unit_s4_ret_conv_range_trailer` — `return: b` как трейлер метода (без `end:`), то есть «…» | — | — |
| `steps/review-log.md:1367` | A~ | «…» способа вызова, что и показал запуск), трейлерная форма с непомещающимся значением — теперь красная по запуску, «…» | — | — |
| `steps/review-log.md:1373` | A~ | «…» `unit_s1_merge_profiles_uncaught`, `unit_s1_merge_uncaught`, `unit_s1_trailer_value`), без других строк. Twin «…» | — | — |
| `steps/review-log.md:1377` | A | «…» `unit_s4_ret_conv_merge_catch` (Entry 7) и `unit_s4_ret_conv_range_trailer` (Thrown 3) — OK), L3 11/11 (имена «…» | — | — |
| `steps/review-log.md:1379` | A~ | «…» `unit_s1_merge_profiles_uncaught`, `unit_s1_merge_uncaught`, `unit_s1_trailer_value`) — проверил построчно: «…» | — | — |
| `steps/review-log.md:1413` | C~ | «…» переводит (корпус показывает регрессию как перескок «отказ → перевод»); отказов 385 → 374 и 408 → 397; верхний «…» | — | — |
| `steps/review-log.md:1415` | C~ | «…» парой обходятся с ребром вместо native), перескоков нет, остальные 712 тождественны: граница «корень — да, тела «…» | — | — |
| `steps/review-log.md:1463` | A~ | «…» свойство корпуса. Измеренное место `parser_trailer_role.lm2:41` — это `ch: text[i]`, чтение элемента `const: «…» | — | — |
| `steps/review-log.md:1529` | AB~ | «…» `l2_mad_returns_number` (кадр `return`, трейлер кадра, трейлер Structure, вложенные поля); проверка стоит в «…» | — | — |
| `steps/review-log.md:1550` | AB~ | «…» и нет ни другого `return`-оператора, ни трейлерного возврата — так же, как её находит `l2_mad_host_body`); `l2_ «…» | — | — |
| `steps/review-log.md:1709` | A~ | «…» `LM_P0_FRAME_DELIMITER_CLOSED` и `LM_P0_TRAILER_DELIMITER_CLOSED`, а `p0.h.lm1` песочницы их не определяет; «…» | — | — |
| `steps/review-log.md:1722` | AB~ | «…» объявление/построение не исполняет), Q19.1 (`return`-trailer закрывает любую callable-Structure; у не-`fn` — «…» | — | — |
| `steps/review-log.md:1738` | ABCD~ | «…» обеих копий парсера: `return` в колонке 0 — trailer `Tail cutter spelling="return"` на `Counter:`, с отступом «…» | — | — |
| `steps/review-log.md:1751` | AB~ | «…» `l2_unit_role` даёт роль 5 и кадру, закрытому trailer'ом голого `return` (`l2_ns_ret_closed`: trailer `return` «…» | — | — |
| `steps/review-log.md:1753` | AD~ | «…» n`) — переводится (прежде «unsupported trailer»); оператор после `return` в теле с `end: Counter` — переводится «…» | — | — |
| `steps/review-log.md:1817` | A~ | «…» LM_P0_FRAME_DELIMITER_CLOSED 16U` и `define: LM_P0_TRAILER_DELIMITER_CLOSED 4U` — заголовок песочницы снова «…» | — | — |
| `steps/review-log.md:2194` | AB~ | «…» (обход `uses` не читал висящий `return:` — трейлер P0, класс D-92/D-104; `l2_uses_walk_body`; свидетель `unit_d «…» | — | — |
| `steps/review-log.md:2196` | A~ | «…» перепись класса (15 из 24 обходчиков без трейлера, 13 разобраны). Свидетельства ведущего привязаны к байтам: «…» | — | — |
| `steps/review-log.md:2207` | AB~ | «…» D-110 «остаётся», как записано; класс P0-трейлера — кандидат на одну общую точку («обход кадра = тело + трейлер «…» | — | — |
| `steps/review-log.md:2212` | AB~ | «…» результата записывает значение до выхода (трейлер и тело). Попутно D-111 (FIXED): значение `return:` метода «…» | — | — |
| `steps/review-log.md:2411` | A~ | «…» (`unit_named_struct_exec_else` — случай P59, было «unsupported trailer»; `unit_s7_prim_table_nodesc_prim` как «…» | — | — |
| `steps/review-log.md:2502` | A~ | «…» принята, оба режима. Строка `unit_named_actual_trailer` (именованный вызов в хвосте `return:`) закроет ветвь. | — | — |
| `steps/review-log.md:2508` | AB | «…» в хвосте `return:` (`unit_named_actual_trailer`), и такая же для `sub` в форме оператора (P62 d) — сегодня gate «…» | — | — |
| `steps/review-log.md:2524` | A~ | «…» копией с 16 слотами), `unit_named_actual_trailer` (именованный вызов в хвосте `return:` метода — M54/P62 c; «…» | — | — |
| `steps/review-log.md:2526` | A~ | «…» блок: M55 показывает два спуска привязки в trailer, которых не достигает ни одна gated строка, ни один файл «…» | — | — |
| `steps/review-log.md:2534` | ABE~ | «…» `l2_bind_struct` сняты оба спуска привязки в trailer (`n\as\frame\trailer\body`, `s\trailer\body`); хвост `retu «…» | — | — |
| `steps/review-log.md:2539` | AE~ | - Учёт (M55): два спуска привязки в trailer — мёртвый код по разбору Opus’а (подтверждён пробой P63 h); снятие «…» | — | — |
| `steps/review-log.md:2557` | C~ | «…» отказ 6:17 (первая форма пробы отказана P0 «source level decrease must be one step unless a tail cutter is used «…» | — | — |
| `steps/review-log.md:2610` | A~ | «…» спуски `l2_bind_node`/`l2_bind_struct` в trailer сняты (M55, свидетель — корпус без различий). Условия: (1) «…» | — | — |
| `steps/review-log.md:2612` | A~ | «…» `k: 9` в свободное имя даёт «unsupported trailer» 1:1 у кадра Structure вместо «unresolved name» у имени — слов «…» | — | — |
| `steps/review-log.md:2616` | A~ | «…» `unit_named_struct_guard_call_refused` — «unsupported trailer»); 4 файла вне харнесса — отказ остаётся отказом «…» | — | — |
| `steps/review-log.md:2622` | A~ | «…» «assignment target…» 1:1, новый «unsupported trailer» 1:1 (см. учёт); (f) две записи в одно свободное имя — «…» | — | — |
| `steps/review-log.md:2625` | A~ | «…» Structure (P66 e) отказывает «unsupported trailer» у кадра Structure — слово следующей проверки, не имени; вмес «…» | — | — |
| `steps/root-putof-mul-183.md:222` | C | - prev resolved the TYPE level: one `@` in the code, two levels in C. | — | — |
| `steps/root-walk-coverage.md:134` | A | «…» `unit_s1_return_callable_throw_abi_fails`, `unit_s1_trailer_value`. | — | — |
| `steps/root-walk-coverage.md:161` | A | «…» `unit_return_literal_int_max`, `unit_return_trailer_call`, `unit_s1_catch_merge_local`, `unit_s1_catch_tc`, «…» | — | — |
| `steps/send-ref-172.md:263` | C | project's own established gotcha: (1) a `source level decrease must be one | — | — |
| `steps/send-ref-172.md:265` | C | cutter; (2) a subtler one -- `l2_emit_path_bail`'s own output is only the | — | — |
| `steps/send-ref-172.md:412` | C | Two multi-level dedents needing an extra `---` cutter (matching this | — | — |
| `steps/send-ref-172.md:413` | C | project's own recurring "source level decrease must be one step" gotcha): | — | — |
| `steps/source-context-status-20261021.md:58` | C | Attempt01 lacked an L1 tail cutter; attempt03 contained an accidentally | — | — |
| `steps/source-declaration-order-20261009.md:93` | C~ | multi-level dedent omitted its required explicit cutter. No C or binary is | — | — |
| `steps/source-declaration-order-20261009.md:94` | C~ | produced; the source edit is repaired with the cutter, never a parser change | — | — |
| `steps/source-defining-identity-20261009.md:27` | A | trailer and shell-ownership readers. Preserve current inline/qualified producer | — | — |
| `steps/source-defining-identity-20261009.md:56` | A~ | node/body/trailer pointers after real CHECK. No extra parse, direct test-only | — | — |
| `steps/source-defining-identity-20261009.md:174` | A | letter origin, UNTIL trailer, part-root identity, and same-text body aliasing. | — | — |
| `steps/source-defining-identity-20261009.md:177` | A | independent body-identity observer. An original body's first/last/count/trailer | — | — |
| `steps/source-owned-program-part-20261009.md:244` | A~ | descendant construction; no trailer/name/depth exception or runtime metadata. | — | — |
| `steps/t7-lexical-projection-20261008.md:255` | A | model's header/body/trailer coordinates and append new data in the existing | — | — |
| `steps/t7-lexical-projection-20261008.md:271` | A | trailer-only models, multiple defaults, local NODE reads and copy/original | — | — |
| `steps/t7-lexical-projection-20261008.md:379` | A | measures the complete body/trailer before finalizing appended datum coordinates | — | — |
| `steps/t7-lexical-projection-20261008.md:411` | A | - `unit_t7_trailer_only_two_defaults`: a trailer-only model with two appended | — | — |
| `steps/t7-lexical-projection-20261008.md:694` | A | The factory's initial trailer-only host spelling hit the separate nested-body | — | — |
| `steps/table-receiver.md:392` | A | - Свободное имя, стоящее в trailer `return:` метода (P0 вешает его на заголовок, вне тела), теперь ищется и там | — | — |
| `steps/table-receiver.md:396` | A | быть: «unsupported trailer» у её объявления. Голова управляющего ресивера (`if`, `else`, `while`, `for`, | — | — |
| `steps/table-receiver.md:410` | A | — случай P59, прежний отказ «unsupported trailer», теперь исполняется. `unit_s2_vis_branch_refused` — свободное | — | — |
| `steps/table-receiver.md:446` | A | «…» `unit_named_struct_exec_else` — «unsupported trailer» \| | — | — |
| `steps/table-receiver.md:447` | A~ | \| trailer \| свободное имя не ищется в trailer \| `_part_free_refused` — 3:1 вместо 4:9 \| | — | — |
| `steps/tickets/parser_level_forms_research.md:101` | C | with P0 error 13 at 3:5, `source level increase must be one step`. | — | — |
| `steps/tickets/parser_level_forms_research.md:214` | B~ | logical head levels, not only the final anonymous-node attachment. | — | — |
| `steps/tickets/used-path-inventory-20261020.md:165` | C | L1 tail-cutters, исходник ошибки сохранён. Исправленный syntax02 и C build | — | — |
| `steps/tickets/used-path-inventory-20261020.md:660` | C | cutters;02 исправил отступы,03 дедуплицирует по canonical receiving input, | — | — |
| `steps/tickets/used-path-inventory-20261020.md:783` | C~ | Syntax01 остановился на отсутствующих L1 tail cutters; его лог и точный | — | — |
| `steps/tickets/used-path-inventory-20261020.md:1000` | C | Syntax01/02 RED (tail cutter и struct в body), C unit01 RED (неполные | — | — |
| `steps/tickets/used-path-inventory-20261020.md:1287` | C~ | - Syntax63/01 — отсутствовал L1 tail cutter перед dedent; source preimage | — | — |
| `steps/tickets/used-path-inventory-20261020.md:1502` | A | Настоящий offset view с чужим prefix/trailer разрешён; raw metadata | — | — |
| `steps/witnesses/binding-callables-slice2-20261121/notes.md:63` | CD~ | «…» added `---` lines each close a drop of two levels. | — | — |
| `steps/witnesses/binding-callables-step1-20261119/notes.md:154` | A~ | «…» \| A frame with the head `data` and the trailer `end:` counts as a data block, not as a receiver call. \| | — | — |
| `steps/witnesses/binding-callables-step1-20261119/notes.md:188` | A+ | opening level as a trailer at the end of the body (`l2_graph_build.lm2:399–452`). An ordinary Structure in a | — | — |
| `steps/witnesses/blank-line-block-border-20261121/notes.md:119` | D~ | - `end: A` after a blank line. P0 has never checked the target of a closing word: on the accepted Graph a lone | — | — |
| `steps/witnesses/blank-line-block-border-20261121/notes.md:120` | D~ | `end: A` at the root is an ordinary record, and `end: B` closes `A` with no diagnostic. The rejection of an | — | — |
| `steps/witnesses/blank-line-block-border-20261121/notes.md:122` | A~ | Frame is a stray trailer, and the construction answers 2. After a blank line `end: A` is such a record. No new | — | — |
| `steps/witnesses/blank-line-block-border-20261121/notes.md:127` | C~ | Check 16 keeps the error of a level drop of more than one step without a blank line and without `---`. Seven | — | — |
| `steps/witnesses/blank-line-block-border-20261121/notes.md:146` | A~ | - The stray-trailer refusal of the builder has no row in the accepted list of 388. | — | — |
| `steps/witnesses/blank-line-block-border-20261121/notes.md:147` | A | - The flags `LM_P0_FRAME_DELIMITER_CLOSED` and `LM_P0_TRAILER_DELIMITER_CLOSED` are written and read nowhere. | — | — |
| `steps/witnesses/declaration-form-name-not-looked-up-20261123/notes.md:62` | C | The base is the accepted set of the second slice of step 23.6. Every build was one step under the commit | — | — |
| `steps/witnesses/docs-edition-20261121/notes.md:35` | C | level up; in `docs/TZ/to_fable_operands_arguments_priorities.md` two links to the root files point two levels | — | — |
| `steps/witnesses/fix176-20261023/notes.md:127` | C~ | - The interrupted run as a whole is not called GREEN. The one step it never started is the last step of | — | — |
| `steps/witnesses/fix177-20261023/notes.md:49` | A | - Walked: a RECEPTION step per formal after the body's trailer (`l2_rw_receptions`, `l2_rw_reception`): | — | — |
| `steps/witnesses/fix179-20261024/notes.md:84` | C | the publication message and `fe-03` the publication message; `fe-01` failed at l1trans (a missing tail cutter). | — | — |
| `steps/witnesses/fix221-20261025/notes.md:38` | A | target profile; the normal qualified merge trailer and its receiving contract | — | — |
| `steps/witnesses/fix221-20261025/notes.md:122` | A~ | merge trailer/CONTRACT. That coverage is OPEN, not inferred from successful C. | — | — |
| `steps/witnesses/fix224-20261025/notes.md:73` | C | Its FE.log reports parse error 13 at 71:9: source level decrease needs a | — | — |
| `steps/witnesses/fix224-20261025/notes.md:74` | C~ | tail cutter. The correction adds five existing tail cutters, with no other | — | — |
| `steps/witnesses/fix244-20261031/records/OPUS-CODEX-85FIND-20261031T1310Z.md:32` | A~ | body+trailer ... now connected"; "no-candidate11/13/1")? If yes, which producer should take | — | — |
| `steps/witnesses/fix251-20261101/notes.md:130` | C | language lessons on the way: a dedent of two levels needs a `---` tail cutter (parse error 13), and `node` is «…» | — | — |
| `steps/witnesses/fix255-20261102/notes.md:69` | C | «…» inputs.list) and `tp117_patch2b.py` (six tail cutters, below).  Changed inputs: | — | — |
| `steps/witnesses/fix255-20261102/notes.md:80` | C | «…» **exit 1**: `l2_frontend_lower.lm2:8221:9: source level decrease must be one step unless a tail cutter is used` «…» | — | — |
| `steps/witnesses/fix255-20261102/notes.md:82` | C | «…» `build-frontend` with tool117 after the cutters \| exit 0 (10:20:01-10:24:11Z); `cold-tp117/fe117b/l2trans.exe` «…» | — | — |
| `steps/witnesses/fix258-20261102/notes.md:155` | C | «…» (P1-PTR-COVERAGE, message 1); fix04: a `---` tail cutter the L2 parser asked for (fe120d) \| | — | — |
| `steps/witnesses/fix260-20261102/notes.md:86` | C | «…» `c.LMX_TYPE_LMX`; a two-level dedent took a tail cutter: fix02); `emit_reference_receive_span_full` -- the mode «…» | — | — |
| `steps/witnesses/fix260-20261102/notes.md:109` | C | «…» fe122 (20:10:18Z) refused: lower 8852:5 «source level decrease must be one step unless a tail cutter is used» «…» | — | — |
| `steps/witnesses/fix260-20261102/notes.md:110` | C | \| fix02 \| the tail cutter; source-tp122 `731CF0E0…`; fe122b (20:11:47–20:17:28Z) OK, l2trans `9F124EC5…` \| suite «…» | — | — |
| `steps/witnesses/fix263-20261103/notes.md:159` | C | stopped on the reserved name node, followed by two field types the seed frontend | — | — |
| `steps/witnesses/fix276-20261104/notes.md:30` | A~ | «…» возникнуть в `return:` на уровне открытия. Этот trailer стоит после закрытия pad тела: участок обработчика конч «…» | — | — |
| `steps/witnesses/fix276-20261104/notes.md:55` | A | \| Trailer после тела; вторая голова с подходящим содержимым; повторное `@:`; копия по индексу \| 112–115 \| | — | — |
| `steps/witnesses/fix276-20261104/notes.md:123` | AB~ | Новая запись: `return: g()` в trailer, где обработчик объявленного `throw` есть только в теле, проходит `lm_comp «…» | — | — |
| `steps/witnesses/fix277-20261104/notes.md:128` | A~ | «…» **`toLmx`** нет, строка OPEN. **U5** PARTIAL. **TRAILER-CALL-THROW** остаётся до снятия вывода throws: по решен «…» | — | — |
| `steps/witnesses/fix278-20261104/notes.md:143` | A~ | `toLmx` нет, строка OPEN. U5 PARTIAL. TRAILER-CALL-THROW остаётся до снятия вывода throws. Общий collector, три «…» | — | — |
| `steps/witnesses/fix285-20261106/notes.md:23` | AB~ | «…» полей и операторы тела вперемешку, затем трейлер. `var` не было. `lmx_call_unary_data` искал часть `var` по «…» | — | — |
| `steps/witnesses/fix294-20261107/notes.md:99` | C~ | «…» кандидата (rt156a) отказала разбором (`l2trans parse error 13 at 2280:9`, `else:` двумя уровнями ниже вложенног «…» | — | — |
| `steps/witnesses/fix307-20261108/notes.md:80` | C~ | «…» ([receipt](records/pins/tp170-rt-a02.terminal.txt)); frontend fe170a отказал: parse error 13 у `lm_compiler_who «…» | — | — |
| `steps/witnesses/fix307-20261108/notes.md:81` | C~ | «…» [prepare](records/pins/tp170-prepare-a03.tsv) \| frontend fe170b отказал тем же parse error 13 у `else:` цикла «…» | — | — |
| `steps/witnesses/fix307-20261108/notes.md:91` | A~ | «…» обнулённым, у скрытого тела нет записи trailer (у LmP0Structure его нет), четыре функции helpers экспортированы «…» | — | — |
| `steps/witnesses/fix307-20261108/notes.md:98` | A~ | «…» STRUCTURE-дети управляющего Frame, тело trailer; не фактические вызова, не значение объявления или `return`), «…» | — | — |
| `steps/witnesses/fix308-20261108/notes.md:35` | A | трейлеры через него), прямые записи в атомы/головы parser:1661, 1679, 2335, 2390, 2540, 2574, 2637, 2684, 3453, «…» | — | — |
| `steps/witnesses/graph-explicit-paths-20261116/notes.md:53` | CD | - One function loses a needless `end:`; one fence closing two levels is added. | — | — |
| `steps/witnesses/graph-explicit-paths-20261116/notes.md:107` | C~ | - Closers: outside the generated `.expected` dumps the diff adds one fence, closing two levels, and no | — | — |
| `steps/witnesses/graph-fixtures-into-data-20261111/notes.md:35` | AE~ | `until: условие (тело)`: это запись с головой `until`, которую парсер не сделал трейлером, и построитель среза | — | — |
| `steps/witnesses/graph-fixtures-into-data-20261111/notes.md:36` | AE | 357 отказывает её как лишний трейлер. Настоящая запись — блок, закрытый трейлером `until:`, — внутри скобок | — | — |
| `steps/witnesses/graph-machine-20261109/notes.md:30` | B | него; тела закрываются `---`), `return: value`, запись поля через голову-путь `owner\field: value` (срез 337), | — | — |
| `steps/witnesses/graph-machine-20261109/notes.md:127` | D | вывода frontend (каждая функция закрыта `end: NAME` и пустой строкой, как пишет и путь P0); они архивированы «…» | — | — |
| `steps/witnesses/kernel-types-context-20261123/notes.md:44` | C | Every build was one step under the commit watchdog; the frontend step runs as a process of its own. | — | — |
| `steps/witnesses/l2-retype-command-20261123/notes.md:15` | A | the node in brackets and the flags of its Frame or trailer in braces. A case of the parser suite can now pin a | — | — |
| `steps/witnesses/l2-retype-command-20261123/notes.md:55` | A~ | postfix written in a head are part of the head's text; a `---` leaves no trailer. In each the line before | — | — |
| `steps/witnesses/l2-retype-command-20261123/notes.md:80` | A~ | - A trailer has no span in the tree, so its line is printed without a position. | — | — |
| `steps/witnesses/l2-typed-notation-20261123/notes.md:39` | C | Every build was one step under the commit watchdog; the frontend step runs as a process of its own (7.4 minutes) «…» | — | — |
| `steps/witnesses/l2-typed-notation-bases-20261123/notes.md:33` | C | «…» second part of slice K1b. Every build was one step under the commit watchdog; | — | — |
| `steps/witnesses/m10-call-launch-20261116/notes.md:38` | CD~ | diff adds five fences, each closing more than one level, and no `end:` line. | — | — |
| `steps/witnesses/m10-call-launch-20261116/notes.md:110` | C | - Closers: the diff adds five fences, all in `lmx_walk_values.lm2`, each closing more than one level | — | — |
| `steps/witnesses/m10-call-launch-20261116/notes.md:111` | CD~ | (four close two levels, one closes three), and no `end:` line; the migrated fixtures add none. | — | — |
| `steps/witnesses/m10-code-places-step1-20261117/notes.md:112` | D~ | - Closers: the source diff adds no `end:` and no fence. The tests add one fence, the opening one of an anonymous | — | — |
| `steps/witnesses/m10-code-places-step1-20261117/notes.md:113` | C | block whose closing fence drops two levels (`assign_typed_unknown_structure_refused`). | — | — |
| `steps/witnesses/m10-data-first-20261117/notes.md:151` | D~ | - Closers: the diff of the sources adds no fence and no `end:` line and removes one `end:` line and four | — | — |
| `steps/witnesses/m10-data-first-20261117/notes.md:153` | C | block whose closing fence drops two levels) and one in the new `place_struct_root_input` (line 10, two levels | — | — |
| `steps/witnesses/m10-full-values-20261115/notes.md:113` | C | All logs are retained. Precheck01 found a missing cutter;02–04 used stage instead | — | — |
| `steps/witnesses/m10-full-values-20261115/notes.md:116` | C | Targeted01 used relative private-list paths; targeted02/03 found fixture cutters, | — | — |
| `steps/witnesses/m10-local-address-20261116/notes.md:121` | C | - Closers: the diff adds two fences, each closing two levels (`lm_compiler_emit_work_binding`, | — | — |
| `steps/witnesses/m10-path-leaf-20261116/notes.md:32` | D | `end:` and a needless fence each; the new functions of this slice are closed by their final | — | — |
| `steps/witnesses/m10-pending-actuals-20261115/notes.md:59` | C~ | one L2 tail cutter. Focused05 corrects those fixture issues without weakening | — | — |
| `steps/witnesses/m10-reserved-data-20261117/notes.md:110` | D~ | - Closers: the kernel and frontend diff adds no fence and no `end:` line and removes four `end:` lines and | — | — |
| `steps/witnesses/m10-throws-graph-20261117/notes.md:234` | C~ | its body ends two levels deeper than the next line. No `end:` line is added. In the fixtures the added fences | — | — |
| `steps/witnesses/m10-throws-graph-20261117/notes.md:235` | C | are those of anonymous blocks whose body ends two levels deeper (`call_throws_obligation`, | — | — |
| `steps/witnesses/m10-unified-data-20261115/notes.md:152` | C | LD failed. Runtime01 and prechecks02/03 found L2 cutters/C-field projections; | — | — |
| `steps/witnesses/m10-unified-data-20261115/notes.md:171` | C | Scalar-protected-before01 found a fixture tail cutter; before02 corrected it | — | — |
| `steps/witnesses/m11-computed-body-20261114/notes.md:77` | C | меняются согласованно. Первые runtime translation остановились на tail-cutter | — | — |
| `steps/witnesses/m11-construction-paths-20261114/notes.md:87` | A | The project's single-indent style removes redundant end trailers in two new fixtures. | — | — |
| `steps/witnesses/m11-declared-facts-20261114/notes.md:44` | C | Runtime01–03 stopped at L2 parse errors in new multi-level dedents; the required cutters were added. | — | — |
| `steps/witnesses/m11-place-sites-20261114/notes.md:54` | C | Earlier Runtime01/02 refused missing L2 tail cutters; Runtime03 found a struct-array | — | — |
| `steps/witnesses/m13-execution-roots-20261115/notes.md:103` | C~ | FE-native01/02 located source cutter errors, not behavior acceptance: Values/Useplan now translate successfully. | — | — |
| `steps/witnesses/m13-public-scalars-20261115/notes.md:45` | C | missing tail cutter in backend Emit after moving early validation; that cutter is corrected for Source07. | — | — |
| `steps/witnesses/m13-scalar-receiving-20261115/notes.md:178` | B | formal assignment and return to complete-value receiving. Further review found that this receiver still | — | — |
| `steps/witnesses/m14-no-place-signs-20261117/notes.md:73` | AC | - Two new graph fixtures keep one trailer each, `end: Library`: the body of `fn: read` ends two levels deeper | — | — |
| `steps/witnesses/m14-no-place-signs-20261117/notes.md:74` | C | than the next block, and a drop of two levels needs a closer. | — | — |
| `steps/witnesses/m14-no-place-signs-20261117/notes.md:107` | D~ | - Closers: the source diff adds no `end:` and no fence. | — | — |
| `steps/witnesses/m8-preparation-20261113/notes.md:16` | A~ | и TRAILER_SOLE_GROUP — биты диагностических флагов, без новых полей ABI. | — | — |
| `steps/witnesses/m8-preparation-20261113/notes.md:19` | A~ | документы, трейлеры и Mix; не угадывает роль головы и не сканирует build2. | — | — |
| `steps/witnesses/m8-preparation-20261113/notes.md:21` | A | line, column, flags, head. metadata=1 отделяет Mix. Для трейлера позиция | — | — |
| `steps/witnesses/m8-preparation-20261113/notes.md:22` | A~ | относится к его владельцу; flags — флаги Frame либо трейлера, не Node. | — | — |
| `steps/witnesses/m8-preparation-20261113/notes.md:73` | AB | зафиксированный пропуск return-трейлера построителем чистого графа. | — | — |
| `steps/witnesses/m8-preparation-20261113/notes.md:80` | AB | - Отчёт для Frame, return-трейлера и Mix совпал с независимо записанными | — | — |
| `steps/witnesses/m8-preserved-groups-20261113/notes.md:85` | AB | Пропуск return-трейлера построителем чистого графа остаётся задачей M11: новая | — | — |
| `steps/witnesses/m8-received-values-20261114/notes.md:105` | C | Runtime01 остановился на L2 parse13/tail-cutter у final return value_contract; | — | — |
| `steps/witnesses/m8-whole-fields-20261113/notes.md:33` | AB | Определение fn/sub с одним return-трейлером получает обычные части вызываемого. | — | — |
| `steps/witnesses/node-closers-construction-refusal-20261111/notes.md:7` | A | [все трейлеры закрывают и более чем один уровень](https://gitlab.com/michael0xf/lmx/-/blob/6fed1308ba1c662c1f75aa0765a2cb85fb1c3edd/LMX_blog/2 «…» | — | — |
| `steps/witnesses/node-closers-construction-refusal-20261111/notes.md:8` | C~ | [один уровень не требует закрытия](https://gitlab.com/michael0xf/lmx/-/blob/6fed1308ba1c662c1f75aa0765a2cb85fb1c3edd/LMX_blog/2026-11-11.md#on «…» | — | — |
| `steps/witnesses/node-closers-construction-refusal-20261111/notes.md:31` | D | `GRAPH-END-TARGET-UNCHECKED`). Цель `end:` — ровно один атом, допустимый для закрываемой записи: у `fn`, `sub`, | — | — |
| `steps/witnesses/node-closers-construction-refusal-20261111/notes.md:33` | A~ | `until`, которую парсер не сделал трейлером, — «лишний трейлер», отказ построения. Закрытие нескольких уровней | — | — |
| `steps/witnesses/node-closers-construction-refusal-20261111/notes.md:34` | A | одним трейлером принимается. | — | — |
| `steps/witnesses/node-closers-construction-refusal-20261111/notes.md:101` | D | \| m15 \| сверка цели `end:` \| `close_target_other`, `close_target_inner`, `close_fn_target`, `close_if_target`, «…» | — | — |
| `steps/witnesses/node-closers-construction-refusal-20261111/notes.md:129` | D | - Сверка закрытий шире рабочего frontend в двух местах: у безымянного `fn` или `sub` принимается `end: fn` | — | — |
| `steps/witnesses/node-closers-construction-refusal-20261111/notes.md:130` | A | (`end: sub`) по грамматике §17, рабочий frontend отказывает в любом трейлере безымянного; у объявлений и вызовов | — | — |
| `steps/witnesses/node-closers-construction-refusal-20261111/notes.md:137` | AD~ | «…» круглых скобок `end: имя` — запись, а не трейлер); | — | — |
| `steps/witnesses/one-graph-checks-module-20261118/notes.md:53` | CD | - Closers: the source diff adds one fence where the next line rises two levels, and removes the `end:` of | — | — |
| `steps/witnesses/one-graph-declaration-selection-20261118/notes.md:108` | C | «…» diff adds seven `---`, each at a drop of two levels at the inner level, counted and read by | — | — |
| `steps/witnesses/one-graph-entry-scan-removed-20261118/notes.md:85` | C~ | «…» diff adds seven `---`, each at a drop of two levels in text moved without change, and removes | — | — |
| `steps/witnesses/one-graph-expression-analysis-20261118/notes.md:79` | CD~ | - Closers: the source diff adds two `---`, both at a drop of two levels, and removes four; no `end:` is added. | — | — |
| `steps/witnesses/one-graph-level2-record-20261118/notes.md:155` | CD~ | - Closers: the source diff adds no `end:`. It adds two fences, each where the next line rises two levels (from | — | — |
| `steps/witnesses/one-graph-modifiers-data-20261118/notes.md:76` | CD~ | - Closers: the source diff adds one `---` at a drop of two levels and removes three; no `end:` is added; the new | — | — |
| `steps/witnesses/one-graph-refusal-dump-20261120/notes.md:90` | D~ | - Closers: the diff of `tools/build.lm2` adds no `end:` and no `---`; the test files are data. | — | — |
| `steps/witnesses/one-graph-send-20261117/notes.md:91` | D~ | - Closers: the source diff and the two new programs add no `end:` and no fence. | — | — |
| `steps/witnesses/one-graph-terminal-return-20261117/notes.md:13` | AB | P0 gives such a `return` as the trailer of the Frame it closes. The builder of the clean graph read the trailers | — | — |
| `steps/witnesses/one-graph-terminal-return-20261117/notes.md:21` | AB | «…» `l2_graph_build.lm2`. The builder reads the trailer `return` as it reads the trailer `until`: by the one | — | — |
| `steps/witnesses/one-graph-terminal-return-20261117/notes.md:22` | A~ | mechanism of the trailer, with no branch for a single receiver. | — | — |
| `steps/witnesses/one-graph-terminal-return-20261117/notes.md:24` | AB | - The return the trailer stands for is built as the statement is built where it is written: the bare word, or «…» | — | — |
| `steps/witnesses/one-graph-terminal-return-20261117/notes.md:30` | AB | After the build the graph holds an ordinary `return` at the end of the body; nothing of the trailer stays in the | — | — |
| `steps/witnesses/one-graph-terminal-return-20261117/notes.md:38` | A | and the fixtures `trailer_return_fn_body`, `_fn_data`, `_fn_structure_type` and `_sub` go red when the two | — | — |
| `steps/witnesses/one-graph-terminal-return-20261117/notes.md:69` | A | - Clean-graph list, 281 pinned rows (the 275 of the base and six new ones, `trailer_return_*`), each under a | — | — |
| `steps/witnesses/one-graph-terminal-return-20261117/notes.md:72` | A | «…» the stage, each undoing one edit): the trailer ignored is killed by | — | — |
| `steps/witnesses/one-graph-terminal-return-20261117/notes.md:76` | D~ | - Closers: the source diff and the six new programs add no `end:` and no fence. | — | — |
| `steps/witnesses/one-graph-terminal-return-20261117/notes.md:89` | A | directories `receipts/sonnet/one-graph` (`trailer/NOTES.txt`, `run/RESULT-trailer.txt`, mutants), `fable` | — | — |
| `steps/witnesses/one-graph-typed-literals-20261118/notes.md:107` | CD~ | - Closers: the source diff adds no `end:`. It adds eight fences, each where the next line rises two levels (from | — | — |
| `steps/witnesses/opus-2912-code-word-20261202/README.md:21` | A~ | «…» `sc_nested_bare_return`, `sc_result_bare_return`, `trailer_return_named` и `trailer_return_sub`. По правилу «…» | — | — |
| `steps/witnesses/opus-2912-integrated-20261202/README.md:28` | A | «…» `sc_nested_bare_return`, `sc_result_bare_return`, `trailer_return_named`, `trailer_return_sub` и впервые дало «…» | — | — |
| `steps/witnesses/own-graph-reference-place-20261124/notes.md:57` | C | P0 первой kernel-правки обнаружил пропущенный tail cutter; cutter добавлен, оба kernel P0 прошли. | — | — |
| `steps/witnesses/p0-unified-documents-20261113/notes.md:27` | A | - Именованный блок с трейлером строится одним конструктором на корне и во | — | — |
| `steps/witnesses/p0-unified-documents-20261113/notes.md:33` | A | - close_stray_end теперь содержит настоящий лишний трейлер после закрытия | — | — |
| `steps/witnesses/p0-unified-documents-20261113/notes.md:93` | AB+ | пробы p0_method_data return стоял трейлером fn: P0 сохранял его правильно, | — | — |
| `steps/witnesses/p0-unified-documents-20261113/notes.md:96` | AB~ | Полнота поддержки return-трейлера чистым графом этим срезом не утверждается. | — | — |
| `steps/witnesses/p0-unified-documents-20261113/notes.md:97` | AB | Минимальный [пример](fn-return-trailer.lm2) на baseline graph-f28 и graph02 | — | — |
| `steps/witnesses/parse-composed-heads-20261123/notes.md:44` | C | Every build was one step under the commit watchdog; the frontend step runs as a process of its own. | — | — |
| `steps/witnesses/parse-terminal-return-20261123/notes.md:1` | A | # The terminal return by the head, the token `::`, the generated list of receiver words (step 21.7, parse part) | — | — |
| `steps/witnesses/r0-data-idiom-20261123/notes.md:59` | A~ | «…» fields that are not places (Structures, a trailer `return`): they stay | — | — |
| `steps/witnesses/receiver-word-satisfies-20261123/notes.md:57` | C | `catch: implements ()`: the programs and the kernel change in one step. | — | — |
| `steps/witnesses/root-without-data-20261123/notes.md:65` | C | Every build was one step under the commit watchdog; the frontend step ran as a process of its own, 7.6 minutes. | — | — |
| `steps/witnesses/used-scope-20261020/storage168-notes.md:103` | A | synthetic P0 copier/settling loop, defaults, full body/trailer semantics and | — | — |
| `steps/witnesses/whole-empty-20261109/notes.md:28` | A~ | «…» как Frame `Empty` с пустым телом **без** trailer (в вертикальной | — | — |
| `steps/witnesses/whole-empty-20261109/notes.md:29` | A~ | форме строка `end: Empty` не становится trailer пустого тела); построитель строит именованную Structure только «…» | — | — |
| `steps/witnesses/whole-empty-20261109/notes.md:30` | A | данных с trailer `end:`, поэтому делает из такой записи оператор, и исполнение корня отказывает (5) на нём, до «…» | — | — |
| `steps/working-state-7b.md:354` | A | «…» `unit_bare_in_method`, `unit_sub_return_trailer`, `unit_discard_forms`: | — | — |
| `steps/working-state-7b.md:377` | A | - `unit_walk_inputs`, `unit_walk_recursion`, `unit_walk_loop`, `unit_walk_trailer`, `unit_walk_mixed`; | — | — |
| `steps/working-state-7b.md:403` | A~ | \| TM8 \| видимое методу поле единицы — не скрытый вход (Q52 назад) \| `unit_walk_trailer`: 83 \| | — | — |
| `steps/working-state-7b.md:499` | A | `unit_sub_return_trailer`. | — | — |
| `steps/working-state-7b.md:663` | A | «…» харнессе): `unit_ret_path_segment_refused` (трейлер) и `unit_ret_path_segment_stmt_refused` (оператор | — | — |
| `steps/working-state-7b.md:835` | A | - `unit_walk_trailer` — номера узлов в семи пинах на 18 меньше: `if: r != 10 \|\| y != 0` корня теперь один узел «…» | — | — |
| `steps/working-state-7b.md:871` | A | - `until` (закрывающий пост-условие): «unsupported trailer» в обоих режимах. Пример спецификации — блок-метка | — | — |
| `third_party/lmx_c99_compact/examples/checks/INDEX_RU.md:45` | A | «…» по одному байту: URL/headers/body/chunks/trailers; отказ TE+CL и неверному framing. \| | — | — |
| `third_party/lmx_c99_compact/vendor/libnsgif/README.md:110` | C | One reason for the two-step decoding of frames is that it enables deferred | — | — |
| `third_party/lmx_c99_compact/vendor/pdfio/CHANGES.md:189` | A | - Fixed reading of PDF files whose trailer is missing a newline (Issue #80) | — | — |
| `third_party/lmx_c99_compact/vendor/pdfio/CHANGES.md:239` | A | - Fixed handling of of trailer dictionaries that started immediately after the | — | — |
| `third_party/lmx_c99_compact/vendor/pdfio/CHANGES.md:240` | A | "trailer" keyword (Issue #58) | — | — |
| `third_party/lmx_c99_compact/vendor/sdl3/src/hidapi/README.md:54` | G | both USB and Bluetooth HID devices. It requires kernel version at least 2.6.39 | — | — |
| `to_codex.md:678` | C | `lower439/`, `probes/`, `ccall-actuals-probes01/`, `p0-tailcutter-probe01/`; копии всех ответов Codex и моих | — | — |
| `to_codex.md:713` | C | «…» WIP-инструменты Codex были непереводимы (P0 tail-cutters | — | — |
| `to_sol.archive-2026-12-03.md:1124` | A+ | P0 сохраняет написанные группы для любой головы, трейлеров и вложенных документов, допускает пустое head:. | — | — |
| `to_sol.archive-2026-12-03.md:1256` | D~ | не закрывать отдельным `end:` или оградой ради закрытия: достаточно обычного уменьшения отступа, как | — | — |
| `to_sol.archive-2026-12-03.md:1257` | A | в Python. Для исполняемого определения допустим трейлер `return` на уровне его заголовка; `return` | — | — |
| `to_sol.archive-2026-12-03.md:1259` | C | допустимости форм или парсера. Правила перескока нескольких уровней остаются прежними. | — | — |
| `to_sol.archive-2026-12-03.md:1386` | A | а содержимое Mix — через вложенный `lm_p0_parse_stream`. Поэтому первые обходят общие трейлеры, отсекатели | — | — |
| `to_sol.archive-2026-12-03.md:1394` | A~ | пропусков позиций, трейлеров, оград, отключённых записей и диагностики. Однострочный разбор полей не должен | — | — |
| `to_sol.archive-2026-12-03.md:1411` | ACD | «…» Frame, у D три поля \| `end` — Tail cutter trailer у Point, у D два поля \| | — | — |
| `to_sol.archive-2026-12-03.md:1412` | C | \| `group_bracket_two_level_drop_refused` \| Перескок уровней в `[]` принят \| Ошибка P0 13, позиция `5:5` \| | — | — |
| `to_sol.archive-2026-12-03.md:1473` | AE | по рецепту 5в с настоящим трейлером `until:`, сохранив прежние наблюдаемые значения. Вариант sonnet с записью | — | — |
| `to_sol.archive-2026-12-03.md:1474` | AE~ | `until: условие (тело)` не является заменой трейлера и был отклонён построителем среза 357. | — | — |
| `to_sol.archive-2026-12-03.md:1520` | A | - Использовать случаи общего разбора в `()`/`[]`, переходов уровней и трейлеров, вложенного Mix, потерянных | — | — |
| `to_sol.archive-2026-12-03.md:1524` | A | с многострочной частью `data`, где трейлер закрывает несколько уровней внутри скобок. Один уровень в новом | — | — |
| `to_sol.archive-2026-12-03.md:1525` | B | примере закрывать отступом либо допустимым `return` по правилу оформления. Отрицательная фикстура должна продолж «…» | — | — |
| `to_sol.archive-2026-12-03.md:1526` | A~ | проверять настоящий лишний трейлер, а не прежнюю ошибку парсера. | — | — |
| `to_sol.archive-2026-12-03.md:1547` | A | 4. Снять нормализацию единственной анонимной Structure из тел Frame и трейлеров, принять голое `head:` | — | — |
| `tools/lmx_dev/previous-lmx-implementation/README.md:31` | I | Результат по умолчанию — `build2/lmx_dev/previous-lmx-implementation/lmx-dev.exe`. | — | — |
| `tools/lmx_dev/previous-lmx-implementation/README.md:34` | I | build2/lmx_dev/previous-lmx-implementation/lmx-dev.exe spec syntax.names | — | — |
| `tools/lmx_dev/previous-lmx-implementation/README.md:35` | I | build2/lmx_dev/previous-lmx-implementation/lmx-dev.exe status | — | — |
| `tools/lmx_dev/previous-lmx-implementation/README.md:36` | I | build2/lmx_dev/previous-lmx-implementation/lmx-dev.exe --root C:/Nyasha_Planet/LMX serve | — | — |
| `tools/lmx_dev/previous-lmx-implementation/README.md:54` | I | build2/lmx_dev/venv/Scripts/python.exe -B tools/lmx_dev/previous-lmx-implementation/verify.py build2/lmx_dev/pre «…» | — | — |
| `tools/lmx_dev/previous-lmx-implementation/README.md:55` | I | build2/lmx_dev/venv/Scripts/python.exe -B tools/lmx_dev/previous-lmx-implementation/verify_runs.py build2/lmx_de «…» | — | — |
| `tools/lmx_dev/previous-lmx-implementation/README.md:90` | I | build2/lmx_dev/previous-lmx-implementation/lmx-dev.exe permit --seconds 300 --reason "Проверка синтаксиса" --clo «…» | — | — |
| `tools/lmx_dev/previous-lmx-implementation/README.md:91` | I | build2/lmx_dev/previous-lmx-implementation/lmx-dev.exe close-window | — | — |
| `tools/lmx_dev/previous-lmx-implementation/README.md:104` | I | рабочей конфигурации. При аварийном завершении самого `lmx-dev.exe` владелец | — | — |
| `tools/lmx_dev/previous-lmx-implementation/README.md:109` | I | У ошибки сервера есть сообщение `LMX-DEV L2 SERVER ERROR`, номер инцидента | — | — |
| `work_plan.md:157` | F | return: 0 | — | — |
| `work_plan.md:166` | AB~+ | 3. У `return` нет роли trailer. Он действует только на своём написанном месте: в CODE возвращает | — | — |
| `work_plan.md:308` | AB~ | `return` не выполняет роль trailer и действует только на написанном месте. | — | — |
| `work_plan.md:457` | AB | спецификацией. Датированные описания return-trailer и обязательного отсекателя при многоуровневом | — | — |
| `work_plan.md:492` | A | \| Маркер уровня из `-` \| Длина 3–80; закрытие уровней по правилам трейлеров. \| | — | — |
| `work_plan.md:548` | A | «…» ([журнал](LMX_blog/2026-12-04-structural-close-and-expression.md#cast-and-trailers)): «в cast: (arg1) (arg2) «…» | — | — |
| `work_plan.md:1320` | I | **3.2.1. Автоматическое чтение каталога действующим MCP.** Взять сразу после приёмки первой публикации штатной «…» | — | — |
| `work_plan.md:3329` | B~ | строке головы правило не закрывает, и строка `return` за ним принадлежит объемлющему телу: так написаны | — | — |
| `work_plan.md:3531` | D~ | «…» базовом дампе эта ветка выводит `D: … end: D` и теряет голову `@`. Полный цикл `toLmx → fromLmx` должен сохрани «…» | — | — |
| `work_plan.md:4247` | A | Терминальный `return` (sonnet, 2026-11-17): построитель читает `return`, написанный на уровне открытия именованн «…» | — | — |
| `work_plan.md:4248` | A | исполняемой Structure, как трейлер — тем же механизмом, что `until`, — и дописывает возврат в конец тела | — | — |
| `work_plan.md:4400` | B~ | Opaque Cdoor → typed Shape return остаётся открытой частью общего FFI/admission bridge M13; void* lifetime fixtu «…» | — | — |
| `work_plan.md:5749` | A | фактические события нормализатора с головой, положением, видом Frame/трейлера и признаком Mix, включая | — | — |
| `work_plan.md:5789` | A | включая пустые тела, трейлеры и вложенные документы. groups читает сохранённое тело. | — | — |
| `work_plan.md:5813` | A | «…» `lm_p0_normalize_sole_anonymous_container` для тел Frame и трейлеров и | — | — |
| `work_plan.md:6283` | D~ | верное дерево по отступам, а `end: Point` оставляет записью с головой `end`, не закрытием). | — | — |
| `work_plan.md:6329` | C~ | в фигурных, — перескок более чем на один уровень без отсекателя — ошибка 13, `end:`, `---` и терминальные | — | — |
| `work_plan.md:6333` | D | набор; фикстура — многострочная часть `data` метода в скобках с блоком, закрытым `end:`. После обсуждения с | — | — |
| `work_plan.md:6376` | AE | фикстурами. `post_loop` оставлена оригиналом до пакета правок парсера: блок, закрытый трейлером `until:`, | — | — |
| `work_plan.md:6378` | A | как лишний трейлер. Проверка на кортеже среза 357: graph-check `CHECKS 190 lines, 0 failed` в трёх режимах. | — | — |
| `work_plan.md:8478` | AB | при нуле и границе `INT_MIN / -1`; канал зарезервирован и для `return`-трейлера. | — | — |
| `work_plan.md:8492` | A | `MAD-TRAILER-WRITE` убрал два изменения исходного P0: потреблённый | — | — |
| `work_plan.md:8493` | AB+ | `return`-trailer остаётся в source-графе и скрывается лишь от семантического | — | — |

## Сводка F-low по файлам примеров (`.lm2`/`.lmx`/`.lm3`, вне markdown)

| файл | end: | --- после спуска | всего |
| --- | ---: | ---: | ---: |
| `docs/core_catalog/core/selfbuild_index.lmx` | 0 | 5762 | 5762 |
| `docs/core_catalog/signature_adapters/platform_extra_sdl3.lm2` | 0 | 4003 | 4003 |
| `docs/core_catalog/bindings/document.lm2` | 0 | 3569 | 3569 |
| `docs/core_catalog/bindings/image.lm2` | 0 | 2264 | 2264 |
| `docs/core_catalog/bindings/audio.lm2` | 0 | 1322 | 1322 |
| `docs/core_catalog/bindings/net.lm2` | 0 | 1318 | 1318 |
| `docs/core_catalog/bindings/db.lm2` | 0 | 968 | 968 |
| `docs/core_catalog/bindings/math.lm2` | 0 | 730 | 730 |
| `docs/core_catalog/bindings/crypto.lm2` | 0 | 671 | 671 |
| `docs/core_catalog/bindings/ui.lm2` | 0 | 565 | 565 |
| `docs/core_catalog/bindings/archive.lm2` | 0 | 547 | 547 |
| `docs/core_catalog/bindings/os.lm2` | 0 | 534 | 534 |
| `docs/core_catalog/core/publication.lmx` | 0 | 448 | 448 |
| `docs/core_catalog/bindings/number.lm2` | 0 | 408 | 408 |
| `docs/core_catalog/signature_adapters/media_miniaudio.lm2` | 0 | 401 | 401 |
| `docs/core_catalog/bindings/text.lm2` | 0 | 367 | 367 |
| `docs/core_catalog/bindings/seq.lm2` | 0 | 325 | 325 |
| `docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx` | 0 | 263 | 263 |
| `docs/spec/tools/register_expression_slices_examples.lm2` | 35 | 194 | 229 |
| `docs/core_catalog/bindings/geo.lm2` | 0 | 225 | 225 |
| `docs/spec/patterns/LMX_Fn_Receivers/src/public_families.lmx` | 0 | 214 | 214 |
| `docs/core_catalog/signature_adapters/base_sqlite3.lm2` | 0 | 204 | 204 |
| `docs/core_catalog/bindings/ml.lm2` | 0 | 199 | 199 |
| `docs/core_catalog/bindings/astro.lm2` | 0 | 192 | 192 |
| `docs/core_catalog/bindings/fs.lm2` | 0 | 190 | 190 |
| `docs/core_catalog/signature_adapters/netsurf_extra_libdom.lm2` | 0 | 159 | 159 |
| `docs/core_catalog/signature_adapters/base_stroud_rule.lm2` | 0 | 151 | 151 |
| `docs/core_catalog/bindings/video.lm2` | 0 | 145 | 145 |
| `docs/core_catalog/signature_adapters/graphics_sokol.lm2` | 0 | 133 | 133 |
| `docs/core_catalog/bindings/io.lm2` | 0 | 131 | 131 |
| `docs/core_catalog/bindings/code.lm2` | 0 | 123 | 123 |
| `docs/core_catalog/signature_adapters/scientific_formats_hdf5.lm2` | 0 | 121 | 121 |
| `docs/core_catalog/bindings/random.lm2` | 0 | 107 | 107 |
| `docs/core_catalog/signature_adapters/base_mbedtls.lm2` | 0 | 101 | 101 |
| `docs/core_catalog/signature_adapters/databases_mongo_c_driver.lm2` | 0 | 98 | 98 |
| `docs/core_catalog/bindings/tensor.lm2` | 0 | 90 | 90 |
| `docs/core_catalog/signature_adapters/scientific_formats_libxml2.lm2` | 0 | 89 | 89 |
| `docs/core_catalog/signature_adapters/base_curl.lm2` | 0 | 84 | 84 |
| `docs/core_catalog/signature_adapters/scientific_formats_netcdf.lm2` | 0 | 84 | 84 |
| `docs/core_catalog/bindings/hash.lm2` | 0 | 80 | 80 |
| `docs/core_catalog/signature_adapters/network_extra_libevent.lm2` | 0 | 77 | 77 |
| `docs/core_catalog/signature_adapters/netsurf_extra_libcss.lm2` | 0 | 40 | 40 |
| `docs/core_catalog/bindings/sensor.lm2` | 0 | 37 | 37 |
| `docs/core_catalog/signature_adapters/archives_lzma_sdk.lm2` | 0 | 36 | 36 |
| `docs/core_catalog/signature_adapters/bundles_extra_gb.lm2` | 0 | 34 | 34 |
| `docs/core_catalog/signature_adapters/control_extra_lwip.lm2` | 0 | 34 | 34 |
| `docs/core_catalog/signature_adapters/platform_extra_apr.lm2` | 0 | 33 | 33 |
| `docs/core_catalog/signature_adapters/databases_hiredis.lm2` | 0 | 32 | 32 |
| `docs/core_catalog/signature_adapters/systems_libvterm.lm2` | 0 | 31 | 31 |
| `docs/spec/patterns/examples/SBCL_comparison/tools/verify_manifest.lm2` | 13 | 18 | 31 |
| `docs/core_catalog/signature_adapters/knowledge_extra_pcre2.lm2` | 0 | 29 | 29 |
| `docs/core_catalog/signature_adapters/xlsxio_expat.lm2` | 0 | 26 | 26 |
| `docs/core_catalog/signature_adapters/base_stb.lm2` | 0 | 25 | 25 |
| `docs/core_catalog/signature_adapters/network_extra_cares.lm2` | 0 | 23 | 23 |
| `docs/core_catalog/signature_adapters/netsurf_extra_libhubbub.lm2` | 0 | 19 | 19 |
| `docs/core_catalog/signature_adapters/nnom_nnom.lm2` | 0 | 18 | 18 |
| `docs/core_catalog/signature_adapters/platform_extra_apr_util.lm2` | 0 | 18 | 18 |
| `docs/com.mtk.map/src/cursor.lmx` | 0 | 16 | 16 |
| `docs/core_catalog/signature_adapters/knowledge_extra_libtiff.lm2` | 0 | 16 | 16 |
| `docs/core_catalog/bindings/orbit.lm2` | 0 | 15 | 15 |
| `docs/core_catalog/signature_adapters/control_extra_nanomodbus.lm2` | 0 | 15 | 15 |
| `docs/com.mtk.map/src/io.lmx` | 1 | 13 | 14 |
| `docs/com.mtk.map/src/tags.lmx` | 0 | 14 | 14 |
| `docs/core_catalog/signature_adapters/graphics_nuklear.lm2` | 0 | 12 | 12 |
| `docs/runtime_server/src/agent.lmx` | 0 | 12 | 12 |
| `docs/core_catalog/signature_adapters/acoustic_liquid_dsp.lm2` | 0 | 11 | 11 |
| `docs/spec/patterns/LMX_Fn_Receivers/src/coreComparisonGroups.lmx` | 0 | 11 | 11 |
| `docs/core_catalog/signature_adapters/archives_mpack.lm2` | 0 | 10 | 10 |
| `docs/core_catalog/signature_adapters/nnabla_c_runtime_nnabla_c_runtime.lm2` | 0 | 10 | 10 |
| `docs/core_catalog/signature_adapters/geospatial_shapelib.lm2` | 0 | 9 | 9 |
| `docs/core_catalog/signature_adapters/systems_miniz.lm2` | 0 | 9 | 9 |
| `docs/core_catalog/signature_adapters/tensors_mint.lm2` | 0 | 9 | 9 |
| `docs/core_catalog/signature_adapters/xlsxio_minizip.lm2` | 0 | 9 | 9 |
| `docs/spec/patterns/05_cloud_and_resilience/extended_comparisons/source/lmx/097_retry_library_implementation_generalized.lm3` | 0 | 9 | 9 |
| `docs/com.mtk.map/src/bytes.lmx` | 0 | 8 | 8 |
| `docs/com.mtk.map/src/collections.lmx` | 0 | 8 | 8 |
| `docs/core_catalog/signature_adapters/systems_enet.lm2` | 0 | 8 | 8 |
| `docs/spec/examples/data_frames/003_sibling_branches.lm3` | 8 | 0 | 8 |
| `docs/spec/examples/data_frames/doc_examples/src/data_frames__003_sibling_branches.lm3` | 8 | 0 | 8 |
| `docs/core_catalog/bindings/archives_lzma_sdk.help.lmx` | 0 | 7 | 7 |
| `docs/core_catalog/bindings/archives_nanopb.help.lmx` | 0 | 7 | 7 |
| `docs/core_catalog/bindings/base_sljit.help.lmx` | 0 | 7 | 7 |
| `docs/core_catalog/bindings/bundles_extra_cute_aseprite.help.lmx` | 0 | 7 | 7 |
| `docs/core_catalog/bindings/bundles_extra_cute_png.help.lmx` | 0 | 7 | 7 |
| `docs/core_catalog/bindings/bundles_extra_cute_spritebatch.help.lmx` | 0 | 7 | 7 |
| `docs/core_catalog/bindings/control_extra_coremqtt.help.lmx` | 0 | 7 | 7 |
| `docs/core_catalog/bindings/control_extra_fixkalman.help.lmx` | 0 | 7 | 7 |
| `docs/core_catalog/bindings/core_helpers_ryu.help.lmx` | 0 | 7 | 7 |
| `docs/core_catalog/bindings/databases_hiredis.help.lmx` | 0 | 7 | 7 |
| `docs/core_catalog/bindings/documents_ezxml.help.lmx` | 0 | 7 | 7 |
| `docs/core_catalog/bindings/documents_fast_obj.help.lmx` | 0 | 7 | 7 |
| `docs/core_catalog/bindings/documents_libyaml.help.lmx` | 0 | 7 | 7 |
| `docs/core_catalog/bindings/documents_md4c.help.lmx` | 0 | 7 | 7 |
| `docs/core_catalog/bindings/embeddings_static_embeddings.help.lmx` | 0 | 7 | 7 |
| `docs/core_catalog/bindings/extras_tiny_regex_c.help.lmx` | 0 | 7 | 7 |
| `docs/core_catalog/bindings/geospatial_geodesic.help.lmx` | 0 | 7 | 7 |
| `docs/core_catalog/bindings/graphics_libspng.help.lmx` | 0 | 7 | 7 |
| `docs/core_catalog/bindings/graphics_msf_gif.help.lmx` | 0 | 7 | 7 |
| `docs/core_catalog/bindings/graphics_qoi.help.lmx` | 0 | 7 | 7 |
| `docs/core_catalog/bindings/graphics_tjpgdec.help.lmx` | 0 | 7 | 7 |
| `docs/core_catalog/bindings/graphics_tpng.help.lmx` | 0 | 7 | 7 |
| `docs/core_catalog/bindings/knowledge_extra_liblbfgs.help.lmx` | 0 | 7 | 7 |
| `docs/core_catalog/bindings/knowledge_extra_matio.help.lmx` | 0 | 7 | 7 |
| `docs/core_catalog/bindings/media_TinySoundFont.help.lmx` | 0 | 7 | 7 |
| `docs/core_catalog/bindings/media_dr_flac.help.lmx` | 0 | 7 | 7 |
| `docs/core_catalog/bindings/media_dr_mp3.help.lmx` | 0 | 7 | 7 |
| `docs/core_catalog/bindings/media_jo_gif.help.lmx` | 0 | 7 | 7 |
| `docs/core_catalog/bindings/media_jo_mp1.help.lmx` | 0 | 7 | 7 |
| `docs/core_catalog/bindings/media_jo_mpeg.help.lmx` | 0 | 7 | 7 |
| `docs/core_catalog/bindings/media_minih264.help.lmx` | 0 | 7 | 7 |
| `docs/core_catalog/bindings/micro_mlp_tinn.help.lmx` | 0 | 7 | 7 |
| `docs/core_catalog/bindings/netsurf_extra_libhubbub.help.lmx` | 0 | 7 | 7 |
| `docs/core_catalog/bindings/netsurf_extra_libnsbmp.help.lmx` | 0 | 7 | 7 |
| `docs/core_catalog/bindings/netsurf_extra_libnsgif.help.lmx` | 0 | 7 | 7 |
| `docs/core_catalog/bindings/netsurf_extra_libsvgtiny.help.lmx` | 0 | 7 | 7 |
| `docs/core_catalog/bindings/netsurf_extra_libwapcaplet.help.lmx` | 0 | 7 | 7 |
| `docs/core_catalog/bindings/network_extra_cares.help.lmx` | 0 | 7 | 7 |
| `docs/core_catalog/bindings/numeric_extra_libfixmatrix.help.lmx` | 0 | 7 | 7 |
| `docs/core_catalog/bindings/science_extra_liblsoda.help.lmx` | 0 | 7 | 7 |
| `docs/core_catalog/bindings/sqlite_vec_sqlite_vec.help.lmx` | 0 | 7 | 7 |
| `docs/core_catalog/bindings/storage_extra_fatfs.help.lmx` | 0 | 7 | 7 |
| `docs/core_catalog/bindings/storage_extra_heatshrink.help.lmx` | 0 | 7 | 7 |
| `docs/core_catalog/bindings/storage_extra_spiffs.help.lmx` | 0 | 7 | 7 |
| `docs/core_catalog/bindings/storage_extra_tinycbor.help.lmx` | 0 | 7 | 7 |
| `docs/core_catalog/bindings/systems_jsmn.help.lmx` | 0 | 7 | 7 |
| `docs/core_catalog/bindings/systems_libvterm.help.lmx` | 0 | 7 | 7 |
| `docs/core_catalog/bindings/text_hash_extra_libdivsufsort.help.lmx` | 0 | 7 | 7 |
| `docs/core_catalog/bindings/text_hash_extra_xxhash_modern.help.lmx` | 0 | 7 | 7 |
| `docs/core_catalog/bindings/text_paths_cwalk.help.lmx` | 0 | 7 | 7 |
| `docs/core_catalog/bindings/xlsxio_xlsxio.help.lmx` | 0 | 7 | 7 |
| `docs/core_catalog/package_plan.lmx` | 0 | 7 | 7 |
| `docs/core_catalog/signature_adapters/base_klib.lm2` | 0 | 7 | 7 |
| `docs/core_catalog/signature_adapters/control_extra_coremqtt.lm2` | 0 | 7 | 7 |
| `docs/core_catalog/signature_adapters/documents_md4c.lm2` | 0 | 7 | 7 |
| `docs/core_catalog/signature_adapters/media_dr_wav.lm2` | 0 | 7 | 7 |
| `docs/core_catalog/signature_adapters/postgresql_postgresql_libpq.lm2` | 0 | 7 | 7 |
| `docs/spec/patterns/examples/perl_comparison/library_comparisons/shared_dependencies.lmx` | 0 | 7 | 7 |
| `docs/com.mtk.map/src/api.lmx` | 0 | 6 | 6 |
| `docs/com.mtk.map/src/storage.lmx` | 0 | 6 | 6 |
| `docs/core_catalog/bindings/acoustic_jansson.help.lmx` | 0 | 6 | 6 |
| `docs/core_catalog/bindings/acoustic_liquid_dsp.help.lmx` | 0 | 6 | 6 |
| `docs/core_catalog/bindings/acoustic_quiet.help.lmx` | 0 | 6 | 6 |
| `docs/core_catalog/bindings/archives_cmp.help.lmx` | 0 | 6 | 6 |
| `docs/core_catalog/bindings/archives_kuba_zip.help.lmx` | 0 | 6 | 6 |
| `docs/core_catalog/bindings/archives_mpack.help.lmx` | 0 | 6 | 6 |
| `docs/core_catalog/bindings/archives_zstd.help.lmx` | 0 | 6 | 6 |
| `docs/core_catalog/bindings/base_cephes.help.lmx` | 0 | 6 | 6 |
| `docs/core_catalog/bindings/base_cmpfit.help.lmx` | 0 | 6 | 6 |
| `docs/core_catalog/bindings/base_cquadpack.help.lmx` | 0 | 6 | 6 |
| `docs/core_catalog/bindings/base_curl.help.lmx` | 0 | 6 | 6 |
| `docs/core_catalog/bindings/base_decnumber.help.lmx` | 0 | 6 | 6 |
| `docs/core_catalog/bindings/base_kissfft.help.lmx` | 0 | 6 | 6 |
| `docs/core_catalog/bindings/base_klib.help.lmx` | 0 | 6 | 6 |
| `docs/core_catalog/bindings/base_libsodium.help.lmx` | 0 | 6 | 6 |
| `docs/core_catalog/bindings/base_libtommath.help.lmx` | 0 | 6 | 6 |
| `docs/core_catalog/bindings/base_linmath.help.lmx` | 0 | 6 | 6 |
| `docs/core_catalog/bindings/base_mbedtls.help.lmx` | 0 | 6 | 6 |
| `docs/core_catalog/bindings/base_mpdecimal.help.lmx` | 0 | 6 | 6 |
| `docs/core_catalog/bindings/base_sobol.help.lmx` | 0 | 6 | 6 |
| `docs/core_catalog/bindings/base_sparse_grid_hw.help.lmx` | 0 | 6 | 6 |
| `docs/core_catalog/bindings/base_sqlite3.help.lmx` | 0 | 6 | 6 |
| `docs/core_catalog/bindings/base_stb.help.lmx` | 0 | 6 | 6 |
| `docs/core_catalog/bindings/base_stc.help.lmx` | 0 | 6 | 6 |
| `docs/core_catalog/bindings/base_stroud_rule.help.lmx` | 0 | 6 | 6 |
| `docs/core_catalog/bindings/base_tinyspline.help.lmx` | 0 | 6 | 6 |
| `docs/core_catalog/bindings/base_wavelib.help.lmx` | 0 | 6 | 6 |
| `docs/core_catalog/bindings/base_xoshiro.help.lmx` | 0 | 6 | 6 |
| `docs/core_catalog/bindings/base_zlib.help.lmx` | 0 | 6 | 6 |
| `docs/core_catalog/bindings/bundles_extra_cute_c2.help.lmx` | 0 | 6 | 6 |
| `docs/core_catalog/bindings/bundles_extra_cute_net.help.lmx` | 0 | 6 | 6 |
| `docs/core_catalog/bindings/bundles_extra_cute_sound.help.lmx` | 0 | 6 | 6 |
| `docs/core_catalog/bindings/bundles_extra_cute_sync.help.lmx` | 0 | 6 | 6 |
| `docs/core_catalog/bindings/bundles_extra_cute_tiled.help.lmx` | 0 | 6 | 6 |
| `docs/core_catalog/bindings/bundles_extra_ea_libc.help.lmx` | 0 | 6 | 6 |
| `docs/core_catalog/bindings/bundles_extra_gb.help.lmx` | 0 | 6 | 6 |
| `docs/core_catalog/bindings/channel_codes_libcorrect.help.lmx` | 0 | 6 | 6 |
| `docs/core_catalog/bindings/control_extra_fusion.help.lmx` | 0 | 6 | 6 |
| `docs/core_catalog/bindings/control_extra_libcanard.help.lmx` | 0 | 6 | 6 |
| `docs/core_catalog/bindings/control_extra_lwip.help.lmx` | 0 | 6 | 6 |
| `docs/core_catalog/bindings/control_extra_nanomodbus.help.lmx` | 0 | 6 | 6 |
| `docs/core_catalog/bindings/control_extra_pid.help.lmx` | 0 | 6 | 6 |
| `docs/core_catalog/bindings/core_helpers_tlsf.help.lmx` | 0 | 6 | 6 |
| `docs/core_catalog/bindings/databases_mongo_c_driver.help.lmx` | 0 | 6 | 6 |
| `docs/core_catalog/bindings/documents_cgltf.help.lmx` | 0 | 6 | 6 |
| `docs/core_catalog/bindings/documents_gumbo.help.lmx` | 0 | 6 | 6 |
| `docs/core_catalog/bindings/documents_pdfgen.help.lmx` | 0 | 6 | 6 |
| `docs/core_catalog/bindings/documents_tomlc99.help.lmx` | 0 | 6 | 6 |
| `docs/core_catalog/bindings/documents_yxml.help.lmx` | 0 | 6 | 6 |
| `docs/core_catalog/bindings/extras_cglm.help.lmx` | 0 | 6 | 6 |
| `docs/core_catalog/bindings/extras_qrcodegen.help.lmx` | 0 | 6 | 6 |
| `docs/core_catalog/bindings/extras_quirc.help.lmx` | 0 | 6 | 6 |
| `docs/core_catalog/bindings/extras_tinyfiledialogs.help.lmx` | 0 | 6 | 6 |
| `docs/core_catalog/bindings/extras_whereami.help.lmx` | 0 | 6 | 6 |
| `docs/core_catalog/bindings/genann_genann.help.lmx` | 0 | 6 | 6 |
| `docs/core_catalog/bindings/geospatial_h3.help.lmx` | 0 | 6 | 6 |
| `docs/core_catalog/bindings/geospatial_minmea.help.lmx` | 0 | 6 | 6 |
| `docs/core_catalog/bindings/geospatial_rtree.help.lmx` | 0 | 6 | 6 |
| `docs/core_catalog/bindings/geospatial_shapelib.help.lmx` | 0 | 6 | 6 |
| `docs/core_catalog/bindings/graphics_gifdec.help.lmx` | 0 | 6 | 6 |
| `docs/core_catalog/bindings/graphics_lodepng.help.lmx` | 0 | 6 | 6 |
| `docs/core_catalog/bindings/graphics_microui.help.lmx` | 0 | 6 | 6 |
| `docs/core_catalog/bindings/graphics_nanojpeg.help.lmx` | 0 | 6 | 6 |
| `docs/core_catalog/bindings/graphics_nuklear.help.lmx` | 0 | 6 | 6 |
| `docs/core_catalog/bindings/graphics_olive.help.lmx` | 0 | 6 | 6 |
| `docs/core_catalog/bindings/graphics_sokol.help.lmx` | 0 | 6 | 6 |
| `docs/core_catalog/bindings/http_parser_llhttp.help.lmx` | 0 | 6 | 6 |
| `docs/core_catalog/bindings/kann_kann.help.lmx` | 0 | 6 | 6 |
| `docs/core_catalog/bindings/knowledge_extra_libdmtx.help.lmx` | 0 | 6 | 6 |
| `docs/core_catalog/bindings/knowledge_extra_libtiff.help.lmx` | 0 | 6 | 6 |
| `docs/core_catalog/bindings/knowledge_extra_libxls.help.lmx` | 0 | 6 | 6 |
| `docs/core_catalog/bindings/knowledge_extra_pcre2.help.lmx` | 0 | 6 | 6 |
| `docs/core_catalog/bindings/media_dr_wav.help.lmx` | 0 | 6 | 6 |
| `docs/core_catalog/bindings/media_h264bsd.help.lmx` | 0 | 6 | 6 |
| `docs/core_catalog/bindings/media_libwebp.help.lmx` | 0 | 6 | 6 |
| `docs/core_catalog/bindings/media_miniaudio.help.lmx` | 0 | 6 | 6 |
| `docs/core_catalog/bindings/media_minimp3.help.lmx` | 0 | 6 | 6 |
| `docs/core_catalog/bindings/media_nestegg.help.lmx` | 0 | 6 | 6 |
| `docs/core_catalog/bindings/media_pl_mpeg.help.lmx` | 0 | 6 | 6 |
| `docs/core_catalog/bindings/micro_mlp_afan_neural_network.help.lmx` | 0 | 6 | 6 |
| `docs/core_catalog/bindings/netsurf_extra_libcss.help.lmx` | 0 | 6 | 6 |
| `docs/core_catalog/bindings/netsurf_extra_libdom.help.lmx` | 0 | 6 | 6 |
| `docs/core_catalog/bindings/netsurf_extra_libparserutils.help.lmx` | 0 | 6 | 6 |
| `docs/core_catalog/bindings/network_extra_libevent.help.lmx` | 0 | 6 | 6 |
| `docs/core_catalog/bindings/network_extra_mdns.help.lmx` | 0 | 6 | 6 |
| `docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.help.lmx` | 0 | 6 | 6 |
| `docs/core_catalog/bindings/nnom_nnom.help.lmx` | 0 | 6 | 6 |
| `docs/core_catalog/bindings/numeric_extra_cminpack.help.lmx` | 0 | 6 | 6 |
| `docs/core_catalog/bindings/numeric_extra_fp16.help.lmx` | 0 | 6 | 6 |
| `docs/core_catalog/bindings/numeric_extra_imath.help.lmx` | 0 | 6 | 6 |
| `docs/core_catalog/bindings/numeric_extra_libbf.help.lmx` | 0 | 6 | 6 |
| `docs/core_catalog/bindings/numeric_extra_libfixmath.help.lmx` | 0 | 6 | 6 |
| `docs/core_catalog/bindings/numeric_extra_libtomfloat.help.lmx` | 0 | 6 | 6 |
| `docs/core_catalog/bindings/numeric_extra_pcg_c.help.lmx` | 0 | 6 | 6 |
| `docs/core_catalog/bindings/numeric_extra_pffft.help.lmx` | 0 | 6 | 6 |
| `docs/core_catalog/bindings/numeric_extra_softfloat.help.lmx` | 0 | 6 | 6 |
| `docs/core_catalog/bindings/orbits_sgp4.help.lmx` | 0 | 6 | 6 |
| `docs/core_catalog/bindings/pdf_extra_pdfio.help.lmx` | 0 | 6 | 6 |
| `docs/core_catalog/bindings/platform_extra_apr.help.lmx` | 0 | 6 | 6 |
| `docs/core_catalog/bindings/platform_extra_apr_util.help.lmx` | 0 | 6 | 6 |
| `docs/core_catalog/bindings/platform_extra_sdl3.help.lmx` | 0 | 6 | 6 |
| `docs/core_catalog/bindings/postgresql_postgresql_libpq.help.lmx` | 0 | 6 | 6 |
| `docs/core_catalog/bindings/science_extra_erfa.help.lmx` | 0 | 6 | 6 |
| `docs/core_catalog/bindings/scientific_formats_hdf5.help.lmx` | 0 | 6 | 6 |
| `docs/core_catalog/bindings/scientific_formats_libxml2.help.lmx` | 0 | 6 | 6 |
| `docs/core_catalog/bindings/scientific_formats_netcdf.help.lmx` | 0 | 6 | 6 |
| `docs/core_catalog/bindings/scientific_formats_pnetcdf.help.lmx` | 0 | 6 | 6 |
| `docs/core_catalog/bindings/storage_extra_flashdb.help.lmx` | 0 | 6 | 6 |
| `docs/core_catalog/bindings/storage_extra_littlefs.help.lmx` | 0 | 6 | 6 |
| `docs/core_catalog/bindings/storage_extra_qcbor.help.lmx` | 0 | 6 | 6 |
| `docs/core_catalog/bindings/systems_cjson.help.lmx` | 0 | 6 | 6 |
| `docs/core_catalog/bindings/systems_dyad.help.lmx` | 0 | 6 | 6 |
| `docs/core_catalog/bindings/systems_enet.help.lmx` | 0 | 6 | 6 |
| `docs/core_catalog/bindings/systems_libssh2.help.lmx` | 0 | 6 | 6 |
| `docs/core_catalog/bindings/systems_lz4.help.lmx` | 0 | 6 | 6 |
| `docs/core_catalog/bindings/systems_microtar.help.lmx` | 0 | 6 | 6 |
| `docs/core_catalog/bindings/systems_miniz.help.lmx` | 0 | 6 | 6 |
| `docs/core_catalog/bindings/systems_monocypher.help.lmx` | 0 | 6 | 6 |
| `docs/core_catalog/bindings/systems_tinycthread.help.lmx` | 0 | 6 | 6 |
| `docs/core_catalog/bindings/systems_tinydir.help.lmx` | 0 | 6 | 6 |
| `docs/core_catalog/bindings/tensors_mint.help.lmx` | 0 | 6 | 6 |
| `docs/core_catalog/bindings/tensors_utensil.help.lmx` | 0 | 6 | 6 |
| `docs/core_catalog/bindings/text_hash_extra_inih.help.lmx` | 0 | 6 | 6 |
| `docs/core_catalog/bindings/text_hash_extra_isocline.help.lmx` | 0 | 6 | 6 |
| `docs/core_catalog/bindings/text_hash_extra_libccd.help.lmx` | 0 | 6 | 6 |
| `docs/core_catalog/bindings/text_hash_extra_libtess2.help.lmx` | 0 | 6 | 6 |
| `docs/core_catalog/bindings/text_hash_extra_libunibreak.help.lmx` | 0 | 6 | 6 |
| `docs/core_catalog/bindings/text_paths_utf8.help.lmx` | 0 | 6 | 6 |
| `docs/core_catalog/bindings/xlsxio_expat.help.lmx` | 0 | 6 | 6 |
| `docs/core_catalog/bindings/xlsxio_minizip.help.lmx` | 0 | 6 | 6 |
| `docs/core_catalog/signature_adapters/base_libsodium.lm2` | 0 | 6 | 6 |
| `docs/core_catalog/signature_adapters/geospatial_rtree.lm2` | 0 | 6 | 6 |
| `docs/core_catalog/signature_adapters/graphics_libspng.lm2` | 0 | 6 | 6 |
| `docs/core_catalog/signature_adapters/media_dr_flac.lm2` | 0 | 6 | 6 |
| `docs/core_catalog/signature_adapters/media_dr_mp3.lm2` | 0 | 6 | 6 |
| `docs/core_catalog/signature_adapters/netsurf_extra_libnsgif.lm2` | 0 | 6 | 6 |
| `docs/core_catalog/signature_adapters/storage_extra_littlefs.lm2` | 0 | 6 | 6 |
| `docs/core_catalog/signature_adapters/text_hash_extra_isocline.lm2` | 0 | 6 | 6 |
| `docs/spec/examples/data_frames/002_multiple_depths.lm3` | 6 | 0 | 6 |
| `docs/spec/examples/data_frames/doc_examples/src/data_frames__002_multiple_depths.lm3` | 6 | 0 | 6 |
| `docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx` | 0 | 6 | 6 |
| `docs/com.mtk.map/p0/example.lmx` | 0 | 5 | 5 |
| `docs/com.mtk.map/src/anchors.lmx` | 0 | 5 | 5 |
| `docs/com.mtk.map/src/factory.lmx` | 0 | 5 | 5 |
| `docs/core_catalog/signature_adapters/base_cquadpack.lm2` | 0 | 5 | 5 |
| `docs/core_catalog/signature_adapters/base_sparse_grid_hw.lm2` | 0 | 5 | 5 |
| `docs/core_catalog/signature_adapters/control_extra_libcanard.lm2` | 0 | 5 | 5 |
| `docs/core_catalog/signature_adapters/storage_extra_tinycbor.lm2` | 0 | 5 | 5 |
| `docs/core_catalog/sqlite_catalog/src/native.lm2` | 0 | 5 | 5 |
| `docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardLisp.lmx` | 0 | 5 | 5 |
| `docs/com.mtk.map/src/bunch_metadata.lmx` | 0 | 4 | 4 |
| `docs/com.mtk.map/src/transfer.lmx` | 0 | 4 | 4 |
| `docs/core_catalog/signature_adapters/acoustic_jansson.lm2` | 0 | 4 | 4 |
| `docs/core_catalog/signature_adapters/base_libtommath.lm2` | 0 | 4 | 4 |
| `docs/core_catalog/signature_adapters/base_mpdecimal.lm2` | 0 | 4 | 4 |
| `docs/core_catalog/signature_adapters/bundles_extra_cute_sound.lm2` | 0 | 4 | 4 |
| `docs/core_catalog/signature_adapters/bundles_extra_cute_spritebatch.lm2` | 0 | 4 | 4 |
| `docs/core_catalog/signature_adapters/bundles_extra_ea_libc.lm2` | 0 | 4 | 4 |
| `docs/core_catalog/signature_adapters/media_pl_mpeg.lm2` | 0 | 4 | 4 |
| `docs/core_catalog/signature_adapters/numeric_extra_cminpack.lm2` | 0 | 4 | 4 |
| `docs/core_catalog/signature_adapters/pdf_extra_pdfio.lm2` | 0 | 4 | 4 |
| `docs/core_catalog/signature_adapters/storage_extra_flashdb.lm2` | 0 | 4 | 4 |
| `docs/core_catalog/signature_adapters/storage_extra_spiffs.lm2` | 0 | 4 | 4 |
| `docs/core_catalog/signature_adapters/text_hash_extra_xxhash_modern.lm2` | 0 | 4 | 4 |
| `docs/spec/patterns/LMX_Fn_Receivers/src/regex/primitives.lmx` | 0 | 4 | 4 |
| `docs/spec/patterns/LMX_Fn_Receivers/tests/reentry_bracket.lm3` | 0 | 4 | 4 |
| `docs/com.mtk.map/p0/incremental.lmx` | 0 | 3 | 3 |
| `docs/com.mtk.map/src/dictionary.lmx` | 1 | 2 | 3 |
| `docs/core_catalog/bindings/control.lm2` | 0 | 3 | 3 |
| `docs/core_catalog/signature_adapters/archives_nanopb.lm2` | 0 | 3 | 3 |
| `docs/core_catalog/signature_adapters/base_zlib.lm2` | 0 | 3 | 3 |
| `docs/core_catalog/signature_adapters/documents_cgltf.lm2` | 0 | 3 | 3 |
| `docs/core_catalog/signature_adapters/documents_fast_obj.lm2` | 0 | 3 | 3 |
| `docs/core_catalog/signature_adapters/media_TinySoundFont.lm2` | 0 | 3 | 3 |
| `docs/core_catalog/signature_adapters/media_minimp3.lm2` | 0 | 3 | 3 |
| `docs/core_catalog/signature_adapters/media_nestegg.lm2` | 0 | 3 | 3 |
| `docs/core_catalog/signature_adapters/netsurf_extra_libnsbmp.lm2` | 0 | 3 | 3 |
| `docs/core_catalog/signature_adapters/systems_lz4.lm2` | 0 | 3 | 3 |
| `docs/core_catalog/signature_adapters/systems_microtar.lm2` | 0 | 3 | 3 |
| `docs/spec/examples/data_frames/006_inactive_intermediate.lm3` | 3 | 0 | 3 |
| `docs/spec/examples/data_frames/doc_examples/src/data_frames__006_inactive_intermediate.lm3` | 3 | 0 | 3 |
| `docs/spec/patterns/LMX_Fn_Receivers/src/array_expression_ops.lmx` | 0 | 3 | 3 |
| `docs/spec/patterns/examples/SBCL_comparison/source/lmx/S24.lm3` | 0 | 3 | 3 |
| `docs/com.mtk.map/examples/message_case.lmx` | 0 | 2 | 2 |
| `docs/core_catalog/signature_adapters/archives_cmp.lm2` | 0 | 2 | 2 |
| `docs/core_catalog/signature_adapters/archives_kuba_zip.lm2` | 0 | 2 | 2 |
| `docs/core_catalog/signature_adapters/archives_zstd.lm2` | 0 | 2 | 2 |
| `docs/core_catalog/signature_adapters/bundles_extra_cute_net.lm2` | 0 | 2 | 2 |
| `docs/core_catalog/signature_adapters/bundles_extra_cute_sync.lm2` | 0 | 2 | 2 |
| `docs/core_catalog/signature_adapters/graphics_gifdec.lm2` | 0 | 2 | 2 |
| `docs/core_catalog/signature_adapters/graphics_lodepng.lm2` | 0 | 2 | 2 |
| `docs/core_catalog/signature_adapters/graphics_microui.lm2` | 0 | 2 | 2 |
| `docs/core_catalog/signature_adapters/graphics_tjpgdec.lm2` | 0 | 2 | 2 |
| `docs/core_catalog/signature_adapters/media_minih264.lm2` | 0 | 2 | 2 |
| `docs/core_catalog/signature_adapters/systems_libssh2.lm2` | 0 | 2 | 2 |
| `docs/core_catalog/signature_adapters/text_hash_extra_libccd.lm2` | 0 | 2 | 2 |
| `docs/core_catalog/signature_adapters/text_hash_extra_libtess2.lm2` | 0 | 2 | 2 |
| `docs/core_catalog/signature_adapters/xlsxio_xlsxio.lm2` | 0 | 2 | 2 |
| `docs/core_catalog/types/native_adapters/abi_bool.lm2` | 0 | 2 | 2 |
| `docs/core_catalog/types/native_adapters/abi_char.lm2` | 0 | 2 | 2 |
| `docs/core_catalog/types/native_adapters/abi_fast16.lm2` | 0 | 2 | 2 |
| `docs/core_catalog/types/native_adapters/abi_fast32.lm2` | 0 | 2 | 2 |
| `docs/core_catalog/types/native_adapters/abi_fast64.lm2` | 0 | 2 | 2 |
| `docs/core_catalog/types/native_adapters/abi_fast8.lm2` | 0 | 2 | 2 |
| `docs/core_catalog/types/native_adapters/abi_i16.lm2` | 0 | 2 | 2 |
| `docs/core_catalog/types/native_adapters/abi_i32.lm2` | 0 | 2 | 2 |
| `docs/core_catalog/types/native_adapters/abi_i64.lm2` | 0 | 2 | 2 |
| `docs/core_catalog/types/native_adapters/abi_i8.lm2` | 0 | 2 | 2 |
| `docs/core_catalog/types/native_adapters/abi_int.lm2` | 0 | 2 | 2 |
| `docs/core_catalog/types/native_adapters/abi_intmax.lm2` | 0 | 2 | 2 |
| `docs/core_catalog/types/native_adapters/abi_intptr.lm2` | 0 | 2 | 2 |
| `docs/core_catalog/types/native_adapters/abi_least16.lm2` | 0 | 2 | 2 |
| `docs/core_catalog/types/native_adapters/abi_least32.lm2` | 0 | 2 | 2 |
| `docs/core_catalog/types/native_adapters/abi_least64.lm2` | 0 | 2 | 2 |
| `docs/core_catalog/types/native_adapters/abi_least8.lm2` | 0 | 2 | 2 |
| `docs/core_catalog/types/native_adapters/abi_llong.lm2` | 0 | 2 | 2 |
| `docs/core_catalog/types/native_adapters/abi_long.lm2` | 0 | 2 | 2 |
| `docs/core_catalog/types/native_adapters/abi_ptrdiff.lm2` | 0 | 2 | 2 |
| `docs/core_catalog/types/native_adapters/abi_schar.lm2` | 0 | 2 | 2 |
| `docs/core_catalog/types/native_adapters/abi_short.lm2` | 0 | 2 | 2 |
| `docs/core_catalog/types/native_adapters/abi_sig_atomic.lm2` | 0 | 2 | 2 |
| `docs/core_catalog/types/native_adapters/abi_size.lm2` | 0 | 2 | 2 |
| `docs/core_catalog/types/native_adapters/abi_u16.lm2` | 0 | 2 | 2 |
| `docs/core_catalog/types/native_adapters/abi_u32.lm2` | 0 | 2 | 2 |
| `docs/core_catalog/types/native_adapters/abi_u64.lm2` | 0 | 2 | 2 |
| `docs/core_catalog/types/native_adapters/abi_u8.lm2` | 0 | 2 | 2 |
| `docs/core_catalog/types/native_adapters/abi_uchar.lm2` | 0 | 2 | 2 |
| `docs/core_catalog/types/native_adapters/abi_ufast16.lm2` | 0 | 2 | 2 |
| `docs/core_catalog/types/native_adapters/abi_ufast32.lm2` | 0 | 2 | 2 |
| `docs/core_catalog/types/native_adapters/abi_ufast64.lm2` | 0 | 2 | 2 |
| `docs/core_catalog/types/native_adapters/abi_ufast8.lm2` | 0 | 2 | 2 |
| `docs/core_catalog/types/native_adapters/abi_uint.lm2` | 0 | 2 | 2 |
| `docs/core_catalog/types/native_adapters/abi_uintmax.lm2` | 0 | 2 | 2 |
| `docs/core_catalog/types/native_adapters/abi_uintptr.lm2` | 0 | 2 | 2 |
| `docs/core_catalog/types/native_adapters/abi_uleast16.lm2` | 0 | 2 | 2 |
| `docs/core_catalog/types/native_adapters/abi_uleast32.lm2` | 0 | 2 | 2 |
| `docs/core_catalog/types/native_adapters/abi_uleast64.lm2` | 0 | 2 | 2 |
| `docs/core_catalog/types/native_adapters/abi_uleast8.lm2` | 0 | 2 | 2 |
| `docs/core_catalog/types/native_adapters/abi_ullong.lm2` | 0 | 2 | 2 |
| `docs/core_catalog/types/native_adapters/abi_ulong.lm2` | 0 | 2 | 2 |
| `docs/core_catalog/types/native_adapters/abi_ushort.lm2` | 0 | 2 | 2 |
| `docs/core_catalog/types/native_adapters/abi_wchar.lm2` | 0 | 2 | 2 |
| `docs/core_catalog/types/native_adapters/abi_wint.lm2` | 0 | 2 | 2 |
| `docs/spec/examples/catch_shared_handlers.lmx` | 0 | 2 | 2 |
| `docs/spec/examples/data_frames/001_own_and_retained_outer.lm3` | 2 | 0 | 2 |
| `docs/spec/examples/data_frames/004_recursive_own_data.lm3` | 2 | 0 | 2 |
| `docs/spec/examples/data_frames/005_independent_activations.lm3` | 2 | 0 | 2 |
| `docs/spec/examples/data_frames/doc_examples/src/data_frames__001_own_and_retained_outer.lm3` | 2 | 0 | 2 |
| `docs/spec/examples/data_frames/doc_examples/src/data_frames__004_recursive_own_data.lm3` | 2 | 0 | 2 |
| `docs/spec/examples/data_frames/doc_examples/src/data_frames__005_independent_activations.lm3` | 2 | 0 | 2 |
| `docs/spec/patterns/04_events_and_consistency/examples/lmx/041_saga.lm3` | 0 | 2 | 2 |
| `docs/spec/patterns/09_functional_computation/examples/lmx/084_execute_around.lm3` | 2 | 0 | 2 |
| `docs/spec/patterns/09_functional_computation/examples/lmx/procedural/084_execute_around.lm3` | 2 | 0 | 2 |
| `docs/spec/patterns/LMX_Fn_Receivers/src/corePerlExamples.lmx` | 0 | 2 | 2 |
| `docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx` | 0 | 2 | 2 |
| `docs/spec/patterns/LMX_Fn_Receivers/src/generic_combinators.lmx` | 0 | 2 | 2 |
| `docs/spec/patterns/LMX_Fn_Receivers/src/generic_functions.lmx` | 0 | 2 | 2 |
| `docs/spec/patterns/LMX_Fn_Receivers/src/generic_wrappers.lmx` | 0 | 2 | 2 |
| `docs/spec/patterns/LMX_Fn_Receivers/src/regex/text.lmx` | 0 | 2 | 2 |
| `docs/spec/patterns/LMX_Fn_Receivers/src/sequences_mutation.lmx` | 0 | 2 | 2 |
| `docs/spec/patterns/examples/SBCL_comparison/source/implementations/lmx/SI03.lmx` | 0 | 2 | 2 |
| `docs/spec/patterns/examples/SBCL_comparison/source/implementations/lmx/SI04.lmx` | 0 | 2 | 2 |
| `docs/spec/patterns/examples/SBCL_comparison/source/lmx/procedural/S24.lm3` | 0 | 2 | 2 |
| `docs/spec/patterns/examples/julia_comparison/library_comparisons/JI03.lmx` | 0 | 2 | 2 |
| `docs/spec/patterns/examples/julia_comparison/library_comparisons/JI04.lmx` | 0 | 2 | 2 |
| `docs/spec/patterns/examples/perl_comparison/library_comparisons/source/lmx/PI02.lmx` | 0 | 2 | 2 |
| `docs/spec/patterns/examples/perl_comparison/library_comparisons/source/lmx/PI03.lmx` | 0 | 2 | 2 |
| `docs/com.mtk.map/p0/adapter.lmx` | 0 | 1 | 1 |
| `docs/com.mtk.map/src/concurrency.lmx` | 0 | 1 | 1 |
| `docs/com.mtk.map/src/persistence_marks.lmx` | 0 | 1 | 1 |
| `docs/com.mtk.map/src/scope.lmx` | 0 | 1 | 1 |
| `docs/core_catalog/core/wrapper_examples.lm2` | 0 | 1 | 1 |
| `docs/core_catalog/signature_adapters/base_cmpfit.lm2` | 0 | 1 | 1 |
| `docs/core_catalog/signature_adapters/base_stc.lm2` | 0 | 1 | 1 |
| `docs/core_catalog/signature_adapters/documents_gumbo.lm2` | 0 | 1 | 1 |
| `docs/core_catalog/signature_adapters/documents_libyaml.lm2` | 0 | 1 | 1 |
| `docs/core_catalog/signature_adapters/documents_tomlc99.lm2` | 0 | 1 | 1 |
| `docs/core_catalog/signature_adapters/http_parser_llhttp.lm2` | 0 | 1 | 1 |
| `docs/core_catalog/signature_adapters/knowledge_extra_liblbfgs.lm2` | 0 | 1 | 1 |
| `docs/core_catalog/signature_adapters/knowledge_extra_matio.lm2` | 0 | 1 | 1 |
| `docs/core_catalog/signature_adapters/media_libwebp.lm2` | 0 | 1 | 1 |
| `docs/core_catalog/signature_adapters/numeric_extra_libbf.lm2` | 0 | 1 | 1 |
| `docs/core_catalog/signature_adapters/storage_extra_qcbor.lm2` | 0 | 1 | 1 |
| `docs/core_catalog/signature_adapters/systems_cjson.lm2` | 0 | 1 | 1 |
| `docs/core_catalog/signature_adapters/systems_dyad.lm2` | 0 | 1 | 1 |
| `docs/core_catalog/signature_adapters/systems_tinycthread.lm2` | 0 | 1 | 1 |
| `docs/core_catalog/signature_adapters/tensors_utensil.lm2` | 0 | 1 | 1 |
| `docs/core_catalog/signature_adapters/text_hash_extra_inih.lm2` | 0 | 1 | 1 |
| `docs/core_catalog/signature_adapters/text_paths_utf8.lm2` | 0 | 1 | 1 |
| `docs/core_catalog/sqlite_catalog/src/catalogue.lm2` | 0 | 1 | 1 |
| `docs/core_catalog/types/abi_registry.lmx` | 0 | 1 | 1 |
| `docs/core_catalog/types/abi_types.lmx` | 0 | 1 | 1 |
| `docs/runtime_server/examples/03_local_messages.lmx` | 0 | 1 | 1 |
| `docs/runtime_server/src/catalogue.lmx` | 0 | 1 | 1 |
| `docs/spec/examples/lmx_expression_revision/002_computed_expansion.lm3` | 1 | 0 | 1 |
| `docs/spec/patterns/03_domain_and_persistence/examples/lmx/016_repository.lm3` | 0 | 1 | 1 |
| `docs/spec/patterns/03_domain_and_persistence/examples/lmx/017_unit_of_work.lm3` | 0 | 1 | 1 |
| `docs/spec/patterns/04_events_and_consistency/examples/lmx/086_idempotent_consumer_inbox.lm3` | 0 | 1 | 1 |
| `docs/spec/patterns/05_cloud_and_resilience/examples/lmx/039_retry.lm3` | 0 | 1 | 1 |
| `docs/spec/patterns/05_cloud_and_resilience/examples/lmx/054_competing_consumers.lm3` | 0 | 1 | 1 |
| `docs/spec/patterns/05_cloud_and_resilience/examples/lmx/087_backpressure.lm3` | 0 | 1 | 1 |
| `docs/spec/patterns/09_functional_computation/examples/lmx/083_trampoline.lm3` | 0 | 1 | 1 |
| `docs/spec/patterns/10_algorithms/examples/lmx/common/105_dijkstra.lm3` | 0 | 1 | 1 |
| `docs/spec/patterns/10_algorithms/examples/lmx/procedural/101_breadth_first_search.lm3` | 0 | 1 | 1 |
| `docs/spec/patterns/10_algorithms/examples/lmx/procedural/102_topological_sort.lm3` | 0 | 1 | 1 |
| `docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardObjects.lmx` | 0 | 1 | 1 |
| `docs/spec/patterns/LMX_Fn_Receivers/src/lowerBound.lmx` | 0 | 1 | 1 |
| `docs/spec/patterns/LMX_Fn_Receivers/src/regex/combinators.lmx` | 0 | 1 | 1 |
| `docs/spec/patterns/LMX_Fn_Receivers/src/regex/operations.lmx` | 0 | 1 | 1 |
| `docs/spec/patterns/LMX_Fn_Receivers/src/sequences.lmx` | 0 | 1 | 1 |
| `docs/spec/patterns/LMX_Fn_Receivers/src/structures.lmx` | 0 | 1 | 1 |
| `docs/spec/patterns/examples/SBCL_comparison/source/implementations/lmx/shared_dependencies.lmx` | 0 | 1 | 1 |
| `docs/spec/patterns/examples/SBCL_comparison/source/lmx/S14.lm3` | 0 | 1 | 1 |
| `docs/spec/patterns/examples/SBCL_comparison/source/lmx/procedural/S08.lm3` | 0 | 1 | 1 |
| `docs/spec/patterns/examples/haskell_comparision/source/lmx/H08.lm3` | 0 | 1 | 1 |
| `docs/spec/patterns/examples/haskell_comparision/source/lmx/H09.lm3` | 0 | 1 | 1 |
| `docs/spec/patterns/examples/haskell_comparision/source/lmx/procedural/V02.lm3` | 0 | 1 | 1 |
| `docs/spec/patterns/examples/julia_comparison/library_comparisons/JI02.lmx` | 0 | 1 | 1 |
| `docs/spec/patterns/examples/julia_comparison/library_comparisons/shared_dependencies.lmx` | 0 | 1 | 1 |
| `docs/spec/patterns/examples/julia_comparison/source/lmx/procedural/J03.lm3` | 0 | 1 | 1 |
| `docs/spec/patterns/examples/julia_comparison/source/lmx/procedural/J06.lm3` | 0 | 1 | 1 |
| `docs/spec/patterns/examples/julia_comparison/source/lmx/procedural/J11.lm3` | 0 | 1 | 1 |
| `docs/spec/patterns/examples/julia_comparison/source/lmx/procedural/J18.lm3` | 0 | 1 | 1 |
| `docs/spec/patterns/examples/libraries/lmx/Cycles.lm3` | 0 | 1 | 1 |
| `docs/spec/patterns/examples/perl_comparison/library_comparisons/source/lmx/PI07.lmx` | 0 | 1 | 1 |
| `docs/spec/patterns/examples/perl_comparison/source/lmx/P24.lm3` | 1 | 0 | 1 |
| `docs/spec/patterns/examples/perl_comparison/source/lmx/procedural/P07.lm3` | 0 | 1 | 1 |
| `docs/spec/patterns/examples/perl_comparison/source/lmx/procedural/P17.lm3` | 0 | 1 | 1 |
| `docs/spec/patterns/examples/perl_comparison/source/lmx/procedural/P18.lm3` | 0 | 1 | 1 |
| `docs/spec/patterns/examples/perl_comparison/source/lmx/procedural/P19.lm3` | 0 | 1 | 1 |
| `docs/spec/patterns/examples/perl_comparison/source/lmx/procedural/P24.lm3` | 1 | 0 | 1 |
Итого файлов: 470; строк: 30054.

## Раздел: `lmx-dev/kernel-draft/` (отдельно)

| место | категория | цитата |
| --- | --- | --- |
| `lmx-dev/kernel-draft/HANDOFF.md:38` | C | DATA и CODE допускают выход на любое число уровней без обязательного закрывающего маркера. |
| `lmx-dev/kernel-draft/HANDOFF.md:41` | AB | В DATA return описывает результат. Return не выполняет роль trailer и не присоединяется к |
| `lmx-dev/kernel-draft/HANDOFF.md:52` | F | return: 0 |
| `lmx-dev/kernel-draft/README.md:93` | C | Выход на любое число уровней допустим и в DATA, и в CODE без обязательного закрывающего маркера. |
| `lmx-dev/kernel-draft/README.md:99` | A | CODE. В DATA return описывает результат. Роли trailer у return нет: действие возврата метода пишется |
| `lmx-dev/kernel-draft/VERIFICATION.md:103` | AB | многоуровневый dedent в DATA и CODE, отсутствие return-trailer, обычные end-имена и семантическую |

