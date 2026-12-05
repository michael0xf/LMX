# Потоки и синхронизация

Потоки и синхронизация — библиотеки Apache APR, Apache APR-util, cute_sync, gb, SDL 3 и TinyCThread.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `os\thread`.

Поток выполняет работу параллельно; mutex защищает общие данные, условная переменная помогает ждать изменения, semaphore учитывает доступные разрешения. Атомарные операции меняют отдельные значения с выбранными гарантиями; завершение потока согласуют с временем жизни его данных.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| cute_sync | [Справка](../../docs/core_catalog/bindings/bundles_extra_cute_sync.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/os.lm2#L12928) | Нативные атомарные операции, мьютексы, семафоры и пулы потоков для низкоуровневой интеграции. |
| gb | [Справка](../../docs/core_catalog/bindings/bundles_extra_gb.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/os.lm2#L13691) | Память, строки, контейнеры, файлы и системные службы. |
| Apache APR | [Справка](../../docs/core_catalog/bindings/platform_extra_apr.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/os.lm2#L10259) | Apache Portable Runtime предоставляет пулы, коллекции и абстракции операционной системы. |
| Apache APR-util | [Справка](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/os.lm2#L12489) | Дополнительные службы APR: кодирование, контейнеры, XML и доступ к данным. |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/os.lm2#L14638) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |
| TinyCThread | [Справка](../../docs/core_catalog/bindings/systems_tinycthread.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/os.lm2#L15869) | Системные потоки, мьютексы, переменные условия и локальные данные потоков. |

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

- [`os\thread\CleanupTLS`](../../docs/core_catalog/bindings/os.lm2#L16333) — Очистить все локальные данные TLS этого потока.
- [`os\thread\GetTLS`](../../docs/core_catalog/bindings/os.lm2#L16362) — Получить значение текущего потока по идентификатору локального хранилища.
- [`os\thread\SetTLS`](../../docs/core_catalog/bindings/os.lm2#L16379) — Задать значение текущего потока по идентификатору локального хранилища.
- [`os\thread\threadkey_data_get`](../../docs/core_catalog/bindings/os.lm2#L16645)
- [`os\thread\threadkey_data_set`](../../docs/core_catalog/bindings/os.lm2#L16646)
- [`os\thread\threadkey_private_create`](../../docs/core_catalog/bindings/os.lm2#L16647)
- [`os\thread\threadkey_private_delete`](../../docs/core_catalog/bindings/os.lm2#L16648)
- [`os\thread\threadkey_private_get`](../../docs/core_catalog/bindings/os.lm2#L16649)
- [`os\thread\threadkey_private_set`](../../docs/core_catalog/bindings/os.lm2#L16650)
- [`os\thread\tss_create`](../../docs/core_catalog/bindings/os.lm2#L16651) — Создать локальное хранилище потока.
- [`os\thread\tss_delete`](../../docs/core_catalog/bindings/os.lm2#L16652) — Удалить локальное хранилище потока.
- [`os\thread\tss_get`](../../docs/core_catalog/bindings/os.lm2#L16653) — Получить значение из локального хранилища потока.
- [`os\thread\tss_set`](../../docs/core_catalog/bindings/os.lm2#L16654) — Задать значение в локальном хранилище потока.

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

- [`os\thread\CreateThread`](../../docs/core_catalog/bindings/os.lm2#L16344) — Создать новый поток со стеком размера по умолчанию.
- [`os\thread\CreateThreadRuntime`](../../docs/core_catalog/bindings/os.lm2#L16345) — Предоставить точку входа для `SDL_CreateThread`.
- [`os\thread\CreateThreadWithProperties`](../../docs/core_catalog/bindings/os.lm2#L16346) — Создать новый поток с указанными свойствами.
- [`os\thread\CreateThreadWithPropertiesRuntime`](../../docs/core_catalog/bindings/os.lm2#L16347) — Предоставить точку входа для `SDL_CreateThreadWithProperties`.
- [`os\thread\DetachThread`](../../docs/core_catalog/bindings/os.lm2#L16353) — Разрешить потоку самостоятельно освободить ресурсы при завершении.
- [`os\thread\GetCurrentThreadID`](../../docs/core_catalog/bindings/os.lm2#L16357) — Получить идентификатор текущего потока.
- [`os\thread\GetThreadID`](../../docs/core_catalog/bindings/os.lm2#L16363) — Получить идентификатор указанного потока.
- [`os\thread\GetThreadName`](../../docs/core_catalog/bindings/os.lm2#L16364) — Получить имя потока, заданное в `SDL_CreateThread()`.
- [`os\thread\GetThreadState`](../../docs/core_catalog/bindings/os.lm2#L16365) — Получить текущее состояние потока.
- [`os\thread\SetCurrentThreadPriority`](../../docs/core_catalog/bindings/os.lm2#L16377) — Задать приоритет текущего потока.
- [`os\thread\WaitThread`](../../docs/core_catalog/bindings/os.lm2#L16397) — Дождаться завершения потока.
- [`os\thread\thread_create`](../../docs/core_catalog/bindings/os.lm2#L16587) — Создать новый поток выполнения.
- [`os\thread\thread_data_get`](../../docs/core_catalog/bindings/os.lm2#L16589)
- [`os\thread\thread_data_set`](../../docs/core_catalog/bindings/os.lm2#L16590) — Задать пользовательские данные текущего потока.
- [`os\thread\thread_detach`](../../docs/core_catalog/bindings/os.lm2#L16592)
- [`os\thread\thread_exit`](../../docs/core_catalog/bindings/os.lm2#L16593) — Остановить текущий поток.
- [`os\thread\thread_join`](../../docs/core_catalog/bindings/os.lm2#L16596) — Заблокировать выполнение до завершения указанного потока.
- [`os\thread\thread_yield`](../../docs/core_catalog/bindings/os.lm2#L16639) — Заставить текущий поток уступить процессор.
- [`os\thread\threadattr_create`](../../docs/core_catalog/bindings/os.lm2#L16640) — Создать и инициализировать переменную `threadattr`.
- [`os\thread\threadattr_detach_get`](../../docs/core_catalog/bindings/os.lm2#L16641) — Получить состояние отсоединения из `threadattr`.
- [`os\thread\threadattr_detach_set`](../../docs/core_catalog/bindings/os.lm2#L16642) — Указать, создавать ли новые потоки отсоединёнными.
- [`os\thread\cute_thread_create`](../../docs/core_catalog/bindings/os.lm2#L16481)
- [`os\thread\cute_thread_detach`](../../docs/core_catalog/bindings/os.lm2#L16482) — Отсоединить поток, для которого больше не будет вызываться `cute_thread_wait`.
- [`os\thread\cute_thread_get_id`](../../docs/core_catalog/bindings/os.lm2#L16483)
- [`os\thread\cute_thread_id`](../../docs/core_catalog/bindings/os.lm2#L16484)
- [`os\thread\cute_thread_wait`](../../docs/core_catalog/bindings/os.lm2#L16485) — Дождаться завершения потока, если он ещё работает, и вернуть код его завершения.
- [`os\thread\thread_current_id`](../../docs/core_catalog/bindings/os.lm2#L16588)
- [`os\thread\thread_destroy`](../../docs/core_catalog/bindings/os.lm2#L16591)
- [`os\thread\thread_init`](../../docs/core_catalog/bindings/os.lm2#L16594)
- [`os\thread\thread_is_running`](../../docs/core_catalog/bindings/os.lm2#L16595)
- [`os\thread\gb\thread_join`](../../docs/core_catalog/bindings/os.lm2#L14634)
- [`os\thread\thread_set_name`](../../docs/core_catalog/bindings/os.lm2#L16636)
- [`os\thread\thread_start`](../../docs/core_catalog/bindings/os.lm2#L16637)
- [`os\thread\thread_start_with_stack`](../../docs/core_catalog/bindings/os.lm2#L16638)
- [`os\thread\thrd_create`](../../docs/core_catalog/bindings/os.lm2#L16573) — Создать новый поток.
- [`os\thread\thrd_current`](../../docs/core_catalog/bindings/os.lm2#L16574) — Определить вызывающий поток.
- [`os\thread\thrd_detach`](../../docs/core_catalog/bindings/os.lm2#L16575)
- [`os\thread\thrd_equal`](../../docs/core_catalog/bindings/os.lm2#L16576) — Сравнить два идентификатора потоков.
- [`os\thread\thrd_exit`](../../docs/core_catalog/bindings/os.lm2#L16577) — Завершить выполнение вызывающего потока.
- [`os\thread\thrd_join`](../../docs/core_catalog/bindings/os.lm2#L16578) — Дождаться завершения потока.

<a id="example-capi_dd46ba538bf8ad27"></a>
#### Пример: `os\thread\thrd_equal`

Сравнение идентификаторов двух разных живых потоков или потоков, всё ещё допускающих join.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: os\thread\tinycthread\prepared\thrd_equal(request := activeRequest)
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

[Пример на LMX](../../docs/core_catalog/bindings/systems_tinycthread.help.lmx#L51) · [Тест на LMX](../../docs/core_catalog/bindings/systems_tinycthread.help.lmx#L67)


### Сигналы и их обработчики

Сигнал можно направить обработчику или изменить его блокировку в текущем контексте.

`signal_handler` — callback, которому APR передаёт номер полученного сигнала для обработки в выделенном потоке.

- [`os\thread\setup_signal_thread`](../../docs/core_catalog/bindings/os.lm2#L16560) — Настроить процесс на обработку всех сигналов одним потоком.
- [`os\thread\signal_thread`](../../docs/core_catalog/bindings/os.lm2#L16565)

### Однократная подготовка

Эти операции согласуют выполнение общей подготовки между участниками.

`control` — состояние однократной инициализации, разделяемый вызывающими потоками; `func` выполняется один раз. `apr_thread_once_init` создаёт `control` в pool `p`.

- [`os\thread\thread_once`](../../docs/core_catalog/bindings/os.lm2#L16603) — Выполнить указанную функцию один раз независимо от числа вызывающих потоков.
- [`os\thread\thread_once_init`](../../docs/core_catalog/bindings/os.lm2#L16604) — Инициализировать управляющую переменную для `apr_thread_once`.

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

`attr` — атрибуты потока; `guardsize` задаёт защитную область, `stacksize` — размер стека. Оба размера задаются в байтах.

- [`os\thread\threadattr_guardsize_set`](../../docs/core_catalog/bindings/os.lm2#L16643) — Задать размер защитной области стека новых потоков.
- [`os\thread\threadattr_stacksize_set`](../../docs/core_catalog/bindings/os.lm2#L16644) — Задать размер стека новых потоков.

### Таймеры и время

Таймер планирует обработку после заданного интервала; запросы времени помогают определить следующий шаг.

`time_point` задаёт длительность ожидания как `timespec`: секунды и наносекунды; `remaining` принимает неиспользованный остаток при прерывании. `thrd_yield` вызывается без аргументов.

- [`os\thread\thrd_sleep`](../../docs/core_catalog/bindings/os.lm2#L16579) — Приостановить вызывающий поток.
- [`os\thread\thrd_yield`](../../docs/core_catalog/bindings/os.lm2#L16580) — Уступить выполнение другому потоку.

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

- [`os\thread\CreateMutex`](../../docs/core_catalog/bindings/os.lm2#L16339) — Создать mutex.
- [`os\thread\CreateRWLock`](../../docs/core_catalog/bindings/os.lm2#L16342) — Создать новую блокировку чтения и записи.
- [`os\thread\global_mutex_child_init`](../../docs/core_catalog/bindings/os.lm2#L16495) — Повторно открыть mutex в дочернем процессе.
- [`os\thread\global_mutex_create`](../../docs/core_catalog/bindings/os.lm2#L16496) — Создать и инициализировать mutex для синхронизации процессов и потоков.
- [`os\thread\cute_mutex_create`](../../docs/core_catalog/bindings/os.lm2#L16468) — Создать незахваченный mutex.
- [`os\thread\mutex_init`](../../docs/core_catalog/bindings/os.lm2#L16512)
- [`os\thread\thread_mutex_create`](../../docs/core_catalog/bindings/os.lm2#L16597) — Создать и инициализировать mutex для синхронизации потоков.
- [`os\thread\thread_rwlock_create`](../../docs/core_catalog/bindings/os.lm2#L16629) — Создать и инициализировать блокировку чтения и записи для синхронизации потоков.
- [`os\thread\mtx_init`](../../docs/core_catalog/bindings/os.lm2#L16506) — Создать объект mutex.
- [`os\thread\cute_rw_lock_create`](../../docs/core_catalog/bindings/os.lm2#L16473) — Создать незахваченную блокировку чтения и записи.

#### Завершение и освобождение

`mutex`, `rwlock`, `m`, `mtx` или `rw` выбирает созданный объект синхронизации для destroy. Используйте destroy из того же API, что и create/init.

- [`os\thread\DestroyMutex`](../../docs/core_catalog/bindings/os.lm2#L16349) — Уничтожить mutex, созданный через `SDL_CreateMutex()`.
- [`os\thread\DestroyRWLock`](../../docs/core_catalog/bindings/os.lm2#L16351) — Уничтожить блокировку чтения и записи, созданную через `SDL_CreateRWLock()`.
- [`os\thread\global_mutex_destroy`](../../docs/core_catalog/bindings/os.lm2#L16497) — Уничтожить mutex и освободить связанную память.
- [`os\thread\cute_mutex_destroy`](../../docs/core_catalog/bindings/os.lm2#L16469)
- [`os\thread\mutex_destroy`](../../docs/core_catalog/bindings/os.lm2#L16511)
- [`os\thread\thread_mutex_destroy`](../../docs/core_catalog/bindings/os.lm2#L16598) — Уничтожить mutex и освободить связанную память.
- [`os\thread\thread_rwlock_destroy`](../../docs/core_catalog/bindings/os.lm2#L16630) — Уничтожить блокировку чтения и записи и освободить связанную память.
- [`os\thread\mtx_destroy`](../../docs/core_catalog/bindings/os.lm2#L16505) — Освободить все ресурсы указанного mutex.
- [`os\thread\cute_rw_lock_destroy`](../../docs/core_catalog/bindings/os.lm2#L16474) — Уничтожить внутренние семафоры и mutex.

#### Операции над рабочим состоянием

| Аргументы | Назначение и применение |
| --- | --- |
| `mutex`, `rwlock`, `lock`, `m`, `mtx`, `rw` | Объект `mutex`/`rwlock`/spinlock задаёт синхронизируемое место; `lock`/trylock/unlock выбирает действие, read/write — вид `rwlock`. |
| `timeout`, `ts` | APR timedlock принимает относительный `timeout` в микросекундах; `mtx_timedlock` — абсолютный UTC срок в timespec. |
| `a`, `time_out` | GB atomic spin `lock` использует atomic `a`; `time_out` ограничивает число попыток, отрицательное значение оставляет ожидание без такого предела. |

- [`os\thread\LockMutex`](../../docs/core_catalog/bindings/os.lm2#L16367)
- [`os\thread\LockRWLockForReading`](../../docs/core_catalog/bindings/os.lm2#L16368) — Захватить блокировку чтения и записи для операций чтения.
- [`os\thread\LockRWLockForWriting`](../../docs/core_catalog/bindings/os.lm2#L16369) — Захватить блокировку чтения и записи для операций записи.
- [`os\thread\LockSpinlock`](../../docs/core_catalog/bindings/os.lm2#L16370) — Захватить спин-блокировку, установив ненулевое значение.
- [`os\thread\TryLockMutex`](../../docs/core_catalog/bindings/os.lm2#L16384) — Попытаться захватить mutex без ожидания.
- [`os\thread\TryLockRWLockForReading`](../../docs/core_catalog/bindings/os.lm2#L16385) — Попытаться захватить блокировку чтения и записи для чтения без ожидания.
- [`os\thread\TryLockRWLockForWriting`](../../docs/core_catalog/bindings/os.lm2#L16386) — Попытаться захватить блокировку чтения и записи для записи без ожидания.
- [`os\thread\TryLockSpinlock`](../../docs/core_catalog/bindings/os.lm2#L16387) — Попытаться захватить спин-блокировку, установив ненулевое значение.
- [`os\thread\UnlockMutex`](../../docs/core_catalog/bindings/os.lm2#L16389)
- [`os\thread\UnlockRWLock`](../../docs/core_catalog/bindings/os.lm2#L16390) — Освободить блокировку чтения и записи.
- [`os\thread\UnlockSpinlock`](../../docs/core_catalog/bindings/os.lm2#L16391) — Освободить спин-блокировку, установив 0.
- [`os\thread\global_mutex_lock`](../../docs/core_catalog/bindings/os.lm2#L16498) — Захватить указанный mutex.
- [`os\thread\global_mutex_lockfile`](../../docs/core_catalog/bindings/os.lm2#L16499)
- [`os\thread\global_mutex_mech`](../../docs/core_catalog/bindings/os.lm2#L16500) — Получить механизм mutex, используемый в его `apr_proc_mutex_t`.
- [`os\thread\global_mutex_timedlock`](../../docs/core_catalog/bindings/os.lm2#L16502) — Попытаться захватить указанный mutex до истечения тайм-аута.
- [`os\thread\global_mutex_trylock`](../../docs/core_catalog/bindings/os.lm2#L16503) — Попытаться захватить указанный mutex.
- [`os\thread\global_mutex_unlock`](../../docs/core_catalog/bindings/os.lm2#L16504) — Освободить указанный mutex.
- [`os\thread\mutex_lock`](../../docs/core_catalog/bindings/os.lm2#L16513)
- [`os\thread\mutex_try_lock`](../../docs/core_catalog/bindings/os.lm2#L16514)
- [`os\thread\mutex_unlock`](../../docs/core_catalog/bindings/os.lm2#L16515)
- [`os\thread\thread_mutex_lock`](../../docs/core_catalog/bindings/os.lm2#L16599) — Захватить указанный mutex.
- [`os\thread\thread_mutex_timedlock`](../../docs/core_catalog/bindings/os.lm2#L16600) — Попытаться захватить указанный mutex до истечения тайм-аута.
- [`os\thread\thread_mutex_trylock`](../../docs/core_catalog/bindings/os.lm2#L16601) — Попытаться захватить указанный mutex.
- [`os\thread\thread_mutex_unlock`](../../docs/core_catalog/bindings/os.lm2#L16602) — Освободить указанный mutex.
- [`os\thread\thread_rwlock_rdlock`](../../docs/core_catalog/bindings/os.lm2#L16631) — Захватить блокировку чтения с совместным доступом.
- [`os\thread\thread_rwlock_tryrdlock`](../../docs/core_catalog/bindings/os.lm2#L16632) — Попытаться захватить блокировку чтения с совместным доступом.
- [`os\thread\thread_rwlock_trywrlock`](../../docs/core_catalog/bindings/os.lm2#L16633) — Попытаться захватить блокировку записи с исключительным доступом.
- [`os\thread\thread_rwlock_unlock`](../../docs/core_catalog/bindings/os.lm2#L16634) — Освободить блокировку чтения или записи, удерживаемую вызывающим потоком.
- [`os\thread\thread_rwlock_wrlock`](../../docs/core_catalog/bindings/os.lm2#L16635) — Захватить блокировку записи с исключительным доступом.
- [`os\thread\mtx_lock`](../../docs/core_catalog/bindings/os.lm2#L16507) — Захватить указанный mutex.
- [`os\thread\mtx_timedlock`](../../docs/core_catalog/bindings/os.lm2#L16508)
- [`os\thread\mtx_trylock`](../../docs/core_catalog/bindings/os.lm2#L16509) — Попытаться захватить указанный mutex.
- [`os\thread\mtx_unlock`](../../docs/core_catalog/bindings/os.lm2#L16510) — Освободить указанный mutex.
- [`os\thread\atomic32_spin_lock`](../../docs/core_catalog/bindings/os.lm2#L16404)
- [`os\thread\atomic32_spin_unlock`](../../docs/core_catalog/bindings/os.lm2#L16405)
- [`os\thread\atomic64_spin_lock`](../../docs/core_catalog/bindings/os.lm2#L16414)
- [`os\thread\atomic64_spin_unlock`](../../docs/core_catalog/bindings/os.lm2#L16415)
- [`os\thread\atomic_ptr_spin_lock`](../../docs/core_catalog/bindings/os.lm2#L16434)
- [`os\thread\atomic_ptr_spin_unlock`](../../docs/core_catalog/bindings/os.lm2#L16435)
- [`os\thread\cute_lock`](../../docs/core_catalog/bindings/os.lm2#L16467)
- [`os\thread\cute_read_lock`](../../docs/core_catalog/bindings/os.lm2#L16471)
- [`os\thread\cute_read_unlock`](../../docs/core_catalog/bindings/os.lm2#L16472) — Освободить блокировку, полученную одним вызовом `cute_read_lock`.
- [`os\thread\cute_trylock`](../../docs/core_catalog/bindings/os.lm2#L16491) — Попытаться захватить mutex без ожидания.
- [`os\thread\cute_unlock`](../../docs/core_catalog/bindings/os.lm2#L16492)
- [`os\thread\cute_write_lock`](../../docs/core_catalog/bindings/os.lm2#L16493)
- [`os\thread\cute_write_unlock`](../../docs/core_catalog/bindings/os.lm2#L16494) — Освободить блокировку, полученную одним вызовом `cute_write_lock`.

#### Чтение состояния и параметров

`mutex` — APR global `mutex`; результат сообщает имя используемого механизма.

- [`os\thread\global_mutex_name`](../../docs/core_catalog/bindings/os.lm2#L16501) — Получить имя механизма mutex, используемого в его `apr_proc_mutex_t`.

### Однократная подготовка

Эти операции согласуют выполнение общей подготовки между участниками.

`state` — SDL_InitState, разделяемый между потоками. ShouldInit/ShouldQuit выбирает поток для перехода; SetInitialized записывает итог в соответствии с `initialized`.

- [`os\thread\SetInitialized`](../../docs/core_catalog/bindings/os.lm2#L16378) — Завершить переход состояния инициализации.
- [`os\thread\ShouldInit`](../../docs/core_catalog/bindings/os.lm2#L16380)
- [`os\thread\ShouldQuit`](../../docs/core_catalog/bindings/os.lm2#L16381)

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

- [`os\thread\cute_semaphore_create`](../../docs/core_catalog/bindings/os.lm2#L16475) — Создать семафор с начальным значением `initial_count`.
- [`os\thread\cute_semaphore_destroy`](../../docs/core_catalog/bindings/os.lm2#L16476)
- [`os\thread\cute_semaphore_post`](../../docs/core_catalog/bindings/os.lm2#L16477) — Атомарно увеличить значение семафора и разбудить спящий поток.
- [`os\thread\cute_semaphore_try`](../../docs/core_catalog/bindings/os.lm2#L16478) — Выполнить неблокирующий вариант `cute_semaphore_wait`.
- [`os\thread\cute_semaphore_value`](../../docs/core_catalog/bindings/os.lm2#L16479)
- [`os\thread\cute_semaphore_wait`](../../docs/core_catalog/bindings/os.lm2#L16480) — Приостановить вызывающий поток, если значение семафора не положительно.
- [`os\thread\semaphore_destroy`](../../docs/core_catalog/bindings/os.lm2#L16555)
- [`os\thread\semaphore_init`](../../docs/core_catalog/bindings/os.lm2#L16556)
- [`os\thread\semaphore_post`](../../docs/core_catalog/bindings/os.lm2#L16557)
- [`os\thread\semaphore_release`](../../docs/core_catalog/bindings/os.lm2#L16558)
- [`os\thread\semaphore_wait`](../../docs/core_catalog/bindings/os.lm2#L16559)
- [`os\thread\CreateSemaphore`](../../docs/core_catalog/bindings/os.lm2#L16343)
- [`os\thread\DestroySemaphore`](../../docs/core_catalog/bindings/os.lm2#L16352)
- [`os\thread\GetSemaphoreValue`](../../docs/core_catalog/bindings/os.lm2#L16361) — Получить текущее значение семафора.
- [`os\thread\SignalSemaphore`](../../docs/core_catalog/bindings/os.lm2#L16383) — Атомарно увеличить значение семафора и разбудить ожидающие потоки.
- [`os\thread\TryWaitSemaphore`](../../docs/core_catalog/bindings/os.lm2#L16388) — Проверить, положительно ли значение семафора, и уменьшить его, если да.
- [`os\thread\WaitSemaphore`](../../docs/core_catalog/bindings/os.lm2#L16395) — Дождаться положительного значения семафора и уменьшить его.
- [`os\thread\WaitSemaphoreTimeout`](../../docs/core_catalog/bindings/os.lm2#L16396) — Дождаться положительного значения семафора и уменьшить его.

### Условные переменные

Ожидание связано с mutex и проверяемым условием; сигнал будит ожидающие потоки.

| Аргументы | Назначение и применение |
| --- | --- |
| `cond`, `cv`, `mutex`, `mtx` | Условная переменная связана с проверяемым состоянием под `mutex`. Wait вызывается с захваченным `mutex`, освобождает его на время ожидания и захватывает снова перед возвратом. |
| `timeout`, `timeoutMS`, `ts`, `pool` | APR `timeout` — относительные микросекунды; SDL `timeoutMS` — миллисекунды (-1 без предела); `cnd_timedwait` `ts` — абсолютный UTC срок. `pool` владеет условной переменной APR. |

- [`os\thread\thread_cond_broadcast`](../../docs/core_catalog/bindings/os.lm2#L16581) — Подать сигнал всем потокам, ожидающим указанную условную переменную.
- [`os\thread\thread_cond_create`](../../docs/core_catalog/bindings/os.lm2#L16582) — Создать и инициализировать условную переменную для уведомления и планирования потоков одного процесса.
- [`os\thread\thread_cond_destroy`](../../docs/core_catalog/bindings/os.lm2#L16583) — Уничтожить условную переменную и освободить связанную память.
- [`os\thread\thread_cond_signal`](../../docs/core_catalog/bindings/os.lm2#L16584) — Разбудить один поток, ожидающий указанную условную переменную, если такой поток есть.
- [`os\thread\thread_cond_timedwait`](../../docs/core_catalog/bindings/os.lm2#L16585) — Приостановить вызывающий поток до сигнала пробуждения или истечения тайм-аута.
- [`os\thread\thread_cond_wait`](../../docs/core_catalog/bindings/os.lm2#L16586) — Приостановить вызывающий поток до сигнала пробуждения.
- [`os\thread\cnd_broadcast`](../../docs/core_catalog/bindings/os.lm2#L16447) — Разбудить все потоки, ожидающие условную переменную.
- [`os\thread\cnd_destroy`](../../docs/core_catalog/bindings/os.lm2#L16448) — Освободить все ресурсы указанной условной переменной.
- [`os\thread\cnd_init`](../../docs/core_catalog/bindings/os.lm2#L16449) — Создать объект условной переменной.
- [`os\thread\cnd_signal`](../../docs/core_catalog/bindings/os.lm2#L16450) — Подать сигнал условной переменной.
- [`os\thread\cnd_timedwait`](../../docs/core_catalog/bindings/os.lm2#L16451) — Дождаться сигнала условной переменной.
- [`os\thread\cnd_wait`](../../docs/core_catalog/bindings/os.lm2#L16452) — Дождаться сигнала условной переменной.
- [`os\thread\BroadcastCondition`](../../docs/core_catalog/bindings/os.lm2#L16331) — Разбудить все потоки, ожидающие условную переменную.
- [`os\thread\CreateCondition`](../../docs/core_catalog/bindings/os.lm2#L16338) — Создать условную переменную.
- [`os\thread\DestroyCondition`](../../docs/core_catalog/bindings/os.lm2#L16348) — Уничтожить условную переменную.
- [`os\thread\SignalCondition`](../../docs/core_catalog/bindings/os.lm2#L16382) — Разбудить один поток, ожидающий условную переменную.
- [`os\thread\WaitCondition`](../../docs/core_catalog/bindings/os.lm2#L16392) — Дождаться сигнала условной переменной.
- [`os\thread\WaitConditionTimeout`](../../docs/core_catalog/bindings/os.lm2#L16393) — Дождаться сигнала условной переменной или истечения заданного времени.
- [`os\thread\cute_cv_wait`](../../docs/core_catalog/bindings/os.lm2#L16464) — Перевести поток в ожидание условной переменной.
- [`os\thread\cute_cv_create`](../../docs/core_catalog/bindings/os.lm2#L16462) — Создать условную переменную для приостановки и пробуждения потоков.
- [`os\thread\cute_cv_destroy`](../../docs/core_catalog/bindings/os.lm2#L16463)
- [`os\thread\cute_cv_wake_all`](../../docs/core_catalog/bindings/os.lm2#L16465) — Разбудить все спящие потоки, ожидающие условную переменную.
- [`os\thread\cute_cv_wake_one`](../../docs/core_catalog/bindings/os.lm2#L16466) — Разбудить один поток, ожидающий условную переменную.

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

- [`os\thread\AddAtomicInt`](../../docs/core_catalog/bindings/os.lm2#L16329) — Прибавить значение к атомарной переменной.
- [`os\thread\AddAtomicU32`](../../docs/core_catalog/bindings/os.lm2#L16330) — Прибавить значение к атомарной переменной.
- [`os\thread\CompareAndSwapAtomicInt`](../../docs/core_catalog/bindings/os.lm2#L16334) — Заменить атомарную переменную новым значением, если текущее равно указанному старому.
- [`os\thread\CompareAndSwapAtomicPointer`](../../docs/core_catalog/bindings/os.lm2#L16335) — Заменить значение указателя новым, если текущее равно указанному старому.
- [`os\thread\CompareAndSwapAtomicU32`](../../docs/core_catalog/bindings/os.lm2#L16336) — Заменить атомарную переменную новым значением, если текущее равно указанному старому.
- [`os\thread\GetAtomicInt`](../../docs/core_catalog/bindings/os.lm2#L16354) — Получить значение атомарной переменной.
- [`os\thread\GetAtomicPointer`](../../docs/core_catalog/bindings/os.lm2#L16355) — Атомарно прочитать значение указателя.
- [`os\thread\GetAtomicU32`](../../docs/core_catalog/bindings/os.lm2#L16356) — Получить значение атомарной переменной.
- [`os\thread\SetAtomicInt`](../../docs/core_catalog/bindings/os.lm2#L16374) — Задать значение атомарной переменной.
- [`os\thread\SetAtomicPointer`](../../docs/core_catalog/bindings/os.lm2#L16375) — Атомарно задать значение указателя.
- [`os\thread\SetAtomicU32`](../../docs/core_catalog/bindings/os.lm2#L16376) — Задать значение атомарной переменной.
- [`os\thread\atomic_add32`](../../docs/core_catalog/bindings/os.lm2#L16418) — Атомарно прибавить `val` к `apr_uint32_t`.
- [`os\thread\atomic_add64`](../../docs/core_catalog/bindings/os.lm2#L16419) — Атомарно прибавить `val` к `apr_uint64_t`.
- [`os\thread\atomic_cas32`](../../docs/core_catalog/bindings/os.lm2#L16420) — Сравнить значение `apr_uint32_t` с `cmp`.
- [`os\thread\atomic_cas64`](../../docs/core_catalog/bindings/os.lm2#L16421) — Сравнить значение `apr_uint64_t` с `cmp`.
- [`os\thread\atomic_casptr`](../../docs/core_catalog/bindings/os.lm2#L16422) — Сравнить значение указателя с `cmp`.
- [`os\thread\atomic_dec32`](../../docs/core_catalog/bindings/os.lm2#L16423) — Атомарно уменьшить `apr_uint32_t` на 1.
- [`os\thread\atomic_dec64`](../../docs/core_catalog/bindings/os.lm2#L16424) — Атомарно уменьшить `apr_uint64_t` на 1.
- [`os\thread\atomic_inc32`](../../docs/core_catalog/bindings/os.lm2#L16425) — Атомарно увеличить `apr_uint32_t` на 1.
- [`os\thread\atomic_inc64`](../../docs/core_catalog/bindings/os.lm2#L16426) — Атомарно увеличить `apr_uint64_t` на 1.
- [`os\thread\atomic_init`](../../docs/core_catalog/bindings/os.lm2#L16427) — Инициализировать внутренние структуры атомарных операций на платформах, где это необходимо.
- [`os\thread\atomic_read32`](../../docs/core_catalog/bindings/os.lm2#L16438) — Атомарно прочитать `apr_uint32_t` из памяти.
- [`os\thread\atomic_read64`](../../docs/core_catalog/bindings/os.lm2#L16439) — Атомарно прочитать `apr_uint64_t` из памяти.
- [`os\thread\atomic_set32`](../../docs/core_catalog/bindings/os.lm2#L16440) — Атомарно записать `apr_uint32_t` в память.
- [`os\thread\atomic_set64`](../../docs/core_catalog/bindings/os.lm2#L16441) — Атомарно записать `apr_uint64_t` в память.
- [`os\thread\atomic_sub32`](../../docs/core_catalog/bindings/os.lm2#L16442) — Атомарно вычесть `val` из `apr_uint32_t`.
- [`os\thread\atomic_sub64`](../../docs/core_catalog/bindings/os.lm2#L16443) — Атомарно вычесть `val` из `apr_uint64_t`.
- [`os\thread\atomic_xchg32`](../../docs/core_catalog/bindings/os.lm2#L16444) — Обменять значение `apr_uint32_t` с `val`.
- [`os\thread\atomic_xchg64`](../../docs/core_catalog/bindings/os.lm2#L16445) — Обменять значение `apr_uint64_t` с `val`.
- [`os\thread\atomic_xchgptr`](../../docs/core_catalog/bindings/os.lm2#L16446) — Обменять два значения указателей.
- [`os\thread\cute_atomic_add`](../../docs/core_catalog/bindings/os.lm2#L16453) — Атомарно прибавить `addend` к `atomic` и вернуть прежнее значение `atomic`.
- [`os\thread\cute_atomic_cas`](../../docs/core_catalog/bindings/os.lm2#L16454) — Атомарно заменить `atomic` на `value`, если `atomic` равно `expected`.
- [`os\thread\cute_atomic_get`](../../docs/core_catalog/bindings/os.lm2#L16455) — Атомарно прочитать значение `atomic`.
- [`os\thread\cute_atomic_ptr_cas`](../../docs/core_catalog/bindings/os.lm2#L16456) — Атомарно заменить `atomic` на `value`, если `atomic` равно `expected`.
- [`os\thread\cute_atomic_ptr_get`](../../docs/core_catalog/bindings/os.lm2#L16457) — Атомарно прочитать значение `atomic`.
- [`os\thread\cute_atomic_ptr_set`](../../docs/core_catalog/bindings/os.lm2#L16458) — Атомарно записать `value` в `atomic` и вернуть прежнее значение `atomic`.
- [`os\thread\cute_atomic_set`](../../docs/core_catalog/bindings/os.lm2#L16459) — Атомарно записать `value` в `atomic` и вернуть прежнее значение `atomic`.
- [`os\thread\atomic32_compare_exchange`](../../docs/core_catalog/bindings/os.lm2#L16398)
- [`os\thread\atomic32_exchanged`](../../docs/core_catalog/bindings/os.lm2#L16399)
- [`os\thread\atomic32_fetch_add`](../../docs/core_catalog/bindings/os.lm2#L16400)
- [`os\thread\atomic32_fetch_and`](../../docs/core_catalog/bindings/os.lm2#L16401)
- [`os\thread\atomic32_fetch_or`](../../docs/core_catalog/bindings/os.lm2#L16402)
- [`os\thread\atomic32_load`](../../docs/core_catalog/bindings/os.lm2#L16403)
- [`os\thread\atomic32_store`](../../docs/core_catalog/bindings/os.lm2#L16406)
- [`os\thread\atomic32_try_acquire_lock`](../../docs/core_catalog/bindings/os.lm2#L16407)
- [`os\thread\atomic64_compare_exchange`](../../docs/core_catalog/bindings/os.lm2#L16408)
- [`os\thread\atomic64_exchanged`](../../docs/core_catalog/bindings/os.lm2#L16409)
- [`os\thread\atomic64_fetch_add`](../../docs/core_catalog/bindings/os.lm2#L16410)
- [`os\thread\atomic64_fetch_and`](../../docs/core_catalog/bindings/os.lm2#L16411)
- [`os\thread\atomic64_fetch_or`](../../docs/core_catalog/bindings/os.lm2#L16412)
- [`os\thread\atomic64_load`](../../docs/core_catalog/bindings/os.lm2#L16413)
- [`os\thread\atomic64_store`](../../docs/core_catalog/bindings/os.lm2#L16416)
- [`os\thread\atomic64_try_acquire_lock`](../../docs/core_catalog/bindings/os.lm2#L16417)
- [`os\thread\atomic_ptr_compare_exchange`](../../docs/core_catalog/bindings/os.lm2#L16428)
- [`os\thread\atomic_ptr_exchanged`](../../docs/core_catalog/bindings/os.lm2#L16429)
- [`os\thread\atomic_ptr_fetch_add`](../../docs/core_catalog/bindings/os.lm2#L16430)
- [`os\thread\atomic_ptr_fetch_and`](../../docs/core_catalog/bindings/os.lm2#L16431)
- [`os\thread\atomic_ptr_fetch_or`](../../docs/core_catalog/bindings/os.lm2#L16432)
- [`os\thread\atomic_ptr_load`](../../docs/core_catalog/bindings/os.lm2#L16433)
- [`os\thread\atomic_ptr_store`](../../docs/core_catalog/bindings/os.lm2#L16436)
- [`os\thread\atomic_ptr_try_acquire_lock`](../../docs/core_catalog/bindings/os.lm2#L16437)

<a id="example-capi_1485a27592554898"></a>
#### Пример: `os\thread\cute_atomic_get`

Чтение изолированного атомарного целого, инициализированного значением 42.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: os\thread\cute_sync\prepared\cute_atomic_get(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `atomic` | Корректно выровненный `cute_atomic_int_t`, установленный в 42 через `cute_atomic_set`. Во время проверки другие потоки его не меняют. |

Условия примера:

- Используйте выбранную платформенную реализацию атомарных операций. Эта проверка значения не запускает потоки и не захватывает блокировки.

В проверке примера ожидается: `42`.

[Пример на LMX](../../docs/core_catalog/bindings/bundles_extra_cute_sync.help.lmx#L46) · [Тест на LMX](../../docs/core_catalog/bindings/bundles_extra_cute_sync.help.lmx#L62)


### Барьеры памяти и синхронизации

Барьеры задают порядок наблюдения операций или согласуют продвижение участников по своему контракту.

Явных аргументов нет. Барьеры компилятора и барьеры acquire/release задают соответствующее упорядочивание доступа к памяти; CPU pause служит инструкцией ожидания в цикле активного ожидания.

- [`os\thread\CPUPauseInstruction`](../../docs/core_catalog/bindings/os.lm2#L16332)
- [`os\thread\CompilerBarrier`](../../docs/core_catalog/bindings/os.lm2#L16337)
- [`os\thread\MemoryBarrierAcquireFunction`](../../docs/core_catalog/bindings/os.lm2#L16371) — Установить барьер памяти `acquire` вызовом функции.
- [`os\thread\MemoryBarrierReleaseFunction`](../../docs/core_catalog/bindings/os.lm2#L16372) — Установить барьер памяти `release` вызовом функции.

<a id="purpose-workers"></a>
## Рабочие очереди и пулы

Очередь сохраняет задания, а рабочие потоки извлекают и выполняют их.

### Согласование этапов работы

Объект синхронизации учитывает участников и завершение текущего этапа.

`s` — gbSync, координирующий достижение этапа потоками; `count` задаёт число участников, после которого этап считается достигнутым.

- [`os\thread\sync_reach_and_wait`](../../docs/core_catalog/bindings/os.lm2#L16570)
- [`os\thread\sync_destroy`](../../docs/core_catalog/bindings/os.lm2#L16567)
- [`os\thread\sync_init`](../../docs/core_catalog/bindings/os.lm2#L16568)
- [`os\thread\sync_reach`](../../docs/core_catalog/bindings/os.lm2#L16569)
- [`os\thread\sync_release`](../../docs/core_catalog/bindings/os.lm2#L16571)
- [`os\thread\sync_set_target`](../../docs/core_catalog/bindings/os.lm2#L16572)

### Очереди работ

Работа помещается в очередь и выполняется рабочими потоками; завершение согласуется с оставшимися заданиями.

| Аргументы | Назначение и применение |
| --- | --- |
| `me`, `pool`, `init_threads`, `max_threads`, `thread_count`, `cnt`, `mem_ctx` | `pool` выбирает очередь работ; init/max/`thread_count` задают число рабочих потоков, APR `pool` или `mem_ctx` — хранение объекта. |
| `func`, `param`, `priority`, `owner`, `time` | Задание — callback `func` с `param`; `priority` задаёт порядок, `owner` помечает задания для групповой отмены. APR schedule `time` — задержка в микросекундах. |
| `timeout`, `thd`, `val` | APR `timeout` — время ожидания свободного потока в микросекундах. `thd` выбирает поток для запроса владельца задания, который записывается через `owner`. `val` — порог числа заданий, после которого создаётся дополнительный рабочий поток. |

- [`os\thread\thread_pool_busy_count`](../../docs/core_catalog/bindings/os.lm2#L16605) — Получить текущее число занятых потоков.
- [`os\thread\thread_pool_create`](../../docs/core_catalog/bindings/os.lm2#L16606) — Создать пул потоков.
- [`os\thread\thread_pool_destroy`](../../docs/core_catalog/bindings/os.lm2#L16607) — Уничтожить пул потоков и остановить все его потоки.
- [`os\thread\thread_pool_idle_count`](../../docs/core_catalog/bindings/os.lm2#L16608) — Получить текущее число простаивающих потоков.
- [`os\thread\thread_pool_idle_max_get`](../../docs/core_catalog/bindings/os.lm2#L16609) — Получить максимальное число простаивающих потоков.
- [`os\thread\thread_pool_idle_max_set`](../../docs/core_catalog/bindings/os.lm2#L16610) — Задать максимальное число простаивающих потоков.
- [`os\thread\thread_pool_idle_wait_get`](../../docs/core_catalog/bindings/os.lm2#L16611) — Получить максимальное время ожидания в микросекундах для простаивающего потока сверх установленного лимита.
- [`os\thread\thread_pool_idle_wait_set`](../../docs/core_catalog/bindings/os.lm2#L16612) — Задать максимальное время ожидания в микросекундах для простаивающего потока сверх установленного лимита.
- [`os\thread\thread_pool_push`](../../docs/core_catalog/bindings/os.lm2#L16613) — Поместить задачу после остальных задач того же приоритета.
- [`os\thread\thread_pool_schedule`](../../docs/core_catalog/bindings/os.lm2#L16614) — Запланировать выполнение задачи после задержки.
- [`os\thread\thread_pool_scheduled_tasks_count`](../../docs/core_catalog/bindings/os.lm2#L16615) — Получить текущее число запланированных задач, ожидающих в очереди.
- [`os\thread\thread_pool_task_owner_get`](../../docs/core_catalog/bindings/os.lm2#L16616) — Получить владельца задачи, которую сейчас выполняет поток.
- [`os\thread\thread_pool_tasks_cancel`](../../docs/core_catalog/bindings/os.lm2#L16617) — Отменить задачи, отправленные владельцем.
- [`os\thread\thread_pool_tasks_count`](../../docs/core_catalog/bindings/os.lm2#L16618) — Получить текущее число задач, ожидающих в очереди.
- [`os\thread\thread_pool_tasks_high_count`](../../docs/core_catalog/bindings/os.lm2#L16619) — Получить наибольшее зафиксированное число задач, ожидающих выполнения.
- [`os\thread\thread_pool_tasks_run_count`](../../docs/core_catalog/bindings/os.lm2#L16620) — Получить число выполненных задач.
- [`os\thread\thread_pool_thread_max_get`](../../docs/core_catalog/bindings/os.lm2#L16621) — Получить максимальное число потоков.
- [`os\thread\thread_pool_thread_max_set`](../../docs/core_catalog/bindings/os.lm2#L16622) — Задать максимальное число потоков.
- [`os\thread\thread_pool_threads_count`](../../docs/core_catalog/bindings/os.lm2#L16623) — Получить текущее число потоков.
- [`os\thread\thread_pool_threads_high_count`](../../docs/core_catalog/bindings/os.lm2#L16624) — Получить наибольшее зафиксированное число потоков.
- [`os\thread\thread_pool_threads_idle_timeout_count`](../../docs/core_catalog/bindings/os.lm2#L16625) — Получить число простаивающих потоков, уничтоженных по тайм-ауту.
- [`os\thread\thread_pool_threshold_get`](../../docs/core_catalog/bindings/os.lm2#L16626) — Получить или задать порог числа задач в очереди, при котором создаётся новый поток.
- [`os\thread\thread_pool_threshold_set`](../../docs/core_catalog/bindings/os.lm2#L16627) — Получить или задать порог числа задач в очереди, при котором создаётся новый поток.
- [`os\thread\thread_pool_top`](../../docs/core_catalog/bindings/os.lm2#L16628) — Поместить задачу перед остальными задачами того же приоритета.
- [`os\thread\cute_threadpool_add_task`](../../docs/core_catalog/bindings/os.lm2#L16486)
- [`os\thread\cute_threadpool_create`](../../docs/core_catalog/bindings/os.lm2#L16487) — Создать пул из `thread_count` потоков для выполнения задач; `mem_ctx` задаёт пользовательское выделение памяти и может быть `NULL`.
- [`os\thread\cute_threadpool_destroy`](../../docs/core_catalog/bindings/os.lm2#L16488) — Освободить все ресурсы, созданные через `cute_threadpool_create`.
- [`os\thread\cute_threadpool_kick`](../../docs/core_catalog/bindings/os.lm2#L16489) — Разбудить внутренние потоки для выполнения задач и немедленно вернуться.
- [`os\thread\cute_threadpool_kick_and_wait`](../../docs/core_catalog/bindings/os.lm2#L16490) — Разбудить внутренние потоки для выполнения задач и вернуться после завершения всех задач.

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

- [`os\thread\CreateProcess`](../../docs/core_catalog/bindings/os.lm2#L16340) — Создать новый процесс.
- [`os\thread\CreateProcessWithProperties`](../../docs/core_catalog/bindings/os.lm2#L16341) — Создать новый процесс с указанными свойствами.
- [`os\thread\DestroyProcess`](../../docs/core_catalog/bindings/os.lm2#L16350) — Уничтожить ранее созданный объект процесса.
- [`os\thread\GetProcessInput`](../../docs/core_catalog/bindings/os.lm2#L16358) — Получить `SDL_IOStream` стандартного ввода процесса.
- [`os\thread\GetProcessOutput`](../../docs/core_catalog/bindings/os.lm2#L16359) — Получить `SDL_IOStream` стандартного вывода процесса.
- [`os\thread\GetProcessProperties`](../../docs/core_catalog/bindings/os.lm2#L16360) — Получить свойства процесса.
- [`os\thread\KillProcess`](../../docs/core_catalog/bindings/os.lm2#L16366)
- [`os\thread\ReadProcess`](../../docs/core_catalog/bindings/os.lm2#L16373) — Прочитать весь вывод процесса.
- [`os\thread\pool_note_subprocess`](../../docs/core_catalog/bindings/os.lm2#L16516) — Зарегистрировать процесс для принудительного завершения при уничтожении пула.
- [`os\thread\proc_create`](../../docs/core_catalog/bindings/os.lm2#L16517) — Создать новый процесс и выполнить в нём новую программу.
- [`os\thread\proc_detach`](../../docs/core_catalog/bindings/os.lm2#L16518) — Отсоединить процесс от управляющего терминала.
- [`os\thread\proc_fork`](../../docs/core_catalog/bindings/os.lm2#L16519)
- [`os\thread\proc_kill`](../../docs/core_catalog/bindings/os.lm2#L16520)
- [`os\thread\proc_other_child_alert`](../../docs/core_catalog/bindings/os.lm2#L16533) — Уведомить зарегистрированный callback обслуживания дочернего процесса о событии, обнаруженном приложением, например о завершении процесса.
- [`os\thread\proc_other_child_refresh`](../../docs/core_catalog/bindings/os.lm2#L16534) — Проверить указанный дочерний процесс и вызвать callback обслуживания с кодом его состояния.
- [`os\thread\proc_other_child_refresh_all`](../../docs/core_catalog/bindings/os.lm2#L16535) — Проверить все зарегистрированные дочерние процессы и вызвать callback обслуживания с кодом, соответствующим состоянию каждого процесса.
- [`os\thread\proc_other_child_register`](../../docs/core_catalog/bindings/os.lm2#L16536) — Зарегистрировать `other_child`: дочерний процесс с callback обслуживания.
- [`os\thread\proc_other_child_unregister`](../../docs/core_catalog/bindings/os.lm2#L16537) — Прекратить наблюдение за указанным дочерним процессом.
- [`os\thread\proc_wait`](../../docs/core_catalog/bindings/os.lm2#L16538) — Дождаться завершения дочернего процесса.
- [`os\thread\proc_wait_all_procs`](../../docs/core_catalog/bindings/os.lm2#L16539) — Дождаться завершения любого текущего дочернего процесса и вернуть сведения о нём.
- [`os\thread\procattr_addrspace_set`](../../docs/core_catalog/bindings/os.lm2#L16540) — Указать, запускать ли дочерний процесс в собственном адресном пространстве или в пространстве родителя.
- [`os\thread\procattr_child_err_set`](../../docs/core_catalog/bindings/os.lm2#L16541) — Установить `child_err` и `parent_err` в существующие значения `apr_file_t`.
- [`os\thread\procattr_child_errfn_set`](../../docs/core_catalog/bindings/os.lm2#L16542) — Задать функцию обработки ошибки APR в дочернем процессе до запуска указанной программы.
- [`os\thread\procattr_child_in_set`](../../docs/core_catalog/bindings/os.lm2#L16543) — Установить `child_in` и/или `parent_in` в существующие значения `apr_file_t`.
- [`os\thread\procattr_child_out_set`](../../docs/core_catalog/bindings/os.lm2#L16544) — Установить `child_out` и `parent_out` в существующие значения `apr_file_t`.
- [`os\thread\procattr_cmdtype_set`](../../docs/core_catalog/bindings/os.lm2#L16545) — Задать тип команды, запускаемой дочерним процессом.
- [`os\thread\procattr_create`](../../docs/core_catalog/bindings/os.lm2#L16546) — Создать и инициализировать переменную `procattr`.
- [`os\thread\procattr_detach_set`](../../docs/core_catalog/bindings/os.lm2#L16547) — Указать, запускать ли дочерний процесс в отсоединённом состоянии.
- [`os\thread\procattr_dir_set`](../../docs/core_catalog/bindings/os.lm2#L16548) — Задать рабочий каталог дочернего процесса при запуске.
- [`os\thread\procattr_error_check_set`](../../docs/core_catalog/bindings/os.lm2#L16549) — Настроить `apr_proc_create()` на передачу ошибок вызывающему коду при любой возможности, не оставляя их обнаружение дочернему процессу.
- [`os\thread\procattr_group_set`](../../docs/core_catalog/bindings/os.lm2#L16550) — Задать группу для запуска процесса.
- [`os\thread\procattr_io_set`](../../docs/core_catalog/bindings/os.lm2#L16551) — Указать, какие из `stdin`, `stdout` и `stderr` подключать к каналам при запуске дочернего процесса.
- [`os\thread\procattr_limit_set`](../../docs/core_catalog/bindings/os.lm2#L16552) — Задать ограничения использования ресурсов при запуске нового процесса.
- [`os\thread\procattr_perms_set_register`](../../docs/core_catalog/bindings/os.lm2#L16553) — Зарегистрировать функцию установки прав доступа.
- [`os\thread\procattr_user_set`](../../docs/core_catalog/bindings/os.lm2#L16554) — Задать имя пользователя для запуска процесса.
- [`os\thread\proc_mutex_child_init`](../../docs/core_catalog/bindings/os.lm2#L16521) — Повторно открыть mutex в дочернем процессе.
- [`os\thread\proc_mutex_cleanup`](../../docs/core_catalog/bindings/os.lm2#L16522) — Уничтожить mutex и освободить связанную память.
- [`os\thread\proc_mutex_create`](../../docs/core_catalog/bindings/os.lm2#L16523) — Создать и инициализировать mutex для синхронизации процессов.
- [`os\thread\proc_mutex_defname`](../../docs/core_catalog/bindings/os.lm2#L16524) — Получить имя mutex по умолчанию: `APR_LOCK_DEFAULT`.
- [`os\thread\proc_mutex_destroy`](../../docs/core_catalog/bindings/os.lm2#L16525) — Уничтожить mutex и освободить связанную память.
- [`os\thread\proc_mutex_lock`](../../docs/core_catalog/bindings/os.lm2#L16526) — Захватить указанный mutex.
- [`os\thread\proc_mutex_lockfile`](../../docs/core_catalog/bindings/os.lm2#L16527)
- [`os\thread\proc_mutex_mech`](../../docs/core_catalog/bindings/os.lm2#L16528) — Получить механизм mutex, используемый в его `apr_proc_mutex_t`.
- [`os\thread\proc_mutex_name`](../../docs/core_catalog/bindings/os.lm2#L16529) — Получить имя механизма mutex, используемого в его `apr_proc_mutex_t`.
- [`os\thread\proc_mutex_timedlock`](../../docs/core_catalog/bindings/os.lm2#L16530) — Попытаться захватить указанный mutex до истечения тайм-аута.
- [`os\thread\proc_mutex_trylock`](../../docs/core_catalog/bindings/os.lm2#L16531) — Попытаться захватить указанный mutex.
- [`os\thread\proc_mutex_unlock`](../../docs/core_catalog/bindings/os.lm2#L16532) — Освободить указанный mutex.
- [`os\thread\WaitProcess`](../../docs/core_catalog/bindings/os.lm2#L16394) — Дождаться завершения процесса.

### Сигналы и их обработчики

Сигнал можно направить обработчику или изменить его блокировку в текущем контексте.

`signo`/`signum` выбирает сигнал; `func` — его handler. Block/unblock меняет маску сигнала, description_get возвращает описание; init получает pool `pglobal`.

- [`os\thread\signal`](../../docs/core_catalog/bindings/os.lm2#L16561) — Задать функцию обработки указанного сигнала.
- [`os\thread\signal_block`](../../docs/core_catalog/bindings/os.lm2#L16562) — Заблокировать доставку указанного сигнала.
- [`os\thread\signal_description_get`](../../docs/core_catalog/bindings/os.lm2#L16563) — Получить описание сигнала по его номеру.
- [`os\thread\signal_init`](../../docs/core_catalog/bindings/os.lm2#L16564)
- [`os\thread\signal_unblock`](../../docs/core_catalog/bindings/os.lm2#L16566) — Разрешить доставку указанного сигнала.

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

Аргументов нет: результаты сообщают размер строки кеша в байтах, число ядер CPU и объём RAM в мегабайтах.

- [`os\thread\cute_cacheline_size`](../../docs/core_catalog/bindings/os.lm2#L16460)
- [`os\thread\cute_core_count`](../../docs/core_catalog/bindings/os.lm2#L16461)
- [`os\thread\cute_ram_size`](../../docs/core_catalog/bindings/os.lm2#L16470)

<a id="base-synchronized"></a>
## Структурная синхронизация L2

| Форма | Действие |
| --- | --- |
| `synchronized: lock code` | Выполнить структурную область взаимного исключения; освободить monitor при выходе. |

[Synchronized](../../docs/spec/L2_spec_ru.md#lowlevel-sync)

[Все группы операторов](../operators.ru.md)
