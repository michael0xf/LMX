# Audio

Audio — the cute_sound, dr_flac, dr_mp3, dr_wav, jo_mp1, miniaudio, minimp3, SDL 3 and TinySoundFont libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `audio`.

A PCM frame contains one sample per channel. Sample format, channel count and sample rate define the audio representation; format conversion, resampling and mixing perform distinct tasks.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| dr_wav | [Help](../../docs/core_catalog/bindings/media_dr_wav.help.lmx) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L3359) | Read and write WAV audio and convert packed sample bytes independently of host byte order. |
| jo_mp1 | [Help](../../docs/core_catalog/bindings/media_jo_mp1.help.lmx) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L48441) | MPEG Layer I audio decoding. |
| miniaudio | [Help](../../docs/core_catalog/bindings/media_miniaudio.help.lmx) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L48473) | Create audio devices and process PCM with explicit ownership; scalar gain conversion needs no audio device. |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L68605) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

## Related groups

- [Signal processing](audio-dsp.en.md) — `audio\dsp`.
- [Data over audio](audio-modem.en.md) — `audio\modem`.

## Operations by purpose

| Section | Operations |
| --- | ---: |
| [Devices and streams](audio--devices.en.md) | 89 |
| [Audio engine and processing graph](audio--engine.en.md) | 83 |
| [Files, containers and seeking](audio--files.en.md) | 61 |
| [Reading and decoding](audio--decoding.en.md) | 143 |
| [Buffers and data sources](audio--buffers.en.md) | 146 |
| [Sample formats and channels](audio--conversion.en.md) | 91 |
| [Filters and effects](audio--filters.en.md) | 159 |
| [Synthesis and instruments](audio--synthesis.en.md) | 78 |
| [Spatial audio](audio--spatial.en.md) | 136 |
| [Playback and sound control](audio--sound.en.md) | 126 |
| [Memory, synchronization and diagnostics](audio--utilities.en.md) | 66 |

## Contents

- [Writing and encoding](#purpose-encoding)
- [Resampling](#purpose-resampling)
- [Mixing and sample processing](#purpose-mixing)

<a id="purpose-encoding"></a>
## Writing and encoding

An encoder accepts PCM in the agreed format and writes a stream or container. Closing the object at the end of recording allows container metadata to be finalized.

| Arguments | Meaning and use |
| --- | --- |
| `pWav`, `pEncoder` | Open encoder or WAV-file state, retained between writes. |
| `pFormat`, `pConfig` | Encoded-stream format: encoding, channels, sample rate and bit depth. |
| `filename`, `pFilePath`, `pVFS`, `onWrite`, `onSeek`, `pUserData` | File, virtual I/O or write/seek callbacks with user data. |
| `pData`, `framesToWrite`, `totalSampleCount`, `totalPCMFrameCount` | `pData` is the data to write; `framesToWrite` and `totalPCMFrameCount` count frames, while `totalSampleCount` counts individual samples across all channels. |
| `ppData`, `pDataSize` | Memory writers return the encoded buffer address and size here. |
| `pMetadata`, `metadataCount` | WAV metadata array and its element count. |

- [`audio\drwav_init_file_write`](../../docs/core_catalog/bindings/audio.lm2#L69916)
- [`audio\drwav_init_file_write_sequential`](../../docs/core_catalog/bindings/audio.lm2#L69917)
- [`audio\drwav_init_file_write_sequential_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L69918)
- [`audio\drwav_init_file_write_sequential_pcm_frames_w`](../../docs/core_catalog/bindings/audio.lm2#L69919)
- [`audio\drwav_init_file_write_sequential_w`](../../docs/core_catalog/bindings/audio.lm2#L69920)
- [`audio\drwav_init_file_write_w`](../../docs/core_catalog/bindings/audio.lm2#L69921)
- [`audio\drwav_init_memory_write`](../../docs/core_catalog/bindings/audio.lm2#L69925)
- [`audio\drwav_init_memory_write_sequential`](../../docs/core_catalog/bindings/audio.lm2#L69926)
- [`audio\drwav_init_memory_write_sequential_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L69927)
- [`audio\drwav_init_write`](../../docs/core_catalog/bindings/audio.lm2#L69929)
- [`audio\drwav_init_write_sequential`](../../docs/core_catalog/bindings/audio.lm2#L69930)
- [`audio\drwav_init_write_sequential_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L69931)
- [`audio\drwav_init_write_with_metadata`](../../docs/core_catalog/bindings/audio.lm2#L69932)
- [`audio\drwav_target_write_size_bytes`](../../docs/core_catalog/bindings/audio.lm2#L69970)
- [`audio\drwav_write_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L69977)
- [`audio\drwav_write_pcm_frames_be`](../../docs/core_catalog/bindings/audio.lm2#L69978)
- [`audio\drwav_write_pcm_frames_le`](../../docs/core_catalog/bindings/audio.lm2#L69979)
- [`audio\drwav_write_raw`](../../docs/core_catalog/bindings/audio.lm2#L69980)
- [`audio\jo_read_mp1`](../../docs/core_catalog/bindings/audio.lm2#L69981)
- [`audio\ma_encoder_config_init`](../../docs/core_catalog/bindings/audio.lm2#L70234)
- [`audio\ma_encoder_init`](../../docs/core_catalog/bindings/audio.lm2#L70235)
- [`audio\ma_encoder_init_file`](../../docs/core_catalog/bindings/audio.lm2#L70236)
- [`audio\ma_encoder_init_file_w`](../../docs/core_catalog/bindings/audio.lm2#L70237)
- [`audio\ma_encoder_init_vfs`](../../docs/core_catalog/bindings/audio.lm2#L70238)
- [`audio\ma_encoder_init_vfs_w`](../../docs/core_catalog/bindings/audio.lm2#L70239)
- [`audio\ma_encoder_uninit`](../../docs/core_catalog/bindings/audio.lm2#L70240)
- [`audio\ma_encoder_write_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L70241)
- [`audio\ma_resource_manager_register_encoded_data`](../../docs/core_catalog/bindings/audio.lm2#L70669)
- [`audio\ma_resource_manager_register_encoded_data_w`](../../docs/core_catalog/bindings/audio.lm2#L70670)

<a id="example-capi_dd7db9a5c2d6654c"></a>
### Example: `audio\jo_read_mp1`

Reject the sync-like header FF F0 00 00 followed by four zero bytes because it is not a supported Layer I header.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: audio\jo_mp1\prepared\jo_read_mp1(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `input` | Eight readable bytes [255,240,0,0,0,0,0,0]. |
| `inputSize` | `8` — Actual input size. |
| `output` | Writable slot for a native short pointer, initialized to null; no existing allocation may be discarded here. |
| `outputSize` | Writable native int initialized to 99. |
| `hz` | Writable native int initialized to 99. |
| `channels` | Writable native int initialized to 99. |

The example check expects: `0`.

[LMX example](../../docs/core_catalog/bindings/media_jo_mp1.help.lmx#L66) · [LMX test](../../docs/core_catalog/bindings/media_jo_mp1.help.lmx#L87)


<a id="purpose-resampling"></a>
## Resampling

Output-frame count depends on the rate ratio and converter state. Send successive blocks to the same object and use its reported input and output counts.

| Arguments | Meaning and use |
| --- | --- |
| `pResampler` | Resampler state, retaining processing history between blocks. |
| `format`, `channels`, `sampleRateIn`, `sampleRateOut` | Sample format, channel count and sample rate in Hz; In/Out variants specify the two sides of a conversion. |
| `pFramesIn`, `pFramesOut` | Input and output PCM buffers. |
| `pFrameCountIn`, `pFrameCountOut` | On input, available/requested frames; on return, input frames consumed and output frames written. |
| `sampleRateIn`, `sampleRateOut`, `ratioInOut`, `ratio` | The rate ratio is input/output; sample rates are in Hz. |
| `pConfig`, `pAllocationCallbacks`, `pHeap`, `pHeapSizeInBytes` | `pConfig` provides settings. `pAllocationCallbacks` controls allocation; preallocated-heap variants first query the size through `pHeapSizeInBytes`. |

- [`audio\ma_linear_resampler_config_init`](../../docs/core_catalog/bindings/audio.lm2#L70371)
- [`audio\ma_linear_resampler_get_expected_output_frame_count`](../../docs/core_catalog/bindings/audio.lm2#L70372)
- [`audio\ma_linear_resampler_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L70373)
- [`audio\ma_linear_resampler_get_input_latency`](../../docs/core_catalog/bindings/audio.lm2#L70374)
- [`audio\ma_linear_resampler_get_output_latency`](../../docs/core_catalog/bindings/audio.lm2#L70375)
- [`audio\ma_linear_resampler_get_required_input_frame_count`](../../docs/core_catalog/bindings/audio.lm2#L70376)
- [`audio\ma_linear_resampler_init`](../../docs/core_catalog/bindings/audio.lm2#L70377)
- [`audio\ma_linear_resampler_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L70378)
- [`audio\ma_linear_resampler_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L70379)
- [`audio\ma_linear_resampler_reset`](../../docs/core_catalog/bindings/audio.lm2#L70380)
- [`audio\ma_linear_resampler_set_rate`](../../docs/core_catalog/bindings/audio.lm2#L70381)
- [`audio\ma_linear_resampler_set_rate_ratio`](../../docs/core_catalog/bindings/audio.lm2#L70382)
- [`audio\ma_linear_resampler_uninit`](../../docs/core_catalog/bindings/audio.lm2#L70383)
- [`audio\ma_resampler_config_init`](../../docs/core_catalog/bindings/audio.lm2#L70603)
- [`audio\ma_resampler_get_expected_output_frame_count`](../../docs/core_catalog/bindings/audio.lm2#L70604)
- [`audio\ma_resampler_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L70605)
- [`audio\ma_resampler_get_input_latency`](../../docs/core_catalog/bindings/audio.lm2#L70606)
- [`audio\ma_resampler_get_output_latency`](../../docs/core_catalog/bindings/audio.lm2#L70607)
- [`audio\ma_resampler_get_required_input_frame_count`](../../docs/core_catalog/bindings/audio.lm2#L70608)
- [`audio\ma_resampler_init`](../../docs/core_catalog/bindings/audio.lm2#L70609)
- [`audio\ma_resampler_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L70610)
- [`audio\ma_resampler_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L70611)
- [`audio\ma_resampler_reset`](../../docs/core_catalog/bindings/audio.lm2#L70612)
- [`audio\ma_resampler_set_rate`](../../docs/core_catalog/bindings/audio.lm2#L70613)
- [`audio\ma_resampler_set_rate_ratio`](../../docs/core_catalog/bindings/audio.lm2#L70614)
- [`audio\ma_resampler_uninit`](../../docs/core_catalog/bindings/audio.lm2#L70615)

<a id="purpose-mixing"></a>
## Mixing and sample processing

| Arguments | Meaning and use |
| --- | --- |
| `pDst`, `pSrc`, `dst`, `src`, `pFramesIn`, `pFramesOut`, `pSamplesIn`, `pSamplesOut` | Source and destination buffers; mixing operations add a contribution to existing destination data. |
| `pFrames`, `pSamples` | Data modified in place by scaling operations. |
| `frameCount`, `channels`, `sampleCount`, `count` | `frameCount × channels` gives the sample count; `sampleCount`/`count` in sample operations already count individual values. |
| `factor`, `volume` | Amplitude multiplier; `volume` is linear gain. |
| `format`, `len` | Sample format; `SDL_MixAudio` measures `len` in bytes. |

- [`audio\MixAudio`](../../docs/core_catalog/bindings/audio.lm2#L69751)
- [`audio\SetAudioPostmixCallback`](../../docs/core_catalog/bindings/audio.lm2#L69762) — Set a callback that fires when data is about to be fed to an audio device.
- [`audio\ma_apply_volume_factor_f32`](../../docs/core_catalog/bindings/audio.lm2#L69984)
- [`audio\ma_apply_volume_factor_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L69985)
- [`audio\ma_apply_volume_factor_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L69986)
- [`audio\ma_apply_volume_factor_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L69987)
- [`audio\ma_apply_volume_factor_pcm_frames_s24`](../../docs/core_catalog/bindings/audio.lm2#L69988)
- [`audio\ma_apply_volume_factor_pcm_frames_s32`](../../docs/core_catalog/bindings/audio.lm2#L69989)
- [`audio\ma_apply_volume_factor_pcm_frames_u8`](../../docs/core_catalog/bindings/audio.lm2#L69990)
- [`audio\ma_apply_volume_factor_s16`](../../docs/core_catalog/bindings/audio.lm2#L69991)
- [`audio\ma_apply_volume_factor_s24`](../../docs/core_catalog/bindings/audio.lm2#L69992)
- [`audio\ma_apply_volume_factor_s32`](../../docs/core_catalog/bindings/audio.lm2#L69993)
- [`audio\ma_apply_volume_factor_u8`](../../docs/core_catalog/bindings/audio.lm2#L69994)
- [`audio\ma_blend_f32`](../../docs/core_catalog/bindings/audio.lm2#L70040)
- [`audio\ma_clip_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L70085)
- [`audio\ma_clip_samples_f32`](../../docs/core_catalog/bindings/audio.lm2#L70086)
- [`audio\ma_clip_samples_s16`](../../docs/core_catalog/bindings/audio.lm2#L70087)
- [`audio\ma_clip_samples_s24`](../../docs/core_catalog/bindings/audio.lm2#L70088)
- [`audio\ma_clip_samples_s32`](../../docs/core_catalog/bindings/audio.lm2#L70089)
- [`audio\ma_clip_samples_u8`](../../docs/core_catalog/bindings/audio.lm2#L70090)
- [`audio\ma_copy_and_apply_volume_and_clip_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L70103)
- [`audio\ma_copy_and_apply_volume_and_clip_samples_f32`](../../docs/core_catalog/bindings/audio.lm2#L70104)
- [`audio\ma_copy_and_apply_volume_and_clip_samples_s16`](../../docs/core_catalog/bindings/audio.lm2#L70105)
- [`audio\ma_copy_and_apply_volume_and_clip_samples_s24`](../../docs/core_catalog/bindings/audio.lm2#L70106)
- [`audio\ma_copy_and_apply_volume_and_clip_samples_s32`](../../docs/core_catalog/bindings/audio.lm2#L70107)
- [`audio\ma_copy_and_apply_volume_and_clip_samples_u8`](../../docs/core_catalog/bindings/audio.lm2#L70108)
- [`audio\ma_copy_and_apply_volume_factor_f32`](../../docs/core_catalog/bindings/audio.lm2#L70109)
- [`audio\ma_copy_and_apply_volume_factor_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L70110)
- [`audio\ma_copy_and_apply_volume_factor_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L70111)
- [`audio\ma_copy_and_apply_volume_factor_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L70112)
- [`audio\ma_copy_and_apply_volume_factor_pcm_frames_s24`](../../docs/core_catalog/bindings/audio.lm2#L70113)
- [`audio\ma_copy_and_apply_volume_factor_pcm_frames_s32`](../../docs/core_catalog/bindings/audio.lm2#L70114)
- [`audio\ma_copy_and_apply_volume_factor_pcm_frames_u8`](../../docs/core_catalog/bindings/audio.lm2#L70115)
- [`audio\ma_copy_and_apply_volume_factor_per_channel_f32`](../../docs/core_catalog/bindings/audio.lm2#L70116)
- [`audio\ma_copy_and_apply_volume_factor_s16`](../../docs/core_catalog/bindings/audio.lm2#L70117)
- [`audio\ma_copy_and_apply_volume_factor_s24`](../../docs/core_catalog/bindings/audio.lm2#L70118)
- [`audio\ma_copy_and_apply_volume_factor_s32`](../../docs/core_catalog/bindings/audio.lm2#L70119)
- [`audio\ma_copy_and_apply_volume_factor_u8`](../../docs/core_catalog/bindings/audio.lm2#L70120)
- [`audio\ma_copy_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L70121)
- [`audio\ma_mix_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L70437)
- [`audio\ma_volume_db_to_linear`](../../docs/core_catalog/bindings/audio.lm2#L70905)
- [`audio\ma_volume_linear_to_db`](../../docs/core_catalog/bindings/audio.lm2#L70906)

<a id="example-capi_9a2f8cee60c4d8f0"></a>
### Example: `audio\ma_volume_db_to_linear`

Zero decibels corresponds to linear amplitude gain 1.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: audio\miniaudio\prepared\ma_volume_db_to_linear(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `gain` | `0.0` — Gain in decibels. |

The example check expects: `1.0`.

[LMX example](../../docs/core_catalog/bindings/media_miniaudio.help.lmx#L50) · [LMX test](../../docs/core_catalog/bindings/media_miniaudio.help.lmx#L66)


[All operator groups](../operators.en.md)
