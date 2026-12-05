# Потоки и синхронизация

Потоки и синхронизация — библиотеки Apache APR, Apache APR-util, cute_sync, gb, SDL 3 и TinyCThread.

[Все группы операторов](../operators.ru.md)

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

- `os\thread\SDL_CleanupTLS` — Очистить все локальные данные TLS этого потока.
- `os\thread\SDL_GetTLS` — Получить значение текущего потока по идентификатору локального хранилища.
- `os\thread\SDL_SetTLS` — Задать значение текущего потока по идентификатору локального хранилища.
- `os\thread\apr_threadkey_data_get`
- `os\thread\apr_threadkey_data_set`
- `os\thread\apr_threadkey_private_create`
- `os\thread\apr_threadkey_private_delete`
- `os\thread\apr_threadkey_private_get`
- `os\thread\apr_threadkey_private_set`
- `os\thread\tss_create` — Создать локальное хранилище потока.
- `os\thread\tss_delete` — Удалить локальное хранилище потока.
- `os\thread\tss_get` — Получить значение из локального хранилища потока.
- `os\thread\tss_set` — Задать значение в локальном хранилище потока.

### Создание и состояние потоков

Поток запускает переданную работу; join ожидает завершения, а detach задаёт самостоятельное освобождение.

- `os\thread\SDL_CreateThread` — Создать новый поток со стеком размера по умолчанию.
- `os\thread\SDL_CreateThreadRuntime` — Предоставить точку входа для `SDL_CreateThread`.
- `os\thread\SDL_CreateThreadWithProperties` — Создать новый поток с указанными свойствами.
- `os\thread\SDL_CreateThreadWithPropertiesRuntime` — Предоставить точку входа для `SDL_CreateThreadWithProperties`.
- `os\thread\SDL_DetachThread` — Разрешить потоку самостоятельно освободить ресурсы при завершении.
- `os\thread\SDL_GetCurrentThreadID` — Получить идентификатор текущего потока.
- `os\thread\SDL_GetThreadID` — Получить идентификатор указанного потока.
- `os\thread\SDL_GetThreadName` — Получить имя потока, заданное в `SDL_CreateThread()`.
- `os\thread\SDL_GetThreadState` — Получить текущее состояние потока.
- `os\thread\SDL_SetCurrentThreadPriority` — Задать приоритет текущего потока.
- `os\thread\SDL_WaitThread` — Дождаться завершения потока.
- `os\thread\apr_thread_create` — Создать новый поток выполнения.
- `os\thread\apr_thread_data_get`
- `os\thread\apr_thread_data_set` — Задать пользовательские данные текущего потока.
- `os\thread\apr_thread_detach`
- `os\thread\apr_thread_exit` — Остановить текущий поток.
- `os\thread\apr_thread_join` — Заблокировать выполнение до завершения указанного потока.
- `os\thread\apr_thread_yield` — Заставить текущий поток уступить процессор.
- `os\thread\apr_threadattr_create` — Создать и инициализировать переменную `threadattr`.
- `os\thread\apr_threadattr_detach_get` — Получить состояние отсоединения из `threadattr`.
- `os\thread\apr_threadattr_detach_set` — Указать, создавать ли новые потоки отсоединёнными.
- `os\thread\cute_thread_create`
- `os\thread\cute_thread_detach` — Отсоединить поток, для которого больше не будет вызываться `cute_thread_wait`.
- `os\thread\cute_thread_get_id`
- `os\thread\cute_thread_id`
- `os\thread\cute_thread_wait` — Дождаться завершения потока, если он ещё работает, и вернуть код его завершения.
- `os\thread\gb_thread_current_id`
- `os\thread\gb_thread_destroy`
- `os\thread\gb_thread_init`
- `os\thread\gb_thread_is_running`
- `os\thread\gb_thread_join`
- `os\thread\gb_thread_set_name`
- `os\thread\gb_thread_start`
- `os\thread\gb_thread_start_with_stack`
- `os\thread\thrd_create` — Создать новый поток.
- `os\thread\thrd_current` — Определить вызывающий поток.
- `os\thread\thrd_detach`
- `os\thread\thrd_equal` — Сравнить два идентификатора потоков.
- `os\thread\thrd_exit` — Завершить выполнение вызывающего потока.
- `os\thread\thrd_join` — Дождаться завершения потока.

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

- `os\thread\apr_setup_signal_thread` — Настроить процесс на обработку всех сигналов одним потоком.
- `os\thread\apr_signal_thread`

### Однократная подготовка

Эти операции согласуют выполнение общей подготовки между участниками.

- `os\thread\apr_thread_once` — Выполнить указанную функцию один раз независимо от числа вызывающих потоков.
- `os\thread\apr_thread_once_init` — Инициализировать управляющую переменную для `apr_thread_once`.

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

- `os\thread\apr_threadattr_guardsize_set` — Задать размер защитной области стека новых потоков.
- `os\thread\apr_threadattr_stacksize_set` — Задать размер стека новых потоков.

### Таймеры и время

Таймер планирует обработку после заданного интервала; запросы времени помогают определить следующий шаг.

- `os\thread\thrd_sleep` — Приостановить вызывающий поток.
- `os\thread\thrd_yield` — Уступить выполнение другому потоку.

<a id="purpose-mutex"></a>
## Mutex и критические секции

Блокировка удерживается на время обращения к общим данным и освобождается на всех выходах из защищённой области.

### Блокировки

Блокировка ограничивает одновременный доступ к общим данным; освободите её после защищённого участка.

#### Подготовка и сброс состояния

- `os\thread\SDL_CreateMutex` — Создать mutex.
- `os\thread\SDL_CreateRWLock` — Создать новую блокировку чтения и записи.
- `os\thread\apr_global_mutex_child_init` — Повторно открыть mutex в дочернем процессе.
- `os\thread\apr_global_mutex_create` — Создать и инициализировать mutex для синхронизации процессов и потоков.
- `os\thread\cute_mutex_create` — Создать незахваченный mutex.
- `os\thread\gb_mutex_init`
- `os\thread\apr_thread_mutex_create` — Создать и инициализировать mutex для синхронизации потоков.
- `os\thread\apr_thread_rwlock_create` — Создать и инициализировать блокировку чтения и записи для синхронизации потоков.
- `os\thread\mtx_init` — Создать объект mutex.
- `os\thread\cute_rw_lock_create` — Создать незахваченную блокировку чтения и записи.

#### Завершение и освобождение

- `os\thread\SDL_DestroyMutex` — Уничтожить mutex, созданный через `SDL_CreateMutex()`.
- `os\thread\SDL_DestroyRWLock` — Уничтожить блокировку чтения и записи, созданную через `SDL_CreateRWLock()`.
- `os\thread\apr_global_mutex_destroy` — Уничтожить mutex и освободить связанную память.
- `os\thread\cute_mutex_destroy`
- `os\thread\gb_mutex_destroy`
- `os\thread\apr_thread_mutex_destroy` — Уничтожить mutex и освободить связанную память.
- `os\thread\apr_thread_rwlock_destroy` — Уничтожить блокировку чтения и записи и освободить связанную память.
- `os\thread\mtx_destroy` — Освободить все ресурсы указанного mutex.
- `os\thread\cute_rw_lock_destroy` — Уничтожить внутренние семафоры и mutex.

#### Операции над рабочим состоянием

- `os\thread\SDL_LockMutex`
- `os\thread\SDL_LockRWLockForReading` — Захватить блокировку чтения и записи для операций чтения.
- `os\thread\SDL_LockRWLockForWriting` — Захватить блокировку чтения и записи для операций записи.
- `os\thread\SDL_LockSpinlock` — Захватить спин-блокировку, установив ненулевое значение.
- `os\thread\SDL_TryLockMutex` — Попытаться захватить mutex без ожидания.
- `os\thread\SDL_TryLockRWLockForReading` — Попытаться захватить блокировку чтения и записи для чтения без ожидания.
- `os\thread\SDL_TryLockRWLockForWriting` — Попытаться захватить блокировку чтения и записи для записи без ожидания.
- `os\thread\SDL_TryLockSpinlock` — Попытаться захватить спин-блокировку, установив ненулевое значение.
- `os\thread\SDL_UnlockMutex`
- `os\thread\SDL_UnlockRWLock` — Освободить блокировку чтения и записи.
- `os\thread\SDL_UnlockSpinlock` — Освободить спин-блокировку, установив 0.
- `os\thread\apr_global_mutex_lock` — Захватить указанный mutex.
- `os\thread\apr_global_mutex_lockfile`
- `os\thread\apr_global_mutex_mech` — Получить механизм mutex, используемый в его `apr_proc_mutex_t`.
- `os\thread\apr_global_mutex_timedlock` — Попытаться захватить указанный mutex до истечения тайм-аута.
- `os\thread\apr_global_mutex_trylock` — Попытаться захватить указанный mutex.
- `os\thread\apr_global_mutex_unlock` — Освободить указанный mutex.
- `os\thread\gb_mutex_lock`
- `os\thread\gb_mutex_try_lock`
- `os\thread\gb_mutex_unlock`
- `os\thread\apr_thread_mutex_lock` — Захватить указанный mutex.
- `os\thread\apr_thread_mutex_timedlock` — Попытаться захватить указанный mutex до истечения тайм-аута.
- `os\thread\apr_thread_mutex_trylock` — Попытаться захватить указанный mutex.
- `os\thread\apr_thread_mutex_unlock` — Освободить указанный mutex.
- `os\thread\apr_thread_rwlock_rdlock` — Захватить блокировку чтения с совместным доступом.
- `os\thread\apr_thread_rwlock_tryrdlock` — Попытаться захватить блокировку чтения с совместным доступом.
- `os\thread\apr_thread_rwlock_trywrlock` — Попытаться захватить блокировку записи с исключительным доступом.
- `os\thread\apr_thread_rwlock_unlock` — Освободить блокировку чтения или записи, удерживаемую вызывающим потоком.
- `os\thread\apr_thread_rwlock_wrlock` — Захватить блокировку записи с исключительным доступом.
- `os\thread\mtx_lock` — Захватить указанный mutex.
- `os\thread\mtx_timedlock`
- `os\thread\mtx_trylock` — Попытаться захватить указанный mutex.
- `os\thread\mtx_unlock` — Освободить указанный mutex.
- `os\thread\gb_atomic32_spin_lock`
- `os\thread\gb_atomic32_spin_unlock`
- `os\thread\gb_atomic64_spin_lock`
- `os\thread\gb_atomic64_spin_unlock`
- `os\thread\gb_atomic_ptr_spin_lock`
- `os\thread\gb_atomic_ptr_spin_unlock`
- `os\thread\cute_lock`
- `os\thread\cute_read_lock`
- `os\thread\cute_read_unlock` — Освободить блокировку, полученную одним вызовом `cute_read_lock`.
- `os\thread\cute_trylock` — Попытаться захватить mutex без ожидания.
- `os\thread\cute_unlock`
- `os\thread\cute_write_lock`
- `os\thread\cute_write_unlock` — Освободить блокировку, полученную одним вызовом `cute_write_lock`.

#### Чтение состояния и параметров

- `os\thread\apr_global_mutex_name` — Получить имя механизма mutex, используемого в его `apr_proc_mutex_t`.

### Однократная подготовка

Эти операции согласуют выполнение общей подготовки между участниками.

- `os\thread\SDL_SetInitialized` — Завершить переход состояния инициализации.
- `os\thread\SDL_ShouldInit`
- `os\thread\SDL_ShouldQuit`

<a id="purpose-conditions"></a>
## Условия, события и semaphore

Условная переменная ждёт изменения состояния, событие сообщает о готовности, а semaphore учитывает разрешения.

### Semaphore и разрешения

Ожидание получает разрешение, а post возвращает разрешение ожидающему участнику.

- `os\thread\cute_semaphore_create` — Создать семафор с начальным значением `initial_count`.
- `os\thread\cute_semaphore_destroy`
- `os\thread\cute_semaphore_post` — Атомарно увеличить значение семафора и разбудить спящий поток.
- `os\thread\cute_semaphore_try` — Выполнить неблокирующий вариант `cute_semaphore_wait`.
- `os\thread\cute_semaphore_value`
- `os\thread\cute_semaphore_wait` — Приостановить вызывающий поток, если значение семафора не положительно.
- `os\thread\gb_semaphore_destroy`
- `os\thread\gb_semaphore_init`
- `os\thread\gb_semaphore_post`
- `os\thread\gb_semaphore_release`
- `os\thread\gb_semaphore_wait`
- `os\thread\SDL_CreateSemaphore`
- `os\thread\SDL_DestroySemaphore`
- `os\thread\SDL_GetSemaphoreValue` — Получить текущее значение семафора.
- `os\thread\SDL_SignalSemaphore` — Атомарно увеличить значение семафора и разбудить ожидающие потоки.
- `os\thread\SDL_TryWaitSemaphore` — Проверить, положительно ли значение семафора, и уменьшить его, если да.
- `os\thread\SDL_WaitSemaphore` — Дождаться положительного значения семафора и уменьшить его.
- `os\thread\SDL_WaitSemaphoreTimeout` — Дождаться положительного значения семафора и уменьшить его.

### Условные переменные

Ожидание связано с mutex и проверяемым условием; сигнал будит ожидающие потоки.

- `os\thread\apr_thread_cond_broadcast` — Подать сигнал всем потокам, ожидающим указанную условную переменную.
- `os\thread\apr_thread_cond_create` — Создать и инициализировать условную переменную для уведомления и планирования потоков одного процесса.
- `os\thread\apr_thread_cond_destroy` — Уничтожить условную переменную и освободить связанную память.
- `os\thread\apr_thread_cond_signal` — Разбудить один поток, ожидающий указанную условную переменную, если такой поток есть.
- `os\thread\apr_thread_cond_timedwait` — Приостановить вызывающий поток до сигнала пробуждения или истечения тайм-аута.
- `os\thread\apr_thread_cond_wait` — Приостановить вызывающий поток до сигнала пробуждения.
- `os\thread\cnd_broadcast` — Разбудить все потоки, ожидающие условную переменную.
- `os\thread\cnd_destroy` — Освободить все ресурсы указанной условной переменной.
- `os\thread\cnd_init` — Создать объект условной переменной.
- `os\thread\cnd_signal` — Подать сигнал условной переменной.
- `os\thread\cnd_timedwait` — Дождаться сигнала условной переменной.
- `os\thread\cnd_wait` — Дождаться сигнала условной переменной.
- `os\thread\SDL_BroadcastCondition` — Разбудить все потоки, ожидающие условную переменную.
- `os\thread\SDL_CreateCondition` — Создать условную переменную.
- `os\thread\SDL_DestroyCondition` — Уничтожить условную переменную.
- `os\thread\SDL_SignalCondition` — Разбудить один поток, ожидающий условную переменную.
- `os\thread\SDL_WaitCondition` — Дождаться сигнала условной переменной.
- `os\thread\SDL_WaitConditionTimeout` — Дождаться сигнала условной переменной или истечения заданного времени.
- `os\thread\cute_cv_wait` — Перевести поток в ожидание условной переменной.
- `os\thread\cute_cv_create` — Создать условную переменную для приостановки и пробуждения потоков.
- `os\thread\cute_cv_destroy`
- `os\thread\cute_cv_wake_all` — Разбудить все спящие потоки, ожидающие условную переменную.
- `os\thread\cute_cv_wake_one` — Разбудить один поток, ожидающий условную переменную.

<a id="purpose-atomics"></a>
## Атомарные операции

Чтение, запись и compare-and-swap задают неделимые действия над одной выбранной переменной.

### Атомарное чтение и изменение

Каждая операция определяет одно неделимое действие над выбранной переменной.

- `os\thread\SDL_AddAtomicInt` — Прибавить значение к атомарной переменной.
- `os\thread\SDL_AddAtomicU32` — Прибавить значение к атомарной переменной.
- `os\thread\SDL_CompareAndSwapAtomicInt` — Заменить атомарную переменную новым значением, если текущее равно указанному старому.
- `os\thread\SDL_CompareAndSwapAtomicPointer` — Заменить значение указателя новым, если текущее равно указанному старому.
- `os\thread\SDL_CompareAndSwapAtomicU32` — Заменить атомарную переменную новым значением, если текущее равно указанному старому.
- `os\thread\SDL_GetAtomicInt` — Получить значение атомарной переменной.
- `os\thread\SDL_GetAtomicPointer` — Атомарно прочитать значение указателя.
- `os\thread\SDL_GetAtomicU32` — Получить значение атомарной переменной.
- `os\thread\SDL_SetAtomicInt` — Задать значение атомарной переменной.
- `os\thread\SDL_SetAtomicPointer` — Атомарно задать значение указателя.
- `os\thread\SDL_SetAtomicU32` — Задать значение атомарной переменной.
- `os\thread\apr_atomic_add32` — Атомарно прибавить `val` к `apr_uint32_t`.
- `os\thread\apr_atomic_add64` — Атомарно прибавить `val` к `apr_uint64_t`.
- `os\thread\apr_atomic_cas32` — Сравнить значение `apr_uint32_t` с `cmp`.
- `os\thread\apr_atomic_cas64` — Сравнить значение `apr_uint64_t` с `cmp`.
- `os\thread\apr_atomic_casptr` — Сравнить значение указателя с `cmp`.
- `os\thread\apr_atomic_dec32` — Атомарно уменьшить `apr_uint32_t` на 1.
- `os\thread\apr_atomic_dec64` — Атомарно уменьшить `apr_uint64_t` на 1.
- `os\thread\apr_atomic_inc32` — Атомарно увеличить `apr_uint32_t` на 1.
- `os\thread\apr_atomic_inc64` — Атомарно увеличить `apr_uint64_t` на 1.
- `os\thread\apr_atomic_init` — Инициализировать внутренние структуры атомарных операций на платформах, где это необходимо.
- `os\thread\apr_atomic_read32` — Атомарно прочитать `apr_uint32_t` из памяти.
- `os\thread\apr_atomic_read64` — Атомарно прочитать `apr_uint64_t` из памяти.
- `os\thread\apr_atomic_set32` — Атомарно записать `apr_uint32_t` в память.
- `os\thread\apr_atomic_set64` — Атомарно записать `apr_uint64_t` в память.
- `os\thread\apr_atomic_sub32` — Атомарно вычесть `val` из `apr_uint32_t`.
- `os\thread\apr_atomic_sub64` — Атомарно вычесть `val` из `apr_uint64_t`.
- `os\thread\apr_atomic_xchg32` — Обменять значение `apr_uint32_t` с `val`.
- `os\thread\apr_atomic_xchg64` — Обменять значение `apr_uint64_t` с `val`.
- `os\thread\apr_atomic_xchgptr` — Обменять два значения указателей.
- `os\thread\cute_atomic_add` — Атомарно прибавить `addend` к `atomic` и вернуть прежнее значение `atomic`.
- `os\thread\cute_atomic_cas` — Атомарно заменить `atomic` на `value`, если `atomic` равно `expected`.
- `os\thread\cute_atomic_get` — Атомарно прочитать значение `atomic`.
- `os\thread\cute_atomic_ptr_cas` — Атомарно заменить `atomic` на `value`, если `atomic` равно `expected`.
- `os\thread\cute_atomic_ptr_get` — Атомарно прочитать значение `atomic`.
- `os\thread\cute_atomic_ptr_set` — Атомарно записать `value` в `atomic` и вернуть прежнее значение `atomic`.
- `os\thread\cute_atomic_set` — Атомарно записать `value` в `atomic` и вернуть прежнее значение `atomic`.
- `os\thread\gb_atomic32_compare_exchange`
- `os\thread\gb_atomic32_exchanged`
- `os\thread\gb_atomic32_fetch_add`
- `os\thread\gb_atomic32_fetch_and`
- `os\thread\gb_atomic32_fetch_or`
- `os\thread\gb_atomic32_load`
- `os\thread\gb_atomic32_store`
- `os\thread\gb_atomic32_try_acquire_lock`
- `os\thread\gb_atomic64_compare_exchange`
- `os\thread\gb_atomic64_exchanged`
- `os\thread\gb_atomic64_fetch_add`
- `os\thread\gb_atomic64_fetch_and`
- `os\thread\gb_atomic64_fetch_or`
- `os\thread\gb_atomic64_load`
- `os\thread\gb_atomic64_store`
- `os\thread\gb_atomic64_try_acquire_lock`
- `os\thread\gb_atomic_ptr_compare_exchange`
- `os\thread\gb_atomic_ptr_exchanged`
- `os\thread\gb_atomic_ptr_fetch_add`
- `os\thread\gb_atomic_ptr_fetch_and`
- `os\thread\gb_atomic_ptr_fetch_or`
- `os\thread\gb_atomic_ptr_load`
- `os\thread\gb_atomic_ptr_store`
- `os\thread\gb_atomic_ptr_try_acquire_lock`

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

- `os\thread\SDL_CPUPauseInstruction`
- `os\thread\SDL_CompilerBarrier`
- `os\thread\SDL_MemoryBarrierAcquireFunction` — Установить барьер памяти `acquire` вызовом функции.
- `os\thread\SDL_MemoryBarrierReleaseFunction` — Установить барьер памяти `release` вызовом функции.

<a id="purpose-workers"></a>
## Рабочие очереди и пулы

Очередь сохраняет задания, а рабочие потоки извлекают и выполняют их.

### Согласование этапов работы

Объект синхронизации учитывает участников и завершение текущего этапа.

- `os\thread\gb_sync_reach_and_wait`
- `os\thread\gb_sync_destroy`
- `os\thread\gb_sync_init`
- `os\thread\gb_sync_reach`
- `os\thread\gb_sync_release`
- `os\thread\gb_sync_set_target`

### Очереди работ

Работа помещается в очередь и выполняется рабочими потоками; завершение согласуется с оставшимися заданиями.

- `os\thread\apr_thread_pool_busy_count` — Получить текущее число занятых потоков.
- `os\thread\apr_thread_pool_create` — Создать пул потоков.
- `os\thread\apr_thread_pool_destroy` — Уничтожить пул потоков и остановить все его потоки.
- `os\thread\apr_thread_pool_idle_count` — Получить текущее число простаивающих потоков.
- `os\thread\apr_thread_pool_idle_max_get` — Получить максимальное число простаивающих потоков.
- `os\thread\apr_thread_pool_idle_max_set` — Задать максимальное число простаивающих потоков.
- `os\thread\apr_thread_pool_idle_wait_get` — Получить максимальное время ожидания в микросекундах для простаивающего потока сверх установленного лимита.
- `os\thread\apr_thread_pool_idle_wait_set` — Задать максимальное время ожидания в микросекундах для простаивающего потока сверх установленного лимита.
- `os\thread\apr_thread_pool_push` — Поместить задачу после остальных задач того же приоритета.
- `os\thread\apr_thread_pool_schedule` — Запланировать выполнение задачи после задержки.
- `os\thread\apr_thread_pool_scheduled_tasks_count` — Получить текущее число запланированных задач, ожидающих в очереди.
- `os\thread\apr_thread_pool_task_owner_get` — Получить владельца задачи, которую сейчас выполняет поток.
- `os\thread\apr_thread_pool_tasks_cancel` — Отменить задачи, отправленные владельцем.
- `os\thread\apr_thread_pool_tasks_count` — Получить текущее число задач, ожидающих в очереди.
- `os\thread\apr_thread_pool_tasks_high_count` — Получить наибольшее зафиксированное число задач, ожидающих выполнения.
- `os\thread\apr_thread_pool_tasks_run_count` — Получить число выполненных задач.
- `os\thread\apr_thread_pool_thread_max_get` — Получить максимальное число потоков.
- `os\thread\apr_thread_pool_thread_max_set` — Задать максимальное число потоков.
- `os\thread\apr_thread_pool_threads_count` — Получить текущее число потоков.
- `os\thread\apr_thread_pool_threads_high_count` — Получить наибольшее зафиксированное число потоков.
- `os\thread\apr_thread_pool_threads_idle_timeout_count` — Получить число простаивающих потоков, уничтоженных по тайм-ауту.
- `os\thread\apr_thread_pool_threshold_get` — Получить или задать порог числа задач в очереди, при котором создаётся новый поток.
- `os\thread\apr_thread_pool_threshold_set` — Получить или задать порог числа задач в очереди, при котором создаётся новый поток.
- `os\thread\apr_thread_pool_top` — Поместить задачу перед остальными задачами того же приоритета.
- `os\thread\cute_threadpool_add_task`
- `os\thread\cute_threadpool_create` — Создать пул из `thread_count` потоков для выполнения задач; `mem_ctx` задаёт пользовательское выделение памяти и может быть `NULL`.
- `os\thread\cute_threadpool_destroy` — Освободить все ресурсы, созданные через `cute_threadpool_create`.
- `os\thread\cute_threadpool_kick` — Разбудить внутренние потоки для выполнения задач и немедленно вернуться.
- `os\thread\cute_threadpool_kick_and_wait` — Разбудить внутренние потоки для выполнения задач и вернуться после завершения всех задач.

<a id="purpose-utilities"></a>
## Процессы и время ожидания

Общие операции запускают процессы, настраивают состояние и управляют ожиданием.

### Создание и завершение процессов

Процесс запускают с аргументами и окружением; отдельные методы читают его потоки и ожидают завершения.

- `os\thread\SDL_CreateProcess` — Создать новый процесс.
- `os\thread\SDL_CreateProcessWithProperties` — Создать новый процесс с указанными свойствами.
- `os\thread\SDL_DestroyProcess` — Уничтожить ранее созданный объект процесса.
- `os\thread\SDL_GetProcessInput` — Получить `SDL_IOStream` стандартного ввода процесса.
- `os\thread\SDL_GetProcessOutput` — Получить `SDL_IOStream` стандартного вывода процесса.
- `os\thread\SDL_GetProcessProperties` — Получить свойства процесса.
- `os\thread\SDL_KillProcess`
- `os\thread\SDL_ReadProcess` — Прочитать весь вывод процесса.
- `os\thread\apr_pool_note_subprocess` — Зарегистрировать процесс для принудительного завершения при уничтожении пула.
- `os\thread\apr_proc_create` — Создать новый процесс и выполнить в нём новую программу.
- `os\thread\apr_proc_detach` — Отсоединить процесс от управляющего терминала.
- `os\thread\apr_proc_fork`
- `os\thread\apr_proc_kill`
- `os\thread\apr_proc_other_child_alert` — Уведомить зарегистрированный callback обслуживания дочернего процесса о событии, обнаруженном приложением, например о завершении процесса.
- `os\thread\apr_proc_other_child_refresh` — Проверить указанный дочерний процесс и вызвать callback обслуживания с кодом его состояния.
- `os\thread\apr_proc_other_child_refresh_all` — Проверить все зарегистрированные дочерние процессы и вызвать callback обслуживания с кодом, соответствующим состоянию каждого процесса.
- `os\thread\apr_proc_other_child_register` — Зарегистрировать `other_child`: дочерний процесс с callback обслуживания.
- `os\thread\apr_proc_other_child_unregister` — Прекратить наблюдение за указанным дочерним процессом.
- `os\thread\apr_proc_wait` — Дождаться завершения дочернего процесса.
- `os\thread\apr_proc_wait_all_procs` — Дождаться завершения любого текущего дочернего процесса и вернуть сведения о нём.
- `os\thread\apr_procattr_addrspace_set` — Указать, запускать ли дочерний процесс в собственном адресном пространстве или в пространстве родителя.
- `os\thread\apr_procattr_child_err_set` — Установить `child_err` и `parent_err` в существующие значения `apr_file_t`.
- `os\thread\apr_procattr_child_errfn_set` — Задать функцию обработки ошибки APR в дочернем процессе до запуска указанной программы.
- `os\thread\apr_procattr_child_in_set` — Установить `child_in` и/или `parent_in` в существующие значения `apr_file_t`.
- `os\thread\apr_procattr_child_out_set` — Установить `child_out` и `parent_out` в существующие значения `apr_file_t`.
- `os\thread\apr_procattr_cmdtype_set` — Задать тип команды, запускаемой дочерним процессом.
- `os\thread\apr_procattr_create` — Создать и инициализировать переменную `procattr`.
- `os\thread\apr_procattr_detach_set` — Указать, запускать ли дочерний процесс в отсоединённом состоянии.
- `os\thread\apr_procattr_dir_set` — Задать рабочий каталог дочернего процесса при запуске.
- `os\thread\apr_procattr_error_check_set` — Настроить `apr_proc_create()` на передачу ошибок вызывающему коду при любой возможности, не оставляя их обнаружение дочернему процессу.
- `os\thread\apr_procattr_group_set` — Задать группу для запуска процесса.
- `os\thread\apr_procattr_io_set` — Указать, какие из `stdin`, `stdout` и `stderr` подключать к каналам при запуске дочернего процесса.
- `os\thread\apr_procattr_limit_set` — Задать ограничения использования ресурсов при запуске нового процесса.
- `os\thread\apr_procattr_perms_set_register` — Зарегистрировать функцию установки прав доступа.
- `os\thread\apr_procattr_user_set` — Задать имя пользователя для запуска процесса.
- `os\thread\apr_proc_mutex_child_init` — Повторно открыть mutex в дочернем процессе.
- `os\thread\apr_proc_mutex_cleanup` — Уничтожить mutex и освободить связанную память.
- `os\thread\apr_proc_mutex_create` — Создать и инициализировать mutex для синхронизации процессов.
- `os\thread\apr_proc_mutex_defname` — Получить имя mutex по умолчанию: `APR_LOCK_DEFAULT`.
- `os\thread\apr_proc_mutex_destroy` — Уничтожить mutex и освободить связанную память.
- `os\thread\apr_proc_mutex_lock` — Захватить указанный mutex.
- `os\thread\apr_proc_mutex_lockfile`
- `os\thread\apr_proc_mutex_mech` — Получить механизм mutex, используемый в его `apr_proc_mutex_t`.
- `os\thread\apr_proc_mutex_name` — Получить имя механизма mutex, используемого в его `apr_proc_mutex_t`.
- `os\thread\apr_proc_mutex_timedlock` — Попытаться захватить указанный mutex до истечения тайм-аута.
- `os\thread\apr_proc_mutex_trylock` — Попытаться захватить указанный mutex.
- `os\thread\apr_proc_mutex_unlock` — Освободить указанный mutex.
- `os\thread\SDL_WaitProcess` — Дождаться завершения процесса.

### Сигналы и их обработчики

Сигнал можно направить обработчику или изменить его блокировку в текущем контексте.

- `os\thread\apr_signal` — Задать функцию обработки указанного сигнала.
- `os\thread\apr_signal_block` — Заблокировать доставку указанного сигнала.
- `os\thread\apr_signal_description_get` — Получить описание сигнала по его номеру.
- `os\thread\apr_signal_init`
- `os\thread\apr_signal_unblock` — Разрешить доставку указанного сигнала.

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

- `os\thread\cute_cacheline_size`
- `os\thread\cute_core_count`
- `os\thread\cute_ram_size`

<a id="base-synchronized"></a>
## Структурная синхронизация L2

| Форма | Действие |
| --- | --- |
| `synchronized: lock code` | Выполнить структурную область взаимного исключения; освободить monitor при выходе. |

[Synchronized](../../docs/spec/L2_spec_ru.md#lowlevel-sync)

[Все группы операторов](../operators.ru.md)
