# L1.2: лист — запись с префиксом; писатель, восстановитель, построитель (кроме `int`)

Opus, 30 ноября 2026. Дизайн — `dev/leaf_writer/opus/DESIGN-LEAF-WRITER.md`, черновик 4 (`202dee31c`), разделы 3–5;
порядок — `PLAN-L1.md`; ревью Fable, разделы 7–16. Основа — L1.1a и L1.1b (описания строк: поля 0 имя, 1 `size`,
2 `align`, 3 каноническое, 4 номер строки, 5 строка профиля; описание отсутствия — 7 полей, поле 6 — строка).
Исполнители: ядро (части 1–5) — Sonnet; места чтения (часть 6) — helper и haiku по таблице мест; сборка, счётчик и
приёмка — Opus. Условие Fable (раздел 9): исключение `int` живёт в одном месте — в выборе построителя; писатель,
восстановитель и перенесённые читатели не проверяют ни `int`, ни имя строки, ни код типа ядра.

## 1. Запись листа (арена; `lmx_pool.lm2`, `lmx_arena.lm2`, текст заголовка в `tools/build.lm2`)

- Новый код `LMX_TYPE_LEAF` — дописывается в конец `LmxType` (так растёт перечень, номера прежних кодов не
  меняются) и входит в `lmx_types_fixed`.
- `lmx_arena_take_leaf(c.LmxArena@: arena; c.Lmx@: description) @` — адрес значения новой записи: пул
  типизированных записей с `pool\type_ref` = описание, `pool\kind` = `LMX_KIND_PRIMITIVE`, `pool\type` =
  `LMX_TYPE_LEAF`; пул ищется среди пулов арены по описанию, как `lmx_pool_take_array_record`; размер и выравнивание —
  поля 1 и 2 описания. Шаг записи — `pad + sizeof(@) + size`, округлённый до `max(align, sizeof(@))`;
  `pad = (align - sizeof(@) % align) % align` при `align > sizeof(@)`, иначе 0 (`flong`: 8 + 8 + 16 = 32).
  Полезная часть выровнена по `align`; TypeRef лежит в `sizeof(@)` байтах прямо перед адресом значения для любой
  записи, и при `size` = 0 тоже: запись описания отсутствия — только TypeRef, адрес значения — сразу за ним.
- `lmx_pool_record_payload` и `lmx_pool_take_n` считают адрес значения как `first + pad + sizeof(@)`; добивка
  хранится в пуле (поле или вычисление из `stride`, `size`, `align`) — не в записи.
- Блок пула выделяется с выравниванием `max(align, 16)` (`calloc` на этой платформе даёт 16; больше 16 в таблице нет —
  проверить и отказать при большем).

## 2. Вид (`lmx_checks.lm2:38-54`)

`lmx_l3_type`: пул с `type` = `LMX_TYPE_LEAF` — вид 10, "запись с префиксом". Других видов для листа нет; есть ли
значение, говорит описание из префикса (7 полей — отсутствие).

## 3. Писатель (`lmx_graph.lm2`)

- `lmx_graph_leaf_write(c.LmxGraph@: g; c.Lmx@: description; c.LmxScalarLiteral@: literal; @@: out) int`:
  `description` — описание строки; без литерала — запись описания отсутствия над ним
  (`lmx_types_uninit_description`); с литералом — `lmx_primitive_profile_admit_row(row, literal)`, затем
  `abi\receive(value, literal)` (`row` — `lmx_types_row_of`, `abi` — `lmx_primitive_profile_scalar(row)`). Ответы: 0;
  1 — вне диапазона (допуск или `receive`); 2 — литерал этого вида строке не подходит; 3 — без памяти. Запись,
  отказанная допуском или `receive`, не публикуется (откат арены по метке, как при отказе построения).
- `lmx_graph_leaf_store(c.LmxGraph@: g; @: place; c.LmxWalkValue@: value) int` — запись по пути в существующий
  лист: место — запись описания отсутствия → 4; значение — того же канонического описания (поле 3 обоих) →
  `abi\copy` `size` байт в полезную часть места, TypeRef места не меняется; литерал (`LmxScalarLiteral`) — отдельный
  вход `lmx_graph_leaf_store_literal` с допуском и `receive` строки места; иначе — неявный throw `convert`
  (`LMX_WALK_THROWN + LMX_WALK_NAME_CONVERT`; таблица конвертации — шаг L1.4, до него пары нет).

## 4. Восстановитель (`lmx_graph.lm2`)

`lmx_graph_leaf_read(c.LmxGraph@: g; @: value; c.LmxWalkValue@: out) int`: TypeRef — `sizeof(@)` байт перед
`value`; описание отсутствия (7 полей) — `out` без значения, тип — описание отсутствия; иначе `out` — значение строки:
`kind` NUMBER, `type` — код типа ядра строки (`lmx_primitive_profile_scalar_type(row)`: `int`, `char`,
`unsigned`, `size_t` получают свой код, прочие — `LMX_TYPE_FOREIGN`), `scalar_abi` — ABI строки, `source_type` —
описание, `ref` — `value`; число для кода ядра — `lmx_walk_value_load` из полезной части. Размер — поле 1 описания;
ни пул, ни интервал адреса, ни таблица не читаются (Fable 10).

## 5. Построитель (`l2_graph_build.lm2`)

`lm_graph_build_leaf(g, fr, head, @ out)`: голова — строка профиля (`lmx_graph_primitive_receiver`, без `c.*`);
правой части нет — писатель без литерала; один атом-литерал — `lmx_graph_number_read`/`lmx_graph_char_read` отдают
`LmxScalarLiteral` (числа со знаком `-` — один атом), затем писатель с литералом; ответ 1 — отказ построения 2;
иное содержимое — 0 и `out` 0 (Structure по голове). Имя места — `lmx_graph_name_address` по адресу значения, как
сегодня. Выбор в `l2_graph_build.lm2:1373-1385` — единственное место исключения: голова `int`, голова `@` и голова
`c.*` идут прежним путём (`lm_graph_build_typed_place`, `lm_graph_build_place`); прочие строки — `lm_graph_build_leaf`.
`c.*` переходит в L1.3 по правилу Fable 16.

## 6. Места чтения (helper и haiku, по таблице мест)

Каждое место, которое сегодня узнаёт скалярную ячейку (`lmx_graph_scalar_pool`, 32 места `lmx_graph_run.lm2`) или
записанную Structure готового объявления, узнаёт вид 10 и зовёт восстановитель или писатель: чтение по пути
(`lmx_graph_step`, `lmx_graph_binding_*`, `lmx_graph_place_cell`), запись по пути (`lmx_graph_receiving_place`,
`lmx_graph_replace_leaf`, `lmx_graph_leaf_store`), заполнение кадра (обходчик), печать (`lmx_graph_dump_typed`:
`abi\text` строки, объявление без значения — `T: x`), `sys\typeof` (описание из префикса), копия (новая запись того
же описания и `copy`), эмиттер (`l2_graph_tool.lm2`: тот же восстановитель в выпущенном коде интерпретатора; для
выпущенного нативного L2 — прямой доступ к полезной части как к C-типу строки, без проверок).

## 7. Проверки до сборки и критерий

- Самопроверка `graph_leaf_rows`: запись и чтение листа каждой строки (литерал на границе, `text` назад), запись без
  значения, `leaf_store` того же описания и отказ 4 для отсутствия, `flong` — адрес значения кратен 16.
- Список строк набора, где pwn06 печатает `LW-RECORD`/`LW-LEAF` строки не `int` (`dev/leaf_writer/opus/counter6/lists`),
  с исходом по норме — до прогона (Opus). Прочие строки набора равны базе `pwc02`.
- Контроли Sonnet `print` и `frame_read` для строк не `int` — как ожидалось.
