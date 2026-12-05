# Buffers and data sources

Buffers and data sources — the cute_sound and miniaudio libraries.

[All operator groups](../operators.en.md) · [Audio](audio.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `audio`.

A data source exposes PCM through a common read and seek interface. An audio buffer stores prepared frames, a ring buffer connects producer and consumer, and a resource manager manages loaded and streaming sources.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| cute_sound | [Help](../../docs/core_catalog/bindings/bundles_extra_cute_sound.help.lmx) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L923) | Load audio sources and schedule playback/mixing through owned engine objects. |
| miniaudio | [Help](../../docs/core_catalog/bindings/media_miniaudio.help.lmx) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L43170) | Create audio devices and process PCM with explicit ownership; scalar gain conversion needs no audio device. |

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

- [`audio\ma_paged_audio_buffer_read_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L47020)
- [`audio\ma_audio_buffer_alloc_and_init`](../../docs/core_catalog/bindings/audio.lm2#L48733)
- [`audio\ma_audio_buffer_at_end`](../../docs/core_catalog/bindings/audio.lm2#L47702)
- [`audio\ma_audio_buffer_config_init`](../../docs/core_catalog/bindings/audio.lm2#L43492)
- [`audio\ma_audio_buffer_get_available_frames`](../../docs/core_catalog/bindings/audio.lm2#L47783)
- [`audio\ma_audio_buffer_get_cursor_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L47794)
- [`audio\ma_audio_buffer_get_length_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L47805)
- [`audio\ma_audio_buffer_init`](../../docs/core_catalog/bindings/audio.lm2#L48150)
- [`audio\ma_audio_buffer_init_copy`](../../docs/core_catalog/bindings/audio.lm2#L48155)
- [`audio\ma_audio_buffer_map`](../../docs/core_catalog/bindings/audio.lm2#L47817)
- [`audio\ma_audio_buffer_ref_at_end`](../../docs/core_catalog/bindings/audio.lm2#L47722)
- [`audio\ma_audio_buffer_ref_get_available_frames`](../../docs/core_catalog/bindings/audio.lm2#L47738)
- [`audio\ma_audio_buffer_ref_get_cursor_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L47749)
- [`audio\ma_audio_buffer_ref_get_length_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L47760)
- [`audio\ma_audio_buffer_ref_init`](../../docs/core_catalog/bindings/audio.lm2#L43449)
- [`audio\ma_audio_buffer_ref_map`](../../docs/core_catalog/bindings/audio.lm2#L47772)
- [`audio\ma_audio_buffer_ref_seek_to_pcm_frame`](../../docs/core_catalog/bindings/audio.lm2#L44634)
- [`audio\ma_audio_buffer_ref_set_data`](../../docs/core_catalog/bindings/audio.lm2#L46064)
- [`audio\ma_audio_buffer_ref_uninit`](../../docs/core_catalog/bindings/audio.lm2#L47727)
- [`audio\ma_audio_buffer_ref_unmap`](../../docs/core_catalog/bindings/audio.lm2#L44623)
- [`audio\ma_audio_buffer_seek_to_pcm_frame`](../../docs/core_catalog/bindings/audio.lm2#L44656)
- [`audio\ma_audio_buffer_uninit`](../../docs/core_catalog/bindings/audio.lm2#L47707)
- [`audio\ma_audio_buffer_uninit_and_free`](../../docs/core_catalog/bindings/audio.lm2#L47712)
- [`audio\ma_audio_buffer_unmap`](../../docs/core_catalog/bindings/audio.lm2#L44645)
- [`audio\ma_paged_audio_buffer_config_init`](../../docs/core_catalog/bindings/audio.lm2#L48839)
- [`audio\ma_paged_audio_buffer_data_allocate_and_append_page`](../../docs/core_catalog/bindings/audio.lm2#L45452)
- [`audio\ma_paged_audio_buffer_data_allocate_page`](../../docs/core_catalog/bindings/audio.lm2#L45710)
- [`audio\ma_paged_audio_buffer_data_append_page`](../../docs/core_catalog/bindings/audio.lm2#L49158)
- [`audio\ma_paged_audio_buffer_data_free_page`](../../docs/core_catalog/bindings/audio.lm2#L49170)
- [`audio\ma_paged_audio_buffer_data_get_head`](../../docs/core_catalog/bindings/audio.lm2#L48844)
- [`audio\ma_paged_audio_buffer_data_get_length_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L49147)
- [`audio\ma_paged_audio_buffer_data_get_tail`](../../docs/core_catalog/bindings/audio.lm2#L48849)
- [`audio\ma_paged_audio_buffer_data_init`](../../docs/core_catalog/bindings/audio.lm2#L43688)
- [`audio\ma_paged_audio_buffer_data_uninit`](../../docs/core_catalog/bindings/audio.lm2#L49136)
- [`audio\ma_paged_audio_buffer_get_cursor_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L50417)
- [`audio\ma_paged_audio_buffer_get_length_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L50428)
- [`audio\ma_paged_audio_buffer_init`](../../docs/core_catalog/bindings/audio.lm2#L48684)
- [`audio\ma_paged_audio_buffer_seek_to_pcm_frame`](../../docs/core_catalog/bindings/audio.lm2#L45055)
- [`audio\ma_paged_audio_buffer_uninit`](../../docs/core_catalog/bindings/audio.lm2#L50406)


<a id="family-audio-memory"></a>
### Memory

**Arguments:** `audio` — Loaded cute_sound audio data whose storage is released by this call.

- [`audio\cs_free_audio_source`](../../docs/core_catalog/bindings/audio.lm2#L1292)


<a id="family-audio-buffer-size"></a>
### Buffer sizes and durations

| Arguments | Meaning and use |
| --- | --- |
| `sampleRate`, `nativeSampleRate` | Sample rates in Hz for converting duration to/from PCM-frame counts. |
| `bufferSizeInMilliseconds`, `bufferSizeInFrames` | Buffer size in milliseconds or PCM frames. |
| `pDescriptor`, `performanceProfile` | Device descriptor and latency/performance profile used to select buffer size. |

- [`audio\ma_calculate_buffer_size_in_frames_from_descriptor`](../../docs/core_catalog/bindings/audio.lm2#L45814)
- [`audio\ma_calculate_buffer_size_in_frames_from_milliseconds`](../../docs/core_catalog/bindings/audio.lm2#L47408)
- [`audio\ma_calculate_buffer_size_in_milliseconds_from_frames`](../../docs/core_catalog/bindings/audio.lm2#L47397)


<a id="family-audio-source"></a>
### Data-source interface

| Arguments | Meaning and use |
| --- | --- |
| `pDataSource`, `pDataSourceNode`, `pNodeGraph` | PCM source, its graph node and the node graph. |
| `frameCount`, `secondCount`, `pFramesSeeked`, `pCursor`, `pLength` | Positions/lengths in PCM frames; `secondCount` instead specifies seconds. |
| `pLoopBegInFrames`, `pLoopEndInFrames`, `pRangeBegInFrames`, `pRangeEndInFrames`, `isLooping` | Available-range and loop bounds; `isLooping` enables repetition. |
| `pFormat`, `pChannels`, `pSampleRate`, `pChannelMap`, `channelMapCap` | PCM-format outputs; sample rate is Hz and map capacity counts channels. |
| `pConfig`, `pAllocationCallbacks` | `pConfig` provides settings. `pAllocationCallbacks` controls allocation; preallocated-heap variants first query the size through `pHeapSizeInBytes`. |

- [`audio\ma_data_source_config_init`](../../docs/core_catalog/bindings/audio.lm2#L47315)
- [`audio\ma_data_source_get_current`](../../docs/core_catalog/bindings/audio.lm2#L48912)
- [`audio\ma_data_source_get_cursor_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L49006)
- [`audio\ma_data_source_get_cursor_in_seconds`](../../docs/core_catalog/bindings/audio.lm2#L49011)
- [`audio\ma_data_source_get_data_format`](../../docs/core_catalog/bindings/audio.lm2#L46549)
- [`audio\ma_data_source_get_length_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L49027)
- [`audio\ma_data_source_get_length_in_seconds`](../../docs/core_catalog/bindings/audio.lm2#L49032)
- [`audio\ma_data_source_get_loop_point_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L49049)
- [`audio\ma_data_source_get_next`](../../docs/core_catalog/bindings/audio.lm2#L48917)
- [`audio\ma_data_source_get_next_callback`](../../docs/core_catalog/bindings/audio.lm2#L48922)
- [`audio\ma_data_source_get_range_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L49072)
- [`audio\ma_data_source_init`](../../docs/core_catalog/bindings/audio.lm2#L48193)
- [`audio\ma_data_source_is_looping`](../../docs/core_catalog/bindings/audio.lm2#L48927)
- [`audio\ma_data_source_node_config_init`](../../docs/core_catalog/bindings/audio.lm2#L48932)
- [`audio\ma_data_source_node_init`](../../docs/core_catalog/bindings/audio.lm2#L50180)
- [`audio\ma_data_source_node_is_looping`](../../docs/core_catalog/bindings/audio.lm2#L48962)
- [`audio\ma_data_source_node_set_looping`](../../docs/core_catalog/bindings/audio.lm2#L44710)
- [`audio\ma_data_source_node_uninit`](../../docs/core_catalog/bindings/audio.lm2#L48973)
- [`audio\ma_data_source_seek_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L45957)
- [`audio\ma_data_source_seek_seconds`](../../docs/core_catalog/bindings/audio.lm2#L44563)
- [`audio\ma_data_source_seek_to_pcm_frame`](../../docs/core_catalog/bindings/audio.lm2#L44721)
- [`audio\ma_data_source_seek_to_second`](../../docs/core_catalog/bindings/audio.lm2#L43807)
- [`audio\ma_data_source_set_current`](../../docs/core_catalog/bindings/audio.lm2#L48995)
- [`audio\ma_data_source_set_loop_point_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L45790)
- [`audio\ma_data_source_set_looping`](../../docs/core_catalog/bindings/audio.lm2#L44737)
- [`audio\ma_data_source_set_next`](../../docs/core_catalog/bindings/audio.lm2#L49060)
- [`audio\ma_data_source_set_next_callback`](../../docs/core_catalog/bindings/audio.lm2#L44575)
- [`audio\ma_data_source_set_range_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L45802)
- [`audio\ma_data_source_uninit`](../../docs/core_catalog/bindings/audio.lm2#L48937)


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

- [`audio\ma_duplex_rb_init`](../../docs/core_catalog/bindings/audio.lm2#L43383)
- [`audio\ma_duplex_rb_uninit`](../../docs/core_catalog/bindings/audio.lm2#L50480)
- [`audio\ma_rb_acquire_read`](../../docs/core_catalog/bindings/audio.lm2#L50577)
- [`audio\ma_rb_acquire_write`](../../docs/core_catalog/bindings/audio.lm2#L50582)
- [`audio\ma_rb_available_read`](../../docs/core_catalog/bindings/audio.lm2#L50535)
- [`audio\ma_rb_available_write`](../../docs/core_catalog/bindings/audio.lm2#L50540)
- [`audio\ma_rb_commit_read`](../../docs/core_catalog/bindings/audio.lm2#L47134)
- [`audio\ma_rb_commit_write`](../../docs/core_catalog/bindings/audio.lm2#L47139)
- [`audio\ma_rb_get_subbuffer_offset`](../../docs/core_catalog/bindings/audio.lm2#L47150)
- [`audio\ma_rb_get_subbuffer_ptr`](../../docs/core_catalog/bindings/audio.lm2#L47175)
- [`audio\ma_rb_get_subbuffer_size`](../../docs/core_catalog/bindings/audio.lm2#L50545)
- [`audio\ma_rb_get_subbuffer_stride`](../../docs/core_catalog/bindings/audio.lm2#L50550)
- [`audio\ma_rb_init`](../../docs/core_catalog/bindings/audio.lm2#L47261)
- [`audio\ma_rb_init_ex`](../../docs/core_catalog/bindings/audio.lm2#L47290)
- [`audio\ma_rb_pointer_distance`](../../docs/core_catalog/bindings/audio.lm2#L50555)
- [`audio\ma_rb_reset`](../../docs/core_catalog/bindings/audio.lm2#L50560)
- [`audio\ma_rb_seek_read`](../../docs/core_catalog/bindings/audio.lm2#L47118)
- [`audio\ma_rb_seek_write`](../../docs/core_catalog/bindings/audio.lm2#L47123)
- [`audio\ma_rb_uninit`](../../docs/core_catalog/bindings/audio.lm2#L50565)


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

- [`audio\ma_resource_manager_config_init`](../../docs/core_catalog/bindings/audio.lm2#L47340)
- [`audio\ma_resource_manager_data_buffer_get_available_frames`](../../docs/core_catalog/bindings/audio.lm2#L48880)
- [`audio\ma_resource_manager_data_buffer_get_cursor_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L48891)
- [`audio\ma_resource_manager_data_buffer_get_data_format`](../../docs/core_catalog/bindings/audio.lm2#L46534)
- [`audio\ma_resource_manager_data_buffer_get_length_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L48902)
- [`audio\ma_resource_manager_data_buffer_init`](../../docs/core_catalog/bindings/audio.lm2#L46854)
- [`audio\ma_resource_manager_data_buffer_init_copy`](../../docs/core_catalog/bindings/audio.lm2#L50742)
- [`audio\ma_resource_manager_data_buffer_init_ex`](../../docs/core_catalog/bindings/audio.lm2#L50706)
- [`audio\ma_resource_manager_data_buffer_init_w`](../../docs/core_catalog/bindings/audio.lm2#L46859)
- [`audio\ma_resource_manager_data_buffer_is_looping`](../../docs/core_catalog/bindings/audio.lm2#L48859)
- [`audio\ma_resource_manager_data_buffer_result`](../../docs/core_catalog/bindings/audio.lm2#L48864)
- [`audio\ma_resource_manager_data_buffer_seek_to_pcm_frame`](../../docs/core_catalog/bindings/audio.lm2#L44688)
- [`audio\ma_resource_manager_data_buffer_set_looping`](../../docs/core_catalog/bindings/audio.lm2#L44699)
- [`audio\ma_resource_manager_data_buffer_uninit`](../../docs/core_catalog/bindings/audio.lm2#L48869)
- [`audio\ma_resource_manager_data_source_config_init`](../../docs/core_catalog/bindings/audio.lm2#L47345)
- [`audio\ma_resource_manager_data_source_get_available_frames`](../../docs/core_catalog/bindings/audio.lm2#L48984)
- [`audio\ma_resource_manager_data_source_get_cursor_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L49016)
- [`audio\ma_resource_manager_data_source_get_data_format`](../../docs/core_catalog/bindings/audio.lm2#L46554)
- [`audio\ma_resource_manager_data_source_get_length_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L49037)
- [`audio\ma_resource_manager_data_source_init`](../../docs/core_catalog/bindings/audio.lm2#L46892)
- [`audio\ma_resource_manager_data_source_init_copy`](../../docs/core_catalog/bindings/audio.lm2#L50754)
- [`audio\ma_resource_manager_data_source_init_ex`](../../docs/core_catalog/bindings/audio.lm2#L50718)
- [`audio\ma_resource_manager_data_source_init_w`](../../docs/core_catalog/bindings/audio.lm2#L46897)
- [`audio\ma_resource_manager_data_source_is_looping`](../../docs/core_catalog/bindings/audio.lm2#L48942)
- [`audio\ma_resource_manager_data_source_result`](../../docs/core_catalog/bindings/audio.lm2#L48947)
- [`audio\ma_resource_manager_data_source_seek_to_pcm_frame`](../../docs/core_catalog/bindings/audio.lm2#L44726)
- [`audio\ma_resource_manager_data_source_set_looping`](../../docs/core_catalog/bindings/audio.lm2#L44742)
- [`audio\ma_resource_manager_data_source_uninit`](../../docs/core_catalog/bindings/audio.lm2#L48952)
- [`audio\ma_resource_manager_data_stream_get_available_frames`](../../docs/core_catalog/bindings/audio.lm2#L49103)
- [`audio\ma_resource_manager_data_stream_get_cursor_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L49114)
- [`audio\ma_resource_manager_data_stream_get_data_format`](../../docs/core_catalog/bindings/audio.lm2#L46569)
- [`audio\ma_resource_manager_data_stream_get_length_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L49125)
- [`audio\ma_resource_manager_data_stream_init`](../../docs/core_catalog/bindings/audio.lm2#L46873)
- [`audio\ma_resource_manager_data_stream_init_ex`](../../docs/core_catalog/bindings/audio.lm2#L50730)
- [`audio\ma_resource_manager_data_stream_init_w`](../../docs/core_catalog/bindings/audio.lm2#L46878)
- [`audio\ma_resource_manager_data_stream_is_looping`](../../docs/core_catalog/bindings/audio.lm2#L49082)
- [`audio\ma_resource_manager_data_stream_result`](../../docs/core_catalog/bindings/audio.lm2#L49087)
- [`audio\ma_resource_manager_data_stream_seek_to_pcm_frame`](../../docs/core_catalog/bindings/audio.lm2#L44753)
- [`audio\ma_resource_manager_data_stream_set_looping`](../../docs/core_catalog/bindings/audio.lm2#L44764)
- [`audio\ma_resource_manager_data_stream_uninit`](../../docs/core_catalog/bindings/audio.lm2#L49092)
- [`audio\ma_resource_manager_get_log`](../../docs/core_catalog/bindings/audio.lm2#L50679)
- [`audio\ma_resource_manager_init`](../../docs/core_catalog/bindings/audio.lm2#L48706)
- [`audio\ma_resource_manager_next_job`](../../docs/core_catalog/bindings/audio.lm2#L50781)
- [`audio\ma_resource_manager_pipeline_notifications_init`](../../docs/core_catalog/bindings/audio.lm2#L47350)
- [`audio\ma_resource_manager_post_job`](../../docs/core_catalog/bindings/audio.lm2#L50786)
- [`audio\ma_resource_manager_post_job_quit`](../../docs/core_catalog/bindings/audio.lm2#L50684)
- [`audio\ma_resource_manager_process_job`](../../docs/core_catalog/bindings/audio.lm2#L50791)
- [`audio\ma_resource_manager_process_next_job`](../../docs/core_catalog/bindings/audio.lm2#L50689)
- [`audio\ma_resource_manager_register_file`](../../docs/core_catalog/bindings/audio.lm2#L46132)
- [`audio\ma_resource_manager_register_file_w`](../../docs/core_catalog/bindings/audio.lm2#L46137)
- [`audio\ma_resource_manager_uninit`](../../docs/core_catalog/bindings/audio.lm2#L50694)
- [`audio\ma_resource_manager_unregister_data`](../../docs/core_catalog/bindings/audio.lm2#L50802)
- [`audio\ma_resource_manager_unregister_data_w`](../../docs/core_catalog/bindings/audio.lm2#L50807)
- [`audio\ma_resource_manager_unregister_file`](../../docs/core_catalog/bindings/audio.lm2#L50765)
- [`audio\ma_resource_manager_unregister_file_w`](../../docs/core_catalog/bindings/audio.lm2#L50770)


[All operator groups](../operators.en.md) · [Audio](audio.en.md)
