# Reading and decoding

Reading and decoding — the cute_sound, dr_flac, dr_mp3, dr_wav, miniaudio, minimp3 and SDL 3 libraries.

[All operator groups](../operators.en.md) · [Audio](audio.en.md)

Group: `audio`.

A decoder reads compressed bytes from memory, a file or read methods and writes PCM to an output buffer. The returned frame count gives the amount actually produced; the next read continues using the same decoder state.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| cute_sound | [Help](../../docs/core_catalog/bindings/bundles_extra_cute_sound.help.lmx) | [Adapters](../../docs/core_catalog/bindings/bundles_extra_cute_sound.lm3) | Load audio sources and schedule playback/mixing through owned engine objects. |
| dr_flac | [Help](../../docs/core_catalog/bindings/media_dr_flac.help.lmx) | [Adapters](../../docs/core_catalog/bindings/media_dr_flac.lm3) | Decode FLAC from explicit streams or memory and seek in PCM frames rather than interleaved individual samples. |
| dr_mp3 | [Help](../../docs/core_catalog/bindings/media_dr_mp3.help.lmx) | [Adapters](../../docs/core_catalog/bindings/media_dr_mp3.lm3) | Decode MPEG audio frames using explicit decoder state and caller-owned PCM storage. |
| dr_wav | [Help](../../docs/core_catalog/bindings/media_dr_wav.help.lmx) | [Adapters](../../docs/core_catalog/bindings/media_dr_wav.lm3) | Read and write WAV audio and convert packed sample bytes independently of host byte order. |
| miniaudio | [Help](../../docs/core_catalog/bindings/media_miniaudio.help.lmx) | [Adapters](../../docs/core_catalog/bindings/media_miniaudio.lm3) | Create audio devices and process PCM with explicit ownership; scalar gain conversion needs no audio device. |
| minimp3 | [Help](../../docs/core_catalog/bindings/media_minimp3.help.lmx) | [Adapters](../../docs/core_catalog/bindings/media_minimp3.lm3) | Detect and decode MPEG audio from explicit memory buffers or streams. |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Adapters](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

<a id="purpose-decoding"></a>
## Reading and decoding


<a id="family-audio-decoder"></a>
### General decoding interface

- `audio\ma_decoding_backend_config_init`
- `audio\ma_decode_file`
- `audio\ma_decode_from_vfs`
- `audio\ma_decode_memory`
- `audio\ma_decoder_config_init`
- `audio\ma_decoder_config_init_default`
- `audio\ma_decoder_get_available_frames`
- `audio\ma_decoder_get_cursor_in_pcm_frames`
- `audio\ma_decoder_get_data_format`
- `audio\ma_decoder_get_length_in_pcm_frames`
- `audio\ma_decoder_init`
- `audio\ma_decoder_init_file`
- `audio\ma_decoder_init_file_w`
- `audio\ma_decoder_init_memory`
- `audio\ma_decoder_init_vfs`
- `audio\ma_decoder_init_vfs_w`
- `audio\ma_decoder_read_pcm_frames`
- `audio\ma_decoder_seek_to_pcm_frame`
- `audio\ma_decoder_uninit`


<a id="family-audio-wav"></a>
### WAV data

- `audio\SDL_LoadWAV` — Loads a WAV from a file path.
- `audio\SDL_LoadWAV_IO` — Load the audio data of a WAVE file into memory.
- `audio\cs_load_wav` — Load a WAV file from disk or memory.
- `audio\cs_load_wav_rw`
- `audio\cs_read_mem_wav`
- `audio\drwav_open_and_read_pcm_frames_f32`
- `audio\drwav_open_and_read_pcm_frames_s16`
- `audio\drwav_open_and_read_pcm_frames_s32`
- `audio\drwav_open_file_and_read_pcm_frames_f32`
- `audio\drwav_open_file_and_read_pcm_frames_f32_w`
- `audio\drwav_open_file_and_read_pcm_frames_s16`
- `audio\drwav_open_file_and_read_pcm_frames_s16_w`
- `audio\drwav_open_file_and_read_pcm_frames_s32`
- `audio\drwav_open_file_and_read_pcm_frames_s32_w`
- `audio\drwav_open_memory_and_read_pcm_frames_f32`
- `audio\drwav_open_memory_and_read_pcm_frames_s16`
- `audio\drwav_open_memory_and_read_pcm_frames_s32`
- `audio\drwav_read_pcm_frames`
- `audio\drwav_read_pcm_frames_be`
- `audio\drwav_read_pcm_frames_f32`
- `audio\drwav_read_pcm_frames_f32be`
- `audio\drwav_read_pcm_frames_f32le`
- `audio\drwav_read_pcm_frames_le`
- `audio\drwav_read_pcm_frames_s16`
- `audio\drwav_read_pcm_frames_s16be`
- `audio\drwav_read_pcm_frames_s16le`
- `audio\drwav_read_pcm_frames_s32`
- `audio\drwav_read_pcm_frames_s32be`
- `audio\drwav_read_pcm_frames_s32le`
- `audio\drwav_read_raw`


<a id="family-audio-ogg"></a>
### Ogg data

- `audio\cs_load_ogg`
- `audio\cs_load_ogg_rw`
- `audio\cs_read_mem_ogg`


<a id="family-audio-flac"></a>
### FLAC data

- `audio\drflac_close`
- `audio\drflac_free`
- `audio\drflac_init_cuesheet_track_iterator`
- `audio\drflac_init_vorbis_comment_iterator`
- `audio\drflac_next_cuesheet_track`
- `audio\drflac_next_vorbis_comment`
- `audio\drflac_open`
- `audio\drflac_open_and_read_pcm_frames_f32`
- `audio\drflac_open_and_read_pcm_frames_s16`
- `audio\drflac_open_and_read_pcm_frames_s32`
- `audio\drflac_open_file`
- `audio\drflac_open_file_and_read_pcm_frames_f32`
- `audio\drflac_open_file_and_read_pcm_frames_s16`
- `audio\drflac_open_file_and_read_pcm_frames_s32`
- `audio\drflac_open_file_w`
- `audio\drflac_open_file_with_metadata`
- `audio\drflac_open_file_with_metadata_w`
- `audio\drflac_open_memory`
- `audio\drflac_open_memory_and_read_pcm_frames_f32`
- `audio\drflac_open_memory_and_read_pcm_frames_s16`
- `audio\drflac_open_memory_and_read_pcm_frames_s32`
- `audio\drflac_open_memory_with_metadata`
- `audio\drflac_open_relaxed`
- `audio\drflac_open_with_metadata`
- `audio\drflac_open_with_metadata_relaxed`
- `audio\drflac_read_pcm_frames_f32`
- `audio\drflac_read_pcm_frames_s16`
- `audio\drflac_read_pcm_frames_s32`
- `audio\drflac_seek_to_pcm_frame`
- `audio\drflac_version`
- `audio\drflac_version_string`

<a id="example-capi_f08afdc52770e901"></a>
#### Example: `audio\drflac_seek_to_pcm_frame`

Return to PCM frame zero after reading one frame from a valid in-memory FLAC fixture.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_media_dr_flac\capi_f08afdc52770e901(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `pFlac` | Live drflac opened on a complete seekable memory fixture with at least two PCM frames, after successfully reading exactly one PCM frame. |
| `pcmFrameIndex` | `0` — Seek to the first PCM frame. |

Conditions of this example:

- Keep the encoded memory buffer alive, provide a genuinely seekable decoder, and close it with drflac_close.

The example check expects: `1`.

[LMX example](../../docs/core_catalog/bindings/media_dr_flac.help.lmx#L53) · [LMX test](../../docs/core_catalog/bindings/media_dr_flac.help.lmx#L75)


<a id="family-audio-mp3"></a>
### MPEG Audio data

- `audio\drmp3_bind_seek_table`
- `audio\drmp3_calculate_seek_points`
- `audio\drmp3_free`
- `audio\drmp3_get_mp3_and_pcm_frame_count`
- `audio\drmp3_get_mp3_frame_count`
- `audio\drmp3_get_pcm_frame_count`
- `audio\drmp3_init`
- `audio\drmp3_init_file`
- `audio\drmp3_init_file_w`
- `audio\drmp3_init_file_with_metadata`
- `audio\drmp3_init_file_with_metadata_w`
- `audio\drmp3_init_memory`
- `audio\drmp3_init_memory_with_metadata`
- `audio\drmp3_malloc`
- `audio\drmp3_open_and_read_pcm_frames_f32`
- `audio\drmp3_open_and_read_pcm_frames_s16`
- `audio\drmp3_open_file_and_read_pcm_frames_f32`
- `audio\drmp3_open_file_and_read_pcm_frames_s16`
- `audio\drmp3_open_memory_and_read_pcm_frames_f32`
- `audio\drmp3_open_memory_and_read_pcm_frames_s16`
- `audio\drmp3_read_pcm_frames_f32`
- `audio\drmp3_read_pcm_frames_s16`
- `audio\drmp3_seek_to_pcm_frame`
- `audio\drmp3_uninit`
- `audio\drmp3_version`
- `audio\drmp3_version_string`
- `audio\drmp3dec_decode_frame`
- `audio\drmp3dec_f32_to_s16`
- `audio\drmp3dec_init`
- `audio\mp3dec_decode_frame`
- `audio\mp3dec_detect`
- `audio\mp3dec_detect_buf`
- `audio\mp3dec_detect_cb`
- `audio\mp3dec_detect_w`
- `audio\mp3dec_ex_close`
- `audio\mp3dec_ex_open`
- `audio\mp3dec_ex_open_buf`
- `audio\mp3dec_ex_open_cb`
- `audio\mp3dec_ex_open_w`
- `audio\mp3dec_ex_read`
- `audio\mp3dec_ex_read_frame`
- `audio\mp3dec_ex_seek`
- `audio\mp3dec_f32_to_s16`
- `audio\mp3dec_init`
- `audio\mp3dec_iterate`
- `audio\mp3dec_iterate_buf`
- `audio\mp3dec_iterate_cb`
- `audio\mp3dec_iterate_w`
- `audio\mp3dec_load`
- `audio\mp3dec_load_buf`
- `audio\mp3dec_load_cb`
- `audio\mp3dec_load_w`

<a id="example-capi_decf731eafcbadf0"></a>
#### Example: `audio\drmp3dec_decode_frame`

A sixteen-byte zero buffer contains no MPEG audio frame and yields zero decoded PCM frames.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_media_dr_mp3\capi_decf731eafcbadf0(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `dec` | Writable drmp3dec initialized with drmp3dec_init before the call. |
| `mp3` | Exactly 16 readable zero bytes. |
| `mp3_bytes` | `16` — Actual input length. |
| `pcm` | Writable PCM buffer large enough for DRMP3_MAX_SAMPLES_PER_FRAME in the configured sample representation. |
| `info` | Writable drmp3dec_frame_info initialized to a sentinel state. |

The example check expects: `0`.

[LMX example](../../docs/core_catalog/bindings/media_dr_mp3.help.lmx#L61) · [LMX test](../../docs/core_catalog/bindings/media_dr_mp3.help.lmx#L83)

<a id="example-capi_7e39e65659d399ff"></a>
#### Example: `audio\mp3dec_detect_buf`

Sixteen zero bytes contain neither an ID3 tag nor a valid MPEG audio frame.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_media_minimp3\capi_7e39e65659d399ff(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `buf` | Exactly 16 readable zero bytes. |
| `buf_size` | `16` — Actual byte count. |

The example check expects: `-4`.

[LMX example](../../docs/core_catalog/bindings/media_minimp3.help.lmx#L47) · [LMX test](../../docs/core_catalog/bindings/media_minimp3.help.lmx#L64)


<a id="family-audio-buffer"></a>
### PCM buffers

- `audio\ma_audio_buffer_read_pcm_frames`
- `audio\ma_audio_buffer_ref_read_pcm_frames`


<a id="family-audio-source"></a>
### Data-source interface

- `audio\ma_data_source_read_pcm_frames`


<a id="family-audio-resource"></a>
### Resource management

- `audio\ma_resource_manager_data_buffer_read_pcm_frames`
- `audio\ma_resource_manager_data_source_read_pcm_frames`
- `audio\ma_resource_manager_data_stream_read_pcm_frames`
- `audio\ma_resource_manager_register_decoded_data`
- `audio\ma_resource_manager_register_decoded_data_w`


[All operator groups](../operators.en.md) · [Audio](audio.en.md)
