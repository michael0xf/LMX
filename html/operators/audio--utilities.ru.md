# Память, синхронизация и диагностика

Память, синхронизация и диагностика — библиотеки cute_sound и miniaudio.

[Все группы операторов](../operators.ru.md) · [Звук](audio.ru.md)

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

- `audio\cs_error_as_string`
- `audio\ma_log_callback_init`
- `audio\ma_log_init`
- `audio\ma_log_level_to_string`
- `audio\ma_log_post`
- `audio\ma_log_postf`
- `audio\ma_log_postv`
- `audio\ma_log_register_callback`
- `audio\ma_log_uninit`
- `audio\ma_log_unregister_callback`
- `audio\ma_result_description`
- `audio\ma_version`
- `audio\ma_version_string`


<a id="family-audio-lifetime"></a>
### Инициализация и завершение

- `audio\cs_init` — Частота `play_frequency_in_Hz` определяется аудиофайлами; типичное значение — `44100`.
- `audio\cs_shutdown`


<a id="family-audio-sync"></a>
### Синхронизация

- `audio\cs_on_music_finished_callback`
- `audio\cs_on_sound_finished_callback`
- `audio\ma_event_init`
- `audio\ma_event_signal`
- `audio\ma_event_uninit`
- `audio\ma_event_wait`
- `audio\ma_fence_acquire`
- `audio\ma_fence_init`
- `audio\ma_fence_release`
- `audio\ma_fence_uninit`
- `audio\ma_fence_wait`
- `audio\ma_mutex_init`
- `audio\ma_mutex_lock`
- `audio\ma_mutex_uninit`
- `audio\ma_mutex_unlock`
- `audio\ma_semaphore_init`
- `audio\ma_semaphore_release`
- `audio\ma_semaphore_uninit`
- `audio\ma_semaphore_wait`
- `audio\ma_spinlock_lock`
- `audio\ma_spinlock_lock_noyield`
- `audio\ma_spinlock_unlock`


<a id="family-audio-memory"></a>
### Память

- `audio\ma_aligned_free`
- `audio\ma_aligned_malloc`
- `audio\ma_calloc`
- `audio\ma_free`
- `audio\ma_malloc`
- `audio\ma_realloc`
- `audio\ma_slot_allocator_alloc`
- `audio\ma_slot_allocator_config_init`
- `audio\ma_slot_allocator_free`
- `audio\ma_slot_allocator_get_heap_size`
- `audio\ma_slot_allocator_init`
- `audio\ma_slot_allocator_init_preallocated`
- `audio\ma_slot_allocator_uninit`


<a id="family-audio-jobs"></a>
### Очередь заданий и уведомления

- `audio\ma_async_notification_event_init`
- `audio\ma_async_notification_event_signal`
- `audio\ma_async_notification_event_uninit`
- `audio\ma_async_notification_event_wait`
- `audio\ma_async_notification_poll_init`
- `audio\ma_async_notification_poll_is_signalled`
- `audio\ma_async_notification_signal`
- `audio\ma_job_init`
- `audio\ma_job_process`
- `audio\ma_job_queue_config_init`
- `audio\ma_job_queue_get_heap_size`
- `audio\ma_job_queue_init`
- `audio\ma_job_queue_init_preallocated`
- `audio\ma_job_queue_next`
- `audio\ma_job_queue_post`
- `audio\ma_job_queue_uninit`


[Все группы операторов](../operators.ru.md) · [Звук](audio.ru.md)
