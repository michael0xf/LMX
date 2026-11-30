# L1.2, часть 6: места чтения в `lmx_graph_run.lm2` (код helper, не собирался и не запускался)

30 ноября 2026. Спецификация — `dev/leaf_writer/opus/SPEC-L1-2.md` (`dcfb0ace4`), часть 6; ядро —
`dev/leaf_writer/sonnet/l1_2/` (e84bd56c4), его NOTES.md. База: `dev/leaf_writer/opus/l1/tree1b/src/l2src/lmx_graph_run.lm2`
(в `dev/leaf_writer/sonnet/l1_2/src/` файла нет — проверено). Вызовов `lmx_graph_scalar_pool` в базе 32
(не считая объявления и `end:`) — все 32 пройдены. Кода вызовов новых функций ядра: `c.lmx_graph_leaf_walk_value` ×3,
`c.lmx_graph_leaf_read` ×2, `c.lmx_graph_leaf_store` ×4. Ничего не собиралось и не запускалось (Opus строит).

## Переименование (требует подтверждения Opus)

В tree1b `lmx_graph_run.lm2:2136` уже была функция `lmx_graph_leaf_store(g; owner; slot; cell)` —
без проверки пути записи L2 («тот же лист и имя, затем store без теста», вызывают
`lmx_graph_path_reference_store` и `lmx_graph_path_int_store`). Она столкнулась бы с ядром
Sonnet `lmx_graph_leaf_store(g; place; value)`. Переименована в **`lmx_graph_slot_leaf_store`**
(определение 2186, `end:` 2192, вызовы 2221 и 2258, упоминание в комментарии 2247). Семантика не
тронута — это int-путь L1.1, его поглощает L1.3 (правило 5); имя выбрано по смыслу («slot store»
из её же комментария). Если у переименования есть владелец или другое agreed имя — вернуть.

## Изменённые функции (старые строки tree1b → новые здесь; правило)

| Функция | старая | новая | правило | что сделано |
|---|---|---|---|---|
| lmx_graph_scalar_snapshot | 67 | 69-72 | 1 | вид 10 → `leaf_walk_value`; проверка `out = 0` вынесена вперёд |
| lmx_graph_work_scalar_contract | 110 | 116-127 | 1 (только тип) | ABI листа — `leaf_read` + `lmx_primitive_profile_scalar` строки описания; сравнение указателей ABI с ожидаемым Value |
| lmx_graph_work_snapshot | 288/294 | 334-341 | 1 | вид 10: `leaf_walk_value` в Value строки; `row\cell` = запись; `loaded \| 1` |
| lmx_graph_work_load | 478 | 516-521 | 1 | листовая ячейка: снимок жив, пока `current\ref` = запись; иначе 4 |
| lmx_graph_data_cell | 517 | 549 | 1 | запись листа — своё хранилище, возвращается как ячейка |
| lmx_graph_data_twice | 533 | 566 | 1 | вид 10 в перечне мест данных |
| lmx_graph_work_local_declared | 635 | 668 | 1 | вид 10 добавлен (рядом с own_kind 10 = массив TypeRef — разные проверки, обе допустимы) |
| lmx_graph_named_int | 1650 | 1683-1687 | 1 | листовая ячейка читается `c.lmx_graph_value_int` (строгое чтение ядра; см. «Неуверенные места» 1) |
| lmx_graph_operand_read | 1694 | 1740-1743 | 1 | запись листа проходит как ячейка значения |
| lmx_graph_place_name | 1763 | 1811 | 2 | вид 10 — допустимое назначение |
| lmx_graph_place_site | 1794 | 1842 | 2 | то же (рядом с required = 10 массива) |
| lmx_graph_place_supplied | 1826 | 1874 | 1 | вид 10 в признаке объявления с фактическим |
| lmx_graph_scalar_store_place | 1945 | 1994-2000 | 3 | запись в вид 10 → `leaf_store`, ответ передаётся; покрывает `lmx_graph_scalar_store_cell`, `lmx_graph_place_store_scalar`, branch mode!=0 в eval_assignment |
| lmx_graph_known_place | 2016 | 2071 | 2 | вид 10 — известное назначение; ветка 2018 (write_exact_blocked) не тронута — пул 0 |
| lmx_graph_leaf_store (4-арг) | 2136-2208 | 2186-2258 | — | переименование, см. выше |
| lmx_graph_store_path_scalar | 2217 | 2270-2273 | 3 | вид 10 → `leaf_store` в существующую запись (замены фрагмента нет) |
| lmx_graph_eval_assignment (путь) | 2349-2353 | 2405-2412 | 3 | вид 10 элемента проходит в скалярную ветку → store_path_scalar / scalar_store_cell |
| lmx_graph_binding_name | 2459 | 2515-2520 | 2 | вид 10: place 1, имя `head` = `lmx_graph_name_of` (как вид 1) |
| lmx_graph_admit_value | 4887 | 4958-4961 | 3 | вид 10 формала → `leaf_store` (другое каноническое описание — throw convert от ядра) |
| lmx_graph_admit_primitive | 4943 | 5010 | 1 | вид 10 формала допускает примитив |
| lmx_graph_eval_value | 6736/6741 | 6807-6810, 6964-6966 | 1 | вид 10: `out[0] := raw` (прецедент массивов); в ветке снимка ссылок вид 10 цели — то же |
| lmx_graph_select_call / lmx_graph_eval_structural / lmx_graph_structural_diagnosis | 7786/8018/8093 | 7847, 8079, 8154 | 1 | формал вида 10 допускает примитив — ответ 3 не выдаётся |
| lmx_graph_merge_seed_group | 9521-9522 | 9593-9596 | 1 | вид 10 в резерве первой карты; пара вид 10/вид 10 — алиас (9629) |
| lmx_graph_merge_replay | 9788 | 9862-9869 | 3 | листовое место → снимок источника (`scalar_snapshot` знает вид 10) → `leaf_store` |
| lmx_graph_declared_abi | 11849 | 11939-11945 | 1 (только тип) | ABI листа из строки описания через `leaf_read` + профиль |
| lmx_graph_array_typeof | 6718-6727 | 6781-6800 | 4 (sonnet-проверка, OPUS-…-01 доп.) | sys\typeof пути к листу: чтение полученного значения (read_received_value → eval_value, вид 10 проходит записью), ответ — `c.lmx_types_record_reference` записи (TypeRef перед значением; запись отсутствия — описание отсутствия, книга #get-type); прочие значения — прежний fall-through |

Не тронуты (правило 5, int-путь и L1.3): `merge_write`, `store_path_int`, `place_store_int`,
`block_body` (int-оператор, assign_int), `preflight_numeric_place`, `read_formal_value`,
`form_record`, `admit_field`, ветки видов 1/3/5/8 везде; `invoke_data_value` (разыменование
вида 3).

## Межфайловые зависимости (не мой файл)

1. **sys\typeof (правило 4)**: путь к листу отвечен в самом run (`lmx_graph_array_typeof`,
   см. таблицу; дополнение от проверки Sonnet, коммит 68039ea6d). Остальной `lmx_graph_address_type`
   — `lmx_graph.lm2` (tree1b :3727): вызов из run (`eval_number`, здесь :7092-7097) передаёт
   значение как есть; описание из `leaf_read` возвращает сам `address_type` — по прецеденту
   печати (`lmx_graph_dump_leaf` в ядре Sonnet).
2. **`c.lmx_walk_value_cell` / `c.lmx_walk_scalar_snapshot` / `c.lmx_walk_value_materialize`** —
   `lmx_walk_values.lm2`: значение фактического/поля-записи вида 10 они сегодня не знают;
   затрагивает `invoke_data_value` (фактический), `pair_opened`/`pair_structural_opened` (поля).
3. **`c.lmx_graph_value_int`** — `lmx_graph.lm2`: когда ядро научит её виду 10, ветка
   `named_int` (:1683) включится сама; сегодня она строго отказывает (как и для пулов не-int).
4. **`lmx_graph_replace_leaf` и `lmx_graph_receiving_place`** — `lmx_graph.lm2`; правило 3 для них
   исполняется здесь через вызовы `leaf_store` в вызывающих (store_path_scalar, eval_assignment).

## Неуверенные места

1. **`lmx_graph_named_int` (:1683)**: сначала поставил чтение через `leaf_walk_value` с ответом
   NUMBER — но у строк с кодом ядра не-int число лежит в другом члене Value, и выбор члена без
   теста кода типа невозможен (условие Fable 9). Заменил на `c.lmx_graph_value_int` — строгое
   отказное поведение до перевода ядра. Если Opus хочет живое чтение сейчас — нужен agreed
   способ достать int из Value без теста кода типа.
2. **`lmx_graph_tail_place` (:5245 базы, не менял)**: поле хвоста вида 10 — новое место по
   описанию поля строит `leaf_write` без литерала (запись отсутствия), а `leaf_store` в запись
   отсутствия отвечает 4 по самому ядру. Значение хвоста — Value, не литерал, поэтому записать
   его в свежее листовое место сегодня нечем (таблица конвертации — L1.4). Оставил прежнее
   поведение (место — общая ячейка, вид описания теряется). Варианты: (а) принять отказ 4 для
   хвостовых пунктов листовых полей; (б) ядру — вход `leaf_store` для записи отсутствия… по
   норме «запись в поле без значения — отказ» вариант (а) выглядит согласованным, но решение
   за автором/Opus.
3. **`lmx_graph_scalar_store_place` (:1994)**: барьер неизменяемости (параметр `barrier`) на
   листовую запись не действует — `leaf_store` барьера не принимает (копия ABI в существующую
   запись). Для свежей неизменяемой листовой ячейки семантика не определена в спецификации.
4. **`lmx_graph_work_load` (:516)**: для листовой ячейки проверяется только тождество
   `current\ref` = запись; проверки хранилища (как `scalar_storage` в FOREIGN-ветке) для листа
   нет — в NOTES ядра сказано, что FOREIGN-значение из листа указывает в пул LEAF, а
   `lmx_walk_value_scalar_storage` ждёт пул FOREIGN (несоответствие ядра, Sonnet).
5. **`lmx_graph_work_local_declared` (:668)** и `lmx_graph_place_site` (:1842): в базе `kind = 10`
   означает own_kind массива (TypeRef); вид листа добавлен отдельной проверкой
   `c.lmx_graph_kind(...) = 10`. Если own_kind листовой записи тоже выдаст 10 — смысл двух
   десяток в одной дизъюнкции разойдётся; это к владельцу `own_kind` (ядро).
6. **`lmx_graph_admit_value` (:4958)**: ответ `leaf_store` THROWN+CONVERT передаётся как ответ
   допуска; проверено, что вызывающие допуска трактуют ненулевой ответ как отказ/throw
   (`lmx_graph_pair_*`, `lmx_graph_invoke_data_value`), но сквозной прогон не делался (запрещено).

## Стиль

Сдвиги вложенности не глубже одного шага без `---`; вызовов через поле-указатель функции с
присваиванием нет; управляющих байтов нет (правки только ASCII + кириллица в комментариях).
