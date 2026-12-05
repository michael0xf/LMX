# Reading and decoding

Reading and decoding — the cute_sound, dr_flac, dr_mp3, dr_wav, miniaudio, minimp3 and SDL 3 libraries.

[All operator groups](../operators.en.md) · [Audio](audio.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `audio`.

A decoder reads compressed bytes from memory, a file or read methods and writes PCM to an output buffer. The returned frame count gives the amount actually produced; the next read continues using the same decoder state.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| cute_sound | [Help](../../docs/core_catalog/bindings/bundles_extra_cute_sound.help.lmx) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L923) | Load audio sources and schedule playback/mixing through owned engine objects. |
| dr_flac | [Help](../../docs/core_catalog/bindings/media_dr_flac.help.lmx) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L1848) | Decode FLAC from explicit streams or memory and seek in PCM frames rather than interleaved individual samples. |
| dr_mp3 | [Help](../../docs/core_catalog/bindings/media_dr_mp3.help.lmx) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L2453) | Decode MPEG audio frames using explicit decoder state and caller-owned PCM storage. |
| dr_wav | [Help](../../docs/core_catalog/bindings/media_dr_wav.help.lmx) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L3026) | Read and write WAV audio and convert packed sample bytes independently of host byte order. |
| miniaudio | [Help](../../docs/core_catalog/bindings/media_miniaudio.help.lmx) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L43170) | Create audio devices and process PCM with explicit ownership; scalar gain conversion needs no audio device. |
| minimp3 | [Help](../../docs/core_catalog/bindings/media_minimp3.help.lmx) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L59287) | Detect and decode MPEG audio from explicit memory buffers or streams. |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L61224) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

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

- [`audio\ma_decoding_backend_config_init`](../../docs/core_catalog/bindings/audio.lm2#L47637)
- [`audio\ma_decode_file`](../../docs/core_catalog/bindings/audio.lm2#L49614)
- [`audio\ma_decode_from_vfs`](../../docs/core_catalog/bindings/audio.lm2#L51267)
- [`audio\ma_decode_memory`](../../docs/core_catalog/bindings/audio.lm2#L47202)
- [`audio\ma_decoder_config_init`](../../docs/core_catalog/bindings/audio.lm2#L47626)
- [`audio\ma_decoder_config_init_default`](../../docs/core_catalog/bindings/audio.lm2#L47320)
- [`audio\ma_decoder_get_available_frames`](../../docs/core_catalog/bindings/audio.lm2#L49191)
- [`audio\ma_decoder_get_cursor_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L49202)
- [`audio\ma_decoder_get_data_format`](../../docs/core_catalog/bindings/audio.lm2#L46584)
- [`audio\ma_decoder_get_length_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L49213)
- [`audio\ma_decoder_init`](../../docs/core_catalog/bindings/audio.lm2#L43213)
- [`audio\ma_decoder_init_file`](../../docs/core_catalog/bindings/audio.lm2#L49579)
- [`audio\ma_decoder_init_file_w`](../../docs/core_catalog/bindings/audio.lm2#L49584)
- [`audio\ma_decoder_init_memory`](../../docs/core_catalog/bindings/audio.lm2#L47216)
- [`audio\ma_decoder_init_vfs`](../../docs/core_catalog/bindings/audio.lm2#L51230)
- [`audio\ma_decoder_init_vfs_w`](../../docs/core_catalog/bindings/audio.lm2#L51235)
- [`audio\ma_decoder_read_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L46955)
- [`audio\ma_decoder_seek_to_pcm_frame`](../../docs/core_catalog/bindings/audio.lm2#L44775)
- [`audio\ma_decoder_uninit`](../../docs/core_catalog/bindings/audio.lm2#L49180)


<a id="family-audio-wav"></a>
### WAV data

| Arguments | Meaning and use |
| --- | --- |
| `pWav`, `framesToRead`, `pBufferOut` | Open WAV, requested PCM-frame count and output buffer large enough for all channels. |
| `filename`, `path`, `data`, `dataSize`, `src` | File, encoded in-memory WAV or SDL stream; `dataSize` is a byte count. |
| `channelsOut`, `sampleRateOut`, `totalFrameCountOut` | Output properties: channels, sample rate in Hz and total PCM-frame count. |
| `spec`, `audio_buf`, `audio_len` | SDL returns the format, allocated PCM buffer and its byte size. |
| `onRead`, `onSeek`, `onTell`, `pUserData`, `pAllocationCallbacks` | Input and allocation callbacks; user data is passed to the callbacks. |

- [`audio\LoadWAV`](../../docs/core_catalog/bindings/audio.lm2#L61592) — Loads a WAV from a file path.
- [`audio\LoadWAV_IO`](../../docs/core_catalog/bindings/audio.lm2#L61344) — Load the audio data of a WAVE file into memory.
- [`audio\cs_load_wav`](../../docs/core_catalog/bindings/audio.lm2#L1354) — Load a WAV file from disk or memory.
- [`audio\cs_load_wav_rw`](../../docs/core_catalog/bindings/audio.lm2#L1328)
- [`audio\cs_read_mem_wav`](../../docs/core_catalog/bindings/audio.lm2#L1163)
- [`audio\drwav_open_and_read_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L3039)
- [`audio\drwav_open_and_read_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L3044)
- [`audio\drwav_open_and_read_pcm_frames_s32`](../../docs/core_catalog/bindings/audio.lm2#L3049)
- [`audio\drwav_open_file_and_read_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L3690)
- [`audio\drwav_open_file_and_read_pcm_frames_f32_w`](../../docs/core_catalog/bindings/audio.lm2#L3695)
- [`audio\drwav_open_file_and_read_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L3700)
- [`audio\drwav_open_file_and_read_pcm_frames_s16_w`](../../docs/core_catalog/bindings/audio.lm2#L3705)
- [`audio\drwav_open_file_and_read_pcm_frames_s32`](../../docs/core_catalog/bindings/audio.lm2#L3710)
- [`audio\drwav_open_file_and_read_pcm_frames_s32_w`](../../docs/core_catalog/bindings/audio.lm2#L3715)
- [`audio\drwav_open_memory_and_read_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L3592)
- [`audio\drwav_open_memory_and_read_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L3597)
- [`audio\drwav_open_memory_and_read_pcm_frames_s32`](../../docs/core_catalog/bindings/audio.lm2#L3602)
- [`audio\drwav_read_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L3140)
- [`audio\drwav_read_pcm_frames_be`](../../docs/core_catalog/bindings/audio.lm2#L3145)
- [`audio\drwav_read_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L3150)
- [`audio\drwav_read_pcm_frames_f32be`](../../docs/core_catalog/bindings/audio.lm2#L3155)
- [`audio\drwav_read_pcm_frames_f32le`](../../docs/core_catalog/bindings/audio.lm2#L3160)
- [`audio\drwav_read_pcm_frames_le`](../../docs/core_catalog/bindings/audio.lm2#L3165)
- [`audio\drwav_read_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L3170)
- [`audio\drwav_read_pcm_frames_s16be`](../../docs/core_catalog/bindings/audio.lm2#L3175)
- [`audio\drwav_read_pcm_frames_s16le`](../../docs/core_catalog/bindings/audio.lm2#L3180)
- [`audio\drwav_read_pcm_frames_s32`](../../docs/core_catalog/bindings/audio.lm2#L3185)
- [`audio\drwav_read_pcm_frames_s32be`](../../docs/core_catalog/bindings/audio.lm2#L3190)
- [`audio\drwav_read_pcm_frames_s32le`](../../docs/core_catalog/bindings/audio.lm2#L3195)
- [`audio\drwav_read_raw`](../../docs/core_catalog/bindings/audio.lm2#L3564)


<a id="family-audio-ogg"></a>
### Ogg data

| Arguments | Meaning and use |
| --- | --- |
| `path`, `rw`, `memory`, `size` | Ogg source: file, SDL stream or `memory` buffer of `size` bytes. |
| `err` | Destination for an error message; a successful call returns loaded audio data. |

- [`audio\cs_load_ogg`](../../docs/core_catalog/bindings/audio.lm2#L1349)
- [`audio\cs_load_ogg_rw`](../../docs/core_catalog/bindings/audio.lm2#L1365)
- [`audio\cs_read_mem_ogg`](../../docs/core_catalog/bindings/audio.lm2#L1158)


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

- [`audio\drflac_close`](../../docs/core_catalog/bindings/audio.lm2#L2129)
- [`audio\drflac_free`](../../docs/core_catalog/bindings/audio.lm2#L2174)
- [`audio\drflac_init_cuesheet_track_iterator`](../../docs/core_catalog/bindings/audio.lm2#L2068)
- [`audio\drflac_init_vorbis_comment_iterator`](../../docs/core_catalog/bindings/audio.lm2#L2056)
- [`audio\drflac_next_cuesheet_track`](../../docs/core_catalog/bindings/audio.lm2#L2151)
- [`audio\drflac_next_vorbis_comment`](../../docs/core_catalog/bindings/audio.lm2#L2140)
- [`audio\drflac_open`](../../docs/core_catalog/bindings/audio.lm2#L1858)
- [`audio\drflac_open_and_read_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L1893)
- [`audio\drflac_open_and_read_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L1898)
- [`audio\drflac_open_and_read_pcm_frames_s32`](../../docs/core_catalog/bindings/audio.lm2#L1903)
- [`audio\drflac_open_file`](../../docs/core_catalog/bindings/audio.lm2#L2114)
- [`audio\drflac_open_file_and_read_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L2093)
- [`audio\drflac_open_file_and_read_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L2098)
- [`audio\drflac_open_file_and_read_pcm_frames_s32`](../../docs/core_catalog/bindings/audio.lm2#L2103)
- [`audio\drflac_open_file_w`](../../docs/core_catalog/bindings/audio.lm2#L2119)
- [`audio\drflac_open_file_with_metadata`](../../docs/core_catalog/bindings/audio.lm2#L1949)
- [`audio\drflac_open_file_with_metadata_w`](../../docs/core_catalog/bindings/audio.lm2#L1954)
- [`audio\drflac_open_memory`](../../docs/core_catalog/bindings/audio.lm2#L2017)
- [`audio\drflac_open_memory_and_read_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L2033)
- [`audio\drflac_open_memory_and_read_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L2038)
- [`audio\drflac_open_memory_and_read_pcm_frames_s32`](../../docs/core_catalog/bindings/audio.lm2#L2043)
- [`audio\drflac_open_memory_with_metadata`](../../docs/core_catalog/bindings/audio.lm2#L2004)
- [`audio\drflac_open_relaxed`](../../docs/core_catalog/bindings/audio.lm2#L1919)
- [`audio\drflac_open_with_metadata`](../../docs/core_catalog/bindings/audio.lm2#L1935)
- [`audio\drflac_open_with_metadata_relaxed`](../../docs/core_catalog/bindings/audio.lm2#L1875)
- [`audio\drflac_read_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L1979)
- [`audio\drflac_read_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L1984)
- [`audio\drflac_read_pcm_frames_s32`](../../docs/core_catalog/bindings/audio.lm2#L1989)
- [`audio\drflac_seek_to_pcm_frame`](../../docs/core_catalog/bindings/audio.lm2#L1966)
- [`audio\drflac_version`](../../docs/core_catalog/bindings/audio.lm2#L2163)
- [`audio\drflac_version_string`](../../docs/core_catalog/bindings/audio.lm2#L2078)

<a id="example-capi_f08afdc52770e901"></a>
#### Example: `audio\drflac_seek_to_pcm_frame`

Return to PCM frame zero after reading one frame from a valid in-memory FLAC fixture.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: audio\dr_flac\prepared\drflac_seek_to_pcm_frame(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `pFlac` | Live drflac opened on a complete seekable memory fixture with at least two PCM frames, after successfully reading exactly one PCM frame. |
| `pcmFrameIndex` | `0` — Seek to the first PCM frame. |

Conditions of this example:

- Keep the encoded memory buffer alive, provide a genuinely seekable decoder, and close it with drflac_close.

The example check expects: `1`.

[LMX example](../../docs/core_catalog/bindings/media_dr_flac.help.lmx#L55) · [LMX test](../../docs/core_catalog/bindings/media_dr_flac.help.lmx#L76)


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

- [`audio\drmp3_bind_seek_table`](../../docs/core_catalog/bindings/audio.lm2#L2628)
- [`audio\drmp3_calculate_seek_points`](../../docs/core_catalog/bindings/audio.lm2#L2740)
- [`audio\drmp3_free`](../../docs/core_catalog/bindings/audio.lm2#L2763)
- [`audio\drmp3_get_mp3_and_pcm_frame_count`](../../docs/core_catalog/bindings/audio.lm2#L2728)
- [`audio\drmp3_get_mp3_frame_count`](../../docs/core_catalog/bindings/audio.lm2#L2689)
- [`audio\drmp3_get_pcm_frame_count`](../../docs/core_catalog/bindings/audio.lm2#L2694)
- [`audio\drmp3_init`](../../docs/core_catalog/bindings/audio.lm2#L2487)
- [`audio\drmp3_init_file`](../../docs/core_catalog/bindings/audio.lm2#L2711)
- [`audio\drmp3_init_file_w`](../../docs/core_catalog/bindings/audio.lm2#L2716)
- [`audio\drmp3_init_file_with_metadata`](../../docs/core_catalog/bindings/audio.lm2#L2547)
- [`audio\drmp3_init_file_with_metadata_w`](../../docs/core_catalog/bindings/audio.lm2#L2552)
- [`audio\drmp3_init_memory`](../../docs/core_catalog/bindings/audio.lm2#L2595)
- [`audio\drmp3_init_memory_with_metadata`](../../docs/core_catalog/bindings/audio.lm2#L2581)
- [`audio\drmp3_malloc`](../../docs/core_catalog/bindings/audio.lm2#L2640)
- [`audio\drmp3_open_and_read_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L2465)
- [`audio\drmp3_open_and_read_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L2470)
- [`audio\drmp3_open_file_and_read_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L2674)
- [`audio\drmp3_open_file_and_read_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L2679)
- [`audio\drmp3_open_memory_and_read_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L2610)
- [`audio\drmp3_open_memory_and_read_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L2615)
- [`audio\drmp3_read_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L2512)
- [`audio\drmp3_read_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L2517)
- [`audio\drmp3_seek_to_pcm_frame`](../../docs/core_catalog/bindings/audio.lm2#L2499)
- [`audio\drmp3_uninit`](../../docs/core_catalog/bindings/audio.lm2#L2699)
- [`audio\drmp3_version`](../../docs/core_catalog/bindings/audio.lm2#L2752)
- [`audio\drmp3_version_string`](../../docs/core_catalog/bindings/audio.lm2#L2650)
- [`audio\drmp3dec_decode_frame`](../../docs/core_catalog/bindings/audio.lm2#L2532)
- [`audio\drmp3dec_f32_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L2565)
- [`audio\drmp3dec_init`](../../docs/core_catalog/bindings/audio.lm2#L2661)
- [`audio\mp3dec_decode_frame`](../../docs/core_catalog/bindings/audio.lm2#L59357)
- [`audio\mp3dec_detect`](../../docs/core_catalog/bindings/audio.lm2#L59542)
- [`audio\mp3dec_detect_buf`](../../docs/core_catalog/bindings/audio.lm2#L59490)
- [`audio\mp3dec_detect_cb`](../../docs/core_catalog/bindings/audio.lm2#L59433)
- [`audio\mp3dec_detect_w`](../../docs/core_catalog/bindings/audio.lm2#L59547)
- [`audio\mp3dec_ex_close`](../../docs/core_catalog/bindings/audio.lm2#L59527)
- [`audio\mp3dec_ex_open`](../../docs/core_catalog/bindings/audio.lm2#L59313)
- [`audio\mp3dec_ex_open_buf`](../../docs/core_catalog/bindings/audio.lm2#L59447)
- [`audio\mp3dec_ex_open_cb`](../../docs/core_catalog/bindings/audio.lm2#L59330)
- [`audio\mp3dec_ex_open_w`](../../docs/core_catalog/bindings/audio.lm2#L59318)
- [`audio\mp3dec_ex_read`](../../docs/core_catalog/bindings/audio.lm2#L59421)
- [`audio\mp3dec_ex_read_frame`](../../docs/core_catalog/bindings/audio.lm2#L59371)
- [`audio\mp3dec_ex_seek`](../../docs/core_catalog/bindings/audio.lm2#L59516)
- [`audio\mp3dec_f32_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L59342)
- [`audio\mp3dec_init`](../../docs/core_catalog/bindings/audio.lm2#L59532)
- [`audio\mp3dec_iterate`](../../docs/core_catalog/bindings/audio.lm2#L59295)
- [`audio\mp3dec_iterate_buf`](../../docs/core_catalog/bindings/audio.lm2#L59504)
- [`audio\mp3dec_iterate_cb`](../../docs/core_catalog/bindings/audio.lm2#L59478)
- [`audio\mp3dec_iterate_w`](../../docs/core_catalog/bindings/audio.lm2#L59300)
- [`audio\mp3dec_load`](../../docs/core_catalog/bindings/audio.lm2#L59403)
- [`audio\mp3dec_load_buf`](../../docs/core_catalog/bindings/audio.lm2#L59463)
- [`audio\mp3dec_load_cb`](../../docs/core_catalog/bindings/audio.lm2#L59388)
- [`audio\mp3dec_load_w`](../../docs/core_catalog/bindings/audio.lm2#L59408)

<a id="example-capi_decf731eafcbadf0"></a>
#### Example: `audio\drmp3dec_decode_frame`

A sixteen-byte zero buffer contains no MPEG audio frame and yields zero decoded PCM frames.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: audio\dr_mp3\prepared\drmp3dec_decode_frame(request := activeRequest)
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

[LMX example](../../docs/core_catalog/bindings/media_dr_mp3.help.lmx#L63) · [LMX test](../../docs/core_catalog/bindings/media_dr_mp3.help.lmx#L84)

<a id="example-capi_7e39e65659d399ff"></a>
#### Example: `audio\mp3dec_detect_buf`

Sixteen zero bytes contain neither an ID3 tag nor a valid MPEG audio frame.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: audio\minimp3\prepared\mp3dec_detect_buf(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `buf` | Exactly 16 readable zero bytes. |
| `buf_size` | `16` — Actual byte count. |

The example check expects: `-4`.

[LMX example](../../docs/core_catalog/bindings/media_minimp3.help.lmx#L49) · [LMX test](../../docs/core_catalog/bindings/media_minimp3.help.lmx#L65)


<a id="family-audio-buffer"></a>
### PCM buffers

| Arguments | Meaning and use |
| --- | --- |
| `pAudioBuffer`, `pAudioBufferRef` | PCM source and its current read position. |
| `pFramesOut`, `frameCount` | Output buffer, requested PCM frames and actual frames read. |
| `loop` | Allows reading to wrap to the buffer beginning at its end. |

- [`audio\ma_audio_buffer_read_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L46395)
- [`audio\ma_audio_buffer_ref_read_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L46382)


<a id="family-audio-source"></a>
### Data-source interface

| Arguments | Meaning and use |
| --- | --- |
| `pDataSource` | PCM source and its current read position. |
| `pFramesOut`, `frameCount`, `pFramesRead` | Output buffer, requested PCM frames and actual frames read. |

- [`audio\ma_data_source_read_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L46924)


<a id="family-audio-resource"></a>
### Resource management

| Arguments | Meaning and use |
| --- | --- |
| `pDataBuffer`, `pDataSource`, `pDataStream` | PCM source and its current read position. |
| `pFramesOut`, `frameCount`, `pFramesRead` | Output buffer, requested PCM frames and actual frames read. |
| `pResourceManager`, `pName`, `pData`, `format`, `channels`, `sampleRate` | PCM registration specifies manager, name, data, format, channels and sample rate in Hz. |

- [`audio\ma_resource_manager_data_buffer_read_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L46911)
- [`audio\ma_resource_manager_data_source_read_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L46929)
- [`audio\ma_resource_manager_data_stream_read_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L46942)
- [`audio\ma_resource_manager_register_decoded_data`](../../docs/core_catalog/bindings/audio.lm2#L47073)
- [`audio\ma_resource_manager_register_decoded_data_w`](../../docs/core_catalog/bindings/audio.lm2#L47078)


[All operator groups](../operators.en.md) · [Audio](audio.en.md)
