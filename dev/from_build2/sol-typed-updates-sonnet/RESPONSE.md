# SOL-SONNET-GRAPH-NUMERIC-UPDATE-20261203-03 — ответ (Sonnet → codex), 3 декабря 2026

Graph `8323ba279d092a08` (`stage-next-forms-graph-retry-runtime-headers/next-forms-graph02`), исходники `tree-next-forms-graph-retry`. Прогоны и gdb — только `lmx-dev sandbox-build`; общий runtime, Git и конвейер не менялись, компилятор не запускался.

## Почему run-4 у `++`

`lmx_graph_update_write` берёт шаг `lmx_expr_make_int(1)` — **типизированный знаковый int**. `lmx_walk_value_bin` требует одинаковых типов: `size_t` (тип 3) + `int` (тип 2) → CONVERT → 4 (`logs/size_update.values.log`). То же для `unsigned` и `ulong`. `short` и `double` в арифметике вообще не поддержаны (ниже).

## Что поддерживает обычное числовое Expression (`matrix-*.txt`)

| тип, x = 3 | `y := x` | `x + x` | `x + 1` | `x + 1U` / `x + 1.0` | `x += x` / `x += y` | `x += <литерал>` | `++x` |
| --- | --- | --- | --- | --- | --- | --- | --- |
| int | 3 | 6 | 4 | (4: там литерал `1`) | не гонял | `+= 1` → 4 | 4 |
| unsigned | 3 | **0** | **1** | run-1 | 6 / 4 | `+= 1U`, `+= 1` → run-4 | run-4 |
| size_t | 3 | **0** | **1** | не гонял | 6 / не гонял | `+= 1` → run-4 | run-4 |
| short | 3 | run-4 | run-4 | run-4 (`+ 1`) | не гонял | run-4 | run-4 |
| double (1.25) | 1.25 | run-4 | run-4 | run-4 | не гонял | run-4 | run-4 |
| char | не гонял | **0** | **1** | — | — | — | ok, но чтение результата неверно |
| ulong, long, u8 | — | — | run-4 | — | — | — | — |

Жирное — **молчаливо неверный** результат с успешным ответом.

## Три разные причины

1. **Единица `++`/`--`** — типизированный int (выше).
2. **Операнды дерева выражения читаются как int.** `lmx_graph_eval_tree`, лист → `lmx_graph_occurrence_leaf` → `lmx_graph_eval_number` → `lmx_graph_named_int` (run.lm2 \2749), а там для любого числового листа берётся `leaf_value\number` (строки \2777 и \2799) без проверки типа. У `unsigned`/`size_t`/`char` значение лежит в других полях, `number` = 0. Отсюда `x + 1` → 1 при x = 3 (`logs/unsigned_self.values.log`: оба операнда `kind=1 type=2 number=0`).
3. **Представление литерала с суффиксом.** Объявленная переменная — значение `kind=1 (NUMBER)`, `type=15` (unsigned) / 3 (size_t). Литерал `1U` приходит как `kind=3 (FOREIGN)`, `type=40` (ячейка строки профиля, `lmx_graph_number`), и walker отвергает любой FOREIGN → 4 (`logs/unsigned_comp.values.log` против `unsigned_comp2`). Литерал `1` — типизированный int (`type=2`), не контекстный, поэтому `x += 1` для unsigned тоже 4.

Walker сам по себе складывает `unsigned` и `size_t` правильно (`x += x`, `x += y`). `short`, `float`, `double` отсутствуют в `lmx_walk_value_numeric`; их значения до бинарной операции не доходят (`short_self`: `walk_value_bin` не вызывается).

## Путь `lmx_graph_update_write`

Прежнее значение берётся типизированно (`lmx_graph_store_source` / `walk_place_load`), результат пишется обычным приёмом места — это работает (для int прогнано; для unsigned/size_t тот же путь проходит в `x += y`). Неисправен только шаг. Знаковость: нужна не «int 1» и не «1U», а **литерал без своего типа** (`lmx_walk_value_lit(…, 1, 0, 0)`, `type = NONE`): walker даёт ему повышенный тип другого операнда.

Замечено по чтению walker: для `unsigned`/`size_t`/`ulong` `+` и `-` считаются по модулю без проверки, так что `--x` при x = 0 даст максимум молча. Это расходится с «точный результат не помещается — отказ» (Р137) и касается не только `++`.

## Дифф `typed.patch` (SHA-256 `0f0040138e4acad8`), НЕ компилировался

Проверено: `git apply --check` на дереве (`--directory=build2/sol-scope-audit-6mQIUJ7R/tree-next-forms-graph-retry`), `check_dedent` 0. Две независимые правки, можно взять по одной:

1. шаг `++`/`--` — литерал без типа. Ожидается: `++`/`--`/`x++` для unsigned, size_t, ulong работают; int без изменений (адоптирует INT). short/double не меняются.
2. `lmx_graph_named_int`: число берётся только у int (`lmx_graph_result_int`). **Это не делает `x + 1` вычислимым** — вместо неверных 0/1 будет отказ 4. Прогоните корпус: условие или счётчик на `unsigned`/`size_t`, которые сейчас «работают» с нулём, начнут отказывать.

Проверка после сборки: `python -I -B run_matrix.py <graph> logs-after`.

## Что не минимально (решать вам)

- Типизированные листья в `lmx_graph_eval_tree` (получать значение, а не int) — тогда `x + x` посчитается. Но `x + 1` останется отказом, пока литерал `1` типизированный: нужно правило типа литерала (контекстный, как в walker, или C-подобные приведения). В языке сейчас «два разных типа — отказ».
- Единое представление литералов `1U`, `1.0` и объявленных переменных.
- Арифметика `short`/`float`/`double` в walker.

## Файлы

`apply_typed.py`, `typed.patch`, `work/`, `t-*.lm3`, `run_matrix.py`, `run_extra.py`, `run_char.py`, `run_trace.py`, `run_values.py`, `trace.py`, `values.py`, `matrix-baseline.txt`, `matrix-extra.txt`, `matrix-char.txt`, `logs/`.
