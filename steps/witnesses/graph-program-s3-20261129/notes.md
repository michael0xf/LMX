# S3 структурного вызова: подкоманда `graph-program` — расписка

Срез S3 первого приоритета v3 ([структурные вызовы](../../../next_core_tasks_v3.md#call-semantics-first-20261129)),
дизайн — `dev/structural_call/opus/DESIGN-STRUCTURAL-CALL.md`, раздел 6 (согласован Fable, раздел 10 проверки
`dev/structural_call/fable/REVIEW-DESIGN-STRUCTURAL-CALL.md`). Код — Sonnet по заданию opus
(`dev/structural_call/opus/SONNET-S3-GRAPH-PROGRAM-TASK.md`; патч `dev/structural_call/sonnet/s3/graph-program.patch`,
SHA-256 `a0c2b1c2…`); просмотр, сборка, приёмка и публикация — opus. Повторный запуск обоих бинарников и сверку
записей провёл Codex (`OPUS-CODEX-S3-BUILD-20261129-01`).

**S3 принимает сборочный маршрут**: штатная команда строит запускаемую программу из одного исходника `.lm2` чистым
графовым путём. Контроли `SumContext` и `Box` остаются за общей реализацией (S0–S2) и здесь не заявлены.

## Что сделано

- `selfbuild/tools/build.lm2`: `bld_graph_program` — `graph_trans emit SOURCE OUT/p.lm1 native` → `l1trans` (рабочий
  каталог `STAGE/src`) → `gcc -c` через `bld_cflags(…, "-O2 -fstrict-aliasing", 1, 1, 0)` с крюками драйвера →
  компоновка `p.o`, `driver.o`, `l2_libc.o` в `OUT/p-prod.exe`; шаги и хеши — в `OUT/record.txt`; существующая запись —
  отказ. Ничего не запускает. `bld_graph_check` не изменена (её перевод на те же шаги — после этой приёмки).
- `selfbuild/tools/lmxtool_methods.lm2`: разбор `graph-program REPO STAGE BASE FRONTEND RUNTIME-DIR GRAPH-EXE SOURCE
  OUT` и строка usage.
- `selfbuild/inputs.sha256`: строки двух изменённых модулей.
- `to_fable2_fast_build.md`: форма команды.

## Сборка и приёмка

Сценарии воспроизведения: `dev/structural_call/opus/s3_build.sh`, `dev/structural_call/opus/s3_accept.sh` (ожидания
записаны в нём до прогона). Стадия `build2/opus-s3/stage-s3-01` — копия принятой `stage-p0a4-02` (набор
`graph-parts-p0a402`, A4 `59867c678`; `selfbuild` с тех пор не менялся) с файлами патча; `verify` стадии — 0;
`build-self` под общим `machine.lock.d` и восстановленным guard — 0, 2,8 мин; новый инструмент
`opus-s301-tool01/lmxtool-tool.exe` — SHA-256 `00e52004514a8075…`.

Приёмка (Graph `d1da669c`, frontend `602a3c5b`, runtime `5df9544c`; пробы Sonnet
`dev/structural_call/sonnet/forms/route-b2/f1_literal.lm2` и `f6_arithmetic.lm2`):

| Проверка | Ожидание | Результат |
| --- | --- | --- |
| `graph-program` над `f1_literal.lm2` (`send: exit(exit_code: 7; …)`) | 0, запись шагов и хешей | 0; `record.txt` 33 строки; `p-prod.exe` `5d2c5b45…` |
| его `p-prod.exe 0 entry 7` / `0 entry 6` | 0 / не 0 | 0 / 1 |
| `graph-program` над `f6_arithmetic.lm2` (`code 3`, `exit_code: code + 4`) | 0 | 0; `p-prod.exe` `e1d36dfb…` |
| его `p-prod.exe 0 entry 7` / `0 entry 6` | 0 / не 0 | 0 / 1 |
| `graph-program` в каталог с `record.txt` | 1 | 1: «exists: a new directory for every attempt» |
| строка usage | называет `graph-program` | называет |

Итог: `S3-ACCEPT PASS` (13:44:37); блокировка снята в 13:44:37. Первая попытка сборки в 13:40 остановилась на шаге
стадии, до сборки («not a stage and a tree»: `d7_stage.py` ждёт корень дерева с `src/`), — `s3-00-stage-refused`.
Расписки — `build2/opus-s3/` (`s3-01.out`, `s3-01-accept.out`, `s3-01/accept/`).

## Что этим не заявлено

- Структурный вызов, `parent = 0`, контроли `SumContext\sum` и `Box` — срезы S0–S2.
- Перевод `bld_graph_check` на шаги `graph-program` — отдельный шаг с равенством вердиктов набора до и после.
- Бинарник остаётся программой тестового драйвера (`0 entry N`, `N` — ожидаемый код); программа без `send: exit` в
  бинарнике отказывает; именованный вход у обычного `emit` не находится (вне S3).
