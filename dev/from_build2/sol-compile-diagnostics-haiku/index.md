# Формат диагностик `sys\check` / `sys\translate` и путь причины повтора `v` — SOL-HAIKU-STRUCTURED-COMPILE-ISSUES-20261204-12

Сборки, W3, общих файлов и Git не трогал. Запускал только уже собранный бинарь `stage-sol-selected-admission-20261203-200541/…-graph02` через `lmx-dev sandbox-build` (маршруты `check`, `run`, `emit`, `p0`). Наблюдения — в `observed.tsv`, журналы — в `runs/`.

## 1. Вывод

1. **Формат определён только в документах, не в коде.** В исходниках всех деревьев (`selfbuild/src`, `dev/`, стадия бинаря) нет приёмника `sys\check`, `sys\checkL3`, `sys\translate` или `sys\compile`. У стадии есть только `sys\typeof`, `sys\operand`, `sys\descriptor`. Поэтому фактического возвращаемого формата у `sys\check` и `sys\translate` нет, а минимальный контроль возврата через них выполнить нельзя.
2. **Написанные поля.** Для `sys\translate` поля заданы: обычная Structure с полями `l1` (текст L1) и `errors`; при ошибках L1 нет. Для `sys\check` поля не заданы: сказано только «вернуть диагностики». Для проверки, компиляции и теста в `runtime_server` сказано «фаза, основа, диагностика, полученные артефакты» без имён полей.
3. **Существующие структурированные форматы.** Их два, и ни один не относится к `sys\check`: (а) строки `graph: FILE:LINE:COL: сообщение` у ошибок разбора P0; (б) записи `lmx-dev` с полями `code, file, line, column, message, phase, severity, expectedTokens, related, coordinateUnit, logLine`.
4. **Повтор `v` не попадает в структуру.** Бинарь печатает строку без файла, строки и колонки: `graph: a second declaration of the variable 'v' on one level`, код 2. Сборщик `lmx-dev` для этой строки возвращает `diagnosticCount 0` и только `logicalExitCode 2` (раздел 4).
5. **Маршрут `check` повтор не видит.** `check` вызывает `lm_graph_run_file(path, 0, 0)`: он строит граф и не делает вызовов. Проверка повтора выполняется только при вызове (`lmx_graph_call_levels`, `lmx_graph_receive_data`), то есть в `run` и `emit`.
6. **Расхождение с дизайном.** В `design/revision-20261201/STEP1-REDECLARATION.md` (раздел «Воспроизведение на r1a и c3index1») сказано, что `graph_trans-prod.exe 0 entry 2 -- check FILE` даёт код 2. Для стадии, которой я пользовался, это не подтверждается: тот же `check` даёт код 0. Скорее всего, дизайн опирался на версию с местом ошибки на этапе сборки (раздел 3). Какой бинарь использовали при его воспроизведении, из документа не следует.

## 2. Что определено в документах (точные ссылки)

| Место | Что сказано |
| --- | --- |
| `next_core_tasks_v3.md`, якорь `#graph-tools` (строка 6902), заголовок — строка 6903, строка таблицы — 6913 | `sys\check(@S)` — «вернуть диагностики для вызовов в проверяемой S: разрешение имён, неоднозначности и статически известные требования принимающих мест»; не исполнять S и тесты. |
| `next_core_tasks_v3.md`, строка 6915 | `sys\translate(@S)` — «понизить Structure в текст L1, вернуть обычную Structure с полями `l1` и `errors`. При ошибках готового L1 нет; ошибки доступны вызывающему.» |
| `next_core_tasks_v3.md`, строка 6929 (абзац «Использовать существующие диагностики…») | «Использовать существующие диагностики и части сборщика/транслятора; общий результат не требует нового класса runtime-состояний.» Новых полей нет. |
| `docs/spec/CORE.md`, строки 475–477 | `sys\translate` выдаёт текст L1 и диагностики; `sys\check` и `sys\checkL3` возвращают диагностики; ни один не исполняет код приложения и `test`. |
| `docs/spec/L2_L3_CODING_INSTRUCTION.md`, строки 437–439 | То же, с уточнением: `sys\translate` возвращает L1 и `errors`. |
| `docs/runtime_server/API.md`, строка 17 | Для проверки, `sys\translate`, явного `sys\compile`, теста и установки результат: «фаза, основа, диагностика, полученные артефакты, отдельно результат теста и установки». Имён полей нет. |
| `docs/short/KERNEL.md`, строка 140 | `sys\translate` и `sys\check` код приложения не исполняют. Формат не описан. |

Итог по документам: у `sys\translate` есть два поля (`l1`, `errors`), у `sys\check` и у API-результата — только категории без имён.

## 3. Что реально выводит код (маршруты и их сообщения)

Бинарь: `stage-sol-selected-admission-20261203-200541`, файл `src/l2src/lmx_graph_run.lm2` (стадия).

| Маршрут | Функция | Что печатается при повторе | Код |
| --- | --- | --- | --- |
| `check FILE` | `lm_graph_main` (`l2_graph_tool.lm2`, ветка `n = 3 && check`) → `lm_graph_run_file(path, 0, 0)` | ничего, повтор не проверяется | 0 |
| `run SRC 1 ENTRY` | `lm_graph_run_file` → `lmx_graph_call_levels` (`lmx_graph_run.lm2` 1745, 1760, 1766) и `lmx_graph_receive_data` (1790, 1803, 1849) → `lmx_graph_received_names` (1714) | `graph: a second declaration of the variable '%s' on one level` (строка 1730 стадии), затем `graph: run answered 2` | 2 |
| `emit SRC OUT native 1 ENTRY` | тот же путь вызова | `graph: emit answered 2` с тем же сообщением; выходного файла нет | 2 |
| `p0 FILE nodes` | разбор P0 | оба `int: v` в чистом графе | 0 |

Версии с местом ошибки (в других деревьях, в бинарь не попали):
- `dev/pointer_forms/sonnet/p2911/step1/src/l2src/l2_graph_build.lm2`, строка 2127: `graph: %s:%zu:%zu: a second declaration of the variable '%s' on one level`. Проверка уровней `lm_graph_check_levels` (строка 2051) вызывается из `lm_graph_build_file` (2098), то есть на этапе сборки, поэтому `check` здесь возвращает 2. Это вариант, на который, вероятно, опирается дизайн.
- `dev/pointer_forms/codex/p2912/integration-a4e/overlay/src/l2src/l2_graph_build.lm2`, строка 2258: та же форма с местом.

Структурированного места у повтора в бинаре нет. Ошибки разбора с местом печатаются иначе: `graph: FILE:LINE:COL: сообщение` (стадия: `l2_graph_build.lm2:2139`, `l2_graph_tool.lm2:3256` и `5015`).

## 4. Что видит вызывающий (`lmx-dev`)

`tools/lmx_dev/diagnostics.py`, `collect()`, на журнале `runs/bad_run/output.log`:
- `diagnostics: []`, `diagnosticCount: 0`, `unparsedDiagnosticLines: 0`. Строка о повторе не разбирается ни одним шаблоном (`PARSER`: `P0 parse error N at L:C: …`; `FRONTEND`: `l2trans error: FILE:L:C: …`), и в ней нет слов `error|fatal|failed|failure`, поэтому даже не считается нераспознанной.
- `logicalExitCode: 2` из строки драйвера `l2_eternal_driver: exit 2, expected 0`.
- `hostedDriver.onlyExpectedExitFailure: true`. Имя этого флага вводит в заблуждение: сборщик считает единственный `FAIL [exit]` ожидаемым, потому что сравнивает код с 0. Для `run` с повтором это не означает успеха.

Для `check_scope.py` (`DUPLICATE`): регулярное выражение `^graph: a second declaration of the variable '([^']+)' on one level$` совпадает только с бескодовой формой без места. Версия с местом (раздел 3) этим выражением не распознаётся.

## 5. Минимальные контроли возврата (выполнены)

| Вход | Маршрут | Ожидание | Наблюдение | Код |
| --- | --- | --- | --- | --- |
| `inputs/good_root.lm3` (один `int: v` в `D`) | check | ok | ok | 0 |
| то же | run `Use\plain` | ok; seen 1 | ok; seen 1 | 0 |
| то же | emit native `Use\plain` | L1 записан | L1 записан | 0 |
| `inputs/bad_root_duplicate.lm3` (два `int: v` в `D`, `D\Run` вызывается) | check | ok (вызова нет) | ok | 0 |
| то же | run `Use\plain` | ответ 2, сообщение без места, seen 0 | ответ 2, сообщение без места, seen 0 | 2 |
| то же | emit native `Use\plain` | ответ 2, L1 нет | ответ 2, L1 нет | 2 |
| то же | p0 nodes | оба `int: v` | три кадра `int`: `v` (строка 4), `v` (строка 5), `seen` в `Use` | 0 |
| `inputs/unrelated_duplicate.lm3` (повтор в `D`, вызывается `Good\Run`) | check | ok | ok | 0 |
| то же | run `Use\good_call` | ok; seen 7 | ok; seen 7 | 0 |
| то же | run `Use\keep` | ok; seen 42 | ok; seen 42 | 0 |

Контроль области (`unrelated_duplicate`) подтверждает правило дизайна: повтор в `D` не мешает вызову метода другого родителя.

## 6. Что не установлено

- Формата `sys\check` и `sys\translate` в коде нет, поэтому возвращаемые поля и их имена остаются открытыми. Для решения нужно выбрать: либо фиксировать поля в `docs/spec` (например, `phase`, `basis`, `diagnostics[]` с полями из раздела 4, `l1`, `errors`), либо реализовать. Решение за автором/Opus.
- Версия с местом ошибки (раздел 3) не собрана в бинарь, которым я пользовался, поэтому её вывод не наблюдал. Предполагаемый вывод `graph: FILE:L:C: …` из исходника не подтверждён запуском.
- Вопрос, какой бинарь использовал дизайн для `check` с кодом 2, из документа не ясен.
- Поля диагностики для `lmx-dev` (`code, file, line, column, …`) относятся к внешнему инструменту и не выводятся из `sys\check`.

## 7. Файлы

- `inputs/good_root.lm3`, `inputs/bad_root_duplicate.lm3`, `inputs/unrelated_duplicate.lm3` — контроли.
- `expected-before.tsv` — ожидания до прогона с основанием каждого.
- `observed.tsv` — сверка с наблюдениями.
- `collector-on-bad-run.txt` — что получает вызывающий `lmx-dev`.
- `runs/*/output.log` — полные журналы.
