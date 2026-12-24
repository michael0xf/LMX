# Случаи для `cast` в трёх записях и для `for` в двух (по просьбе coder, для Опуса)

Проверка: драйвер приёмки `tools/lmx_dev/acceptance_by_tool_wsl.sh` на копии main, инструмент — продукт 2 поколений befda36a8 (TinyCC). Ядро main с befda36a8 не менялось (разница по `lmx-dev/kernel-3/kernel`, `tools/lmx_dev`, `seed` пустая; main HEAD 659222434). Ядро не трогал: тесты и строки добавлены только в копию. Ожидание в строках TSV — цель (одинаковое значение), а не сегодняшний ответ: сегодняшний ответ — колонка «сегодня» ниже.

## Случаи (файлы в этой папке, строки в `rows.tsv`)

| случай | запись | ожидание (цель) | сегодня (драйвер) | значение / сообщение инструмента |
|---|---|---|---|---|
| `grp_cast_paren` | `cast: (int) x` | 7 | PASS | значение 7 (exit программы) |
| `grp_cast_noparen` | `cast: int x` | 7 | REFUSED (exit 15) | `a form is not written yet: cast run`, `in GrpCastNoparen\run` |
| `grp_cast_double_paren` | `cast: ((int)) x` | 7 | REFUSED (exit 15) | `a form is not written yet: cast run`, `in GrpCastDoubleParen\run` |
| `grp_for_short` | `for: (i :int 0) (i < 6) i++` | 15 | PASS | сумма 0..5 = 15 |
| `grp_for_block` | `for:` с полями строками под ним | 15 | PASS | сумма 0..5 = 15 |

Итоги: из трёх записей `cast` проходит только круглая `cast: (int) x`; две другие инструмент отвергает с одним и тем же сообщением (exit 15). Блочная запись `for:` даёт тот же результат, что короткая (15 и 15).

## Как проверено

- Копия дерева: `/tmp/k3-haiku-cast-tree` (main befda36a8 + тесты `grp_*` и их строки в копии таблицы).
- Сценарий: `grouping/run_grouping.sh` (через `room_wsl_q.sh`, `ROOM_WHO=haiku-grp`).
- Результат драйвера: `/tmp/k3-coder-haiku-grouping/results.tsv`; сырые выводы в папках случаев (`tool.out`, `tool.err`, `compile.out`, `run.out`).
- Итог драйвера: `3 of 5 PASS; 0 ran with another exit; 0 not built by TinyCC; 2 refused by the tool; 0 known red; 0 not applicable; the translator's own fault: 0`.
