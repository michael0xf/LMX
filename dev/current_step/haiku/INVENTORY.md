# Инвентаризация: где остановился Codex (Sol) на плане v3

Request ID: OPUS-HAIKU-CURRENT-STEP-20261204-01
Для: Opus (записка `about_current_step.md`)
Состояние: HEAD `ccbbad58b` (2026-12-04 02:04:35 -0300). В `git status` на старте сессии 279 строк, включая работу Codex в индексе.

Только чтение. Ничего не собирал, компиляторы не запускал, tracked-файлы не менял, не коммитил. Записи только в `dev/current_step/haiku/`.

Метки: **факт** — проверено командой, указано место (коммит, файл:строка или путь журнала). **Предположение** — вывод без прямого подтверждения.

## Итог

1. **По документам** последний принятый шаг — 29.12 шаг 4 и пункт PNX, принято на сборке `a4e` (`next_core_tasks_v3.md:1657`). Шаг 5 (lmx-link) начат и не принят (`:1689`, `:1692`). Назначенный следующий шаг — 29.11.1 (`from_opus.md:14`, `from_astra.md:69`).
2. **По коммитам и файлам** работа идёт дальше документов. После ada2d322c 184 коммита. Последние четыре (`740b70f49`…`ccbbad58b`, 00:25–02:04) касаются нативных вариантов Graph. Непроведённая индексная работа над указательным аргументом (`p2911/compiled-pointer-argument-contract.lm3`, 02:14) сделана после HEAD.
3. **Предположение:** текущий шаг Codex — шаг 404 (компилируемая сигнатура и ABI). Основание: последние коммиты и файлы `p2911/compiled-*` по теме относятся к нему. В плане шаг 404 помечен **OPEN** (`next_core_tasks_v3.md:6841`).

## 1. Коммиты с ada2d322c

- `git rev-list --count ada2d322c..HEAD` = **184**. База `ada2d322c`: **2026-12-02 20:54:22 -0300**. В запросе указано «3 Dec ~20:40», по git дата 2 декабря.
- Список: `commits-since-ada2d322c.txt`. Тема каждого коммита: `commit-topics.tsv`. Соответствие: `commit-topic-map.txt`.
- Группировка ручная, по теме строки коммита, не по диффам. Группа «kernel/s5» включает 29.12 (lmx-link, Array, указатели), потому что отдельной группы для этого в списке не было.

| Группа | Коммитов |
| --- | --- |
| docs (план, передачи, правила, книги, MCP, html) | 45 |
| kernel/s5 (lmx-link, Array, указатели, sys check/compile, CODE-слова, 29.12) | 40 |
| expressions/operators (включая P0-группировку) | 24 |
| arguments (вызовы, актуалы, объявления у вызова) | 23 |
| s5 build, проверки, переносы в общую s5 | 17 |
| shallow copy (29.11.2) | 17 |
| Graph native | 10 |
| other (слияния, конец передачи, for-header) | 8 |
| **Итого** | **184** |

Последние коммиты, от новых к старым:

| Коммит | Время (-03) | Группа | Тема |
| --- | --- | --- | --- |
| ccbbad58b | 12-04 02:04:35 | Graph native | Keep Graph native variants through nested actual admission |
| 76bced702 | 12-04 01:38:17 | Graph native | Bind Graph scalar arguments through the selected native ABI |
| 38c6cde1f | 12-04 00:54:46 | Graph native | Keep Graph native scalar results on the compiled ABI |
| 740b70f49 | 12-04 00:25:35 | Graph native | Retain the selected native variant through Graph dispatch |
| f918f8f16 | 12-03 23:51:32 | Graph native | Translate an addressed Graph body to L1 through the shared emitter |
| ff3f014b7 | 12-03 23:16:55 | arguments | Preserve ordinary call argument boundaries and resolve names first |
| c7b0f4c32 | 12-03 22:44:07 | Graph native | Check proven call names and argument admission in Graph |
| 7cfc44ba6 | 12-03 22:24:59 | kernel/s5 | Return structured diagnostics from the system check |
| f41bf89f2 | 12-03 21:50:55 | Graph native | Check proven explicit call targets before emitting Graph L1 |
| b27c79936 | 12-03 21:22:57 | Graph native | Restore dense numeric array literals in native Graph images |

Авторы последних четырёх коммитов по строке не видны (нет префикса `[codex]`).

## 2. Состояние, как его записали

### 2.1 Документы

| Файл | Что изменилось с ada2d322c | Что сказано о шаге |
| --- | --- | --- |
| `next_core_tasks_v3.md` | 278 строк изменено, файл в индексе | Ход Opus 2 дек.: шаги 2–3 приняты на `a3c` (`:1651`); шаг 4 и PNX приняты на `a4e` (`:1657`); «Начат шаг 5. [Проект lmx-link]…» (`:1689`); «…Приёмка реализации шага 5 открыта.» (`:1692`). В блоке 29.11 (`:1589–1619`) статуса приёмки нет; единственное «принят» по 29.11 — пункт 1 на `r1a` (`from_opus.md:109`). Шаг 404: «(OPEN)» (`:6841`). |
| `steps/current.md` | 118 строк | Верх файла (`:5`): «Текущий приоритет с 27 ноября». Декабрьских статусов нет. Добавлены журнальные записи 11–24 ноября. |
| `from_opus.md` | правили коммиты из `git log ada2d322c..HEAD -- from_opus.md`, в т. ч. `e25f906e1`, `fa8d090c0`, `55b66cc54` (по теме «handoff»); `b8167c27e` добавил 3 строки про c5source1 | Заголовок «Opus, 2 декабря 2026, 18:30» (`:3`) сохранён. Вверху добавлен раздел «Текущая передача на 3 декабря» (`:6–94`). «1. Кто что делает» стало «Роли на момент передачи Opus 2 декабря» (`:95`); «2. Где план» стало «Состояние плана на 2 декабря» (`:106`); добавлен «## 10. Продолжение по поручению автора» (`:355`). Разделы «3. Текущий шаг: 29.12 шаг 4» (`:118`) и «4. Следующий шаг: 29.12 шаг 5» (`:187`) остались от 2 декабря и устарели. |
| `from_astra.md` | новый файл, `c866f9344` (3 дек. 14:38) | Передача Astra → Sol: принятая база общей s5 — `s5i03` (`:3`); первым делом сборка и MCP (`:16`); таблица сборок 3 дек.; «Продолжи `29.11.1`…» (`:69`). |
| `to_sol.md` | переписан в `5134820c9`, `6a5af7aca`; прежний текст перенесён в `to_sol.archive-2026-12-03.md` (+1816 строк) | Постоянные инструкции Sol, текущего шага нет. |

Цитаты для записки:
- `from_opus.md:14`: «Текущая база короткой сборки — `s5i03`. Повтор без изменений занял 8 секунд. Следующий долг ядра в 29.11.1 — ограничить провер…» (строка обрезана при выводе, полный текст в файле).
- `from_astra.md:69`: «Продолжи `29.11.1` по пункту плана о компиляции выбранного вызова…».

### 2.2 Что видно по коммитам и журналам

- Новых коммитов после `ccbbad58b` нет. Непроведённые файлы в `dev/pointer_forms` — см. п. 6.
- Самая новая завершённая метка с журналом: `build2/opus-lw/s5-pointer-formal-abi-v2-20261204-051134/selftests-run/selftests.log` — `SUITE 19 rows, 0 failures`, бинарь `…graph02` есть, журнал записан 02:34 (-03).
- Кто запускал каждую метку, в журналах не записано: папка общая (`opus-lw`). Атрибуцию не делаю.

## 3. Папки Codex: p2911 (29.11) и p2912 (29.12)

| Папка | Содержимое | Какой шаг | Статус |
| --- | --- | --- | --- |
| `p2911/` | `INTEGRATION.md` (перенос в общую s5: `b6e198df4`, `340f3f51b`, `c641d454c`); 43 `.lm3` (copy_*, composition_*, selected_*, sys-*, compiled-*); 14 патчей, TSV и gdb; `check_*.py` | 29.11.1–29.11.3 (вызовы, copy/merge, индексация). `compiled-*` — шаг 404 (**предположение**, по именам и по плану) | `INTEGRATION.md` описывает перенос как сделанный (факт). `compiled-pointer-argument-contract.lm3` (02:14) и `check_compiled_return_contract.py` (02:15) не закоммичены, в индексе. |
| `p2912/` | `STEP4-FOLLOWUP.md` (остаток шага 4 на a4e); `STEP5-SITES.md` (опись шага 5); `STEP5-GOLDENS.tsv`, `STEP5-INIT.tsv`; 38 патчей `step4-*`/`step5-*`; `controls/` (47 `.lm3`: link_*, array_*, compound_*, deref_*, holder_word, code_word и др.); `integration-a4e/` (README, files.tsv, overlay/); `migrate_links.py`, `replay_step5.py`, `prepare_graph_rows.py`, `probes.py` | 29.12, шаги 4 и 5 | Шаг 4 принят (`next_core_tasks_v3.md:1657`). Шаг 5 открыт (`:1689`, `:1692`). `STEP5-SITES.md:34`: «оставляет открытым поведение внутри списка». `:44`: отладка `c5result1` на `Sink\digits(1; Parts; 4)`, три аргумента приходят в `lmx_graph_eval_structural`. |

Маркеров `TODO`, `FIXME`, `OPEN` в `INTEGRATION.md`, `STEP4-FOLLOWUP.md` и `STEP5-SITES.md` нет. Открытое там записано прозой.

## 4. Сборки после a4e

- База: `build2/opus-lw/a4e-build.out`, 2026-12-02 18:55:52. Цепочка `chain-a4e-parts` начата в 18:59 (текст `build2/opus-lw/codex-fastbuild-20261202-01.reply.txt`). Там же указан конец «примерно в 19:35» — оценка автора ответа.
- Метки после 18:59: **142**. Итог по последней строке LW в журналах:
  - `LW-QUICK-BUILT` — 20;
  - `LW-BUILT` — 10;
  - `LW-STOPPED` — 7 (стадии build-runtime, build-self);
  - без строки LW — 105 (части Codex `c*` с `*-partN.out` и папки `s5-*` с `build-*.log`).
- Для меток без строки LW итог взят так: `SUITE N rows, M failures` из журналов и наличие бинаря `stage-<метка>/opus-<метка>-graph02/graph_trans-prod.exe`. Это моё соглашение, не маркер сборки.
- Времена: в суффиксе меток стоит UTC (`date -u`, см. `from_astra.md`, строка с `sol-comma-$(date -u …)`); в таблице переведено в -03:00. «Last write» — последний mtime журнала.
- Полная таблица — раздел 4a ниже. Сырые данные: `builds-since-a4e.tsv`, скрипт: `build-table.py`.
- Файлы ответов `*.reply.txt` в `build2/opus-lw`: два, оба **от Opus** к Codex:
  - `codex-fastbuild-20261202-01.reply.txt` — 2026-12-02 19:19 (-03), текст от 19:20;
  - `codex-s5-integration-20261203-01.reply.txt` — 2026-12-03 06:53. Вердикта о переносе не даёт, передаёт вопрос автору.
  Ответа, написанного Codex, не найдено.

## 5. s5 с ada2d322c

- Коммитов, затрагивающих `dev/pointer_forms/helper/s5` (23) или `…/sonnet/s5` (24): уникальных 29. `haiku/s5`: 0.
- Чистое изменение: `helper/s5` — 2 файла, +5944/−1375; `sonnet/s5` — 33 файла, +14114/−3832 (включая `tests/`).
- Переносы в общую линию: `b6e198df4` «[codex] Transfer verified lmx-link handling to common s5» (12-03 10:36:08); `340f3f51b` «…copy, merge and received DATA…» (10:36:09); `c641d454c` «…pointer indexing…» (10:36:10). Проверка переноса: `a944ba860`.
- **Патч b8167c27e** («Preserve argument effect order…»). Сам коммит добавляет `dev/pointer_forms/codex/p2912/step5-index-and-argument-order.patch` (+200), `replay_step5.py`, контроли, TSV и 3 строки в `from_opus.md`. Файлов s5 коммит не трогает (`git show --stat`).
- Патч целится в `dev/pointer_forms/helper/s5/src/l2src/lmx_graph_run.lm2` (8 фрагментов).
  - `git apply --check -R` против индекса и рабочего дерева проходит.
  - Прямая проверка на копии HEAD отвечает «Reversed (or previously applied) patch detected».
  - **Вывод (факт): содержимое патча уже в HEAD.**
- Где вошло: третья добавленная строка патча, `# expressions. Calls, declarations and computed stores keep the continuation.`, впервые появляется в `b6e198df4` (поиск `-S` по истории пути). По отдельным фрагментам сопоставления не делал.
- Решения автора о b8167c27e в документах не найдено (поиск по `HEAD` в `from_opus.md`, `from_astra.md`, `to_sol.md`, `next_core_tasks_v3.md`, `steps/current.md`).
- Незакоммиченное в s5 (в индексе; оно было уже в снимке на старте сессии):
  - `helper/s5/.../lmx_graph_run.lm2` +49/−11: `lmx_graph_compiled_argument_type`, `lmx_graph_compilable_pointer`. Это не фрагменты b8167c27e.
  - `sonnet/s5/src/l2src/l2_graph_emit.lm2` (+64 строки в диффе);
  - `sonnet/s5/tools/build.lm2` (+5 строк).

## 6. Незавершённое

`git status --short dev/pointer_forms` — 6 строк:

| Статус | Файл |
| --- | --- |
| `M ` (staged) | `codex/p2911/check_compiled_return_contract.py` |
| `A ` (staged) | `codex/p2911/compiled-pointer-argument-contract.lm3` |
| `M ` (staged) | `helper/s5/src/l2src/lmx_graph_run.lm2` |
| ` M` (не в индексе) | `sonnet/pnx/scan.tsv` |
| `M ` (staged) | `sonnet/s5/src/l2src/l2_graph_emit.lm2` |
| `M ` (staged) | `sonnet/s5/tools/build.lm2` |

Все шесть уже были в снимке состояния на старте сессии. Я их не трогал.

Открыто по записям:
- шаг 5 (`next_core_tasks_v3.md:1692`);
- шаг 404 (`:6841`);
- `STEP5-SITES.md:34` и `:44`;
- разделы 3–4 `from_opus.md` (`:118`, `:187`) устарели.

## 7. Не найдено

- Ответа, написанного Codex, в `build2/opus-lw` (есть только два ответа Opus).
- Решения автора о переносе b8167c27e.
- Маркеров TODO/FIXME/OPEN в трёх заметках Codex.

## 8. Что не делал

- Не собирал, не запускал компиляторы и сервисы, не открывал W3.
- Не читал содержимое каждого файла `p2911`/`p2912`, только имена, даты и заголовки.
- Не сопоставлял фрагменты патча с коммитами по отдельности.
- Не определял, кто запустил каждую метку сборки.
- Классификация по ключевым словам, которую я делал первой, отброшена: она давала ложные группы. Итоговая группировка — ручная, см. раздел 1.

## 4a. Полная таблица меток после a4e

Поля: метка, начало (-03), последняя запись (-03), последний маркер LW, SUITE, бинарь `graph02` (да/нет по пути стадии), строки `rows: … equal` из частей. Порядок — по времени начала.

| label | start (local) | last write | final LW marker | suite | graph02 binary | rows equal |
| --- | --- | --- | --- | --- | --- | --- |
| cfb01 | 2026-12-02 19:45:23 | 2026-12-02 20:48:04 | LW-QUICK-BUILT 19:53:53 | 19 rows, 0 failures | yes | 166 rows / 113 equal to pwc02; 166 rows / 114 equal to pwc02; 166 rows / 116 equal to pwc02; 167 rows / 114 equal to pwc02 |
| cfb02 | 2026-12-02 20:01:56 | 2026-12-02 20:02:05 | LW-QUICK-BUILT 20:02:03 | - | yes | - |
| cfb03 | 2026-12-02 20:48:21 | 2026-12-02 20:48:31 | LW-QUICK-BUILT 20:48:29 | - | yes | - |
| c5addr1 | 2026-12-02 21:15:55 | 2026-12-02 21:23:01 | - | 19 rows, 0 failures | yes | - |
| c5addr2 | 2026-12-02 21:23:08 | 2026-12-02 21:31:45 | - | 19 rows, 0 failures | yes | - |
| c4ret1 | 2026-12-02 21:34:50 | 2026-12-02 21:37:47 | - | - | yes | - |
| c4ret2 | 2026-12-02 21:40:44 | 2026-12-02 21:41:07 | - | - | no | - |
| c4ret3 | 2026-12-02 21:43:04 | 2026-12-02 21:46:04 | - | - | yes | - |
| c4only1 | 2026-12-02 21:47:47 | 2026-12-02 22:29:50 | - | 19 rows, 0 failures | yes | 166 rows / 113 equal to pwc02; 166 rows / 114 equal to pwc02; 166 rows / 116 equal to pwc02; 167 rows / 114 equal to pwc02 |
| c5result1 | 2026-12-02 21:56:13 | 2026-12-02 21:59:23 | - | - | yes | - |
| c4flow1 | 2026-12-02 22:30:02 | 2026-12-02 22:40:37 | - | 19 rows, 0 failures | yes | - |
| c4word1 | 2026-12-02 22:33:47 | 2026-12-02 22:43:51 | - | 19 rows, 0 failures | yes | - |
| c4model1 | 2026-12-02 22:37:10 | 2026-12-02 22:37:11 | - | - | no | - |
| c4flow2 | 2026-12-02 22:43:54 | 2026-12-02 22:55:26 | - | 19 rows, 0 failures | yes | - |
| c4model2 | 2026-12-02 22:47:10 | 2026-12-02 22:58:39 | - | 19 rows, 4 failures | yes | - |
| c5linkaddr1 | 2026-12-02 22:51:59 | 2026-12-02 22:52:05 | - | - | no | - |
| c5linkaddr2 | 2026-12-02 23:00:08 | 2026-12-02 23:14:31 | - | 19 rows, 0 failures | yes | - |
| c5int1 | 2026-12-02 23:03:40 | 2026-12-02 23:10:54 | - | 19 rows, 4 failures | yes | - |
| c4model3 | 2026-12-02 23:11:19 | 2026-12-02 23:11:19 | - | - | no | - |
| c5int2 | 2026-12-02 23:11:21 | 2026-12-02 23:11:22 | - | - | no | - |
| c4model4 | 2026-12-02 23:14:35 | 2026-12-02 23:28:32 | - | 19 rows, 0 failures | yes | - |
| c5int3 | 2026-12-02 23:17:45 | 2026-12-02 23:43:14 | - | 19 rows, 0 failures | yes | 166 rows / 108 equal to pwc02; 166 rows / 112 equal to pwc02; 167 rows / 112 equal to pwc02 |
| c5int4 | 2026-12-02 23:44:21 | 2026-12-03 00:06:40 | - | 19 rows, 0 failures | yes | 166 rows / 111 equal to pwc02; 166 rows / 112 equal to pwc02; 166 rows / 114 equal to pwc02; 167 rows / 113 equal to pwc02 |
| c5local1 | 2026-12-03 00:15:45 | 2026-12-03 00:16:47 | - | - | no | - |
| c5local2 | 2026-12-03 00:18:18 | 2026-12-03 00:32:05 | - | - | yes | - |
| c5local3 | 2026-12-03 00:32:15 | 2026-12-03 00:32:15 | - | - | no | - |
| c5local4 | 2026-12-03 00:33:41 | 2026-12-03 00:36:41 | - | - | yes | - |
| c5local5 | 2026-12-03 00:40:01 | 2026-12-03 01:04:02 | - | 19 rows, 0 failures | yes | 166 rows / 111 equal to pwc02; 166 rows / 112 equal to pwc02; 166 rows / 114 equal to pwc02; 167 rows / 113 equal to pwc02 |
| c5arr1 | 2026-12-03 01:04:10 | 2026-12-03 01:18:26 | - | - | yes | - |
| c5form1 | 2026-12-03 01:19:07 | 2026-12-03 01:22:14 | - | - | yes | - |
| c5dir1 | 2026-12-03 01:22:46 | 2026-12-03 01:36:57 | - | - | yes | - |
| c5dir2 | 2026-12-03 01:38:43 | 2026-12-03 01:47:37 | - | 19 rows, 0 failures | yes | - |
| c5stream1 | 2026-12-03 01:47:39 | 2026-12-03 01:50:23 | - | - | no | - |
| c5stream2 | 2026-12-03 01:52:08 | 2026-12-03 02:05:52 | - | - | no | - |
| c5stream3 | 2026-12-03 02:09:12 | 2026-12-03 02:09:46 | - | - | yes | - |
| c5deref1 | 2026-12-03 02:11:10 | 2026-12-03 02:25:14 | - | - | yes | - |
| c5joint1 | 2026-12-03 02:26:37 | 2026-12-03 02:45:49 | - | 19 rows, 4 failures | yes | - |
| c5joint2 | 2026-12-03 02:48:17 | 2026-12-03 02:55:08 | - | 19 rows, 0 failures | yes | - |
| c5joint3 | 2026-12-03 02:57:04 | 2026-12-03 03:30:27 | - | 19 rows, 0 failures | yes | 166 rows / 111 equal to pwc02; 166 rows / 112 equal to pwc02; 166 rows / 114 equal to pwc02; 167 rows / 112 equal to pwc02 |
| c5rect1 | 2026-12-03 03:30:31 | 2026-12-03 03:49:28 | - | 19 rows, 8 failures | yes | - |
| c5rect2 | 2026-12-03 03:52:52 | 2026-12-03 03:55:59 | - | 19 rows, 0 failures | yes | - |
| c5compound1 | 2026-12-03 04:04:28 | 2026-12-03 04:07:20 | - | - | no | - |
| c5compound2 | 2026-12-03 04:09:34 | 2026-12-03 04:30:56 | - | 19 rows, 0 failures | yes | - |
| c5prio1 | 2026-12-03 04:23:35 | 2026-12-03 04:26:50 | - | - | yes | - |
| c5value1 | 2026-12-03 04:30:59 | 2026-12-03 04:49:24 | - | 19 rows, 0 failures | yes | - |
| c5slot1 | 2026-12-03 04:49:56 | 2026-12-03 05:08:57 | - | 19 rows, 0 failures | yes | - |
| c5operator1 | 2026-12-03 05:09:01 | 2026-12-03 05:11:44 | - | - | no | - |
| c5operator2 | 2026-12-03 05:14:12 | 2026-12-03 05:32:45 | - | 19 rows, 0 failures | yes | - |
| c5unary1 | 2026-12-03 05:32:49 | 2026-12-03 05:40:26 | - | 19 rows, 0 failures | yes | - |
| c5demand1 | 2026-12-03 05:40:29 | 2026-12-03 05:40:30 | - | - | no | - |
| c5demand2 | 2026-12-03 05:41:10 | 2026-12-03 06:00:00 | - | 19 rows, 0 failures | yes | - |
| c5actual1 | 2026-12-03 06:00:03 | 2026-12-03 06:20:20 | - | 19 rows, 0 failures | yes | - |
| c5source1 | 2026-12-03 06:20:23 | 2026-12-03 06:46:09 | - | 19 rows, 0 failures | yes | 166 rows / 111 equal to pwc02; 166 rows / 112 equal to pwc02; 166 rows / 114 equal to pwc02; 167 rows / 111 equal to pwc02 |
| c1shallow1 | 2026-12-03 06:52:32 | 2026-12-03 07:10:47 | - | 19 rows, 4 failures | yes | - |
| cfbproof03x | 2026-12-03 07:11:20 | 2026-12-03 07:11:25 | LW-QUICK-BUILT 07:11:24 | - | yes | - |
| c1shallow2 | 2026-12-03 07:12:51 | 2026-12-03 07:20:13 | - | 19 rows, 0 failures | yes | - |
| c1shallow3 | 2026-12-03 07:20:16 | 2026-12-03 07:27:50 | - | 19 rows, 0 failures | yes | - |
| c1sources1 | 2026-12-03 07:27:54 | 2026-12-03 07:47:17 | - | 19 rows, 0 failures | yes | - |
| c1data1 | 2026-12-03 07:47:21 | 2026-12-03 08:07:03 | - | 19 rows, 0 failures | yes | - |
| c1calls1 | 2026-12-03 08:07:07 | 2026-12-03 08:32:49 | - | 19 rows, 0 failures | yes | 166 rows / 110 equal to pwc02; 166 rows / 111 equal to pwc02; 166 rows / 112 equal to pwc02; 167 rows / 109 equal to pwc02 |
| c1names1 | 2026-12-03 08:34:09 | 2026-12-03 08:45:06 | - | 19 rows, 0 failures | yes | - |
| c1scalar1 | 2026-12-03 08:46:46 | 2026-12-03 08:57:43 | - | 19 rows, 0 failures | yes | - |
| c1abs1 | 2026-12-03 08:59:09 | 2026-12-03 09:26:03 | - | 19 rows, 0 failures | yes | 166 rows / 109 equal to pwc02; 166 rows / 111 equal to pwc02; 167 rows / 109 equal to pwc02 |
| c3index1 | 2026-12-03 09:28:43 | 2026-12-03 10:08:16 | - | 19 rows, 0 failures | yes | 166 rows / 109 equal to pwc02; 166 rows / 111 equal to pwc02; 167 rows / 109 equal to pwc02 |
| s5i03 | 2026-12-03 10:36:18 | 2026-12-03 11:10:21 | LW-BUILT 10:51:23 | 19 rows, 0 failures | yes | 166 rows / 109 equal to pwc02; 166 rows / 111 equal to pwc02; 167 rows / 109 equal to pwc02 |
| s5q03 | 2026-12-03 11:10:35 | 2026-12-03 11:10:40 | LW-QUICK-BUILT 11:10:39 | - | yes | - |
| sclevels1 | 2026-12-03 11:24:51 | 2026-12-03 11:39:42 | LW-BUILT 11:39:42 | - | yes | - |
| scscope4 | 2026-12-03 11:50:00 | 2026-12-03 12:08:23 | LW-BUILT 12:05:06 | 19 rows, 4 failures | yes | - |
| scscope7 | 2026-12-03 12:08:51 | 2026-12-03 12:15:35 | LW-QUICK-BUILT 12:12:20 | 19 rows, 0 failures | yes | - |
| scscope8 | 2026-12-03 12:15:38 | 2026-12-03 12:22:38 | LW-QUICK-BUILT 12:19:14 | 19 rows, 0 failures | yes | - |
| scscope9 | 2026-12-03 12:30:50 | 2026-12-03 13:05:01 | LW-QUICK-BUILT 12:34:25 | 19 rows, 0 failures | yes | 166 rows / 109 equal to pwc02; 166 rows / 110 equal to pwc02; 166 rows / 111 equal to pwc02; 167 rows / 110 equal to pwc02 |
| scscope10 | 2026-12-03 13:05:08 | 2026-12-03 13:05:10 | - | - | no | - |
| scscope10r | 2026-12-03 13:08:53 | 2026-12-03 13:25:53 | LW-QUICK-BUILT 13:18:04 | 19 rows, 0 failures | yes | - |
| scscope11r | 2026-12-03 13:26:33 | 2026-12-03 13:33:28 | LW-QUICK-BUILT 13:30:11 | 19 rows, 0 failures | yes | - |
| s5p0seg1 | 2026-12-03 13:47:10 | 2026-12-03 14:05:49 | LW-BUILT 14:02:13 | 19 rows, 4 failures | yes | - |
| s5p0seg2 | 2026-12-03 14:05:52 | 2026-12-03 14:24:57 | LW-BUILT 14:21:19 | 19 rows, 4 failures | yes | - |
| s5p0seg3 | 2026-12-03 14:25:11 | 2026-12-03 14:44:39 | LW-BUILT 14:41:18 | 19 rows, 0 failures | yes | - |
| s5expr01 | 2026-12-03 14:44:42 | 2026-12-03 14:44:48 | LW-STOPPED at build-runtime (reference frontend) 14:44:48 | - | no | - |
| s5expr02 | 2026-12-03 14:54:59 | 2026-12-03 15:01:38 | LW-QUICK-BUILT 14:58:18 | 19 rows, 0 failures | yes | - |
| s5comma01 | 2026-12-03 15:09:56 | 2026-12-03 15:11:00 | LW-STOPPED at build-runtime (accepted frontend) 15:11:00 | - | no | - |
| s5comma02 | 2026-12-03 15:13:20 | 2026-12-03 15:14:08 | LW-STOPPED at build-self 15:14:08 | - | no | - |
| sol-comma-20261203-185208 | 2026-12-03 15:52:08 | 2026-12-03 16:12:22 | LW-BUILT 16:08:52 | 19 rows, 0 failures | yes | - |
| sol-s5-expression-20261203-191432 | 2026-12-03 16:14:32 | 2026-12-03 16:18:02 | LW-QUICK-BUILT 16:14:38 | 19 rows, 0 failures | yes | - |
| sol-call-segments-20261203-191835 | 2026-12-03 16:18:35 | 2026-12-03 16:26:05 | LW-QUICK-BUILT 16:22:38 | 19 rows, 0 failures | yes | - |
| sol-call-scope-20261203-192639 | 2026-12-03 16:26:39 | 2026-12-03 16:29:59 | LW-STOPPED at build-runtime (accepted frontend) 16:29:59 | - | no | - |
| sol-call-scope-20261203-193021 | 2026-12-03 16:30:21 | 2026-12-03 16:49:44 | LW-BUILT 16:46:24 | 19 rows, 0 failures | yes | - |
| sol-scope-emission-20261203-194956 | 2026-12-03 16:49:56 | 2026-12-03 16:56:54 | LW-QUICK-BUILT 16:53:31 | 19 rows, 0 failures | yes | - |
| sol-reference-admission-20261203-195824 | 2026-12-03 16:58:24 | 2026-12-03 17:05:28 | LW-QUICK-BUILT 17:01:45 | 19 rows, 0 failures | yes | - |
| sol-selected-admission-20261203-200541 | 2026-12-03 17:05:41 | 2026-12-03 17:13:54 | LW-QUICK-BUILT 17:09:57 | 19 rows, 0 failures | yes | - |
| sol-model-head-20261203-201545 | 2026-12-03 17:15:45 | 2026-12-03 17:25:21 | LW-QUICK-BUILT 17:21:09 | 19 rows, 0 failures | yes | - |
| sol-group-values-20261203-202535 | 2026-12-03 17:25:35 | 2026-12-03 17:33:13 | LW-QUICK-BUILT 17:29:42 | 19 rows, 0 failures | yes | - |
| sol-parser-groups-20261203-203910 | 2026-12-03 17:39:10 | 2026-12-03 17:44:10 | LW-STOPPED at build-runtime (accepted frontend) 17:44:10 | - | no | - |
| sol-parser-groups-20261203-204454 | 2026-12-03 17:44:54 | 2026-12-03 18:04:07 | LW-STOPPED at build-runtime (hosted frontend) 18:04:07 | - | no | - |
| sol-expression-operators-20261203-211259 | 2026-12-03 18:12:59 | 2026-12-03 18:52:45 | LW-BUILT 18:35:21 | 19 rows, 0 failures | yes | 166 rows / 101 equal to pwc02; 166 rows / 94 equal to pwc02; 166 rows / 95 equal to pwc02; 167 rows / 104 equal to pwc02 |
| sol-expression-updates-20261203-220505 | 2026-12-03 19:05:05 | 2026-12-03 19:24:55 | LW-BUILT 19:20:46 | 19 rows, 0 failures | yes | - |
| sol-assignment-value-draft-20261203-222530 | 2026-12-03 19:25:30 | 2026-12-03 19:25:53 | LW-STOPPED at build-runtime (reference frontend) 19:25:53 | - | no | - |
| sol-assignment-value-draft-20261203-222640 | 2026-12-03 19:26:40 | 2026-12-03 19:29:53 | LW-QUICK-BUILT 19:29:52 | - | yes | - |
| sol-assignment-value-draft-20261203-223215 | 2026-12-03 19:32:15 | 2026-12-03 19:35:10 | LW-QUICK-BUILT 19:35:10 | - | yes | - |
| sol-expression-assignment-20261203-225846 | 2026-12-03 19:58:46 | 2026-12-03 20:15:28 | - | - | yes | - |
| s5-expression-writes-20261203-231536 | 2026-12-03 20:15:36 | 2026-12-03 20:23:05 | - | 19 rows, 0 failures | yes | - |
| s5-declaration-expression-20261203-232717 | 2026-12-03 20:27:17 | 2026-12-03 20:31:17 | - | - | yes | - |
| s5-declaration-values-20261203-233243 | 2026-12-03 20:32:43 | 2026-12-03 20:36:34 | - | - | yes | - |
| s5-declaration-scope-20261203-233950 | 2026-12-03 20:39:50 | 2026-12-03 20:40:44 | - | - | no | - |
| s5-declaration-scope-20261203-234129 | 2026-12-03 20:41:29 | 2026-12-03 20:48:45 | - | 19 rows, 0 failures | yes | - |
| s5-declaration-native-20261203-234901 | 2026-12-03 20:49:01 | 2026-12-03 20:49:40 | - | - | yes | - |
| s5-expression-numeric-names-20261203-235554 | 2026-12-03 20:55:54 | 2026-12-03 20:56:12 | - | - | no | - |
| s5-expression-numeric-names-20261203-235821 | 2026-12-03 20:58:21 | 2026-12-03 21:02:05 | - | - | yes | - |
| s5-expression-typed-operands-20261204-000357 | 2026-12-03 21:03:57 | 2026-12-03 21:06:35 | - | - | no | - |
| s5-expression-typed-operands-20261204-000844 | 2026-12-03 21:08:44 | 2026-12-03 21:16:56 | - | 19 rows, 0 failures | yes | - |
| s5-dense-array-literals-20261204-001930 | 2026-12-03 21:19:30 | 2026-12-03 21:20:10 | - | - | yes | - |
| s5-dense-array-literals-20261204-002058 | 2026-12-03 21:20:58 | 2026-12-03 21:21:34 | - | - | yes | - |
| s5-explicit-call-preflight-20261204-002721 | 2026-12-03 21:27:21 | 2026-12-03 21:27:24 | - | - | no | - |
| s5-explicit-call-preflight-20261204-002729 | 2026-12-03 21:27:29 | 2026-12-03 21:28:21 | - | - | no | - |
| s5-explicit-call-preflight-20261204-002940 | 2026-12-03 21:29:40 | 2026-12-03 21:37:23 | - | 19 rows, 0 failures | yes | - |
| s5-explicit-call-preflight-20261204-003743 | 2026-12-03 21:37:43 | 2026-12-03 21:41:54 | - | - | yes | - |
| s5-explicit-call-preflight-20261204-004215 | 2026-12-03 21:42:15 | 2026-12-03 21:50:38 | - | 19 rows, 0 failures | yes | - |
| s5-sys-namespace-20261204-005204 | 2026-12-03 21:52:04 | 2026-12-03 21:56:16 | - | - | yes | - |
| s5-sys-check-records-20261204-005909 | 2026-12-03 21:59:09 | 2026-12-03 22:03:02 | - | - | yes | - |
| s5-sys-check-path-20261204-010316 | 2026-12-03 22:03:16 | 2026-12-03 22:07:19 | - | - | yes | - |
| s5-sys-check-value-20261204-010747 | 2026-12-03 22:07:47 | 2026-12-03 22:11:38 | - | - | yes | - |
| s5-sys-check-acceptance-20261204-011150 | 2026-12-03 22:11:50 | 2026-12-03 22:19:04 | - | 19 rows, 0 failures | yes | - |
| s5-sys-check-emitter-20261204-011836 | 2026-12-03 22:18:36 | 2026-12-03 22:19:08 | - | - | no | - |
| s5-sys-check-emitter-20261204-011941 | 2026-12-03 22:19:41 | 2026-12-03 22:27:23 | - | 19 rows, 0 failures | yes | - |
| s5-static-admission-20261204-013611 | 2026-12-03 22:36:11 | 2026-12-03 22:37:00 | - | - | no | - |
| s5-static-admission-20261204-013748 | 2026-12-03 22:37:48 | 2026-12-03 22:45:19 | - | 19 rows, 0 failures | yes | - |
| s5-ordinary-actual-boundary-20261204-015223 | 2026-12-03 22:52:23 | 2026-12-03 22:53:32 | - | - | no | - |
| s5-ordinary-boundary-20261204-015515 | 2026-12-03 22:55:15 | 2026-12-03 23:16:37 | - | 19 rows, 0 failures | yes | - |
| s5-sys-translate-20261204-022546 | 2026-12-03 23:25:46 | 2026-12-03 23:41:08 | - | - | yes | - |
| s5-sys-translate-v2-20261204-024115 | 2026-12-03 23:41:15 | 2026-12-03 23:48:35 | - | 19 rows, 0 failures | yes | - |
| s5-native-variant-20261204-025857 | 2026-12-03 23:58:57 | 2026-12-03 23:59:00 | - | - | no | - |
| s5-native-variant-20261204-025905 | 2026-12-03 23:59:05 | 2026-12-04 00:14:19 | - | - | yes | - |
| s5-native-variant-v2-20261204-030213 | 2026-12-04 00:02:13 | 2026-12-04 00:16:57 | - | - | no | - |
| s5-native-variant-v3-20261204-031731 | 2026-12-04 00:17:31 | 2026-12-04 00:25:24 | - | 19 rows, 0 failures | yes | - |
| s5-compiled-result-20261204-033028 | 2026-12-04 00:30:28 | 2026-12-04 00:46:26 | - | - | yes | - |
| s5-compiled-result-v2-20261204-033707 | 2026-12-04 00:37:07 | 2026-12-04 00:54:42 | - | 19 rows, 0 failures | yes | - |
| s5-compiled-arguments-20261204-040456 | 2026-12-04 01:04:56 | 2026-12-04 01:06:20 | - | - | no | - |
| s5-compiled-arguments-v2-20261204-040748 | 2026-12-04 01:07:48 | 2026-12-04 01:09:24 | - | - | no | - |
| s5-compiled-arguments-v3-20261204-041407 | 2026-12-04 01:14:07 | 2026-12-04 01:17:56 | - | - | no | - |
| s5-compiled-arguments-v4-20261204-041835 | 2026-12-04 01:18:35 | 2026-12-04 01:38:12 | - | 19 rows, 0 failures | yes | - |
| s5-held-nested-call-20261204-044131 | 2026-12-04 01:41:31 | 2026-12-04 02:04:29 | - | 19 rows, 0 failures | yes | - |
| s5-pointer-formal-abi-20261204-050815 | 2026-12-04 02:08:15 | 2026-12-04 02:10:45 | - | - | no | - |
| s5-pointer-formal-abi-v2-20261204-051134 | 2026-12-04 02:11:34 | 2026-12-04 02:34:00 | - | 19 rows, 0 failures | yes | - |
