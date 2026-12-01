# L1.3: лист `int` и `c.X` — части Sonnet (код, не собирался и не запускался)

30 ноября 2026. Спецификация — `dev/leaf_writer/opus/SPEC-L1-3.md` (13bfebfe8, 08609c850), ревью Fable 20. Основа —
копии файлов `dev/leaf_writer/opus/l1/tree1c` (коммит `5d57ae909`, без правок), правки — следующими коммитами.

## Построитель (раздел 2): `src/l2src/l2_graph_build.lm2`

- Одна точка выбора: голова с описанием строки (`lmx_graph_row_description` — строка каталога, включая `int`, или
  `c.X` написания таблицы) строит лист (`lm_graph_build_leaf`); иначе `lm_graph_build_place`, который знает только
  объявления ссылки `@`. `c.X` не из таблицы описания не имеет и идёт прежним путём (дверь C).
- `lm_graph_former_head` и `lm_graph_build_typed_place` удалены; из `lm_graph_build_place` убраны ветви `int`.
- `lm_graph_own_field`: своё поле именованного блока — вид 10 (как и ссылки 5, 6, 8, 9); прежние виды 1 и 3 мест
  больше не строятся.
- Следствия правила, не прежнего пути: `int: x 3000000000` отклоняется построением (вне строки), `int: x 3U` и
  `int: c 'a'` строят лист (литерал принимает строка).
- Атомы кода и ячейки выражений (`:717`, литералы `:1387`, `:1394`, `:1477` дерева) не менялись: класс E.
- Проверено: `check_dedent.py` — 0; `l2_check.sh` по стадии `lw12k` — `ok l2_graph_build`.

## `c.X` (раздел 3): эмиттер профиля, `lmx_types`, голова листа в `lmx_graph`

- Эмиттер профиля (`l2_frontend_emit.lm2`, `lm_compiler_emit_profile_full`): в заголовке `LMX_SCALAR_FULL<row>` для
  строки с физическим доступом — 1 для плавающей строки и диапазона вида `C99-…`, для `A..B` — выражение C по знаку
  типа (беззнаковый: 0 и наибольшее; знаковый: границы по `sizeof` и `CHAR_BIT`); в теле
  `lmx_primitive_profile_full(row)` отвечает этим числом, 1 для `opaque`, 0 для прочих без доступа.
- `lmx_types`: описания `c.X` делаются вместе с описаниями строк (`lmx_types_bootstrap_doors`): имя `c.X` (поле 0),
  размер и выравнивание первой полной строки в порядке профиля, каноническое описание полных строк написания, эта
  строка (поле 4) и её данные; и описание отсутствия над ним. Таблицы `c_descriptions`, `c_uninit` в `LmxTypes`;
  `lmx_types_c_description(arena, name)` (экспорт); `lmx_types_row_of` и `lmx_types_uninit_description` принимают и
  описания `c.X`. Дефект таблицы (нет полной строки или у полных разные канонические описания) — сообщение в stderr с
  именем `c.X`, семейство не создаётся (согласовано Opus).
- Строки написания берутся по `lmx_primitive_profile_c_names` (строки с одним именем `c.X`).
- `lmx_graph_row_description` отвечает и на `c.X` таблицы; слово листа (`lmx_graph_leaf_word`, C-литерал, печать) —
  имя описания (поле 0; у отсутствия — описания под ним, поле 6), а не слово канонической строки.
  `lmx_graph_row_word` удалён.
- `tools/build.lm2`: поля `LmxTypes`, прототип и экспорт `lmx_types_c_description` (`types_names` 23 → 24).
- Проверено: `check_dedent.py` — 0; эмиттер — полный список `--machine` сборки по стадии `lw12k`, `ok`; `lmx_types`
  и `lmx_graph` — `l2_check.sh` по копии стадии с новыми объявлениями в заголовках, `ok`. Порождённый профиль не
  собирался.

## Вычисленное целое — значение (поручение Opus, Fable 19.2)

- `lmx_graph_leaf_store_int(c.LmxGraph@: g; @: place; int: number) int` (экспорт, `graph_names` 128 → 129): строит
  `NUMBER` `int` (`lmx_walk_value_load`) и пишет его `lmx_graph_leaf_store`: место своей строки копирует, прочее —
  `convert`. Арена-вариант не добавлен: обходчик пишет свои значения через `lmx_graph_leaf_store_in`.

## Ядро: `src/l2src/lmx_graph.lm2` (раздел 4, каталог `SITES-A`)

- Два новых экспорта. `lmx_graph_target_kind(g, address)`: 1 для ячейки `int` и для листа (со значением или без) строки
  с кодом ядра `INT`, иначе вид графа. `lmx_graph_int_value(g, address, out)`: число ячейки `int` или листа со
  значением, иначе 1.
- Ссылки на `int` идут по ним: `lmx_graph_ref_int`, `lmx_graph_int_ref_of`, `lmx_graph_reference_payload`,
  `lmx_graph_reference_target`, `lmx_graph_deref_int`; места `int` — `lmx_graph_place_cell`, `lmx_graph_place_ready`,
  `lmx_graph_read_int` (лист без значения — 2); ноль по умолчанию в `lmx_graph_declaration_view`.
- Удалены `lmx_graph_uninit_int`, `lmx_graph_assign_int`, `lmx_graph_uninit_int_at`: вид 3 ядро не производит и не
  разбирает. `lmx_graph_value_int` — только ячейки (вида 10 в нём нет).
- Печать: ветви именованной ячейки `int` и вида 3 удалены; лист печатается формой своей строки, ячейка `int` — атом
  (одно число). Следствие: именованная ячейка `int`, если какой-то путь ещё её делает, напечатается без имени; в
  `lmx_graph_run` такие пути — `lmx_graph_tail_place`, `lmx_graph_merge_literal_put`, `lmx_graph_form_record`.
- Экспорт `graph_names` — 128 (замены на местах удалённых).
- Не сделано здесь: эмиттер `l2_graph_tool.lm2` ещё зовёт `lmx_graph_assign_int` (`:1973`, `:2305`) — часть 4;
  самотесты, зовущие удалённые входы, — часть 5.
- Проверено: `check_dedent.py` — 0; перевод с полным списком экспортов по копии стадии — `ok`. Не собиралось.
