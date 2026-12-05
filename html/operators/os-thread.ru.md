# Потоки и синхронизация

Потоки и синхронизация — библиотеки Apache APR, Apache APR-util, cute_sync, gb, SDL 3 и TinyCThread.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `os\thread`.

Поток выполняет работу параллельно; mutex защищает общие данные, условная переменная помогает ждать изменения, semaphore учитывает доступные разрешения. Атомарные операции меняют отдельные значения с выбранными гарантиями; завершение потока согласуют с временем жизни его данных.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| cute_sync | [Справка](../../docs/core_catalog/bindings/bundles_extra_cute_sync.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/bundles_extra_cute_sync.lm3) | Нативные атомарные операции, мьютексы, семафоры и пулы потоков для низкоуровневой интеграции. |
| gb | [Справка](../../docs/core_catalog/bindings/bundles_extra_gb.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/bundles_extra_gb.lm3) | Память, строки, контейнеры, файлы и системные службы. |
| Apache APR | [Справка](../../docs/core_catalog/bindings/platform_extra_apr.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/platform_extra_apr.lm3) | Apache Portable Runtime предоставляет пулы, коллекции и абстракции операционной системы. |
| Apache APR-util | [Справка](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3) | Дополнительные службы APR: кодирование, контейнеры, XML и доступ к данным. |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |
| TinyCThread | [Справка](../../docs/core_catalog/bindings/systems_tinycthread.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/systems_tinycthread.lm3) | Системные потоки, мьютексы, переменные условия и локальные данные потоков. |

## Содержание

- [Потоки](#purpose-threads)
- [Mutex и критические секции](#purpose-mutex)
- [Условия, события и semaphore](#purpose-conditions)
- [Атомарные операции](#purpose-atomics)
- [Рабочие очереди и пулы](#purpose-workers)
- [Процессы и время ожидания](#purpose-utilities)

<a id="purpose-threads"></a>
## Потоки

Создайте поток с его входными данными и согласуйте завершение через join или detach.

### Локальные данные потока

Значение привязано к текущему потоку и ключу локального хранилища.

| Аргументы | Назначение и применение |
| --- | --- |
| `id`, `key`, `threadkey` | Идентификатор ячейки локального хранилища потока; get/set обращается к значению именно текущего потока. |
| `value`, `val`, `data`, `priv`, `new_mem` | Операция записи сохраняет переданный пользовательский указатель; операция чтения возвращает его либо записывает через выходной указатель. |
| `destructor`, `dtor`, `cleanup`, `dest`, `cont` | `destructor`/`cleanup` освобождает данные ячейки; APR `cont` выбирает pool, владеющий ключом. |

- [`os\thread\SDL_CleanupTLS`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L41629) — Очистить все локальные данные TLS этого потока.
- [`os\thread\SDL_GetTLS`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L49992) — Получить значение текущего потока по идентификатору локального хранилища.
- [`os\thread\SDL_SetTLS`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L55191) — Задать значение текущего потока по идентификатору локального хранилища.
- [`os\thread\apr_threadkey_data_get`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L12161)
- [`os\thread\apr_threadkey_data_set`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L12175)
- [`os\thread\apr_threadkey_private_create`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L12190)
- [`os\thread\apr_threadkey_private_delete`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L12204)
- [`os\thread\apr_threadkey_private_get`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L12216)
- [`os\thread\apr_threadkey_private_set`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L12229)
- [`os\thread\tss_create`](../../docs/core_catalog/bindings/systems_tinycthread.lm3#L447) — Создать локальное хранилище потока.
- [`os\thread\tss_delete`](../../docs/core_catalog/bindings/systems_tinycthread.lm3#L460) — Удалить локальное хранилище потока.
- [`os\thread\tss_get`](../../docs/core_catalog/bindings/systems_tinycthread.lm3#L472) — Получить значение из локального хранилища потока.
- [`os\thread\tss_set`](../../docs/core_catalog/bindings/systems_tinycthread.lm3#L484) — Задать значение в локальном хранилище потока.

### Создание и состояние потоков

Поток запускает переданную работу; join ожидает завершения, а detach задаёт самостоятельное освобождение.

| Аргументы | Назначение и применение |
| --- | --- |
| `fn`, `func`, `proc`, `data`, `arg`, `udata` | Функция потока и передаваемые ей данные. В APR `thread_data_set/get` эти данные сохраняются/читаются отдельно по `key`. |
| `thread`, `thd`, `t`, `thr`, `new_thread` | Дескриптор или состояние потока. APR create записывает `new_thread`, `thrd_create` — `thr`; последующие методы получают созданный поток. |
| `name`, `props`, `priority`, `stack_size` | Имя, набор свойств SDL, приоритет текущего потока и размер стека gb в байтах. |
| `attr`, `new_attr`, `on`, `cont` | APR-атрибуты и выход их создания; `on` включает detached-режим. `cont` — pool для ресурсов потока/атрибутов. |
| `status`, `retval`, `res` | Exit получает код завершения; wait/join записывает завершившийся код через выходной указатель. |
| `key`, `cleanup` | Имя сохранённых данных APR и callback их освобождения. `thread_data_get` записывает найденный адрес через `data`. |
| `pfnBeginThread`, `pfnEndThread` | Функции запуска/завершения потока из выбранной runtime Windows для SDL вариантов Runtime. |
| `thr0`, `thr1` | Два входных дескриптора для проверки, обозначают ли они один поток. |

- [`os\thread\SDL_CreateThread`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L45025) — Создать новый поток со стеком размера по умолчанию.
- [`os\thread\SDL_CreateThreadRuntime`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L45039) — Предоставить точку входа для `SDL_CreateThread`.
- [`os\thread\SDL_CreateThreadWithProperties`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L45055) — Создать новый поток с указанными свойствами.
- [`os\thread\SDL_CreateThreadWithPropertiesRuntime`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L45067) — Предоставить точку входа для `SDL_CreateThreadWithProperties`.
- [`os\thread\SDL_DetachThread`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L45463) — Разрешить потоку самостоятельно освободить ресурсы при завершении.
- [`os\thread\SDL_GetCurrentThreadID`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L46934) — Получить идентификатор текущего потока.
- [`os\thread\SDL_GetThreadID`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L50138) — Получить идентификатор указанного потока.
- [`os\thread\SDL_GetThreadName`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L50150) — Получить имя потока, заданное в `SDL_CreateThread()`.
- [`os\thread\SDL_GetThreadState`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L50162) — Получить текущее состояние потока.
- [`os\thread\SDL_SetCurrentThreadPriority`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L54213) — Задать приоритет текущего потока.
- [`os\thread\SDL_WaitThread`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L56890) — Дождаться завершения потока.
- [`os\thread\apr_thread_create`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L11817) — Создать новый поток выполнения.
- [`os\thread\apr_thread_data_get`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L11833)
- [`os\thread\apr_thread_data_set`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L11847) — Задать пользовательские данные текущего потока.
- [`os\thread\apr_thread_detach`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L11862)
- [`os\thread\apr_thread_exit`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L11874) — Остановить текущий поток.
- [`os\thread\apr_thread_join`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L11887) — Заблокировать выполнение до завершения указанного потока.
- [`os\thread\apr_thread_yield`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L12086) — Заставить текущий поток уступить процессор.
- [`os\thread\apr_threadattr_create`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L12097) — Создать и инициализировать переменную `threadattr`.
- [`os\thread\apr_threadattr_detach_get`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L12110) — Получить состояние отсоединения из `threadattr`.
- [`os\thread\apr_threadattr_detach_set`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L12122) — Указать, создавать ли новые потоки отсоединёнными.
- [`os\thread\cute_thread_create`](../../docs/core_catalog/bindings/bundles_extra_cute_sync.lm3#L725)
- [`os\thread\cute_thread_detach`](../../docs/core_catalog/bindings/bundles_extra_cute_sync.lm3#L739) — Отсоединить поток, для которого больше не будет вызываться `cute_thread_wait`.
- [`os\thread\cute_thread_get_id`](../../docs/core_catalog/bindings/bundles_extra_cute_sync.lm3#L751)
- [`os\thread\cute_thread_id`](../../docs/core_catalog/bindings/bundles_extra_cute_sync.lm3#L763)
- [`os\thread\cute_thread_wait`](../../docs/core_catalog/bindings/bundles_extra_cute_sync.lm3#L774) — Дождаться завершения потока, если он ещё работает, и вернуть код его завершения.
- [`os\thread\gb_thread_current_id`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L6065)
- [`os\thread\gb_thread_destroy`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L6076)
- [`os\thread\gb_thread_init`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L6088)
- [`os\thread\gb_thread_is_running`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L6100)
- [`os\thread\gb_thread_join`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L6112)
- [`os\thread\gb_thread_set_name`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L6124)
- [`os\thread\gb_thread_start`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L6137)
- [`os\thread\gb_thread_start_with_stack`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L6151)
- [`os\thread\thrd_create`](../../docs/core_catalog/bindings/systems_tinycthread.lm3#L371) — Создать новый поток.
- [`os\thread\thrd_current`](../../docs/core_catalog/bindings/systems_tinycthread.lm3#L385) — Определить вызывающий поток.
- [`os\thread\thrd_detach`](../../docs/core_catalog/bindings/systems_tinycthread.lm3#L396)
- [`os\thread\thrd_equal`](../../docs/core_catalog/bindings/systems_tinycthread.lm3#L408) — Сравнить два идентификатора потоков.
- [`os\thread\thrd_exit`](../../docs/core_catalog/bindings/systems_tinycthread.lm3#L208) — Завершить выполнение вызывающего потока.
- [`os\thread\thrd_join`](../../docs/core_catalog/bindings/systems_tinycthread.lm3#L421) — Дождаться завершения потока.

<a id="example-capi_dd46ba538bf8ad27"></a>
#### Пример: `os\thread\thrd_equal`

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

[Пример на LMX](../../docs/core_catalog/bindings/systems_tinycthread.help.lmx#L49) · [Тест на LMX](../../docs/core_catalog/bindings/systems_tinycthread.help.lmx#L66)


### Сигналы и их обработчики

Сигнал можно направить обработчику или изменить его блокировку в текущем контексте.

`signal_handler` — callback, которому APR передаёт номер полученного сигнала для обработки в выделенном потоке.

- [`os\thread\apr_setup_signal_thread`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L10203) — Настроить процесс на обработку всех сигналов одним потоком.
- [`os\thread\apr_signal_thread`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L10396)

### Однократная подготовка

Эти операции согласуют выполнение общей подготовки между участниками.

`control` — состояние однократной инициализации, разделяемый вызывающими потоками; `func` выполняется один раз. `apr_thread_once_init` создаёт `control` в pool `p`.

- [`os\thread\apr_thread_once`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L11975) — Выполнить указанную функцию один раз независимо от числа вызывающих потоков.
- [`os\thread\apr_thread_once_init`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L11988) — Инициализировать управляющую переменную для `apr_thread_once`.

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

`attr` — атрибуты потока; `guardsize` задаёт защитную область, `stacksize` — размер стека. Оба размера задаются в байтах.

- [`os\thread\apr_threadattr_guardsize_set`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L12135) — Задать размер защитной области стека новых потоков.
- [`os\thread\apr_threadattr_stacksize_set`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L12148) — Задать размер стека новых потоков.

### Таймеры и время

Таймер планирует обработку после заданного интервала; запросы времени помогают определить следующий шаг.

`time_point` задаёт длительность ожидания как `timespec`: секунды и наносекунды; `remaining` принимает неиспользованный остаток при прерывании. `thrd_yield` вызывается без аргументов.

- [`os\thread\thrd_sleep`](../../docs/core_catalog/bindings/systems_tinycthread.lm3#L434) — Приостановить вызывающий поток.
- [`os\thread\thrd_yield`](../../docs/core_catalog/bindings/systems_tinycthread.lm3#L215) — Уступить выполнение другому потоку.

<a id="purpose-mutex"></a>
## Mutex и критические секции

Блокировка удерживается на время обращения к общим данным и освобождается на всех выходах из защищённой области.

### Блокировки

Блокировка ограничивает одновременный доступ к общим данным; освободите её после защищённого участка.

#### Подготовка и сброс состояния

| Аргументы | Назначение и применение |
| --- | --- |
| `mutex`, `m`, `mtx`, `rwlock` | Выходной дескриптор или выделенное место для объекта `mutex`/`rwlock` — по сигнатуре выбранного create/init. |
| `flags`, `type`, `mech`, `fname`, `pool` | Флаги выбирают тип `mutex`; APR `mech`/`fname` задают межпроцессный механизм и необязательный файл блокировки, `pool` владеет объектом. |

- [`os\thread\SDL_CreateMutex`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L44780) — Создать mutex.
- [`os\thread\SDL_CreateRWLock`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L44856) — Создать новую блокировку чтения и записи.
- [`os\thread\apr_global_mutex_child_init`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L7308) — Повторно открыть mutex в дочернем процессе.
- [`os\thread\apr_global_mutex_create`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L7322) — Создать и инициализировать mutex для синхронизации процессов и потоков.
- [`os\thread\cute_mutex_create`](../../docs/core_catalog/bindings/bundles_extra_cute_sync.lm3#L572) — Создать незахваченный mutex.
- [`os\thread\gb_mutex_init`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L4493)
- [`os\thread\apr_thread_mutex_create`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L11900) — Создать и инициализировать mutex для синхронизации потоков.
- [`os\thread\apr_thread_rwlock_create`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L12001) — Создать и инициализировать блокировку чтения и записи для синхронизации потоков.
- [`os\thread\mtx_init`](../../docs/core_catalog/bindings/systems_tinycthread.lm3#L309) — Создать объект mutex.
- [`os\thread\cute_rw_lock_create`](../../docs/core_catalog/bindings/bundles_extra_cute_sync.lm3#L630) — Создать незахваченную блокировку чтения и записи.

#### Завершение и освобождение

`mutex`, `rwlock`, `m`, `mtx` или `rw` выбирает созданный объект синхронизации для destroy. Используйте destroy из того же API, что и create/init.

- [`os\thread\SDL_DestroyMutex`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L45319) — Уничтожить mutex, созданный через `SDL_CreateMutex()`.
- [`os\thread\SDL_DestroyRWLock`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L45367) — Уничтожить блокировку чтения и записи, созданную через `SDL_CreateRWLock()`.
- [`os\thread\apr_global_mutex_destroy`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L7337) — Уничтожить mutex и освободить связанную память.
- [`os\thread\cute_mutex_destroy`](../../docs/core_catalog/bindings/bundles_extra_cute_sync.lm3#L583)
- [`os\thread\gb_mutex_destroy`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L4481)
- [`os\thread\apr_thread_mutex_destroy`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L11914) — Уничтожить mutex и освободить связанную память.
- [`os\thread\apr_thread_rwlock_destroy`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L12014) — Уничтожить блокировку чтения и записи и освободить связанную память.
- [`os\thread\mtx_destroy`](../../docs/core_catalog/bindings/systems_tinycthread.lm3#L297) — Освободить все ресурсы указанного mutex.
- [`os\thread\cute_rw_lock_destroy`](../../docs/core_catalog/bindings/bundles_extra_cute_sync.lm3#L641) — Уничтожить внутренние семафоры и mutex.

#### Операции над рабочим состоянием

| Аргументы | Назначение и применение |
| --- | --- |
| `mutex`, `rwlock`, `lock`, `m`, `mtx`, `rw` | Объект `mutex`/`rwlock`/spinlock задаёт синхронизируемое место; `lock`/trylock/unlock выбирает действие, read/write — вид `rwlock`. |
| `timeout`, `ts` | APR timedlock принимает относительный `timeout` в микросекундах; `mtx_timedlock` — абсолютный UTC срок в timespec. |
| `a`, `time_out` | GB atomic spin `lock` использует atomic `a`; `time_out` ограничивает число попыток, отрицательное значение оставляет ожидание без такого предела. |

- [`os\thread\SDL_LockMutex`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L51643)
- [`os\thread\SDL_LockRWLockForReading`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L51667) — Захватить блокировку чтения и записи для операций чтения.
- [`os\thread\SDL_LockRWLockForWriting`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L51679) — Захватить блокировку чтения и записи для операций записи.
- [`os\thread\SDL_LockSpinlock`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L51691) — Захватить спин-блокировку, установив ненулевое значение.
- [`os\thread\SDL_TryLockMutex`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L56310) — Попытаться захватить mutex без ожидания.
- [`os\thread\SDL_TryLockRWLockForReading`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L56322) — Попытаться захватить блокировку чтения и записи для чтения без ожидания.
- [`os\thread\SDL_TryLockRWLockForWriting`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L56334) — Попытаться захватить блокировку чтения и записи для записи без ожидания.
- [`os\thread\SDL_TryLockSpinlock`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L56346) — Попытаться захватить спин-блокировку, установив ненулевое значение.
- [`os\thread\SDL_UnlockMutex`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L56432)
- [`os\thread\SDL_UnlockRWLock`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L56456) — Освободить блокировку чтения и записи.
- [`os\thread\SDL_UnlockSpinlock`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L56468) — Освободить спин-блокировку, установив 0.
- [`os\thread\apr_global_mutex_lock`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L7349) — Захватить указанный mutex.
- [`os\thread\apr_global_mutex_lockfile`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L7361)
- [`os\thread\apr_global_mutex_mech`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L7373) — Получить механизм mutex, используемый в его `apr_proc_mutex_t`.
- [`os\thread\apr_global_mutex_timedlock`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L7397) — Попытаться захватить указанный mutex до истечения тайм-аута.
- [`os\thread\apr_global_mutex_trylock`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L7410) — Попытаться захватить указанный mutex.
- [`os\thread\apr_global_mutex_unlock`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L7422) — Освободить указанный mutex.
- [`os\thread\gb_mutex_lock`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L4505)
- [`os\thread\gb_mutex_try_lock`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L4517)
- [`os\thread\gb_mutex_unlock`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L4529)
- [`os\thread\apr_thread_mutex_lock`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L11926) — Захватить указанный mutex.
- [`os\thread\apr_thread_mutex_timedlock`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L11938) — Попытаться захватить указанный mutex до истечения тайм-аута.
- [`os\thread\apr_thread_mutex_trylock`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L11951) — Попытаться захватить указанный mutex.
- [`os\thread\apr_thread_mutex_unlock`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L11963) — Освободить указанный mutex.
- [`os\thread\apr_thread_rwlock_rdlock`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L12026) — Захватить блокировку чтения с совместным доступом.
- [`os\thread\apr_thread_rwlock_tryrdlock`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L12038) — Попытаться захватить блокировку чтения с совместным доступом.
- [`os\thread\apr_thread_rwlock_trywrlock`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L12050) — Попытаться захватить блокировку записи с исключительным доступом.
- [`os\thread\apr_thread_rwlock_unlock`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L12062) — Освободить блокировку чтения или записи, удерживаемую вызывающим потоком.
- [`os\thread\apr_thread_rwlock_wrlock`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L12074) — Захватить блокировку записи с исключительным доступом.
- [`os\thread\mtx_lock`](../../docs/core_catalog/bindings/systems_tinycthread.lm3#L322) — Захватить указанный mutex.
- [`os\thread\mtx_timedlock`](../../docs/core_catalog/bindings/systems_tinycthread.lm3#L334)
- [`os\thread\mtx_trylock`](../../docs/core_catalog/bindings/systems_tinycthread.lm3#L347) — Попытаться захватить указанный mutex.
- [`os\thread\mtx_unlock`](../../docs/core_catalog/bindings/systems_tinycthread.lm3#L359) — Освободить указанный mutex.
- [`os\thread\gb_atomic32_spin_lock`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L3058)
- [`os\thread\gb_atomic32_spin_unlock`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L3071)
- [`os\thread\gb_atomic64_spin_lock`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L3186)
- [`os\thread\gb_atomic64_spin_unlock`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L3199)
- [`os\thread\gb_atomic_ptr_spin_lock`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L3314)
- [`os\thread\gb_atomic_ptr_spin_unlock`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L3327)
- [`os\thread\cute_lock`](../../docs/core_catalog/bindings/bundles_extra_cute_sync.lm3#L560)
- [`os\thread\cute_read_lock`](../../docs/core_catalog/bindings/bundles_extra_cute_sync.lm3#L606)
- [`os\thread\cute_read_unlock`](../../docs/core_catalog/bindings/bundles_extra_cute_sync.lm3#L618) — Освободить блокировку, полученную одним вызовом `cute_read_lock`.
- [`os\thread\cute_trylock`](../../docs/core_catalog/bindings/bundles_extra_cute_sync.lm3#L849) — Попытаться захватить mutex без ожидания.
- [`os\thread\cute_unlock`](../../docs/core_catalog/bindings/bundles_extra_cute_sync.lm3#L861)
- [`os\thread\cute_write_lock`](../../docs/core_catalog/bindings/bundles_extra_cute_sync.lm3#L873)
- [`os\thread\cute_write_unlock`](../../docs/core_catalog/bindings/bundles_extra_cute_sync.lm3#L885) — Освободить блокировку, полученную одним вызовом `cute_write_lock`.

#### Чтение состояния и параметров

`mutex` — APR global `mutex`; результат сообщает имя используемого механизма.

- [`os\thread\apr_global_mutex_name`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L7385) — Получить имя механизма mutex, используемого в его `apr_proc_mutex_t`.

### Однократная подготовка

Эти операции согласуют выполнение общей подготовки между участниками.

`state` — SDL_InitState, разделяемый между потоками. ShouldInit/ShouldQuit выбирает поток для перехода; SetInitialized записывает итог в соответствии с `initialized`.

- [`os\thread\SDL_SetInitialized`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L54587) — Завершить переход состояния инициализации.
- [`os\thread\SDL_ShouldInit`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L55790)
- [`os\thread\SDL_ShouldQuit`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L55802)

<a id="purpose-conditions"></a>
## Условия, события и semaphore

Условная переменная ждёт изменения состояния, событие сообщает о готовности, а semaphore учитывает разрешения.

### Semaphore и разрешения

Ожидание получает разрешение, а post возвращает разрешение ожидающему участнику.

| Аргументы | Назначение и применение |
| --- | --- |
| `semaphore`, `sem`, `s` | Объект `semaphore` хранит число доступных разрешений; wait забирает одно, post/signal добавляет. |
| `initial_count`, `initial_value`, `count` | Начальное число разрешений и количество, добавляемое multi-post. |
| `timeoutMS` | Предел ожидания SDL в миллисекундах; -1 означает ожидание без предела. |

- [`os\thread\cute_semaphore_create`](../../docs/core_catalog/bindings/bundles_extra_cute_sync.lm3#L653) — Создать семафор с начальным значением `initial_count`.
- [`os\thread\cute_semaphore_destroy`](../../docs/core_catalog/bindings/bundles_extra_cute_sync.lm3#L665)
- [`os\thread\cute_semaphore_post`](../../docs/core_catalog/bindings/bundles_extra_cute_sync.lm3#L677) — Атомарно увеличить значение семафора и разбудить спящий поток.
- [`os\thread\cute_semaphore_try`](../../docs/core_catalog/bindings/bundles_extra_cute_sync.lm3#L689) — Выполнить неблокирующий вариант `cute_semaphore_wait`.
- [`os\thread\cute_semaphore_value`](../../docs/core_catalog/bindings/bundles_extra_cute_sync.lm3#L701)
- [`os\thread\cute_semaphore_wait`](../../docs/core_catalog/bindings/bundles_extra_cute_sync.lm3#L713) — Приостановить вызывающий поток, если значение семафора не положительно.
- [`os\thread\gb_semaphore_destroy`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L5316)
- [`os\thread\gb_semaphore_init`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L5328)
- [`os\thread\gb_semaphore_post`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L5340)
- [`os\thread\gb_semaphore_release`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L5353)
- [`os\thread\gb_semaphore_wait`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L5365)
- [`os\thread\SDL_CreateSemaphore`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L44892)
- [`os\thread\SDL_DestroySemaphore`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L45391)
- [`os\thread\SDL_GetSemaphoreValue`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L49653) — Получить текущее значение семафора.
- [`os\thread\SDL_SignalSemaphore`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L55985) — Атомарно увеличить значение семафора и разбудить ожидающие потоки.
- [`os\thread\SDL_TryWaitSemaphore`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L56358) — Проверить, положительно ли значение семафора, и уменьшить его, если да.
- [`os\thread\SDL_WaitSemaphore`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L56865) — Дождаться положительного значения семафора и уменьшить его.
- [`os\thread\SDL_WaitSemaphoreTimeout`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L56877) — Дождаться положительного значения семафора и уменьшить его.

### Условные переменные

Ожидание связано с mutex и проверяемым условием; сигнал будит ожидающие потоки.

| Аргументы | Назначение и применение |
| --- | --- |
| `cond`, `cv`, `mutex`, `mtx` | Условная переменная связана с проверяемым состоянием под `mutex`. Wait вызывается с захваченным `mutex`, освобождает его на время ожидания и захватывает снова перед возвратом. |
| `timeout`, `timeoutMS`, `ts`, `pool` | APR `timeout` — относительные микросекунды; SDL `timeoutMS` — миллисекунды (-1 без предела); `cnd_timedwait` `ts` — абсолютный UTC срок. `pool` владеет условной переменной APR. |

- [`os\thread\apr_thread_cond_broadcast`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L11741) — Подать сигнал всем потокам, ожидающим указанную условную переменную.
- [`os\thread\apr_thread_cond_create`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L11753) — Создать и инициализировать условную переменную для уведомления и планирования потоков одного процесса.
- [`os\thread\apr_thread_cond_destroy`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L11766) — Уничтожить условную переменную и освободить связанную память.
- [`os\thread\apr_thread_cond_signal`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L11778) — Разбудить один поток, ожидающий указанную условную переменную, если такой поток есть.
- [`os\thread\apr_thread_cond_timedwait`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L11790) — Приостановить вызывающий поток до сигнала пробуждения или истечения тайм-аута.
- [`os\thread\apr_thread_cond_wait`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L11804) — Приостановить вызывающий поток до сигнала пробуждения.
- [`os\thread\cnd_broadcast`](../../docs/core_catalog/bindings/systems_tinycthread.lm3#L222) — Разбудить все потоки, ожидающие условную переменную.
- [`os\thread\cnd_destroy`](../../docs/core_catalog/bindings/systems_tinycthread.lm3#L234) — Освободить все ресурсы указанной условной переменной.
- [`os\thread\cnd_init`](../../docs/core_catalog/bindings/systems_tinycthread.lm3#L246) — Создать объект условной переменной.
- [`os\thread\cnd_signal`](../../docs/core_catalog/bindings/systems_tinycthread.lm3#L258) — Подать сигнал условной переменной.
- [`os\thread\cnd_timedwait`](../../docs/core_catalog/bindings/systems_tinycthread.lm3#L270) — Дождаться сигнала условной переменной.
- [`os\thread\cnd_wait`](../../docs/core_catalog/bindings/systems_tinycthread.lm3#L284) — Дождаться сигнала условной переменной.
- [`os\thread\SDL_BroadcastCondition`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L44023) — Разбудить все потоки, ожидающие условную переменную.
- [`os\thread\SDL_CreateCondition`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L44572) — Создать условную переменную.
- [`os\thread\SDL_DestroyCondition`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L45246) — Уничтожить условную переменную.
- [`os\thread\SDL_SignalCondition`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L55973) — Разбудить один поток, ожидающий условную переменную.
- [`os\thread\SDL_WaitCondition`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L56759) — Дождаться сигнала условной переменной.
- [`os\thread\SDL_WaitConditionTimeout`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L56772) — Дождаться сигнала условной переменной или истечения заданного времени.
- [`os\thread\cute_cv_wait`](../../docs/core_catalog/bindings/bundles_extra_cute_sync.lm3#L523) — Перевести поток в ожидание условной переменной.
- [`os\thread\cute_cv_create`](../../docs/core_catalog/bindings/bundles_extra_cute_sync.lm3#L500) — Создать условную переменную для приостановки и пробуждения потоков.
- [`os\thread\cute_cv_destroy`](../../docs/core_catalog/bindings/bundles_extra_cute_sync.lm3#L511)
- [`os\thread\cute_cv_wake_all`](../../docs/core_catalog/bindings/bundles_extra_cute_sync.lm3#L536) — Разбудить все спящие потоки, ожидающие условную переменную.
- [`os\thread\cute_cv_wake_one`](../../docs/core_catalog/bindings/bundles_extra_cute_sync.lm3#L548) — Разбудить один поток, ожидающий условную переменную.

<a id="purpose-atomics"></a>
## Атомарные операции

Чтение, запись и compare-and-swap задают неделимые действия над одной выбранной переменной.

### Атомарное чтение и изменение

Каждая операция определяет одно неделимое действие над выбранной переменной.

| Аргументы | Назначение и применение |
| --- | --- |
| `a`, `mem`, `p`, `atomic` | Адрес атомарного значения: целого соответствующей ширины либо указателя. |
| `v`, `val`, `value`, `addend`, `operand` | Новое значение для store/exchange либо операнд add/bitwise операции. |
| `oldval`, `newval`, `with`, `cmp`, `expected`, `desired` | Compare-exchange сравнивает старое значение с `expected`/`cmp`/`oldval` и при совпадении записывает `desired`/`with`/`newval`; форму результата определяет конкретная функция. |

- [`os\thread\SDL_AddAtomicInt`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L43388) — Прибавить значение к атомарной переменной.
- [`os\thread\SDL_AddAtomicU32`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L43401) — Прибавить значение к атомарной переменной.
- [`os\thread\SDL_CompareAndSwapAtomicInt`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L44285) — Заменить атомарную переменную новым значением, если текущее равно указанному старому.
- [`os\thread\SDL_CompareAndSwapAtomicPointer`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L44299) — Заменить значение указателя новым, если текущее равно указанному старому.
- [`os\thread\SDL_CompareAndSwapAtomicU32`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L44313) — Заменить атомарную переменную новым значением, если текущее равно указанному старому.
- [`os\thread\SDL_GetAtomicInt`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L46414) — Получить значение атомарной переменной.
- [`os\thread\SDL_GetAtomicPointer`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L46426) — Атомарно прочитать значение указателя.
- [`os\thread\SDL_GetAtomicU32`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L46438) — Получить значение атомарной переменной.
- [`os\thread\SDL_SetAtomicInt`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L54009) — Задать значение атомарной переменной.
- [`os\thread\SDL_SetAtomicPointer`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L54022) — Атомарно задать значение указателя.
- [`os\thread\SDL_SetAtomicU32`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L54035) — Задать значение атомарной переменной.
- [`os\thread\apr_atomic_add32`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L5300) — Атомарно прибавить `val` к `apr_uint32_t`.
- [`os\thread\apr_atomic_add64`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L5313) — Атомарно прибавить `val` к `apr_uint64_t`.
- [`os\thread\apr_atomic_cas32`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L5326) — Сравнить значение `apr_uint32_t` с `cmp`.
- [`os\thread\apr_atomic_cas64`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L5340) — Сравнить значение `apr_uint64_t` с `cmp`.
- [`os\thread\apr_atomic_casptr`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L5354) — Сравнить значение указателя с `cmp`.
- [`os\thread\apr_atomic_dec32`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L5368) — Атомарно уменьшить `apr_uint32_t` на 1.
- [`os\thread\apr_atomic_dec64`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L5380) — Атомарно уменьшить `apr_uint64_t` на 1.
- [`os\thread\apr_atomic_inc32`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L5392) — Атомарно увеличить `apr_uint32_t` на 1.
- [`os\thread\apr_atomic_inc64`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L5404) — Атомарно увеличить `apr_uint64_t` на 1.
- [`os\thread\apr_atomic_init`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L5416) — Инициализировать внутренние структуры атомарных операций на платформах, где это необходимо.
- [`os\thread\apr_atomic_read32`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L5428) — Атомарно прочитать `apr_uint32_t` из памяти.
- [`os\thread\apr_atomic_read64`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L5440) — Атомарно прочитать `apr_uint64_t` из памяти.
- [`os\thread\apr_atomic_set32`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L5452) — Атомарно записать `apr_uint32_t` в память.
- [`os\thread\apr_atomic_set64`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L5465) — Атомарно записать `apr_uint64_t` в память.
- [`os\thread\apr_atomic_sub32`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L5478) — Атомарно вычесть `val` из `apr_uint32_t`.
- [`os\thread\apr_atomic_sub64`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L5491) — Атомарно вычесть `val` из `apr_uint64_t`.
- [`os\thread\apr_atomic_xchg32`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L5504) — Обменять значение `apr_uint32_t` с `val`.
- [`os\thread\apr_atomic_xchg64`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L5517) — Обменять значение `apr_uint64_t` с `val`.
- [`os\thread\apr_atomic_xchgptr`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L5530) — Обменять два значения указателей.
- [`os\thread\cute_atomic_add`](../../docs/core_catalog/bindings/bundles_extra_cute_sync.lm3#L387) — Атомарно прибавить `addend` к `atomic` и вернуть прежнее значение `atomic`.
- [`os\thread\cute_atomic_cas`](../../docs/core_catalog/bindings/bundles_extra_cute_sync.lm3#L400) — Атомарно заменить `atomic` на `value`, если `atomic` равно `expected`.
- [`os\thread\cute_atomic_get`](../../docs/core_catalog/bindings/bundles_extra_cute_sync.lm3#L414) — Атомарно прочитать значение `atomic`.
- [`os\thread\cute_atomic_ptr_cas`](../../docs/core_catalog/bindings/bundles_extra_cute_sync.lm3#L426) — Атомарно заменить `atomic` на `value`, если `atomic` равно `expected`.
- [`os\thread\cute_atomic_ptr_get`](../../docs/core_catalog/bindings/bundles_extra_cute_sync.lm3#L440) — Атомарно прочитать значение `atomic`.
- [`os\thread\cute_atomic_ptr_set`](../../docs/core_catalog/bindings/bundles_extra_cute_sync.lm3#L452) — Атомарно записать `value` в `atomic` и вернуть прежнее значение `atomic`.
- [`os\thread\cute_atomic_set`](../../docs/core_catalog/bindings/bundles_extra_cute_sync.lm3#L465) — Атомарно записать `value` в `atomic` и вернуть прежнее значение `atomic`.
- [`os\thread\gb_atomic32_compare_exchange`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L2980)
- [`os\thread\gb_atomic32_exchanged`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L2994)
- [`os\thread\gb_atomic32_fetch_add`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L3007)
- [`os\thread\gb_atomic32_fetch_and`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L3020)
- [`os\thread\gb_atomic32_fetch_or`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L3033)
- [`os\thread\gb_atomic32_load`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L3046)
- [`os\thread\gb_atomic32_store`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L3083)
- [`os\thread\gb_atomic32_try_acquire_lock`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L3096)
- [`os\thread\gb_atomic64_compare_exchange`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L3108)
- [`os\thread\gb_atomic64_exchanged`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L3122)
- [`os\thread\gb_atomic64_fetch_add`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L3135)
- [`os\thread\gb_atomic64_fetch_and`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L3148)
- [`os\thread\gb_atomic64_fetch_or`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L3161)
- [`os\thread\gb_atomic64_load`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L3174)
- [`os\thread\gb_atomic64_store`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L3211)
- [`os\thread\gb_atomic64_try_acquire_lock`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L3224)
- [`os\thread\gb_atomic_ptr_compare_exchange`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L3236)
- [`os\thread\gb_atomic_ptr_exchanged`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L3250)
- [`os\thread\gb_atomic_ptr_fetch_add`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L3263)
- [`os\thread\gb_atomic_ptr_fetch_and`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L3276)
- [`os\thread\gb_atomic_ptr_fetch_or`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L3289)
- [`os\thread\gb_atomic_ptr_load`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L3302)
- [`os\thread\gb_atomic_ptr_store`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L3339)
- [`os\thread\gb_atomic_ptr_try_acquire_lock`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L3352)

<a id="example-capi_1485a27592554898"></a>
#### Пример: `os\thread\cute_atomic_get`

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

[Пример на LMX](../../docs/core_catalog/bindings/bundles_extra_cute_sync.help.lmx#L44) · [Тест на LMX](../../docs/core_catalog/bindings/bundles_extra_cute_sync.help.lmx#L61)


### Барьеры памяти и синхронизации

Барьеры задают порядок наблюдения операций или согласуют продвижение участников по своему контракту.

Явных аргументов нет. Барьеры компилятора и барьеры acquire/release задают соответствующее упорядочивание доступа к памяти; CPU pause служит инструкцией ожидания в цикле активного ожидания.

- [`os\thread\SDL_CPUPauseInstruction`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L41624)
- [`os\thread\SDL_CompilerBarrier`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L41634)
- [`os\thread\SDL_MemoryBarrierAcquireFunction`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L41766) — Установить барьер памяти `acquire` вызовом функции.
- [`os\thread\SDL_MemoryBarrierReleaseFunction`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L41771) — Установить барьер памяти `release` вызовом функции.

<a id="purpose-workers"></a>
## Рабочие очереди и пулы

Очередь сохраняет задания, а рабочие потоки извлекают и выполняют их.

### Согласование этапов работы

Объект синхронизации учитывает участников и завершение текущего этапа.

`s` — gbSync, координирующий достижение этапа потоками; `count` задаёт число участников, после которого этап считается достигнутым.

- [`os\thread\gb_sync_reach_and_wait`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L6004)
- [`os\thread\gb_sync_destroy`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L5968)
- [`os\thread\gb_sync_init`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L5980)
- [`os\thread\gb_sync_reach`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L5992)
- [`os\thread\gb_sync_release`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L6016)
- [`os\thread\gb_sync_set_target`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L6028)

### Очереди работ

Работа помещается в очередь и выполняется рабочими потоками; завершение согласуется с оставшимися заданиями.

| Аргументы | Назначение и применение |
| --- | --- |
| `me`, `pool`, `init_threads`, `max_threads`, `thread_count`, `cnt`, `mem_ctx` | `pool` выбирает очередь работ; init/max/`thread_count` задают число рабочих потоков, APR `pool` или `mem_ctx` — хранение объекта. |
| `func`, `param`, `priority`, `owner`, `time` | Задание — callback `func` с `param`; `priority` задаёт порядок, `owner` помечает задания для групповой отмены. APR schedule `time` — задержка в микросекундах. |
| `timeout`, `thd`, `val` | APR `timeout` — время ожидания свободного потока в микросекундах. `thd` выбирает поток для запроса владельца задания, который записывается через `owner`. `val` — порог числа заданий, после которого создаётся дополнительный рабочий поток. |

- [`os\thread\apr_thread_pool_busy_count`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L6560) — Получить текущее число занятых потоков.
- [`os\thread\apr_thread_pool_create`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L6572) — Создать пул потоков.
- [`os\thread\apr_thread_pool_destroy`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L6587) — Уничтожить пул потоков и остановить все его потоки.
- [`os\thread\apr_thread_pool_idle_count`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L6599) — Получить текущее число простаивающих потоков.
- [`os\thread\apr_thread_pool_idle_max_get`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L6611) — Получить максимальное число простаивающих потоков.
- [`os\thread\apr_thread_pool_idle_max_set`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L6623) — Задать максимальное число простаивающих потоков.
- [`os\thread\apr_thread_pool_idle_wait_get`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L6636) — Получить максимальное время ожидания в микросекундах для простаивающего потока сверх установленного лимита.
- [`os\thread\apr_thread_pool_idle_wait_set`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L6648) — Задать максимальное время ожидания в микросекундах для простаивающего потока сверх установленного лимита.
- [`os\thread\apr_thread_pool_push`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L6661) — Поместить задачу после остальных задач того же приоритета.
- [`os\thread\apr_thread_pool_schedule`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L6677) — Запланировать выполнение задачи после задержки.
- [`os\thread\apr_thread_pool_scheduled_tasks_count`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L6693) — Получить текущее число запланированных задач, ожидающих в очереди.
- [`os\thread\apr_thread_pool_task_owner_get`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L6705) — Получить владельца задачи, которую сейчас выполняет поток.
- [`os\thread\apr_thread_pool_tasks_cancel`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L6718) — Отменить задачи, отправленные владельцем.
- [`os\thread\apr_thread_pool_tasks_count`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L6731) — Получить текущее число задач, ожидающих в очереди.
- [`os\thread\apr_thread_pool_tasks_high_count`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L6743) — Получить наибольшее зафиксированное число задач, ожидающих выполнения.
- [`os\thread\apr_thread_pool_tasks_run_count`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L6755) — Получить число выполненных задач.
- [`os\thread\apr_thread_pool_thread_max_get`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L6767) — Получить максимальное число потоков.
- [`os\thread\apr_thread_pool_thread_max_set`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L6779) — Задать максимальное число потоков.
- [`os\thread\apr_thread_pool_threads_count`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L6792) — Получить текущее число потоков.
- [`os\thread\apr_thread_pool_threads_high_count`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L6804) — Получить наибольшее зафиксированное число потоков.
- [`os\thread\apr_thread_pool_threads_idle_timeout_count`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L6816) — Получить число простаивающих потоков, уничтоженных по тайм-ауту.
- [`os\thread\apr_thread_pool_threshold_get`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L6828) — Получить или задать порог числа задач в очереди, при котором создаётся новый поток.
- [`os\thread\apr_thread_pool_threshold_set`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L6840) — Получить или задать порог числа задач в очереди, при котором создаётся новый поток.
- [`os\thread\apr_thread_pool_top`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L6853) — Поместить задачу перед остальными задачами того же приоритета.
- [`os\thread\cute_threadpool_add_task`](../../docs/core_catalog/bindings/bundles_extra_cute_sync.lm3#L786)
- [`os\thread\cute_threadpool_create`](../../docs/core_catalog/bindings/bundles_extra_cute_sync.lm3#L800) — Создать пул из `thread_count` потоков для выполнения задач; `mem_ctx` задаёт пользовательское выделение памяти и может быть `NULL`.
- [`os\thread\cute_threadpool_destroy`](../../docs/core_catalog/bindings/bundles_extra_cute_sync.lm3#L813) — Освободить все ресурсы, созданные через `cute_threadpool_create`.
- [`os\thread\cute_threadpool_kick`](../../docs/core_catalog/bindings/bundles_extra_cute_sync.lm3#L825) — Разбудить внутренние потоки для выполнения задач и немедленно вернуться.
- [`os\thread\cute_threadpool_kick_and_wait`](../../docs/core_catalog/bindings/bundles_extra_cute_sync.lm3#L837) — Разбудить внутренние потоки для выполнения задач и вернуться после завершения всех задач.

<a id="purpose-utilities"></a>
## Процессы и время ожидания

Общие операции запускают процессы, настраивают состояние и управляют ожиданием.

### Создание и завершение процессов

Процесс запускают с аргументами и окружением; отдельные методы читают его потоки и ожидают завершения.

| Аргументы | Назначение и применение |
| --- | --- |
| `args`, `progname`, `env`, `props`, `attr`, `pipe_stdio` | Программа и аргументы командной строки и переменные окружения задают запускаемый процесс; свойства и атрибуты настраивают создание и стандартные потоки. |
| `process`, `proc`, `new_proc`, `pool`, `cont` | Дескриптор выбирает процесс; create/fork заполняет новый дескриптор, APR `pool` владеет им. |
| `in`, `out`, `err`, `child_in`, `parent_in`, `child_out`, `parent_out`, `child_err`, `parent_err`, `write_fd` | Обе стороны pipe передаются отдельно: дескрипторы дочернего процесса становятся стандартными потоками ребёнка, дескрипторы родительского процесса остаются у вызывающего процесса. |
| `exitcode`, `status`, `exitwhy`, `reason`, `waithow`, `how`, `force`, `sig` | Wait получает код завершения и причину завершения; режим выбирает ожидание с блокировкой/без блокировки. Kill получает `force` в SDL либо номер `sig` в APR. |
| `dir`, `username`, `groupname`, `limit`, `what`, `detach`, `daemonize`, `cmd` | Атрибуты задают рабочий каталог, учётную запись, лимиты ресурсов, `detach` и способ запуска команды. |
| `maintenance`, `data`, `ocr`, `errfn`, `perms_set_fn` | Callbacks получают события жизненного цикла/ошибки дочернего процесса или настраивают права доступа; `data` связывает callback с приложением. |
| `new_attr`, `a`, `p`, `addrspace`, `chk`, `password`, `perms` | `new_attr` получает созданные атрибуты процесса; `a`/`p` — APR pools. `addrspace` выбирает отдельное адресное пространство, `chk` включает дополнительные проверки запуска. `password` нужен для входа под заданным пользователем на поддерживающих это платформах; `perms` задаёт права для callback настройки доступа. |
| `datasize`, `block` | `SDL_ReadProcess` записывает в `datasize` длину полученного вывода в байтах. `block` выбирает блокирующее ожидание в `SDL_WaitProcess`. |
| `mutex`, `fname`, `mech`, `timeout` | Отдельное семейство APR process-mutex получает объект `mutex`, необязательный файл блокировки `fname` и механизм `mech`. `timeout` — относительное ожидание в микросекундах; ноль и отрицательное значение означают немедленную попытку. |

- [`os\thread\SDL_CreateProcess`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L44820) — Создать новый процесс.
- [`os\thread\SDL_CreateProcessWithProperties`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L44833) — Создать новый процесс с указанными свойствами.
- [`os\thread\SDL_DestroyProcess`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L45343) — Уничтожить ранее созданный объект процесса.
- [`os\thread\SDL_GetProcessInput`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L49067) — Получить `SDL_IOStream` стандартного ввода процесса.
- [`os\thread\SDL_GetProcessOutput`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L49079) — Получить `SDL_IOStream` стандартного вывода процесса.
- [`os\thread\SDL_GetProcessProperties`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L49091) — Получить свойства процесса.
- [`os\thread\SDL_KillProcess`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L51446)
- [`os\thread\SDL_ReadProcess`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L52583) — Прочитать весь вывод процесса.
- [`os\thread\apr_pool_note_subprocess`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L9304) — Зарегистрировать процесс для принудительного завершения при уничтожении пула.
- [`os\thread\apr_proc_create`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L9425) — Создать новый процесс и выполнить в нём новую программу.
- [`os\thread\apr_proc_detach`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L9442) — Отсоединить процесс от управляющего терминала.
- [`os\thread\apr_proc_fork`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L9454)
- [`os\thread\apr_proc_kill`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L9467)
- [`os\thread\apr_proc_other_child_alert`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L9629) — Уведомить зарегистрированный callback обслуживания дочернего процесса о событии, обнаруженном приложением, например о завершении процесса.
- [`os\thread\apr_proc_other_child_refresh`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L9643) — Проверить указанный дочерний процесс и вызвать callback обслуживания с кодом его состояния.
- [`os\thread\apr_proc_other_child_refresh_all`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L9656) — Проверить все зарегистрированные дочерние процессы и вызвать callback обслуживания с кодом, соответствующим состоянию каждого процесса.
- [`os\thread\apr_proc_other_child_register`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L9668) — Зарегистрировать `other_child`: дочерний процесс с callback обслуживания.
- [`os\thread\apr_proc_other_child_unregister`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L9684) — Прекратить наблюдение за указанным дочерним процессом.
- [`os\thread\apr_proc_wait`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L9696) — Дождаться завершения дочернего процесса.
- [`os\thread\apr_proc_wait_all_procs`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L9711) — Дождаться завершения любого текущего дочернего процесса и вернуть сведения о нём.
- [`os\thread\apr_procattr_addrspace_set`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L9727) — Указать, запускать ли дочерний процесс в собственном адресном пространстве или в пространстве родителя.
- [`os\thread\apr_procattr_child_err_set`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L9740) — Установить `child_err` и `parent_err` в существующие значения `apr_file_t`.
- [`os\thread\apr_procattr_child_errfn_set`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L9754) — Задать функцию обработки ошибки APR в дочернем процессе до запуска указанной программы.
- [`os\thread\apr_procattr_child_in_set`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L9767) — Установить `child_in` и/или `parent_in` в существующие значения `apr_file_t`.
- [`os\thread\apr_procattr_child_out_set`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L9781) — Установить `child_out` и `parent_out` в существующие значения `apr_file_t`.
- [`os\thread\apr_procattr_cmdtype_set`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L9795) — Задать тип команды, запускаемой дочерним процессом.
- [`os\thread\apr_procattr_create`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L9808) — Создать и инициализировать переменную `procattr`.
- [`os\thread\apr_procattr_detach_set`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L9821) — Указать, запускать ли дочерний процесс в отсоединённом состоянии.
- [`os\thread\apr_procattr_dir_set`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L9834) — Задать рабочий каталог дочернего процесса при запуске.
- [`os\thread\apr_procattr_error_check_set`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L9847) — Настроить `apr_proc_create()` на передачу ошибок вызывающему коду при любой возможности, не оставляя их обнаружение дочернему процессу.
- [`os\thread\apr_procattr_group_set`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L9860) — Задать группу для запуска процесса.
- [`os\thread\apr_procattr_io_set`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L9873) — Указать, какие из `stdin`, `stdout` и `stderr` подключать к каналам при запуске дочернего процесса.
- [`os\thread\apr_procattr_limit_set`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L9888) — Задать ограничения использования ресурсов при запуске нового процесса.
- [`os\thread\apr_procattr_perms_set_register`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L9902) — Зарегистрировать функцию установки прав доступа.
- [`os\thread\apr_procattr_user_set`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L9917) — Задать имя пользователя для запуска процесса.
- [`os\thread\apr_proc_mutex_child_init`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L9480) — Повторно открыть mutex в дочернем процессе.
- [`os\thread\apr_proc_mutex_cleanup`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L9494) — Уничтожить mutex и освободить связанную память.
- [`os\thread\apr_proc_mutex_create`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L9506) — Создать и инициализировать mutex для синхронизации процессов.
- [`os\thread\apr_proc_mutex_defname`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L9521) — Получить имя mutex по умолчанию: `APR_LOCK_DEFAULT`.
- [`os\thread\apr_proc_mutex_destroy`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L9532) — Уничтожить mutex и освободить связанную память.
- [`os\thread\apr_proc_mutex_lock`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L9544) — Захватить указанный mutex.
- [`os\thread\apr_proc_mutex_lockfile`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L9556)
- [`os\thread\apr_proc_mutex_mech`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L9568) — Получить механизм mutex, используемый в его `apr_proc_mutex_t`.
- [`os\thread\apr_proc_mutex_name`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L9580) — Получить имя механизма mutex, используемого в его `apr_proc_mutex_t`.
- [`os\thread\apr_proc_mutex_timedlock`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L9592) — Попытаться захватить указанный mutex до истечения тайм-аута.
- [`os\thread\apr_proc_mutex_trylock`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L9605) — Попытаться захватить указанный mutex.
- [`os\thread\apr_proc_mutex_unlock`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L9617) — Освободить указанный mutex.
- [`os\thread\SDL_WaitProcess`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L56851) — Дождаться завершения процесса.

### Сигналы и их обработчики

Сигнал можно направить обработчику или изменить его блокировку в текущем контексте.

`signo`/`signum` выбирает сигнал; `func` — его handler. Block/unblock меняет маску сигнала, description_get возвращает описание; init получает pool `pglobal`.

- [`os\thread\apr_signal`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L10347) — Задать функцию обработки указанного сигнала.
- [`os\thread\apr_signal_block`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L10360) — Заблокировать доставку указанного сигнала.
- [`os\thread\apr_signal_description_get`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L10372) — Получить описание сигнала по его номеру.
- [`os\thread\apr_signal_init`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L10384)
- [`os\thread\apr_signal_unblock`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L10408) — Разрешить доставку указанного сигнала.

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

Аргументов нет: результаты сообщают размер строки кеша в байтах, число ядер CPU и объём RAM в мегабайтах.

- [`os\thread\cute_cacheline_size`](../../docs/core_catalog/bindings/bundles_extra_cute_sync.lm3#L478)
- [`os\thread\cute_core_count`](../../docs/core_catalog/bindings/bundles_extra_cute_sync.lm3#L489)
- [`os\thread\cute_ram_size`](../../docs/core_catalog/bindings/bundles_extra_cute_sync.lm3#L595)

<a id="base-synchronized"></a>
## Структурная синхронизация L2

| Форма | Действие |
| --- | --- |
| `synchronized: lock code` | Выполнить структурную область взаимного исключения; освободить monitor при выходе. |

[Synchronized](../../docs/spec/L2_spec_ru.md#lowlevel-sync)

[Все группы операторов](../operators.ru.md)
