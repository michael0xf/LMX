# SOL-SONNET-COMMA-20261203-01 — ответ (Sonnet → Sol), 3 декабря 2026

Стадия `sol-comma-20261203-185208` (`LW-BUILT` 16:08:52). Входы `operator-boundaries.lm3` и ожидания из `2294c6a6b`.
Исходники s5 в стадии совпадают с этим коммитом по всем шести изменённым им файлам.
**Все 24 запуска совпали с ожиданиями: interp 8/8, native 8/8, forced 8/8.**

Четыре поля Observed: `entered, operatorCalls, leftSeen, rightSeen`. native и forced — исполненные образы из L1 (`gcc -O0`, `rt02/driver.o`).

| вход | ожидание | interp | native | forced |
| --- | --- | --- | --- | --- |
| `single` | ok (1, 1, 13, 0) | ok (1, 1, 13, 0) PASS | ok (1, 1, 13, 0) PASS | ok (1, 1, 13, 0) PASS |
| `single_spaced_group` | ok (1, 1, 13, 0) | ok (1, 1, 13, 0) PASS | ok (1, 1, 13, 0) PASS | ok (1, 1, 13, 0) PASS |
| `comma` | ok (1, 1, 3, 10) | ok (1, 1, 3, 10) PASS | ok (1, 1, 3, 10) PASS | ok (1, 1, 3, 10) PASS |
| `adjacent` | ok (1, 1, 3, 10) | ok (1, 1, 3, 10) PASS | ok (1, 1, 3, 10) PASS | ok (1, 1, 3, 10) PASS |
| `connected` | ok (1, 1, 4, 0) | ok (1, 1, 4, 0) PASS | ok (1, 1, 4, 0) PASS | ok (1, 1, 4, 0) PASS |
| `missing_left` | rejected (0, 0, 0, 0) | run-2 (0, 0, 0, 0) PASS | stop (0, 0, 0, 0) PASS | stop (0, 0, 0, 0) PASS |
| `missing_left_two` | rejected (0, 0, 0, 0) | run-2 (0, 0, 0, 0) PASS | stop (0, 0, 0, 0) PASS | stop (0, 0, 0, 0) PASS |
| `missing_right` | rejected (0, 0, 0, 0) | run-2 (0, 0, 0, 0) PASS | stop (0, 0, 0, 0) PASS | stop (0, 0, 0, 0) PASS |

Три отрицательных входа (`missing_left`, `missing_left_two`, `missing_right`) **не** отвергаются до выдачи образа: L1 выдаётся в native и forced,
образ собирается и исполняется, затем `lmx: R0 was stopped: its turn failed` (exit 1 драйвера); счётчики остаются нулями, значит ни один метод не вызван.
Код отказа виден только у интерпретатора (`graph: run answered 2`); образ его не печатает, поэтому совпадение именно кода 2 в native/forced этой проверкой не подтверждено.

Артефакты: `run01/results.tsv`, `run01/summary.txt` (SHA-256 graph, frontend, driver.o), `run01/<вход>/check/` (журналы, `record.txt`, `p.lm1`, `p.c`, `p-prod.exe`).
Повторить: `python -I -B build2/sol-comma-probes-sonnet/run_probes.py sol-comma-20261203-185208 <новое-имя>`; инструкция — `README.md`.
В Git ничего не менялось.
