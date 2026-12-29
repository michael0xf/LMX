# Проход с зазорами (граф 4, 28–29 декабря 2026)

Инструмент: `asan-gap.py` (поправлен после первых прогонов). Зазор 16 байт ставится после каждой записи арены, на `count + behind`,
снятие отравы — по всему резерву `count + 16 + behind`; учёт владеемой области — как у обычного продукта (`lm_count - 16`);
зонд `PROBE` печатает один раз первое попадание стоячей отравы; контроль `LMX_GAP_CONTROL=1` пишет байт за записью.

Список строк: `rows-gap-g4.tsv` (25 строк). Итог с исправленным учётом (ASan и `LMX_POISON_FREED=1` в обоих прогонах):

- Чисто, код выхода ожидаемый — 22 строки: thread_of_read_graph, thread_bare, names_plain, thread_copied_throws,
  thread_copied_throws_program, memory_many_comments, names_checkpoint, names, conversions, arrays, names_index, thread_leave,
  thread, thread_methods, arrays_family, arrays_control (код 1 = ожидание 1), arrays_growth_int_m07,
  arrays_growth_pointer_m14, arrays_growth_structure_m20, thread_stack, thread_names, thread_graph.
- Без ASan, но код выхода не 0 — 3 строки:
  - `memory` — 64 после «memory checkpoint … PASS», тест на подсчёт байт (зазор меняет раскладку);
  - `ownership` — 20 («ownership: FAIL 1300»: пороги отказа выделения, сценарий 0);
  - `memory_returned` — 2: рост максимального резидентного набора больше 4 МБ после 8000 проходов (строка 19 теста).
    Вероятно квота ASan (освобождённая память не возвращается), не зазоры; не проверено, проверка после замера fifth.
- Зонд `PROBE` сработал в пяти строках (memory, names_checkpoint, thread_copied_throws, thread_copied_throws_program,
  thread_of_read_graph): стоячая отрава в откатанных кусках (`chunk rewound before: 1`); пролёт её снимает до ASan.
- Контроль (names, `LMX_GAP_CONTROL=1`): ASan сообщает на контрольной записи, plain и poisoned.

Ошибки метода по ходу работы (исправлены): зазор ставился на `count`, а не на `count + behind` (ложные срабатывания в
`memory` и `names`: `Records_arena_description_parent_count_c` пишет behind байт сразу за count); учёт владеемой области
считал +16 (в `ownership` читалось 20 байт вместо 4).

Поправка счёта: в первом сообщении было «23 из 25», верно — 22 чисты, 3 с кодом выхода не 0.

## `LMX_POISON_FREED`: что он делает по ядрам (поправка по просьбе opus, 29 декабря)

- Ядро читает переменную при освобождении цепочки кусков (отладочный переключатель, по умолчанию выключен). В `refs/opus/232r`
  это `arena.lm2`, строки 368–376; в позднейшем дереве 232 `haiku` её убирает (строки 407–420 того дерева, по словам opus).
  С того ядра, где переменной уже нет, `LMX_POISON_FREED=1` ничего не делает: программа ведёт себя как без неё.
  Проверено только в `refs/opus/232r` (переменная ещё читается) и в `refs/opus/graph4` (строки 355–359).
- Мои скрипты, которые её ставят (их «poisoned»-прогоны), — `asan-graph2/asan-graph2.sh`, `asan-graph4/asan-graph4.sh`,
  `asan-graph4/asan-graph4b.sh`, `asan-graph4/asan-graph6.sh`, `asan-graph4/asan-gaps.sh` (этап 2), `asan-graph4/asan-gap-control.sh`,
  `asantool/asantool.sh`, `asantool/asantool-acc.sh`. Для продуктов с ядра, где переменной нет, «poisoned» равен «plain».
  Для старых ядер (231 и раньше) действует как раньше.
- Замена в моих сборках: отравление `0xAA` при отдаче куска (`chunk_bytes_capacity\give`, `quarantine_pages.py`) с переключателем
  `LMX_POISON_CHAIN`, который читается один раз при первом вызове. Карантин (`LMX_QUARANTINE=1`) делает освобождённую страницу
  недоступной для чтения, поэтому для полного контроля отрава почти не нужна.
