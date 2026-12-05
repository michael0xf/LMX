# Память, синхронизация и диагностика

Память, синхронизация и диагностика — библиотеки cute_sound и miniaudio.

[Все группы операторов](../operators.ru.md) · [Звук](audio.ru.md)

Группа: `audio`.

| Библиотека | Справка | Адаптеры | Каталог |
| --- | --- | --- | --- |
| cute_sound | [Справка](../../docs/core_catalog/bindings/bundles_extra_cute_sound.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/bundles_extra_cute_sound.lm3) | [Каталог](../../docs/core_catalog/catalog/bundles_extra_cute_sound.lmx) |
| miniaudio | [Справка](../../docs/core_catalog/bindings/media_miniaudio.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/media_miniaudio.lm3) | [Каталог](../../docs/core_catalog/catalog/media_miniaudio.lmx) |

<a id="purpose-utilities"></a>
## Память, синхронизация и диагностика

- [`audio\cs_error_as_string`](../../docs/core_catalog/catalog/bundles_extra_cute_sound.lmx#L64)
- [`audio\cs_init`](../../docs/core_catalog/catalog/bundles_extra_cute_sound.lmx#L77) — Частота `play_frequency_in_Hz` определяется аудиофайлами; типичное значение — `44100`.
- [`audio\cs_on_music_finished_callback`](../../docs/core_catalog/catalog/bundles_extra_cute_sound.lmx#L142)
- [`audio\cs_on_sound_finished_callback`](../../docs/core_catalog/catalog/bundles_extra_cute_sound.lmx#L143)
- [`audio\cs_shutdown`](../../docs/core_catalog/catalog/bundles_extra_cute_sound.lmx#L168)
- [`audio\ma_aligned_free`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L865)
- [`audio\ma_aligned_malloc`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L866)
- [`audio\ma_async_notification_event_init`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L888)
- [`audio\ma_async_notification_event_signal`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L889)
- [`audio\ma_async_notification_event_uninit`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L890)
- [`audio\ma_async_notification_event_wait`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L891)
- [`audio\ma_async_notification_poll_init`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L893)
- [`audio\ma_async_notification_poll_is_signalled`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L894)
- [`audio\ma_async_notification_signal`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L895)
- [`audio\ma_calloc`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L1269)
- [`audio\ma_event_init`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L2615)
- [`audio\ma_event_signal`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L2618)
- [`audio\ma_event_uninit`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L2621)
- [`audio\ma_event_wait`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L2625)
- [`audio\ma_fence_acquire`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L2637)
- [`audio\ma_fence_init`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L2638)
- [`audio\ma_fence_release`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L2639)
- [`audio\ma_fence_uninit`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L2640)
- [`audio\ma_fence_wait`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L2641)
- [`audio\ma_free`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L2684)
- [`audio\ma_job_init`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L2831)
- [`audio\ma_job_process`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L2833)
- [`audio\ma_job_queue_config_init`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L2848)
- [`audio\ma_job_queue_get_heap_size`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L2850)
- [`audio\ma_job_queue_init`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L2851)
- [`audio\ma_job_queue_init_preallocated`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L2852)
- [`audio\ma_job_queue_next`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L2853)
- [`audio\ma_job_queue_post`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L2854)
- [`audio\ma_job_queue_uninit`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L2855)
- [`audio\ma_log_callback_init`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L2894)
- [`audio\ma_log_init`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L2896)
- [`audio\ma_log_level_to_string`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L2897)
- [`audio\ma_log_post`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L2899)
- [`audio\ma_log_postf`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L2900)
- [`audio\ma_log_postv`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L2901)
- [`audio\ma_log_register_callback`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L2902)
- [`audio\ma_log_uninit`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L2903)
- [`audio\ma_log_unregister_callback`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L2905)
- [`audio\ma_malloc`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L2966)
- [`audio\ma_mutex_init`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L2999)
- [`audio\ma_mutex_lock`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L3002)
- [`audio\ma_mutex_uninit`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L3005)
- [`audio\ma_mutex_unlock`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L3008)
- [`audio\ma_realloc`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L3456)
- [`audio\ma_result_description`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L3626)
- [`audio\ma_semaphore_init`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L3642)
- [`audio\ma_semaphore_release`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L3645)
- [`audio\ma_semaphore_uninit`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L3648)
- [`audio\ma_semaphore_wait`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L3651)
- [`audio\ma_slot_allocator_alloc`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L3672)
- [`audio\ma_slot_allocator_config_init`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L3674)
- [`audio\ma_slot_allocator_free`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L3675)
- [`audio\ma_slot_allocator_get_heap_size`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L3677)
- [`audio\ma_slot_allocator_init`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L3679)
- [`audio\ma_slot_allocator_init_preallocated`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L3680)
- [`audio\ma_slot_allocator_uninit`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L3681)
- [`audio\ma_spinlock_lock`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L3956)
- [`audio\ma_spinlock_lock_noyield`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L3958)
- [`audio\ma_spinlock_unlock`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L3959)
- [`audio\ma_version`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L4035)
- [`audio\ma_version_string`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L4036)

[Все группы операторов](../operators.ru.md) · [Звук](audio.ru.md)
