# Этап 3: опись переноса прежнего переводчика (PORT-INVENTORY)

Опись и её строки с адресами исходной базы сохраняют историческое написание служебных путей. Действующая
запись после решения DOT использует точку для первого перехода: `sys.compile`, `sys.fromLmx`,
`sys.c\layout`; эта опись не является проверкой обновлённой реализации.

**Статус.** Опись фактов без решений, 8 декабря 2026, по поручению Opus: для каждого модуля прежней линии указаны файл, назначение, размер, приёмник, зависимости и механизмы, которые меняет новая семантика. Состояние: HEAD `bfa76f58e`. Опорная опись — `design/stage-3-translator/INVENTORY.md` (база `4a6d73777`); её числа пересчитаны здесь по файлам в HEAD. Фазы и «не переносить» из INVENTORY приведены как его предложение с номером строки. Единственное решение в документе — источник порта, отмеченный как решение Opus в разделе 1.

## 1. Что измерено и как

- **Состав.** 36 строк таблиц раздела 1 `INVENTORY.md` (строки 34–111): 31 файлов `src/l2src` и 5 файлов `selfbuild/tools/`.
- **Базовый файл.** `selfbuild/src/l2src/<имя>` или `selfbuild/tools/<имя>` — тот же путь, по которому INVENTORY измерил размеры.
- **Эффективный файл.** `source` записи журнала `lmx-dev/kernel-draft/module-ledger.json`. Журнал описывает свой набор как «Effective maintained .lm2 modules at src/l2src/ from the committed start_pf_s5.sh overlay recipe» (поле `scope`). Для 16 из 31 файлов эффективный источник — оверлей `dev/…`. Блоб источника совпал с `source_blob` журнала у 31 из 31 записей. Для остальных эффективный файл = базовый. Таблица A даёт оба набора.
- **Источник порта (решение Opus, после коммита 06ec7a4da).** Порт идёт из эффективных источников: базы плюс оверлеи `dev/…` рецепта `start_pf_s5` (столбец «Эффективный источник» таблицы A; для остальных файлов он совпадает с базой). По словам Opus, именно этот набор компилировала последняя рабочая самосборка, и автор хочет перенести этот код. Числа базы сохранены как проверка пересчёта INVENTORY; для переноса читаются эффективные числа.
- **Счётчики.** Определения раздела 0 INVENTORY (строка 9): `fn:` и `sub:` в начале строки; `c.` и буква; `LmP0` и `lm_p0_` (P0); `c.L2…` (L2); `pthread_mutex` и `pthread_cond`. Пересчёт базы совпал с INVENTORY по байтам, `fn`, `sub`, `c.`, P0 и L2 во всех 36 строках (расхождений при сборке: 0). В скобках — первая строка вхождения в файле HEAD.
- **Назначение и вызовы** берутся из таблицы INVENTORY (строка указана) и описывают базовый файл; для эффективных оверлеев их не пересчитывали.
- **Журнал.** Его `mapping_meaning` для `NEEDS_MAP`: «предложение владельца по имени файла, не проверенное отображение». Записей с `NEEDS_MAP`: 31 из 31; с непустым `draft_apis`: 0 из 31. Приёмник в журнале — `tree_path` вида `src/l2src/<имя>` и список `proposed_components`.

## 2. Новая семантика и механизмы прежней линии

Новая семантика по `AGENTS.md` (строка 5): одна арена потока записей `{тип значение}`, без определений функций и процедур, только чистый граф. Пункт «одна аналитика на выражение» и правила разбора Opus назвал в поручении 8 декабря; в документах этот пункт здесь не сверялся.

| Id | Механизм (INVENTORY) | Строка INVENTORY |
|---|---|---:|
| M1 | Функции и процедуры: `fn:` и `sub:` | 230 |
| M2 | Второй граф, P0-дерево и собственная модель программы | 238 |
| M3 | Тип по адресному диапазону | 244 |
| M4 | Блокировки вне почты | 250 |
| M5 | `c.*` вне повторно используемых методов LMX | 256 |
| M6 | Старый квадратный подпарсер | 262 |
| M7 | Знак `%` как отключение | 268 |
| M8 | Числовые коды типов, имён и операций | 274 |
| M9 | Грязные метки, сброс и копирование назад | 280 |
| M10 | Декларации, напечатанные текстом инструментом или фронтендом | 286 |
| M11 | Кандидаты: проверены чтением (раунд 2) | 292 |

## 3. Таблица A: базовые файлы, размеры и маркеры

| № | Базовый файл | Байт | Строк | fn / sub | c. | P0 | L2 | pthread | Эффективный источник журнала и счётчики |
|---:|---|---:|---:|---|---|---|---|---|---|
| 1 | `selfbuild/src/l2src/l2_frontend_graph.lm2` | 79849 | 1507 | 39 (с. 51) / 4 (с. 77) | 704 (с. 16) | 8 (с. 445) | 0 | 0 | `dev/pointer_forms/sonnet/s5/src/l2src/l2_frontend_graph.lm2`: 84108 байт, 1580 строк; fn / sub 42 / 4; c. 718; P0 8; L2 0; pthread 0 |
| 2 | `selfbuild/src/l2src/l2_frontend_core.lm2` | 851637 | 16701 | 512 (с. 22) / 2 (с. 9545) | 8824 (с. 22) | 1997 (с. 22) | 781 (с. 27) | 0 | `dev/pointer_forms/sonnet/s5/src/l2src/l2_frontend_core.lm2`: 853915 байт, 16747 строк; fn / sub 513 / 2; c. 8874; P0 1993; L2 781; pthread 0 |
| 3 | `selfbuild/src/l2src/l2_frontend_emit.lm2` | 1184152 | 19917 | 412 (с. 23) / 0 | 10487 (с. 23) | 2102 (с. 23) | 671 (с. 48) | 0 | `dev/pointer_forms/sonnet/s5/src/l2src/l2_frontend_emit.lm2`: 1252615 байт, 21090 строк; fn / sub 445 / 0; c. 11057; P0 2223; L2 672; pthread 0 |
| 4 | `selfbuild/src/l2src/l2_frontend_helpers.lm2` | 151331 | 3628 | 267 (с. 7) / 3 (с. 2012) | 1021 (с. 7) | 691 (с. 7) | 125 (с. 85) | 0 | `dev/pointer_forms/sonnet/src/l2src/l2_frontend_helpers.lm2`: 172773 байт, 4111 строк; fn / sub 297 / 3; c. 1178; P0 815; L2 129; pthread 0 |
| 5 | `selfbuild/src/l2src/l2_frontend_alloc.lm2` | 19508 | 518 | 23 (с. 7) / 0 | 130 (с. 8) | 32 (с. 57) | 16 (с. 49) | 0 | `dev/leaf_writer/opus/l1/tree1c/src/l2src/l2_frontend_alloc.lm2`: 19508 байт, 518 строк; fn / sub 23 / 0; c. 130; P0 32; L2 16; pthread 0 |
| 6 | `selfbuild/src/l2src/l2_frontend_types.lm2` | 121838 | 2450 | 87 (с. 11) / 0 | 1139 (с. 11) | 396 (с. 11) | 30 (с. 601) | 0 | `dev/pointer_forms/sonnet/src/l2src/l2_frontend_types.lm2`: 128058 байт, 2579 строк; fn / sub 92 / 0; c. 1218; P0 425; L2 44; pthread 0 |
| 7 | `selfbuild/src/l2src/l2_graph_tool.lm2` | 269163 | 5227 | 111 (с. 61) / 30 (с. 35) | 2046 (с. 35) | 331 (с. 2742) | 0 | 0 | `dev/pointer_forms/sonnet/s5/src/l2src/l2_graph_tool.lm2`: 98696 байт, 2241 строк; fn / sub 47 / 23; c. 771; P0 330; L2 0; pthread 0 |
| 8 | `selfbuild/src/l2src/l2_graph_build.lm2` | 79393 | 1671 | 58 (с. 39) / 0 | 519 (с. 39) | 164 (с. 39) | 0 | 0 | `dev/pointer_forms/sonnet/s5/src/l2src/l2_graph_build.lm2`: 111702 байт, 2371 строк; fn / sub 79 / 0; c. 753; P0 235; L2 0; pthread 0 |
| 9 | `selfbuild/src/l2src/l2_graph_retype.lm2` | 25115 | 648 | 17 (с. 46) / 5 (с. 243) | 147 (с. 126) | 60 (с. 5) | 0 | 0 | тот же файл |
| 10 | `selfbuild/src/l2src/l2_frontend_resolve.lm2` | 276644 | 5624 | 148 (с. 16) / 0 | 2420 (с. 16) | 725 (с. 16) | 409 (с. 84) | 0 | `dev/pointer_forms/sonnet/src/l2src/l2_frontend_resolve.lm2`: 280869 байт, 5690 строк; fn / sub 150 / 0; c. 2517; P0 755; L2 417; pthread 0 |
| 11 | `selfbuild/src/l2src/l2_frontend_context.lm2` | 123751 | 2736 | 141 (с. 10) / 0 | 1281 (с. 10) | 455 (с. 10) | 30 (с. 931) | 0 | тот же файл |
| 12 | `selfbuild/src/l2src/l2_frontend_views.lm2` | 56792 | 1343 | 87 (с. 9) / 0 | 543 (с. 9) | 191 (с. 9) | 71 (с. 10) | 0 | `dev/pointer_forms/sonnet/src/l2src/l2_frontend_views.lm2`: 57120 байт, 1351 строк; fn / sub 87 / 0; c. 545; P0 191; L2 71; pthread 0 |
| 13 | `selfbuild/src/l2src/l2_frontend_coords.lm2` | 99543 | 2201 | 116 (с. 12) / 0 | 853 (с. 13) | 193 (с. 86) | 110 (с. 116) | 0 | тот же файл |
| 14 | `selfbuild/src/l2src/l2_frontend_intern.lm2` | 35893 | 803 | 19 (с. 13) / 0 | 380 (с. 14) | 60 (с. 298) | 0 | 0 | тот же файл |
| 15 | `selfbuild/src/l2src/l2_receiving_source.lm2` | 7729 | 152 | 6 (с. 10) / 0 | 67 (с. 10) | 38 (с. 10) | 2 (с. 129) | 0 | тот же файл |
| 16 | `selfbuild/src/l2src/l2_copy_uses.lm2` | 7434 | 178 | 4 (с. 6) / 0 | 19 (с. 7) | 0 | 0 | 0 | тот же файл |
| 17 | `selfbuild/src/l2src/l2_consumer_uses.lm2` | 22256 | 413 | 11 (с. 9) / 0 | 173 (с. 9) | 1 (с. 26) | 96 (с. 9) | 0 | тот же файл |
| 18 | `selfbuild/src/l2src/l2_frontend_useplan.lm2` | 239187 | 4938 | 164 (с. 17) / 0 | 1866 (с. 18) | 152 (с. 33) | 377 (с. 33) | 0 | тот же файл |
| 19 | `selfbuild/src/l2src/lmx_implements.lm2` | 355806 | 7681 | 159 (с. 31) / 1 (с. 4939) | 3479 (с. 31) | 0 | 0 | 0 | `dev/pointer_forms/sonnet/s5/src/l2src/lmx_implements.lm2`: 359770 байт, 7761 строк; fn / sub 161 / 1; c. 3535; P0 0; L2 0; pthread 0 |
| 20 | `selfbuild/src/l2src/l2_frontend_lower.lm2` | 1269265 | 22241 | 621 (с. 18) / 0 | 11350 (с. 18) | 1826 (с. 24) | 1917 (с. 18) | 0 | `dev/pointer_forms/sonnet/s5/src/l2src/l2_frontend_lower.lm2`: 1274608 байт, 22295 строк; fn / sub 622 / 0; c. 11506; P0 1837; L2 1921; pthread 0 |
| 21 | `selfbuild/src/l2src/l2_frontend_values.lm2` | 172632 | 3791 | 204 (с. 8) / 0 | 1536 (с. 8) | 308 (с. 8) | 260 (с. 345) | 0 | `dev/pointer_forms/sonnet/src/l2src/l2_frontend_values.lm2`: 190184 байт, 4229 строк; fn / sub 216 / 0; c. 1679; P0 387; L2 281; pthread 0 |
| 22 | `selfbuild/src/l2src/convert.lm2` | 11467 | 126 | 0 / 0 | 0 | 0 | 0 | 0 | тот же файл |
| 23 | `selfbuild/src/l2src/primitive.lm2` | 5512 | 52 | 0 / 0 | 0 | 0 | 0 | 0 | тот же файл |
| 24 | `selfbuild/src/l2src/l1_backend_text.lm2` | 68971 | 1792 | 77 (с. 8) / 1 (с. 1143) | 310 (с. 8) | 199 (с. 8) | 0 | 0 | `dev/leaf_writer/opus/l1/tree1c/src/l2src/l1_backend_text.lm2`: 68971 байт, 1792 строк; fn / sub 77 / 1; c. 310; P0 199; L2 0; pthread 0 |
| 25 | `selfbuild/src/l2src/l1_backend_state_helpers.lm2` | 82732 | 1810 | 50 (с. 9) / 2 (с. 1217) | 769 (с. 9) | 186 (с. 9) | 0 | 0 | `dev/leaf_writer/opus/l1/tree1c/src/l2src/l1_backend_state_helpers.lm2`: 82732 байт, 1810 строк; fn / sub 50 / 2; c. 769; P0 186; L2 0; pthread 0 |
| 26 | `selfbuild/src/l2src/l1_backend_emit.lm2` | 222293 | 3908 | 53 (с. 10) / 0 | 2775 (с. 10) | 1047 (с. 10) | 0 | 0 | `dev/leaf_writer/opus/l1/tree1c/src/l2src/l1_backend_emit.lm2`: 222293 байт, 3908 строк; fn / sub 53 / 0; c. 2775; P0 1047; L2 0; pthread 0 |
| 27 | `selfbuild/src/l2src/l1_backend_platform_posix.lm2` | 631 | 18 | 3 (с. 4) / 0 | 2 (с. 5) | 0 | 0 | 0 | тот же файл |
| 28 | `selfbuild/src/l2src/l1_backend_platform_win.lm2` | 818 | 22 | 3 (с. 4) / 0 | 2 (с. 5) | 0 | 0 | 0 | тот же файл |
| 29 | `selfbuild/src/l2src/l2_libc.lm2` | 314 | 11 | 2 (с. 5) / 0 | 6 (с. 5) | 0 | 0 | 0 | тот же файл |
| 30 | `selfbuild/src/l2src/l2_machine_types.lm2` | 1002 | 22 | 2 (с. 8) / 0 | 4 (с. 9) | 1 (с. 9) | 0 | 0 | тот же файл |
| 31 | `selfbuild/src/l2src/l2_driver.lm2` | 176611 | 3470 | 54 (с. 29) / 9 (с. 258) | 1876 (с. 30) | 0 | 0 | 0 | тот же файл |
| 32 | `selfbuild/tools/build.lm2` | 802512 | 7698 | 117 (с. 12) / 1 (с. 1094) | 933 (с. 13) | 410 (с. 4426) | 0 | 8 (с. 2053) | нет записи журнала (журнал `scope`: инструменты ведутся отдельно) |
| 33 | `selfbuild/tools/lmxtool_methods.lm2` | 83794 | 1854 | 60 (с. 17) / 0 | 655 (с. 35) | 0 | 0 | 0 | нет записи журнала (журнал `scope`: инструменты ведутся отдельно) |
| 34 | `selfbuild/tools/lmxtool.lm2` | 774 | 32 | 0 / 0 | 3 (с. 15) | 0 | 0 | 0 | нет записи журнала (журнал `scope`: инструменты ведутся отдельно) |
| 35 | `selfbuild/tools/l2trans.lm2` | 1635 | 42 | 0 / 0 | 5 (с. 21) | 0 | 0 | 0 | нет записи журнала (журнал `scope`: инструменты ведутся отдельно) |
| 36 | `selfbuild/tools/graph_trans.lm2` | 1292 | 38 | 0 / 0 | 3 (с. 21) | 0 | 0 | 0 | нет записи журнала (журнал `scope`: инструменты ведутся отдельно) |

Итого по базе: байт 6909276, fn 3627, sub 58, c. 56327, P0 11573, L2 4895, pthread 8.

## 4. Таблица B: назначение, зависимости, приёмник, фаза

| № | Файл | Назначение (INVENTORY) | Вызовы (INVENTORY) | Зависимости: `predef:` | Приёмник: журнал | Фаза по INVENTORY (предложение, раздел 4) | Механизмы M (INVENTORY, раздел 2) | Прочие упоминания INVENTORY (строки) |
|---:|---|---|---|---|---|---|---|---|
| 1 | `selfbuild/src/l2src/l2_frontend_graph.lm2` | Машинный путь фронтенда поверх чистого графа (маршрут 331): единственный файл фронтенда, который читает граф, а не P0-д… (строка 34) | predef: l2_frontend_emit, l2_frontend_intern, l2_frontend_types, l2_graph_build, libc_abi… (строка 34) | база: 8 (с. 36): l2src/lmx_arena.h.lm1, l2src/lmx_graph.h.lm1, l2src/lmx_graph_run.h.lm1 +5; эффективный: 8 (с. 36): l2src/lmx_arena.h.lm1, l2src/lmx_graph.h.lm1, l2src/lmx_graph_run.h.lm1 +5 | translator, binding, expression; `src/l2src/l2_frontend_graph.lm2`; NEEDS_MAP | P5 (строка 440): P5 · начало; связь с интерпретатором разорвать | — | 30, 175, 184 |
| 2 | `selfbuild/src/l2src/l2_frontend_core.lm2` | Прочие функции фронтенда: обход программы и выражений для перевода (вторая модель программы). (строка 35) | predef: l2_application, l2_consumer_uses, l2_frontend_alloc, l2_frontend_context, l2_fron… (строка 35) | база: 16 (с. 3): l1src/p0.h.lm1, l2src/l2_application.h.lm1, l2src/l2_frontend_coords.h.lm1 +13; эффективный: 16 (с. 3): l1src/p0.h.lm1, l2src/l2_application.h.lm1, l2src/l2_frontend_coords.h.lm1 +13 | translator, binding, expression; `src/l2src/l2_frontend_core.lm2`; NEEDS_MAP | P5 (строка 441): P5 · переписать | M1 (строка 232), M2 (строка 240), M3 (строка 246), M5 (строка 258), M8 (строка 276) | — |
| 3 | `selfbuild/src/l2src/l2_frontend_emit.lm2` | Прочие функции фронтенда, часть печати: строки L1 из программы через `c.fprintf`. (строка 36) | predef: l2_application, l2_consumer_uses, l2_frontend_alloc, l2_frontend_context, l2_fron… (строка 36) | база: 17 (с. 3): l1src/p0.h.lm1, l2src/l2_application.h.lm1, l2src/l2_frontend_coords.h.lm1 +14; эффективный: 17 (с. 3): l1src/p0.h.lm1, l2src/l2_application.h.lm1, l2src/l2_frontend_coords.h.lm1 +14 | translator, binding, expression; `src/l2src/l2_frontend_emit.lm2`; NEEDS_MAP | P5 (строка 442): P5 · переписать | M1 (строка 232), M2 (строка 240), M3 (строка 246), M5 (строка 258), M8 (строка 276), M10 (строка 288), M11 (строка 297) | — |
| 4 | `selfbuild/src/l2src/l2_frontend_helpers.lm2` | Вспомогательные функции фронтенда; декларации берутся из рецепта L3. (строка 37) | predef: l2_application, p0 (строка 37) | база: 2 (с. 3): l2src/l2_application.h.lm1, l1src/p0.h.lm1; эффективный: 2 (с. 3): l2src/l2_application.h.lm1, l1src/p0.h.lm1 | translator, binding, expression; `src/l2src/l2_frontend_helpers.lm2`; NEEDS_MAP | P5 (строка 443): P5 · переписать | M1 (строка 232), M2 (строка 240) | — |
| 5 | `selfbuild/src/l2src/l2_frontend_alloc.lm2` | Выделение памяти компилятора и вспомогательные тексты. (строка 38) | predef: l2_application, l2_frontend_helpers (строка 38) | база: 2 (с. 3): l2src/l2_application.h.lm1, l2src/l2_frontend_helpers.h.lm1; эффективный: 2 (с. 3): l2src/l2_application.h.lm1, l2src/l2_frontend_helpers.h.lm1 | translator, binding, expression; `src/l2src/l2_frontend_alloc.lm2`; NEEDS_MAP | P5 (строка 444): P5 · переписать | — | — |
| 6 | `selfbuild/src/l2src/l2_frontend_types.lm2` | Типы, контракты и проекции predef и снимка для перевода. (строка 39) | predef: l2_application, l2_frontend_alloc, l2_frontend_context, l2_frontend_helpers, l2_f… (строка 39) | база: 6 (с. 3): l2src/l2_application.h.lm1, l2src/l2_frontend_helpers.h.lm1, l2src/l2_frontend_alloc.h.lm1 +3; эффективный: 6 (с. 3): l2src/l2_application.h.lm1, l2src/l2_frontend_helpers.h.lm1, l2src/l2_frontend_alloc.h.lm1 +3 | translator, binding, expression; `src/l2src/l2_frontend_types.lm2`; NEEDS_MAP | P5 (строка 445): P5 · переписать; таблицы типов — P1 | M2 (строка 240) | — |
| 7 | `selfbuild/src/l2src/l2_graph_tool.lm2` | Инструмент графа. Эмиттер программы над чистым графом (`lm_graph_emit_*`, строки 35–2720) — семя L1-эмиссии переводчика… (строка 40) | predef: l2_graph_build, l2_graph_retype, libc_abi, lmx_arena, lmx_graph, lmx_graph_copy_o… (строка 40) | база: 11 (с. 17): l1src/p0.h.lm1, l1src/parser.lm1, l2src/lmx_arena.h.lm1 +8; эффективный: 12 (с. 2): l1src/p0.h.lm1, l1src/parser.lm1, l2src/lmx_arena.h.lm1 +9 | tool, graph; `src/l2src/l2_graph_tool.lm2`; NEEDS_MAP | P5 (строка 446): разделить: эмиттер → P5; дампы P0, проверка кодов, запуск — не переносить (M2, M8, M1, M5) | M5 (строка 258), M6 (строка 264) | 166, 195, 464 |
| 8 | `selfbuild/src/l2src/l2_graph_build.lm2` | Построитель чистого графа из P0-дерева: второй вход переводчика. (строка 41) | predef: libc_abi, lmx_arena, lmx_array_owned, lmx_graph, lmx_graph_copy_owned, lmx_graph_… (строка 41) | база: 10 (с. 19): l1src/p0.h.lm1, l1src/parser.lm1, l2src/lmx_arena.h.lm1 +7; эффективный: 10 (с. 19): l1src/p0.h.lm1, l1src/parser.lm1, l2src/lmx_arena.h.lm1 +7 | graph; `src/l2src/l2_graph_build.lm2`; NEEDS_MAP | нет строки в разделе 4 | M2 (строка 240), M6 (строка 264) | 186, 436, 464 |
| 9 | `selfbuild/src/l2src/l2_graph_retype.lm2` | Перевод исторической записи ссылок в текущий префиксный вид. (строка 42) | predef: libc_abi, p0, parser (строка 42) | база: 3 (с. 30): l1src/p0.h.lm1, l1src/parser.lm1, l1src/libc_abi.lm1 | types, graph; `src/l2src/l2_graph_retype.lm2`; NEEDS_MAP | нет строки в разделе 4 | — | 436, 464 |
| 10 | `selfbuild/src/l2src/l2_frontend_resolve.lm2` | Разрешение имён, путей, объявлений и значений. (строка 50) | predef: l2_application, l2_frontend_alloc, l2_frontend_context, l2_frontend_coords, l2_fr… (строка 50) | база: 10 (с. 3): l1src/p0.h.lm1, l2src/l2_application.h.lm1, l2src/l2_frontend_types.h.lm1 +7; эффективный: 10 (с. 3): l1src/p0.h.lm1, l2src/l2_application.h.lm1, l2src/l2_frontend_types.h.lm1 +7 | translator, binding, expression; `src/l2src/l2_frontend_resolve.lm2`; NEEDS_MAP | P3 (строка 409): P3 · переписать; проверить M2, M11 | M2 (строка 240), M5 (строка 258), M11 (строка 295) | — |
| 11 | `selfbuild/src/l2src/l2_frontend_context.lm2` | Контекст фронтенда, видимость и идентичность источника. (строка 51) | predef: l2_application, l2_frontend_alloc, l2_frontend_helpers, l2_frontend_values, l2_fr… (строка 51) | база: 5 (с. 3): l2src/l2_application.h.lm1, l2src/l2_frontend_helpers.h.lm1, l2src/l2_frontend_alloc.h.lm1 +2 | translator, binding, expression; `src/l2src/l2_frontend_context.lm2`; NEEDS_MAP | P3 (строка 410): P3 · переписать | M2 (строка 240) | — |
| 12 | `selfbuild/src/l2src/l2_frontend_views.lm2` | Виды пространств имён, вызываемых объектов и источников. (строка 52) | predef: l2_application, l2_frontend_alloc, l2_frontend_helpers, l2_frontend_values (строка 52) | база: 4 (с. 3): l2src/l2_application.h.lm1, l2src/l2_frontend_helpers.h.lm1, l2src/l2_frontend_alloc.h.lm1 +1; эффективный: 4 (с. 3): l2src/l2_application.h.lm1, l2src/l2_frontend_helpers.h.lm1, l2src/l2_frontend_alloc.h.lm1 +1 | translator, binding, expression; `src/l2src/l2_frontend_views.lm2`; NEEDS_MAP | P3 (строка 411): P3 · переписать | — | — |
| 13 | `selfbuild/src/l2src/l2_frontend_coords.lm2` | Координаты источника, пространство имён и схемы. (строка 53) | predef: l2_application, l2_frontend_alloc, l2_frontend_context, l2_frontend_helpers, l2_f… (строка 53) | база: 7 (с. 3): l2src/l2_application.h.lm1, l2src/l2_frontend_helpers.h.lm1, l2src/l2_frontend_alloc.h.lm1 +4 | translator, binding, expression; `src/l2src/l2_frontend_coords.lm2`; NEEDS_MAP | P3 (строка 412): P3 · переписать; M9 | M9 (строка 282) | — |
| 14 | `selfbuild/src/l2src/l2_frontend_intern.lm2` | Интернирование сигнатур и журналы директив источника. (строка 54) | predef: l2_frontend_alloc, l2_frontend_helpers, l2_frontend_resolve, l2_frontend_types, l… (строка 54) | база: 7 (с. 3): l1src/p0.h.lm1, l2src/l2_frontend_helpers.h.lm1, l2src/l2_frontend_alloc.h.lm1 +4 | translator, binding, expression; `src/l2src/l2_frontend_intern.lm2`; NEEDS_MAP | P3 (строка 413): P3 · переписать | — | — |
| 15 | `selfbuild/src/l2src/l2_receiving_source.lm2` | Приёмные объявления с деревом приёмника и аргументов; фильтр подготовленного источника. (строка 55) | predef: l2_application, l2_receiving_source_abi (строка 55) | база: 2 (с. 7): l2src/l2_application.h.lm1, l2src/l2_receiving_source_abi.h.lm1 | binding; `src/l2src/l2_receiving_source.lm2`; NEEDS_MAP | P3 (строка 414): P3 · проверить M11 | — | — |
| 16 | `selfbuild/src/l2src/l2_copy_uses.lm2` | Инвентарь использованных копий компилятора: роль 1 — исполняемое лексическое чтение; роль 2 — приёмный договор. (строка 56) | predef: — (строка 56) | база: нет | binding, translator; `src/l2src/l2_copy_uses.lm2`; NEEDS_MAP | P3 (строка 415): P3 · переписать | — | — |
| 17 | `selfbuild/src/l2src/l2_consumer_uses.lm2` | Наблюдения записанных вызовов: модель вызовов компилятора (`L2SourceSite`, `L2ConsumerCallUse`) и два эмиттера текста п… (строка 57) | predef: l2_application, l2_consumer_uses_abi; по именам: lmx_arena_refs ×6, lmx_walk_valu… (строка 57) | база: 2 (с. 3): l2src/l2_application.h.lm1, l2src/l2_consumer_uses_abi.h.lm1 | binding, types; `src/l2src/l2_consumer_uses.lm2`; NEEDS_MAP | нет строки в разделе 4 | — | 162, 464 |
| 18 | `selfbuild/src/l2src/l2_frontend_useplan.lm2` | Учёт использования: анализ приёма и владения по плану использования (`lm_compiler_use_*`, `lm_compiler_receiving_scope`… (строка 58) | predef: l2_application, l2_copy_uses, l2_frontend_alloc, l2_frontend_context, l2_frontend… (строка 58) | база: 11 (с. 3): l1src/p0.h.lm1, l2src/l2_application.h.lm1, l2src/l2_frontend_resolve.h.lm1 +8 | translator, binding, expression; `src/l2src/l2_frontend_useplan.lm2`; NEEDS_MAP | P3 (строка 416): разделить: анализ приёма → P3; каталоги и эмиттеры — не переносить (M11a, M10); владение — арена (CORE §7) | M1 (строка 232), M2 (строка 240), M11 (строка 294) | 168, 357, 464 |
| 19 | `selfbuild/src/l2src/lmx_implements.lm2` | Физическое соответствие приёма и допуск использованного интерфейса (план S8.3): совпадение по виду и типу, которые реша… (строка 59) | predef: libc_abi, lmx_arena_refs, lmx_ids, lmx_implements, lmx_implements_resolve, lmx_po… (строка 59) | база: 11 (с. 4): l2src/lmx_implements.h.lm1, l2src/lmx_range.lm1, l2src/lmx_arena_refs.h.lm1 +8; эффективный: 12 (с. 4): l2src/lmx_implements.h.lm1, l2src/lmx_types.h.lm1, l2src/lmx_range.lm1 +9 | types, binding; `src/l2src/lmx_implements.lm2`; NEEDS_MAP | P3 (строка 417): разделить: допуск приёма → P3; домен по адресу — не переносить (M3); записи ABI → `cdoor` (P1) | M3 (строка 246), M5 (строка 258), M11 (строка 298) | 170, 387, 464 |
| 20 | `selfbuild/src/l2src/l2_frontend_lower.lm2` | Понижение выражений, вызовов и инструкций фронтенда; крупнейший файл фронтенда. (строка 67) | predef: l2_application, l2_copy_uses, l2_frontend_alloc, l2_frontend_context, l2_frontend… (строка 67) | база: 12 (с. 3): l1src/p0.h.lm1, l2src/l2_application.h.lm1, l2src/l2_frontend_coords.h.lm1 +9; эффективный: 12 (с. 3): l1src/p0.h.lm1, l2src/l2_application.h.lm1, l2src/l2_frontend_coords.h.lm1 +9 | translator, binding, expression; `src/l2src/l2_frontend_lower.lm2`; NEEDS_MAP | P4 (строка 429): P4 · переписать; M2 и M5 обязательно | M1 (строка 232), M2 (строка 240), M5 (строка 258), M9 (строка 282) | — |
| 21 | `selfbuild/src/l2src/l2_frontend_values.lm2` | Значения, владение и вспомогательные функции представления. (строка 68) | predef: l2_application, l2_frontend_alloc, l2_frontend_helpers; по именам: lmx_value_owne… (строка 68) | база: 3 (с. 3): l2src/l2_application.h.lm1, l2src/l2_frontend_helpers.h.lm1, l2src/l2_frontend_alloc.h.lm1; эффективный: 3 (с. 3): l2src/l2_application.h.lm1, l2src/l2_frontend_helpers.h.lm1, l2src/l2_frontend_alloc.h.lm1 | translator, binding, expression; `src/l2src/l2_frontend_values.lm2`; NEEDS_MAP | P4 (строка 430): P4 · переписать | M1 (строка 232), M2 (строка 240) | — |
| 22 | `selfbuild/src/l2src/convert.lm2` | Таблица преобразований примитивов `primitive.convert`: 120 строк «источник → приёмник → вид (тождество, расширение, суж… (строка 76) | predef: — (строка 76) | база: нет | types, expression; `src/l2src/convert.lm2`; NEEDS_MAP | P1 (строка 382): P1 · портировать как данные `types`; имена приёмников C переписать в методы LMX | §2 (строка 228), M1 (строка 236) | 160 |
| 23 | `selfbuild/src/l2src/primitive.lm2` | Таблица примитивов `primitive.description`: классы, ячейка, числовой и целый вид, плавающий, ссылочный, непрозрачный, п… (строка 77) | predef: — (строка 77) | база: нет | types, interpreter; `src/l2src/primitive.lm2`; NEEDS_MAP | P1 (строка 383): P1 · классы и профили — `types`; имена C99 — `cdoor` | §2 (строка 228), M1 (строка 236) | 160, 318 |
| 24 | `selfbuild/src/l2src/l1_backend_text.lm2` | Писатель, текст и пути перевода L1 → C. (строка 85) | predef: l1_backend_scratch, p0 (строка 85) | база: 2 (с. 3): l1src/p0.h.lm1, l1src/l1_backend_scratch.h.lm1; эффективный: 2 (с. 3): l1src/p0.h.lm1, l1src/l1_backend_scratch.h.lm1 | l1, cdoor; `src/l2src/l1_backend_text.lm2`; NEEDS_MAP | P2 (строка 395): P2 · переписать | — | — |
| 25 | `selfbuild/src/l2src/l1_backend_state_helpers.lm2` | Состояние, типы и вспомогательные функции объявлений перевода L1 → C. (строка 86) | predef: l1_backend_scratch, l1_backend_text, p0 (строка 86) | база: 3 (с. 3): l1src/p0.h.lm1, l1src/l1_backend_scratch.h.lm1, l2src/l1_backend_text.h.lm1; эффективный: 3 (с. 3): l1src/p0.h.lm1, l1src/l1_backend_scratch.h.lm1, l2src/l1_backend_text.h.lm1 | l1, cdoor; `src/l2src/l1_backend_state_helpers.lm2`; NEEDS_MAP | P2 (строка 396): P2 · переписать после cdoor | — | — |
| 26 | `selfbuild/src/l2src/l1_backend_emit.lm2` | Выводящие функции выражений, деклараций и полей заголовков L1 → C. (строка 87) | predef: l1_backend_scratch, l1_backend_state_helpers, l1_backend_text, p0 (строка 87) | база: 4 (с. 3): l1src/p0.h.lm1, l1src/l1_backend_scratch.h.lm1, l2src/l1_backend_text.h.lm1 +1; эффективный: 4 (с. 3): l1src/p0.h.lm1, l1src/l1_backend_scratch.h.lm1, l2src/l1_backend_text.h.lm1 +1 | l1, cdoor; `src/l2src/l1_backend_emit.lm2`; NEEDS_MAP | P2 (строка 397): P2 · переписать | M2 (строка 240), M5 (строка 258) | — |
| 27 | `selfbuild/src/l2src/l1_backend_platform_posix.lm2` | Платформенные тела по умолчанию (получение рабочего каталога остаётся в заголовке цели). (строка 88) | predef: — (строка 88) | база: нет | l1, cdoor; `src/l2src/l1_backend_platform_posix.lm2`; NEEDS_MAP | P2 (строка 398): P2 · переписать | — | — |
| 28 | `selfbuild/src/l2src/l1_backend_platform_win.lm2` | Платформенные тела Windows; собственные заголовки владеют ABI. (строка 89) | predef: —; по именам: l1_backend_platform_posix ×3 (строка 89) | база: нет | l1, cdoor; `src/l2src/l1_backend_platform_win.lm2`; NEEDS_MAP | P2 (строка 399): P2 · частично в черновике | — | — |
| 29 | `selfbuild/src/l2src/l2_libc.lm2` | Тела двух доступов к потокам libc; декларации остаются без тела. (строка 97) | predef: — (строка 97) | база: нет | cdoor; `src/l2src/l2_libc.lm2`; NEEDS_MAP | P1 (строка 384): P1 · переписать как записи C-интерфейса | — | — |
| 30 | `selfbuild/src/l2src/l2_machine_types.lm2` | Общие контракты результатов машинных выражений C99 через интернер типов. (строка 98) | predef: l2_machine_types_abi, p0 (строка 98) | база: 2 (с. 4): l1src/p0.h.lm1, l2src/l2_machine_types_abi.h.lm1 | types, cdoor; `src/l2src/l2_machine_types.lm2`; NEEDS_MAP | P1 (строка 385): P1 · переписать | — | — |
| 31 | `selfbuild/src/l2src/l2_driver.lm2` | Драйвер наблюдений старого ядра: проверка форм графа, зонды диспетчеризации и остановки, проверка имён по кодам (`ids_c… (строка 106) | predef: l2_driver_state_decl, lmx, lmx_arena, lmx_arena_refs, lmx_array_ref_owned, lmx_ca… (строка 106) | база: 14 (с. 4): l2src/lmx.h.lm1, l2src/lmx_primitive.h.lm1, l2src/l2_driver_state_decl.lm1 +11 | tool, translator; `src/l2src/l2_driver.lm2`; NEEDS_MAP | нет строки в разделе 4 | M3 (строка 246), M5 (строка 258) | 164, 452, 464 |
| 32 | `selfbuild/tools/build.lm2` | Рецепт программ, которые строит и запускает lmxtool: трансляция L2, трансляция L1, строгая сборка C, связывание. (строка 107) | predef: —; по именам: lmx_walk_values ×112, lmx_implements ×71, lmx_thread ×44 (строка 107) | база: нет | нет записи | P6 (строка 456): P6 · переписать; печать деклараций — M10 | M2 (строка 240), M6 (строка 264) | 102, 186, 436, 464 |
| 33 | `selfbuild/tools/lmxtool_methods.lm2` | Нативный модуль методов прежнего инструмента: сборка и проверки. (строка 108) | predef: — (строка 108) | база: нет | нет записи | P6 (строка 457): P6 · переписать | — | — |
| 34 | `selfbuild/tools/lmxtool.lm2` | Корень сообщения: вызывает нативный модуль методов. (строка 109) | predef: lmxtool_methods (строка 109) | база: 1 (с. 3): l2src/lmxtool_methods.lm1 | нет записи | P6 (строка 458): P6 · заменить корнем сообщения | — | — |
| 35 | `selfbuild/tools/l2trans.lm2` | Фронтенд, размещённый в рантайме (маршрут 331): командная строка `lm_compiler_cli_main`. (строка 110) | predef: l2_frontend_host; по именам: l2_frontend_graph ×1 (строка 110) | база: 1 (с. 9): l2src/l2_frontend_host.lm1 | нет записи | P6 (строка 459): P6 · заменить командой `sys\compile` | — | 452 |
| 36 | `selfbuild/tools/graph_trans.lm2` | Инструмент графа: P0-парсер, построитель и интерпретатор над ним. (строка 111) | predef: l2_graph_build, l2_graph_retype, l2_graph_tool (строка 111) | база: 3 (с. 7): l2src/l2_graph_build.lm1, l2src/l2_graph_retype.lm1, l2src/l2_graph_tool.lm1 | нет записи | P6 (строка 460): P6 · переписать или не переносить | — | — |

## 5. Компоненты этапа 3 и модули черновика на HEAD

| Компонент | Файл `kernel/<компонент>.lm2` в HEAD | Записей журнала с этим компонентом (из 31) |
|---|---|---:|
| translator | нет | 16 |
| binding | нет | 18 |
| expression | нет | 15 |
| types | есть | 6 |
| l1 | нет | 5 |
| cdoor | нет | 7 |
| tool | нет | 2 |
| interpreter | нет | 1 |
| graph | есть | 3 |

## 6. Что уже записано в design/stage-3-translator/

| Документ | Заголовок (строка 1) | Вступление (строка) | Старые модули, названные по имени (строки) |
|---|---|---|---|
| `P1-TYPES.md` | # P1: таблица преобразований и примитивы (`types`) — проект до кода | 3: **Статус.** Проект без кода, 8 декабря 2026, для одобрения Opus до написания кода. Поручение Opus: этап 3, фаза P1 (пробел типов черновика). Опись: [… | `convert.lm2` (строки 9, 14); `primitive.lm2` (строки 13, 15, 29, 65, 76) |
| `BUILDER-CASES.md` | # Квадратные скобки: приёмочные случаи времени компиляции (проект, без кода) | 3: **Статус.** Перенесено из design/stage-2-parser в design/stage-3-translator 8 декабря 2026 как приёмочные случаи времени компиляции: индексы, срезы и… | нет имён модулей |
| `COMPILE-REFUSALS.md` | # Stage 3: compile-time refusals moved from the parser (8 Dec 2026) | 3: This is the test list for the translator's semantic analysis (stage 3). Each entry is a refusal that the parser no longer makes: the parser gives a t… | нет имён модулей |
| `SQUARES.md` | # Квадратные скобки при компиляции: заметки этапа 3 | 3: **Статус.** Заметки Sonnet, 8 декабря 2026, не норма: правила, выведенные при реализации построителя на этапе 2 | нет имён модулей |
| `INVENTORY.md` | опись прежнего ядра | — | все 36 строк раздела 1 (строки 34–111) |

## 7. Расхождения, видимые по фактам

- Эффективный источник отличается от базы у 16 из 31 файлов с записью журнала: l2_frontend_graph.lm2, l2_frontend_core.lm2, l2_frontend_emit.lm2, l2_frontend_helpers.lm2, l2_frontend_alloc.lm2, l2_frontend_types.lm2, l2_graph_tool.lm2, l2_graph_build.lm2, l2_frontend_resolve.lm2, l2_frontend_views.lm2, lmx_implements.lm2, l2_frontend_lower.lm2, l2_frontend_values.lm2, l1_backend_text.lm2, l1_backend_state_helpers.lm2, l1_backend_emit.lm2.
- Журнал: `mapping_state` = `NEEDS_MAP` у 31 из 31 записей; `draft_apis` не пуст у 0 из 31.
- Инструменты `selfbuild/tools/` (5 файлов) в журнале не записаны; его `scope` говорит, что build tools tracked separately.
- `selfbuild/src/l2src/` в HEAD: 76 отслеживаемых файлов; INVENTORY (раздел 0, строка 7) называет 76.
- `src/` в HEAD содержит только: src/README.md.
- `lmx-dev/kernel-draft/kernel/` в HEAD: 50 файлов. Файлов с точными именами для компонентов translator, binding, expression, l1, cdoor, tool, interpreter в нём нет (раздел 5).
- INVENTORY (раздел 0, строка 7) называет `selfbuild/src/l2src/` полным прежним ядром; журнал называет эффективным набор после оверлея. Оба набора показаны в таблице A.

## 8. Источники

- `design/stage-3-translator/INVENTORY.md`: раздел 0 (строки 5–12), раздел 1 (строки 34–111), раздел 2 (строки 226–300), раздел 4 (строки 372–466).
- `lmx-dev/kernel-draft/module-ledger.json`: поля `scope`, `mapping_meaning`, `status_meaning`, записи модулей.
- `AGENTS.md`: строка 5.
- Документы раздела 6: по строкам, указанным в таблице.
