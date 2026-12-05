# Потоки и синхронизация

Потоки и синхронизация — библиотеки Apache APR, Apache APR-util, cute_sync, gb, SDL 3 и TinyCThread.

[Все группы операторов](../operators.ru.md)

Группа: `os\thread`.

| Библиотека | Справка | Адаптеры | Каталог |
| --- | --- | --- | --- |
| cute_sync | [Справка](../../docs/core_catalog/bindings/bundles_extra_cute_sync.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/bundles_extra_cute_sync.lm3) | [Каталог](../../docs/core_catalog/catalog/bundles_extra_cute_sync.lmx) |
| gb | [Справка](../../docs/core_catalog/bindings/bundles_extra_gb.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/bundles_extra_gb.lm3) | [Каталог](../../docs/core_catalog/catalog/bundles_extra_gb.lmx) |
| Apache APR | [Справка](../../docs/core_catalog/bindings/platform_extra_apr.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/platform_extra_apr.lm3) | [Каталог](../../docs/core_catalog/catalog/platform_extra_apr.lmx) |
| Apache APR-util | [Справка](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3) | [Каталог](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx) |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) | [Каталог](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx) |
| TinyCThread | [Справка](../../docs/core_catalog/bindings/systems_tinycthread.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/systems_tinycthread.lm3) | [Каталог](../../docs/core_catalog/catalog/systems_tinycthread.lmx) |

## Содержание

- [Потоки](#purpose-threads)
- [Mutex и критические секции](#purpose-mutex)
- [Условия, события и semaphore](#purpose-conditions)
- [Атомарные операции](#purpose-atomics)
- [Рабочие очереди и пулы](#purpose-workers)
- [Инициализация и время ожидания](#purpose-utilities)

<a id="purpose-threads"></a>
## Потоки

- [`os\thread\SDL_CleanupTLS`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4738) — Очистить все локальные данные TLS этого потока.
- [`os\thread\SDL_CreateThread`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4821) — Создать новый поток со стеком размера по умолчанию.
- [`os\thread\SDL_CreateThreadRuntime`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4823) — Предоставить точку входа для `SDL_CreateThread`.
- [`os\thread\SDL_CreateThreadWithProperties`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4824) — Создать новый поток с указанными свойствами.
- [`os\thread\SDL_CreateThreadWithPropertiesRuntime`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4826) — Предоставить точку входа для `SDL_CreateThreadWithProperties`.
- [`os\thread\SDL_DetachThread`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4878) — Разрешить потоку самостоятельно освободить ресурсы при завершении.
- [`os\thread\SDL_GetCurrentThreadID`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5079) — Получить идентификатор текущего потока.
- [`os\thread\SDL_GetTLS`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5340) — Получить значение текущего потока по идентификатору локального хранилища.
- [`os\thread\SDL_GetThreadID`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5351) — Получить идентификатор указанного потока.
- [`os\thread\SDL_GetThreadName`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5352) — Получить имя потока, заданное в `SDL_CreateThread()`.
- [`os\thread\SDL_GetThreadState`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5353) — Получить текущее состояние потока.
- [`os\thread\SDL_SetCurrentThreadPriority`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5901) — Задать приоритет текущего потока.
- [`os\thread\SDL_SetTLS`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5974) — Задать значение текущего потока по идентификатору локального хранилища.
- [`os\thread\SDL_WaitThread`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6154) — Дождаться завершения потока.
- [`os\thread\apr_pool_note_subprocess`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L605) — Зарегистрировать процесс для принудительного завершения при уничтожении пула.
- [`os\thread\apr_proc_create`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L614) — Создать новый процесс и выполнить в нём новую программу.
- [`os\thread\apr_proc_detach`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L615) — Отсоединить процесс от управляющего терминала.
- [`os\thread\apr_proc_fork`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L616)
- [`os\thread\apr_proc_kill`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L617)
- [`os\thread\apr_proc_other_child_alert`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L630) — Уведомить зарегистрированный callback обслуживания дочернего процесса о событии, обнаруженном приложением, например о завершении процесса.
- [`os\thread\apr_proc_other_child_refresh`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L631) — Проверить указанный дочерний процесс и вызвать callback обслуживания с кодом его состояния.
- [`os\thread\apr_proc_other_child_refresh_all`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L632) — Проверить все зарегистрированные дочерние процессы и вызвать callback обслуживания с кодом, соответствующим состоянию каждого процесса.
- [`os\thread\apr_proc_other_child_register`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L633) — Зарегистрировать `other_child`: дочерний процесс с callback обслуживания.
- [`os\thread\apr_proc_other_child_unregister`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L634) — Прекратить наблюдение за указанным дочерним процессом.
- [`os\thread\apr_proc_wait`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L635) — Дождаться завершения дочернего процесса.
- [`os\thread\apr_proc_wait_all_procs`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L636) — Дождаться завершения любого текущего дочернего процесса и вернуть сведения о нём.
- [`os\thread\apr_procattr_addrspace_set`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L637) — Указать, запускать ли дочерний процесс в собственном адресном пространстве или в пространстве родителя.
- [`os\thread\apr_procattr_child_err_set`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L638) — Установить `child_err` и `parent_err` в существующие значения `apr_file_t`.
- [`os\thread\apr_procattr_child_errfn_set`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L639) — Задать функцию обработки ошибки APR в дочернем процессе до запуска указанной программы.
- [`os\thread\apr_procattr_child_in_set`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L640) — Установить `child_in` и/или `parent_in` в существующие значения `apr_file_t`.
- [`os\thread\apr_procattr_child_out_set`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L641) — Установить `child_out` и `parent_out` в существующие значения `apr_file_t`.
- [`os\thread\apr_procattr_cmdtype_set`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L642) — Задать тип команды, запускаемой дочерним процессом.
- [`os\thread\apr_procattr_create`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L643) — Создать и инициализировать переменную `procattr`.
- [`os\thread\apr_procattr_detach_set`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L644) — Указать, запускать ли дочерний процесс в отсоединённом состоянии.
- [`os\thread\apr_procattr_dir_set`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L645) — Задать рабочий каталог дочернего процесса при запуске.
- [`os\thread\apr_procattr_error_check_set`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L646) — Настроить `apr_proc_create()` на передачу ошибок вызывающему коду при любой возможности, не оставляя их обнаружение дочернему процессу.
- [`os\thread\apr_procattr_group_set`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L647) — Задать группу для запуска процесса.
- [`os\thread\apr_procattr_io_set`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L648) — Указать, какие из `stdin`, `stdout` и `stderr` подключать к каналам при запуске дочернего процесса.
- [`os\thread\apr_procattr_limit_set`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L649) — Задать ограничения использования ресурсов при запуске нового процесса.
- [`os\thread\apr_procattr_perms_set_register`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L650) — Зарегистрировать функцию установки прав доступа.
- [`os\thread\apr_procattr_user_set`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L651) — Задать имя пользователя для запуска процесса.
- [`os\thread\apr_setup_signal_thread`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L674) — Настроить процесс на обработку всех сигналов одним потоком.
- [`os\thread\apr_signal_thread`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L691)
- [`os\thread\apr_thread_cond_broadcast`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L793) — Подать сигнал всем потокам, ожидающим указанную условную переменную.
- [`os\thread\apr_thread_cond_create`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L794) — Создать и инициализировать условную переменную для уведомления и планирования потоков одного процесса.
- [`os\thread\apr_thread_cond_destroy`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L795) — Уничтожить условную переменную и освободить связанную память.
- [`os\thread\apr_thread_cond_signal`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L796) — Разбудить один поток, ожидающий указанную условную переменную, если такой поток есть.
- [`os\thread\apr_thread_cond_timedwait`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L797) — Приостановить вызывающий поток до сигнала пробуждения или истечения тайм-аута.
- [`os\thread\apr_thread_cond_wait`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L798) — Приостановить вызывающий поток до сигнала пробуждения.
- [`os\thread\apr_thread_create`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L799) — Создать новый поток выполнения.
- [`os\thread\apr_thread_data_get`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L800)
- [`os\thread\apr_thread_data_set`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L801) — Задать пользовательские данные текущего потока.
- [`os\thread\apr_thread_detach`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L802)
- [`os\thread\apr_thread_exit`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L803) — Остановить текущий поток.
- [`os\thread\apr_thread_join`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L804) — Заблокировать выполнение до завершения указанного потока.
- [`os\thread\apr_thread_mutex_create`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L805) — Создать и инициализировать mutex для синхронизации потоков.
- [`os\thread\apr_thread_mutex_destroy`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L806) — Уничтожить mutex и освободить связанную память.
- [`os\thread\apr_thread_mutex_lock`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L807) — Захватить указанный mutex.
- [`os\thread\apr_thread_mutex_timedlock`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L808) — Попытаться захватить указанный mutex до истечения тайм-аута.
- [`os\thread\apr_thread_mutex_trylock`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L809) — Попытаться захватить указанный mutex.
- [`os\thread\apr_thread_mutex_unlock`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L810) — Освободить указанный mutex.
- [`os\thread\apr_thread_once`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L811) — Выполнить указанную функцию один раз независимо от числа вызывающих потоков.
- [`os\thread\apr_thread_once_init`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L812) — Инициализировать управляющую переменную для `apr_thread_once`.
- [`os\thread\apr_thread_pool_busy_count`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L426) — Получить текущее число занятых потоков.
- [`os\thread\apr_thread_pool_create`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L427) — Создать пул потоков.
- [`os\thread\apr_thread_pool_destroy`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L428) — Уничтожить пул потоков и остановить все его потоки.
- [`os\thread\apr_thread_pool_idle_count`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L429) — Получить текущее число простаивающих потоков.
- [`os\thread\apr_thread_pool_idle_max_get`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L430) — Получить максимальное число простаивающих потоков.
- [`os\thread\apr_thread_pool_idle_max_set`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L431) — Задать максимальное число простаивающих потоков.
- [`os\thread\apr_thread_pool_idle_wait_get`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L432) — Получить максимальное время ожидания в микросекундах для простаивающего потока сверх установленного лимита.
- [`os\thread\apr_thread_pool_idle_wait_set`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L433) — Задать максимальное время ожидания в микросекундах для простаивающего потока сверх установленного лимита.
- [`os\thread\apr_thread_pool_push`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L434) — Поместить задачу после остальных задач того же приоритета.
- [`os\thread\apr_thread_pool_schedule`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L435) — Запланировать выполнение задачи после задержки.
- [`os\thread\apr_thread_pool_scheduled_tasks_count`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L436) — Получить текущее число запланированных задач, ожидающих в очереди.
- [`os\thread\apr_thread_pool_task_owner_get`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L437) — Получить владельца задачи, которую сейчас выполняет поток.
- [`os\thread\apr_thread_pool_tasks_cancel`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L438) — Отменить задачи, отправленные владельцем.
- [`os\thread\apr_thread_pool_tasks_count`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L439) — Получить текущее число задач, ожидающих в очереди.
- [`os\thread\apr_thread_pool_tasks_high_count`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L440) — Получить наибольшее зафиксированное число задач, ожидающих выполнения.
- [`os\thread\apr_thread_pool_tasks_run_count`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L441) — Получить число выполненных задач.
- [`os\thread\apr_thread_pool_thread_max_get`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L442) — Получить максимальное число потоков.
- [`os\thread\apr_thread_pool_thread_max_set`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L443) — Задать максимальное число потоков.
- [`os\thread\apr_thread_pool_threads_count`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L444) — Получить текущее число потоков.
- [`os\thread\apr_thread_pool_threads_high_count`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L445) — Получить наибольшее зафиксированное число потоков.
- [`os\thread\apr_thread_pool_threads_idle_timeout_count`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L446) — Получить число простаивающих потоков, уничтоженных по тайм-ауту.
- [`os\thread\apr_thread_pool_threshold_get`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L447) — Получить или задать порог числа задач в очереди, при котором создаётся новый поток.
- [`os\thread\apr_thread_pool_threshold_set`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L448) — Получить или задать порог числа задач в очереди, при котором создаётся новый поток.
- [`os\thread\apr_thread_pool_top`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L449) — Поместить задачу перед остальными задачами того же приоритета.
- [`os\thread\apr_thread_rwlock_create`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L813) — Создать и инициализировать блокировку чтения и записи для синхронизации потоков.
- [`os\thread\apr_thread_rwlock_destroy`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L814) — Уничтожить блокировку чтения и записи и освободить связанную память.
- [`os\thread\apr_thread_rwlock_rdlock`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L815) — Захватить блокировку чтения с совместным доступом.
- [`os\thread\apr_thread_rwlock_tryrdlock`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L816) — Попытаться захватить блокировку чтения с совместным доступом.
- [`os\thread\apr_thread_rwlock_trywrlock`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L817) — Попытаться захватить блокировку записи с исключительным доступом.
- [`os\thread\apr_thread_rwlock_unlock`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L818) — Освободить блокировку чтения или записи, удерживаемую вызывающим потоком.
- [`os\thread\apr_thread_rwlock_wrlock`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L819) — Захватить блокировку записи с исключительным доступом.
- [`os\thread\apr_thread_yield`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L821) — Заставить текущий поток уступить процессор.
- [`os\thread\apr_threadattr_create`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L822) — Создать и инициализировать переменную `threadattr`.
- [`os\thread\apr_threadattr_detach_get`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L823) — Получить состояние отсоединения из `threadattr`.
- [`os\thread\apr_threadattr_detach_set`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L824) — Указать, создавать ли новые потоки отсоединёнными.
- [`os\thread\apr_threadattr_guardsize_set`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L825) — Задать размер защитной области стека новых потоков.
- [`os\thread\apr_threadattr_stacksize_set`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L826) — Задать размер стека новых потоков.
- [`os\thread\apr_threadkey_data_get`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L827)
- [`os\thread\apr_threadkey_data_set`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L828)
- [`os\thread\apr_threadkey_private_create`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L829)
- [`os\thread\apr_threadkey_private_delete`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L830)
- [`os\thread\apr_threadkey_private_get`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L831)
- [`os\thread\apr_threadkey_private_set`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L832)
- [`os\thread\cnd_broadcast`](../../docs/core_catalog/catalog/systems_tinycthread.lmx#L44) — Разбудить все потоки, ожидающие условную переменную.
- [`os\thread\cnd_destroy`](../../docs/core_catalog/catalog/systems_tinycthread.lmx#L45) — Освободить все ресурсы указанной условной переменной.
- [`os\thread\cnd_init`](../../docs/core_catalog/catalog/systems_tinycthread.lmx#L46) — Создать объект условной переменной.
- [`os\thread\cnd_signal`](../../docs/core_catalog/catalog/systems_tinycthread.lmx#L47) — Подать сигнал условной переменной.
- [`os\thread\cnd_timedwait`](../../docs/core_catalog/catalog/systems_tinycthread.lmx#L48) — Дождаться сигнала условной переменной.
- [`os\thread\cnd_wait`](../../docs/core_catalog/catalog/systems_tinycthread.lmx#L49) — Дождаться сигнала условной переменной.
- [`os\thread\cute_thread_create`](../../docs/core_catalog/catalog/bundles_extra_cute_sync.lmx#L82)
- [`os\thread\cute_thread_detach`](../../docs/core_catalog/catalog/bundles_extra_cute_sync.lmx#L83) — Отсоединить поток, для которого больше не будет вызываться `cute_thread_wait`.
- [`os\thread\cute_thread_get_id`](../../docs/core_catalog/catalog/bundles_extra_cute_sync.lmx#L85)
- [`os\thread\cute_thread_id`](../../docs/core_catalog/catalog/bundles_extra_cute_sync.lmx#L86)
- [`os\thread\cute_thread_wait`](../../docs/core_catalog/catalog/bundles_extra_cute_sync.lmx#L87) — Дождаться завершения потока, если он ещё работает, и вернуть код его завершения.
- [`os\thread\cute_threadpool_add_task`](../../docs/core_catalog/catalog/bundles_extra_cute_sync.lmx#L88)
- [`os\thread\cute_threadpool_create`](../../docs/core_catalog/catalog/bundles_extra_cute_sync.lmx#L89) — Создать пул из `thread_count` потоков для выполнения задач; `mem_ctx` задаёт пользовательское выделение памяти и может быть `NULL`.
- [`os\thread\cute_threadpool_destroy`](../../docs/core_catalog/catalog/bundles_extra_cute_sync.lmx#L90) — Освободить все ресурсы, созданные через `cute_threadpool_create`.
- [`os\thread\cute_threadpool_kick`](../../docs/core_catalog/catalog/bundles_extra_cute_sync.lmx#L91) — Разбудить внутренние потоки для выполнения задач и немедленно вернуться.
- [`os\thread\cute_threadpool_kick_and_wait`](../../docs/core_catalog/catalog/bundles_extra_cute_sync.lmx#L92) — Разбудить внутренние потоки для выполнения задач и вернуться после завершения всех задач.
- [`os\thread\gb_thread_current_id`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L668)
- [`os\thread\gb_thread_destroy`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L669)
- [`os\thread\gb_thread_init`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L670)
- [`os\thread\gb_thread_is_running`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L671)
- [`os\thread\gb_thread_join`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L672)
- [`os\thread\gb_thread_set_name`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L673)
- [`os\thread\gb_thread_start`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L674)
- [`os\thread\gb_thread_start_with_stack`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L675)
- [`os\thread\mtx_destroy`](../../docs/core_catalog/catalog/systems_tinycthread.lmx#L50) — Освободить все ресурсы указанного mutex.
- [`os\thread\mtx_init`](../../docs/core_catalog/catalog/systems_tinycthread.lmx#L51) — Создать объект mutex.
- [`os\thread\mtx_lock`](../../docs/core_catalog/catalog/systems_tinycthread.lmx#L52) — Захватить указанный mutex.
- [`os\thread\mtx_timedlock`](../../docs/core_catalog/catalog/systems_tinycthread.lmx#L53)
- [`os\thread\mtx_trylock`](../../docs/core_catalog/catalog/systems_tinycthread.lmx#L54) — Попытаться захватить указанный mutex.
- [`os\thread\mtx_unlock`](../../docs/core_catalog/catalog/systems_tinycthread.lmx#L55) — Освободить указанный mutex.
- [`os\thread\thrd_create`](../../docs/core_catalog/catalog/systems_tinycthread.lmx#L56) — Создать новый поток.
- [`os\thread\thrd_current`](../../docs/core_catalog/catalog/systems_tinycthread.lmx#L57) — Определить вызывающий поток.
- [`os\thread\thrd_detach`](../../docs/core_catalog/catalog/systems_tinycthread.lmx#L58)
- [`os\thread\thrd_equal`](../../docs/core_catalog/catalog/systems_tinycthread.lmx#L59) — Сравнить два идентификатора потоков.
- [`os\thread\thrd_exit`](../../docs/core_catalog/catalog/systems_tinycthread.lmx#L60) — Завершить выполнение вызывающего потока.
- [`os\thread\thrd_join`](../../docs/core_catalog/catalog/systems_tinycthread.lmx#L61) — Дождаться завершения потока.
- [`os\thread\thrd_sleep`](../../docs/core_catalog/catalog/systems_tinycthread.lmx#L62) — Приостановить вызывающий поток.
- [`os\thread\thrd_yield`](../../docs/core_catalog/catalog/systems_tinycthread.lmx#L64) — Уступить выполнение другому потоку.
- [`os\thread\tss_create`](../../docs/core_catalog/catalog/systems_tinycthread.lmx#L65) — Создать локальное хранилище потока.
- [`os\thread\tss_delete`](../../docs/core_catalog/catalog/systems_tinycthread.lmx#L66) — Удалить локальное хранилище потока.
- [`os\thread\tss_get`](../../docs/core_catalog/catalog/systems_tinycthread.lmx#L68) — Получить значение из локального хранилища потока.
- [`os\thread\tss_set`](../../docs/core_catalog/catalog/systems_tinycthread.lmx#L69) — Задать значение в локальном хранилище потока.

<a id="example-capi_dd46ba538bf8ad27"></a>
### Пример: `os\thread\thrd_equal`

Сравнение идентификаторов двух разных живых потоков или потоков, всё ещё допускающих join.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_systems_tinycthread\capi_dd46ba538bf8ad27(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `arg_thr0` | Нативный `thrd_t` живого потока, владеющего примером. |
| `arg_thr1` | `thrd_t` другого успешно созданного рабочего потока, для которого ещё не выполнены `join` или `detach`. |

Условия примера:

- Нативный рабочий поток может сразу вернуть фиксированное целое. Его идентификатор остаётся действительным до выполнения `join` в примере.
- Пример проверяет создание, сохраняет действительность идентификаторов и выполняет `join` рабочего потока после сравнения. Обработчики LMX внутри нативного callback завершаются без ожидания ответа Message.
- Пример владеет рабочим потоком и выполняет его `join`; `thrd_equal` только сравнивает идентификаторы.

В проверке примера ожидается: `0`.

[Пример и проверка результата](../../docs/core_catalog/bindings/systems_tinycthread.help.lmx)

<a id="purpose-mutex"></a>
## Mutex и критические секции

- [`os\thread\SDL_BroadcastCondition`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4721) — Разбудить все потоки, ожидающие условную переменную.
- [`os\thread\SDL_CreateCondition`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4786) — Создать условную переменную.
- [`os\thread\SDL_CreateMutex`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4802) — Создать mutex.
- [`os\thread\SDL_CreateRWLock`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4808) — Создать новую блокировку чтения и записи.
- [`os\thread\SDL_CreateSemaphore`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4811)
- [`os\thread\SDL_DestroyCondition`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4860) — Уничтожить условную переменную.
- [`os\thread\SDL_DestroyMutex`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4866) — Уничтожить mutex, созданный через `SDL_CreateMutex()`.
- [`os\thread\SDL_DestroyRWLock`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4870) — Уничтожить блокировку чтения и записи, созданную через `SDL_CreateRWLock()`.
- [`os\thread\SDL_DestroySemaphore`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4872)
- [`os\thread\SDL_GetSemaphoreValue`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5311) — Получить текущее значение семафора.
- [`os\thread\SDL_LockMutex`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5577)
- [`os\thread\SDL_LockRWLockForReading`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5579) — Захватить блокировку чтения и записи для операций чтения.
- [`os\thread\SDL_LockRWLockForWriting`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5580) — Захватить блокировку чтения и записи для операций записи.
- [`os\thread\SDL_LockSpinlock`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5581) — Захватить спин-блокировку, установив ненулевое значение.
- [`os\thread\SDL_SetInitialized`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5929) — Завершить переход состояния инициализации.
- [`os\thread\SDL_ShouldInit`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6021)
- [`os\thread\SDL_ShouldQuit`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6022)
- [`os\thread\SDL_SignalCondition`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6034) — Разбудить один поток, ожидающий условную переменную.
- [`os\thread\SDL_SignalSemaphore`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6035) — Атомарно увеличить значение семафора и разбудить ожидающие потоки.
- [`os\thread\SDL_TryLockMutex`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6085) — Попытаться захватить mutex без ожидания.
- [`os\thread\SDL_TryLockRWLockForReading`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6086) — Попытаться захватить блокировку чтения и записи для чтения без ожидания.
- [`os\thread\SDL_TryLockRWLockForWriting`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6087) — Попытаться захватить блокировку чтения и записи для записи без ожидания.
- [`os\thread\SDL_TryLockSpinlock`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6088) — Попытаться захватить спин-блокировку, установив ненулевое значение.
- [`os\thread\SDL_TryWaitSemaphore`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6089) — Проверить, положительно ли значение семафора, и уменьшить его, если да.
- [`os\thread\SDL_UnlockMutex`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6100)
- [`os\thread\SDL_UnlockRWLock`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6102) — Освободить блокировку чтения и записи.
- [`os\thread\SDL_UnlockSpinlock`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6103) — Освободить спин-блокировку, установив 0.
- [`os\thread\SDL_WaitCondition`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6144) — Дождаться сигнала условной переменной.
- [`os\thread\SDL_WaitConditionTimeout`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6145) — Дождаться сигнала условной переменной или истечения заданного времени.
- [`os\thread\SDL_WaitSemaphore`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6152) — Дождаться положительного значения семафора и уменьшить его.
- [`os\thread\SDL_WaitSemaphoreTimeout`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6153) — Дождаться положительного значения семафора и уменьшить его.
- [`os\thread\apr_global_mutex_child_init`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L420) — Повторно открыть mutex в дочернем процессе.
- [`os\thread\apr_global_mutex_create`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L422) — Создать и инициализировать mutex для синхронизации процессов и потоков.
- [`os\thread\apr_global_mutex_destroy`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L424) — Уничтожить mutex и освободить связанную память.
- [`os\thread\apr_global_mutex_lock`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L426) — Захватить указанный mutex.
- [`os\thread\apr_global_mutex_lockfile`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L428)
- [`os\thread\apr_global_mutex_mech`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L430) — Получить механизм mutex, используемый в его `apr_proc_mutex_t`.
- [`os\thread\apr_global_mutex_name`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L432) — Получить имя механизма mutex, используемого в его `apr_proc_mutex_t`.
- [`os\thread\apr_global_mutex_timedlock`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L433) — Попытаться захватить указанный mutex до истечения тайм-аута.
- [`os\thread\apr_global_mutex_trylock`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L435) — Попытаться захватить указанный mutex.
- [`os\thread\apr_global_mutex_unlock`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L437) — Освободить указанный mutex.
- [`os\thread\apr_proc_mutex_child_init`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L618) — Повторно открыть mutex в дочернем процессе.
- [`os\thread\apr_proc_mutex_cleanup`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L619) — Уничтожить mutex и освободить связанную память.
- [`os\thread\apr_proc_mutex_create`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L620) — Создать и инициализировать mutex для синхронизации процессов.
- [`os\thread\apr_proc_mutex_defname`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L621) — Получить имя mutex по умолчанию: `APR_LOCK_DEFAULT`.
- [`os\thread\apr_proc_mutex_destroy`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L622) — Уничтожить mutex и освободить связанную память.
- [`os\thread\apr_proc_mutex_lock`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L623) — Захватить указанный mutex.
- [`os\thread\apr_proc_mutex_lockfile`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L624)
- [`os\thread\apr_proc_mutex_mech`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L625) — Получить механизм mutex, используемый в его `apr_proc_mutex_t`.
- [`os\thread\apr_proc_mutex_name`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L626) — Получить имя механизма mutex, используемого в его `apr_proc_mutex_t`.
- [`os\thread\apr_proc_mutex_timedlock`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L627) — Попытаться захватить указанный mutex до истечения тайм-аута.
- [`os\thread\apr_proc_mutex_trylock`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L628) — Попытаться захватить указанный mutex.
- [`os\thread\apr_proc_mutex_unlock`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L629) — Освободить указанный mutex.
- [`os\thread\cute_mutex_create`](../../docs/core_catalog/catalog/bundles_extra_cute_sync.lmx#L68) — Создать незахваченный mutex.
- [`os\thread\cute_mutex_destroy`](../../docs/core_catalog/catalog/bundles_extra_cute_sync.lmx#L69)
- [`os\thread\gb_mutex_destroy`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L538)
- [`os\thread\gb_mutex_init`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L539)
- [`os\thread\gb_mutex_lock`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L540)
- [`os\thread\gb_mutex_try_lock`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L541)
- [`os\thread\gb_mutex_unlock`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L542)

<a id="purpose-conditions"></a>
## Условия, события и semaphore

- [`os\thread\cute_semaphore_create`](../../docs/core_catalog/catalog/bundles_extra_cute_sync.lmx#L76) — Создать семафор с начальным значением `initial_count`.
- [`os\thread\cute_semaphore_destroy`](../../docs/core_catalog/catalog/bundles_extra_cute_sync.lmx#L77)
- [`os\thread\cute_semaphore_post`](../../docs/core_catalog/catalog/bundles_extra_cute_sync.lmx#L78) — Атомарно увеличить значение семафора и разбудить спящий поток.
- [`os\thread\cute_semaphore_try`](../../docs/core_catalog/catalog/bundles_extra_cute_sync.lmx#L79) — Выполнить неблокирующий вариант `cute_semaphore_wait`.
- [`os\thread\cute_semaphore_value`](../../docs/core_catalog/catalog/bundles_extra_cute_sync.lmx#L80)
- [`os\thread\cute_semaphore_wait`](../../docs/core_catalog/catalog/bundles_extra_cute_sync.lmx#L81) — Приостановить вызывающий поток, если значение семафора не положительно.
- [`os\thread\gb_semaphore_destroy`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L604)
- [`os\thread\gb_semaphore_init`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L605)
- [`os\thread\gb_semaphore_post`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L606)
- [`os\thread\gb_semaphore_release`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L607)
- [`os\thread\gb_semaphore_wait`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L608)

<a id="purpose-atomics"></a>
## Атомарные операции

- [`os\thread\SDL_AddAtomicInt`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4635) — Прибавить значение к атомарной переменной.
- [`os\thread\SDL_AddAtomicU32`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4636) — Прибавить значение к атомарной переменной.
- [`os\thread\SDL_CPUPauseInstruction`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4732)
- [`os\thread\SDL_CompareAndSwapAtomicInt`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4757) — Заменить атомарную переменную новым значением, если текущее равно указанному старому.
- [`os\thread\SDL_CompareAndSwapAtomicPointer`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4758) — Заменить значение указателя новым, если текущее равно указанному старому.
- [`os\thread\SDL_CompareAndSwapAtomicU32`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4759) — Заменить атомарную переменную новым значением, если текущее равно указанному старому.
- [`os\thread\SDL_CompilerBarrier`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4763)
- [`os\thread\SDL_GetAtomicInt`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5032) — Получить значение атомарной переменной.
- [`os\thread\SDL_GetAtomicPointer`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5033) — Атомарно прочитать значение указателя.
- [`os\thread\SDL_GetAtomicU32`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5034) — Получить значение атомарной переменной.
- [`os\thread\SDL_MemoryBarrierAcquireFunction`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5615) — Установить барьер памяти `acquire` вызовом функции.
- [`os\thread\SDL_MemoryBarrierReleaseFunction`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5617) — Установить барьер памяти `release` вызовом функции.
- [`os\thread\SDL_SetAtomicInt`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5884) — Задать значение атомарной переменной.
- [`os\thread\SDL_SetAtomicPointer`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5885) — Атомарно задать значение указателя.
- [`os\thread\SDL_SetAtomicU32`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5886) — Задать значение атомарной переменной.
- [`os\thread\apr_atomic_add32`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L265) — Атомарно прибавить `val` к `apr_uint32_t`.
- [`os\thread\apr_atomic_add64`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L266) — Атомарно прибавить `val` к `apr_uint64_t`.
- [`os\thread\apr_atomic_cas32`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L267) — Сравнить значение `apr_uint32_t` с `cmp`.
- [`os\thread\apr_atomic_cas64`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L268) — Сравнить значение `apr_uint64_t` с `cmp`.
- [`os\thread\apr_atomic_casptr`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L269) — Сравнить значение указателя с `cmp`.
- [`os\thread\apr_atomic_dec32`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L270) — Атомарно уменьшить `apr_uint32_t` на 1.
- [`os\thread\apr_atomic_dec64`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L271) — Атомарно уменьшить `apr_uint64_t` на 1.
- [`os\thread\apr_atomic_inc32`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L272) — Атомарно увеличить `apr_uint32_t` на 1.
- [`os\thread\apr_atomic_inc64`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L273) — Атомарно увеличить `apr_uint64_t` на 1.
- [`os\thread\apr_atomic_init`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L274) — Инициализировать внутренние структуры атомарных операций на платформах, где это необходимо.
- [`os\thread\apr_atomic_read32`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L275) — Атомарно прочитать `apr_uint32_t` из памяти.
- [`os\thread\apr_atomic_read64`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L276) — Атомарно прочитать `apr_uint64_t` из памяти.
- [`os\thread\apr_atomic_set32`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L277) — Атомарно записать `apr_uint32_t` в память.
- [`os\thread\apr_atomic_set64`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L278) — Атомарно записать `apr_uint64_t` в память.
- [`os\thread\apr_atomic_sub32`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L279) — Атомарно вычесть `val` из `apr_uint32_t`.
- [`os\thread\apr_atomic_sub64`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L280) — Атомарно вычесть `val` из `apr_uint64_t`.
- [`os\thread\apr_atomic_xchg32`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L281) — Обменять значение `apr_uint32_t` с `val`.
- [`os\thread\apr_atomic_xchg64`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L282) — Обменять значение `apr_uint64_t` с `val`.
- [`os\thread\apr_atomic_xchgptr`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L283) — Обменять два значения указателей.
- [`os\thread\cute_atomic_add`](../../docs/core_catalog/catalog/bundles_extra_cute_sync.lmx#L51) — Атомарно прибавить `addend` к `atomic` и вернуть прежнее значение `atomic`.
- [`os\thread\cute_atomic_cas`](../../docs/core_catalog/catalog/bundles_extra_cute_sync.lmx#L52) — Атомарно заменить `atomic` на `value`, если `atomic` равно `expected`.
- [`os\thread\cute_atomic_get`](../../docs/core_catalog/catalog/bundles_extra_cute_sync.lmx#L53) — Атомарно прочитать значение `atomic`.
- [`os\thread\cute_atomic_ptr_cas`](../../docs/core_catalog/catalog/bundles_extra_cute_sync.lmx#L54) — Атомарно заменить `atomic` на `value`, если `atomic` равно `expected`.
- [`os\thread\cute_atomic_ptr_get`](../../docs/core_catalog/catalog/bundles_extra_cute_sync.lmx#L55) — Атомарно прочитать значение `atomic`.
- [`os\thread\cute_atomic_ptr_set`](../../docs/core_catalog/catalog/bundles_extra_cute_sync.lmx#L56) — Атомарно записать `value` в `atomic` и вернуть прежнее значение `atomic`.
- [`os\thread\cute_atomic_set`](../../docs/core_catalog/catalog/bundles_extra_cute_sync.lmx#L57) — Атомарно записать `value` в `atomic` и вернуть прежнее значение `atomic`.
- [`os\thread\gb_atomic32_compare_exchange`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L392)
- [`os\thread\gb_atomic32_exchanged`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L393)
- [`os\thread\gb_atomic32_fetch_add`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L394)
- [`os\thread\gb_atomic32_fetch_and`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L395)
- [`os\thread\gb_atomic32_fetch_or`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L396)
- [`os\thread\gb_atomic32_load`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L397)
- [`os\thread\gb_atomic32_spin_lock`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L398)
- [`os\thread\gb_atomic32_spin_unlock`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L399)
- [`os\thread\gb_atomic32_store`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L400)
- [`os\thread\gb_atomic32_try_acquire_lock`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L401)
- [`os\thread\gb_atomic64_compare_exchange`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L402)
- [`os\thread\gb_atomic64_exchanged`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L403)
- [`os\thread\gb_atomic64_fetch_add`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L404)
- [`os\thread\gb_atomic64_fetch_and`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L405)
- [`os\thread\gb_atomic64_fetch_or`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L406)
- [`os\thread\gb_atomic64_load`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L407)
- [`os\thread\gb_atomic64_spin_lock`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L408)
- [`os\thread\gb_atomic64_spin_unlock`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L409)
- [`os\thread\gb_atomic64_store`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L410)
- [`os\thread\gb_atomic64_try_acquire_lock`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L411)
- [`os\thread\gb_atomic_ptr_compare_exchange`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L412)
- [`os\thread\gb_atomic_ptr_exchanged`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L413)
- [`os\thread\gb_atomic_ptr_fetch_add`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L414)
- [`os\thread\gb_atomic_ptr_fetch_and`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L415)
- [`os\thread\gb_atomic_ptr_fetch_or`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L416)
- [`os\thread\gb_atomic_ptr_load`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L417)
- [`os\thread\gb_atomic_ptr_spin_lock`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L418)
- [`os\thread\gb_atomic_ptr_spin_unlock`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L419)
- [`os\thread\gb_atomic_ptr_store`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L420)
- [`os\thread\gb_atomic_ptr_try_acquire_lock`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L421)

<a id="example-capi_1485a27592554898"></a>
### Пример: `os\thread\cute_atomic_get`

Чтение изолированного атомарного целого, инициализированного значением 42.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_bundles_extra_cute_sync\capi_1485a27592554898(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `atomic` | Корректно выровненный `cute_atomic_int_t`, установленный в 42 через `cute_atomic_set`. Во время проверки другие потоки его не меняют. |

Условия примера:

- Используйте выбранную платформенную реализацию атомарных операций. Эта проверка значения не запускает потоки и не захватывает блокировки.

В проверке примера ожидается: `42`.

[Пример и проверка результата](../../docs/core_catalog/bindings/bundles_extra_cute_sync.help.lmx)

<a id="purpose-workers"></a>
## Рабочие очереди и пулы

- [`os\thread\SDL_WaitProcess`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6151) — Дождаться завершения процесса.
- [`os\thread\cute_cv_wait`](../../docs/core_catalog/catalog/bundles_extra_cute_sync.lmx#L62) — Перевести поток в ожидание условной переменной.
- [`os\thread\gb_sync_reach_and_wait`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L662)

<a id="purpose-utilities"></a>
## Инициализация и время ожидания

- [`os\thread\SDL_CreateProcess`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4805) — Создать новый процесс.
- [`os\thread\SDL_CreateProcessWithProperties`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4806) — Создать новый процесс с указанными свойствами.
- [`os\thread\SDL_DestroyProcess`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4868) — Уничтожить ранее созданный объект процесса.
- [`os\thread\SDL_GetProcessInput`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5264) — Получить `SDL_IOStream` стандартного ввода процесса.
- [`os\thread\SDL_GetProcessOutput`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5265) — Получить `SDL_IOStream` стандартного вывода процесса.
- [`os\thread\SDL_GetProcessProperties`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5266) — Получить свойства процесса.
- [`os\thread\SDL_KillProcess`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5557)
- [`os\thread\SDL_ReadProcess`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5718) — Прочитать весь вывод процесса.
- [`os\thread\apr_signal`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L686) — Задать функцию обработки указанного сигнала.
- [`os\thread\apr_signal_block`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L688) — Заблокировать доставку указанного сигнала.
- [`os\thread\apr_signal_description_get`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L689) — Получить описание сигнала по его номеру.
- [`os\thread\apr_signal_init`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L690)
- [`os\thread\apr_signal_unblock`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L692) — Разрешить доставку указанного сигнала.
- [`os\thread\cute_cacheline_size`](../../docs/core_catalog/catalog/bundles_extra_cute_sync.lmx#L58)
- [`os\thread\cute_core_count`](../../docs/core_catalog/catalog/bundles_extra_cute_sync.lmx#L59)
- [`os\thread\cute_cv_create`](../../docs/core_catalog/catalog/bundles_extra_cute_sync.lmx#L60) — Создать условную переменную для приостановки и пробуждения потоков.
- [`os\thread\cute_cv_destroy`](../../docs/core_catalog/catalog/bundles_extra_cute_sync.lmx#L61)
- [`os\thread\cute_cv_wake_all`](../../docs/core_catalog/catalog/bundles_extra_cute_sync.lmx#L63) — Разбудить все спящие потоки, ожидающие условную переменную.
- [`os\thread\cute_cv_wake_one`](../../docs/core_catalog/catalog/bundles_extra_cute_sync.lmx#L64) — Разбудить один поток, ожидающий условную переменную.
- [`os\thread\cute_lock`](../../docs/core_catalog/catalog/bundles_extra_cute_sync.lmx#L66)
- [`os\thread\cute_ram_size`](../../docs/core_catalog/catalog/bundles_extra_cute_sync.lmx#L71)
- [`os\thread\cute_read_lock`](../../docs/core_catalog/catalog/bundles_extra_cute_sync.lmx#L72)
- [`os\thread\cute_read_unlock`](../../docs/core_catalog/catalog/bundles_extra_cute_sync.lmx#L73) — Освободить блокировку, полученную одним вызовом `cute_read_lock`.
- [`os\thread\cute_rw_lock_create`](../../docs/core_catalog/catalog/bundles_extra_cute_sync.lmx#L74) — Создать незахваченную блокировку чтения и записи.
- [`os\thread\cute_rw_lock_destroy`](../../docs/core_catalog/catalog/bundles_extra_cute_sync.lmx#L75) — Уничтожить внутренние семафоры и mutex.
- [`os\thread\cute_trylock`](../../docs/core_catalog/catalog/bundles_extra_cute_sync.lmx#L94) — Попытаться захватить mutex без ожидания.
- [`os\thread\cute_unlock`](../../docs/core_catalog/catalog/bundles_extra_cute_sync.lmx#L95)
- [`os\thread\cute_write_lock`](../../docs/core_catalog/catalog/bundles_extra_cute_sync.lmx#L97)
- [`os\thread\cute_write_unlock`](../../docs/core_catalog/catalog/bundles_extra_cute_sync.lmx#L98) — Освободить блокировку, полученную одним вызовом `cute_write_lock`.
- [`os\thread\gb_sync_destroy`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L659)
- [`os\thread\gb_sync_init`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L660)
- [`os\thread\gb_sync_reach`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L661)
- [`os\thread\gb_sync_release`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L663)
- [`os\thread\gb_sync_set_target`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L664)

<a id="base-synchronized"></a>
## Структурная синхронизация L2

| Форма | Действие |
| --- | --- |
| `synchronized: lock code` | Выполнить структурную область взаимного исключения; освободить monitor при выходе. |

[Synchronized](../../docs/spec/L2_spec_ru.md#lowlevel-sync)

[Все группы операторов](../operators.ru.md)
