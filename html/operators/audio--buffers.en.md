# Buffers and data sources

Buffers and data sources — the cute_sound and miniaudio libraries.

[All operator groups](../operators.en.md) · [Audio](audio.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `audio`.

A data source exposes PCM through a common read and seek interface. An audio buffer stores prepared frames, a ring buffer connects producer and consumer, and a resource manager manages loaded and streaming sources.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| cute_sound | [Help](../../docs/core_catalog/bindings/bundles_extra_cute_sound.help.lmx) | [Adapters](../../docs/core_catalog/bindings/bundles_extra_cute_sound.lm3) | Load audio sources and schedule playback/mixing through owned engine objects. |
| miniaudio | [Help](../../docs/core_catalog/bindings/media_miniaudio.help.lmx) | [Adapters](../../docs/core_catalog/bindings/media_miniaudio.lm3) | Create audio devices and process PCM with explicit ownership; scalar gain conversion needs no audio device. |

<a id="purpose-buffers"></a>
## Buffers and data sources


<a id="family-audio-buffer"></a>
### PCM buffers

| Arguments | Meaning and use |
| --- | --- |
| `pAudioBuffer`, `pAudioBufferRef`, `pPagedAudioBuffer` | PCM-buffer state, reference to an external buffer, or a sequence of pages. |
| `pData`, `pInitialData`, `format`, `channels` | Initial PCM data, sample format and channel count. |
| `frameCount`, `sizeInFrames`, `pageSizeInFrames`, `frameIndex` | Counts and positions are in PCM frames, including all channels. |
| `ppFramesOut`, `pFrameCount`, `pFramesOut`, `pCursor`, `pLength`, `pAvailableFrames` | `map` returns a buffer region and its available length; position/length properties are also in PCM frames. |
| `pConfig`, `pAllocationCallbacks` | `pConfig` provides settings. `pAllocationCallbacks` controls allocation; preallocated-heap variants first query the size through `pHeapSizeInBytes`. |

- [`audio\ma_paged_audio_buffer_read_pcm_frames`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L15630)
- [`audio\ma_audio_buffer_alloc_and_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L8687)
- [`audio\ma_audio_buffer_at_end`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L8700)
- [`audio\ma_audio_buffer_config_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L8712)
- [`audio\ma_audio_buffer_get_available_frames`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L8728)
- [`audio\ma_audio_buffer_get_cursor_in_pcm_frames`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L8741)
- [`audio\ma_audio_buffer_get_length_in_pcm_frames`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L8754)
- [`audio\ma_audio_buffer_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L8767)
- [`audio\ma_audio_buffer_init_copy`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L8780)
- [`audio\ma_audio_buffer_map`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L8793)
- [`audio\ma_audio_buffer_ref_at_end`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L8822)
- [`audio\ma_audio_buffer_ref_get_available_frames`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L8834)
- [`audio\ma_audio_buffer_ref_get_cursor_in_pcm_frames`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L8847)
- [`audio\ma_audio_buffer_ref_get_length_in_pcm_frames`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L8860)
- [`audio\ma_audio_buffer_ref_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L8873)
- [`audio\ma_audio_buffer_ref_map`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L8889)
- [`audio\ma_audio_buffer_ref_seek_to_pcm_frame`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L8918)
- [`audio\ma_audio_buffer_ref_set_data`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L8931)
- [`audio\ma_audio_buffer_ref_uninit`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L8945)
- [`audio\ma_audio_buffer_ref_unmap`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L8957)
- [`audio\ma_audio_buffer_seek_to_pcm_frame`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L8970)
- [`audio\ma_audio_buffer_uninit`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L8983)
- [`audio\ma_audio_buffer_uninit_and_free`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L8995)
- [`audio\ma_audio_buffer_unmap`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L9007)
- [`audio\ma_paged_audio_buffer_config_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L15457)
- [`audio\ma_paged_audio_buffer_data_allocate_and_append_page`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L15469)
- [`audio\ma_paged_audio_buffer_data_allocate_page`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L15484)
- [`audio\ma_paged_audio_buffer_data_append_page`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L15500)
- [`audio\ma_paged_audio_buffer_data_free_page`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L15513)
- [`audio\ma_paged_audio_buffer_data_get_head`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L15527)
- [`audio\ma_paged_audio_buffer_data_get_length_in_pcm_frames`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L15539)
- [`audio\ma_paged_audio_buffer_data_get_tail`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L15552)
- [`audio\ma_paged_audio_buffer_data_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L15564)
- [`audio\ma_paged_audio_buffer_data_uninit`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L15578)
- [`audio\ma_paged_audio_buffer_get_cursor_in_pcm_frames`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L15591)
- [`audio\ma_paged_audio_buffer_get_length_in_pcm_frames`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L15604)
- [`audio\ma_paged_audio_buffer_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L15617)
- [`audio\ma_paged_audio_buffer_seek_to_pcm_frame`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L15645)
- [`audio\ma_paged_audio_buffer_uninit`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L15658)


<a id="family-audio-memory"></a>
### Memory

**Arguments:** `audio` — Loaded cute_sound audio data whose storage is released by this call.

- [`audio\cs_free_audio_source`](../../docs/core_catalog/bindings/bundles_extra_cute_sound.lm3#L507)


<a id="family-audio-buffer-size"></a>
### Buffer sizes and durations

| Arguments | Meaning and use |
| --- | --- |
| `sampleRate`, `nativeSampleRate` | Sample rates in Hz for converting duration to/from PCM-frame counts. |
| `bufferSizeInMilliseconds`, `bufferSizeInFrames` | Buffer size in milliseconds or PCM frames. |
| `pDescriptor`, `performanceProfile` | Device descriptor and latency/performance profile used to select buffer size. |

- [`audio\ma_calculate_buffer_size_in_frames_from_descriptor`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L9496)
- [`audio\ma_calculate_buffer_size_in_frames_from_milliseconds`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L9510)
- [`audio\ma_calculate_buffer_size_in_milliseconds_from_frames`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L9523)


<a id="family-audio-source"></a>
### Data-source interface

| Arguments | Meaning and use |
| --- | --- |
| `pDataSource`, `pDataSourceNode`, `pNodeGraph` | PCM source, its graph node and the node graph. |
| `frameCount`, `secondCount`, `pFramesSeeked`, `pCursor`, `pLength` | Positions/lengths in PCM frames; `secondCount` instead specifies seconds. |
| `pLoopBegInFrames`, `pLoopEndInFrames`, `pRangeBegInFrames`, `pRangeEndInFrames`, `isLooping` | Available-range and loop bounds; `isLooping` enables repetition. |
| `pFormat`, `pChannels`, `pSampleRate`, `pChannelMap`, `channelMapCap` | PCM-format outputs; sample rate is Hz and map capacity counts channels. |
| `pConfig`, `pAllocationCallbacks` | `pConfig` provides settings. `pAllocationCallbacks` controls allocation; preallocated-heap variants first query the size through `pHeapSizeInBytes`. |

- [`audio\ma_data_source_config_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L10602)
- [`audio\ma_data_source_get_current`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L10613)
- [`audio\ma_data_source_get_cursor_in_pcm_frames`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L10625)
- [`audio\ma_data_source_get_cursor_in_seconds`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L10638)
- [`audio\ma_data_source_get_data_format`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L10651)
- [`audio\ma_data_source_get_length_in_pcm_frames`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L10668)
- [`audio\ma_data_source_get_length_in_seconds`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L10681)
- [`audio\ma_data_source_get_loop_point_in_pcm_frames`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L10694)
- [`audio\ma_data_source_get_next`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L10708)
- [`audio\ma_data_source_get_next_callback`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L10720)
- [`audio\ma_data_source_get_range_in_pcm_frames`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L10732)
- [`audio\ma_data_source_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L10746)
- [`audio\ma_data_source_is_looping`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L10759)
- [`audio\ma_data_source_node_config_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L10771)
- [`audio\ma_data_source_node_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L10783)
- [`audio\ma_data_source_node_is_looping`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L10798)
- [`audio\ma_data_source_node_set_looping`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L10810)
- [`audio\ma_data_source_node_uninit`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L10823)
- [`audio\ma_data_source_seek_pcm_frames`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L10851)
- [`audio\ma_data_source_seek_seconds`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L10865)
- [`audio\ma_data_source_seek_to_pcm_frame`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L10879)
- [`audio\ma_data_source_seek_to_second`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L10892)
- [`audio\ma_data_source_set_current`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L10905)
- [`audio\ma_data_source_set_loop_point_in_pcm_frames`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L10918)
- [`audio\ma_data_source_set_looping`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L10932)
- [`audio\ma_data_source_set_next`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L10945)
- [`audio\ma_data_source_set_next_callback`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L10958)
- [`audio\ma_data_source_set_range_in_pcm_frames`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L10971)
- [`audio\ma_data_source_uninit`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L10985)


<a id="family-audio-ring"></a>
### Ring buffers

| Arguments | Meaning and use |
| --- | --- |
| `pRB` | Ring-buffer state with separate read and write positions. |
| `bufferSizeInBytes`, `sizeInBytes`, `subbufferSizeInBytes`, `subbufferStrideInBytes`, `offsetInBytes` | Sizes, offsets and subbuffer stride are measured in bytes. |
| `ppBufferOut`, `pSizeInBytes` | `acquire` takes the requested size and returns an available contiguous region and its actual size. |
| `pBuffer` | For `commit`, pass the region returned by `acquire`; the supplied count advances the read or write position. |
| `subbufferCount`, `subbufferIndex` | Number of subbuffers and index of the desired subbuffer. |
| `pOptionalPreallocatedBuffer`, `pAllocationCallbacks` | Preallocated storage or callbacks used to allocate it. |
| `sampleRate` | Sample format, channel count and sample rate in Hz; In/Out variants specify the two sides of a conversion. |

- [`audio\ma_duplex_rb_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L11861)
- [`audio\ma_duplex_rb_uninit`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L11879)
- [`audio\ma_rb_acquire_read`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L16644)
- [`audio\ma_rb_acquire_write`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L16658)
- [`audio\ma_rb_available_read`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L16672)
- [`audio\ma_rb_available_write`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L16684)
- [`audio\ma_rb_commit_read`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L16696)
- [`audio\ma_rb_commit_write`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L16709)
- [`audio\ma_rb_get_subbuffer_offset`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L16722)
- [`audio\ma_rb_get_subbuffer_ptr`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L16735)
- [`audio\ma_rb_get_subbuffer_size`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L16749)
- [`audio\ma_rb_get_subbuffer_stride`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L16761)
- [`audio\ma_rb_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L16773)
- [`audio\ma_rb_init_ex`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L16788)
- [`audio\ma_rb_pointer_distance`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L16805)
- [`audio\ma_rb_reset`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L16817)
- [`audio\ma_rb_seek_read`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L16829)
- [`audio\ma_rb_seek_write`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L16842)
- [`audio\ma_rb_uninit`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L16855)


<a id="family-audio-resource"></a>
### Resource management

| Arguments | Meaning and use |
| --- | --- |
| `pResourceManager`, `pDataBuffer`, `pDataSource`, `pDataStream` | Resource manager and its associated buffer, source or stream. |
| `pFilePath`, `pName`, `flags`, `pConfig` | File or resource name, loading flags and object settings. |
| `pNotifications`, `pJob` | Notifications for loading-stage completion and a manager-queue job. |
| `frameIndex`, `pAvailableFrames`, `pCursor`, `pLength` | Position and available PCM sizes in frames. |
| `pFormat`, `pChannels`, `pSampleRate`, `pChannelMap`, `channelMapCap` | Destinations for format, channels and sample rate in Hz; channel-map capacity is `channelMapCap`. |
| `isLooping` | Enables source looping at the end. |

- [`audio\ma_resource_manager_config_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L17058)
- [`audio\ma_resource_manager_data_buffer_get_available_frames`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L17069)
- [`audio\ma_resource_manager_data_buffer_get_cursor_in_pcm_frames`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L17082)
- [`audio\ma_resource_manager_data_buffer_get_data_format`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L17095)
- [`audio\ma_resource_manager_data_buffer_get_length_in_pcm_frames`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L17112)
- [`audio\ma_resource_manager_data_buffer_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L17125)
- [`audio\ma_resource_manager_data_buffer_init_copy`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L17141)
- [`audio\ma_resource_manager_data_buffer_init_ex`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L17155)
- [`audio\ma_resource_manager_data_buffer_init_w`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L17169)
- [`audio\ma_resource_manager_data_buffer_is_looping`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L17185)
- [`audio\ma_resource_manager_data_buffer_result`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L17212)
- [`audio\ma_resource_manager_data_buffer_seek_to_pcm_frame`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L17224)
- [`audio\ma_resource_manager_data_buffer_set_looping`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L17237)
- [`audio\ma_resource_manager_data_buffer_uninit`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L17250)
- [`audio\ma_resource_manager_data_source_config_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L17262)
- [`audio\ma_resource_manager_data_source_get_available_frames`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L17273)
- [`audio\ma_resource_manager_data_source_get_cursor_in_pcm_frames`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L17286)
- [`audio\ma_resource_manager_data_source_get_data_format`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L17299)
- [`audio\ma_resource_manager_data_source_get_length_in_pcm_frames`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L17316)
- [`audio\ma_resource_manager_data_source_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L17329)
- [`audio\ma_resource_manager_data_source_init_copy`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L17345)
- [`audio\ma_resource_manager_data_source_init_ex`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L17359)
- [`audio\ma_resource_manager_data_source_init_w`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L17373)
- [`audio\ma_resource_manager_data_source_is_looping`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L17389)
- [`audio\ma_resource_manager_data_source_result`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L17416)
- [`audio\ma_resource_manager_data_source_seek_to_pcm_frame`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L17428)
- [`audio\ma_resource_manager_data_source_set_looping`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L17441)
- [`audio\ma_resource_manager_data_source_uninit`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L17454)
- [`audio\ma_resource_manager_data_stream_get_available_frames`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L17466)
- [`audio\ma_resource_manager_data_stream_get_cursor_in_pcm_frames`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L17479)
- [`audio\ma_resource_manager_data_stream_get_data_format`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L17492)
- [`audio\ma_resource_manager_data_stream_get_length_in_pcm_frames`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L17509)
- [`audio\ma_resource_manager_data_stream_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L17522)
- [`audio\ma_resource_manager_data_stream_init_ex`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L17538)
- [`audio\ma_resource_manager_data_stream_init_w`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L17552)
- [`audio\ma_resource_manager_data_stream_is_looping`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L17568)
- [`audio\ma_resource_manager_data_stream_result`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L17595)
- [`audio\ma_resource_manager_data_stream_seek_to_pcm_frame`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L17607)
- [`audio\ma_resource_manager_data_stream_set_looping`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L17620)
- [`audio\ma_resource_manager_data_stream_uninit`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L17633)
- [`audio\ma_resource_manager_get_log`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L17645)
- [`audio\ma_resource_manager_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L17657)
- [`audio\ma_resource_manager_next_job`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L17670)
- [`audio\ma_resource_manager_pipeline_notifications_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L17683)
- [`audio\ma_resource_manager_post_job`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L17694)
- [`audio\ma_resource_manager_post_job_quit`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L17707)
- [`audio\ma_resource_manager_process_job`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L17719)
- [`audio\ma_resource_manager_process_next_job`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L17732)
- [`audio\ma_resource_manager_register_file`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L17810)
- [`audio\ma_resource_manager_register_file_w`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L17824)
- [`audio\ma_resource_manager_uninit`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L17838)
- [`audio\ma_resource_manager_unregister_data`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L17850)
- [`audio\ma_resource_manager_unregister_data_w`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L17863)
- [`audio\ma_resource_manager_unregister_file`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L17876)
- [`audio\ma_resource_manager_unregister_file_w`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L17889)


[All operator groups](../operators.en.md) · [Audio](audio.en.md)
