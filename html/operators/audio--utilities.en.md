# Memory, synchronization and diagnostics

Memory, synchronization and diagnostics — the cute_sound and miniaudio libraries.

[All operator groups](../operators.en.md) · [Audio](audio.en.md)

Group: `audio`.

These methods support audio-object memory, synchronization and diagnostics. Choose allocation and release methods together; locks and signals coordinate shared access to state.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| cute_sound | [Help](../../docs/core_catalog/bindings/bundles_extra_cute_sound.help.lmx) | [Adapters](../../docs/core_catalog/bindings/bundles_extra_cute_sound.lm3) | Load audio sources and schedule playback/mixing through owned engine objects. |
| miniaudio | [Help](../../docs/core_catalog/bindings/media_miniaudio.help.lmx) | [Adapters](../../docs/core_catalog/bindings/media_miniaudio.lm3) | Create audio devices and process PCM with explicit ownership; scalar gain conversion needs no audio device. |

<a id="purpose-utilities"></a>
## Memory, synchronization and diagnostics


<a id="family-audio-log"></a>
### Diagnostics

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
### Initialization and shutdown

- `audio\cs_init` — play_frequency_in_Hz depends on your audio files, 44100 is typical.
- `audio\cs_shutdown`


<a id="family-audio-sync"></a>
### Synchronization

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
### Memory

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
### Job queues and notifications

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


[All operator groups](../operators.en.md) · [Audio](audio.en.md)
