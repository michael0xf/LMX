# Приёмка `sys\compile` для 29.11.1 — существующие входы, проверка и недостающий контроль — SOL-HAIKU-COMPILE-ADMISSION-CASES-20261204-11

Сборки, W3, общих файлов и Git не трогал. Прогоны только через `lmx-dev sandbox-build` с бинарём `sol-selected-admission-20261203-200541` (graph02). Сверка записана в `observed.tsv` и `expected.tsv`; сами результаты — в `runs/`.

## 1. База

- `b27c79936` существует, но меняет плотные массивы в `l2_graph_tool.lm2`, `expression-grouping-20261203/README.md` и `dense-array/*`. `sys\compile` он не трогает. Отметка в запросе как «база» — по смыслу совпадает с текущим `main` только для этих файлов.
- `from_astra.md`, строки 7–11 и 69: требования к контролям `keep`, `select`, повторам и `Run`.
- `next_core_tasks_v3.md` строка 363 (`expression-composition-20261203`): сообщение о записи `sol-selected-admission-20261203-200541` — `@Case\keep` и `p` дали 117 в interp, native и forced; оба входа с `sys\compile` дошли до отказа в разрешении имени `sys` до связывания аргументов (это пересказ плана, сам журнал по `sys` в этой папке не найден).
- `design/revision-20261201/STEP1-REDECLARATION.md`, раздел «Приёмка»: чистый граф с повторами строится и читается по индексу; два объявления одной переменной на одном уровне исполняемого CODE — ошибка; `p0 FILE nodes` и `graph_trans-prod.exe 0 entry 2 -- check FILE` дают код 2.

## 2. Существующие входы (`dev/pointer_forms/codex/p2911/`)

| Вход | Что проверяет | Ожидание в проверке |
| --- | --- | --- |
| `selected_fn_admission.lm3`, `selected_reference_admission.lm3` | `Case\keep` (`seen 42`), `Case\select` с недопущенным `Model(char: missing)` | `keep` ok; `select` run-4 и emit-4 (`seen 0`); исправленный вариант — ok |
| `selected_emit_methods.lm3` | `keep` 42, `take` с `used()` | — |
| `selected_sibling.lm3` | два `int: v` в родителе `Run`, вызовы `plain`, `named`, `keep` | `check` с полями `int: v 1`, `int: v 2` (`check_scope.py`, `cases()`); `Use\plain` и `Use\named` — повтор `v` (`DUPLICATE`), `Use\keep` — `seen 42` |
| `compile_address_operand.lm3` | прямой адрес `@Case\keep` в `probe` и `sys\compile(@Case\keep)` | witness `steps/witnesses/opus-2911-shallow-copy-20261203/compile-address-operands.tsv`: row 2 `Probe\run` ok, `seen 117`; row 3 `Trial\run` run-3, `after 0` |
| `case_selected_duplicate.lm3` | `select` с двумя `int: v`; **до сих пор не подключён ни к одной проверке** | подключён здесь (см. раздел 4) |
| `check_selected_admission.py` | матрица: операции `check`, `run`, `native`, `forced`; ожидаемые фазы и поля (строки 31–51 скрипта) | ожидания по строкам; полный прогон не выполнялся (см. раздел 5) |

Пробный вход с готовым указателем (`p`) и `sys\compile(p)` в корпусе **не был**. Добавлен `inputs/ready_p_keep.lm3`: структура и `probe` взяты из `compile_address_operand.lm3`, аргумент передаётся через `@: p Case\keep` (принятая форма указателя на путь: `selfbuild/tests/graph/construction_path_ambiguous.lm3`, `@: p S\f`).

## 3. Команда проверки, фаза, маркеры — отдельно от временного CLI emit

- **Фактическая проверка** — `python -I -B dev/pointer_forms/codex/p2911/check_selected_admission.py GRAPH NEW_DIR`. Внутри `observe()` (`check_scope.py`): `lmx-dev.exe --root ROOT sandbox-build --cwd FOLDER -- GRAPH 0 entry 0 -- <op> …`, где `<op>` — `check SRC` (без входа), `run SRC 1 ENTRY` или `emit SRC OUT native|forced 1 ENTRY`.
- **Фаза** — из строки журнала `graph: (build|run|emit) answered N`: фаза `run-N` или `emit-N`; `ok`, если код 0 и есть маркер `l2_eternal_driver: 42 checks, 0 roots`; иначе `exit-N`.
- **Маркеры поля** — блок `GRAPH-AFTER-BEGIN…END`; для повтора — строка `graph: a second declaration of the variable 'v' on one level`; **наличие L1** — файл `OUT` от `emit`.
- **Временный CLI emit** (`emit … native|forced`) — только выдаёт L1. Он **не** выполняет вход и **не** проверяет `sys\compile`: см. таблицу `observed.tsv`, `Trial\run` с `sys\compile(p)` при `emit` даёт код 0 и пишет L1, а `run` того же входа даёт run-3.
- Для оболочки: вход с обратной косой чертой нужно передавать в одинарных кавычках (`'Probe\run'`), иначе bash съедает `\r` и вход не находится (`entry … is not found`). Этот сбой был у меня в первом прогоне, в результатах его нет.

## 4. Наблюдения (`observed.tsv`)

| Вход | Операция | Ожидание | Наблюдение | Вердикт |
| --- | --- | --- | --- | --- |
| `ready_p_keep` | `check` | ok, `seen 0`, `entered 0` | ok, `seen 0`, `called 0`, `entered 0` | совпало: проверка ничего не выполняет |
| `ready_p_keep` | `run 'Probe\run'` | ok, `seen 117`, `entered 1`, маркер `keep` 117 | то же | совпало: готовый `p` даёт тот же адрес, что и прямой `@Case\keep` |
| `ready_p_keep` | `run 'Trial\run'` (`sys\compile(p)`) | run-3, `after 0` | `answered 3`, `after 0`, маркер `keep` 17 | совпало с witness row 3 |
| `ready_p_keep` | `emit native 'Probe\run'` | ok, L1 | код 0, L1 записан | совпало |
| `ready_p_keep` | `emit native 'Trial\run'` | (не предсказано) | код 0, L1 записан | расходится с `run`: эмиссия не проверяет `sys\compile` |
| `case_selected_duplicate` | `p0 nodes` | оба `int: v` в чистом графе | `int: v 1` и `int: v 2` в теле `select` | совпало: повторы сохраняются |
| `case_selected_duplicate` | `run 'Case\keep'` | ok, `seen 42` | ok, `seen 42` | совпало |
| `case_selected_duplicate` | `run 'Case\select'` | run-2 `'v'`, без записи | `answered 2`, `a second declaration of the variable 'v' on one level`, `seen 0` | совпало |
| `case_selected_duplicate` | `emit native 'Case\select'` | emit-2 `'v'`, без L1 | `answered 2` с тем же сообщением, L1 нет | совпало |

## 5. Что не установлено

- Причина `run-3` у `sys\compile(p)`: в журнале нет диагностики, кроме `answered 3` и строки `run: sys\compile(p)` в теле. Что отказ именно в разрешении имени `sys`, как написано в плане, этими прогонами не подтверждено.
- Эмиссия не доказывает корректность `sys\compile`. Для приёмки `sys\compile` нужна проверка `run`, а не `emit`.
- Эффект при компиляции (`keep` не исполняется) проверен `check` (поля AFTER до исполнения) и `run`: `seen 42` появляется только при запуске `keep`. Прямого наблюдения «компиляция не меняет состояние» нет, потому что `emit` не печатает состояние.
- Полная матрица `check_selected_admission.py` здесь не запускалась: прогнаны только недостающие контроли и подключённый повтор.

## 6. Файлы

- `inputs/ready_p_keep.lm3` — новый контроль с готовым `p`.
- `expected.tsv` — ожидания до прогона, со ссылками на источники.
- `observed.tsv` — ожидание против наблюдения.
- `runs/*/output.log` — полные журналы, `runs/*/out.lm1` — не созданы для ошибочных `emit`; для `ready_emit_native_*` L1 записан.
