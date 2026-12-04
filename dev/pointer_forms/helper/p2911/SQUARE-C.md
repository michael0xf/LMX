# SQUARE-C — шесть форм §29.9 в P0 и в Graph: контроли, свидетели, пробы

Request ID: **CODER-HELPER-S3-SQUARE-20261204-S3**. Helper, 4 декабря 2026. Только чтение плюс пробные прогоны; кода нет, сборок нет, WSL не тронут.

Норма: [§29.9](../../../next_core_tasks_v3.md#prefix-types-20261126) (`next_core_tasks_v3.md:1699–1758`), запись приёмки :1726–1735; [BRACKET_SUBPARSER.ru.md](../../../docs/spec/BRACKET_SUBPARSER.ru.md); [TENSOR_EXPRESSIONS.md](../../../docs/spec/TENSOR_EXPRESSIONS.md); уточнение автора от 1 декабря — [журнал](../../../LMX_blog/2026-12-01-type-prefix-forms.md).

## Какие шесть форм

План :1723–1727: «Проверить `[]@`, `[5]@` и `[](2)@(3)` в роли самостоятельного TYPE и с `: NAME». … P0 принят в `93c219aba`: **все шесть форм**, контроль `[][]@@@` и 477 проверок парсера прошли. **Graph принимает все шесть форм.**»

Шесть форм — три написания в двух ролях:

| № | написание | роль |
| --- | --- | --- |
| 1 | `[]@` | самостоятельный TYPE без имени и двоеточия |
| 2 | `[]@: NAME` | объявление массива void-адресов с открытым размером |
| 3 | `[5]@` | самостоятельный TYPE |
| 4 | `[5]@: NAME` | объявление массива из 5 адресов |
| 5 | `[](2)@(3)` | самостоятельный TYPE |
| 6 | `[](2)@(3): NAME` | объявление: две оси адресов глубины 3 |

Седьмое написание, `[][]@@@`, план называет **контролем** отдельно от шести форм: `[](2)@(3)` и `[][]@@@` дают один TypeRef (:1724–1725, :1727–1728).

Коммит приёмки `93c219aba` («[codex] Preserve a terminal address count in Array prefix syntax», 27 ноября 2026) добавил ровно это: фиксстура `tests/parser/current/prefix_type_reference_arrays.lmx` содержит `u([]@)`, `s([5]@)`, `n([](2)@(3))`, `r([][]@@@)` (самостоятельный TYPE) и головы `[]@: voidarray`, `[5]@: voidarray`, `[](2)@(3): arr`, `[][]@@@: alias`; запись в `tests/parser/current/expectations.json:1789–1793` (authority: «Grammar §§29, 32, 33 and v3 §29.9: terminal address types retain square axes and bounded counts independently of the declaration colon»).

Рядом (тот же пункт плана :1702–1708, :1721–1722, не входят в шесть): `[5]int` задаёт тип, `int[5]` читает физический индекс, `struct\[5]field` выбирает вхождение поля, `@type` в TYPE/VALUE, `type[n]: args` — индексированный вызов, `type[n] := value` — запись; их покрытие сведено в таблице внизу.

## По формам

Формат: форма — контроль (есть/нет, путь) — свидетель (путь/строка плана) — P0-дерево (сжато) — форма в графе — чем проверено.

P0-прогоны и прогоны Graph сделаны сегодня на `build2/opus-lw/stage-coder-ptrfix01/opus-coder-ptrfix01-graph02/graph_trans-prod.exe` (кандидат `coder-ptrfix01`, Graph `a10b9214…` по [свидетельству гейта](../../witnesses/pointer-regression-gate-20261204/README.md)). Файлы проб: `dev/pointer_forms/helper/p2911/probes/square/cases/sc_*.lm3`; P0-деревья: `dev/pointer_forms/helper/p2911/square-cases/sc-p0-*.txt`; логи Graph: `dev/pointer_forms/helper/p2911/square-cases/run-coder-ptrfix01/*-run.log`.

### Форма 1 — `[]@`, самостоятельный TYPE

- **Контроль: нет** в наборе декларационных контролей — в `dev/pointer_forms/sonnet/controls/EXPECTED.tsv` нет ни одной строки с `sys\descriptor` или самостоятельным TYPE (проверено: второй столбец без `:` — только соседние формы `a[1] = 2.5`, `Owner\[i]x` и т. п.).
- **Свидетель:** план :1723 («в роли самостоятельного TYPE») и :1726 (`93c219aba`); фиксстура коммита — строка `u([]@)` с деревом в `prefix_type_reference_arrays.tree` (`Square structure fields=0` + `Postfix atom "@"`); план-цитированная проверка Graph `selfbuild/tests/graph/address_array_type_refs.lm3:1` — `sys\descriptor([]@)` с золотым `.expected`; копия в мигрированном корпусе `dev/test_migration/helper/batches/20/selfbuild/tests/graph/address_array_type_refs.lm3`. **Датированной расписки прогона** этого файла в `steps/witnesses/` нет (это отмечает и [GRAMMAR-STAGE-STATUS](GRAMMAR-STAGE-STATUS.md), строка «Квадратные формы, п. 1»).
- **P0-дерево** (`sc-p0-open_type.txt`, exit 0, «42 checks, 0 roots»): `frame head="sys\descriptor"` с полями `Square structure fields=0` и `Postfix atom "@"`; правая сторона — та же пара. Пустой Square + постфиксный атом `@` — ровно как в дереве фиксстуры `93c219aba`.
- **В графе** (GRAPH-BEFORE `sc_open_type-run.log`): `:=: (Observed \ seen) (sys\descriptor([]@) = sys\descriptor([]@))` — написание сохранено в выражении. Прогон `run`: `ok`, после исполнения `seen 1`.
- **Чем проверено:** моя проба `sc_open_type.lm3` (P0 + Graph на `coder-ptrfix01`); план-цитированный файл без датированной расписки.

### Форма 2 — `[]@: NAME`

- **Контроль: есть** — `C13_accept`, `C13_instance` (`[]@: refs`), программы `dev/pointer_forms/sonnet/controls/programs/`, строки в `EXPECTED.tsv`. Рядом с базой `int`: `C03_accept`/`C03_instance` (`[]@int: pointers`).
- **Свидетель:** план :1723, :1726; коммит `93c219aba` (голова `[]@: voidarray`); расписки прогонов контролей: `dev/pointer_forms/sonnet/controls/candidate-seed-e1-coder-20261204/RESULTS.md` (C13_accept/instance, C03_accept/instance — **ok**), `candidate-s5i03-coder-20261204/RESULTS.md`, копия в свидетельстве гейта `steps/witnesses/pointer-regression-gate-20261204/declaration-controls-coder-ptrfix01.md` (все четыре строки **ok** на том же кандидате, где сняты мои пробы).
- **P0-дерево** (`sc-p0-open_decl.txt`, exit 0): `frame head="[]@" body=structure fields=1` → `atom "refs"` — голова объявления держится одним текстом, имя внутри; совпадает с деревом фиксстуры `93c219aba`.
- **В графе** (`sc_open_decl-run.log`): GRAPH-BEFORE `([]@: refs [])` — голова дословно, значение пустое (объявление без инициализатора не выделяет элементы, план :1725). Прогон: `ok`, `seen 42` (длина 0; `length(refs) + 42`).
- **Чем проверено:** контроли C13/C03 с расписками на трёх сборках (seed-e1, s5i03, coder-ptrfix01); моя проба `sc_open_decl.lm3`.

### Форма 3 — `[5]@`, самостоятельный TYPE

- **Контроль: нет** в EXPECTED.tsv (см. форму 1).
- **Свидетель:** план :1723 («Первые два описывают массив адресов с открытым размером и размером 5»), :1726; фиксстура коммита — `s([5]@)`; `address_array_type_refs.lm3:2` — `sys\descriptor([5]@)`, золотой `.expected` есть, датированной расписки нет.
- **P0-дерево** (`sc-p0-five_type.txt`, exit 0): `Square structure fields=1` → `atom "5"`, затем `Postfix atom "@"` — точный размер в Square, адрес в постфиксе; совпадает с деревом фиксстуры.
- **В графе** (`sc_five_type-run.log`): `sys\descriptor([5]@)` — сохранено как написано; прогон `ok`, `seen 1`.
- **Чем проверено:** моя проба `sc_five_type.lm3`; план-цитированный файл без расписки.

### Форма 4 — `[5]@: NAME`

- **Контроль: есть** — `D08_accept`, `D08_instance` (`[5]@: voidarray`; instance проверяет `length = 5`).
- **Свидетель:** план :1723–1724 («`[5]@` … с `: NAME`… размером 5»), :1725 («Объявление без инициализатора сохраняет тип места и не выделяет элементы» — для открытого размера; фиксированный создаёт готовый экземпляр по 29.12 шагу 2); коммит `93c219aba` (голова `[5]@: voidarray`); расписки: `candidate-seed-e1-coder-20261204/RESULTS.md` (D08_accept, D08_instance — **ok**), `candidate-s5i03-coder-20261204`, копия гейта `declaration-controls-coder-ptrfix01.md` (**ok**).
- **P0-дерево** (`sc-p0-five_decl.txt`, exit 0): `frame head="[5]@" body=structure fields=1` → `atom "fiveAddresses"`; как в фиксстуре.
- **В графе** (`sc_five_decl-run.log`): GRAPH-BEFORE `([5]@: fiveAddresses [0 0 0 0 0])` — объявление создаёт экземпляр из пяти элементов (нулевой адрес = нулевая ссылка), печатается как значение. Прогон: `ok`, `seen 42` (`length + 37`).
- **Чем проверено:** контроли D08 с расписками на трёх сборках; моя проба `sc_five_decl.lm3`.

### Форма 5 — `[](2)@(3)`, самостоятельный TYPE

- **Контроль: нет** в EXPECTED.tsv (самостоятельной роли нет; есть только объявления D06/D09, форма 6).
- **Свидетель:** план :1723–1725 («`[](2)@(3)` и `[][]@@@` дают один TypeRef»), :1726–1728 («Сравнение адресов для `[](2)@(3)` и `[][]@@@` даёт `1` в интерпретаторе, нативном и принудительном маршрутах»); фиксстура коммита — `n([](2)@(3))` против `r([][]@@@)`; `address_array_type_refs.lm3:3–4` — оба написания в `sys\descriptor` и сравнение `equal`. Счётчик как выражение отдельно прикрыт план-цитированными `array_axis_sizes.lm3` / `array_axis_expression.lm3` (для `[](N)T`) и `pointer_type_expression.lm3` (для `@(N)T`) — тоже без датированных расписок.
- **P0-дерево** (`sc-p0-count_type.txt`, exit 0): левая сторона `frame head="sys\descriptor"` с полями `Square fields=0`, `structure fields=1 → atom "2"`, `atom "@"`, `structure fields=1 → atom "3"` — счётчики осей и глубины — обычные группы-структуры; правая сторона (`[][]@@@`) — `Square`, `Square`, `Postfix atom "@@@"`. Формы совпадают с деревом фиксстуры `93c219aba` (`n`/`r`).
- **В графе** (`sc_count_type-run.log`): оба упоминания печатаются одной нормализованной формой `sys\descriptor([][]@@@)` — счётчик скомпонован в оси; прогон `ok`, `seen 1` (один TypeRef). Замечание: записанное золото `address_array_type_refs.expected` печатает `[][]@(3)` — печать другой генерации; правило миграции уже держит эту строку ([STEP2-SET-ROWS](../../sonnet/p2912/STEP2-SET-ROWS.md), строка 1: печать меняется на печать экземпляра).
- **Чем проверено:** моя проба `sc_count_type.lm3` (равенство с контролем `[][]@@@`); план-цитированные файлы без датированных расписок; трёхмаршрутное сравнение (:1727–1728) расписки на диске не имеет.

### Форма 6 — `[](2)@(3): NAME`

- **Контроль: есть** — `D09_accept`, `D09_same_type` (`[](2)@(3): arr` против `[][]@@@: other` через `typeof`); с базой `int`: `D06_accept`, `D06_same_type` (`[](2)@(3)int` против `[][]@@@int`).
- **Свидетель:** план :1723, :1726–1727; коммит `93c219aba` (голова `[](2)@(3): arr`); расписки: `candidate-seed-e1-coder-20261204/RESULTS.md` (D09_accept, D09_same_type, D06_accept, D06_same_type — **ok**), `candidate-s5i03-coder-20261204`, копия гейта `declaration-controls-coder-ptrfix01.md` (**ok**).
- **P0-дерево** (`sc-p0-count_decl.txt`, exit 0): `frame head="[](2)@(3)" → atom "arr"`, `frame head="[][]@@@" → atom "other"` — каждая голова одним текстом, как написано; как в фиксстуре.
- **В графе** (`sc_count_decl-run.log`): обе головы нормализованы к `([][]@@@: arr [])` и `([][]@@@: other [])` — в построенном графе счётчик скомпонован в оси (в отличие от P0, где головы хранятся как написано). Прогон: `ok`, `seen 1` (`typeof` равны).
- **Чем проверено:** контроли D09/D06 с расписками на трёх сборках; моя проба `sc_count_decl.lm3`.

### Контроль `[][]@@@` (седьмое написание)

- **Контроль: есть** в роли объявления — сторона `other` в `D09_same_type` и `D06_same_type`; в роли самостоятельного TYPE — `address_array_type_refs.lm3:4` и фиксстура `r([][]@@@)` / голова `[][]@@@: alias` коммита `93c219aba`.
- **Свидетель:** план :1724 («`[](2)@(3)` и `[][]@@@` дают один TypeRef»), :1726 («контроль `[][]@@@`»), :1727–1728 (равенство `1`).
- **Проба:** входит в формы 5 и 6 (правые стороны и `other`); отдельно отдельный файл не заводился.

## Сводная таблица покрытия

| форма | контроль (фикстура EXPECTED.tsv) | расписка контролей | свидетель `93c219aba` | P0-проба (сегодня) | Graph-проба (сегодня) |
| --- | --- | --- | --- | --- | --- |
| 1. `[]@` TYPE | нет | — | фиксстура `u([]@)`; `address_array_type_refs.lm3:1`; план :1723, :1726 | sc_open_type — exit 0 | sc_open_type — ok, seen 1 |
| 2. `[]@: N` | C13_accept/instance (+C03) | seed-e1, s5i03, ptrfix01 — ok | голова `[]@: voidarray` | sc_open_decl — exit 0 | ok, seen 42 |
| 3. `[5]@` TYPE | нет | — | фиксстура `s([5]@)`; `address_array_type_refs.lm3:2` | sc_five_type — exit 0 | ok, seen 1 |
| 4. `[5]@: N` | D08_accept/instance | seed-e1, s5i03, ptrfix01 — ok | голова `[5]@: voidarray` | sc_five_decl — exit 0 | ok, seen 42 |
| 5. `[](2)@(3)` TYPE | нет | — | фиксстура `n([](2)@(3))`; `address_array_type_refs.lm3:3` | sc_count_type — exit 0 | ok, seen 1 |
| 6. `[](2)@(3): N` | D09_accept/same_type (+D06) | seed-e1, s5i03, ptrfix01 — ok | голова `[](2)@(3): arr` | sc_count_decl — exit 0 | ok, seen 1 |
| контроль `[][]@@@` | D09_same_type/D06_same_type (сторона `other`) | те же | фиксстура `r([][]@@@)`, `[][]@@@: alias` | в формах 5–6 | в формах 5–6 |

Соседние написания §29.9 (вне шести, для полноты):

| написание | контроль | расписка | примечание |
| --- | --- | --- | --- |
| `[5]int` / `[2][5]int` (объявление) | C08_accept/instance, C07, C09, Z01–Z04 (нулевой размер), A2/A3 | есть (те же кандидаты) | план :1702 |
| `[](N)T`, `[](sizes)T` | D01, D03, D05, E2, A6 | есть | план :1713; `array_axis_sizes.lm3` — без даты прогона |
| `@(N)T` | D02, D04, E1, D07 | есть | план :1714; `pointer_type_expression.lm3` — без даты прогона |
| `int[5]` чтение / `a[n] := v` запись | V8c/V8d/V8e/V8f/V8g/V8h; S4_addr_element | есть, но **V8c/V8d/V8e — DIFFERS** на seed-e1 (run 1, seen 0; строка элемента double) | план :1702, :1708 |
| `struct\[i]field` | R9_indexed_occurrence (`Owner\[i]x`, size_t) | есть, ok | план :1703 |
| `@type` TYPE/VALUE | T02, S4_addr_* , L10, S4C_read_* | есть | план :1703–1704 |
| `type[n]: args` (индексированный вызов) | **нет** строки в EXPECTED.tsv | — | план :1707–1708, :1736 («Проверить индексированный вызов с наблюдаемыми эффектами, ошибочный индекс…») — открытый пробел |
| `[]@` в старом L2-пути, `sizeof` | — | — | план :1729–1730: «остаётся отдельной задачей» |

## О средстве контролей и расписках

- `dev/pointer_forms/coder/p2911/bracket_controls.py` (coder, 4 декабря) — не набор фикстур шести форм, а читающий инструмент: для каждой сборки `build2/opus-lw/stage-*` с Graph не старше `--since` он прогоняет заданные программы из `dev/pointer_forms/sonnet/controls/programs` через `check_scope.observe` (слот `lmx-dev sandbox-build`) и печатает строку «label — время инструмента — фаза каждой программы». Фикстуры живут в `programs/` + `EXPECTED.tsv` (ожидания записаны до прогонов; исполнитель — `run_controls.py`, расписки — `candidate-МЕТКА/RESULTS.md` + `logs/*.log`).
- Расписки `bracket_controls.py`: `build2/controls-runs/coder-20261204-bracket2/` — 61 сборка × 6 программ-часовых (`C15_accept`, `R1_root_two`, `S4C_read_int_stays`, `S4_addr_array`, `S4_zero_typed`, `S5_merge_literal_pointer_int`), в каждой папке по логу; первый каталог `coder-20261204-bracket/` пуст. Ни одна из шести форм §29.9 среди часовых не идёт — они держат соседнее поведение указателей/объявлений; напечатанная таблица фаз на диске не сохранена (только логи). Пример скобки: у `S5_merge_literal_pointer_int` на `s5i03` лог кончается `42 checks, 0 roots`, на новейшей `s5-held-nested-call-20261204-044131` — `1 failed of 42` / `graph: run answered 5`.
- Полные прогоны декларационных контролей: `build2/controls-runs/coder-20261204-ptrfix01/` и копии в `steps/witnesses/pointer-regression-gate-20261204/declaration-controls-*.md` (три сборки: coder-ptrfix01, s5i03, seed-e1).

## Свидетели приёмки `93c219aba`

Отдельного каталога в `steps/witnesses/` под `93c219aba` нет. Запись приёмки состоит из:

1. План :1726–1735 — цитата в задании: «P0 принят в `93c219aba`: все шесть форм, контроль `[][]@@@` и 477 проверок парсера прошли. Graph принимает все шесть формы. Сравнение адресов для `[](2)@(3)` и `[][]@@@` даёт `1` в интерпретаторе, нативном и принудительном маршрутах.» (:1726–1728); «Graph форма `@(N)int` использует тот же разбор и вычисление Expression… `@(getDepth())int` при результате `2` и `@@int` получают одну TypeRef» (:1732–1734).
2. Коммит `93c219aba` (27 ноября 2026): правка `selfbuild/src/l2src/p0_parser.lm2`, фиксстура `prefix_type_reference_arrays.lmx/.tree`, +7 строк в `expectations.json` (5 файлов, 75 вставок, 16 удалений).
3. Повтор расписки фиксстуры каждым зелёным прогоном parser-suite; последняя записанная зелёная — 715/0 на `coder-p0a402` (`steps/current.md:289`; в HEAD набор 532 случая, фиксстура в составе).
4. План-цитированные проверки Graph: `selfbuild/tests/graph/address_array_type_refs.{lm3,expected}`, `pointer_type_expression.{lm3,expected}` (копия в `dev/test_migration/helper/batches/20/`, карта `cards.tsv:587`, свойство `graph-full`). **Дат прогона в записях нет** — это открытый остаток (отмечен в GRAMMAR-STAGE-STATUS).
5. Таблица приёмки шага: `design/pointer-forms/DESIGN-POINTER-FORMS.md:45` — «P0 accepted in 93c219aba: six forms, `[][]@@@`, 477 parser checks».

## Что не подтверждается сегодня

- **Датированной расписки прогона** `address_array_type_refs.lm3` и `pointer_type_expression.lm3` нет (только `.expected` и ссылка плана); трёхмаршрутное равенство `[](2)@(3)`/`[][]@@@` (:1727–1728) расписки на диске не имеет — подтверждено моей пробой только на интерпретаторе (`run`) одной сборки.
- **Самостоятельная роль TYPE** всех трёх написаний не входит в EXPECTED.tsv — прикрыта только план-цитированным файлом и сегодняшними пробами.
- **`type[n]: args`** (индексированный вызов, :1707, :1736) — ни фикстуры, ни расписки.
- **parse → print → parse** (:1717): `toLmx` не реализован, цикла нет (GRAMMAR-STAGE-STATUS, строка «Обязательная проверка после общего парсера»).
- Старый L2-путь и `sizeof` для этих форм — отдельная задача по плану :1729–1730, не приёмка.
- Печать счётных голов менялась после записи золотого `address_array_type_refs.expected` (`[][]@(3)` против сегодняшнего `[][]@@@`) — правило миграции печатей держит строку (STEP2-SET-ROWS, строка 1).
