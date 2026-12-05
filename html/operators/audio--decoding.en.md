# Reading and decoding

Reading and decoding — the cute_sound, dr_flac, dr_mp3, dr_wav, miniaudio, minimp3 and SDL 3 libraries.

[All operator groups](../operators.en.md) · [Audio](audio.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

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

| Arguments | Meaning and use |
| --- | --- |
| `pDecoder`, `pConfig` | Decoder state and selected output PCM settings. |
| `pFilePath`, `pVFS`, `pData`, `dataSize` | File or encoded memory bytes; `dataSize` is a byte count. |
| `preferredFormat`, `outputFormat`, `outputChannels`, `outputSampleRate` | Requested output format, channel count and sample rate in Hz. |
| `ppPCMFramesOut`, `pFrameCountOut` | Allocated buffer containing all decoded PCM and its PCM-frame count. |
| `pAvailableFrames`, `pCursor`, `pFormat`, `pChannels`, `pSampleRate`, `pChannelMap`, `channelMapCap` | Destinations for decoder properties; cursor and remaining data are in PCM frames, `channelMapCap` is the channel-map capacity. |

- [`audio\ma_decoding_backend_config_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L11254)
- [`audio\ma_decode_file`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L10997)
- [`audio\ma_decode_from_vfs`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L11012)
- [`audio\ma_decode_memory`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L11028)
- [`audio\ma_decoder_config_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L11044)
- [`audio\ma_decoder_config_init_default`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L11058)
- [`audio\ma_decoder_get_available_frames`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L11069)
- [`audio\ma_decoder_get_cursor_in_pcm_frames`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L11082)
- [`audio\ma_decoder_get_data_format`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L11095)
- [`audio\ma_decoder_get_length_in_pcm_frames`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L11112)
- [`audio\ma_decoder_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L11125)
- [`audio\ma_decoder_init_file`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L11141)
- [`audio\ma_decoder_init_file_w`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L11155)
- [`audio\ma_decoder_init_memory`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L11169)
- [`audio\ma_decoder_init_vfs`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L11184)
- [`audio\ma_decoder_init_vfs_w`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L11199)
- [`audio\ma_decoder_read_pcm_frames`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L11214)
- [`audio\ma_decoder_seek_to_pcm_frame`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L11229)
- [`audio\ma_decoder_uninit`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L11242)


<a id="family-audio-wav"></a>
### WAV data

| Arguments | Meaning and use |
| --- | --- |
| `pWav`, `framesToRead`, `pBufferOut` | Open WAV, requested PCM-frame count and output buffer large enough for all channels. |
| `filename`, `path`, `data`, `dataSize`, `src` | File, encoded in-memory WAV or SDL stream; `dataSize` is a byte count. |
| `channelsOut`, `sampleRateOut`, `totalFrameCountOut` | Output properties: channels, sample rate in Hz and total PCM-frame count. |
| `spec`, `audio_buf`, `audio_len` | SDL returns the format, allocated PCM buffer and its byte size. |
| `onRead`, `onSeek`, `onTell`, `pUserData`, `pAllocationCallbacks` | Input and allocation callbacks; user data is passed to the callbacks. |

- [`audio\SDL_LoadWAV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L51600) — Loads a WAV from a file path.
- [`audio\SDL_LoadWAV_IO`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L51615) — Load the audio data of a WAVE file into memory.
- [`audio\cs_load_wav`](../../docs/core_catalog/bindings/bundles_extra_cute_sound.lm3#L627) — Load a WAV file from disk or memory.
- [`audio\cs_load_wav_rw`](../../docs/core_catalog/bindings/bundles_extra_cute_sound.lm3#L640)
- [`audio\cs_read_mem_wav`](../../docs/core_catalog/bindings/bundles_extra_cute_sound.lm3#L839)
- [`audio\drwav_open_and_read_pcm_frames_f32`](../../docs/core_catalog/bindings/media_dr_wav.lm3#L1580)
- [`audio\drwav_open_and_read_pcm_frames_s16`](../../docs/core_catalog/bindings/media_dr_wav.lm3#L1599)
- [`audio\drwav_open_and_read_pcm_frames_s32`](../../docs/core_catalog/bindings/media_dr_wav.lm3#L1618)
- [`audio\drwav_open_file_and_read_pcm_frames_f32`](../../docs/core_catalog/bindings/media_dr_wav.lm3#L1637)
- [`audio\drwav_open_file_and_read_pcm_frames_f32_w`](../../docs/core_catalog/bindings/media_dr_wav.lm3#L1653)
- [`audio\drwav_open_file_and_read_pcm_frames_s16`](../../docs/core_catalog/bindings/media_dr_wav.lm3#L1669)
- [`audio\drwav_open_file_and_read_pcm_frames_s16_w`](../../docs/core_catalog/bindings/media_dr_wav.lm3#L1685)
- [`audio\drwav_open_file_and_read_pcm_frames_s32`](../../docs/core_catalog/bindings/media_dr_wav.lm3#L1701)
- [`audio\drwav_open_file_and_read_pcm_frames_s32_w`](../../docs/core_catalog/bindings/media_dr_wav.lm3#L1717)
- [`audio\drwav_open_memory_and_read_pcm_frames_f32`](../../docs/core_catalog/bindings/media_dr_wav.lm3#L1733)
- [`audio\drwav_open_memory_and_read_pcm_frames_s16`](../../docs/core_catalog/bindings/media_dr_wav.lm3#L1750)
- [`audio\drwav_open_memory_and_read_pcm_frames_s32`](../../docs/core_catalog/bindings/media_dr_wav.lm3#L1767)
- [`audio\drwav_read_pcm_frames`](../../docs/core_catalog/bindings/media_dr_wav.lm3#L1784)
- [`audio\drwav_read_pcm_frames_be`](../../docs/core_catalog/bindings/media_dr_wav.lm3#L1798)
- [`audio\drwav_read_pcm_frames_f32`](../../docs/core_catalog/bindings/media_dr_wav.lm3#L1812)
- [`audio\drwav_read_pcm_frames_f32be`](../../docs/core_catalog/bindings/media_dr_wav.lm3#L1826)
- [`audio\drwav_read_pcm_frames_f32le`](../../docs/core_catalog/bindings/media_dr_wav.lm3#L1840)
- [`audio\drwav_read_pcm_frames_le`](../../docs/core_catalog/bindings/media_dr_wav.lm3#L1854)
- [`audio\drwav_read_pcm_frames_s16`](../../docs/core_catalog/bindings/media_dr_wav.lm3#L1868)
- [`audio\drwav_read_pcm_frames_s16be`](../../docs/core_catalog/bindings/media_dr_wav.lm3#L1882)
- [`audio\drwav_read_pcm_frames_s16le`](../../docs/core_catalog/bindings/media_dr_wav.lm3#L1896)
- [`audio\drwav_read_pcm_frames_s32`](../../docs/core_catalog/bindings/media_dr_wav.lm3#L1910)
- [`audio\drwav_read_pcm_frames_s32be`](../../docs/core_catalog/bindings/media_dr_wav.lm3#L1924)
- [`audio\drwav_read_pcm_frames_s32le`](../../docs/core_catalog/bindings/media_dr_wav.lm3#L1938)
- [`audio\drwav_read_raw`](../../docs/core_catalog/bindings/media_dr_wav.lm3#L1952)


<a id="family-audio-ogg"></a>
### Ogg data

| Arguments | Meaning and use |
| --- | --- |
| `path`, `rw`, `memory`, `size` | Ogg source: file, SDL stream or `memory` buffer of `size` bytes. |
| `err` | Destination for an error message; a successful call returns loaded audio data. |

- [`audio\cs_load_ogg`](../../docs/core_catalog/bindings/bundles_extra_cute_sound.lm3#L601)
- [`audio\cs_load_ogg_rw`](../../docs/core_catalog/bindings/bundles_extra_cute_sound.lm3#L614)
- [`audio\cs_read_mem_ogg`](../../docs/core_catalog/bindings/bundles_extra_cute_sound.lm3#L825)


<a id="family-audio-flac"></a>
### FLAC data

| Arguments | Meaning and use |
| --- | --- |
| `pFlac` | Open FLAC decoder and its current position. |
| `pFileName`, `filename`, `data`, `pData`, `dataSize` | Filename or encoded buffer and its byte size. |
| `framesToRead`, `pBufferOut` | Requested PCM-frame count and output buffer for all channels. |
| `channels`, `sampleRate`, `totalPCMFrameCount` | For whole-file decoding, output channel count, sample rate in Hz and PCM-frame count. |
| `onRead`, `onSeek`, `onTell`, `onMeta`, `pUserData` | Read, seek, tell and metadata callbacks; `pUserData` is passed to them. |
| `pAllocationCallbacks` | Allocation/free callbacks for decoder state and results. |

- [`audio\drflac_close`](../../docs/core_catalog/bindings/media_dr_flac.lm3#L288)
- [`audio\drflac_free`](../../docs/core_catalog/bindings/media_dr_flac.lm3#L300)
- [`audio\drflac_init_cuesheet_track_iterator`](../../docs/core_catalog/bindings/media_dr_flac.lm3#L313)
- [`audio\drflac_init_vorbis_comment_iterator`](../../docs/core_catalog/bindings/media_dr_flac.lm3#L327)
- [`audio\drflac_next_cuesheet_track`](../../docs/core_catalog/bindings/media_dr_flac.lm3#L341)
- [`audio\drflac_next_vorbis_comment`](../../docs/core_catalog/bindings/media_dr_flac.lm3#L354)
- [`audio\drflac_open`](../../docs/core_catalog/bindings/media_dr_flac.lm3#L367)
- [`audio\drflac_open_and_read_pcm_frames_f32`](../../docs/core_catalog/bindings/media_dr_flac.lm3#L383)
- [`audio\drflac_open_and_read_pcm_frames_s16`](../../docs/core_catalog/bindings/media_dr_flac.lm3#L402)
- [`audio\drflac_open_and_read_pcm_frames_s32`](../../docs/core_catalog/bindings/media_dr_flac.lm3#L421)
- [`audio\drflac_open_file`](../../docs/core_catalog/bindings/media_dr_flac.lm3#L440)
- [`audio\drflac_open_file_and_read_pcm_frames_f32`](../../docs/core_catalog/bindings/media_dr_flac.lm3#L453)
- [`audio\drflac_open_file_and_read_pcm_frames_s16`](../../docs/core_catalog/bindings/media_dr_flac.lm3#L469)
- [`audio\drflac_open_file_and_read_pcm_frames_s32`](../../docs/core_catalog/bindings/media_dr_flac.lm3#L485)
- [`audio\drflac_open_file_w`](../../docs/core_catalog/bindings/media_dr_flac.lm3#L501)
- [`audio\drflac_open_file_with_metadata`](../../docs/core_catalog/bindings/media_dr_flac.lm3#L514)
- [`audio\drflac_open_file_with_metadata_w`](../../docs/core_catalog/bindings/media_dr_flac.lm3#L529)
- [`audio\drflac_open_memory`](../../docs/core_catalog/bindings/media_dr_flac.lm3#L544)
- [`audio\drflac_open_memory_and_read_pcm_frames_f32`](../../docs/core_catalog/bindings/media_dr_flac.lm3#L558)
- [`audio\drflac_open_memory_and_read_pcm_frames_s16`](../../docs/core_catalog/bindings/media_dr_flac.lm3#L575)
- [`audio\drflac_open_memory_and_read_pcm_frames_s32`](../../docs/core_catalog/bindings/media_dr_flac.lm3#L592)
- [`audio\drflac_open_memory_with_metadata`](../../docs/core_catalog/bindings/media_dr_flac.lm3#L609)
- [`audio\drflac_open_relaxed`](../../docs/core_catalog/bindings/media_dr_flac.lm3#L625)
- [`audio\drflac_open_with_metadata`](../../docs/core_catalog/bindings/media_dr_flac.lm3#L642)
- [`audio\drflac_open_with_metadata_relaxed`](../../docs/core_catalog/bindings/media_dr_flac.lm3#L659)
- [`audio\drflac_read_pcm_frames_f32`](../../docs/core_catalog/bindings/media_dr_flac.lm3#L677)
- [`audio\drflac_read_pcm_frames_s16`](../../docs/core_catalog/bindings/media_dr_flac.lm3#L691)
- [`audio\drflac_read_pcm_frames_s32`](../../docs/core_catalog/bindings/media_dr_flac.lm3#L705)
- [`audio\drflac_seek_to_pcm_frame`](../../docs/core_catalog/bindings/media_dr_flac.lm3#L719)
- [`audio\drflac_version`](../../docs/core_catalog/bindings/media_dr_flac.lm3#L732)
- [`audio\drflac_version_string`](../../docs/core_catalog/bindings/media_dr_flac.lm3#L746)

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

| Arguments | Meaning and use |
| --- | --- |
| `pMP3`, `dec` | dr_mp3 or minimp3 decoder state. |
| `pFilePath`, `file_name`, `pData`, `dataSize`, `buf`, `buf_size` | File or encoded MPEG buffer; buffer sizes are in bytes. |
| `pConfig`, `info`, `pTotalFrameCount` | dr_mp3 output format, minimp3 frame information and the total result’s PCM-frame count. |
| `pBufferOut`, `framesToRead`, `pcm`, `samples` | Output PCM; `framesToRead` counts frames across channels, while `samples` in `mp3dec_ex_read` counts individual samples. |
| `onRead`, `onSeek`, `onTell`, `onMeta`, `io`, `callback`, `progress_cb`, `pUserData`, `user_data` | Input, metadata or progress callbacks with user data. |
| `flags`, `pAllocationCallbacks` | Decoding flags and allocation callbacks. |

- [`audio\drmp3_bind_seek_table`](../../docs/core_catalog/bindings/media_dr_mp3.lm3#L270)
- [`audio\drmp3_calculate_seek_points`](../../docs/core_catalog/bindings/media_dr_mp3.lm3#L284)
- [`audio\drmp3_free`](../../docs/core_catalog/bindings/media_dr_mp3.lm3#L298)
- [`audio\drmp3_get_mp3_and_pcm_frame_count`](../../docs/core_catalog/bindings/media_dr_mp3.lm3#L311)
- [`audio\drmp3_get_mp3_frame_count`](../../docs/core_catalog/bindings/media_dr_mp3.lm3#L325)
- [`audio\drmp3_get_pcm_frame_count`](../../docs/core_catalog/bindings/media_dr_mp3.lm3#L337)
- [`audio\drmp3_init`](../../docs/core_catalog/bindings/media_dr_mp3.lm3#L349)
- [`audio\drmp3_init_file`](../../docs/core_catalog/bindings/media_dr_mp3.lm3#L367)
- [`audio\drmp3_init_file_w`](../../docs/core_catalog/bindings/media_dr_mp3.lm3#L381)
- [`audio\drmp3_init_file_with_metadata`](../../docs/core_catalog/bindings/media_dr_mp3.lm3#L395)
- [`audio\drmp3_init_file_with_metadata_w`](../../docs/core_catalog/bindings/media_dr_mp3.lm3#L411)
- [`audio\drmp3_init_memory`](../../docs/core_catalog/bindings/media_dr_mp3.lm3#L427)
- [`audio\drmp3_init_memory_with_metadata`](../../docs/core_catalog/bindings/media_dr_mp3.lm3#L442)
- [`audio\drmp3_malloc`](../../docs/core_catalog/bindings/media_dr_mp3.lm3#L459)
- [`audio\drmp3_open_and_read_pcm_frames_f32`](../../docs/core_catalog/bindings/media_dr_mp3.lm3#L472)
- [`audio\drmp3_open_and_read_pcm_frames_s16`](../../docs/core_catalog/bindings/media_dr_mp3.lm3#L490)
- [`audio\drmp3_open_file_and_read_pcm_frames_f32`](../../docs/core_catalog/bindings/media_dr_mp3.lm3#L508)
- [`audio\drmp3_open_file_and_read_pcm_frames_s16`](../../docs/core_catalog/bindings/media_dr_mp3.lm3#L523)
- [`audio\drmp3_open_memory_and_read_pcm_frames_f32`](../../docs/core_catalog/bindings/media_dr_mp3.lm3#L538)
- [`audio\drmp3_open_memory_and_read_pcm_frames_s16`](../../docs/core_catalog/bindings/media_dr_mp3.lm3#L554)
- [`audio\drmp3_read_pcm_frames_f32`](../../docs/core_catalog/bindings/media_dr_mp3.lm3#L570)
- [`audio\drmp3_read_pcm_frames_s16`](../../docs/core_catalog/bindings/media_dr_mp3.lm3#L584)
- [`audio\drmp3_seek_to_pcm_frame`](../../docs/core_catalog/bindings/media_dr_mp3.lm3#L598)
- [`audio\drmp3_uninit`](../../docs/core_catalog/bindings/media_dr_mp3.lm3#L611)
- [`audio\drmp3_version`](../../docs/core_catalog/bindings/media_dr_mp3.lm3#L623)
- [`audio\drmp3_version_string`](../../docs/core_catalog/bindings/media_dr_mp3.lm3#L637)
- [`audio\drmp3dec_decode_frame`](../../docs/core_catalog/bindings/media_dr_mp3.lm3#L648)
- [`audio\drmp3dec_f32_to_s16`](../../docs/core_catalog/bindings/media_dr_mp3.lm3#L664)
- [`audio\drmp3dec_init`](../../docs/core_catalog/bindings/media_dr_mp3.lm3#L678)
- [`audio\mp3dec_decode_frame`](../../docs/core_catalog/bindings/media_minimp3.lm3#L216)
- [`audio\mp3dec_detect`](../../docs/core_catalog/bindings/media_minimp3.lm3#L232)
- [`audio\mp3dec_detect_buf`](../../docs/core_catalog/bindings/media_minimp3.lm3#L244)
- [`audio\mp3dec_detect_cb`](../../docs/core_catalog/bindings/media_minimp3.lm3#L257)
- [`audio\mp3dec_detect_w`](../../docs/core_catalog/bindings/media_minimp3.lm3#L271)
- [`audio\mp3dec_ex_close`](../../docs/core_catalog/bindings/media_minimp3.lm3#L283)
- [`audio\mp3dec_ex_open`](../../docs/core_catalog/bindings/media_minimp3.lm3#L295)
- [`audio\mp3dec_ex_open_buf`](../../docs/core_catalog/bindings/media_minimp3.lm3#L309)
- [`audio\mp3dec_ex_open_cb`](../../docs/core_catalog/bindings/media_minimp3.lm3#L324)
- [`audio\mp3dec_ex_open_w`](../../docs/core_catalog/bindings/media_minimp3.lm3#L338)
- [`audio\mp3dec_ex_read`](../../docs/core_catalog/bindings/media_minimp3.lm3#L352)
- [`audio\mp3dec_ex_read_frame`](../../docs/core_catalog/bindings/media_minimp3.lm3#L366)
- [`audio\mp3dec_ex_seek`](../../docs/core_catalog/bindings/media_minimp3.lm3#L381)
- [`audio\mp3dec_f32_to_s16`](../../docs/core_catalog/bindings/media_minimp3.lm3#L394)
- [`audio\mp3dec_init`](../../docs/core_catalog/bindings/media_minimp3.lm3#L408)
- [`audio\mp3dec_iterate`](../../docs/core_catalog/bindings/media_minimp3.lm3#L420)
- [`audio\mp3dec_iterate_buf`](../../docs/core_catalog/bindings/media_minimp3.lm3#L434)
- [`audio\mp3dec_iterate_cb`](../../docs/core_catalog/bindings/media_minimp3.lm3#L449)
- [`audio\mp3dec_iterate_w`](../../docs/core_catalog/bindings/media_minimp3.lm3#L465)
- [`audio\mp3dec_load`](../../docs/core_catalog/bindings/media_minimp3.lm3#L479)
- [`audio\mp3dec_load_buf`](../../docs/core_catalog/bindings/media_minimp3.lm3#L495)
- [`audio\mp3dec_load_cb`](../../docs/core_catalog/bindings/media_minimp3.lm3#L512)
- [`audio\mp3dec_load_w`](../../docs/core_catalog/bindings/media_minimp3.lm3#L530)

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

| Arguments | Meaning and use |
| --- | --- |
| `pAudioBuffer`, `pAudioBufferRef` | PCM source and its current read position. |
| `pFramesOut`, `frameCount` | Output buffer, requested PCM frames and actual frames read. |
| `loop` | Allows reading to wrap to the buffer beginning at its end. |

- [`audio\ma_audio_buffer_read_pcm_frames`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L8807)
- [`audio\ma_audio_buffer_ref_read_pcm_frames`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L8903)


<a id="family-audio-source"></a>
### Data-source interface

| Arguments | Meaning and use |
| --- | --- |
| `pDataSource` | PCM source and its current read position. |
| `pFramesOut`, `frameCount`, `pFramesRead` | Output buffer, requested PCM frames and actual frames read. |

- [`audio\ma_data_source_read_pcm_frames`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L10836)


<a id="family-audio-resource"></a>
### Resource management

| Arguments | Meaning and use |
| --- | --- |
| `pDataBuffer`, `pDataSource`, `pDataStream` | PCM source and its current read position. |
| `pFramesOut`, `frameCount`, `pFramesRead` | Output buffer, requested PCM frames and actual frames read. |
| `pResourceManager`, `pName`, `pData`, `format`, `channels`, `sampleRate` | PCM registration specifies manager, name, data, format, channels and sample rate in Hz. |

- [`audio\ma_resource_manager_data_buffer_read_pcm_frames`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L17197)
- [`audio\ma_resource_manager_data_source_read_pcm_frames`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L17401)
- [`audio\ma_resource_manager_data_stream_read_pcm_frames`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L17580)
- [`audio\ma_resource_manager_register_decoded_data`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L17744)
- [`audio\ma_resource_manager_register_decoded_data_w`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L17762)


[All operator groups](../operators.en.md) · [Audio](audio.en.md)
