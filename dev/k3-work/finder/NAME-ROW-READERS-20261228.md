# NAME-ROW-READERS-20261228 (finder, для speed; только чтение; main, lmx-dev/kernel-3/kernel)

Что читает строки таблицы имён в обход слота таблицы. «Нужно от строки» — что метод берёт из строки: порядок (next), ключ (key), значение (value/row).

## A. Обход корней и служебных списков
| метод (группа:file) | file:line | что нужно от строки |
|---|---|---|
| Arena/arena.lm2 (поля) | arena.lm2:47, 48, 63 | `arena\rows_sealed := 0`, `arena\rows_older := 0`, `arena\kernel_names := 0` — сброс трёх списков строк при создании арены |
| layout.lm2 (поля арены) | layout.lm2:321, 322, 348 | `rows_sealed :@`, `rows_older :@`, `kernel_names :@` — объявления полей |
| collection.lm2 `arena_thread` (ветки по rows_sealed/rows_older) | collection.lm2:190–191, 222–223, 254–255 | `item := (cast: (@KernelLmx) arena_of\rows_older)` при `(cast: (@) item) = arena_of\rows_sealed` — порядок: переход со списка запечатанных строк на старый список |
| collection.lm2 `arena_thread` | collection.lm2:313 | `(cast: (@) item) = arena_of\rows_sealed || … = arena_of\natives_sealed` — граница списка |
| collection.lm2 (корни) | collection.lm2:378, 398 | `state_head_to_int\named(state roots\names)`, `state_head\associations(state roots\names)` — обход корня имён целиком (ключ + связи) |
| checkpoint.lm2 | checkpoint.lm2:26, 81 | `saved\names := …make(scratch, (roots\names)@)`; `(roots\names)@ := (saved\names)@` — копирование корня имён при контрольной точке (без чтения ключа/next) |
| names.lm2 (корень имён) | names.lm2:46, 53 | `Tables\head_key\find(roots\names address)` — поиск по ключу через таблицу |
| names.lm2 | names.lm2:93, 112 | `Records\arena_association\row(arena arena\root address (roots\names)@)` — создание/поиск строки ассоциации |
| names.lm2 | names.lm2:98, 117 | `(roots\names)@ := made` / `:= row` — запись головы списка |
| names.lm2 | names.lm2:142–143 | `table\kernel_table := arena\kernel_names` — таблица ядра по списку kernel_names |

## B. Чтение полей строки (key, next) вне таблицы
| метод | file:line | что нужно от строки |
|---|---|---|
| collection.lm2 `arena_thread` | collection.lm2:198–213, 231–245, 263 | `passed :@KernelAssociationFields`; `fields\key`, `fields\next` — ключ и следующая строка; `state_chunk\find(state, (cast: (@byte) fields\key), sizeof(@))` — ключ нужен; `(fields\next)@` — порядок |
| names.lm2 `chain_spelling` | names.lm2:217 (метод `find`, группа chain_spelling:200–206) | `row := (cast: (@KernelLmx) (fields\next)@)` — порядок (next), ключ — текст |
| names.lm2 `chain_attach` | names.lm2:236, 241, 246 (метод `rewrite`, :228) | `next :@KernelLmx (cast: (@KernelLmx) (fields\next)@)`; `(fields\key)@ = (cast: (@) value)` — ключ и порядок |
| names.lm2 `program_to_size_t` | names.lm2:1136 (метод `rows`, :1126) | `row := (cast: (@KernelLmx) (fields\next)@)` — порядок |
| names.lm2 `head_to_size_t` | names.lm2:1149 (`rows`, :1143) | то же |
| names.lm2 `name_index_row` | names.lm2:1235 | `key :@ (fields\key)@` — ключ |
| names.lm2 `arena_to_ref_name_index` | names.lm2:1348, 1370 (`addresses`, :1330) | `row := (cast: (@KernelLmx) (fields\next)@)` (1348 — порядок), 1370 — то же |
| names.lm2 `arena_row_to_int` | names.lm2:1441 | `each := (cast: (@KernelLmx) (joined_fields\next)@)` — порядок при слиянии |
| names.lm2 `arena_stride_to_int` | names.lm2:1482, 1489 | `key :@ (fields\key)@`; `row := (cast: (@KernelLmx) (fields\next)@)` — ключ и порядок |
| tables.lm2 `arena_key` | tables.lm2:71 (метод `arena_key`, :46) | `row := (cast: (@KernelLmx) (fields\next)@)` — порядок |
| tables.lm2 `arena_key_value` | tables.lm2:123, 125, 126 (метод :87) | запись `fields\key := …`, `fields\next := …`; проверка `fields\key = 0 || fields\next = 0` — строка создаётся с ключом и next |
| tables.lm2 `head_key` | tables.lm2:142, 144 (метод :132) | `(fields\key)@ = key` — ключ; `row := (cast: (@KernelLmx) (fields\next)@)` — порядок |

Что нужно строке в сумме: ключ (key) — при поиске и сравнении; next — при обходе списка (порядок); value/row — отдельных полей значения в этих местах не выделено, значение берётся через `item`/`row` (Structure строки).

## C. Описание в docs/spec
- docs/spec/CORE.md:316–318 — «names in an arena share one string of its name table. The name table is not a permanent map of runtime variable bindings.» (найдено по строке 316).
- docs/spec/CORE.md:257 — «normalized requirements, rows of the name table, the reserve of a dynamic Array in its table.» (строка в перечне).
- docs/spec/CORE.md:323 — «carries no name table for its own text. A graph that `sys.fromLmx` builds at runtime brings the names of its…» (обрезано).
- docs/spec/CORE.md:314–316 (та же глава) — «finds the field once, by comparing the addresses of the names, in the relation of the arena that holds that Structure.»

Не сделано: полный обход всех файлов ядра по `fields\next` (только выборка по names/tables/collection); reverts, join и copier не разобраны отдельно (в списке checkpoint.lm2:26, 81 — копирование корня).

Хеш файла: см. коммит ниже.
