# Память, синхронизация и диагностика

Память, синхронизация и диагностика — библиотеки cute_sound и miniaudio.

[Все группы операторов](../operators.ru.md) · [Звук](audio.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `audio`.

Эти методы обслуживают память, синхронизацию и диагностику аудиообъектов. Аллокатор и способ освобождения выбираются вместе; блокировки и сигналы относятся к совместному доступу к состоянию.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| cute_sound | [Справка](../../docs/core_catalog/bindings/bundles_extra_cute_sound.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/bundles_extra_cute_sound.lm3) | Загрузка звуковых источников, воспроизведение и микширование через объекты движка. |
| miniaudio | [Справка](../../docs/core_catalog/bindings/media_miniaudio.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/media_miniaudio.lm3) | Создание аудиоустройств и обработка PCM с явным владением. |

<a id="purpose-utilities"></a>
## Память, синхронизация и диагностика


<a id="family-audio-log"></a>
### Диагностика

| Аргументы | Назначение и использование |
| --- | --- |
| `pLog`, `callback`, `onLog`, `pUserData` | Журнал, обработчик сообщений и его пользовательские данные. |
| `level`, `logLevel`, `pFormat`, `pMessage`, `args`, `varargs` | Уровень сообщения, текст или формат и аргументы форматирования. |
| `error`, `result`, `pMajor`, `pMinor`, `pRevision` | Код для текстовой расшифровки либо выходные части версии. |

- [`audio\cs_error_as_string`](../../docs/core_catalog/bindings/bundles_extra_cute_sound.lm3#L495)
- [`audio\ma_log_callback_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L13907)
- [`audio\ma_log_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L13920)
- [`audio\ma_log_level_to_string`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L13933)
- [`audio\ma_log_post`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L13945)
- [`audio\ma_log_postf`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L13959)
- [`audio\ma_log_postv`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L13974)
- [`audio\ma_log_register_callback`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L13989)
- [`audio\ma_log_uninit`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L14002)
- [`audio\ma_log_unregister_callback`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L14014)
- [`audio\ma_result_description`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L17902)
- [`audio\ma_version`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L20707)
- [`audio\ma_version_string`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L20721)


<a id="family-audio-lifetime"></a>
### Инициализация и завершение

| Аргументы | Назначение и использование |
| --- | --- |
| `play_frequency_in_Hz` | Частота воспроизведения в Hz при инициализации cute_sound. |
| `user_allocator_context` | Данные, передаваемые функциям выделения памяти cute_sound. |

- [`audio\cs_init`](../../docs/core_catalog/bindings/bundles_extra_cute_sound.lm3#L588) — Частота `play_frequency_in_Hz` определяется аудиофайлами; типичное значение — `44100`.
- [`audio\cs_shutdown`](../../docs/core_catalog/bindings/bundles_extra_cute_sound.lm3#L937)


<a id="family-audio-sync"></a>
### Синхронизация

| Аргументы | Назначение и использование |
| --- | --- |
| `pFence`, `pEvent`, `pMutex`, `pSemaphore`, `pSpinlock` | Объект синхронизации: инициализируется, используется для ожидания/сигнала и затем освобождается. |
| `initialValue` | Начальное значение счётчика семафора. |
| `on_finish`, `udata` | Callback завершения звука и передаваемые ему пользовательские данные. |

- [`audio\cs_on_music_finished_callback`](../../docs/core_catalog/bindings/bundles_extra_cute_sound.lm3#L786)
- [`audio\cs_on_sound_finished_callback`](../../docs/core_catalog/bindings/bundles_extra_cute_sound.lm3#L799)
- [`audio\ma_event_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L12590)
- [`audio\ma_event_signal`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L12602)
- [`audio\ma_event_uninit`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L12614)
- [`audio\ma_event_wait`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L12626)
- [`audio\ma_fence_acquire`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L12738)
- [`audio\ma_fence_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L12750)
- [`audio\ma_fence_release`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L12762)
- [`audio\ma_fence_uninit`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L12774)
- [`audio\ma_fence_wait`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L12786)
- [`audio\ma_mutex_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L14645)
- [`audio\ma_mutex_lock`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L14657)
- [`audio\ma_mutex_uninit`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L14669)
- [`audio\ma_mutex_unlock`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L14681)
- [`audio\ma_semaphore_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L17914)
- [`audio\ma_semaphore_release`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L17927)
- [`audio\ma_semaphore_uninit`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L17939)
- [`audio\ma_semaphore_wait`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L17951)
- [`audio\ma_spinlock_lock`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L20631)
- [`audio\ma_spinlock_lock_noyield`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L20643)
- [`audio\ma_spinlock_unlock`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L20655)


<a id="family-audio-memory"></a>
### Память

| Аргументы | Назначение и использование |
| --- | --- |
| `sz`, `alignment`, `p` | Размер в байтах, требуемое выравнивание и существующий блок при перераспределении/освобождении. |
| `pAllocator`, `pConfig`, `capacity`, `pSlot`, `slot` | Аллокатор фиксированных слотов, его настройки/вместимость и выделяемый либо возвращаемый слот. |
| `pConfig`, `pAllocationCallbacks`, `pHeap`, `pHeapSizeInBytes` | `pConfig` задаёт настройки. `pAllocationCallbacks` управляет выделением памяти; в вариантах с готовым heap размер сначала получают через `pHeapSizeInBytes`. |

- [`audio\ma_aligned_free`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L8415)
- [`audio\ma_aligned_malloc`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L8428)
- [`audio\ma_calloc`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L9536)
- [`audio\ma_free`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L12798)
- [`audio\ma_malloc`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L14616)
- [`audio\ma_realloc`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L16867)
- [`audio\ma_slot_allocator_alloc`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L17978)
- [`audio\ma_slot_allocator_config_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L17991)
- [`audio\ma_slot_allocator_free`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L18003)
- [`audio\ma_slot_allocator_get_heap_size`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L18016)
- [`audio\ma_slot_allocator_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L18029)
- [`audio\ma_slot_allocator_init_preallocated`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L18043)
- [`audio\ma_slot_allocator_uninit`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L18057)


<a id="family-audio-jobs"></a>
### Очередь заданий и уведомления

| Аргументы | Назначение и использование |
| --- | --- |
| `pQueue`, `pJob`, `code` | Очередь, передаваемое задание и код его операции. |
| `capacity`, `flags`, `pConfig` | Вместимость очереди, режим работы и настройки. |
| `pNotification`, `pNotificationEvent`, `pNotificationPoll` | Объект уведомления о завершении, представленный событием или опрашиваемым состоянием. |
| `pConfig`, `pAllocationCallbacks`, `pHeap`, `pHeapSizeInBytes` | `pConfig` задаёт настройки. `pAllocationCallbacks` управляет выделением памяти; в вариантах с готовым heap размер сначала получают через `pHeapSizeInBytes`. |

- [`audio\ma_async_notification_event_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L8603)
- [`audio\ma_async_notification_event_signal`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L8615)
- [`audio\ma_async_notification_event_uninit`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L8627)
- [`audio\ma_async_notification_event_wait`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L8639)
- [`audio\ma_async_notification_poll_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L8651)
- [`audio\ma_async_notification_poll_is_signalled`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L8663)
- [`audio\ma_async_notification_signal`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L8675)
- [`audio\ma_job_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L13614)
- [`audio\ma_job_process`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L13626)
- [`audio\ma_job_queue_config_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L13638)
- [`audio\ma_job_queue_get_heap_size`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L13651)
- [`audio\ma_job_queue_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L13664)
- [`audio\ma_job_queue_init_preallocated`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L13678)
- [`audio\ma_job_queue_next`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L13692)
- [`audio\ma_job_queue_post`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L13705)
- [`audio\ma_job_queue_uninit`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L13718)


[Все группы операторов](../operators.ru.md) · [Звук](audio.ru.md)
