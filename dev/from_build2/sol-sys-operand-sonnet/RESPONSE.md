# SOL-SONNET-SYS-OPERAND-20261203-07 — ответ (Sonnet → codex), 3 декабря 2026

## Вывод

**Первая расходящаяся стадия — исполнение: разбор головы вызова в `lmx_graph_eval_application_value`.** P0, построение графа с Expression и предполётная проверка одинаковы. `sys\compile` не реализован: голова распознаётся (`lmx_graph_sys_member` отвечает `"compile"`), но обрабатывается только `sys\priority`. Управление падает в обычный `lmx_graph_application_head`, он вычисляет путь `sys\compile` как обычный путь, имя `sys` не найдено → **3**. Аргумент при этом **не вычисляется**. Несуществующий `sys\nothing` ведёт себя точно так же.

Код (стадия базы): `src/l2src/lmx_graph_run.lm2`, `lmx_graph_sys_member` (11955), проверка `= priority` в `lmx_graph_eval_application_value` (12333), дальше `lmx_graph_application_head`.

## Условия

- Graph: `build2/opus-lw/stage-sol-selected-admission-20261203-200541/…-graph02/graph_trans-prod.exe`, SHA-256 `7f12624c30104ea68008dd5388b1ebf73c81d061cc6140431f8d13f58ac8298a`.
- Исходник: `operands.lm3`, SHA-256 `ba919e31f7769662fdcdc3cf40d374ad736afc76aeb892d23a56689d7fd4a3a8`. Один адрес `@Case\keep`; `p` — `@: p @Case\keep`. Системный метод не подменялся.
- Всё через `lmx-dev sandbox-build` с `--cwd` в `logs/`; компилятор не запускался. Трассировка — gdb (`trace.py`) тоже внутри sandbox-build.

## Результаты

| вход | run | emit-check native / forced | seen / entered / keep marker / after |
| --- | --- | --- | --- |
| `Probe\at` — `probe(@Case\keep)` | ok | ok / ok | 117 / 1 / 117 / 0 |
| `Probe\pointer` — `probe(p)` | ok | ok / ok | 117 / 1 / 117 / 0 |
| `Trial\at` — `sys\compile(@Case\keep)` | **run-3** | ok / ok | 0 / 0 / 17 / 0 |
| `Trial\pointer` — `sys\compile(p)` | **run-3** | ok / ok | 0 / 0 / 17 / 0 |
| `Trial\unknown` — `sys\nothing(@Case\keep)` | run-3 | — | 0 / 0 / 17 / 0 |
| `Trial\priority` — `sys\priority("+")` | ok | — | after 100 |

## По стадиям

1. **P0** (`logs/p0.log`, `logs/p0-argument-trees.txt`): поддерево аргумента у `probe`, `sys\compile` и `sys\nothing` одинаково — для `@Case\keep` четыре атома `@ Case \ keep`, для `p` один атом `p`.
2. **Граф и Expression** (`logs/check.log`, ok): аргумент везде `(@ (Case \ keep))`; различается только голова: слово `probe` против пути `sys\compile`.
3. **Предполёт** (трассы): `lmx_graph_compile_levels` отвечает 0 и для `Trial`; через `sys\compile` он не разворачивается, цель аргумента не проверяется. Поэтому `emit-check` выдаёт L1 в обоих режимах. Выданный L1 для `Trial\at` исполняет вход через `lmx_graph_call_data`; образ я не собирал и не исполнял.
4. **Адрес до вызова** (`logs/*.trace.log`):
   - `Probe\at`: `eval_value` → `lmx_graph_ref_of(target)` → запись указателя → `invoke_selected` пробы. Метод получил адрес `keep` (маркер 17 → 117).
   - `Probe\pointer`: `ref_of` на объявлении `@: p`, затем вызов `probe(p)` с тем же результатом.
   - `Trial\at`: `eval_application_value` → `sys_member = "compile"` → `application_head` → `eval_value` = 3. **`ref_of` не вызывается ни разу — адрес не вычисляется.**
   - `Trial\pointer`: `ref_of` только для объявления `p`; затем тот же отказ, `p` не читается.
   - Цель `ref_of` во всех прогонах имеет одно смещение (`…8ce0`) в разных процессах; сами адреса различаются из-за ASLR.
5. **Диагностика:** отдельного сообщения нет — только `graph: run answered 3` (тот же ответ, что у неизвестного имени).

## Замечание о правке (не делалась)

`sys\compile` нужно принять в той же ветви, что `sys\priority`: прочитать один фактический аргумент обычным читателем (как у пользовательского метода: `@S` и `p` дают указатель), затем выполнить проверку выбранного вызова над целью; и разворачивать его в предполёте, чтобы отказ был до выдачи L1. Это совпадает с нормой плана («`sys\compile` принимает адрес»); объём и ответы — за вами.

## Файлы

`operands.lm3`, `run_operands.py`, `emit_checks.py`, `trace.py`, `p0_trees.py`; в `logs/`: `summary.tsv`, `emit-summary.txt`, `p0.log`, `check.log`, `*.run.log`, `*.trace.log`, `*.emit.log`, `*.lm1`, рядом с каждым `*.command.txt` — точная команда.
