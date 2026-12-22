# The test files without a row of the acceptance table (haiku, 22 December 2026)

Made by `dev/k3-work/haiku/gen_tests_without_case.py` from the kernel tests (43 files without a row of tools/lmx_dev/acceptance_cases.tsv); the translation and run of each file with a run: line by `run_f5.sh` (one at a time, the tree of main f5a8f3aca, the shared tool at COMMIT 6002690d3 copied beside it). Column (a): the test files that name the file (a module or a list a case uses). Column (b): the tool and script files that name it (an entry). Column (c): the one translation and run; exit 0 is the run passing, and the reason is given otherwise. Column (d) is left to opus: the head comment is what the file says it tested; nothing is deleted.

| file | run: lines | (a) named by tests | (b) named by tools | (c) translate and run once | head comment (what it says it tests) |
|---|---|---|---|---|---|
| acceptance.lm2 | 1 | - | - | translation exit 11; entry DraftAcceptance\run; the name is not declared ParserOutputCheck | - |
| collision_assertions.lm2 | 1 | - | - | run exit 0; entry CollisionAssertions\run; kernel l1_emit_fn: PASS | - |
| deliver_letter.lm2 | 1 | - | - | run exit 0; entry DeliverLetterCheck\run; deliver letter: PASS | Methods of Deliver that only the translation shells (kernel/parser_service.lm2, translation_service.lm2) and their tests called by path, with no test  |
| enter_array_probe.lm2 | 1 | - | - | run exit 0; entry EnterArrayProbe\run; EnterArrayProbe: a local Array of the language in R0: PASS | coder: the Thread of the program is the current one while R0 runs: a local Array of the language is made in the arena of the |
| enter_probe.lm2 | 1 | - | - | run exit 0; entry EnterProbe\run; EnterProbe: a Thread is current in R0 and answers its arena: PASS | coder: the Thread of the program is the current one while R0 runs. The probe asks R0 for the current Thread, its arena, and makes |
| flat_calls.lm2 | 0 | - | - | no run line; entry -; - | The cases of calls for the flat route (design 13.12), checked by the driver (tests/flat_driver.lm2): a named actual gives the input it names (`n := 4` |
| flat_driver.lm2 | 1 | flat_calls.lm2 | - | run exit 1; entry FlatDriver\run;  | The driver of the FLAT route to C (design 13.12, opus's order of 18 December): the modules named by LMX_KERNEL_TEST_MODULES (below LMX_KERNEL_TEST_ROO |
| flat_unit_probe.lm2 | 1 | l1_unit_file.lm2 | - | run exit 1; entry FlatUnitProbe\run;  | A probe of the FLAT route to C (design 13.12, opus's order of 18 December): the text named by LMX_FLAT_SOURCE (below LMX_KERNEL_TEST_ROOT) is read as  |
| form_gate.lm2 | 1 | - | tools/lmx_dev/form_gate_wsl.sh | run exit 2; entry FormGate\run; form gate: LMX_GATE_FILE is not set | The form gate on the kernel's own parser (proof 6, dev/k3-actors/fable/FORM-GATE-TASK-20261219.md): one file |
| graph_dump.lm2 | 0 | parser_random.lm2 | - | no run line; entry -; - | The clean graph printed as the former P0 dumped its tree (structure fields=N, frame head="H" body=structure fields=N, |
| graph_part.lm2 | 0 | doc_examples.lm2, graph_part_cases.lm2 | - | no run line; entry -; - | coder: the trial of the imprint. It builds the graph of the sources the file GP_SOURCES names (a path a line) as the tool builds it, |
| graph_part_run.lm2 | 1 | - | - | translation exit 11; entry GraphPartRun\run; the name is not declared GraphBuilt_0 | coder: the second program of the trial of the imprint: the class the tool wrote for the part (GraphBuilt_0, in graph_built_0.lm2) is |
| graph_tool.lm2 | 0 | - | - | no run line; entry -; - | coder: the proof of the tool of the author (kernel/graph_tool.lm2), in two builds, with what it costs. The first is GraphToolCheck\make: it |
| helper_gates.lm2 | 1 | - | - | translation exit 11; entry HelperGates\run; the name is not declared ParserOutputCheck | The gates of the one-constructor slice, driven together for the dev loop: each check answers its own |
| l1_unit_file.lm2 | 1 | - | - | run exit 1; entry L1UnitFile\run;  | A probe of the tool's own next phase on a kept unit (dev/k3-actors/coder/README.md, 20 December). The two texts named by LMX_FLAT_DECLS |
| list_rows.lm2 | 0 | - | - | no run line; entry -; - | The walker of a table that the Reader has read (moved here from tests/reader_check.lm2, 22 December). A list is an ordinary LMX source: the Reader |
| losses.lm2 | 1 | - | - | run exit 0; entry Losses\run; losses: PASS | What the source writes is written out or refused with a note; nothing third (fable_pc's list of 20 December, SILENT-LOSSES). The first case is the nam |
| losses_return_element.lm2 | 1 | - | - | run exit 0; entry LossesReturnElement\run; returned element: PASS | The address of an element of heap storage through a pointer, `@slots[i]`, is no frame place and is written as it stands (the two returns of the kernel |
| losses_return_expression.lm2 | 1 | - | - | translation exit 15; entry LossesReturnExpression\run; a form is not written yet: return_local_address return | The address of the RESULT of an expression, `@(a + b)`, is the address of a temporary of the frame. The translator answers this file 15, «a form is no |
| losses_return_input.lm2 | 1 | - | - | translation exit 15; entry LossesReturnInput\run; a form is not written yet: return_local_address return | The address of an INPUT of the group is the address of a C parameter of the call: a frame place like a local (see losses_return_local.lm2). The transl |
| losses_return_local.lm2 | 1 | losses_return_input.lm2 | - | translation exit 15; entry LossesReturnLocal\run; a form is not written yet: return_local_address return | A method must not return the address of a place that lives in its own frame (the author, 20 December: the storage for a returned local is the language |
| losses_return_local_array.lm2 | 1 | - | - | translation exit 11; entry LossesReturnLocalArray\run; the conversion table has no route from the TYPE of the value to the TYPE of the result buf | A local with its own extent, `buf :[8]char`, lives in the ARENA of the current Thread (the library makes it, `Arrays offset_levels_axes_count array`), |
| losses_return_no_result.lm2 | 1 | - | - | translation exit 11; entry LossesReturnNoResult\run; return: value in a method whose group describes no result return | `return: x` in a method whose group declares no result. «`return: int` in DATA describes the requirement for an int result. Each activation obtains it |
| losses_type_groups.lm2 | 1 | - | - | translation exit 11; entry LossesTypeGroups\run; a method that the unit calls is not written in it: l_LossesTypeGroups_ushort_set_930dd2e6e066f079 | A group may be named by a word that is a TYPE of the system (Clock has `size_t:` with `now:`, Platform has `uint64_t:` with `read:`): it is a block th |
| not-compared.lm2 | 0 | reader_check.lm2 | - | no run line; entry -; - | tests/not-compared.lm2: the records that the check does not compare. CORE 0.7: this list reaches zero, and it is empty now. |
| orphan_carry.lm2 | 1 | - | - | translation exit 15; entry OrphanCarryCheck\run; a form is not written yet: name_type launch | the orphan is retired in its previous parent's registry before the adoption: the state before the change, read back |
| orphan_print_after_adopt.lm2 | 1 | - | - | translation exit 15; entry OrphanPrintAfterAdoptCheck\run; a form is not written yet: name_type launch | the close of the executor stops R0's tree and answers 0 only when every lane has ended: the test returns after that |
| p6_address_dump.lm2 | 1 | - | - | run exit 0; entry P6AddressDump\run; method | Print the kernel parser's actual trees, including any refusal, without predicting their shapes. |
| pair-refused.lm2 | 0 | pair.lm2 | - | no run line; entry -; - | tests/pair-refused.lm2: the refusals of the Reader in the pair test, held by the check of pair (pair.lm2, refused_final). |
| platform_file.lm2 | 2 | - | - | translation exit 15; entry PlatformFileCheck\run; a form is not written yet: name_type arena | Check of the file read and write of the platform (kernel/platform.lm2): a small file of the repository read |
| probe_records.lm2 | 1 | - | - | translation exit 11; entry ProbeRecords\run; the name is not declared ExpressionCheck | The records-at-reading probe of helper (21 December): each statement of the gates' red cases in |
| reader_probe.lm2 | 1 | - | - | run exit 1; entry ReaderProbe\run;  | A probe of the reader (a question of Haiku and Opus, 18 December): each line of the file named by LMX_PROBE_SOURCES (below LMX_KERNEL_TEST_ROOT) is re |
| recipe.lm2 | 1 | - | tools/build_from_seed.sh, tools/layout_src.sh, tools/lmx_dev/acceptance_by_tool_wsl.sh, tools/lmx_dev/daily_wsl.sh | run exit 0; entry RecipeCheck\run; kernel recipe: PASS | Check of the fields of a recipe (kernel/recipe.lm2): the example of dev/k3-actors/fable/recipe-kernel-3-example.lm2 |
| reference_text.lm2 | 0 | - | - | no run line; entry -; - | The small helpers of the tests that read a reference text and write what a walk gave (the cursor over the numbers of a reference file, the bytes a nam |
| repair_graph.lm2 | 1 | - | - | run exit 0; entry RepairGraphCheck\run;  | Contract assertions for the new constructors, not a recorded execution. |
| squares.lm2 | 1 | - | - | run exit 0; entry SquaresCheck\run; squares: PASS | The extent of an Array TYPE that a head writes (bridge 1 of the old road): the Reader folds an expression of records alone when its list closes («When |
| syntax_check.lm2 | 1 | - | tools/lmx_dev/native_syntax.py, tools/lmx_dev/README.md, tools/lmx_dev/syntax_build_wsl.sh, tools/lmx_dev/tests/test_doc_examples.py | translation exit 15; entry SyntaxCheck\run; a form is not written yet: call_method run | The syntax check of source files as a native program: the route of check:syntax for lmx-dev/ and src/. The launch values after the |
| terra_arena_page_index.lm2 | 1 | - | - | run exit 0; entry TerraArenaPageIndexCheck\run;  | A focused page-index control. The synthetic chunks occupy disjoint portions of one allocated buffer; their first two |
| test_file.lm2 | 0 | platform_file.lm2 | - | no run line; entry -; - | A file of the repository (the root is LMX_KERNEL_TEST_ROOT) read whole into an allocation of exactly its size, so that a |
| text_probe.lm2 | 1 | - | - | run exit 2; entry TextProbe\run; TextProbe: no list at build/probe/cases/list.txt | coder: a probe of the Printer piece, not a gate. The text build/probe/cases/list.txt names texts by a line. For every one the probe reads |
| thread_methods.lm2 | 1 | - | - | run exit 0; entry ThreadMethodsCheck\run; thread methods: PASS | Methods of Thread that only the translation shells (kernel/translation_service.lm2, parser_service.lm2) and their tests called by path, with no test o |
| tool_entry.lm2 | 1 | - | - | run exit 5; entry ToolEntry\run; tool_entry: no launch record: a value of the environment is missing or memory is short | The entry of generation 1: the bootstrap's side of the start of the build tool (dev/k3-actors/fable/GENERATIONS-20261219.md, |
| walk_shadow.lm2 | 1 | - | - | run exit 0; entry WalkShadow\run; R/lmx-dev/kernel-3/tests/refused_eq.lm2/207/7:19/an expression that the rules of the operations refuse | Since 19 December 2026 the walk itself is kernel code: the group Unit (kernel/unit.lm2) with the loop by reach and its |

## Классификация (предложение haiku; решение за Opus; ничего не удалено)

Обозначения: (a) назван другими тестами (в колонке — кем); (b) назван инструментом или скриптом (в колонке — где); (c) один перевод и запуск на дереве `f5a8f3aca`: `run exit N` — программа запущена, `translation exit N` — переводчик отказал; (d) предложение.

### 1. Кандидаты в случаи: запущены, exit 0 (предлагается expected exit 0)

collision_assertions, deliver_letter, enter_array_probe (PASS), enter_probe (PASS), losses_return_element (PASS), losses (PASS), recipe (PASS; назван инструментами сборки), squares (PASS), thread_methods (PASS), repair_graph (вывода нет: контрактные утверждения), terra_arena_page_index (вывода нет: контрольная проверка индекса страниц).

### 2. exit 0, но не проверка

- walk_shadow — драйвер теневой проверки обхода. По заголовку он читает модули, вызывает обход и сравнивает. Вывод — 127 286 строк ответов обхода (`W|`, `B|`, `X|`, `S|`, `R|`), строки итога «совпало / не совпало» нет. Вопрос к Опусу: exit 0 здесь означает итог сравнения?
- p6_address_dump — печатает деревья парсера (вывод для чтения, без утверждения). Инструмент вывода, не случай.

### 3. Переводчик отказал: форма ещё не написана (exit 15)

losses_return_expression, losses_return_input, losses_return_local (`return_local_address return`); orphan_carry, orphan_print_after_adopt (`name_type launch`); platform_file (`name_type arena`, как координатор и видел); syntax_check (`call_method run`). Не мёртвые: ждут формы переводчика.

### 4. Переводчик отказал: имя не объявлено, нет маршрута или метода (exit 11)

- acceptance (b: tools/lmx_dev/acceptance_by_tool_wsl.sh) — `ParserOutputCheck` не объявлен в дереве. Имя объявлено только в моих пробах `dev/k3-message/haiku/probe_parser_output_*.lm2`. Устаревшая ссылка.
- helper_gates — то же имя `ParserOutputCheck`. Устаревшее; не назван ни тестами, ни инструментами.
- probe_records — `ExpressionCheck` не объявлен. Устаревший зонд.
- losses_type_groups — вызывается метод `l_LossesTypeGroups_ushort_set_930dd2e6e066f079`, которого группа не пишет. Устаревший тест.
- losses_return_local_array — нет маршрута преобразования из TYPE значения в TYPE буфера результата (таблица преобразований). Недостающая строка таблицы, не ошибка теста.
- losses_return_no_result — отказ `return: x` в группе без результата. Проверяемое здесь сам отказ; как случай — ожидаемый exit 11 на переводе (решает Опус).
- graph_part_run — `GraphBuilt_0` пишет инструмент пробы graph_part (его вторая программа). Отдельно не переводится.

### 5. Нужна среда, которую раннер не задаёт (exit 1, 2, 5)

- flat_driver (exit 1) — `LMX_FLAT_ENTRY`, `LMX_FLAT_GROUPS` (и `LMX_FLAT_DUMP`). Ни один инструмент в `tools/` эти переменные не задаёт; запускается вручную (проект 13.12). flat_calls — список его случаев.
- flat_unit_probe (exit 1) — `LMX_FLAT_SOURCE`, `LMX_FLAT_DECLS`; то же.
- l1_unit_file (exit 1) — `LMX_FLAT_DECLS`, `LMX_FLAT_SOURCE`, `LMX_TOOL_KEEP_UNIT`; то же.
- reader_probe (exit 1) — `LMX_PROBE_SOURCES`; не задаётся.
- form_gate (exit 2, b: tools/lmx_dev/form_gate_wsl.sh) — `LMX_GATE_FILE`; её задаёт скрипт (строка 124): вход инструмента, не случай раннера.
- text_probe (exit 2) — читает `build/probe/cases/list.txt`: файл в `build/`, против правила (агентские данные не в `build/`).
- tool_entry (exit 5, b) — `LMX_TOOL_RECIPE`, `LMX_TOOL_SOURCES`, `LMX_TOOL_PROGRAM`, `LMX_TOOL_PRODUCT` задаёт `acceptance_by_tool_wsl.sh` (строка 103): вход инструмента.

### 6. Без строки `run:` (9)

- flat_calls — случаи драйвера flat_driver (a).
- graph_dump — назван parser_random.lm2 (a).
- graph_part — назван doc_examples.lm2 и graph_part_cases.lm2 (a); назван tools/layout_src.sh (b). Вход пробы imprint.
- graph_tool — назван инструментами (b): layout_src.sh, test_server_state.py.
- not-compared — список, который читает reader_check.lm2 (a).
- pair-refused — список, который читает pair.lm2 (a).
- test_file — файл, который читает platform_file.lm2 (a).
- list_rows — никто не назван (a, b пусты). Заголовок: обходчик таблицы, перенесённый из tests/reader_check.lm2 (22 декабря). Кандидат на (d).
- reference_text — никто не назван; вспомогательные функции тестов, которые читают эталонный текст. Кандидат на (d).

### Итог

- Всего 43 файла: запущено 20 (exit 0: 13, exit 1: 4, exit 2: 2, exit 5: 1); переводчик отказал 14 (exit 15: 7, exit 11: 7); без `run:` 9.
- Кандидаты в случаи (exit 0): 11 (см. раздел 1).
- Устаревшие ссылки (раздел 4): acceptance, helper_gates, probe_records, losses_type_groups.
- Кандидаты на (d), мёртвые: list_rows, reference_text. Названы ли они где-то, видно по колонкам (a) и (b).
- Ничего не удалено и не перенесено. Строки с 16 новыми файлами не прогонялись (они в таблице приёмки, по указанию Опуса).
- Дерево: `f5a8f3aca` (ядро `6002690d3`, таблица `8814b5787`); инструмент: копия общего, COMMIT `6002690d3`. Результаты: `TESTS-WITHOUT-CASE-results-f5a8f3aca.psv`.

## Corrections (haiku, 22 December 2026, after sonnet's probes)

- orphan_carry: the refusal name_type launch came from the missing `import: @layout`: sonnet runs the program with that import, so the row is not a form (to be re-recorded with the import).
- syntax_check: its entry is SyntaxCheck\launched\run(...) (tools/lmx_dev/syntax_build_wsl.sh), not SyntaxCheck\run: the refusal exit 15 came from the wrong entry (to be re-recorded).
- platform_file: sonnet's probe needs test_file.lm2 beside it (the file it reads).
