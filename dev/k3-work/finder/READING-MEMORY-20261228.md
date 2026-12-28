# READING-MEMORY-20261228 (finder, для coder; только перечень; таблица READING-MEMORY-20261228.tsv)

Места выделения памяти в reader.lm2, builder.lm2, operations.lm2, source_document.lm2, l1_graph.lm2 (62 строки; первая — заголовок; 61 место).

Виды (колонка kind, по выражению выделения, не по данным):
- scratch-arena — `Arena\arena_count_alignment\allocate(state\scratch …)` или `document\scratch` (арена, которую держит состояние читателя/документа): 26 мест, все в reader.lm2 и source_document.lm2.
- arena — `Arena\arena_count_alignment\allocate(arena …)` (арена параметра): 8 мест, builder.lm2 и operations.lm2.
- C-heap — `Memory\count_size\allocate(…)` или `c.malloc`/`c.calloc` (куча C, не арена): 27 мест, builder.lm2, operations.lm2, l1_graph.lm2 и reader.lm2.
- source_document.lm2:14 — `Arena\chunk_size\create(4096U)` (открытие арены документа) — 1 место; это создание арены, в таблице отмечено отдельно.

Освобождение (колонка direct_free_lines_in_method): это число строк `Memory\address\free`, `Ownership\arena\release`, `Arena\…release` во всём файле, НЕ по методу. По методу соответствие «выделение → освобождение» не сопоставлено (не сделано). Арены `scratch` освобождаются вместе с состоянием, а не по строкам — это не проверено.

Не сделано: сопоставление каждого выделения с его освобождением по методу; ручная проверка колонки method для строк, где не удалось найти заголовок (`?`).
