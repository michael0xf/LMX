# COPIER-ORDER (finder, 2 января 2027; для speed и opus — страница о копировщике)

Дерево: lmx-dev/kernel-3/kernel/graph_transfer.lm2 на main (1 813 строк). Только чтение. Порядок оценён по тексту (заголовки методов и места выделения); он не трассирован.

## Точки входа (по имени)

| вход (метод) | строка | что делает |
|---|---|---|
| `GraphTransfer\instances\make` | 1603 | экземпляры массива `[N]Model`: один вызов `from_list\merged` на модель, результат пишется в `slots[0]` |
| `GraphTransfer\from_list\merged` | 1625 | копия списка: корень выделяется `Graph\arena_parent_count\create(scratch 0 0U)` (1632) |
| `GraphTransfer\context_merge` | 999 | слияние нескольких источников (merge): первый — модель, позже именованные поля заменяют её; одна карта на все источники |
| `GraphTransfer\letter_root\copy` | 1684 | копия корня для письма (letter): корень `Graph\arena_parent_count\create(scratch 0 0U)` (1693) |
| `GraphTransfer\source_destination_graph_eternal_roots\copy` | 1724 | копия корней вечного графа (1731), затем `copy_free` (1752, 1759) |
| `GraphTransfer\context_value\copy` | 382 | копирование значения по адресу |

## Где выделяются записи по одной (по строкам)

- `context_value\context_source_value_description_bytes\append` (внутри `context_value`, 288–331): строка записи создаётся `RuntimeRecords\arena_parent_count\create_shape(scratch, pairs, …)` (307); список пар растёт `Arrays\arena_item_count\resize` (317); место в таблице адресов — `AddressTable\table_address\put` (326). Порядок: по мере встречи (по адресу), не очередью.
- `context_row\exact` (166–169): поиск адреса в таблице `AddressTable\table_address\find` — проверка «уже встречено».
- `context_copied_body\carry` (253–258): записи нативных входов `RuntimeRecords\arena_parent_count\create_shape(arena, copied, …)`.
- `selection\include_slot` (579–593): массив выбранных слотов `create_array` (584), рост `resize` (593).
- `partial\widen` (608–616) и `partial\fill` (622–635): выделение `Arena\arena_count_alignment\allocate` для копии части массива.
- `free_carry\carried` (1533–1551): обход стека (`stack`) через `free_scan\names`.

## Где решается «общая, не копируемая» запись

- Карта `AddressTable` (`table`, создаётся в `scratch_source_destination_eternal_roots\create`, 119, `Memory\count_size\allocate`): запись, уже встреченная по адресу (`find`), возвращается без копии (169, 322).
- Комментарий у `context_merge` (999–1010): одна карта на все источники; Structure, встреченная только как предок, остаётся ссылкой цепочки.
- `context_value` (339): «a record met already, whole: the pointer takes its copy» (строка 339) — уже встреченная запись даёт свою копию указателю, а не новую.
- Флаг `keeps` (136, 394, 426): `fields\keeps` задаёт, что запись сохраняется; решение — по `arena_node_to_int_retained\qualified` (426).

## Где правятся внутренние ссылки

- Номер записи: `numbered[number] := row` (`context_value`, 330) — ссылки из таблицы `places` по номеру встречи; правка указателей идёт при копировании значения (`context_value\copy`, 382; `context_target\copy`, 355 — смещение `offset`).
- В `instances\make` (1603–1616): `slots[0] := made` — ссылка на копию модели записывается в слот.

## Не определено по чтению

- Точная очерёдность (DFS или очередь): по строкам не видна — в `context_value` встреча идёт по адресу из рекурсии, а не из очереди; утверждать «DFS» не могу без трассировки.
- Порядок выделения по одной записи относительно рекурсии — не проверен на конкретной программе.
