# L1.4: боковые копии по шагам сборки (SPEC-L1-4)

Sonnet, 1 декабря 2026, слиты с этапом 2 pf04; 2 декабря пересобраны поверх s5 после ARRAY-ELEMENT-ROW (`e1e68fdd0`).

Копии лежат здесь, а не в `dev/pointer_forms/sonnet/s5`, пока Opus не назовёт сборку: сборка pf08a идёт без них, чтобы отказ одной
не скрыл другую. Все файлы `build.lm2` — трёхсторонние слияния над `dev/pointer_forms/sonnet/s5/tools/build.lm2` на `e1e68fdd0`
(база — s5 на `3f7d2c4b0`); `lmx_types.lm2` — слияние над s5 копией `lmx_types.lm2`.

## Два шага сборки (как L1.2, `LW_FE0`)

1. **Сборка A — `step1/`**: фронтенд. `l2_frontend_core/lower/emit.lm2` и `tools/build.lm2` (имена трёх модулей фронтенда). Проекция
   таблицы `primitive.convert` в профиль ядра (`lm_compiler_emit_profile_convert`, режим `--primitive-profile`) и статусный канал
   машинной функции (SPEC-L1-4 раздел 5: `throws:` у машинной функции, подпись `... @T: l2_out_result) int`). Накладывается поверх
   s5. Ядро в этой сборке прежнее; старый фронтенд читает `convert.lm2` и ничего больше не выпускает.
2. **Сборка B — `step1/` и `step2/` вместе, фронтенд принят из A**: поиск пары в ядре и модуль преобразователей.
   - `step2/src/l2src/convert_impl.lm2` — новый файл (71 тело, порождено `dev/leaf_writer/sonnet/convert/make_convert_impl.py`);
     запись в `NEW-FILES.txt` корня наложения.
   - `step2/src/l2src/lmx_types.lm2` — `lmx_types_convert_find(from_desc, to_desc, @ entry)`: 0 и адрес переходника
     `int (const void* source, void* destination)`; 1 — нет пары, `forbidden`, нет тела. Таблица пар по номерам канонических строк,
     один раз в контексте типов.
   - `step2/src/l2src/lmx_graph.lm2` — `lmx_graph_admit_convert(place, held, source, value)`: единственная функция допуска значения
     другой строки (SPEC-L1-4 часть 4). Зовётся из `lmx_graph_leaf_store_in`, общего тела записи в лист (интерпретатор, обходчик,
     выпущенный native L2 — все через неё), вместо прежнего "throw `convert` до таблицы". Имя SPEC `lmx_graph_admit_primitive` занято
     проверкой выбора по data (`(g, data, index)`), поэтому новая зовётся иначе.
   - `step2/tools/build.lm2` — `bld_primitive_profile(..., with_convert)`: ядро получает `convert.lm2` и `convert_impl.lm2` частями
     профиля, сборка самого фронтенда — нет (её профиль без входов); модуль `convert_impl` строится перед `lmx_checks`, то есть до
     всех модулей, которые подключают профиль (`lmx_language_words`, `lmx_types`, `lmx_graph`); заголовок `convert_impl.h.lm1`
     подключается адаптерами профиля, `convert_impl.lm1` — носителем драйвера; `fnptr: LmxConvertEntry` в тексте `lmx.h`.

Часть 5 (эмиттер): выпущенный native L2 графового инструмента пишет в лист через те же функции ядра
(`lmx_graph_store_path_scalar`, `lmx_graph_place_store_scalar`, `lmx_graph_scalar_store_cell`), которые приходят к
`lmx_graph_leaf_store_in`; отдельной правки `l2_graph_tool.lm2` для приёма значения другой строки не нужно. Транслятор уже
вставляет вызов преобразователя на ребре присваивания в программах L2 сам.

## Что не проверено

Ничего из этого не транслировалось и не собиралось: pf08a идёт без переводчиков. Первое, что проверит сборка A — перевод
`l2_frontend_core.lm2` (раньше не проверялся: «memory reaper»), затем B — перевод `convert_impl.lm2` принятым фронтендом и порядок
модулей в рецепте.

## Контроли

- `controls/` — контроли переводчика (статусный канал машинной функции), `run_status.py`.
- Контроли Sonnet `write_path` (34 строки): ожидания не меняются; пара в таблице проходит, остальные — throw `convert`.
