# Опись замыкания первой сборки (раздел 6 плана этапа 0)

Исполнитель: Haiku. Замыкание — [`lmx-dev/kernel-draft`](../../../kernel-draft/): входы `kernel` и `tests` из [`bootstrap-check.json`](../../../kernel-draft/bootstrap-check.json): точка входа `DraftChecks\run`, модель данных `lp64`, цель `linux`. Файлов: 53 (ядро 39, тесты 14).

Числа получены чтением исходников, таблиц переводчика и снимка каталога lmx-dev. Ни одной сборки, перевода или программы не выполнялось. Скрипт: [`closure_inventory.py`](closure_inventory.py).

## 1. Компоненты CORE и файлы черновика

| Компонент | Файлов ядра | Файлы ядра | Тесты | Состояние |
| --- | ---: | --- | --- | --- |
| `arena` | 4 | `arena.lm2`, `memory.lm2`, `ownership.lm2`, `service.lm2` | `base.lm2`, `memory.lm2`, `ownership.lm2`, `physical.lm2` | в черновике |
| `types` | 1 | `types.lm2` | `base.lm2` | в черновике |
| `records` | 4 | `arrays.lm2`, `layout.lm2`, `records.lm2`, `runtime_records.lm2` | `arrays.lm2`, `base.lm2` | в черновике |
| `names` | 2 | `names.lm2`, `tables.lm2` | `base.lm2`, `graph_tables.lm2`, `names.lm2` | в черновике |
| `parser` | 0 | — | — | нет файла в черновике ядра; пишется на этап 2 |
| `graph` | 1 | `graph.lm2` | — | в черновике |
| `expression` | 0 | — | — | нет файла в черновике ядра; пишется на этап 3 |
| `binding` | 1 | `calls.lm2` | `places.lm2` | по имени: `calls.lm2`; этап 3–4 |
| `translator` | 0 | — | — | нет файла в черновике ядра; пишется на этап 3 |
| `l1` | 0 | — | — | нет файла в черновике ядра; пишется на этап 3 |
| `cdoor` | 0 | — | — | нет своего файла; приёмники `sys\c` (C-объявления) в файлах: `kernel/layout.lm2`, `kernel/platform.lm2`, `kernel/process_deadline.lm2`, `kernel/running_work.lm2`, `kernel/thread.lm2`, `kernel/thread_tls.lm2` — этап 3 |
| `interpreter` | 1 | `graph_transfer.lm2` | — | в черновике |
| `thread` | 18 | `checkpoint.lm2`, `child.lm2`, `collection.lm2`, `deliver.lm2`, `execution_roots.lm2`, `executor.lm2`, `executor_mail.lm2`, `message.lm2`, `orphan.lm2`, `post.lm2`, `reparent.lm2`, `retention.lm2`, `schedule.lm2`, `settle.lm2`, `thread.lm2`, `thread_mail.lm2`, `thread_tls.lm2`, `turn.lm2` | `executor.lm2`, `executor_mail.lm2`, `mail.lm2`, `thread.lm2` | CORE §0.4: «The first build has the first four in their smallest form»; полный объём — этап 5 |
| `open` | 7 | `clock.lm2`, `manager.lm2`, `manager_running.lm2`, `platform.lm2`, `process_deadline.lm2`, `running_lane.lm2`, `running_work.lm2` | `running.lm2` | компоненты нет в CORE §0.4; назначение открыто (раздел 7) |

CORE §0.4 описывает тринадцать компонентов; `clock` и `platform` в таблице нет, они учтены как `open`. Тест `tests/acceptance.lm2` (DraftAcceptance) проверяет все компоненты и в таблице не показан.

## 2. Файлы замыкания

| Файл | Головы верхнего уровня | Компонент | Основание | Ссылок `c.` (linux) | `@c.` | `sys\c` | Ветви `os:` |
| --- | --- | --- | --- | ---: | ---: | ---: | --- |
| `kernel/arena.lm2` | `Arena` | `arena` | группа Arena | 1 | 0 | 0 | — |
| `kernel/arrays.lm2` | `Arrays` | `records` | группа Arrays: хранение массивов | 0 | 0 | 0 | — |
| `kernel/calls.lm2` | `Calls` | `binding` | группа Calls; по имени, назначение неясно | 0 | 0 | 0 | — |
| `kernel/checkpoint.lm2` | `Checkpoint` | `thread` | группа Checkpoint: сохранение Thread | 0 | 0 | 0 | — |
| `kernel/child.lm2` | `Child` | `thread` | группа Child: дети Thread; по имени | 0 | 0 | 0 | — |
| `kernel/clock.lm2` | `Clock` | `open` | группа Clock: часы; компонента в CORE §0.4 нет | 0 | 0 | 0 | — |
| `kernel/collection.lm2` | `Collection` | `thread` | группа Collection: сборка (CORE: thread, collection) | 0 | 0 | 0 | — |
| `kernel/deliver.lm2` | `Deliver` | `thread` | группа Deliver: почта (CORE: thread, mail) | 0 | 0 | 0 | — |
| `kernel/execution_roots.lm2` | `ExecutionRoots` | `thread` | группа ExecutionRoots: корни (CORE: thread, roots) | 0 | 0 | 0 | — |
| `kernel/executor.lm2` | `Executor` | `thread` | группа Executor: R0 (CORE: thread) | 0 | 0 | 0 | — |
| `kernel/executor_mail.lm2` | `ExecutorMail` | `thread` | группа ExecutorMail: почта R0 (CORE: thread, mail) | 0 | 0 | 0 | — |
| `kernel/graph.lm2` | `Graph` | `graph` | группа Graph (CORE: graph) | 0 | 0 | 0 | — |
| `kernel/graph_transfer.lm2` | `GraphTransfer` | `interpreter` | группа GraphTransfer: перенос графа (CORE: interpreter, copy, import) | 0 | 0 | 0 | — |
| `kernel/layout.lm2` | `layout`, `sys\c\layout` | `records` | физические виды записей (PORTING); sys\c\layout — cdoor | 0 | 0 | 1 | — |
| `kernel/manager.lm2` | `Manager` | `open` | группа Manager: компоненты менеджера в CORE §0.4 нет | 0 | 0 | 0 | — |
| `kernel/manager_running.lm2` | `RunningManager` | `open` | группа RunningManager: компоненты в CORE §0.4 нет | 0 | 0 | 0 | — |
| `kernel/memory.lm2` | `Memory` | `arena` | выделение фрагментов: calloc, malloc, free (CORE: arena, chunks) | 35 | 0 | 0 | — |
| `kernel/message.lm2` | `Message` | `thread` | группа Message: владелец арены (CORE: thread) | 0 | 0 | 0 | — |
| `kernel/names.lm2` | `Names` | `names` | группа Names (CORE: names) | 0 | 0 | 0 | — |
| `kernel/orphan.lm2` | `Orphan` | `thread` | группа Orphan: сироты закрытых Thread; по имени | 0 | 0 | 0 | — |
| `kernel/ownership.lm2` | `Ownership` | `arena` | группа Ownership: интервальный индекс владения (CORE: arena) | 0 | 0 | 0 | — |
| `kernel/platform.lm2` | `Platform` | `open` | группы Platform и os: платформа; компоненты в CORE §0.4 нет | 45 | 6 | 2 | 2 блок(а): ветки `linux` нет, выбрана `default`; отброшено: win |
| `kernel/post.lm2` | `Post` | `thread` | группа Post: почта (work_plan §8a); по имени | 0 | 0 | 0 | — |
| `kernel/process_deadline.lm2` | `ProcessDeadline` | `open` | группа ProcessDeadline: дедлайн процесса; компоненты нет | 0 | 0 | 1 | — |
| `kernel/records.lm2` | `Records` | `records` | группа Records (CORE: records) | 0 | 0 | 0 | — |
| `kernel/reparent.lm2` | `Reparent` | `thread` | группа Reparent: перенос Thread с потомками (PORTING: Reparent\child_proposed) | 0 | 0 | 0 | — |
| `kernel/retention.lm2` | `Retention` | `thread` | группа Retention: сборщик своей цепочки (PORTING; CORE: thread, collection) | 0 | 0 | 0 | — |
| `kernel/running_lane.lm2` | `RunningLane` | `open` | группа RunningLane: полоса потока ОС; компоненты нет | 0 | 0 | 0 | — |
| `kernel/running_work.lm2` | `RunningWork` | `open` | группа RunningWork: работа потока ОС; компоненты нет | 0 | 0 | 1 | — |
| `kernel/runtime_records.lm2` | `RuntimeRecords` | `records` | группа RuntimeRecords (CORE: records) | 0 | 0 | 0 | — |
| `kernel/schedule.lm2` | `Schedule` | `thread` | группа Schedule: расписание Thread; по имени | 0 | 0 | 0 | — |
| `kernel/service.lm2` | `Service` | `arena` | рост арены и нехватка памяти (по комментарию файла) | 0 | 0 | 0 | — |
| `kernel/settle.lm2` | `Settle` | `thread` | закрытие Thread (по комментарию файла) | 0 | 0 | 0 | — |
| `kernel/tables.lm2` | `Tables` | `names` | группа Tables: таблицы {адрес → имя} (CORE: names) | 0 | 0 | 0 | — |
| `kernel/thread.lm2` | `Thread` | `thread` | группа Thread (CORE: thread) | 3 | 0 | 1 | — |
| `kernel/thread_mail.lm2` | `ThreadMail` | `thread` | группа ThreadMail: почта Thread (CORE: thread, mail) | 0 | 0 | 0 | — |
| `kernel/thread_tls.lm2` | `tls`, `sys\c\tls` | `thread` | tls: текущий Thread на поток ОС; sys\c\tls — cdoor | 0 | 0 | 1 | — |
| `kernel/turn.lm2` | `Turn` | `thread` | группа Turn: граница хода (sys\endturn; CORE: thread) | 0 | 0 | 0 | — |
| `kernel/types.lm2` | `Types` | `types` | группа Types (CORE: types) | 0 | 0 | 0 | — |
| `tests/acceptance.lm2` | `DraftAcceptance` | `все` | DraftAcceptance: приёмка первой сборки | 0 | 0 | 0 | — |
| `tests/arrays.lm2` | `ArrayCheck` | `records` | ArrayCheck; по имени группы | 0 | 0 | 0 | — |
| `tests/base.lm2` | `DraftChecks` | `arena, types, records, names` | DraftChecks: базовые самопроверки (CORE §0.7, пункт 4) | 0 | 0 | 0 | — |
| `tests/executor.lm2` | `ExecutorCheck` | `thread` | ExecutorCheck; по имени группы | 0 | 0 | 0 | — |
| `tests/executor_mail.lm2` | `ExecutorMailCheck` | `thread` | ExecutorMailCheck; по имени группы | 0 | 0 | 0 | — |
| `tests/graph_tables.lm2` | `GraphTablesCheck` | `names` | GraphTablesCheck; по имени группы | 0 | 0 | 0 | — |
| `tests/mail.lm2` | `MailCheck` | `thread` | MailCheck; по имени группы | 0 | 0 | 0 | — |
| `tests/memory.lm2` | `MemoryCheck` | `arena` | MemoryCheck; по имени группы | 0 | 0 | 0 | — |
| `tests/names.lm2` | `NamesCheck` | `names` | NamesCheck; по имени группы | 0 | 0 | 0 | — |
| `tests/ownership.lm2` | `OwnershipCheck` | `arena` | OwnershipCheck; по имени группы | 0 | 0 | 0 | — |
| `tests/physical.lm2` | `PhysicalCheck` | `arena` | PhysicalCheck; по имени группы | 0 | 0 | 0 | — |
| `tests/places.lm2` | `PlacesCheck` | `binding` | PlacesCheck: логические места; по имени группы | 0 | 0 | 0 | — |
| `tests/running.lm2` | `RunningCheck` | `open` | RunningCheck: потоки ОС; по имени группы | 0 | 0 | 0 | — |
| `tests/thread.lm2` | `ThreadCheck` | `thread` | ThreadCheck; по имени группы | 0 | 0 | 0 | — |

## 3. Ветвь `os:` и отброшенные ветви

Выбор как в [`model.py`](../../../bootstrap/model.py) (`select_os`): ветка с именем цели, иначе `default`. Для цели `linux` в черновике ветки с этим именем нет, выбрана `default` во всех 2 блоках `os:`. Отброшенные ветви `win` дают 11 имён `c.`, которых нет в замыкании `linux`: `c.CloseHandle`, `c.CreateThread`, `c.GetCurrentThreadId`, `c.GetTickCount64`, `c.HANDLE`, `c.INFINITE`, `c.Sleep`, `c.WAIT_OBJECT_0`, `c.WaitForSingleObject`, `c._getcwd`, `c.lmx_callback_win32`. Их проверка — на Windows короткими сборками (правило AGENTS: полные самосборки только на WSL).

## 4. Внешние символы C

Имён `c.` в замыкании linux: 56 (вызовов 42; значений и типов 14). В таблицах переводчика [`ctables.py`](../../../bootstrap/ctables.py): 53; объявлены в черновике (`sys\c\tls`): 1; не описаны: 2. Переводчик отказывает в значении без описания («C constant has no bootstrap ABI description», [`compiler.py`](../../../bootstrap/compiler.py), строки 944–946 и 966–968) и в вызове, которого нет в `C_ATOMIC` и `C_RETURNS` (строки 1085–1088).

**Сверка со снимком каталога lmx-dev** (запрос `via = 'door'`, снимок ревизии `ca78a939…`). Текущий каталог (ревизия `ebe18253…`) помечает 59 путей устаревшими и не отдаёт ни одной door-строки, поэтому сверка идёт со снимком. В снимке 39 имён `c.`; в замыкании linux — 56. Совпадают: 39. Только в снимке: нет. Только в замыкании среди вызовов: closedir, opendir, readdir — введены после ревизии снимка коммитом `dfd7cee8f` (`git log -S`). Только в замыкании среди значений и типов: CLOCK_MONOTONIC, LmxCallback, NULL, UINT_MAX, __ATOMIC_ACQUIRE, __ATOMIC_RELAXED, __ATOMIC_RELEASE, dirent, lmx_callback_posix, lmx_thread_current, pthread_t, stderr, time_t, timespec — door-список их не содержит по определению.

| Символ | Вид | Ссылок | Места (до трёх) | Таблица переводчика | Упоминаний в `runtime.py` (текст) | Каталог lmx-dev |
| --- | --- | ---: | --- | --- | ---: | --- |
| `c.CLOCK_MONOTONIC` | value | 1 | `kernel/platform.lm2:187` | C_CONSTANTS | 0 | нет |
| `c.LmxCallback` | type | 1 | `kernel/platform.lm2:215` | FOREIGN_TYPES | 16 | нет |
| `c.NULL` | value | 4 | `kernel/platform.lm2:22`; `kernel/platform.lm2:205`; `kernel/platform.lm2:219` | C_CONSTANTS | 34 | нет |
| `c.UINT_MAX` | value | 1 | `kernel/platform.lm2:45` | C_CONSTANTS | 0 | нет |
| `c.__ATOMIC_ACQUIRE` | value | 3 | `kernel/memory.lm2:90`; `kernel/memory.lm2:105`; `kernel/memory.lm2:125` | C_CONSTANTS | 0 | нет |
| `c.__ATOMIC_RELAXED` | value | 5 | `kernel/memory.lm2:88`; `kernel/memory.lm2:96`; `kernel/memory.lm2:111` | C_CONSTANTS | 0 | нет |
| `c.__ATOMIC_RELEASE` | value | 2 | `kernel/memory.lm2:98`; `kernel/memory.lm2:131` | C_CONSTANTS | 0 | нет |
| `c.__atomic_exchange_n` | call | 1 | `kernel/memory.lm2:105` | C_ATOMIC | 0 | есть |
| `c.__atomic_load_n` | call | 5 | `kernel/memory.lm2:88`; `kernel/memory.lm2:90`; `kernel/memory.lm2:111` | C_ATOMIC | 0 | есть |
| `c.__atomic_store_n` | call | 4 | `kernel/memory.lm2:96`; `kernel/memory.lm2:98`; `kernel/memory.lm2:117` | C_ATOMIC | 0 | есть |
| `c.abort` | call | 1 | `kernel/platform.lm2:23` | C_RETURNS | 0 | есть |
| `c.calloc` | call | 1 | `kernel/memory.lm2:50` | C_RETURNS | 1 | есть |
| `c.clock_gettime` | call | 1 | `kernel/platform.lm2:187` | C_RETURNS | 0 | есть |
| `c.closedir` | call | 1 | `kernel/platform.lm2:87` | C_RETURNS | 0 | нет |
| `c.dirent` | type | 1 | `kernel/platform.lm2:94` | FOREIGN_TYPES | 0 | нет |
| `c.exit` | call | 1 | `kernel/platform.lm2:34` | C_RETURNS | 2 | есть |
| `c.fclose` | call | 1 | `kernel/platform.lm2:57` | C_RETURNS | 0 | есть |
| `c.fflush` | call | 1 | `kernel/platform.lm2:22` | C_RETURNS | 0 | есть |
| `c.fopen` | call | 1 | `kernel/platform.lm2:52` | C_RETURNS | 0 | есть |
| `c.fputs` | call | 2 | `kernel/platform.lm2:21`; `kernel/platform.lm2:76` | C_RETURNS | 0 | есть |
| `c.fread` | call | 1 | `kernel/platform.lm2:67` | C_RETURNS | 0 | есть |
| `c.free` | call | 1 | `kernel/memory.lm2:62` | C_RETURNS | 2 | есть |
| `c.fwrite` | call | 1 | `kernel/platform.lm2:69` | C_RETURNS | 0 | есть |
| `c.getcwd` | call | 1 | `kernel/platform.lm2:233` | C_RETURNS | 0 | есть |
| `c.getenv` | call | 1 | `kernel/platform.lm2:40` | C_RETURNS | 0 | есть |
| `c.lmx_allocations` | call | 1 | `kernel/memory.lm2:70` | C_RETURNS | 1 | есть |
| `c.lmx_callback_call` | call | 1 | `kernel/thread.lm2:530` | C_RETURNS | 1 | есть |
| `c.lmx_callback_posix` | value | 1 | `kernel/platform.lm2:219` | C_CONSTANTS | 1 | нет |
| `c.lmx_callback_release` | call | 2 | `kernel/arena.lm2:137`; `kernel/platform.lm2:111` | C_RETURNS | 1 | есть |
| `c.lmx_count_allocation` | call | 1 | `kernel/memory.lm2:78` | C_RETURNS | 1 | есть |
| `c.lmx_count_growth` | call | 1 | `kernel/memory.lm2:80` | C_RETURNS | 1 | есть |
| `c.lmx_count_search` | call | 1 | `kernel/memory.lm2:82` | C_RETURNS | 1 | есть |
| `c.lmx_growth` | call | 1 | `kernel/memory.lm2:72` | C_RETURNS | 1 | есть |
| `c.lmx_searches` | call | 1 | `kernel/memory.lm2:74` | C_RETURNS | 1 | есть |
| `c.lmx_thread_current` | value | 2 | `kernel/thread.lm2:30`; `kernel/thread.lm2:35` | sys\c\tls (черновик) | 0 | нет |
| `c.malloc` | call | 1 | `kernel/memory.lm2:57` | C_RETURNS | 1 | есть |
| `c.memcmp` | call | 1 | `kernel/memory.lm2:29` | C_RETURNS | 0 | есть |
| `c.memcpy` | call | 1 | `kernel/memory.lm2:12` | C_RETURNS | 8 | есть |
| `c.memmove` | call | 1 | `kernel/memory.lm2:14` | C_RETURNS | 1 | есть |
| `c.memset` | call | 1 | `kernel/memory.lm2:21` | C_RETURNS | 7 | есть |
| `c.nanosleep` | call | 1 | `kernel/platform.lm2:205` | C_RETURNS | 0 | есть |
| `c.opendir` | call | 1 | `kernel/platform.lm2:82` | C_RETURNS | 0 | нет |
| `c.printf` | call | 2 | `kernel/platform.lm2:29`; `kernel/platform.lm2:105` | C_RETURNS | 0 | есть |
| `c.pthread_create` | call | 1 | `kernel/platform.lm2:219` | C_RETURNS | 0 | есть |
| `c.pthread_join` | call | 1 | `kernel/platform.lm2:226` | C_RETURNS | 0 | есть |
| `c.pthread_self` | call | 1 | `kernel/platform.lm2:181` | C_RETURNS | 0 | есть |
| `c.pthread_t` | type/value | 5 | `kernel/platform.lm2:211`; `kernel/platform.lm2:218`; `kernel/platform.lm2:225` | FOREIGN_TYPES | 0 | нет |
| `c.puts` | call | 1 | `kernel/platform.lm2:19` | C_RETURNS | 0 | есть |
| `c.readdir` | call | 1 | `kernel/platform.lm2:94` | C_RETURNS | 0 | нет |
| `c.rewind` | call | 1 | `kernel/platform.lm2:59` | C_RETURNS | 1 | есть |
| `c.sched_yield` | call | 1 | `kernel/platform.lm2:197` | C_RETURNS | 0 | есть |
| `c.stderr` | value | 1 | `kernel/platform.lm2:21` | C_CONSTANTS | 2 | нет |
| `c.strcmp` | call | 1 | `kernel/memory.lm2:36` | C_RETURNS | 4 | есть |
| `c.strlen` | call | 1 | `kernel/memory.lm2:42` | C_RETURNS | 1 | есть |
| `c.time_t` | value | 1 | `kernel/platform.lm2:203` | нет | 0 | нет |
| `c.timespec` | value | 4 | `kernel/platform.lm2:186`; `kernel/platform.lm2:202` | нет | 0 | нет |

Не описаны таблицами переводчика (2): `c.time_t`, `c.timespec`.

Служебные формы языка из того же снимка (не имена C; CORE §0.5 — приёмники `sys\c`): `length` (215), `parent` (29), `sys\c\callback` (3), `sys\c\zero` (2), `sys\changeParent` (23).

## 5. Список проверок первой сборки

**Список пуст: 0 записей.** Основание:

- [CORE §0.7, пункт 7](../../../../docs/spec/CORE.md#first-build): «The forms of the first build contain no `test` and no other form whose translation needs execution, so the list of such checks of the first closure is empty, and the recipe of the build tool records the empty list explicitly.»
- Исполнение по языку: [`sys\compile`](../../../../html/LMX_semantics.en.md#explicit-compilation) «also runs build tests»; `sys\check`, `sys\checkL3` и `sys\translate` приложение не запускают ([`html/LMX_semantics.en.md`](../../../../html/LMX_semantics.en.md), строки 3455–3457).
- Проверка замыкания (в коде, без комментариев): `test` — 0; `sys\compile` — 0; `sys\check`, `sys\checkL3`, `sys\translate` — 0. В комментариях слово `test`: 1 (`tests/executor.lm2:44` и др.) — к форме не относится.
- Манифест `bootstrap-check.json` содержит ключи `format`, `inputs`, `entry`, `data_model`, `targetOs` и не содержит поля `build_checks`, которое README переводчика требует записывать пустым (раздел 7, пункт 1).

## 6. Служебные ограничения сверки

- Снимок каталога — результат одного запроса (ревизия `ca78a939…`); при изменении черновика его надо повторить.
- Цифры «ссылок» — число вхождений в тексте замыкания; это не число вызовов в исполнении.
- Компонент файла один, кроме `tests/base.lm2` и `tests/acceptance.lm2` (проверка нескольких компонентов); соответствие — по группам и комментариям файлов.

## 7. Открытые пункты

1. **Манифест без `build_checks`.** `bootstrap-check.json` (поля format, inputs, entry, data_model, targetOs) не содержит пустого списка проверок, который [README переводчика](../../../bootstrap/README.md) требует записывать в манифест (строка 66; «`build_checks: []`» — строка 462). Решение: добавить пустой список в рецепт сборки, как требует CORE §0.7 пункт 7.
2. **Символы без описания (2):** `c.time_t`, `c.timespec`. Переводчик отказывает в них: `c.timespec` стоит как значение, а в таблицах затравки есть только `FOREIGN_MEMBERS` (поля `timespec`); `time_t` есть только как тип поля, тип `time_t` не принимается (`FOREIGN_TYPES`). Для первой сборки их надо описать в таблицах затравки или убрать из замыкания — решение на этапе 3.
3. **Файлы вне CORE §0.4 (8):** `kernel/clock.lm2`, `kernel/manager.lm2`, `kernel/manager_running.lm2`, `kernel/platform.lm2`, `kernel/process_deadline.lm2`, `kernel/running_lane.lm2`, `kernel/running_work.lm2`, `tests/running.lm2`. Назначение открыто в разделе 2 (вопросы о часах, платформе и менеджере); в черновике это группы `Clock`, `Platform`, `Manager`, `RunningManager`, `ProcessDeadline`, `RunningLane`, `RunningWork`.
4. **Типы `@c.` (6 в замыкании).** Объявления типа C — в файлах: `kernel/platform.lm2` (6). Они нужны приёмнику `cdoor` на этапе 3; по [таблице приёмки первого пункта](../first-item/ACCEPTANCE-LEDGER.md) H30 `@c.` остались в `platform.lm2`, тип `LmxCallback` объявляется в обёртке Platform.
5. **Каталог lmx-dev устарел.** Текущий каталог (ревизия `ebe18253…`) помечает 59 путей устаревшими: 2 удалённых файла `kernel/gate.lm2` и `tests/gate.lm2` (удалены в `6833f890c`), 4 файла `lmx-dev/gate/`, 53 файла замыкания; door-строк сейчас нет. Сверка выполнена со снимком ревизии `ca78a939…`. Пересборка каталога (`catalogue_build`) — решение лида: до неё финальная сверка не сделана.
6. **Win-ветви (11 имён)** проверяются только на Windows короткими сборками; в первой сборке на linux они не участвуют.

