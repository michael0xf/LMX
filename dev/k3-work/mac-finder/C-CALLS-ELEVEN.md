# C-CALLS-ELEVEN: одиннадцать программ подсчёта (mac-finder, только поиск)

Для mac. Основа: `main` после `git pull --ff-only` (2026-12-24). Ничего не менялось и не собиралось.

Что значит «останавливается»: в результатах подсчёта (`dev/k3-work/haiku/count/RESULT-f9373e0f9-root.tsv`, последний прогон) у каждой программы стоит не имя `c.…`, а причина отказа интерпретатора (`refuse` в `lmx-dev/kernel-3/kernel/interpreter.lm2`). Имя C-функции в результатах не записано. Поэтому ниже две части: что реально вызывает программа в своём файле, и какая причина отказа записана в прогоне.

## Таблица: программа | вызов | форма | есть в ядре

| программа (файл) | вызов `c.…` | форма (аргументы) | есть в `kernel/` (без tests): да/нет (file:line) |
|---|---|---|---|
| `running_endless` (`programs/running_endless.lm2:19`) | `c.exit(5)` | 1 аргумент, литерал `5` (`num`) | **нет** в этой форме. В ядре `c.exit` один раз: `kernel/platform.lm2:67` `c.exit(code)`, аргумент — переменная `code :int`, не литерал |
| `running_operation` (`programs/running_operation.lm2:23`) | `c.exit(5)` | то же | то же: нет в этой форме, см. `platform.lm2:67` |
| `running_continue` (`programs/running_continue.lm2`) | нет `c.…(` в файле | — | — |
| `running_nested` (`programs/running_nested.lm2`) | нет `c.…(` в файле | — | — |
| `mail_admit_ends` (метод `ends` в `tests/mail_admit.lm2:13`) | `c.exit(5)` (строка 23) | то же, что у `running_endless` | то же: нет в этой форме |
| `signs_table` (`tests/signs_table.lm2`) | нет `c.…(` в файле | — | — |
| `conversion_memory` (`tests/conversion_memory.lm2`) | нет `c.…(` в файле | — | — |
| `parser_random` (`tests/parser_random.lm2`) | нет `c.…(` в файле | — | — |
| `catalogue_calls_start` (`tests/catalogue_calls_start.lm2`) | нет `c.…(` в файле | — | — (в прогоне исход `same`, отказа нет) |
| `join_index` (`tests/join_index.lm2:35`) | `c.snprintf(text 128U "shared :int %d\n…" i i i i i + 3 i)` | 9 аргументов: `id,num,str,id,id,id,id,expr,id`; `text :@char` | **нет** в этой форме (9 аргументов). Ближайшее: `kernel/l1_emit_expr.lm2:618` `c.snprintf(buffer 64U "%s%llu" sign coefficient)` — 5 аргументов |
| `l1_unit` (`tests/l1_unit.lm2:60`, 102, 133, 142, 153) | `c.strstr(printed "…")`, всего 16 вызовов | 2 аргумента `id,str` | **нет**: в `kernel/` `c.strstr` не встречается (все 26 вхождений в `tests/`) |
| `l1_unit` (`tests/l1_unit.lm2:71`) | `c.strcmp(rule "a call through a C place needs a function pointer type")` | 2 аргумента `id,str`; `rule :@char` | **да**: `kernel/interpreter.lm2:2580` `c.strcmp(state\rule "a place of this TYPE is not interpreted yet")` — та же форма `id,str` |
| `l1_unit` (`tests/l1_unit.lm2:37, 65, 149`) | `c.tls_target`, `c.tls_counter`, `c.__atomic_store` | только **внутри строк** (текст тестовой программы), вызовами в коде файла не являются | **нет**: `tls_target`, `tls_counter` в ядре не встречаются; `__atomic_store` (общая форма) в ядре нет, есть только `__atomic_store_4/8/1` |

Типы аргументов, которые я проверил по объявлениям рядом: `code :int` (`platform.lm2`), `text :@char` (`join_index.lm2:26`), `rule :@char` (`l1_unit.lm2:68`). Для остальных указаны только виды аргументов (литерал, строка, переменная, выражение), без типов.

## Причины отказа в прогоне (по программам)

Из `dev/k3-work/haiku/count/RESULT-f9373e0f9-root.tsv`:

| программа | исход | причина отказа (как записана в прогоне) | место `refuse` в `kernel/interpreter.lm2` |
|---|---|---|---|
| `running_endless`, `running_continue`, `running_nested`, `running_operation` | note (отказ) | «a path through a pointer to no Structure is not interpreted yet» | строки 546, 604 |
| `parser_random`, `signs_table`, `join_index`, `l1_unit`, `conversion_memory`, `mail_admit_ends` | note (отказ) | «a pointer to what the interpreter holds no record of» | строки 602, 1658, 2286 |
| `catalogue_calls_start` | same | 0 (отказа нет) | — |

Отказ — это сообщение интерпретатора, не вызов C-функции. Поэтому по этой таблице нельзя сказать, на каком именно `c.…` программа остановилась. Для этого нужен полный вывод прогона по каждой программе (файл `table-N.md` или журнал запуска), которого в `dev/k3-work/haiku/count/` нет.

## Что проверено и как

- Программы найдены в `lmx-dev/kernel-3/programs/` и `lmx-dev/kernel-3/tests/`; `mail_admit_ends` — метод `ends` в `tests/mail_admit.lm2`.
- Вызовы в программах взяты grep по `c.name(` в их файлах; ядро проверено по `lmx-dev/kernel-3/kernel/` (без `tests/`) тем же способом, что и в `C-CALLS.md`.
- Для `strcmp` и `strcmp`-форм в ядре совпадение по форме (`id,str`) проверено по аргументам, а не только по имени.
