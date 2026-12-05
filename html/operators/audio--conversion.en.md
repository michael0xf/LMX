# Sample formats and channels

Sample formats and channels — the miniaudio and SDL 3 libraries.

[All operator groups](../operators.en.md) · [Audio](audio.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `audio`.

Format conversion changes sample representation; channel conversion changes channel count or order. A general data converter combines these steps with resampling and reports the numbers of input and output frames processed.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| miniaudio | [Help](../../docs/core_catalog/bindings/media_miniaudio.help.lmx) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L48473) | Create audio devices and process PCM with explicit ownership; scalar gain conversion needs no audio device. |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L68605) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

<a id="purpose-conversion"></a>
## Sample formats and channels


<a id="family-audio-convert"></a>
### Sample format

| Arguments | Meaning and use |
| --- | --- |
| `pFramesIn`, `pFramesOut`, `pIn`, `pOut` | Input and output PCM data; size the buffers for the format, channels and requested frame or sample count. |
| `format`, `formatIn`, `formatOut`, `channels`, `channelsIn`, `channelsOut`, `sampleRateIn`, `sampleRateOut` | Sample format, channel count and sample rate in Hz; In/Out variants specify the two sides of a conversion. |
| `count`, `frameCount`, `frameCountIn`, `frameCountOut`, `offsetInFrames` | `count` in sample-format conversion counts individual samples; `Frames` parameters and `frameCount` count PCM frames. |
| `ditherMode` | Dithering mode when reducing bit depth. |
| `pConverter`, `pConfig` | Converter state and input/output format settings. |

- [`audio\ConvertAudioSamples`](../../docs/core_catalog/bindings/audio.lm2#L69721) — Convert some audio data of one format to another format.
- [`audio\GetAudioFormatName`](../../docs/core_catalog/bindings/audio.lm2#L69730) — Get the human readable name of an audio format.
- [`audio\GetSilenceValueForFormat`](../../docs/core_catalog/bindings/audio.lm2#L69745) — Get the appropriate memset value for silencing an audio format.
- [`audio\ma_convert_frames`](../../docs/core_catalog/bindings/audio.lm2#L70100)
- [`audio\ma_convert_frames_ex`](../../docs/core_catalog/bindings/audio.lm2#L70101)
- [`audio\ma_convert_pcm_frames_format`](../../docs/core_catalog/bindings/audio.lm2#L70102)
- [`audio\ma_data_converter_config_init`](../../docs/core_catalog/bindings/audio.lm2#L70122)
- [`audio\ma_data_converter_config_init_default`](../../docs/core_catalog/bindings/audio.lm2#L70123)
- [`audio\ma_data_converter_get_expected_output_frame_count`](../../docs/core_catalog/bindings/audio.lm2#L70124)
- [`audio\ma_data_converter_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L70125)
- [`audio\ma_data_converter_get_input_channel_map`](../../docs/core_catalog/bindings/audio.lm2#L70126)
- [`audio\ma_data_converter_get_input_latency`](../../docs/core_catalog/bindings/audio.lm2#L70127)
- [`audio\ma_data_converter_get_output_channel_map`](../../docs/core_catalog/bindings/audio.lm2#L70128)
- [`audio\ma_data_converter_get_output_latency`](../../docs/core_catalog/bindings/audio.lm2#L70129)
- [`audio\ma_data_converter_get_required_input_frame_count`](../../docs/core_catalog/bindings/audio.lm2#L70130)
- [`audio\ma_data_converter_init`](../../docs/core_catalog/bindings/audio.lm2#L70131)
- [`audio\ma_data_converter_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L70132)
- [`audio\ma_data_converter_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L70133)
- [`audio\ma_data_converter_reset`](../../docs/core_catalog/bindings/audio.lm2#L70134)
- [`audio\ma_data_converter_set_rate`](../../docs/core_catalog/bindings/audio.lm2#L70135)
- [`audio\ma_data_converter_set_rate_ratio`](../../docs/core_catalog/bindings/audio.lm2#L70136)
- [`audio\ma_data_converter_uninit`](../../docs/core_catalog/bindings/audio.lm2#L70137)
- [`audio\ma_deinterleave_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L70188)
- [`audio\ma_get_bytes_per_frame`](../../docs/core_catalog/bindings/audio.lm2#L70315)
- [`audio\ma_get_bytes_per_sample`](../../docs/core_catalog/bindings/audio.lm2#L70316)
- [`audio\ma_get_format_name`](../../docs/core_catalog/bindings/audio.lm2#L70318)
- [`audio\ma_interleave_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L70359)
- [`audio\ma_offset_pcm_frames_const_ptr`](../../docs/core_catalog/bindings/audio.lm2#L70495)
- [`audio\ma_offset_pcm_frames_const_ptr_f32`](../../docs/core_catalog/bindings/audio.lm2#L70496)
- [`audio\ma_offset_pcm_frames_ptr`](../../docs/core_catalog/bindings/audio.lm2#L70497)
- [`audio\ma_offset_pcm_frames_ptr_f32`](../../docs/core_catalog/bindings/audio.lm2#L70498)
- [`audio\ma_pcm_convert`](../../docs/core_catalog/bindings/audio.lm2#L70522)
- [`audio\ma_pcm_f32_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L70523)
- [`audio\ma_pcm_f32_to_s24`](../../docs/core_catalog/bindings/audio.lm2#L70524)
- [`audio\ma_pcm_f32_to_s32`](../../docs/core_catalog/bindings/audio.lm2#L70525)
- [`audio\ma_pcm_f32_to_u8`](../../docs/core_catalog/bindings/audio.lm2#L70526)
- [`audio\ma_pcm_s16_to_f32`](../../docs/core_catalog/bindings/audio.lm2#L70548)
- [`audio\ma_pcm_s16_to_s24`](../../docs/core_catalog/bindings/audio.lm2#L70549)
- [`audio\ma_pcm_s16_to_s32`](../../docs/core_catalog/bindings/audio.lm2#L70550)
- [`audio\ma_pcm_s16_to_u8`](../../docs/core_catalog/bindings/audio.lm2#L70551)
- [`audio\ma_pcm_s24_to_f32`](../../docs/core_catalog/bindings/audio.lm2#L70552)
- [`audio\ma_pcm_s24_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L70553)
- [`audio\ma_pcm_s24_to_s32`](../../docs/core_catalog/bindings/audio.lm2#L70554)
- [`audio\ma_pcm_s24_to_u8`](../../docs/core_catalog/bindings/audio.lm2#L70555)
- [`audio\ma_pcm_s32_to_f32`](../../docs/core_catalog/bindings/audio.lm2#L70556)
- [`audio\ma_pcm_s32_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L70557)
- [`audio\ma_pcm_s32_to_s24`](../../docs/core_catalog/bindings/audio.lm2#L70558)
- [`audio\ma_pcm_s32_to_u8`](../../docs/core_catalog/bindings/audio.lm2#L70559)
- [`audio\ma_pcm_u8_to_f32`](../../docs/core_catalog/bindings/audio.lm2#L70560)
- [`audio\ma_pcm_u8_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L70561)
- [`audio\ma_pcm_u8_to_s24`](../../docs/core_catalog/bindings/audio.lm2#L70562)
- [`audio\ma_pcm_u8_to_s32`](../../docs/core_catalog/bindings/audio.lm2#L70563)
- [`audio\ma_silence_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L70683)


<a id="family-audio-channels"></a>
### Channels and channel maps

| Arguments | Meaning and use |
| --- | --- |
| `pConverter`, `pConfig` | Channel-converter state and settings. |
| `channels`, `channelsIn`, `channelsOut` | Input/output PCM channel counts. |
| `pChannelMap`, `pChannelMapIn`, `pChannelMapOut`, `channelMapCap`, `channelMapCapOut` | Arrays describing channel positions and their element capacities. |
| `pIn`, `pOut`, `pFramesIn`, `pFramesOut`, `frameCount` | Buffers and PCM-frame count; input and output frames have their respective channel counts. |
| `mixingMode` | Mixing rule when channel layouts differ. |
| `pConfig`, `pAllocationCallbacks`, `pHeap`, `pHeapSizeInBytes` | `pConfig` provides settings. `pAllocationCallbacks` controls allocation; preallocated-heap variants first query the size through `pHeapSizeInBytes`. |

- [`audio\ma_channel_converter_config_init`](../../docs/core_catalog/bindings/audio.lm2#L70065)
- [`audio\ma_channel_converter_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L70066)
- [`audio\ma_channel_converter_get_input_channel_map`](../../docs/core_catalog/bindings/audio.lm2#L70067)
- [`audio\ma_channel_converter_get_output_channel_map`](../../docs/core_catalog/bindings/audio.lm2#L70068)
- [`audio\ma_channel_converter_init`](../../docs/core_catalog/bindings/audio.lm2#L70069)
- [`audio\ma_channel_converter_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L70070)
- [`audio\ma_channel_converter_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L70071)
- [`audio\ma_channel_converter_uninit`](../../docs/core_catalog/bindings/audio.lm2#L70072)
- [`audio\ma_channel_map_copy`](../../docs/core_catalog/bindings/audio.lm2#L70074)
- [`audio\ma_channel_map_copy_or_default`](../../docs/core_catalog/bindings/audio.lm2#L70075)
- [`audio\ma_channel_map_get_channel`](../../docs/core_catalog/bindings/audio.lm2#L70077)
- [`audio\ma_channel_map_init_blank`](../../docs/core_catalog/bindings/audio.lm2#L70078)
- [`audio\ma_channel_map_init_standard`](../../docs/core_catalog/bindings/audio.lm2#L70079)
- [`audio\ma_channel_map_is_blank`](../../docs/core_catalog/bindings/audio.lm2#L70080)
- [`audio\ma_channel_map_is_equal`](../../docs/core_catalog/bindings/audio.lm2#L70081)
- [`audio\ma_channel_map_is_valid`](../../docs/core_catalog/bindings/audio.lm2#L70082)
- [`audio\ma_channel_map_to_string`](../../docs/core_catalog/bindings/audio.lm2#L70083)


<a id="family-audio-ring"></a>
### Ring buffers

| Arguments | Meaning and use |
| --- | --- |
| `pRB` | Ring-buffer state with separate read and write positions. |
| `bufferSizeInFrames`, `sizeInFrames`, `subbufferSizeInFrames`, `subbufferStrideInFrames`, `offsetInFrames` | Sizes, offsets and subbuffer stride are measured in PCM frames. |
| `ppBufferOut`, `pSizeInFrames` | `acquire` takes the requested size and returns an available contiguous region and its actual size. |
| `pBuffer` | For `commit`, pass the region returned by `acquire`; the supplied count advances the read or write position. |
| `subbufferCount`, `subbufferIndex` | Number of subbuffers and index of the desired subbuffer. |
| `pOptionalPreallocatedBuffer`, `pAllocationCallbacks` | Preallocated storage or callbacks used to allocate it. |
| `format`, `channels`, `sampleRate` | Sample format, channel count and sample rate in Hz; In/Out variants specify the two sides of a conversion. |

- [`audio\ma_pcm_rb_acquire_read`](../../docs/core_catalog/bindings/audio.lm2#L70527)
- [`audio\ma_pcm_rb_acquire_write`](../../docs/core_catalog/bindings/audio.lm2#L70528)
- [`audio\ma_pcm_rb_available_read`](../../docs/core_catalog/bindings/audio.lm2#L70529)
- [`audio\ma_pcm_rb_available_write`](../../docs/core_catalog/bindings/audio.lm2#L70530)
- [`audio\ma_pcm_rb_commit_read`](../../docs/core_catalog/bindings/audio.lm2#L70531)
- [`audio\ma_pcm_rb_commit_write`](../../docs/core_catalog/bindings/audio.lm2#L70532)
- [`audio\ma_pcm_rb_get_channels`](../../docs/core_catalog/bindings/audio.lm2#L70533)
- [`audio\ma_pcm_rb_get_format`](../../docs/core_catalog/bindings/audio.lm2#L70534)
- [`audio\ma_pcm_rb_get_sample_rate`](../../docs/core_catalog/bindings/audio.lm2#L70535)
- [`audio\ma_pcm_rb_get_subbuffer_offset`](../../docs/core_catalog/bindings/audio.lm2#L70536)
- [`audio\ma_pcm_rb_get_subbuffer_ptr`](../../docs/core_catalog/bindings/audio.lm2#L70537)
- [`audio\ma_pcm_rb_get_subbuffer_size`](../../docs/core_catalog/bindings/audio.lm2#L70538)
- [`audio\ma_pcm_rb_get_subbuffer_stride`](../../docs/core_catalog/bindings/audio.lm2#L70539)
- [`audio\ma_pcm_rb_init`](../../docs/core_catalog/bindings/audio.lm2#L70540)
- [`audio\ma_pcm_rb_init_ex`](../../docs/core_catalog/bindings/audio.lm2#L70541)
- [`audio\ma_pcm_rb_pointer_distance`](../../docs/core_catalog/bindings/audio.lm2#L70542)
- [`audio\ma_pcm_rb_reset`](../../docs/core_catalog/bindings/audio.lm2#L70543)
- [`audio\ma_pcm_rb_seek_read`](../../docs/core_catalog/bindings/audio.lm2#L70544)
- [`audio\ma_pcm_rb_seek_write`](../../docs/core_catalog/bindings/audio.lm2#L70545)
- [`audio\ma_pcm_rb_set_sample_rate`](../../docs/core_catalog/bindings/audio.lm2#L70546)
- [`audio\ma_pcm_rb_uninit`](../../docs/core_catalog/bindings/audio.lm2#L70547)


[All operator groups](../operators.en.md) · [Audio](audio.en.md)
