# Кольцо sys.changeParent в компилируемых программах (25 декабря 2026)

Цель: сгенерированная программа не делает кольцо из Structure. `sys.changeParent(S, P)` идёт от P вверх по
`parent`; если встречает S (P = S тоже), программа останавливается со словами интерпретатора
«a change of the parent that would make a Structure its own ancestor» и кодом 16, ничего не записав. Иначе
записывает `parent` заголовка S. P = 0 записывается сразу.

Решение опуса (вариант B): метод ядра `Records\change_parent` в `src/kernel/records.lm2` рядом с
`place_source_bytes_to_ref`; в `walk.lm2` ветка писца для `sys.changeParent` пишет вызов этого метода через
`library` и `named_path` вместо текста `sys\changeParent(`. `l1_emit_expr.lm2:1077` не трогаем.

Файлы:
- `ring-d68226d63.patch` — правка против ядра 207 (d68226d63), два файла: `records.lm2`, `walk.lm2`.
- `cases/` — четыре компилируемых кейса: `ring_of_one` (16), `ring_of_two` (16), `ring_descendant` (16),
  `ring_goes` (0).
- `rows-ring-proof.tsv` — таблица приёмки: четыре кейса и 58 соседних строк (`copy_`, `fold_`,
  `context_missing`, `interpreter_`). Строк с префиксами `parent_` и `from_lmx` в таблицах приёмки нет.

Проверки: равные поколения (gen 3 и gen 4 дают один C), соседние строки на базе и на правке, число вызовов
одного перевода до и после (`calls.sh`, инструментированный счётчик). Числа «2.45 M steps / 2952 M calls /
3.59 M stores» в коммитах не найдены; ближайшие измерения записаны в ответе mac-finder.
