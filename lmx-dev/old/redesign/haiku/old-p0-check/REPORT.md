# Старый P0 на ядре черновика: `aa6f4d7f6` (режим `skip`)

- Коммит: `aa6f4d7f66c53cf785c67f0891ef98e7af7e67d2`
- Замыкание: `graph-parts-p0a402`, принятая ревизия `59867c678bbf9104f06e70f35b3d71eed6d7e394`; продюсер `C:\Nyasha_Planet\LMX\build2\coder-grammar-20261127\stage-p0a4-02\coder-p0a402-graph02\graph_trans-prod.exe`, sha256 `d1da669cb08b35edc8e97f03ce56ad89bc0abc60ff3f8bce7d618417ea99d17c` совпадает с закреплённым.
- Файлов: 52. Принято без изменений: 13. Принято после пустых строк: 0. Пропущено по незакрытому уровню (код 13): 39, из них принято с закрывающими строками: 39. Пропущенных пустых строк: 0, из них одноуровневых: 0. Других отказов: 0. Не разобрано: 0.
- Проверено целиком (канарейка на последней строке дала отказ 19): 52 из 52.
- Сформировано: 2026-12-07T10:31:54+00:00

## Другие отказы старого P0 (не код 13)

Нет.

## Пропущенные пустые строки (код 13; режим blank)

Нет.

## Пропущенные отказы по незакрытому уровню (режим skip)

| Файл | Первая строка | Закрывающих строк | Проверено целиком | Python-затравка принимает |
| --- | --- | --- | --- | --- |
| `lmx-dev/kernel-draft/kernel/arena.lm2` | 131 | 3 | да | да |
| `lmx-dev/kernel-draft/kernel/arrays.lm2` | 273 | 1 | да | да |
| `lmx-dev/kernel-draft/kernel/calls.lm2` | 31 | 5 | да | да |
| `lmx-dev/kernel-draft/kernel/checkpoint.lm2` | 36 | 1 | да | да |
| `lmx-dev/kernel-draft/kernel/child.lm2` | 30 | 5 | да | да |
| `lmx-dev/kernel-draft/kernel/clock.lm2` | 6 | 7 | да | да |
| `lmx-dev/kernel-draft/kernel/collection.lm2` | 36 | 30 | да | да |
| `lmx-dev/kernel-draft/kernel/deliver.lm2` | 44 | 13 | да | да |
| `lmx-dev/kernel-draft/kernel/execution_roots.lm2` | 22 | 1 | да | да |
| `lmx-dev/kernel-draft/kernel/executor.lm2` | 17 | 15 | да | да |
| `lmx-dev/kernel-draft/kernel/executor_mail.lm2` | 21 | 18 | да | да |
| `lmx-dev/kernel-draft/kernel/graph_transfer.lm2` | 31 | 25 | да | да |
| `lmx-dev/kernel-draft/kernel/manager.lm2` | 27 | 8 | да | да |
| `lmx-dev/kernel-draft/kernel/manager_running.lm2` | 34 | 5 | да | да |
| `lmx-dev/kernel-draft/kernel/message.lm2` | 21 | 7 | да | да |
| `lmx-dev/kernel-draft/kernel/orphan.lm2` | 22 | 13 | да | да |
| `lmx-dev/kernel-draft/kernel/ownership.lm2` | 42 | 6 | да | да |
| `lmx-dev/kernel-draft/kernel/platform.lm2` | 10 | 17 | да | да |
| `lmx-dev/kernel-draft/kernel/post.lm2` | 30 | 24 | да | да |
| `lmx-dev/kernel-draft/kernel/process_deadline.lm2` | 45 | 4 | да | да |
| `lmx-dev/kernel-draft/kernel/records.lm2` | 21 | 12 | да | да |
| `lmx-dev/kernel-draft/kernel/reparent.lm2` | 20 | 20 | да | да |
| `lmx-dev/kernel-draft/kernel/retention.lm2` | 12 | 22 | да | да |
| `lmx-dev/kernel-draft/kernel/running_lane.lm2` | 23 | 2 | да | да |
| `lmx-dev/kernel-draft/kernel/running_work.lm2` | 42 | 4 | да | да |
| `lmx-dev/kernel-draft/kernel/runtime_records.lm2` | 26 | 6 | да | да |
| `lmx-dev/kernel-draft/kernel/schedule.lm2` | 29 | 4 | да | да |
| `lmx-dev/kernel-draft/kernel/service.lm2` | 18 | 13 | да | да |
| `lmx-dev/kernel-draft/kernel/settle.lm2` | 14 | 12 | да | да |
| `lmx-dev/kernel-draft/kernel/tables.lm2` | 26 | 5 | да | да |
| `lmx-dev/kernel-draft/kernel/thread.lm2` | 25 | 26 | да | да |
| `lmx-dev/kernel-draft/kernel/thread_mail.lm2` | 31 | 10 | да | да |
| `lmx-dev/kernel-draft/kernel/turn.lm2` | 12 | 7 | да | да |
| `lmx-dev/kernel-draft/kernel/types.lm2` | 68 | 14 | да | да |
| `lmx-dev/kernel-draft/tests/mail.lm2` | 41 | 4 | да | да |
| `lmx-dev/kernel-draft/tests/memory.lm2` | 50 | 3 | да | да |
| `lmx-dev/kernel-draft/tests/ownership.lm2` | 17 | 7 | да | да |
| `lmx-dev/kernel-draft/tests/running.lm2` | 12 | 3 | да | да |
| `lmx-dev/kernel-draft/tests/thread.lm2` | 24 | 4 | да | да |

## Принято старым P0 без изменений

- `lmx-dev/kernel-draft/kernel/graph.lm2`
- `lmx-dev/kernel-draft/kernel/layout.lm2`
- `lmx-dev/kernel-draft/kernel/names.lm2`
- `lmx-dev/kernel-draft/kernel/thread_tls.lm2`
- `lmx-dev/kernel-draft/tests/acceptance.lm2`
- `lmx-dev/kernel-draft/tests/arrays.lm2`
- `lmx-dev/kernel-draft/tests/base.lm2`
- `lmx-dev/kernel-draft/tests/executor.lm2`
- `lmx-dev/kernel-draft/tests/executor_mail.lm2`
- `lmx-dev/kernel-draft/tests/graph_tables.lm2`
- `lmx-dev/kernel-draft/tests/names.lm2`
- `lmx-dev/kernel-draft/tests/physical.lm2`
- `lmx-dev/kernel-draft/tests/places.lm2`
