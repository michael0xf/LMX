# Memory, synchronization and diagnostics

Memory, synchronization and diagnostics — the cute_sound and miniaudio libraries.

[All operator groups](../operators.en.md) · [Audio](audio.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `audio`.

These methods support audio-object memory, synchronization and diagnostics. Choose allocation and release methods together; locks and signals coordinate shared access to state.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| cute_sound | [Help](../../docs/core_catalog/bindings/bundles_extra_cute_sound.help.lmx) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L1028) | Load audio sources and schedule playback/mixing through owned engine objects. |
| miniaudio | [Help](../../docs/core_catalog/bindings/media_miniaudio.help.lmx) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L48473) | Create audio devices and process PCM with explicit ownership; scalar gain conversion needs no audio device. |

<a id="purpose-utilities"></a>
## Memory, synchronization and diagnostics


<a id="family-audio-log"></a>
### Diagnostics

| Arguments | Meaning and use |
| --- | --- |
| `pLog`, `callback`, `onLog`, `pUserData` | Log, message handler and its user data. |
| `level`, `logLevel`, `pFormat`, `pMessage`, `args`, `varargs` | Message level, text/format and formatting arguments. |
| `error`, `result`, `pMajor`, `pMinor`, `pRevision` | Code to describe, or destinations for version components. |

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
### Initialization and shutdown

| Arguments | Meaning and use |
| --- | --- |
| `play_frequency_in_Hz` | Playback sample rate in Hz when initializing cute_sound. |
| `user_allocator_context` | User data passed to cute_sound allocation functions. |

- [`audio\cs_init`](../../docs/core_catalog/bindings/audio.lm2#L69781) — play_frequency_in_Hz depends on your audio files, 44100 is typical.
- [`audio\cs_shutdown`](../../docs/core_catalog/bindings/audio.lm2#L69809)


<a id="family-audio-sync"></a>
### Synchronization

| Arguments | Meaning and use |
| --- | --- |
| `pFence`, `pEvent`, `pMutex`, `pSemaphore`, `pSpinlock` | Synchronization object: initialize it, use it for waiting/signalling, then release it. |
| `initialValue` | Initial semaphore count. |
| `on_finish`, `udata` | Sound-completion callback and its user data. |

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
### Memory

| Arguments | Meaning and use |
| --- | --- |
| `sz`, `alignment`, `p` | Byte size, required alignment and existing block for reallocation/freeing. |
| `pAllocator`, `pConfig`, `capacity`, `pSlot`, `slot` | Fixed-slot allocator, its configuration/capacity and the slot being allocated or returned. |
| `pConfig`, `pAllocationCallbacks`, `pHeap`, `pHeapSizeInBytes` | `pConfig` provides settings. `pAllocationCallbacks` controls allocation; preallocated-heap variants first query the size through `pHeapSizeInBytes`. |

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
### Job queues and notifications

| Arguments | Meaning and use |
| --- | --- |
| `pQueue`, `pJob`, `code` | Queue, transferred job and its operation code. |
| `capacity`, `flags`, `pConfig` | Queue capacity, operating flags and settings. |
| `pNotification`, `pNotificationEvent`, `pNotificationPoll` | Completion notification represented by an event or a polled state. |
| `pConfig`, `pAllocationCallbacks`, `pHeap`, `pHeapSizeInBytes` | `pConfig` provides settings. `pAllocationCallbacks` controls allocation; preallocated-heap variants first query the size through `pHeapSizeInBytes`. |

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


[All operator groups](../operators.en.md) · [Audio](audio.en.md)
