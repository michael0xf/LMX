# Профиль перевода всего ядра над join194 (helper, 24 декабря 2026)

Инструмент: `/tmp/k3-coder-fast-j194/generations/b/3/lmx` (sha256 в `tool-sha.txt`); его C: `lmx.c` (sha256 `062319c4…`). Дерево: `/tmp/k3-tree-opus-j194/lmx-dev/kernel-3` (тем же деревом строились поколения join194, журнал координатора: `GENERATIONS EQUAL`). Сэмплер глубины 12 (`SAMPLER_DEPTH=12`): 15 520 выборок по 96 байт. Файлы этой папки: `profile.txt` (analyze.py, 200 строк), `callees.txt` и `callees-named.txt` (callees.py), `inclusive-top.txt` и `inclusive-printer.txt` (inclusive.py), `address-callers.txt`, `estimate.txt`, `counts.txt` (счётный прогон), `times.txt` и `time.txt` (GNU time), `build.out`, `profile-run.out`.

Перевод: 79,2 с по часам, 77,5 с пользовательского времени, 1,3 с системного, 361 МБ максимальной резидентной памяти, выход 0. Во время прогона загрузка машины была 13,9–14,6 (другие прогоны на том же хосте), поэтому времена не из тихого окна. Доли и счётчики от загрузки не зависят; времена сравнивайте с join193 осторожно.

Всего вызовов: 2 500 456 579 (join193: 3 055 112 089, на 18,2 % меньше).

## Три главные собственные затраты (тот же набор, что в join193)

| # | функция | собственная доля | включающая доля | join193: собственная |
| --- | --- | ---: | ---: | ---: |
| 1 | `Names_name_index_address_find` | 13,58 % (2108 выборок) | 14,10 % | 16,99 % |
| 2 | внешний код вне бинарника (libc) | 6,59 % (1022) | 9,94 % | 6,24 % |
| 3 | `Names_arena_address_lookup` | 6,09 % (945) | 22,86 % | 7,84 % |

Доля таблицы адресов (`address-callers.txt`): 27,26 % выборок (4231); в join193 31,49 %.

Вызывающие и вызываемые (`callees.txt`, доли выборок функции):
- 1: вызывающие — `Names_arena_address_row_find` 93,88 %, `Names_arena_address_row_held` 5,39 %; вызываемые — сама (лист) 96,30 %, `Names_address_to_size_t_hash` 3,70 %.
- 2 (libc): без вызывающего (цепочка кончается) 49,09 %; цепочка полна, глубже 12 кадров не видно, 7,98 %; `Records_arena_description_bytes_alignment` 7,13 %; `L1Text_words_equals_text` 4,93 %; `Printer_arena_name_word_equals` 4,54 %. Вызываемые: сама (лист) 66,28 %, `main` 33,72 %.
- 3: вызывающие — `Names_arena_slot_lookup` 94,45 %, `Operations_list_node_to_int_usage` 1,44 %, `Fold_list_values_slot_operand_to_int_fol` 1,07 %; вызываемые — `Names_arena_address_row_find` 72,69 %, сама (лист) 26,63 %.

## Четыре именованные функции (`callees-named.txt`, те же, что в join193)

- `Names_arena_slot_lookup`: собственная 0,37 %, включающая 22,14 % (3436 выборок). Вызывающие (доля её включающих выборок): `Graph_cell_asked_fill` 17,64 %, `Walk_state_step_modified_to_int_passed_o` 12,51 %, `Walk_arena_named_to_ref_ref_found` 10,80 %, `L1Graph_cell_name_lookup` 10,16 %, `Walk_state_name_to_ref_lmx_aliased` 9,81 %. Вызываемые: `Names_arena_address_lookup` 97,53 %.
- `Records_value_type_of`: собственная 5,33 % (827). Вызывающие: `Walk_state_name_to_ref_lmx_inline` 20,31 %, `Printer_arena_place_field` 17,90 %, `Modifiers_arena_name_to_int_modifier` 13,66 %, `Builder_arena_place_named_declared_to_re` 11,12 %, `Admission_arena_value_number` 5,08 %.
- `Printer_arena_name_word_equals`: собственная 0,52 % (81), включающая 1,57 % (243). Вызывающие: `Operand_arena_name_to_int_suffix` 40,33 %, `Static_arena_name_to_int_operator` 12,35 %, `Walk_state_slot_name_to_ref_lmx_exposed` 6,17 %, `Builder_arena_slot_depth_to_ref_lmx_poin` 5,76 %, `Walk_state_holder_at_to_int_import_cell` 5,35 %. Вызываемые: внешний код 28,81 %, `Types_arena_to_ref_lmx_characters` 19,75 %, `Records_value_type_of` 12,35 %.
- `Graph_cell_asked_fill`: собственная 0,44 % (68), включающая 8,78 % (1362). Вызывающие: `Printer_arena_place_field` 49,93 %, `Walk_state_slot_limit_into_to_int_headed` 15,57 %, `GraphWalk_walk_to_int_step` 13,36 %, `Walk_state_through_to_int_pointer` 12,19 %. Вызываемые: `Names_arena_slot_lookup` 44,49 %, `Builder_arena_place_named_declared_to_re` 26,06 %, `Graph_cell_asked_kind` 12,78 %.

## Самые частые вызовы (`counts.txt`)

285 812 249 `Records_value_type_of` (join193: 385 743 004); 162 803 479 `Types_arena_to_ref_lmx_structure`; 137 058 781 `Names_address_to_size_t_hash`; 114 367 583 `Names_name_index_address_find` (join193: 132 220 002); 98 402 048 `Names_arena_to_ref_name_index_addresses`.

## Что видно

- Таблица адресов по-прежнему главное место: 27,26 % собственного времени. `Names_name_index_address_find` и `Names_arena_address_lookup` вместе дают 19,67 % собственного времени; путь через `Names_arena_slot_lookup` (имя слота) даёт 22,14 % включающего.
- Вызывающий таблицы адресов — тот же `Names_arena_slot_lookup` (94,45 %, в join193 96,03 %).
- Самая частая функция — `Records_value_type_of` (285,8 млн вызовов), но её собственная доля 5,33 %, и она почти вся идёт из-за частоты, не из-за цены одного вызова.
- Относительно join193: вызовов на 18 % меньше; доли `Names_name_index_address_find` и `Names_arena_address_lookup` снизились; доли `Walk_lmx_text_to_int_among` (4,94 %, было 4,22 %) и `L1Unit_lmx_text_to_int_declared` (4,72 %, было 3,23 %) выросли.

## Проверки и ограничения

- Неподвижная точка: продукт перевода того же дерева совпадает с C инструмента побайтно, кроме второй строки. Там последнее поле — FNV-1a от ядра инструмента, которое записало C (`writer`, `kernel/splice.lm2`, строки 136–138). В сэмплированной и счётной сборках оно 0; в поколениях `b/3` и `b/4` — `70f7fa9a5a6eda46`. Значит, `cmp` в скрипте профиля для инструментированных сборок даёт ложное «не неподвижная точка»; равенство поколений подтверждает журнал координатора. Доли и счётчики от этого поля не зависят.
- Глубина: все анализы сняты с `SAMPLER_DEPTH=12`; первый вариант анализа с глубиной 4 отброшен (его заголовок «at depth 4»), файлы перезаписаны.
- Времена: под загрузкой 14, см. выше.
- Не проверено: вызывающие и вызываемые глубже 12 кадров (цепочка полна у 7,98 % выборок внешнего кода).
