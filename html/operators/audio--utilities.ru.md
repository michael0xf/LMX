# Память, синхронизация и диагностика

Память, синхронизация и диагностика — библиотеки cute_sound и miniaudio.

[Все группы операторов](../operators.ru.md) · [Звук](audio.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `audio`.

Эти методы обслуживают память, синхронизацию и диагностику аудиообъектов. Аллокатор и способ освобождения выбираются вместе; блокировки и сигналы относятся к совместному доступу к состоянию.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| cute_sound | [Справка](../../docs/core_catalog/bindings/bundles_extra_cute_sound.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/audio.lm2#L1028) | Загрузка звуковых источников, воспроизведение и микширование через объекты движка. |
| miniaudio | [Справка](../../docs/core_catalog/bindings/media_miniaudio.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/audio.lm2#L48473) | Создание аудиоустройств и обработка PCM с явным владением. |

<a id="purpose-utilities"></a>
## Память, синхронизация и диагностика


<a id="family-audio-log"></a>
### Диагностика

| Аргументы | Назначение и использование |
| --- | --- |
| `pLog`, `callback`, `onLog`, `pUserData` | Журнал, обработчик сообщений и его пользовательские данные. |
| `level`, `logLevel`, `pFormat`, `pMessage`, `args`, `varargs` | Уровень сообщения, текст или формат и аргументы форматирования. |
| `error`, `result`, `pMajor`, `pMinor`, `pRevision` | Код для текстовой расшифровки либо выходные части версии. |

- [`audio\cs_error_as_string`](../../docs/core_catalog/bindings/audio.lm2#L69773)
- [`audio\ma_log_callback_init`](../../docs/core_catalog/bindings/audio.lm2#L70384)
- [`audio\ma_log_init`](../../docs/core_catalog/bindings/audio.lm2#L70385)
- [`audio\ma_log_level_to_string`](../../docs/core_catalog/bindings/audio.lm2#L70386)
- [`audio\ma_log_post`](../../docs/core_catalog/bindings/audio.lm2#L70387)
- [`audio\ma_log_postf`](../../docs/core_catalog/bindings/audio.lm2#L70388)
- [`audio\ma_log_postv`](../../docs/core_catalog/bindings/audio.lm2#L70389)
- [`audio\ma_log_register_callback`](../../docs/core_catalog/bindings/audio.lm2#L70390)
- [`audio\ma_log_uninit`](../../docs/core_catalog/bindings/audio.lm2#L70391)
- [`audio\ma_log_unregister_callback`](../../docs/core_catalog/bindings/audio.lm2#L70392)
- [`audio\ma_result_description`](../../docs/core_catalog/bindings/audio.lm2#L70678)
- [`audio\ma_version`](../../docs/core_catalog/bindings/audio.lm2#L70894)
- [`audio\ma_version_string`](../../docs/core_catalog/bindings/audio.lm2#L70895)


<a id="family-audio-lifetime"></a>
### Инициализация и завершение

| Аргументы | Назначение и использование |
| --- | --- |
| `play_frequency_in_Hz` | Частота воспроизведения в Hz при инициализации cute_sound. |
| `user_allocator_context` | Данные, передаваемые функциям выделения памяти cute_sound. |

- [`audio\cs_init`](../../docs/core_catalog/bindings/audio.lm2#L69781) — Частота `play_frequency_in_Hz` определяется аудиофайлами; типичное значение — `44100`.
- [`audio\cs_shutdown`](../../docs/core_catalog/bindings/audio.lm2#L69809)


<a id="family-audio-sync"></a>
### Синхронизация

| Аргументы | Назначение и использование |
| --- | --- |
| `pFence`, `pEvent`, `pMutex`, `pSemaphore`, `pSpinlock` | Объект синхронизации: инициализируется, используется для ожидания/сигнала и затем освобождается. |
| `initialValue` | Начальное значение счётчика семафора. |
| `on_finish`, `udata` | Callback завершения звука и передаваемые ему пользовательские данные. |

- [`audio\cs_on_music_finished_callback`](../../docs/core_catalog/bindings/audio.lm2#L69797)
- [`audio\cs_on_sound_finished_callback`](../../docs/core_catalog/bindings/audio.lm2#L69798)
- [`audio\ma_event_init`](../../docs/core_catalog/bindings/audio.lm2#L70286)
- [`audio\ma_event_signal`](../../docs/core_catalog/bindings/audio.lm2#L70287)
- [`audio\ma_event_uninit`](../../docs/core_catalog/bindings/audio.lm2#L70288)
- [`audio\ma_event_wait`](../../docs/core_catalog/bindings/audio.lm2#L70289)
- [`audio\ma_fence_acquire`](../../docs/core_catalog/bindings/audio.lm2#L70297)
- [`audio\ma_fence_init`](../../docs/core_catalog/bindings/audio.lm2#L70298)
- [`audio\ma_fence_release`](../../docs/core_catalog/bindings/audio.lm2#L70299)
- [`audio\ma_fence_uninit`](../../docs/core_catalog/bindings/audio.lm2#L70300)
- [`audio\ma_fence_wait`](../../docs/core_catalog/bindings/audio.lm2#L70301)
- [`audio\ma_mutex_init`](../../docs/core_catalog/bindings/audio.lm2#L70438)
- [`audio\ma_mutex_lock`](../../docs/core_catalog/bindings/audio.lm2#L70439)
- [`audio\ma_mutex_uninit`](../../docs/core_catalog/bindings/audio.lm2#L70440)
- [`audio\ma_mutex_unlock`](../../docs/core_catalog/bindings/audio.lm2#L70441)
- [`audio\ma_semaphore_init`](../../docs/core_catalog/bindings/audio.lm2#L70679)
- [`audio\ma_semaphore_release`](../../docs/core_catalog/bindings/audio.lm2#L70680)
- [`audio\ma_semaphore_uninit`](../../docs/core_catalog/bindings/audio.lm2#L70681)
- [`audio\ma_semaphore_wait`](../../docs/core_catalog/bindings/audio.lm2#L70682)
- [`audio\ma_spinlock_lock`](../../docs/core_catalog/bindings/audio.lm2#L70888)
- [`audio\ma_spinlock_lock_noyield`](../../docs/core_catalog/bindings/audio.lm2#L70889)
- [`audio\ma_spinlock_unlock`](../../docs/core_catalog/bindings/audio.lm2#L70890)


<a id="family-audio-memory"></a>
### Память

| Аргументы | Назначение и использование |
| --- | --- |
| `sz`, `alignment`, `p` | Размер в байтах, требуемое выравнивание и существующий блок при перераспределении/освобождении. |
| `pAllocator`, `pConfig`, `capacity`, `pSlot`, `slot` | Аллокатор фиксированных слотов, его настройки/вместимость и выделяемый либо возвращаемый слот. |
| `pConfig`, `pAllocationCallbacks`, `pHeap`, `pHeapSizeInBytes` | `pConfig` задаёт настройки. `pAllocationCallbacks` управляет выделением памяти; в вариантах с готовым heap размер сначала получают через `pHeapSizeInBytes`. |

- [`audio\ma_aligned_free`](../../docs/core_catalog/bindings/audio.lm2#L69982)
- [`audio\ma_aligned_malloc`](../../docs/core_catalog/bindings/audio.lm2#L69983)
- [`audio\ma_calloc`](../../docs/core_catalog/bindings/audio.lm2#L70064)
- [`audio\ma_free`](../../docs/core_catalog/bindings/audio.lm2#L70302)
- [`audio\ma_malloc`](../../docs/core_catalog/bindings/audio.lm2#L70436)
- [`audio\ma_realloc`](../../docs/core_catalog/bindings/audio.lm2#L70602)
- [`audio\ma_slot_allocator_alloc`](../../docs/core_catalog/bindings/audio.lm2#L70684)
- [`audio\ma_slot_allocator_config_init`](../../docs/core_catalog/bindings/audio.lm2#L70685)
- [`audio\ma_slot_allocator_free`](../../docs/core_catalog/bindings/audio.lm2#L70686)
- [`audio\ma_slot_allocator_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L70687)
- [`audio\ma_slot_allocator_init`](../../docs/core_catalog/bindings/audio.lm2#L70688)
- [`audio\ma_slot_allocator_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L70689)
- [`audio\ma_slot_allocator_uninit`](../../docs/core_catalog/bindings/audio.lm2#L70690)


<a id="family-audio-jobs"></a>
### Очередь заданий и уведомления

| Аргументы | Назначение и использование |
| --- | --- |
| `pQueue`, `pJob`, `code` | Очередь, передаваемое задание и код его операции. |
| `capacity`, `flags`, `pConfig` | Вместимость очереди, режим работы и настройки. |
| `pNotification`, `pNotificationEvent`, `pNotificationPoll` | Объект уведомления о завершении, представленный событием или опрашиваемым состоянием. |
| `pConfig`, `pAllocationCallbacks`, `pHeap`, `pHeapSizeInBytes` | `pConfig` задаёт настройки. `pAllocationCallbacks` управляет выделением памяти; в вариантах с готовым heap размер сначала получают через `pHeapSizeInBytes`. |

- [`audio\ma_async_notification_event_init`](../../docs/core_catalog/bindings/audio.lm2#L69995)
- [`audio\ma_async_notification_event_signal`](../../docs/core_catalog/bindings/audio.lm2#L69996)
- [`audio\ma_async_notification_event_uninit`](../../docs/core_catalog/bindings/audio.lm2#L69997)
- [`audio\ma_async_notification_event_wait`](../../docs/core_catalog/bindings/audio.lm2#L69998)
- [`audio\ma_async_notification_poll_init`](../../docs/core_catalog/bindings/audio.lm2#L69999)
- [`audio\ma_async_notification_poll_is_signalled`](../../docs/core_catalog/bindings/audio.lm2#L70000)
- [`audio\ma_async_notification_signal`](../../docs/core_catalog/bindings/audio.lm2#L70001)
- [`audio\ma_job_init`](../../docs/core_catalog/bindings/audio.lm2#L70362)
- [`audio\ma_job_process`](../../docs/core_catalog/bindings/audio.lm2#L70363)
- [`audio\ma_job_queue_config_init`](../../docs/core_catalog/bindings/audio.lm2#L70364)
- [`audio\ma_job_queue_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L70365)
- [`audio\ma_job_queue_init`](../../docs/core_catalog/bindings/audio.lm2#L70366)
- [`audio\ma_job_queue_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L70367)
- [`audio\ma_job_queue_next`](../../docs/core_catalog/bindings/audio.lm2#L70368)
- [`audio\ma_job_queue_post`](../../docs/core_catalog/bindings/audio.lm2#L70369)
- [`audio\ma_job_queue_uninit`](../../docs/core_catalog/bindings/audio.lm2#L70370)


[Все группы операторов](../operators.ru.md) · [Звук](audio.ru.md)
