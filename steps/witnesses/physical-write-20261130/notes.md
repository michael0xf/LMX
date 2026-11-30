# §21.18, второй дизайн: запись в чистый граф и физическая запись без проверки модификаторов — расписка

Пункт плана — [§21.18](../../../next_core_tasks_v3.md). Дизайн — `dev/physical_write/opus/DESIGN-PHYSICAL-WRITE-2.md`,
черновик 5 с долгами (`ab3e891af`). Ревью Fable — `dev/physical_write/fable/REVIEW-DESIGN-PHYSICAL-WRITE.md`, разделы
9.14–9.21 (`c57c0190d`); первый дизайн отозван (`FABLE-OPUS-PW-STOP-20261130-01`). Ресурсы — Opus по слову автора
(`opus-manages-memory`, `FABLE-OPUS-RESOURCES-AUTHOR-20261130-01`). Исполнители: дизайн, счётчики, код, сборки — opus;
контроли и контроль видимости — Sonnet (`dev/physical_write/sonnet/controls2`).

## Норма

Книга, `docs/spec/LMX_semantics.ru.md#receiver-replacement`, `#assign-known`, `#structure-index`; названия автора:
- `x := v` — запись переменной кадра, в граф не публикуется;
- `S\x := v` — запись в чистый граф: поле получает значение;
- `S[n] := v` — физическая запись по правилам массива: значение ложится в ячейку как есть.

Присваивание не меняет тип места; тип служит сверке `satisfies` (транслятор, интерпретатор, нативный L3; нативный L2 не
сверяет). Запись в чистый граф и физическая запись модификаторы прежнего объявления, `const` и `immutable` в том числе,
не проверяют. Правая часть `:=` в роли CODE — Expression, её чтение решает содержимое группы: одно полное выражение
даёт значение, материал DATA (объявления) остаётся Structure.

## Что сделано

Генератор — `dev/physical_write/opus/kernel2/make_pw2.py`, патч — `tree/pw2.patch` (`e4f2cc39…`), над опубликованной
базой `17ef30dab`. Ядро `lmx_graph_run.lm2` (`29b6587d…`), `lmx_graph.lm2` (`8a65564f…`), обходчик
`lmx_walk_values.lm2` (`b73b3390…`), эмиттер `l2_graph_tool.lm2` (`42ad6f76…`), построитель `l2_graph_build.lm2`
(`b54fcc47…`, комментарий), `tools/build.lm2` (`34da1f10…`), самопроверки `graph_fn_data_typed.lm2` (`67609594…`),
`graph_scalar_working.lm2` (`1e8b18ea…`); `inputs.sha256` `88e177cb…`.
1. **Барьер неизменяемости** (2.1): `lmx_graph_write_element` — проверки адреса и запись элемента;
   `lmx_graph_write_slot` — барьер, затем `lmx_graph_write_element`. Запись в чистый граф (`lmx_graph_replace_leaf`) и
   физическая запись (`lmx_graph_index_write_parts`) идут без барьера; публикация построенного поля сохраняет барьер.
2. **Скалярная запись в чистый граф** (2.2): `lmx_walk_value_prepare_scalar_place` и `lmx_walk_value_store_place` с
   параметром `barrier`, прежние функции обходчика — обёртки с барьером; `lmx_graph_scalar_store_place`; свежая ячейка
   записи в чистый граф остаётся типа прежней ячейки, отметка `immutable` при ней, и пишется без барьера.
3. **Правая часть `:=`** (2.3): выбор контракта 2 по виду места снят в общей ветви голого имени и пути (interp и
   эмиттер); `lmx_graph_group_expression`: группа, чьё единственное поле — форма объявления
   (`lmx_graph_declaration_place_name`), выражением не является. Физическая запись читает правую часть как на базе.
4. **Тип места** (2.4): `lmx_graph_place_type` — запись, которую выбирает `lmx_graph_binding_leaf`, вид по основе её
   полного типа; `lmx_graph_int_typed`, `lmx_graph_reference_holding_typed` делают новую запись полного типа места, с
   отметкой `immutable`; проверяемый и нативный маршруты пути.
5. **Экспорт:** две точки входа обходчика экспортируются — `walk_value_names` растёт с 200 до 202 (`tools/build.lm2`,
   три правки); сборка идёт с build-self (`to_fable2_fast_build.md:47`). Прочие списки не меняются.
6. **Самопроверки:** `graph_fn_data_typed:368` — физическая запись в неизменяемый узел отвечает 0, слот держит
   `target`, нативный вход прежний; `graph_scalar_working:437` — `Protected` отвечает 0, слот 0 — свежая ячейка типа
   `-FOREIGN` с байтами y, `immutable_x` и его контекст прежние.

## Счётчики на базе

- **pwn03c** (`dev/physical_write/opus/counter3/lists/OUTCOMES-pwn03c.md`, `7549fb8bb`): барьеры достигают только две
  самопроверки; места с отметкой `immutable` — только как сам элемент; контракт 2 с написанной группой — строки
  `received_assignment_snapshots` и `received_structure_values`.
- **pwn04** (`dev/physical_write/opus/counter4/lists/OUTCOMES-pwn04.md`, `a29c99591`): ни одна строка не читает
  группу-объявление как выражение.
- Оба прогона: 665 вердиктов равны базе, самопроверки 17/0.

## Кандидат `pwc02`

Сборка — `dev/physical_write/opus/kernel2/pw2_build.sh pwc02` (рецепт `pwk01`), цепочка — `run_pwc2.sh`
(`build2/opus-pw/chain-pwc02.out`), 12:47–13:30, каждый шаг 0:
- build-self: инструмент `4db0e73e…`; среда с принятым frontend: `driver.o` `43ac9413…`; frontend host `8e1b0fb6…`;
  среда с хостовым frontend равна первой; Graph `9641a9f7…`.
- `pwc01` (без роста списка) остановлен на build-runtime: нет прототипов двух новых функций обходчика; квитанции
  сохранены (`build2/opus-s2/pwc01`).

## Набор графа (665 строк; опубликованные списки, сравнение с s2k04)

167 + 166 + 166 + 166; побайтно равны 663. Отличаются ровно две строки, обе остаются FAIL (Fable 9.19):
- `received_assignment_snapshots`: `node\held := (k)` даёт int 8, сверка ссылки отвечает 4 на `Literal()`
  (interp `ans4`, native и forced `stop`);
- `received_structure_values`: голое `held := (int: q touch())` — Structure, как на базе; `data\held := (missing_path)`
  отвечает 3; `Own()` отвечает 3 (interp `ans3`, native и forced `stop`).
Обе программы уходят в перевод тестов: их ожидания закрепляют выбор по принимающему месту.

## Самопроверки ядра

`build2/opus-pw/pwc02-selftests.out`: SUITE 17 rows, 0 failures — с двумя переписанными утверждениями.

## Контроли и контроль видимости (Sonnet)

- 25 контролей (`controls2/EXPECTED.tsv`, принят Fable в 9.18): 25 из 25 как ожидалось
  (`controls2/candidate-pwc02/RESULTS.md`, `7b302a87…`); `name_group`, `method_group`, `path_group` — 42; индексные
  строки как на базе; `D\const\x := 7` и `D\immutable\x := 7` — записи из трёх строк до среза шага пути.
- Контроль видимости (`controls2/visibility/candidate-pwc02/RESULTS.md`, `da5bfc68…`): поздний сосед — `run 3` при
  ожидании 7 (долг "видимость при вызове", вне среза), ранний — 7, форма письма — отказ (`D:` в корне — вызов).

## Долги

Раздел 5 дизайна: транслятор (сверка пары при трансляции); шаг пути по норме — следующий дизайн; имена при исполнении;
служебные записи в записанных структурах; читатель группы `(5)`; иные примитивы — одна запись по объявленному типу;
вид места с отметкой `immutable` у прочих читателей `lmx_graph_kind`; видимость при вызове; групповое присваивание;
ресиверы `sys\changeParent`, `sys\moveStruct` (план).
