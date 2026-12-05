# Audio

Audio — the cute_sound, dr_flac, dr_mp3, dr_wav, jo_mp1, miniaudio, minimp3, SDL 3 and TinySoundFont libraries.

[All operator groups](../operators.en.md)

Group: `audio`.

A PCM frame contains one sample per channel. Sample format, channel count and sample rate define the audio representation; format conversion, resampling and mixing perform distinct tasks.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| dr_wav | [Help](../../docs/core_catalog/bindings/media_dr_wav.help.lmx) | [Adapters](../../docs/core_catalog/bindings/media_dr_wav.lm3) | Read and write WAV audio and convert packed sample bytes independently of host byte order. |
| jo_mp1 | [Help](../../docs/core_catalog/bindings/media_jo_mp1.help.lmx) | [Adapters](../../docs/core_catalog/bindings/media_jo_mp1.lm3) | MPEG Layer I audio decoding. |
| miniaudio | [Help](../../docs/core_catalog/bindings/media_miniaudio.help.lmx) | [Adapters](../../docs/core_catalog/bindings/media_miniaudio.lm3) | Create audio devices and process PCM with explicit ownership; scalar gain conversion needs no audio device. |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Adapters](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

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

- `audio\drwav_init_file_write`
- `audio\drwav_init_file_write_sequential`
- `audio\drwav_init_file_write_sequential_pcm_frames`
- `audio\drwav_init_file_write_sequential_pcm_frames_w`
- `audio\drwav_init_file_write_sequential_w`
- `audio\drwav_init_file_write_w`
- `audio\drwav_init_memory_write`
- `audio\drwav_init_memory_write_sequential`
- `audio\drwav_init_memory_write_sequential_pcm_frames`
- `audio\drwav_init_write`
- `audio\drwav_init_write_sequential`
- `audio\drwav_init_write_sequential_pcm_frames`
- `audio\drwav_init_write_with_metadata`
- `audio\drwav_target_write_size_bytes`
- `audio\drwav_write_pcm_frames`
- `audio\drwav_write_pcm_frames_be`
- `audio\drwav_write_pcm_frames_le`
- `audio\drwav_write_raw`
- `audio\jo_read_mp1`
- `audio\ma_encoder_config_init`
- `audio\ma_encoder_init`
- `audio\ma_encoder_init_file`
- `audio\ma_encoder_init_file_w`
- `audio\ma_encoder_init_vfs`
- `audio\ma_encoder_init_vfs_w`
- `audio\ma_encoder_uninit`
- `audio\ma_encoder_write_pcm_frames`
- `audio\ma_resource_manager_register_encoded_data`
- `audio\ma_resource_manager_register_encoded_data_w`

<a id="example-capi_dd7db9a5c2d6654c"></a>
### Example: `audio\jo_read_mp1`

Reject the sync-like header FF F0 00 00 followed by four zero bytes because it is not a supported Layer I header.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_media_jo_mp1\capi_dd7db9a5c2d6654c(request := activeRequest)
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

[LMX example](../../docs/core_catalog/bindings/media_jo_mp1.help.lmx#L64) · [LMX test](../../docs/core_catalog/bindings/media_jo_mp1.help.lmx#L86)


<a id="purpose-resampling"></a>
## Resampling

Output-frame count depends on the rate ratio and converter state. Send successive blocks to the same object and use its reported input and output counts.

- `audio\ma_linear_resampler_config_init`
- `audio\ma_linear_resampler_get_expected_output_frame_count`
- `audio\ma_linear_resampler_get_heap_size`
- `audio\ma_linear_resampler_get_input_latency`
- `audio\ma_linear_resampler_get_output_latency`
- `audio\ma_linear_resampler_get_required_input_frame_count`
- `audio\ma_linear_resampler_init`
- `audio\ma_linear_resampler_init_preallocated`
- `audio\ma_linear_resampler_process_pcm_frames`
- `audio\ma_linear_resampler_reset`
- `audio\ma_linear_resampler_set_rate`
- `audio\ma_linear_resampler_set_rate_ratio`
- `audio\ma_linear_resampler_uninit`
- `audio\ma_resampler_config_init`
- `audio\ma_resampler_get_expected_output_frame_count`
- `audio\ma_resampler_get_heap_size`
- `audio\ma_resampler_get_input_latency`
- `audio\ma_resampler_get_output_latency`
- `audio\ma_resampler_get_required_input_frame_count`
- `audio\ma_resampler_init`
- `audio\ma_resampler_init_preallocated`
- `audio\ma_resampler_process_pcm_frames`
- `audio\ma_resampler_reset`
- `audio\ma_resampler_set_rate`
- `audio\ma_resampler_set_rate_ratio`
- `audio\ma_resampler_uninit`

<a id="purpose-mixing"></a>
## Mixing and sample processing

- `audio\SDL_MixAudio`
- `audio\SDL_SetAudioPostmixCallback` — Set a callback that fires when data is about to be fed to an audio device.
- `audio\ma_apply_volume_factor_f32`
- `audio\ma_apply_volume_factor_pcm_frames`
- `audio\ma_apply_volume_factor_pcm_frames_f32`
- `audio\ma_apply_volume_factor_pcm_frames_s16`
- `audio\ma_apply_volume_factor_pcm_frames_s24`
- `audio\ma_apply_volume_factor_pcm_frames_s32`
- `audio\ma_apply_volume_factor_pcm_frames_u8`
- `audio\ma_apply_volume_factor_s16`
- `audio\ma_apply_volume_factor_s24`
- `audio\ma_apply_volume_factor_s32`
- `audio\ma_apply_volume_factor_u8`
- `audio\ma_blend_f32`
- `audio\ma_clip_pcm_frames`
- `audio\ma_clip_samples_f32`
- `audio\ma_clip_samples_s16`
- `audio\ma_clip_samples_s24`
- `audio\ma_clip_samples_s32`
- `audio\ma_clip_samples_u8`
- `audio\ma_copy_and_apply_volume_and_clip_pcm_frames`
- `audio\ma_copy_and_apply_volume_and_clip_samples_f32`
- `audio\ma_copy_and_apply_volume_and_clip_samples_s16`
- `audio\ma_copy_and_apply_volume_and_clip_samples_s24`
- `audio\ma_copy_and_apply_volume_and_clip_samples_s32`
- `audio\ma_copy_and_apply_volume_and_clip_samples_u8`
- `audio\ma_copy_and_apply_volume_factor_f32`
- `audio\ma_copy_and_apply_volume_factor_pcm_frames`
- `audio\ma_copy_and_apply_volume_factor_pcm_frames_f32`
- `audio\ma_copy_and_apply_volume_factor_pcm_frames_s16`
- `audio\ma_copy_and_apply_volume_factor_pcm_frames_s24`
- `audio\ma_copy_and_apply_volume_factor_pcm_frames_s32`
- `audio\ma_copy_and_apply_volume_factor_pcm_frames_u8`
- `audio\ma_copy_and_apply_volume_factor_per_channel_f32`
- `audio\ma_copy_and_apply_volume_factor_s16`
- `audio\ma_copy_and_apply_volume_factor_s24`
- `audio\ma_copy_and_apply_volume_factor_s32`
- `audio\ma_copy_and_apply_volume_factor_u8`
- `audio\ma_copy_pcm_frames`
- `audio\ma_mix_pcm_frames_f32`
- `audio\ma_volume_db_to_linear`
- `audio\ma_volume_linear_to_db`

<a id="example-capi_9a2f8cee60c4d8f0"></a>
### Example: `audio\ma_volume_db_to_linear`

Zero decibels corresponds to linear amplitude gain 1.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_media_miniaudio\capi_9a2f8cee60c4d8f0(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `gain` | `0.0` — Gain in decibels. |

The example check expects: `1.0`.

[LMX example](../../docs/core_catalog/bindings/media_miniaudio.help.lmx#L48) · [LMX test](../../docs/core_catalog/bindings/media_miniaudio.help.lmx#L65)


[All operator groups](../operators.en.md)
