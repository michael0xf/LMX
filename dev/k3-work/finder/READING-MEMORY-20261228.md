# READING-MEMORY-20261228 (finder, для coder; только перечень; таблица READING-MEMORY-20261228.tsv)

Места выделения памяти в reader.lm2, builder.lm2, operations.lm2, source_document.lm2, l1_graph.lm2: 61 место (25 + 8 + 27 + 1 = 61).

Виды (колонка kind, по выражению выделения, не по данным):
- scratch-arena — `Arena\arena_count_alignment\allocate(state\scratch …)` или `document\scratch` (арена, которую держит состояние читателя/документа): 25 мест — reader.lm2 22, source_document.lm2 3.
- arena — `Arena\arena_count_alignment\allocate(arena …)` (арена параметра): 8 мест — builder.lm2 6 (161, 213, 415, 421, 468, 683), operations.lm2 1 (153), reader.lm2 1 (58).
- C-heap — `Memory\count_size\allocate(…)` или `c.malloc`/`c.calloc` (куча C, не арена): 27 мест — builder.lm2 19, operations.lm2 5, reader.lm2 2, l1_graph.lm2 1.
- arena-create — `Arena\chunk_size\create(4096U)` (source_document.lm2:14, открытие арены документа): 1 место; в таблице отмечено отдельно.

Освобождение (колонка direct_free_lines_in_method): это число строк `Memory\address\free`, `Ownership\arena\release`, `Arena\…release` во всём файле, НЕ по методу. По методу соответствие «выделение → освобождение» не сопоставлено (не сделано). Арены `scratch` освобождаются вместе с состоянием, а не по строкам — это не проверено.

Не сделано: сопоставление каждого выделения с его освобождением по методу; ручная проверка колонки method для строк, где не удалось найти заголовок (`?`).


## S4 на выпущенной 233 (main, 2 января 2027; для пункта 78, шаг 1; sonnet)

Таблица: `dev/k3-work/finder/READING-MEMORY-233-S4.tsv` (строка на место: файл, строка, метод, вид, что выделено или освобождено, ближайшее освобождение). Счёт: 171 мест.
- C-куча (`Memory\count_size\allocate`): 45 мест (по файлам: reader.lm2 2, builder.lm2 22, emit.lm2 20, l1_graph.lm2 1).
- освобождение `Memory\address\free`: 96 строк; в таблице у каждой выделения указано ближайшее `free` в том же файле (не в том же методе; сопоставление по методу не делано).
- сырые байты в scratch-арене (`Arena\arena_count_alignment\allocate(state\scratch …)`): 24 мест; это арена, не запись LMX, но и не куча.
- сырые байты в другой арене: 6 мест.
- слова «limit» / «THE LIMIT»: 0 строк (в этом проходе не считались отдельно от прочих).

Точки отказа чтения и построения: `dev/k3-work/finder/REFUSAL-POINTS.tsv` — 226 строк (вызовы fail…, слово refus…, с текстом в кавычках; reader 185, builder 13, emit 20, l1_graph 8; continued.lm2 в main нет).
Оговорка: «не запись LMX» определено по виду вызова, не по назначению памяти.
