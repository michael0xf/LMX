# Молчаливые отказы graph_transfer.lm2 (дерево 232, копия mac-haiku)

Файл: `/private/tmp/claude-501/s/090774407979/scratchpad/t232/lmx-dev/kernel-3/kernel/graph_transfer.lm2` (1339 строк). Поиск: все `return: 0` и `return: 1`, перед которыми в 8 строках нет `(fields\error)@`, `why@` или `fields\error`. Найдено 120 таких возвратов, из них 34 с записью ошибки выше, 86 — молчаливые (таблица ниже). Строки «result := 0» без `return:` этим поиском не покрыты; их разобрал отдельно.

## Путь копии `source_destination_graph_eternal_roots\copy` (1272–1299) и `copy_free` (1300–)

| строка | что не вышло | кто видит |
|---|---|---|
| 1274 | аргументы или `ready` (`source = 0 \|\| destination = 0 \|\| graph = 0 …`), ошибки не пишется | `copy_measure.lm2:250–252` печатает `COPY FAILED` по `copy = 0`; `child.lm2:22`, `parser_service.lm2:267`, `exchange.lm2:436, 649, 815` видят только 0 |
| 1277 | `scratch` не выделен (`Message\canonical_chunk_size\open`) | то же |
| 1287–1288 | `owner`, `checkpoint` или `context` = 0: `result` остаётся 0, `return` не пишется | то же |
| 1290–1291 | `context_value\copy` вернул 0 или `GraphTransfer\env\pointers(context) != 0` → `result := 0` | код ошибки из `env\pointers` (`(fields\error)@`) выбрасывается, слов нет |
| 1302, 1305 | то же, что 1274, 1277 (вход `copy_free`) | `thread.lm2:42` берёт 0 как есть |

## Слова об отказах, которые уже есть

- Номера `(fields\error)@`: 1 — 22 записи (`context_value/copy` и подметоды, строки 354–425 и дальше), 2 — 1 запись (500, `context_value/copy/else`), 3 — 9 записей (408, 513, 516, 519 и др.), 5 — 1 запись (425). Все они пишутся в `context_value` / `copy`.

- Читает их только `env\pointers` (`graph_transfer.lm2:640–718`, возврат `(fields\error)@` на :718). Кроме `graph_transfer.lm2` его читает `reparent.lm2:372` (`GraphTransfer\env\pointers(transfer)`).

- В `copy` (1290) и `merge` (1253) код из `env\pointers` не переводится в слова. Единственное превращение в слово — в `merged` (`source_destination_graph_list`): `if: (held_fields\error)@ = 5` → `why@ := 5` (`graph_transfer.lm2:1256–1257`).

- Слова `why` (`context_merge`, :723–:822) пишутся напрямую, не через error: комментарий на :727 — «0 where it cannot be made: why 1 a later source gives a name another TYPE, 2 a later source carries code, 3 a source is no Structure, 0 t…» (обрезан в копии).

- Для `copy` слова нет ни у одного из кодов 1, 2, 3, 5.


## Все молчаливые возвраты (86)

| строка | метод | возврат | строка кода |
|---|---|---|---|
| 16 | `immutable/arena_address/find` | 0 | `return: 0` |
| 27 | `immutable/arena_address/find` | 0 | `return: 0` |
| 33 | `immutable/arena_address/find` | 0 | `return: 0` |
| 35 | `immutable/arena_address/find` | 0 | `return: 0` |
| 51 | `immutable/arena_address_object_offset_to_int/referred` | 1 | `return: 1` |
| 56 | `immutable/arena_address_object_offset_to_int/referred` | 0 | `return: 0` |
| 64 | `immutable/sets_value/eternal` | 0 | `return: 0` |
| 69 | `immutable/sets_value/eternal` | 1 | `return: 1` |
| 71 | `immutable/sets_value/eternal` | 0 | `return: 0` |
| 98 | `immutable/scratch_source_destination_eternal_roots/scratch_view_eternal_roots/expand` | 0 | `return: 0` |
| 101 | `immutable/scratch_source_destination_eternal_roots/scratch_view_eternal_roots/expand` | 0 | `return: 0` |
| 109 | `immutable/scratch_source_destination_eternal_roots/create` | 0 | `return: 0` |
| 111 | `immutable/scratch_source_destination_eternal_roots/create` | 0 | `return: 0` |
| 114 | `immutable/scratch_source_destination_eternal_roots/create` | 0 | `return: 0` |
| 122 | `immutable/scratch_source_destination_eternal_roots/create` | 0 | `return: 0` |
| 148 | `immutable/context_map/close` | 0 | `return: 0` |
| 156 | `immutable/context_map/close` | 0 | `return: 0` |
| 168 | `immutable/context_row/exact` | 0 | `return: 0` |
| 183 | `immutable/context_source/find` | 0 | `return: 0` |
| 212 | `immutable/context_source/find` | 0 | `return: 0` |
| 224 | `immutable/context_description/localize` | 0 | `return: 0` |
| 243 | `immutable/context_description/localize/else` | 0 | `return: 0` |
| 253 | `immutable/context_copied_body/carry` | 1 | `return: 1` |
| 257 | `immutable/context_copied_body/carry` | 1 | `return: 1` |
| 261 | `immutable/context_copied_body/carry` | 1 | `return: 1` |
| 282 | `immutable/context_named/carry` | 0 | `return: 0` |
| 303 | `immutable/context_value/context_source_value_description_bytes/append` | 1 | `return: 1` |
| 306 | `immutable/context_value/context_source_value_description_bytes/append` | 1 | `return: 1` |
| 315 | `immutable/context_value/context_source_value_description_bytes/append` | 1 | `return: 1` |
| 320 | `immutable/context_value/context_source_value_description_bytes/append` | 0 | `return: 0` |
| 324 | `immutable/context_value/context_source_value_description_bytes/append` | 1 | `return: 1` |
| 327 | `immutable/context_value/context_source_value_description_bytes/append` | 0 | `return: 0` |
| 335 | `immutable/context_value/context_target/copy` | 0 | `return: 0` |
| 364 | `immutable/context_value/context_target/copy` | 0 | `return: 0` |
| 384 | `immutable/context_value/copy` | 0 | `return: 0` |
| 392 | `immutable/context_value/copy` | 0 | `return: 0` |
| 492 | `immutable/context_value/copy` | 0 | `return: 0` |
| 606 | `immutable/context_structure/linked` | 1 | `return: 1` |
| 650 | `immutable/env/context_source_destination/repair` | 0 | `return: 0` |
| 654 | `immutable/env/context_source_destination/repair` | 0 | `return: 0` |
| 658 | `immutable/env/context_source_destination/repair` | 0 | `return: 0` |
| 661 | `immutable/env/context_source_destination/repair` | 1 | `return: 1` |
| 665 | `immutable/env/context_source_destination/repair/else` | 0 | `return: 0` |
| 679 | `immutable/env/pointers` | 1 | `return: 1` |
| 693 | `immutable/env/pointers` | 1 | `return: 1` |
| 711 | `immutable/env/pointers` | 1 | `return: 1` |
| 735 | `immutable/context_merge/named_at/name` | 0 | `return: 0` |
| 904 | `immutable/arena_node_to_int_retained/qualified` | 1 | `return: 1` |
| 906 | `immutable/arena_node_to_int_retained/qualified` | 0 | `return: 0` |
| 917 | `immutable/arena_node_from_to_ref_lmx_immutable/broken` | 0 | `return: 0` |
| 938 | `immutable/arena_node_from_to_ref_lmx_immutable/broken` | 0 | `return: 0` |
| 969 | `immutable/arena_node_branch_to_int_retained/sound/else` | 0 | `return: 0` |
| 982 | `immutable/arena_node_branch_to_int_retained/sound/else/else` | 0 | `return: 0` |
| 983 | `immutable/arena_node_branch_to_int_retained/sound/else/else` | 1 | `return: 1` |
| 1001 | `immutable/arena_level_name_to_ref_lmx_above/named` | 0 | `return: 0` |
| 1015 | `immutable/arena_level_name_to_ref_lmx_above/named` | 0 | `return: 0` |
| 1030 | `immutable/arena_level_name_to_ref_lmx_above/blocked` | 0 | `return: 0` |
| 1041 | `immutable/arena_level_slot_to_ref_lmx/aimed` | 0 | `return: 0` |
| 1047 | `immutable/arena_level_slot_to_ref_lmx/aimed` | 0 | `return: 0` |
| 1051 | `immutable/arena_level_slot_to_ref_lmx/aimed` | 0 | `return: 0` |
| 1059 | `immutable/arena_level_slot_to_ref_lmx/aimed` | 0 | `return: 0` |
| 1065 | `immutable/arena_level_slot_to_ref_lmx/aimed/else` | 0 | `return: 0` |
| 1082 | `immutable/free_scan/names` | 0 | `return: 0` |
| 1095 | `immutable/free_scan/names` | 1 | `return: 1` |
| 1113 | `immutable/free_scan/names` | 1 | `return: 1` |
| 1116 | `immutable/free_scan/names/else` | 1 | `return: 1` |
| 1120 | `immutable/free_scan/names/else` | 1 | `return: 1` |
| 1128 | `immutable/free_scan/names/else` | 1 | `return: 1` |
| 1131 | `immutable/free_scan/names/else` | 1 | `return: 1` |
| 1134 | `immutable/free_scan/names/else` | 0 | `return: 0` |
| 1146 | `immutable/free_name/reading` | 1 | `return: 1` |
| 1148 | `immutable/free_name/reading` | 0 | `return: 0` |
| 1156 | `immutable/free_name/noted` | 0 | `return: 0` |
| 1160 | `immutable/free_name/noted` | 0 | `return: 0` |
| 1166 | `immutable/free_name/noted` | 1 | `return: 1` |
| 1170 | `immutable/free_name/noted` | 0 | `return: 0` |
| 1175 | `immutable/free_name/noted` | 0 | `return: 0` |
| 1178 | `immutable/free_name/noted` | 1 | `return: 1` |
| 1181 | `immutable/free_name/noted` | 0 | `return: 0` |
| 1191 | `immutable/free_carry/carried` | 0 | `return: 0` |
| 1235 | `immutable/source_destination_graph_list/merged` | 0 | `return: 0` |
| 1238 | `immutable/source_destination_graph_list/merged` | 0 | `return: 0` |
| 1274 | `immutable/source_destination_graph_eternal_roots/copy` | 0 | `return: 0` |
| 1277 | `immutable/source_destination_graph_eternal_roots/copy` | 0 | `return: 0` |
| 1302 | `immutable/source_destination_graph_eternal_roots/copy_free` | 0 | `return: 0` |
| 1305 | `immutable/source_destination_graph_eternal_roots/copy_free` | 0 | `return: 0` |
