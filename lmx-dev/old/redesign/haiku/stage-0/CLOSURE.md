# Опись замыкания первой сборки (раздел 6 плана этапа 0)

Исполнитель: Haiku. Замыкание — [`lmx-dev/kernel-draft`](../../../kernel-draft/): входы `kernel` и `tests` из [`bootstrap-check.json`](../../../kernel-draft/bootstrap-check.json): точка входа `DraftChecks\run`, модель данных `lp64`, цель `linux`. Файлов: 53 (ядро 39, тесты 14).

Числа получены чтением исходников, таблиц переводчика и снимка каталога lmx-dev. Ни одной сборки, перевода или программы не выполнялось. Скрипт: [`closure_inventory.py`](closure_inventory.py).

## 1. Компоненты CORE и файлы черновика

| Компонент | Файлов ядра | Файлы ядра | Тесты | Состояние |
| --- | ---: | --- | --- | --- |
| `arena` | 4 | `arena.lm2`, `memory.lm2`, `ownership.lm2`, `service.lm2`, группа `ref` файла `platform.lm2` (выделение через `Memory\`, строки 208–212, ветвь default) | `base.lm2`, `memory.lm2`, `ownership.lm2`, `physical.lm2` | в черновике |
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
| `thread` | 25 | `checkpoint.lm2`, `child.lm2`, `clock.lm2`, `collection.lm2`, `deliver.lm2`, `execution_roots.lm2`, `executor.lm2`, `executor_mail.lm2`, `manager.lm2`, `manager_running.lm2`, `message.lm2`, `orphan.lm2`, `platform.lm2`, `post.lm2`, `process_deadline.lm2`, `reparent.lm2`, `retention.lm2`, `running_lane.lm2`, `running_work.lm2`, `schedule.lm2`, `settle.lm2`, `thread.lm2`, `thread_mail.lm2`, `thread_tls.lm2`, `turn.lm2` | `executor.lm2`, `executor_mail.lm2`, `mail.lm2`, `running.lm2`, `thread.lm2` | CORE §0.4: «Thread, the start of R0 under the stub, roots; then mail, sys\endturn, saving of a Thread, collection»; файлы среды выполнения потоков ОС отнесены сюда (решение Opus, пункт 3): `clock`, `manager`, `manager_running`, `process_deadline`, `running_lane`, `running_work`, `platform` как слой обёрток, тест `running.lm2` |

CORE §0.4 описывает тринадцать компонентов. Компонент `clock`, `platform`, `manager` и `running` в CORE нет: их файлы отнесены к `thread` решением Opus (пункт 3); группа `ref` платформы — к `arena`. Тест `tests/acceptance.lm2` (DraftAcceptance) проверяет все компоненты и в таблице не показан.

## 2. Файлы замыкания

| Файл | Головы верхнего уровня | Компонент | Основание | Ссылок `c.` (linux) | `@c.` | `sys\c` | Ветви `os:` |
| --- | --- | --- | --- | ---: | ---: | ---: | --- |
| `kernel/arena.lm2` | `Arena` | `arena` | группа Arena | 1 | 0 | 0 | — |
| `kernel/arrays.lm2` | `Arrays` | `records` | группа Arrays: хранение массивов | 0 | 0 | 0 | — |
| `kernel/calls.lm2` | `Calls` | `binding` | группа Calls; по имени, назначение неясно | 0 | 0 | 0 | — |
| `kernel/checkpoint.lm2` | `Checkpoint` | `thread` | группа Checkpoint: сохранение Thread | 0 | 0 | 0 | — |
| `kernel/child.lm2` | `Child` | `thread` | группа Child: дети Thread; по имени | 0 | 0 | 0 | — |
| `kernel/clock.lm2` | `Clock` | `thread` | группа Clock: часы потока; решение Opus, пункт 3 | 0 | 0 | 0 | — |
| `kernel/collection.lm2` | `Collection` | `thread` | группа Collection: сборка (CORE: thread, collection) | 0 | 0 | 0 | — |
| `kernel/deliver.lm2` | `Deliver` | `thread` | группа Deliver: почта (CORE: thread, mail) | 0 | 0 | 0 | — |
| `kernel/execution_roots.lm2` | `ExecutionRoots` | `thread` | группа ExecutionRoots: корни (CORE: thread, roots) | 0 | 0 | 0 | — |
| `kernel/executor.lm2` | `Executor` | `thread` | группа Executor: R0 (CORE: thread) | 0 | 0 | 0 | — |
| `kernel/executor_mail.lm2` | `ExecutorMail` | `thread` | группа ExecutorMail: почта R0 (CORE: thread, mail) | 0 | 0 | 0 | — |
| `kernel/graph.lm2` | `Graph` | `graph` | группа Graph (CORE: graph) | 0 | 0 | 0 | — |
| `kernel/graph_transfer.lm2` | `GraphTransfer` | `interpreter` | группа GraphTransfer: перенос графа (CORE: interpreter, copy, import) | 0 | 0 | 0 | — |
| `kernel/layout.lm2` | `layout`, `sys\c\layout` | `records` | физические виды записей (PORTING); sys\c\layout — cdoor | 0 | 0 | 1 | — |
| `kernel/manager.lm2` | `Manager` | `thread` | группа Manager: менеджер потоков; решение Opus, пункт 3 | 0 | 0 | 0 | — |
| `kernel/manager_running.lm2` | `RunningManager` | `thread` | RunningManager: работа менеджера потоков ОС; решение Opus, пункт 3 | 0 | 0 | 0 | — |
| `kernel/memory.lm2` | `Memory` | `arena` | выделение фрагментов: calloc, malloc, free (CORE: arena, chunks) | 35 | 0 | 0 | — |
| `kernel/message.lm2` | `Message` | `thread` | группа Message: владелец арены (CORE: thread) | 0 | 0 | 0 | — |
| `kernel/names.lm2` | `Names` | `names` | группа Names (CORE: names) | 0 | 0 | 0 | — |
| `kernel/orphan.lm2` | `Orphan` | `thread` | группа Orphan: сироты закрытых Thread; по имени | 0 | 0 | 0 | — |
| `kernel/ownership.lm2` | `Ownership` | `arena` | группа Ownership: интервальный индекс владения (CORE: arena) | 0 | 0 | 0 | — |
| `kernel/platform.lm2` | `Platform` | `thread` | обёртки платформы; группа ref — память, к arena (решение Opus, пункт 3) | 45 | 12 | 2 | 2 блок(а): ветки `linux` нет, выбрана `default`; отброшено: win |
| `kernel/post.lm2` | `Post` | `thread` | группа Post: почта (work_plan §8a); по имени | 0 | 0 | 0 | — |
| `kernel/process_deadline.lm2` | `ProcessDeadline` | `thread` | ProcessDeadline: дедлайн ожидания потока; решение Opus, пункт 3 | 0 | 0 | 1 | — |
| `kernel/records.lm2` | `Records` | `records` | группа Records (CORE: records) | 0 | 0 | 0 | — |
| `kernel/reparent.lm2` | `Reparent` | `thread` | группа Reparent: перенос Thread с потомками (PORTING: Reparent\child_proposed) | 0 | 0 | 0 | — |
| `kernel/retention.lm2` | `Retention` | `thread` | группа Retention: сборщик своей цепочки (PORTING; CORE: thread, collection) | 0 | 0 | 0 | — |
| `kernel/running_lane.lm2` | `RunningLane` | `thread` | RunningLane: полоса потока ОС; решение Opus, пункт 3 | 0 | 0 | 0 | — |
| `kernel/running_work.lm2` | `RunningWork` | `thread` | RunningWork: работа потока ОС; решение Opus, пункт 3 | 0 | 0 | 1 | — |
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
| `tests/running.lm2` | `RunningCheck` | `thread` | RunningCheck: проверка потоков ОС; решение Opus, пункт 3 | 0 | 0 | 0 | — |
| `tests/thread.lm2` | `ThreadCheck` | `thread` | ThreadCheck; по имени группы | 0 | 0 | 0 | — |

## 3. Ветвь `os:` и отброшенные ветви

Выбор как в [`model.py`](../../../bootstrap/model.py) (`select_os`): ветка с именем цели, иначе `default`. Для цели `linux` в черновике ветки с этим именем нет, выбрана `default` во всех 2 блоках `os:`. Отброшенные ветви `win` дают 11 имён `c.`, которых нет в замыкании `linux`: `c.CloseHandle`, `c.CreateThread`, `c.GetCurrentThreadId`, `c.GetTickCount64`, `c.HANDLE`, `c.INFINITE`, `c.Sleep`, `c.WAIT_OBJECT_0`, `c.WaitForSingleObject`, `c._getcwd`, `c.lmx_callback_win32`. Их проверка — на Windows короткими сборками (правило AGENTS: полные самосборки только на WSL).

Вызовы ветви win, которые есть в каталоге (после пересборки): `c.CloseHandle`, `c.CreateThread`, `c.GetCurrentThreadId`, `c.GetTickCount64`, `c.Sleep`, `c.WaitForSingleObject`, `c._getcwd`.

## 4. Внешние символы C

Имён `c.` в замыкании linux: 56 (вызовов 42; значений и типов 14). В таблицах переводчика [`ctables.py`](../../../bootstrap/ctables.py): 55; объявлены в черновике (`sys\c\tls`): 1; не описаны: 0. Переводчик отказывает в значении без описания («C constant has no bootstrap ABI description», [`compiler.py`](../../../bootstrap/compiler.py), строки 944–946 и 966–968) и в вызове, которого нет в `C_ATOMIC` и `C_RETURNS` (строки 1085–1088).

**Сверка с каталогом lmx-dev.** Запрос `via = 'door'` после пересборки Opus, ревизия `a0224843c…`; устаревших путей 6, все вне замыкания. Каталог записывает `c.`-имена только как door-вызовы: 49 имён, 60 строк. Вызовов в замыкании linux 42; все есть в каталоге. Вызовы ветви win (нет в замыкании linux): 7 — CloseHandle, CreateThread, GetCurrentThreadId, GetTickCount64, Sleep, WaitForSingleObject, _getcwd; в каталоге есть 7 из 7. Есть в каталоге, но не в замыкании и не в ветви win: нет. `opendir`, `readdir`, `closedir` в замыкании и в каталоге: да (введены коммитом `dfd7cee8f`). Значения и типы замыкания (14, в том числе `time_t`, `timespec`, `NULL`, `stderr`) каталог как `c.`-имена не записывает, поэтому в сверке они не участвуют; их описание — разделы 4 и 4.1.

| Символ | Вид | Ссылок | Места (до трёх) | Таблица переводчика | Упоминаний в `runtime.py` (текст) | Каталог lmx-dev |
| --- | --- | ---: | --- | --- | ---: | --- |
| `c.CLOCK_MONOTONIC` | value | 1 | `kernel/platform.lm2:187` | C_CONSTANTS | 0 | нет: значение или тип |
| `c.LmxCallback` | type | 1 | `kernel/platform.lm2:215` | FOREIGN_TYPES | 16 | нет: значение или тип |
| `c.NULL` | value | 4 | `kernel/platform.lm2:22`; `kernel/platform.lm2:205`; `kernel/platform.lm2:219` | C_CONSTANTS | 34 | нет: значение или тип |
| `c.UINT_MAX` | value | 1 | `kernel/platform.lm2:45` | C_CONSTANTS | 0 | нет: значение или тип |
| `c.__ATOMIC_ACQUIRE` | value | 3 | `kernel/memory.lm2:90`; `kernel/memory.lm2:105`; `kernel/memory.lm2:125` | C_CONSTANTS | 0 | нет: значение или тип |
| `c.__ATOMIC_RELAXED` | value | 5 | `kernel/memory.lm2:88`; `kernel/memory.lm2:96`; `kernel/memory.lm2:111` | C_CONSTANTS | 0 | нет: значение или тип |
| `c.__ATOMIC_RELEASE` | value | 2 | `kernel/memory.lm2:98`; `kernel/memory.lm2:131` | C_CONSTANTS | 0 | нет: значение или тип |
| `c.__atomic_exchange_n` | call | 1 | `kernel/memory.lm2:105` | C_ATOMIC | 0 | есть (door) |
| `c.__atomic_load_n` | call | 5 | `kernel/memory.lm2:88`; `kernel/memory.lm2:90`; `kernel/memory.lm2:111` | C_ATOMIC | 0 | есть (door) |
| `c.__atomic_store_n` | call | 4 | `kernel/memory.lm2:96`; `kernel/memory.lm2:98`; `kernel/memory.lm2:117` | C_ATOMIC | 0 | есть (door) |
| `c.abort` | call | 1 | `kernel/platform.lm2:23` | C_RETURNS | 0 | есть (door) |
| `c.calloc` | call | 1 | `kernel/memory.lm2:50` | C_RETURNS | 1 | есть (door) |
| `c.clock_gettime` | call | 1 | `kernel/platform.lm2:187` | C_RETURNS | 0 | есть (door) |
| `c.closedir` | call | 1 | `kernel/platform.lm2:87` | C_RETURNS | 0 | есть (door) |
| `c.dirent` | type | 1 | `kernel/platform.lm2:94` | FOREIGN_TYPES | 0 | нет: значение или тип |
| `c.exit` | call | 1 | `kernel/platform.lm2:34` | C_RETURNS | 2 | есть (door) |
| `c.fclose` | call | 1 | `kernel/platform.lm2:57` | C_RETURNS | 0 | есть (door) |
| `c.fflush` | call | 1 | `kernel/platform.lm2:22` | C_RETURNS | 0 | есть (door) |
| `c.fopen` | call | 1 | `kernel/platform.lm2:52` | C_RETURNS | 0 | есть (door) |
| `c.fputs` | call | 2 | `kernel/platform.lm2:21`; `kernel/platform.lm2:76` | C_RETURNS | 0 | есть (door) |
| `c.fread` | call | 1 | `kernel/platform.lm2:67` | C_RETURNS | 0 | есть (door) |
| `c.free` | call | 1 | `kernel/memory.lm2:62` | C_RETURNS | 2 | есть (door) |
| `c.fwrite` | call | 1 | `kernel/platform.lm2:69` | C_RETURNS | 0 | есть (door) |
| `c.getcwd` | call | 1 | `kernel/platform.lm2:233` | C_RETURNS | 0 | есть (door) |
| `c.getenv` | call | 1 | `kernel/platform.lm2:40` | C_RETURNS | 0 | есть (door) |
| `c.lmx_allocations` | call | 1 | `kernel/memory.lm2:70` | C_RETURNS | 1 | есть (door) |
| `c.lmx_callback_call` | call | 1 | `kernel/thread.lm2:530` | C_RETURNS | 1 | есть (door) |
| `c.lmx_callback_posix` | value | 1 | `kernel/platform.lm2:219` | C_CONSTANTS | 1 | нет: значение или тип |
| `c.lmx_callback_release` | call | 2 | `kernel/arena.lm2:137`; `kernel/platform.lm2:111` | C_RETURNS | 1 | есть (door) |
| `c.lmx_count_allocation` | call | 1 | `kernel/memory.lm2:78` | C_RETURNS | 1 | есть (door) |
| `c.lmx_count_growth` | call | 1 | `kernel/memory.lm2:80` | C_RETURNS | 1 | есть (door) |
| `c.lmx_count_search` | call | 1 | `kernel/memory.lm2:82` | C_RETURNS | 1 | есть (door) |
| `c.lmx_growth` | call | 1 | `kernel/memory.lm2:72` | C_RETURNS | 1 | есть (door) |
| `c.lmx_searches` | call | 1 | `kernel/memory.lm2:74` | C_RETURNS | 1 | есть (door) |
| `c.lmx_thread_current` | value | 2 | `kernel/thread.lm2:30`; `kernel/thread.lm2:35` | sys\c\tls (черновик) | 0 | нет: значение или тип |
| `c.malloc` | call | 1 | `kernel/memory.lm2:57` | C_RETURNS | 1 | есть (door) |
| `c.memcmp` | call | 1 | `kernel/memory.lm2:29` | C_RETURNS | 0 | есть (door) |
| `c.memcpy` | call | 1 | `kernel/memory.lm2:12` | C_RETURNS | 8 | есть (door) |
| `c.memmove` | call | 1 | `kernel/memory.lm2:14` | C_RETURNS | 1 | есть (door) |
| `c.memset` | call | 1 | `kernel/memory.lm2:21` | C_RETURNS | 7 | есть (door) |
| `c.nanosleep` | call | 1 | `kernel/platform.lm2:205` | C_RETURNS | 0 | есть (door) |
| `c.opendir` | call | 1 | `kernel/platform.lm2:82` | C_RETURNS | 0 | есть (door) |
| `c.printf` | call | 2 | `kernel/platform.lm2:29`; `kernel/platform.lm2:105` | C_RETURNS | 0 | есть (door) |
| `c.pthread_create` | call | 1 | `kernel/platform.lm2:219` | C_RETURNS | 0 | есть (door) |
| `c.pthread_join` | call | 1 | `kernel/platform.lm2:226` | C_RETURNS | 0 | есть (door) |
| `c.pthread_self` | call | 1 | `kernel/platform.lm2:181` | C_RETURNS | 0 | есть (door) |
| `c.pthread_t` | type | 5 | `kernel/platform.lm2:211`; `kernel/platform.lm2:218`; `kernel/platform.lm2:225` | FOREIGN_TYPES | 0 | нет: значение или тип |
| `c.puts` | call | 1 | `kernel/platform.lm2:19` | C_RETURNS | 0 | есть (door) |
| `c.readdir` | call | 1 | `kernel/platform.lm2:94` | C_RETURNS | 0 | есть (door) |
| `c.rewind` | call | 1 | `kernel/platform.lm2:59` | C_RETURNS | 1 | есть (door) |
| `c.sched_yield` | call | 1 | `kernel/platform.lm2:197` | C_RETURNS | 0 | есть (door) |
| `c.stderr` | value | 1 | `kernel/platform.lm2:21` | C_CONSTANTS | 2 | нет: значение или тип |
| `c.strcmp` | call | 1 | `kernel/memory.lm2:36` | C_RETURNS | 4 | есть (door) |
| `c.strlen` | call | 1 | `kernel/memory.lm2:42` | C_RETURNS | 1 | есть (door) |
| `c.time_t` | type | 1 | `kernel/platform.lm2:203` | FOREIGN_TYPES | 0 | нет: значение или тип |
| `c.timespec` | type | 4 | `kernel/platform.lm2:186`; `kernel/platform.lm2:202` | FOREIGN_TYPES | 0 | нет: значение или тип |

Не описаны таблицами переводчика (0): нет.

Служебные формы языка из того же снимка (не имена C; CORE §0.5 — приёмники `sys\c`): `length` (215), `parent` (29), `sys\c\callback` (3), `sys\c\zero` (2), `sys\changeParent` (23).

### 4.1 Внешние типы C замыкания

Вид `type`: `@c.X`, объявление `c.X: …`, приведение `(cast: (c.X) …)`, `sizeof(c.X)` и аргумент `sys\c\zero(c.X)`. Заголовок — по стандарту C; «подключён» — есть ли `include:` с ним в ветви linux (строки `include:` в `kernel/platform.lm2` и его ветви `default`).

| Тип | Места | Заголовок | Подключён в ветви linux | Таблица переводчика |
| --- | --- | --- | --- | --- |
| `c.LmxCallback` | `kernel/platform.lm2:215` | нет: тип LMX, объявлен в обёртке Platform | — | FOREIGN_TYPES |
| `c.dirent` | `kernel/platform.lm2:94` | <dirent.h> | да | FOREIGN_TYPES |
| `c.pthread_t` | `kernel/platform.lm2:211`; `kernel/platform.lm2:218`; `kernel/platform.lm2:225` | <pthread.h> | да | FOREIGN_TYPES |
| `c.time_t` | `kernel/platform.lm2:203` | <time.h> | да | FOREIGN_TYPES |
| `c.timespec` | `kernel/platform.lm2:186`; `kernel/platform.lm2:202` | <time.h> | да | FOREIGN_TYPES |

Места внешних типов (8 вхождений; имена: `c.LmxCallback`, `c.dirent`, `c.pthread_t`, `c.time_t`, `c.timespec`) находятся только в `kernel/platform.lm2`: это обёртки платформы, ветвь default, группа Platform. Заголовок `<time.h>` подключён в ветви default (строка 12 файла) и в замыкании linux.

## 5. Список проверок первой сборки

**Список пуст: 0 записей.** Основание:

- [CORE §0.7, пункт 7](../../../../docs/spec/CORE.md#first-build): «The forms of the first build contain no `test` and no other form whose translation needs execution, so the list of such checks of the first closure is empty, and the recipe of the build tool records the empty list explicitly.»
- Исполнение по языку: [`sys\compile`](../../../../html/LMX_semantics.en.md#explicit-compilation) «also runs build tests»; `sys\check`, `sys\checkL3` и `sys\translate` приложение не запускают ([`html/LMX_semantics.en.md`](../../../../html/LMX_semantics.en.md), строки 3455–3457).
- Проверка замыкания (в коде, без комментариев): `test` — 0; `sys\compile` — 0; `sys\check`, `sys\checkL3`, `sys\translate` — 0. В комментариях слово `test`: 1 (`tests/executor.lm2:44` и др.) — к форме не относится.
- Явная запись пустого списка: [`bootstrap.py:104`](../../../bootstrap/bootstrap.py) пишет `"build_checks": []` в манифест выдачи; [`check_kernel_draft.py:148`](../../../bootstrap/check_kernel_draft.py) отказывает в замыкании, чей манифест не содержит `build_checks: []`. `bootstrap-check.json` — вход (ключи `format`, `inputs`, `entry`, `data_model`, `targetOs`), а не рецепт сборки.

## 6. Служебные ограничения сверки

- Сверка — по результату запроса к каталогу, пересобранному Opus (ревизия `a0224843c…`); при изменении черновика её надо повторить.
- Цифры «ссылок» — число вхождений в тексте замыкания; это не число вызовов в исполнении.
- Компонент файла один, кроме `tests/base.lm2` и `tests/acceptance.lm2` (проверка нескольких компонентов); соответствие — по группам и комментариям файлов.

## 7. Открытые пункты

1. **Пустой список проверок — закрыт** решением Opus (пункт 1): явная запись в `bootstrap.py:104` и `check_kernel_draft.py:148` (раздел 5).
2. **Символы без описания: нет.** Все 56 имён замыкания описаны таблицами переводчика или объявлены в черновике.
3. **Файлы вне CORE §0.4 — решено** (Opus, пункт 3): `kernel/clock.lm2`, `manager.lm2`, `manager_running.lm2`, `platform.lm2`, `process_deadline.lm2`, `running_lane.lm2`, `running_work.lm2` и `tests/running.lm2` относятся к `thread`; группа `ref` платформы (память) — к `arena`.
4. **Типы C в замыкании (12 вхождений).** Объявления и приведения типов C — в файлах: `kernel/platform.lm2` (12). Они нужны приёмнику `cdoor` на этапе 3; по [таблице приёмки первого пункта](../first-item/ACCEPTANCE-LEDGER.md) H30 `@c.` остались в `platform.lm2`, тип `LmxCallback` объявляется в обёртке Platform.
5. **Каталог lmx-dev — пересобран** (Opus; ревизия `a0224843c…`): 6 устаревших путей, все вне замыкания (`kernel-draft/kernel/gate.lm2`, `kernel-draft/tests/gate.lm2`, `lmx-dev/gate/`). Сверка в разделе 4 сделана по этой ревизии.
6. **Win-ветви (11 имён)** проверяются только на Windows короткими сборками; в первой сборке на linux они не участвуют.

