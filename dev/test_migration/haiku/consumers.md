# Потребители `l2src/tests/` и `dev/l2src_sandbox/tests/`

Исполнитель: haiku. Ревизия описи: `31e3e0679736da06f5ab4618144bca9a74326c21`. Правила: коммит `53025520a`
(решение Codex `SONNET-CODEX-TESTMIG-QUESTIONS-20261129-02`). Обход зависимостей — на коммите `53025520a`
([walk_predef.py](walk_predef.py), [reach-predef.tsv](reach-predef.tsv), [reach-predef-summary.txt](reach-predef-summary.txt)).
Числа `predef` по строкам из раздела 4 взяты из базы `2b3f59f0a` ([predef-consumers.tsv](predef-consumers.tsv)).
Размеры из [summary.tsv](../sonnet/summary.tsv): `l2src/tests` — 1346 файлов (1216 исходников),
`dev/l2src_sandbox/tests` — 3036 файлов (2831 исходник).

Поиск: `git grep` и `git show` по коммиту. Исключены свидетельства (`steps/witnesses`), история (`steps/*.md`,
`*/history/*`, `*.before`), черновики (`dev/structural_call`, `dev/test_migration`), `docs/tasks`, сами деревья.
Комментарии и документы не читают файлы, а только упоминают их.

Статусы: **в текущем наборе** — достижимо от действующего входа (обход §2) или входит в самостоятельную команду
с подтверждённым потребителем; **прежний ручной** — вызывается вручную или из документов, в списках не найден,
сохраняется до переноса в S8.5; **legacy** — сохранён, обычная языковая самосборка его не вызывает
([dev/README.md:22](../../README.md)); **история** — не читается сегодня; **комментарий** — не потребитель.

## 1. Потребители

| № | Потребитель (файл:строка на `53025520a`) | Что читает | Статус и основание |
| --- | --- | --- | --- |
| 1 | `tests/l2/suite.tsv:16` | `dev/l2src_sandbox/tests/unit_os_prologue.lm2` (строка `runs ... 7 nf`) | **в текущем наборе** (решение Codex). Единственный вход песочницы в штатном списке. Файл не содержит строк `predef` и `include`: его замыкание — он сам. |
| 2 | `selfbuild/tools/replay.lm2:537–574` (`replay_stage_shared`), вызов `:647` в `replay()` | `.h` и `.h.lm1` из `tests` переданного sandbox, копия в `work/l2src/tests/` | **компилируется в действующую самосборку**: `selfbuild/inputs.sha256:183` (`tools/replay.lm2`), `selfbuild/tools/build.lm2:4133`. Функция сама по себе не вызывается штатным входом (см. №4). |
| 3 | `tools/l2/replay.lm2:534–571` (`replay_stage_shared`), вызов `:640` | то же, что №2 | **прежний путь**: `tools/l2/inputs/tools.list:4` и `tools/l2/build.lm2:2690`. Не действует в действующей самосборке; учитывать в прежних проверках (решение Codex). |
| 4 | `replay()`: `selfbuild/tools/lmxtool_methods.lm2:1543` и `tools/l2/lmxtool.lm2:1347` (команда `replay`) | аргументы: таблица строк, sandbox, рабочий каталог | **нет подтверждённого потребителя**: вызова с корпусом в действующих списках и сценариях нет. В истории `steps/witnesses/fix177-20261023/replay177-01.command` команда вызвана через `suite` с `replay-177.tsv`, а `suite.lm2` вызова `replay()` не содержит. |
| 5 | самопроверки `replay`: `selfbuild/tools/lmxtool_methods.lm2:1199`, `tools/l2/lmxtool.lm2:1193` | собственный временный sandbox `rd/sandbox` с одним `tests/x.lm2` | **не читает корпус**: проверка на временной песочнице (`lmxtool.lm2:1183`). |
| 6 | `tools/run_walk_selftest.py:91` | регулярное выражение `"l2src/tests/([^"\s]+\.lm1)"` в исходниках; импорты из `l2src/tests` | **прежний ручной**: команда задокументирована в `dev/graph_interp/BODY_NODES.md:168–177` и `ADDR_RANGE_KINDS.md:76`. В списках не найдена. |
| 7 | `tools/build_l2src.ps1:530, 532, 541, 574` и `tools/build_l2src.py:51, 186, 195, 223` | строят `l2src/tests` (селфтесты, заголовки `header:tests/…`) | **legacy**: `dev/README.md:22`, обычный bootstrap их не вызывает. Полный перенос — долг S8.5. |
| 8 | `tools/l2_harness.ps1:1400` | заголовки `l2src/tests/` через `Step-Made ('header.tests.' + $base)` | **legacy** (как №7). |
| 9 | `l2src/run_foreign_alloc.ps1:11, 49` и `dev/l2src_sandbox/run_foreign_alloc.ps1:11, 49` | `tests/l2_foreign_alloc_selftest.lm1` (через `$PSScriptRoot`) и `l2src/tests/l2_foreign_alloc_selftest.lm1` | **прежний ручной**: на скрипт ссылается только комментарий `tools/ps51_proc.ps1:30`. |
| 10 | `tools/l2_s2_migrate_main.py:29–30` | переписывает `dev/l2src_sandbox/tests` **на месте** (`--check` только отчёт) | **прежний ручной, разрушающий**: в списках не вызывается. По корпусу не запускать (решение Codex и Q9). |
| 11 | `tools/run_vm_patha_smoke.ps1:258, 285, 315` | `SRC=dev/l2src_sandbox/tests/own_array_count_define.h.lm1` | **прежний ручной**: вызывающего нет. |
| 12 | `predef: "l2src/tests/…"`: 77 строк в `dev/l2src_sandbox/*` (в том числе `lmx_walk_stop_selftest.lm1:2`) и 41 строка в `l2src/*` (база `2b3f59f0a`) | фикстуры-заголовки | **вне обхода от действующих входов** (§2): ни одна не достижима. Ребра этих фикстур — рёбра зависимостей, но от входов они не идут (решение Codex). |

## 2. Обход от действующих входов (коммит `53025520a`)

Входы: 47 — все источники реестров `tests/l2` (`suite.tsv`, `smoke.tsv`, `smoke-kernel225.tsv`, `census.tsv`,
`tools/l2/inputs/tests.list`), включая `tests/l2/suite.tsv:16` (`dev/l2src_sandbox/tests/unit_os_prologue.lm2`).
Рёбра: строки `predef: "…"` в достигнутом файле (6475 строк `predef` во всём дереве на коммите).

- достигнуто 113 файлов: `tests/l2` — 46, `l2src` вне `tests` — 54, прочие (`l1src/…` и др.) — 12, `dev/l2src_sandbox/tests` —
  1 (сам вход `unit_os_prologue.lm2`);
- `l2src/tests` — **0** достигнутых файлов;
- `dev/l2src_sandbox/tests` вне входа — **0** достигнутых файлов: 76 фикстур с `predef` на `l2src/tests` не
  достижимы от действующих входов.

Вывод: действующий корпус, построенный обходом, не содержит ни одного файла `l2src/tests` и ни одного файла
`dev/l2src_sandbox/tests`, кроме `unit_os_prologue.lm2`. Остальные деревья — прежние и ручные проверки (§3).

## 3. Прежние и ручные проверки, отдельно

Каждая строка ниже — то, что сохраняется, но не входит в действующий набор. Утверждения и точки переноса S8.5:

- Legacy gates: `tools/build_l2src.ps1`, `tools/build_l2src.py`, `tools/l2_harness.ps1` (№7, №8). Их утверждения
  (`assertions`) сохраняются; обычный bootstrap их не вызывает (`dev/README.md:22`).
- Ручные сценарии песочницы: №6, №9, №11 и `run_foreign_alloc` (№9). Вызовов из штатных списков нет.
- Разрушающий сценарий: `tools/l2_s2_migrate_main.py` (№10). По корпусу не запускать; проверка — только на копии.
- Прежний путь replay: `tools/l2/replay.lm2` через `tools.list` (№3). Учитывать в прежних проверках.
- Самопроверки `replay` на временной песочнице (№5) — отдельная проверка команды, не потребитель корпуса.

## 4. Упоминания в комментариях и документах (не потребители)

- `selfbuild/src/l2src/l2_frontend_emit.lm2:12026`, `tools/l2/*` (комментарий), `l2src/l2trans.lm1:26556`,
  `dev/l2src_sandbox/l2trans.lm1:46971`: комментарии о фикстурах.
- Заметки по подсистемам: `dev/l2src_sandbox/*.txt` и `l2src/*.txt` (FABLE_GRAPH_ABI, PARSER_L2_PORT, LMX_ETERNAL_STORE,
  FABLE_MERGE и др.), `dev/l2src_sandbox/README.txt:43`, `l2src/README.txt:22`.
- `dev/mixa_sandbox/lmx_commander/*.lm2` (комментарии): ссылки на `stg/l1_baseline/l2src/tests/unit_ptr_pass.lm2`.
- `tmp_emstop_reply.txt:10`, `optimization_design_from_fable.md:1350`, `plan_critical_graph_bug_critical_pointer_to_struct_bug_fix.md:61`.
- `tests/BINDING_REVISION_2026-11-29.md:134`, `tests/l2/*` (комментарии о `l2src/…`, не `l2src/tests`).

## 5. История (не читается сегодня)

- `tests/l2/history/binding_revision_2026-11-29/suite.tsv.before:13`: прежняя версия списка `suite.tsv`.
- `tests/LEGACY_CALL_DATA_AUDIT_2026-11-29.json:197`: данные аудита, не потребитель.
- `steps/**` (свидетельства, `replay-177.tsv`, `*-results.json`, `k03-reserved-name-migrations.tsv`,
  `steps/fable-checkpoint-20261003.md`): более 280 совпадений, все в истории.
- `dev/structural_call/fable/helper2/*` (`d1_rows.txt`, `d1_raw.txt`): черновики.

## 6. Что не найдено

- Штатной таблицы, которая регистрирует фикстуры `dev/l2src_sandbox/tests/*` (кроме №1), не найдено. Поиск: `git grep`
  по `dev/l2src_sandbox/tests` и `l2src/tests` в `tools/`, `selfbuild/tools/`, `selfbuild/*.ps1|py`, `tests/*.ps1|py`,
  `dev/*.ps1|py`. `full-suite.tsv` в `selfbuild/tests` и `tests/` путей этих деревьев не содержит.
- Регистрации `l2src/tests/` в `tools/lmx_dev/configure.py` (строки 21, 71) нет: `configure.py` читает
  `baseline/tests/full-suite.tsv` и `service-smoke.tsv`.
- Потребителя команды `replay` с корпусом в действующих списках и сценариях не найдено (см. №4).

## 7. Ответы на вопросы

- Q7 (`suite.tsv:16`): входит в текущий набор, решение Codex. Путь `LIST` в `bootstrap full` в `tools/l2/*.lm2` не
  записан; передаётся вызывающим.
- Q8 (две копии `replay.lm2`): живая — `selfbuild/tools/replay.lm2` (`selfbuild/inputs.sha256:183`). Копия
  `tools/l2/replay.lm2` идёт по старому пути (`tools.list`) и учитывается в прежних проверках.
- Q9 (`l2_s2_migrate_main.py`): по корпусу не запускать.
