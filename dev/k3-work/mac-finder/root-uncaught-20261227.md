# Корневой код и непойманные throws — опись (27 декабря 2026)

Заказчик: mac-sonnet по заданию opus. Только поиск, ничего в ядре не менялось.
Срез: `main` на момент проверки (`origin/main` 10d06e8d0), файлы в `lmx-dev/kernel-3/tests` и `lmx-dev/kernel-3/programs` (включая подпапки), строки `tools/lmx_dev/acceptance_cases.tsv` (2611 строк), книги `dev/k3-work/astra-web/books/**/*.lm2` (88 файлов).

## Правило (как поняли)

Программа меняет ответ со значения на отказ, если код вне методов (для строки таблицы — тело входа `X\run`) вызывает метод с `throws:` (прямо или через `copy(@…\throws)`), и вызов не покрыт `catch:` того имени.

Источник правила — раздел «Section 70» в `dev/k3-actors/fable/WALK-NOTES-20261222.md`. На диске этого текста нет: по фразе и по `Section 70` в файле ничего не найдено. Проверка выполнена по описанию из письма.

## Метод

Скрипт: `/private/tmp/claude-501/s/794817755843/scratchpad/root_uncaught.py` и `run_all.py` (результаты `rows.json`, `books.json`, там же).

- Методы — группы с `return:` или `throws:` среди детей.
- `throws:` с `copy(@X)` читается по именам под группой X; если имени нет, отмечается как `?unresolved`.
- Вызов в теле метода считается покрытым, если рядом (тот же блок или внешний блок того же метода) стоит `catch:` с именем каждого `throws:` вызываемого метода. Вариант «catch до вызова» помечен отдельно (`before`).
- Вызовы внутри `post:` не считаются корневыми.
- Вызовы, чей аргумент исполняет вызываемый метод с собственным `catch:` (`Loop\cycle(item :int DEFERRED_LOOP\next())`, `cycles\iterate(iteration := …)`), исключены вручную.

## Строки таблицы

Всего строк 2611. Файлы с `throws` у методов: 91. Остальные ≈2520 строк не содержат `throws` и не могут измениться.

### A. Однозначно меняются со значения на отказ

Нет. Все неясные случаи ниже.

### B. Нужна проверка руками (`throws` через `copy(@…)`, имена не прочитаны)

| строка таблицы | файл | вход | ожидание | вызов (строка) | имя отказа | комментарий |
|---|---|---|---|---|---|---|
| throws_depth | tests/throws_depth.lm2 | ThrowsDepth\run | 0 | `below` (55, 63) | не разобрано: `copy(@(Middle\below\throws))` и др. | имена в многострочном блоке |
| throws_chain | tests/throws_chain.lm2 | ThrowsChain\run | 0 | `go` (567) | `Deep` и `ChainStep*\go\throws` | цепочка из ~100 копий |
| throws_copy_operator | tests/throws_copy_operator.lm2 | ThrowsCopyCheck\run | 21 | `run` (13) | не разобрано | корень вызывает `ThrowsCopyOperator\run()` |
| empty_named_list | programs/empty_named_list.lm2 | EMPTY_NAMED_LIST\run | 7 | вход сам объявляет `throws: copy(@SharedFailures)` | не разобрано | вход — корневой вызов |

### C. Непойманные только перед вызовом (позиция catch)

| строка таблицы | файл | вход | ожидание | вызов | имя отказа | комментарий |
|---|---|---|---|---|---|---|
| catch_before_call | tests/catch_before_call.lm2 | CatchBeforeCall\run | 0 | `checkedValue` (30) | `RetryInput` | `catch:` стоит раньше вызова в том же блоке |
| catch_break | tests/catch_break.lm2 | CatchBreak\run | 0 | `step` (33, 47) | `Halt` | `catch:` раньше вызова |
| l2_block_throws | tests/l2_block_throws.lm2 | L2BlockProbe\run | 7 | `get` (16) | `Negative` | `catch:` раньше вызова |

Если правило требует `catch:` после вызова, эти три строки меняются. По тексту «не покрыт catch того имени» они покрыты.

### D. Уже ждут отказ (не меняются)

- group_return_not_written (ожидание refused:15): вызов `run` на строке 27.
- root_e099 (ожидание refused:15): вызов `run` на строке 23.

### E. Ложные срабатывания (отсеяны)

- deferred_loop (ожидание 4) и deferred_loop_first (ожидание 1): `Loop\cycle(item :int DEFERRED_LOOP\next())` — аргумент выполняет `cycle`, у которого есть `catch: Stop: break`. Покрыто.
- rule_s1316_01a (ожидание 0, `programs/rules`): `cycles\iterate(iteration := (item :int Probe\next()))` — `iterate` ловит `Stop`. Покрыто.

## Книги `dev/k3-work/astra-web/books/**`

- Файлов с `throws:`: 88.
- Файлов с методом, у которого есть `throws:`: 24.
- Вызовов throws-методов из кода вне методов: 0.

Вне скрипта не проверено: книги могут вызывать через метод входа (`main`), который в правило не входит по описанию.

## Ответ по числу

- Однозначно меняются: 0 строк таблицы, 0 книг.
- Для проверки руками: 4 строки (B).
- Меняются, если позиция catch важна: 3 строки (C).
- Уже ждут отказ: 2 строки (D).

## Что не сделано

- Раскрытие `copy(@…)` для многострочных блоков имён и цепочек (B).
- Проверка по интерпретатору: здесь только текст программ, без запуска.
