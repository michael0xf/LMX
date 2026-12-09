# Этап 3, фазы P2 и C: опись тел девяти файлов

**Статус.** Черновик Haiku, 9 декабря 2026. Шаг 1 по поручению ведущего (Opus) после принятия [записки](P2-C-NOTE.md):
опись тел и границы групп до кода. Решения ведущего на вопросы описи учтены в разделе 6, состояние фазы C и эталон
прежней линии — в разделе 7. Таблицы созданы скриптом из текущего checkout, где девять файлов совпадают с `31cf94bcc`.

## 1. Что описано

- Девять файлов — эффективные источники по журналу [module-ledger](../../lmx-dev/kernel-draft/module-ledger.json)
  (поле `source`): три L1-файла — из оверлея `dev/leaf_writer/opus/l1/tree1c/src/l2src/`, шесть других — базовые
  файлы `selfbuild/src/l2src/`.
- Тел `fn:`/`sub:`: 193 (190 `fn:` и 3 `sub:`). Файлы `convert` и `primitive` — таблицы без
  тел; их переход уже сделан в P1 (`kernel/types.lm2`, `kernel/conversion_table.lm2`), здесь они не переносятся.
- `lmx_implements.lm2` не входит в девять файлов. Его записи ABI идут в фазу C (решение ведущего); опись его тел —
  при переходе к фазе C.
- Смысл тела — по имени, по строке `Original: l1src/l1trans.lm1:N` (место в старом источнике L1) и по телу. Тела
  прочитаны полностью только в двух случаях: `l1_scan_l1` и `l1_discard_temp`; по началу (10–30 строк) —
  `l1_emit_item`, `l1_emit_fn`, `l1_emit_l1_body`. Остальные отнесены к группам по имени, комментарию и вызовам;
  построчное чтение — при переписывании модуля.
- Счётчики: `c.` — все обращения `c.` в теле. Из них `c.LmP0*`, `c.LM_P0*` и `c.lm_p0_*` — P0-типы и P0-парсер;
  `c.l1_*` — соседние функции через дверь; остальные — библиотека, платформа и компилятор. P0 — все вхождения `P0`
  и `p0` в теле. `dirty` — все вхождения слова `dirty`.

## 2. Итоги по файлам

| файл | fn | sub | строк файла | c. | из них P0 (`c.LmP0*`, `c.LM_P0*`, `c.lm_p0_*`) | из них соседние (`c.l1_*`) | прочие `c.` | P0 (все вхождения) | `dirty` |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `l1_backend_text` | 77 | 1 | 1792 | 310 | 222 | 1 | 87 | 222 | 0 |
| `l1_backend_state_helpers` | 50 | 2 | 1810 | 769 | 238 | 472 | 59 | 248 | 0 |
| `l1_backend_emit` | 53 | 0 | 3908 | 2775 | 1190 | 1069 | 516 | 1190 | 0 |
| `l1_backend_platform_posix` | 3 | 0 | 18 | 2 | 0 | 0 | 2 | 0 | 0 |
| `l1_backend_platform_win` | 3 | 0 | 22 | 2 | 0 | 0 | 2 | 0 | 0 |
| `convert` | — | — | 126 | — | — | — | — | — | — |
| `primitive` | — | — | 52 | — | — | — | — | — | — |
| `l2_libc` | 2 | 0 | 11 | 6 | 0 | 0 | 6 | 0 | 0 |
| `l2_machine_types` | 2 | 0 | 22 | 4 | 1 | 0 | 3 | 1 | 0 |
| **Итого** | **190** | **3** | **7761** | **3868** | **1651** | **1542** | **675** | **1661** | **0** |

В трёх больших файлах обращений `c.` всего 3854: к P0 (типы и парсер) — 1650, вызовы соседних
функций через дверь — 1542, библиотека, платформа и компилятор — 662. К P0 (типам или парсеру)
обращаются 150 из 193 тел.

## 3. Группы и их судьба

Тела разнесены по 22 группам; каждая группа уходит в один новый модуль или в одну фазу. Все
193 тел входят в группы ровно один раз (проверка скриптом, см. раздел 9).

| код | группа | тел | строк | c. | P0 | модуль в новом переводе | судьба | правила |
|---|---|---:|---:|---:|---:|---|---|---|
| TXT-TEST | проверки текста, ключевых слов и имён | 17 | 268 | 31 | 20 | l1_text | переписать чистыми методами текста; `c.` не нужен | M5, M8 |
| TXT-WRITE | писатель текста | 7 | 98 | 17 | 5 | l1_text | переписать; вывод сразу в буфер писателя, без грязных меток (M9) | M9 |
| ERR | диагностика | 1 | 11 | 3 | 1 | l1_text | переписать; текст ошибки с путём узла графа | M2 |
| PATH | пути и имена файлов | 11 | 247 | 42 | 19 | l1_text | переписать; без `c.`, на методах строк | M5 |
| STR | строки C99 и блочный текст | 7 | 196 | 12 | 4 | l1_text | переписать печать строк; блок — по норме 1.4.3 грамматики (ограждения из N знаков `=`, 3 ≤ N ≤ 80), а не по старому правилу N с двумя знаками ограждения | M5, норма 1.4.3 |
| GRAPH | доступ к узлам графа вместо P0 | 11 | 109 | 49 | 44 | l1_graph (новый) | новый модуль: чтение графа через методы узла, структуры и поля; замена `c.LmP0*` | M2, M5 |
| REG-FN | реестр `fn:`/`sub:` и `throw`/`catch` | 19 | 471 | 175 | 53 | l1_state | M1: реестр `fn:`/`sub:` не переносится; анализ `throw` и `catch` переписывается по методам графа | M1, M2 |
| TYPE | имена типов | 3 | 103 | 58 | 18 | l1_state | переписать; типы — записи LMX (P1), без числовых кодов (M8) | M8 |
| VALID | проверки узлов перед печатью | 7 | 256 | 123 | 57 | l1_state | переписать; проверки закрывающих трейлеров (`end`, `return`) становятся проверками обычных узлов по правилу от 6 декабря; `fn`-закрытие уходит с M1 | M1, правило трейлеров |
| IMP-STATE | стек импорта и поиск импорта | 5 | 148 | 57 | 20 | l1_state | переписать на записях; разрешение голых имён — P2 (импорт остаётся в P2 по решению Опуса) | M5 |
| HDR-REG | реестр заголовков: типы, зависимости, циклы | 23 | 687 | 339 | 131 | l1_state | переписать на записях; порядок печати заголовков по готовности зависимостей; заголовки остаются в P2; `l1_hdr_register_path` (7 вызовов парсера P0) — вопрос 4 | M2, M8, M10 |
| HDR-EMIT | печать заголовков (`struct:`, `enum:`, `fnptr:`, `type:`) | 8 | 501 | 314 | 149 | l1_emit_decl | переписать печать из узлов L1 по L1_spec §17; заголовки остаются в P2 | M10 |
| IMP-EMIT | печать `include` и `import` | 5 | 280 | 251 | 107 | l1_emit_decl | переписать печать; разбор импортируемого файла (`l1_emit_imported`, 18 вызовов парсера P0) — вопрос 4 | M2, M5 |
| EXPR | выражения, вызовы и присваивания по индексу | 13 | 957 | 441 | 201 | l1_emit_expr | переписать на узлах графа; порядок actual — по правилу P5; разбор квадратных скобок через `c.lm_p0_*` (5 вызовов в `l1_emit_assign_index`) уходит в фазу G (строгий подпарсер) | M2, M5 |
| DECL | объявления, массивы, макросы, верхний уровень | 22 | 1433 | 826 | 370 | l1_emit_decl | переписать печать объявлений; C-декларации печатаются из записей; верхний диспетчер `l1_emit_item` — здесь | M2, M5, M10 |
| STMT | операторы, блоки, `switch`, `goto`, тела функций | 7 | 629 | 557 | 268 | l1_emit_stmt | переписать печать операторов; печать тела метода (`l1_emit_fn`) — вопрос 3 к Опусу | M1, M2, M5 |
| THROW-EMIT | печать `throw`, `catch`, `finally` | 7 | 244 | 173 | 76 | l1_emit_stmt | переписать по реестру групп REG-FN; `fn:`-часть не переносится (M1) | M1, M2 |
| SCAN | обход графа: есть ли кадр `L1` | 1 | 19 | 6 | 6 | l1_state | переписать обход на графе (P0-дерево здесь не нужно) | M2 |
| PLAT | платформа: пути, рабочий каталог, замена файла, `os:` | 8 | 86 | 35 | 11 | l1_platform | одна часть с ветвями `os:` (как kernel/platform.lm2); `c.` — только здесь (M5) | M5 |
| DRV | драйвер, CLI, временные файлы | 7 | 383 | 349 | 100 | P6 (драйвер и CLI) | в P6 по решению Опуса; разбор через `c.lm_p0_parse_*` заменяется `sys\fromLmx` (DESIGN §1) | M2 |
| CDOOR | двери C: библиотечные доступы и `ptrdiff_t` | 3 | 12 | 8 | 1 | фаза C | записи C-интерфейса и приёмники `sys\c…` (фаза C) | M5 |
| P5 | разность указателей | 1 | 8 | 2 | 0 | фаза P5 | не переносится в C: отложено до P5 (решение Опуса) | M3, M8 |
| **Итого** | | **193** | **7146** | **3868** | **1661** | | | |

## 4. Наблюдения, которые меняют перенос

1. **P0 заменяется графом (M2).** 150 из 193 тел обращаются к P0-типам или P0-парсеру; в трёх
   больших файлах это 1650 обращений. Узлы читаются через чистый граф `sys\fromLmx` (единый парсер):
   модуль `l1_graph` (группа GRAPH, 11 тел) стоит перед `l1_text` (раздел 6, пункт 1).
2. **Разбор файлов внутри тел.** Вызовы парсера P0 (`c.lm_p0_*`) — 61 в 5 телах:
   `l1_emit_imported` (18), `l1_translate_unit` (16), `l1_translate_header` (15), `l1_hdr_register_path` (7), `l1_emit_assign_index` (5). Импорт (`l1_emit_imported`, `l1_hdr_register_path`) — в P2, квадратный разбор (`l1_emit_assign_index`)
   — в фазе G; драйверы (P6) заменяют разбор на `sys\fromLmx` (раздел 6, пункты 4 и 5).
3. **`fn:`/`sub:` не переносятся (M1).** Реестр функций и анализ `throw` (группа REG-FN, 19 тел) и печать
   `fn:` (`l1_emit_fn`) построены на `fn:`/`sub:`. В новой семантике тело — это метод с DATA и CODE. Реестр
   переписывается по методам графа; сам `fn:`/`sub:` не переносится.
4. **Закрывающие трейлеры.** `l1_validate_end_trailer` и `l1_validate_fn_close` проверяют закрытие `fn:` и `end:`.
   По правилу от 6 декабря `end` и `return` — обычные узлы, а закрытие блока делается отступом. Поэтому эти проверки
   переписываются как проверки обычных узлов или уходят вместе с `fn:`.
5. **Блочный текст.** Старое правило N с двумя знаками ограждения (`l1_python_triple_quote` и `l1_emit_triple_body`,
   группа STR) не служит образцом. Норма 1.4.3 грамматики задаёт блок между двумя строками из N знаков `=` при
   3 ≤ N ≤ 80; ограждения стоят у нулевой колонки. Печать блока идёт по 1.4.3.
6. **Заголовки (группы HDR-REG и HDR-EMIT, 31 тел).** Остаются в P2. Печатаются из узлов L1 (`struct:`, `enum:`,
   `fnptr:`, `type:`; L1_spec §17). Двери C печатают только из записей (CORE §0.5).
7. **Вызовы через дверь внутри модуля (M5).** Вызовов `c.l1_*` — 1542; это обычные вызовы соседних
   функций. В новых модулях они станут обычными вызовами; `c.` останется в платформе и в дверях фазы C.
8. **Грязных меток (M9) в девяти файлах нет.** Слово `dirty` не встречается ни в одном теле; M9 относится к фронтенду
   (`l2_frontend_*`). Писатель и так пишет вывод сразу в буфер.

## 5. Тела вне фаз P2 и C

- **Драйвер и CLI (группа DRV, 7 тел) — в P6.** По решению ведущего: `l1_translate*`, `l1_cli_main`,
  `l1_commit_temp`, `l1_unit_id_from_source`, `l1_discard_temp`. Драйвер разбирает файлы через P0-парсер
  (`l1_translate_unit`, `l1_translate_header`); в новом пути это `sys\fromLmx`.
- **Фаза C:** `l1_stdout`, `l1_stderr` (двери библиотеки) и `lm_compiler_ptrdiff_type` (запись `ptrdiff_t`).
- **Фаза P5:** `lm_compiler_pointer_difference`. Его проверки прежнего компилятора в C не переносятся.

## 6. Решения ведущего на вопросы описи (9 декабря)

1. **`l1_graph`.** Да. Модуль читает чистый граф текста L1 через `sys\fromLmx` (один парсер) вместо всего P0-доступа;
   стоит перед `l1_text`.
2. **Печать заголовков.** Заголовки печатаются из узлов L1 в P2; декларации двери C — только из записей.
3. **`l1_emit_fn`.** P2: модуль печатает функцию L1 как C (L1_spec §11–12). P5 строит L1, P2 его печатает.
4. **Импорт.** P2 владеет импортом: чтение импортируемого `.h.lm1` (его граф через `sys\fromLmx`) и регистрация его
   деклараций — это смысл самого L1. Место файла и чтение — через `l1_platform`; обвязка вокруг них — P6.
5. **Квадратный разбор.** Индекс и срез в L1 читает квадратный анализ фазы G (`grammar_square`), тот же, что для L2;
   второго квадратного разборщика нет.
6. **`l1_discard_temp`.** P6, подтверждено.
7. **Блок по норме 1.4.3.** Писатель выбирает N так, чтобы каждая серия `=` в значении была короче N (3 ≤ N ≤ 80), то
   же правило, что для серий кавычек.
8. **Приёмники `sys\c…`.** Идут вместе с `l1_text` в P2: они печатают через писатель.
9. **`FILE`.** Факт, а не объявление: `<stdio.h>` его определяет, известен только по указателю. Приёмники печатают
   `#include <stdio.h>` и никогда не печатают структуру. Потоки `stdout` и `stderr` — записи типа указателя на `FILE`,
   значение берётся из C.
10. **Пробу в приёмку.** Зарегистрирована (`acceptance.lm2` и `CASES` в `check_kernel_draft.py`), чтобы каждая полная
    приёмка её выполняла по случаю.

## 7. Порядок, состояние фазы C и эталон прежней линии

**Порядок.** По записке: фаза C первой (записи и пробу), затем P2 в порядке `l1_graph`, `l1_text` (с приёмниками
`sys\c…`), `l1_state`, `l1_emit_expr`, `l1_emit_decl`, `l1_emit_stmt`, `l1_platform`.

**Состояние фазы C на 9 декабря.**
- **Проба `c_call_one_actual`** — [`lmx-dev/kernel-draft/tests/c_call_one_actual.lm2`](../../lmx-dev/kernel-draft/tests/c_call_one_actual.lm2).
  Одна фактическая `c.labs(-7)`, результат в объявленной ссылке `long`, возврат 7 при совпадении. Windows (`llp64/win`,
  MinGW): код 7; контроль с `c.labs(-8)` даёт 80. WSL (`lp64/linux`, флаги приёмки с ASan и UBSan): код 7 и для
  одиночного файла, и для формы приёмки (входы `kernel` и `tests`, точка входа `CDoorProbe\run`). Зарегистрирована в
  `tests/acceptance.lm2` (ветка диспетчера) и в `CASES` и `EXPECTED_EXIT` файла `check_kernel_draft.py` (код 7 для linux
  и win). Проверка `DraftChecks\run` на Windows с `kernel` и `tests`: код 0.
- **Записи потоков** — [`lmx-dev/kernel-draft/kernel/cdoor_records.lm2`](../../lmx-dev/kernel-draft/kernel/cdoor_records.lm2).
  Группы `stdout` и `stderr`: `return: @c.FILE` и метод `value`, который возвращает `c.stdout` (`c.stderr`). Проба
  записей на Windows: код 7. Форма выбрана по трём отказам транслятора: объявление без значения (`@c.FILE: stdout`)
  отвергается как чтение неинициализированного места; значение двери в DATA группы не принимается (`unknown name
  'c.stdout'`); голое `@FILE` — неизвестное имя для транслятора.
  Когда приёмники (P2) определят `FILE` как непрозрачную запись интерфейса C, форма станет `@FILE` без `c.` в
  сигнатуре; `c.` останется только в методе `value`, как требует автор (раздел 6, пункт 9).
- **Записи для `ptrdiff_t`, C-написаний примитивов и `FILE`** уже есть в P1 (`kernel/types.lm2`,
  `kernel/conversion_table.lm2`); копия здесь не нужна.
- **Не сделано:** приёмники `sys\c…` печатают текст, поэтому идут вместе с `l1_text` в P2 (шаг 3). В записке их порядок
  был записан неверно (приёмники раньше писателя).
- **Пробелы транслятора (не реализованы в `semantic.py`):** `sys\c\layout` и `sys\c\tls` из спецификации
  (L2_L3_CODING_INSTRUCTION). Реализация — в новом переводчике, фазы P5 и C. Известные приёмники: `sys\c\zero`,
  `sys\c\callback`, `sys\changeParent`.

**Эталон прежней линии (`l1trans` на WSL, 9 декабря).** Выходы лежат в `build2/p2-ref` (не отслеживаются).
- Сборка `l1trans` из `lm1/build/l1trans.lm1.c` без предупреждений. Шесть входов из списка ведущего
  (`dev/l1src_sandbox`, `dev/l2src_sandbox/l1src`): все переведены с кодом 0 и пустым stderr; четыре выхода `.c`
  проходят `gcc -fsyntax-only`.
- Побайтно совпадают с отслеживаемыми выходами старой сборки в `lm1/build`: `parser.c` (вход
  `dev/l1src_sandbox/parser.lm1`, корень `dev/l2src_sandbox`), `printTree.c` (вход `dev/l1src_sandbox/printTree.lm1`,
  корень `.`), `own.c` (вход `l1src/own.lm1` из корня, корень `.`), `p0.lm1.h` (вход `l1src/p0.h.lm1` относительно
  `dev/l2src_sandbox`).
- Находки:
  1. `own.lm1` и `parser_text.lm1` в `dev/l2src_sandbox/l1src` отличаются от корневых `l1src/`; старая сборка переводила
     корневые.
  2. Вариант `own.lm1` из `dev` зависит от текущего каталога: `predef: "l1src/libc_abi.lm1"` лежит только в корневом
     `l1src/`; из другого каталога перевод отвергается («cannot read import»).
  3. Корневого `l1src/own.h.lm1` нет. Старый `l1trans` сообщает о нём как «parse error»: особенность старого
     инструмента, отсутствующий файл назван ошибкой разбора. Новый P2 называет отсутствующий файл прямо и не копирует
     эту ошибку.
  4. Корневой `l1src/p0.h.lm1` при корне `.` старый `l1trans` отвергает с «source outside the unit root», хотя файл
     обычный: особенность старого инструмента. Новый P2 не копирует этот отказ.
- Эталон P2 — корневой `l1src/` (то, что старая сборка реально переводила) с ожидаемым выводом из `lm1/build`.
  Наборы `dev/…` — черновики, эталоном не считаются (решение ведущего).

## 7a. Первый модуль фазы P2: `l1_graph`

Модуль [`kernel/l1_graph.lm2`](../../lmx-dev/kernel-draft/kernel/l1_graph.lm2) (группа `L1Graph`) читает клеточный граф,
который строит `sys\fromLmx`; один разборщик. Проверка [`tests/l1_graph.lm2`](../../lmx-dev/kernel-draft/tests/l1_graph.lm2)
(`L1GraphCheck\run`) на Windows (`llp64/win`) возвращает 0; контроль с неверным числом полей даёт свой код (18). Зарегистрирована в
`CASES` файла `check_kernel_draft.py` и в диспетчере `acceptance.lm2`. `DraftChecks` с `kernel` и `tests` — код 0.

Соответствие функций группы GRAPH:

| старая функция | новая в `L1Graph` | примечание |
| --- | --- | --- |
| `l1_node_ignored` | `disabled\named` | пустая ячейка или имя с `#` дают 1; флаги `Mix` в граф не входят |
| `l1_first_active_field` | `first_active\index` | индекс первой не отключённой ячейки; число ячеек, если нет |
| `l1_last_active_field` | `last_active\plus_one` | индекс последней активной плюс 1; 0, если нет |
| `l1_active_field` | `first_active\index` с позиции | граница `stop` выражается сравнением с числом ячеек |
| `l1_pointer_depth` | `pointer_depth\leading` (голова-текст) и `type_pointer_depth\steps` (тип) | в новом синтаксисе голова — `@int` |
| `l1_node_is_block_string`, `l1_atom_is_raw_string` | не переносятся | граф хранит значение строки, не её написание |
| `l1_nodes_adjacent` | не переносится | граф не хранит положения в исходнике |
| `l1_pointer_pointee_is_const_frame` | отложена | нужна форма `const:` (структура), см. CONST в памяти проекта |
| `l1_error_if_extra_fields`, `l1_frame_is_repeatable` | в `l1_state` | нужны ошибка и проверка имени типа |
| — | `read\source` | обёртка `sys\fromLmx`, второго разборщика нет |
| — | `cell_name\lookup`, `slots\count`, `slot_at\address`, `declaration_type\record`, `type_base\steps` | аксессоры графа |

Наблюдения, которые передаются ведущему:
- `sys\fromLmx` отвергает `#skip 3`, `#skip` и `#skip [1]`. По решению автора (8 декабря) отключают только `#name:`,
  `#name(...)` и `#(...)` (грамматика 2.7); `#` с пробелом или конец строки — комментарий. Отказ верен. Голый `#` и
  комментарий `# note` в графе не появляются. Формы `#skip:` с телом и `#(...)` граф сохраняет как кадр с именем
  `#skip` (или `#`); проверка `L1GraphCheck` ловит признак отключения на `#skip:` (код 0). В исходниках L1 отключённых
  структур нет.
- Голова указателя в новой записи — `@int` (`@int: p 0`), а не отдельные `@`-атомы старой записи (`@: p int`). Глубина
  считается по ведущим `@`, тип — остаток. Тип объявления — запись `{тип значение}`; его глубина — по цепочке `pointer`.
- Написание типа (`int`, `@int`) не хранится. Его строит писатель по описанию типа, как `type_text` в `graph_dump.lm2`.
  Поэтому `l1_graph` даёт тип, а `l1_text` пишет написание.

## 7b. Модуль `l1_text` (писатель), первый срез

Модуль [`kernel/l1_text.lm2`](../../lmx-dev/kernel-draft/kernel/l1_text.lm2) (группа `L1Text`):
- `words`: сравнение текста с данными и счётчиком, зарезервированные имена (`C`, `L1`, `L2`, `L3`) и 27 ключевых слов
  без `fn` и `sub` (их убрал M1);
- `sink`: буфер одной работы. Входные данные работы идут в DATA самой группы `sink`; буфер начинается пустым (`begin`),
  растёт (`grow`) и пишется байтами (`bytes`), одним байтом (`char_add`) или текстом (`text`);
- `ident`: запись имени. Имя в обратных кавычках пишется без них; зарезервированное имя — отказ (код 1);
- `c99`: тело строки C99. Кавычка, вопросительный знак и обратный слэш экранируются; перевод строки и возврат каретки —
  двухсимвольными escape-последовательностями; прочие байты вне 32..126 — обратным слэшем и тремя восьмеричными цифрами,
  как в старом коде;
- `include_line`: приёмник `sys\c\include` — строка `#include <имя>`. Сам приёмник вызывается методом `include_job`.

Проверка [`tests/l1_text.lm2`](../../lmx-dev/kernel-draft/tests/l1_text.lm2) (`L1TextCheck\run`): на Windows код 0;
контроль с неверным ключевым словом даёт 10; `DraftChecks` с `kernel` и `tests` — код 0. Зарегистрирована в `CASES` и
в `acceptance.lm2`.

Наблюдения:
- Входные данные работы должны идти в DATA самой группы `sink`. В первом варианте вход шёл во вложенную группу; кадр
  буфера оказывался неактивным, `begin` писал в другой кадр, и `copy` падал.
- `sys\c\include("stdio.h" 7U)` переводчик отвергает: «path does not select a runtime value». Он знает только
  `sys\c\zero`, `sys\c\callback` и `sys\changeParent`. Поэтому приёмник пока вызывается методом `include_job`;
  буквальная запись ждёт поддержки в переводчике.
- Ключевое слово `end` оставлено как в старом списке. Остаётся ли оно словом L1 при правиле трейлеров от 6 декабря,
  решает ведущий.

## 7c. Написание типа, пути и приёмник в `l1_text`

- `sink`: входные данные работы передаются именованными аргументами (`data := …`, `count := …`, `type := …`,
  `arena := …`). Они попадают в DATA группы `sink`, и буфер работы остаётся активным. Позиционные аргументы здесь не
  годятся: первое поле DATA — арена.
- `type_spelling`: написание TYPE объявления. Каждый шаг указателя пишется `@`, основа — системное имя типа
  (`Types\arena_type_to_ref_lmx\system_name`). Шаги идут циклом, без рекурсии. TYPE семейства массивов пока отвергается
  (код 1): массивы — отдельный шаг.
- `paths`: голое имя (`is_bare`); расширения `.lm1` и `.h.lm1` без учёта регистра (`is_lm1`, `is_h_lm1`); сравнение
  текстов, где обратный слэш равен слэшу (`ieq_prefix`); нормализация под корнем единицы (`norm`: `.`, `..`,
  разделители). Причина отказа возвращается текстом; 0 означает, что путь принят.
- Проверка `L1TextCheck\run` на Windows: код 0. Контроли: неверное ключевое слово — 10; неверное расширение `x.lm2` — 51.
  Написание `int` и `@int` читается через `l1_graph` с объявлений `int: x 5` и `@int: p 0`.
- Ошибка в самой проверке (длина строки 9 вместо 10) исправлена: нормализатор честно вернул `a` для `a/./b/../`.
- Приёмники `sys\c\…` до перевода новым переводчиком (P5) вызываются методами (`include_job`). По решению ведущего
  при переводе черновика новым переводчиком вызов переименуется в `sys\c\include`; то же для всех приёмников
  `sys\c\…`.

## 7d. Состояние писателя: первый срез `l1_state` (TYPE и SCAN)

Модуль [`kernel/l1_state.lm2`](../../lmx-dev/kernel-draft/kernel/l1_state.lm2) (группа `L1State`), проверка
[`tests/l1_state.lm2`](../../lmx-dev/kernel-draft/tests/l1_state.lm2) (`L1StateCheck\run`):
- `types\system\name`: имя — системный тип, если его пишет закрытая таблица ядра (`Types\arena_spelled_description`
  в канонической арене, как читают её остальные методы `Types`). Список имён старого компилятора (`LmP0NodeKind`,
  `u8`, `FILE` и подобные) не переносится: имена C входят в L1 только через двери `c.*` и приёмники `sys\c\…`
  (решение 9 ведущего). Имена заголовков добавятся в HDR-REG.
- `types\word\of`: слово атома. Ячейка, значение которой — `name`, несёт слово в своём имени (`cell_name`), как его
  печатает печатающий код; ячейка с `characters` держит слово в хранилище. Числа и прочие листья слова не дают.
- `types\head_unknown\test`: заглавная голова вне `c.`-двери, не являющаяся типом, — неизвестный тип (как в старом коде).
- `types\frame_is_type\test`: кадр является типом, если первое поле — тип, указатель (ведущие `@` у головы) или `const`.
- `scan\frame`: поиск кадра с головой `L1` обходом графа на явном стеке, растущем при заполнении (образец дампера).
  Именованная ячейка со структурой — кадр: в её тело не спускаются (как старый обход, где кадр не разворачивался).

Проверки на Windows (llp64/win): `L1StateCheck\run` — код 0; контроль с неверным ожиданием для `int` — 24; `DraftChecks` —
0; диспетчер `DraftAcceptance` с `LMX_KERNEL_TEST_CASE=l1_state` — 0.

Найдено при проверке:
- Таблица типов лежит в канонической арене; поиск в переданной арене давал 0 для `int`.
- Слово `int` в теле кадра — запись типа `name`, а не `characters`; её текст — имя ячейки. Чтение `storage` у `name`
  роняло программу (сегфолт, код 139).

Открыто (вопросы ведущему):
1. В `docs/spec/L1_spec_en.md` нет маркера кадра `L1` и нет `fn:`/`sub:`. Обход `scan\frame` сохранён по старому
   смыслу. Нужно решить, остаётся ли кадр `L1` в L1 текста переводчика.
2. Слова `L1`, `L2`, `L3` в списке ключевых слов и в зарезервированных именах взяты из старого списка. В новом L1 без
   кадров уровня они могут быть обычными именами. Решение ведущего.
3. Состояние импорта и реестра заголовков. Закрыто в срезе 7e: стек и список импорта — записи арены, таблиц в памяти нет. Обход кадра держит явный стек индексов, как дампер графа; это стек обхода, а не состояние.

## 7e. Импорт: стек и список (`imports`)

Состояние задания — одна запись арены с двумя ячейками: головы списков (стек чтения, список прочитанных). Узел — запись с двумя ячейками: имя (интернированный путь, так что равные пути — одна запись) и следующий узел.

- `imports\job\create`: состояние задания;
- `imports\push\entry`, `imports\found\entry`, `imports\pop\entry`, `imports\reset\entry`;
- `imports\resolve\bare`: голое имя относительно каталога исходного файла, как в старом коде (без каталога — имя файла; с диском — диск и имя; обратный слэш сохраняется).

Проверка `L1StateCheck`: коды 60–68; контроль с обратным ожиданием после `pop` — 63; `DraftChecks` — 0. Интерпретация старого `l1_imp_find` (индекс или -1) заменена логическим результатом: оба вызова в P2 проверяют только наличие.

## 7f. Реестр заголовков (HDR-REG): первый срез

Модуль [`kernel/l1_headers.lm2`](../../lmx-dev/kernel-draft/kernel/l1_headers.lm2) (группа `L1Headers`). В таблице выше
строки HDR-REG указывают на `l1_state`; реализация лежит в `l1_headers`, так как это отдельная часть состояния задания.

Что перенесено (тела старого кода, группа HDR-REG):
- `types\has`, `types\kind_of`, `types\add`, `types\reset`: объявленные типы заголовков (узлы из трёх ячеек: имя, вид,
  следующий). Вид — слово самой формы (`struct`, `enum`, `fnptr`, `foreign`, `type`), а не числовой код (M8). Повторное
  имя отвергается, кроме завершения псевдонима: `type: Foo struct Foo` и затем `struct: Foo`.
- `emitted\has`, `emitted\add`, `emitted\mark`: имена, напечатанные раньше импортирующей единицы; `mark` берёт имена
  объявлений единицы.
- `loaded\add`, `loaded\root`: единицы заголовков, которые платформа уже прочитала (сама загрузка файла — в платформе).
- `frame\name`, `frame\fields`, `frame\fnptr_parts`: части объявления — имя (первый активный элемент тела), структура
  полей (второй элемент) и три части указателя на функцию.
- `byval\field`, `byval\atom`: зависимость по значению — заголовочный тип вида struct или fnptr; указатель и массив
  зависимости не дают; `const` проходится; голова поля — имя кадра.
- `deps\first_unready`, `deps\struct_ready`, `deps\fnptr_ready`: готовность. Тело `immutable` обходится явным стеком
  (без рекурсии).
- `check\item`: диспетчер форм единицы. Проблема возвращается текстом (0 — принято): `type missing name`,
  `executable body`, `unsupported header unit form`, `type alias ...`. Принятые формы (ответ ведущего): `struct`, `enum`,
  `fnptr`, `type` (§17) и `include`, `predef`, `foreign` (§21); `predef` обходит заголовок в `walk\unit`.

Что не перенесено и почему (HDR-REG покрыт полностью, 23 тела):
- `end` у псевдонима (`l1_hdr_validate_end_name`) снят: по правилу от 6 декабря закрывающих трейлеров нет.
- `fn`/`sub` в форме единицы: M1, их нет; такой элемент даёт `unsupported header unit form`.
- Обход импорта (`walk\unit`): единица и её импорты в порядке элементов; импорт обходит заголовок раньше (в глубину),
  стек единиц явный (не рекурсия); активный и обработанный списки импорта; загрузку файла даёт платформа (список
  `loaded`).
- Цикл по значению: `cycles\message` и `cycles\diagnose` дают текст «by-value cycle between struct A and struct B; make
  one a pointer»; вид в тексте — слово формы (`fnptr`), а не старое слово C `typedef`.

Наблюдения по форме графа (дамп):
- `struct: Point` + блок полей — кадр с именем-головой `struct`, тело `[Point, структура полей]`.
- `Point: a 0` — тоже именованный кадр: имя `Point`, тело `[a, 0]`. Тип поля — голова кадра, как в старом P0.
- `fnptr: F (int: a 0) int` — тело `[F, структура параметров, int]`. Вариант с отступом дает два элемента и
  не проходит проверку трёх частей.
- `enum: Color` — тело `[Color, структура из атомов]`.

Ошибки, найденные проверками:
- Имена парсера и имена, интернированные `Names\arena_bytes_count\intern`, в арене разные записи (у арены свои
  написания). Сравнивать вид и имя по указателю нельзя: виды и имена приводятся к каноническому виду.
- Типизированное поле — не типовой лист, а именованный кадр. Первая версия отвергала структуры и не находила
  зависимость.

Наблюдение для ведущего (транслятор, временный): пустая строка внутри группы верхнего уровня закрывает эту группу;
дальнейшие группы становятся отдельными верхнеуровневыми (`each bootstrap input needs one top-level package`). В
модуле строки убраны. Правило «пустые строки — спелл» здесь не выполняется: нужно решение.

Проверки на Windows (llp64/win): `L1StateCheck\\run` — код 0; контроль с инвертированной готовностью структуры — 95;
`DraftChecks` — 0; диспетчер с `LMX_KERNEL_TEST_CASE=l1_state` — 0. Коды проверок заголовков: 70–78 (единица и отказы
текстом), 90–101 (поля, зависимости, пометки), 110 (загрузка), 120–122 (указатель на функцию), 130–141 (обход импорта),
150–152 (цикл). Контроли: 95 (готовность структуры), 134 (наличие `Inner`), 152 (длина текста цикла).

Решения ведущего (ответ после среза):
1. Формы единицы — по L1_spec: §17 (`struct`, `enum`, `fnptr`, `type`) и §21 (`include`, `predef`, `foreign`). Формы
   `define`, `extern`, `thread_local`, `ifndef-default` и `union` не переносятся: элемент с такой головой даёт
   `unsupported header unit form`. Расхождение для ведущего: §21 текста называет также `external` и `prototype`; по
   ответу `prototype` не переносится. Если §21 — норма, `prototype` возвращается одной строкой.
2. Импорт заголовка в старом коде — форма `predef` с путями-строками внутри (а не `import`); `walk\unit` обходит `predef`.
3. Пустая строка внутри группы закрывает все открытые блоки до корня (грамматика 2.6): это не дефект; внутри группы
   закрывают `---` на нужном уровне.

## 7g. Реестр методов (REG-FN) и граница первой сборки

Модуль [`kernel/l1_state.lm2`](../../lmx-dev/kernel-draft/kernel/l1_state.lm2), группа `methods`: реестр методов по пути;
задание хранит его в головке 5 (узлы из трёх ячеек: путь, арность, следующий).

Сделано:
- `methods\find\get`, `methods\add\run`: путь интернируется; повторная регистрация пути отказывает числом 1.
- `methods\join\run`: путь метода — путь группы, обратный слэш, имя метода.
- `methods\declared\run`: число объявлений части разметки с ролью `declaration` (арность метода — объявления родителя,
  роль берётся из разметки G, `Grammar\arena_data_code_refusal\markup`).
- `methods\coded\run`: число элементов CODE части разметки (роли, отличные от `declaration`, `result`, `member`).

Не сделано: обход единицы, регистрирующий методы по путям (`methods\register`). Причина: разметка G не различает группу
и метод. В CODE роли вложенной группы и вызова одинаковы (`call`), а тела группы и метода G принимает как DATA. Поэтому
правило «группа или метод» задаёт ведущий. Пока обход не записан; проверки 160–166 покрывают путь, арность и CODE.

Граница первой сборки (ответ ведущего): `catch` и `throw` вне первой сборки; черновик их не использует (0 в kernel/ и
tests/), П3 отказывает с B9. Перенос таблицы `throw` (`l1_throw_*`, `l1_arity_bind`, `l1_catch_*`, `l1_fin_pop_depth`,
`l1_register_catches`, `l1_record_throws`, `l1_fn_add_throw`, `l1_fn_is_throwing`, `l1_cur_has_throw`,
`l1_count_catch_params`, `l1_catch_find_code`) отложен. Для позже: старые пределы (32 имени `throw`, 8 аргументов
полезной нагрузки) в L1_spec и LMX_semantics не найдены; их не переносить, пределы не фиксировать.

Снято:
- `VALID` (два проверочных набора: закрытие `fn:` и закрывающий трейлер `end`) — по правилу трейлеров от 6 декабря.
- Ключевые слова L1 (`include import predef os external prototype return end L1 L2 L3 if else …`): L1_spec не называет
  список слов. Зарезервированные имена печатаемого идентификатора — слова C99 (`reserved\name`, 37 слов); проверка
  `tests/l1_text.lm2` — коды 10–17.
- Маркер кадра `L1` (`scan\frame`): в новом L1 его нет.

Проверки на Windows (llp64/win): `L1StateCheck\run` — код 0; `L1TextCheck\run` — 0; контроли: 165 (арность), 10
(зарезервированное слово), 95, 134, 152 и прочие; `DraftChecks` — 0; диспетчер `DraftAcceptance` с
`LMX_KERNEL_TEST_CASE=l1_state` — 0.

## 8. Таблица тел

| файл | функция | строк | c. | P0 | группа |
|---|---|---:|---:|---:|---|
| `l1_backend_text` | `l1_text_eq` | 9 | 3 | 1 | TXT-TEST |
| `l1_backend_text` | `l1_head_is` | 18 | 3 | 1 | TXT-TEST |
| `l1_backend_text` | `l1_ident_is_reserved` | 5 | 1 | 1 | TXT-TEST |
| `l1_backend_text` | `l1_span_is_reserved` | 9 | 0 | 0 | TXT-TEST |
| `l1_backend_text` | `l1_text_starts` | 9 | 3 | 1 | TXT-TEST |
| `l1_backend_text` | `l1_is_keyword` | 61 | 1 | 1 | TXT-TEST |
| `l1_backend_text` | `l1_ident_to_buf` | 16 | 2 | 1 | TXT-TEST |
| `l1_backend_text` | `l1_is_payload_int` | 5 | 1 | 1 | TXT-TEST |
| `l1_backend_text` | `l1_count_catch_params` | 13 | 3 | 3 | REG-FN |
| `l1_backend_text` | `l1_write_text` | 9 | 3 | 1 | TXT-WRITE |
| `l1_backend_text` | `l1_write_cstr` | 7 | 2 | 0 | TXT-WRITE |
| `l1_backend_text` | `l1_write_span` | 11 | 2 | 0 | TXT-WRITE |
| `l1_backend_text` | `l1_write_type_spelling` | 23 | 3 | 2 | TXT-WRITE |
| `l1_backend_text` | `l1_write_ident` | 14 | 3 | 2 | TXT-WRITE |
| `l1_backend_text` | `l1_error` | 11 | 3 | 1 | ERR |
| `l1_backend_text` | `l1_node_ignored` | 9 | 4 | 4 | GRAPH |
| `l1_backend_text` | `l1_first_active_field` | 9 | 7 | 7 | GRAPH |
| `l1_backend_text` | `l1_error_if_extra_fields` | 7 | 3 | 3 | GRAPH |
| `l1_backend_text` | `l1_pointer_pointee_is_const_frame` | 11 | 6 | 6 | GRAPH |
| `l1_backend_text` | `l1_nodes_adjacent` | 5 | 2 | 2 | GRAPH |
| `l1_backend_text` | `l1_glue_pair` | 11 | 2 | 2 | TXT-TEST |
| `l1_backend_text` | `l1_scan_l1` | 19 | 6 | 6 | SCAN |
| `l1_backend_text` | `l1_discard_temp` | 7 | 3 | 0 | DRV |
| `l1_backend_text` | `l1_slash_prefix_len` | 8 | 1 | 1 | TXT-TEST |
| `l1_backend_text` | `l1_pointer_depth` | 10 | 1 | 1 | GRAPH |
| `l1_backend_text` | `l1_emit_stars` | 7 | 1 | 0 | TXT-WRITE |
| `l1_backend_text` | `l1_emit_prefixed_path` | 15 | 3 | 2 | PATH |
| `l1_backend_text` | `l1_c_ident_from` | 51 | 3 | 2 | TXT-TEST |
| `l1_backend_text` | `l1_c_atom_nested_receiver` | 86 | 2 | 1 | EXPR |
| `l1_backend_text` | `l1_c_ident` | 19 | 4 | 2 | TXT-TEST |
| `l1_backend_text` | `l1_head_looks_assignable_target` | 12 | 1 | 1 | EXPR |
| `l1_backend_text` | `l1_emit_c99_bytes` | 52 | 2 | 0 | STR |
| `l1_backend_text` | `l1_emit_c99_string` | 7 | 1 | 0 | STR |
| `l1_backend_text` | `l1_emit_block_string_body` | 8 | 2 | 0 | STR |
| `l1_backend_text` | `l1_python_triple_quote` | 29 | 2 | 2 | STR |
| `l1_backend_text` | `l1_block_atom_form` | 50 | 1 | 1 | STR |
| `l1_backend_text` | `l1_block_fence_length` | 10 | 1 | 1 | STR |
| `l1_backend_text` | `l1_emit_triple_body` | 40 | 3 | 0 | STR |
| `l1_backend_text` | `l1_assign_index_close` | 45 | 1 | 1 | EXPR |
| `l1_backend_text` | `l1_last_active_field` | 13 | 7 | 7 | GRAPH |
| `l1_backend_text` | `l1_active_field` | 7 | 6 | 6 | GRAPH |
| `l1_backend_text` | `l1_emit_atom_c` | 7 | 3 | 2 | EXPR |
| `l1_backend_text` | `l1_is_unary_prefix_atom` | 5 | 1 | 1 | TXT-TEST |
| `l1_backend_text` | `l1_is_infix_atom` | 11 | 1 | 1 | TXT-TEST |
| `l1_backend_text` | `l1_is_incdec_atom` | 5 | 1 | 1 | TXT-TEST |
| `l1_backend_text` | `l1_emit_include` | 43 | 6 | 5 | IMP-EMIT |
| `l1_backend_text` | `l1_write_bracket_extent` | 19 | 3 | 2 | DECL |
| `l1_backend_text` | `l1_emit_goto` | 27 | 11 | 10 | STMT |
| `l1_backend_text` | `l1_emit_catch_params` | 44 | 22 | 19 | THROW-EMIT |
| `l1_backend_text` | `l1_copy_quoted` | 16 | 2 | 1 | PATH |
| `l1_backend_text` | `l1_path_is_bare` | 15 | 0 | 0 | PATH |
| `l1_backend_text` | `l1_resolve_bare_import` | 37 | 8 | 0 | IMP-STATE |
| `l1_backend_text` | `l1_path_capacity` | 6 | 0 | 0 | PATH |
| `l1_backend_text` | `l1_path_text_delete` | 6 | 3 | 1 | PATH |
| `l1_backend_text` | `l1_import_path_text` | 43 | 28 | 14 | PATH |
| `l1_backend_text` | `l1_write_ifdef_condition` | 19 | 3 | 2 | DECL |
| `l1_backend_text` | `l1_ident_same` | 23 | 3 | 2 | TXT-TEST |
| `l1_backend_text` | `l1_validate_fn_close` | 29 | 11 | 11 | VALID |
| `l1_backend_text` | `l1_validate_end_trailer` | 17 | 7 | 7 | VALID |
| `l1_backend_text` | `l1_emit_define_repl_structure` | 52 | 10 | 9 | DECL |
| `l1_backend_text` | `l1_path_is_lm1` | 26 | 1 | 0 | PATH |
| `l1_backend_text` | `l1_path_is_lm2` | 26 | 1 | 0 | PATH |
| `l1_backend_text` | `l1_text_is_receiver` | 3 | 1 | 1 | TXT-TEST |
| `l1_backend_text` | `l1_imp_find` | 13 | 4 | 2 | IMP-STATE |
| `l1_backend_text` | `l1_hdr_kind_label` | 7 | 0 | 0 | HDR-REG |
| `l1_backend_text` | `l1_hdr_name_list_has` | 12 | 2 | 0 | HDR-REG |
| `l1_backend_text` | `l1_hdr_name_list_add` | 28 | 4 | 0 | HDR-REG |
| `l1_backend_text` | `l1_path_is_h_lm1` | 25 | 1 | 0 | PATH |
| `l1_backend_text` | `l1_path_norm_into` | 45 | 3 | 1 | PATH |
| `l1_backend_text` | `l1_ascii_ieq_prefix` | 24 | 0 | 0 | PATH |
| `l1_backend_text` | `l1_write_guard_escape` | 27 | 3 | 0 | TXT-WRITE |
| `l1_backend_text` | `l1_hdr_frame_name` | 11 | 8 | 8 | HDR-REG |
| `l1_backend_text` | `l1_hdr_validate_end_name` | 15 | 7 | 7 | HDR-REG |
| `l1_backend_text` | `l1_hdr_fields_structure` | 16 | 10 | 10 | HDR-REG |
| `l1_backend_text` | `l1_emit_hdr_struct_forward` | 11 | 3 | 2 | HDR-EMIT |
| `l1_backend_text` | `l1_emit_hdr_enum` | 59 | 14 | 13 | HDR-EMIT |
| `l1_backend_text` | `l1_hdr_fnptr_parts` | 26 | 6 | 6 | HDR-REG |
| `l1_backend_text` | `l1_emit_hdr_type_alias` | 36 | 11 | 10 | HDR-EMIT |
| `l1_backend_state_helpers` | `l1_is_type_name` | 69 | 46 | 10 | TYPE |
| `l1_backend_state_helpers` | `l1_head_is_unknown_type` | 15 | 2 | 1 | TYPE |
| `l1_backend_state_helpers` | `l1_throw_reset` | 31 | 16 | 2 | REG-FN |
| `l1_backend_state_helpers` | `l1_throw_intern` | 19 | 8 | 1 | REG-FN |
| `l1_backend_state_helpers` | `l1_arity_bind` | 16 | 5 | 1 | REG-FN |
| `l1_backend_state_helpers` | `l1_fn_find` | 13 | 6 | 1 | REG-FN |
| `l1_backend_state_helpers` | `l1_fn_grow` | 41 | 10 | 0 | REG-FN |
| `l1_backend_state_helpers` | `l1_fn_ensure` | 25 | 9 | 1 | REG-FN |
| `l1_backend_state_helpers` | `l1_fn_add_throw` | 19 | 3 | 0 | REG-FN |
| `l1_backend_state_helpers` | `l1_fn_is_throwing` | 8 | 2 | 1 | REG-FN |
| `l1_backend_state_helpers` | `l1_fn_register_frame` | 105 | 27 | 18 | REG-FN |
| `l1_backend_state_helpers` | `l1_fn_register_node` | 28 | 17 | 7 | REG-FN |
| `l1_backend_state_helpers` | `l1_cur_has_throw` | 10 | 2 | 0 | REG-FN |
| `l1_backend_state_helpers` | `l1_catch_find` | 21 | 8 | 1 | REG-FN |
| `l1_backend_state_helpers` | `l1_catch_push` | 17 | 9 | 1 | REG-FN |
| `l1_backend_state_helpers` | `l1_catch_pop` | 9 | 3 | 0 | REG-FN |
| `l1_backend_state_helpers` | `l1_node_is_block_string` | 5 | 3 | 2 | GRAPH |
| `l1_backend_state_helpers` | `l1_atom_is_raw_string` | 9 | 3 | 2 | GRAPH |
| `l1_backend_state_helpers` | `l1_emit_atom_node` | 23 | 9 | 3 | EXPR |
| `l1_backend_state_helpers` | `l1_at_frame_is_type` | 19 | 10 | 7 | TYPE |
| `l1_backend_state_helpers` | `l1_emit_type_token` | 79 | 43 | 12 | DECL |
| `l1_backend_state_helpers` | `l1_emit_param` | 130 | 65 | 22 | DECL |
| `l1_backend_state_helpers` | `l1_emit_param_list` | 22 | 9 | 4 | DECL |
| `l1_backend_state_helpers` | `l1_emit_throw_channel` | 9 | 4 | 0 | THROW-EMIT |
| `l1_backend_state_helpers` | `l1_fin_pop_depth` | 11 | 6 | 2 | REG-FN |
| `l1_backend_state_helpers` | `l1_register_catches` | 33 | 18 | 8 | REG-FN |
| `l1_backend_state_helpers` | `l1_record_throws` | 33 | 16 | 6 | REG-FN |
| `l1_backend_state_helpers` | `l1_catch_find_code` | 19 | 7 | 0 | REG-FN |
| `l1_backend_state_helpers` | `l1_frame_is_repeatable` | 24 | 7 | 4 | GRAPH |
| `l1_backend_state_helpers` | `l1_unit_item_ok` | 35 | 27 | 1 | VALID |
| `l1_backend_state_helpers` | `l1_validate_external_body` | 41 | 17 | 7 | VALID |
| `l1_backend_state_helpers` | `l1_validate_switch` | 50 | 27 | 12 | VALID |
| `l1_backend_state_helpers` | `l1_validate_implicit_structure` | 16 | 4 | 4 | VALID |
| `l1_backend_state_helpers` | `l1_validate_implicit_node` | 68 | 30 | 15 | VALID |
| `l1_backend_state_helpers` | `l1_imp_push` | 66 | 25 | 10 | IMP-STATE |
| `l1_backend_state_helpers` | `l1_imp_pop` | 10 | 6 | 3 | IMP-STATE |
| `l1_backend_state_helpers` | `l1_imp_reset` | 22 | 14 | 5 | IMP-STATE |
| `l1_backend_state_helpers` | `l1_hdr_mark_unit_emitted` | 34 | 23 | 6 | HDR-REG |
| `l1_backend_state_helpers` | `l1_hdr_type_reset` | 11 | 4 | 0 | HDR-REG |
| `l1_backend_state_helpers` | `l1_hdr_type_has` | 19 | 7 | 1 | HDR-REG |
| `l1_backend_state_helpers` | `l1_hdr_kind_of_cstr` | 19 | 5 | 0 | HDR-REG |
| `l1_backend_state_helpers` | `l1_hdr_type_add` | 65 | 18 | 2 | HDR-REG |
| `l1_backend_state_helpers` | `l1_hdr_field_byval_name` | 29 | 10 | 6 | HDR-REG |
| `l1_backend_state_helpers` | `l1_emit_hdr_fnptr` | 49 | 20 | 8 | HDR-EMIT |
| `l1_backend_state_helpers` | `l1_hdr_type_node_byval_name` | 13 | 5 | 4 | HDR-REG |
| `l1_backend_state_helpers` | `l1_hdr_field_node_deps_ready` | 27 | 10 | 4 | HDR-REG |
| `l1_backend_state_helpers` | `l1_hdr_field_first_unready` | 26 | 9 | 4 | HDR-REG |
| `l1_backend_state_helpers` | `l1_hdr_struct_deps_ready` | 14 | 5 | 4 | HDR-REG |
| `l1_backend_state_helpers` | `l1_hdr_fnptr_deps_ready` | 30 | 14 | 7 | HDR-REG |
| `l1_backend_state_helpers` | `l1_hdr_cycle_msg` | 12 | 4 | 0 | HDR-REG |
| `l1_backend_state_helpers` | `l1_hdr_diagnose_cycle` | 70 | 42 | 17 | HDR-REG |
| `l1_backend_state_helpers` | `l1_hdr_check_item` | 112 | 70 | 11 | HDR-REG |
| `l1_backend_emit` | `l1_emit_call_frame` | 47 | 18 | 4 | EXPR |
| `l1_backend_emit` | `l1_emit_assign_index` | 19 | 19 | 15 | EXPR |
| `l1_backend_emit` | `l1_emit_assign_head` | 106 | 29 | 2 | EXPR |
| `l1_backend_emit` | `l1_emit_expr` | 154 | 84 | 41 | EXPR |
| `l1_backend_emit` | `l1_emit_expr_range` | 150 | 85 | 42 | EXPR |
| `l1_backend_emit` | `l1_emit_cast` | 63 | 42 | 21 | EXPR |
| `l1_backend_emit` | `l1_emit_one_expr` | 227 | 141 | 65 | EXPR |
| `l1_backend_emit` | `l1_emit_arg_list` | 18 | 7 | 3 | EXPR |
| `l1_backend_emit` | `l1_emit_inits` | 52 | 25 | 15 | DECL |
| `l1_backend_emit` | `l1_emit_c_array` | 183 | 110 | 44 | DECL |
| `l1_backend_emit` | `l1_emit_bracket_array` | 108 | 63 | 29 | DECL |
| `l1_backend_emit` | `l1_emit_for_init` | 36 | 24 | 14 | STMT |
| `l1_backend_emit` | `l1_emit_data_decl` | 85 | 36 | 14 | DECL |
| `l1_backend_emit` | `l1_emit_immutable` | 91 | 41 | 21 | DECL |
| `l1_backend_emit` | `l1_emit_thread_local` | 44 | 22 | 7 | DECL |
| `l1_backend_emit` | `l1_emit_repeat_scalar` | 38 | 20 | 9 | DECL |
| `l1_backend_emit` | `l1_emit_repeat_pointer` | 61 | 36 | 17 | DECL |
| `l1_backend_emit` | `l1_emit_repeat_array` | 79 | 51 | 26 | DECL |
| `l1_backend_emit` | `l1_emit_define` | 160 | 75 | 27 | DECL |
| `l1_backend_emit` | `l1_emit_extern_decl` | 17 | 9 | 4 | DECL |
| `l1_backend_emit` | `l1_emit_hdr_field_decl` | 121 | 63 | 24 | HDR-EMIT |
| `l1_backend_emit` | `l1_emit_hdr_struct_def` | 29 | 17 | 7 | HDR-EMIT |
| `l1_backend_emit` | `l1_hdr_register_unit` | 48 | 32 | 14 | HDR-REG |
| `l1_backend_emit` | `l1_hdr_register_path` | 43 | 44 | 20 | HDR-REG |
| `l1_backend_emit` | `l1_emit_clause_stmts` | 14 | 7 | 4 | STMT |
| `l1_backend_emit` | `l1_emit_switch` | 72 | 71 | 34 | STMT |
| `l1_backend_emit` | `l1_emit_finallies` | 23 | 12 | 5 | THROW-EMIT |
| `l1_backend_emit` | `l1_emit_throw_leave` | 8 | 7 | 0 | THROW-EMIT |
| `l1_backend_emit` | `l1_emit_throw_dispatch` | 37 | 20 | 4 | THROW-EMIT |
| `l1_backend_emit` | `l1_emit_throw` | 57 | 49 | 23 | THROW-EMIT |
| `l1_backend_emit` | `l1_emit_catch` | 66 | 59 | 25 | THROW-EMIT |
| `l1_backend_emit` | `l1_emit_stmt` | 246 | 298 | 129 | STMT |
| `l1_backend_emit` | `l1_emit_block` | 64 | 37 | 23 | STMT |
| `l1_backend_emit` | `l1_emit_fn` | 170 | 109 | 54 | STMT |
| `l1_backend_emit` | `l1_getcwd_owned` | 19 | 7 | 0 | PLAT |
| `l1_backend_emit` | `l1_emit_os` | 37 | 24 | 11 | PLAT |
| `l1_backend_emit` | `l1_emit_ifdef_body` | 15 | 9 | 5 | DECL |
| `l1_backend_emit` | `l1_emit_ifdef` | 60 | 39 | 18 | DECL |
| `l1_backend_emit` | `l1_emit_l1_body` | 42 | 30 | 17 | DECL |
| `l1_backend_emit` | `l1_emit_implicit_l1` | 15 | 19 | 10 | DECL |
| `l1_backend_emit` | `l1_hdr_include_path` | 12 | 7 | 3 | IMP-EMIT |
| `l1_backend_emit` | `l1_emit_imported` | 133 | 141 | 57 | IMP-EMIT |
| `l1_backend_emit` | `l1_emit_import` | 30 | 29 | 16 | IMP-EMIT |
| `l1_backend_emit` | `l1_emit_item` | 62 | 108 | 56 | DECL |
| `l1_backend_emit` | `l1_unit_id_from_source` | 121 | 105 | 15 | DRV |
| `l1_backend_emit` | `l1_commit_temp` | 11 | 12 | 0 | DRV |
| `l1_backend_emit` | `l1_emit_hdr_prototype` | 28 | 19 | 11 | HDR-EMIT |
| `l1_backend_emit` | `l1_hdr_emit_predef_includes` | 62 | 68 | 26 | IMP-EMIT |
| `l1_backend_emit` | `l1_emit_header_unit` | 168 | 167 | 74 | HDR-EMIT |
| `l1_backend_emit` | `l1_translate_header` | 93 | 101 | 41 | DRV |
| `l1_backend_emit` | `l1_translate_unit` | 105 | 107 | 44 | DRV |
| `l1_backend_emit` | `l1_translate` | 5 | 1 | 0 | DRV |
| `l1_backend_emit` | `l1_cli_main` | 41 | 20 | 0 | DRV |
| `l1_backend_platform_posix` | `l1_replace_file` | 5 | 1 | 0 | PLAT |
| `l1_backend_platform_posix` | `l1_getcwd` | 3 | 1 | 0 | PLAT |
| `l1_backend_platform_posix` | `l1_path_is_absolute` | 5 | 0 | 0 | PLAT |
| `l1_backend_platform_win` | `l1_replace_file` | 5 | 1 | 0 | PLAT |
| `l1_backend_platform_win` | `l1_getcwd` | 3 | 1 | 0 | PLAT |
| `l1_backend_platform_win` | `l1_path_is_absolute` | 9 | 0 | 0 | PLAT |
| `l2_libc` | `l1_stdout` | 3 | 3 | 0 | CDOOR |
| `l2_libc` | `l1_stderr` | 3 | 3 | 0 | CDOOR |
| `l2_machine_types` | `lm_compiler_ptrdiff_type` | 6 | 2 | 1 | CDOOR |
| `l2_machine_types` | `lm_compiler_pointer_difference` | 8 | 2 | 0 | P5 |

## 9. Проверка

- Все 193 тел разнесены по группам: ни одного пропуска и ни одного повтора (скрипт).
- Суммы по группам совпадают с суммами по файлам: строк тел 7146; `c.` 3868; P0 1661;
  `dirty` 0.
