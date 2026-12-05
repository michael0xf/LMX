# GROUPING-D — `sys\compile` до исполнения: ответы по фазам и место отказа

Request ID: **CODER-HELPER-S4-GROUPING-20261204-S4**. Дата: 4 декабря 2026. Только чтение; прогоны готовых бинарей.

## Норма

| источник | строка |
| --- | --- |
| обе пробы назначены планом | `next_core_tasks_v3.md:460` — «Сопоставить аргумент `@S` у пользовательского метода `f(@S)` и у `sys\compile(@S)`. P0 и Expression должны сохранить одинаковую форму аргумента при смене головы. Проверить, что `sys\compile(p)` при уже записанном указателе получает тот же адрес.»; `next_core_tasks_v3.md:474` — «Отдельно проверить настоящий `sys\compile(@Case\keep)`.» |
| что должен делать `sys\compile` | `next_core_tasks_v3.md:7070–7076` (п. 9 `#explicit-compilation-plan`): «sys\compile(@S) явно запускает построение/проверку чистого графа → L1 → C → машинную компиляцию и регистрацию полученных входов… Ошибки вернуть; не устанавливать неуспешный результат. S не исполнять, вычисляемые инициализаторы не запускать.»; таблица `next_core_tasks_v3.md:7127`: «Явно выполнить всю цепочку чистый граф → L1 → C → машинный код и зарегистрировать входы; вернуть результат/диагностики.» |
| запись состояния | `next_core_tasks_v3.md:476`: «Оба входа с `sys\compile` дошли до отказа разрешения имени `sys` перед связыванием аргументов. Проверка выполнения компиляции открыта.»; `about_current_step.md:65`: «\| 29.11.1 (выбранный вызов, `sys\compile`, машинная сигнатура) \| **в работе** \| раздел 2 \|» |

## Прежняя расписка

`steps/witnesses/expression-grouping-20261203/sys-compile-arguments.tsv` (сборка
`sol-selected-admission-20261203-200541`, 3 декабря; SHA-256 Graph
`7f12624c30104ea68008dd5388b1ebf73c81d061cc6140431f8d13f58ac8298a`, исходника
`48b9a15e734c21a4680d25104b7086fc3786fbcfb5878401c49d0505bf5abaff`): пользовательский метод получил один и тот же
адрес через `@Case\keep` и `p` (117 в трёх режимах); оба входа с `sys\compile` — `run-3`, native/forced остановили R0,
`after` и счётчики нулевые.

## Сегодняшние ответы по фазам (Graph `linux-s5-09`)

Исходник — `steps/witnesses/expression-grouping-20261203/sys-compile-arguments.lm3`, те же четыре входа; прогоны
4 декабря, логи в `dev/pointer_forms/helper/p2911/grouping-cases/run-20261204/` (graph-check — каталоги
`check/sys_probe`, `check/sys_pointer_probe`, `check/sys_trial`, `check/sys_pointer_trial`; сводка — `observables.tsv`).

| фаза | `sys\compile(@Case\keep)` (Trial\run) | `sys\compile(p)` (PointerTrial\run) | чем проверено |
| --- | --- | --- | --- |
| p0 | ok: голова `sys\compile` несёт те же четыре атома `@`, `Case`, `\`, `keep` (:30:21–30:27 дампа) | ok: голова `sys\compile` несёт один атом `p` (:46:21) | `graph_trans-prod 0 entry 0 -- p0 sys-compile-arguments.lm3 nodes` → exit 0 (`run-20261204/cap_syscompile_p0.log`); форма совпадает с головой пользовательского `probe(@Case\keep)` — пункт плана :460 о смене головы выполнен |
| check (построение) | ok: граф строится, ответа об отказе нет | ok | `-- check` → exit 0 (`cap_syscompile_check.log`); graph-check interp-фаза с ожиданием AFTER — PASS |
| run (interp) | **3** (неизвестное имя), эффектов нет: `marker` 17, `called` 0, `after` 0 | **3**; указатель к этому моменту записан и прочитан: `addressed` 17; `after` 0 | `run … 1 Trial\run` → `graph: run answered 3`; graph-check `sys_trial`/`sys_pointer_trial` PASS (AFTER = неизменённое состояние, ответ 3) |
| run (native) | R0 остановлен, состояние то же | R0 остановлен, `addressed` 17, `after` 0 | graph-check native: emit-check → L1 → C → gcc → запуск, выход 1, AFTER совпал — PASS (`check/sys_trial/native/run.log`, `check/sys_pointer_trial/native/run.log`) |
| run (forced) | R0 остановлен, состояние то же | R0 остановлен, `addressed` 17, `after` 0 | graph-check forced — PASS (`check/sys_trial/forced/run.log`, `check/sys_pointer_trial/forced/run.log`) |
| контекст: пользовательский адрес | `probe(@Case\keep)` — ok, `marker` 117, `seen` 117, `entered` 1 | `probe(p)` — ok, тот же 117 | graph-check `sys_probe`/`sys_pointer_probe` 3/3 PASS против AFTER с 117 (`expected/sys_probe.txt`) — приём адреса работает, отказ относится к имени компиляции |

Уточнение к формулировке «отказ разрешения имени `sys`»: имя `sys` сегодня **разрешается** — системный уровень
открывается на каждом обходе (`lmx_graph_system_open`, вызывается из `lmx_graph_receivers_open`), и `sys\check`
исполняется штатно: свежий контроль `sys\check(@Case\keep)` возвращает структуру диагностик без отказа
(`run-20261204/syscheck_contrast.log`, exit 0). Отвечает 3 отсутствующий **член** `compile`: тот же ответ даёт
заведомо несуществующий `sys\nosuch` (`run-20261204/sys_bad_member.log`). Запись 3 дек. «при разрешении имени
`sys`» — о пути головы `sys\compile` целиком, до связывания аргумента; наблюдение то же, уточнён шаг.

## Где живёт отказ

| факт | место |
| --- | --- |
| в системе зарегистрированы только `check` и `translate` | `dev/pointer_forms/helper/s5/src/l2src/lmx_graph_run.lm2:16905` (`lmx_graph_system_member … "check"`) и `:16907` (`"translate"`); члена `compile` нет; источник побайтно равен src стадии `linux-s5-09` |
| системный уровень открывается на каждом обходе | `lmx_graph_run.lm2:16894` (`fn: lmx_graph_system_open`), вызов — `:16990` (из `lmx_graph_receivers_open`) |
| сам отказ (ответ 3) | шаг пути `\compile` над разрешённым `sys`: `lmx_graph_step_in` `:5400` → `lmx_graph_step_slot` `:5230` → `lmx_graph_step_index` `:5192` (слово не найдено — возвращается число полей) → `lmx_graph_run.lm2:5412–5413` (`slot >= count` → `return: 3`); коды ответов: «3 an unknown name» — `:5479` |
| чем установлено | чтение кода + поведение: `sys\check` исполняется, `sys\compile` и `sys\nosuch` отвечают 3 до всякого эффекта (`calls`, `entered`, `after` нулевые). gdb на этой WSL-машине нет (проверено), точку ставкой не подтверждали |

## Что значит «Проверка выполнения компиляции открыта»

Строка плана :476 фиксирует результат 3 декабря: проверены **формы аргумента** (P0/Expression сохраняют `@S` при
смене головы с пользовательского метода на `sys\compile`, и `p` несёт тот же адрес) и **точка отказа** (имя
разрешается отказом до связывания аргументов). Само **выполнение компиляции** — цепочка «чистый граф → L1 → C →
машинный код», регистрация входов и возврат результата/диагностик по `next_core_tasks_v3.md:7070–7076` и `:7127` —
не реализовано и не проверено: сегодня вызов `sys\compile` не доходит ни до построения целевой проверки, ни до
трансляции, потому что члена `compile` в системе нет. Этим же местом в плане назначен порядок закрытия: остаток
группировки — «`sys\compile` до исполнения» (`next_core_tasks_v3.md:450`, пункт 6 очереди этапа), а состояние
29.11.1 — «в работе» (`about_current_step.md:65`). Сегодняшние прогоны ничего не изменили в этом состоянии:
ответы по всем трём режимам совпали с записью 3 декабря.
