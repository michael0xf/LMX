# Reading and decoding

Reading and decoding — the cute_sound, dr_flac, dr_mp3, dr_wav, miniaudio, minimp3 and SDL 3 libraries.

[All operator groups](../operators.en.md) · [Audio](audio.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `audio`.

A decoder reads compressed bytes from memory, a file or read methods and writes PCM to an output buffer. The returned frame count gives the amount actually produced; the next read continues using the same decoder state.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| cute_sound | [Help](../../docs/core_catalog/bindings/bundles_extra_cute_sound.help.lmx) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L1028) | Load audio sources and schedule playback/mixing through owned engine objects. |
| dr_flac | [Help](../../docs/core_catalog/bindings/media_dr_flac.help.lmx) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L2061) | Decode FLAC from explicit streams or memory and seek in PCM frames rather than interleaved individual samples. |
| dr_mp3 | [Help](../../docs/core_catalog/bindings/media_dr_mp3.help.lmx) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L2728) | Decode MPEG audio frames using explicit decoder state and caller-owned PCM storage. |
| dr_wav | [Help](../../docs/core_catalog/bindings/media_dr_wav.help.lmx) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L3359) | Read and write WAV audio and convert packed sample bytes independently of host byte order. |
| miniaudio | [Help](../../docs/core_catalog/bindings/media_miniaudio.help.lmx) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L48473) | Create audio devices and process PCM with explicit ownership; scalar gain conversion needs no audio device. |
| minimp3 | [Help](../../docs/core_catalog/bindings/media_minimp3.help.lmx) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L66458) | Detect and decode MPEG audio from explicit memory buffers or streams. |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L68605) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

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

- [`audio\ma_decoding_backend_config_init`](../../docs/core_catalog/bindings/audio.lm2#L70186)
- [`audio\ma_decode_file`](../../docs/core_catalog/bindings/audio.lm2#L70168)
- [`audio\ma_decode_from_vfs`](../../docs/core_catalog/bindings/audio.lm2#L70169)
- [`audio\ma_decode_memory`](../../docs/core_catalog/bindings/audio.lm2#L70170)
- [`audio\ma_decoder_config_init`](../../docs/core_catalog/bindings/audio.lm2#L70171)
- [`audio\ma_decoder_config_init_default`](../../docs/core_catalog/bindings/audio.lm2#L70172)
- [`audio\ma_decoder_get_available_frames`](../../docs/core_catalog/bindings/audio.lm2#L70173)
- [`audio\ma_decoder_get_cursor_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L70174)
- [`audio\ma_decoder_get_data_format`](../../docs/core_catalog/bindings/audio.lm2#L70175)
- [`audio\ma_decoder_get_length_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L70176)
- [`audio\ma_decoder_init`](../../docs/core_catalog/bindings/audio.lm2#L70177)
- [`audio\ma_decoder_init_file`](../../docs/core_catalog/bindings/audio.lm2#L70178)
- [`audio\ma_decoder_init_file_w`](../../docs/core_catalog/bindings/audio.lm2#L70179)
- [`audio\ma_decoder_init_memory`](../../docs/core_catalog/bindings/audio.lm2#L70180)
- [`audio\ma_decoder_init_vfs`](../../docs/core_catalog/bindings/audio.lm2#L70181)
- [`audio\ma_decoder_init_vfs_w`](../../docs/core_catalog/bindings/audio.lm2#L70182)
- [`audio\ma_decoder_read_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L70183)
- [`audio\ma_decoder_seek_to_pcm_frame`](../../docs/core_catalog/bindings/audio.lm2#L70184)
- [`audio\ma_decoder_uninit`](../../docs/core_catalog/bindings/audio.lm2#L70185)


<a id="family-audio-wav"></a>
### WAV data

| Arguments | Meaning and use |
| --- | --- |
| `pWav`, `framesToRead`, `pBufferOut` | Open WAV, requested PCM-frame count and output buffer large enough for all channels. |
| `filename`, `path`, `data`, `dataSize`, `src` | File, encoded in-memory WAV or SDL stream; `dataSize` is a byte count. |
| `channelsOut`, `sampleRateOut`, `totalFrameCountOut` | Output properties: channels, sample rate in Hz and total PCM-frame count. |
| `spec`, `audio_buf`, `audio_len` | SDL returns the format, allocated PCM buffer and its byte size. |
| `onRead`, `onSeek`, `onTell`, `pUserData`, `pAllocationCallbacks` | Input and allocation callbacks; user data is passed to the callbacks. |

- [`audio\LoadWAV`](../../docs/core_catalog/bindings/audio.lm2#L69748) — Loads a WAV from a file path.
- [`audio\LoadWAV_IO`](../../docs/core_catalog/bindings/audio.lm2#L69749) — Load the audio data of a WAVE file into memory.
- [`audio\cs_load_wav`](../../docs/core_catalog/bindings/audio.lm2#L69784) — Load a WAV file from disk or memory.
- [`audio\cs_load_wav_rw`](../../docs/core_catalog/bindings/audio.lm2#L69785)
- [`audio\cs_read_mem_wav`](../../docs/core_catalog/bindings/audio.lm2#L69801)
- [`audio\drwav_open_and_read_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L69936)
- [`audio\drwav_open_and_read_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L69937)
- [`audio\drwav_open_and_read_pcm_frames_s32`](../../docs/core_catalog/bindings/audio.lm2#L69938)
- [`audio\drwav_open_file_and_read_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L69939)
- [`audio\drwav_open_file_and_read_pcm_frames_f32_w`](../../docs/core_catalog/bindings/audio.lm2#L69940)
- [`audio\drwav_open_file_and_read_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L69941)
- [`audio\drwav_open_file_and_read_pcm_frames_s16_w`](../../docs/core_catalog/bindings/audio.lm2#L69942)
- [`audio\drwav_open_file_and_read_pcm_frames_s32`](../../docs/core_catalog/bindings/audio.lm2#L69943)
- [`audio\drwav_open_file_and_read_pcm_frames_s32_w`](../../docs/core_catalog/bindings/audio.lm2#L69944)
- [`audio\drwav_open_memory_and_read_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L69945)
- [`audio\drwav_open_memory_and_read_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L69946)
- [`audio\drwav_open_memory_and_read_pcm_frames_s32`](../../docs/core_catalog/bindings/audio.lm2#L69947)
- [`audio\drwav_read_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L69948)
- [`audio\drwav_read_pcm_frames_be`](../../docs/core_catalog/bindings/audio.lm2#L69949)
- [`audio\drwav_read_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L69950)
- [`audio\drwav_read_pcm_frames_f32be`](../../docs/core_catalog/bindings/audio.lm2#L69951)
- [`audio\drwav_read_pcm_frames_f32le`](../../docs/core_catalog/bindings/audio.lm2#L69952)
- [`audio\drwav_read_pcm_frames_le`](../../docs/core_catalog/bindings/audio.lm2#L69953)
- [`audio\drwav_read_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L69954)
- [`audio\drwav_read_pcm_frames_s16be`](../../docs/core_catalog/bindings/audio.lm2#L69955)
- [`audio\drwav_read_pcm_frames_s16le`](../../docs/core_catalog/bindings/audio.lm2#L69956)
- [`audio\drwav_read_pcm_frames_s32`](../../docs/core_catalog/bindings/audio.lm2#L69957)
- [`audio\drwav_read_pcm_frames_s32be`](../../docs/core_catalog/bindings/audio.lm2#L69958)
- [`audio\drwav_read_pcm_frames_s32le`](../../docs/core_catalog/bindings/audio.lm2#L69959)
- [`audio\drwav_read_raw`](../../docs/core_catalog/bindings/audio.lm2#L69960)


<a id="family-audio-ogg"></a>
### Ogg data

| Arguments | Meaning and use |
| --- | --- |
| `path`, `rw`, `memory`, `size` | Ogg source: file, SDL stream or `memory` buffer of `size` bytes. |
| `err` | Destination for an error message; a successful call returns loaded audio data. |

- [`audio\cs_load_ogg`](../../docs/core_catalog/bindings/audio.lm2#L69782)
- [`audio\cs_load_ogg_rw`](../../docs/core_catalog/bindings/audio.lm2#L69783)
- [`audio\cs_read_mem_ogg`](../../docs/core_catalog/bindings/audio.lm2#L69800)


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

- [`audio\drflac_close`](../../docs/core_catalog/bindings/audio.lm2#L69827)
- [`audio\drflac_free`](../../docs/core_catalog/bindings/audio.lm2#L69828)
- [`audio\drflac_init_cuesheet_track_iterator`](../../docs/core_catalog/bindings/audio.lm2#L69829)
- [`audio\drflac_init_vorbis_comment_iterator`](../../docs/core_catalog/bindings/audio.lm2#L69830)
- [`audio\drflac_next_cuesheet_track`](../../docs/core_catalog/bindings/audio.lm2#L69831)
- [`audio\drflac_next_vorbis_comment`](../../docs/core_catalog/bindings/audio.lm2#L69832)
- [`audio\drflac_open`](../../docs/core_catalog/bindings/audio.lm2#L69833)
- [`audio\drflac_open_and_read_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L69834)
- [`audio\drflac_open_and_read_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L69835)
- [`audio\drflac_open_and_read_pcm_frames_s32`](../../docs/core_catalog/bindings/audio.lm2#L69836)
- [`audio\drflac_open_file`](../../docs/core_catalog/bindings/audio.lm2#L69837)
- [`audio\drflac_open_file_and_read_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L69838)
- [`audio\drflac_open_file_and_read_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L69839)
- [`audio\drflac_open_file_and_read_pcm_frames_s32`](../../docs/core_catalog/bindings/audio.lm2#L69840)
- [`audio\drflac_open_file_w`](../../docs/core_catalog/bindings/audio.lm2#L69841)
- [`audio\drflac_open_file_with_metadata`](../../docs/core_catalog/bindings/audio.lm2#L69842)
- [`audio\drflac_open_file_with_metadata_w`](../../docs/core_catalog/bindings/audio.lm2#L69843)
- [`audio\drflac_open_memory`](../../docs/core_catalog/bindings/audio.lm2#L69844)
- [`audio\drflac_open_memory_and_read_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L69845)
- [`audio\drflac_open_memory_and_read_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L69846)
- [`audio\drflac_open_memory_and_read_pcm_frames_s32`](../../docs/core_catalog/bindings/audio.lm2#L69847)
- [`audio\drflac_open_memory_with_metadata`](../../docs/core_catalog/bindings/audio.lm2#L69848)
- [`audio\drflac_open_relaxed`](../../docs/core_catalog/bindings/audio.lm2#L69849)
- [`audio\drflac_open_with_metadata`](../../docs/core_catalog/bindings/audio.lm2#L69850)
- [`audio\drflac_open_with_metadata_relaxed`](../../docs/core_catalog/bindings/audio.lm2#L69851)
- [`audio\drflac_read_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L69852)
- [`audio\drflac_read_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L69853)
- [`audio\drflac_read_pcm_frames_s32`](../../docs/core_catalog/bindings/audio.lm2#L69854)
- [`audio\drflac_seek_to_pcm_frame`](../../docs/core_catalog/bindings/audio.lm2#L69855)
- [`audio\drflac_version`](../../docs/core_catalog/bindings/audio.lm2#L69856)
- [`audio\drflac_version_string`](../../docs/core_catalog/bindings/audio.lm2#L69857)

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

- [`audio\drmp3_bind_seek_table`](../../docs/core_catalog/bindings/audio.lm2#L69858)
- [`audio\drmp3_calculate_seek_points`](../../docs/core_catalog/bindings/audio.lm2#L69859)
- [`audio\drmp3_free`](../../docs/core_catalog/bindings/audio.lm2#L69860)
- [`audio\drmp3_get_mp3_and_pcm_frame_count`](../../docs/core_catalog/bindings/audio.lm2#L69861)
- [`audio\drmp3_get_mp3_frame_count`](../../docs/core_catalog/bindings/audio.lm2#L69862)
- [`audio\drmp3_get_pcm_frame_count`](../../docs/core_catalog/bindings/audio.lm2#L69863)
- [`audio\drmp3_init`](../../docs/core_catalog/bindings/audio.lm2#L69864)
- [`audio\drmp3_init_file`](../../docs/core_catalog/bindings/audio.lm2#L69865)
- [`audio\drmp3_init_file_w`](../../docs/core_catalog/bindings/audio.lm2#L69866)
- [`audio\drmp3_init_file_with_metadata`](../../docs/core_catalog/bindings/audio.lm2#L69867)
- [`audio\drmp3_init_file_with_metadata_w`](../../docs/core_catalog/bindings/audio.lm2#L69868)
- [`audio\drmp3_init_memory`](../../docs/core_catalog/bindings/audio.lm2#L69869)
- [`audio\drmp3_init_memory_with_metadata`](../../docs/core_catalog/bindings/audio.lm2#L69870)
- [`audio\drmp3_malloc`](../../docs/core_catalog/bindings/audio.lm2#L69871)
- [`audio\drmp3_open_and_read_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L69872)
- [`audio\drmp3_open_and_read_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L69873)
- [`audio\drmp3_open_file_and_read_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L69874)
- [`audio\drmp3_open_file_and_read_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L69875)
- [`audio\drmp3_open_memory_and_read_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L69876)
- [`audio\drmp3_open_memory_and_read_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L69877)
- [`audio\drmp3_read_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L69878)
- [`audio\drmp3_read_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L69879)
- [`audio\drmp3_seek_to_pcm_frame`](../../docs/core_catalog/bindings/audio.lm2#L69880)
- [`audio\drmp3_uninit`](../../docs/core_catalog/bindings/audio.lm2#L69881)
- [`audio\drmp3_version`](../../docs/core_catalog/bindings/audio.lm2#L69882)
- [`audio\drmp3_version_string`](../../docs/core_catalog/bindings/audio.lm2#L69883)
- [`audio\drmp3dec_decode_frame`](../../docs/core_catalog/bindings/audio.lm2#L69884)
- [`audio\drmp3dec_f32_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L69885)
- [`audio\drmp3dec_init`](../../docs/core_catalog/bindings/audio.lm2#L69886)
- [`audio\mp3dec_decode_frame`](../../docs/core_catalog/bindings/audio.lm2#L70916)
- [`audio\mp3dec_detect`](../../docs/core_catalog/bindings/audio.lm2#L70917)
- [`audio\mp3dec_detect_buf`](../../docs/core_catalog/bindings/audio.lm2#L70918)
- [`audio\mp3dec_detect_cb`](../../docs/core_catalog/bindings/audio.lm2#L70919)
- [`audio\mp3dec_detect_w`](../../docs/core_catalog/bindings/audio.lm2#L70920)
- [`audio\mp3dec_ex_close`](../../docs/core_catalog/bindings/audio.lm2#L70921)
- [`audio\mp3dec_ex_open`](../../docs/core_catalog/bindings/audio.lm2#L70922)
- [`audio\mp3dec_ex_open_buf`](../../docs/core_catalog/bindings/audio.lm2#L70923)
- [`audio\mp3dec_ex_open_cb`](../../docs/core_catalog/bindings/audio.lm2#L70924)
- [`audio\mp3dec_ex_open_w`](../../docs/core_catalog/bindings/audio.lm2#L70925)
- [`audio\mp3dec_ex_read`](../../docs/core_catalog/bindings/audio.lm2#L70926)
- [`audio\mp3dec_ex_read_frame`](../../docs/core_catalog/bindings/audio.lm2#L70927)
- [`audio\mp3dec_ex_seek`](../../docs/core_catalog/bindings/audio.lm2#L70928)
- [`audio\mp3dec_f32_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L70929)
- [`audio\mp3dec_init`](../../docs/core_catalog/bindings/audio.lm2#L70930)
- [`audio\mp3dec_iterate`](../../docs/core_catalog/bindings/audio.lm2#L70931)
- [`audio\mp3dec_iterate_buf`](../../docs/core_catalog/bindings/audio.lm2#L70932)
- [`audio\mp3dec_iterate_cb`](../../docs/core_catalog/bindings/audio.lm2#L70933)
- [`audio\mp3dec_iterate_w`](../../docs/core_catalog/bindings/audio.lm2#L70934)
- [`audio\mp3dec_load`](../../docs/core_catalog/bindings/audio.lm2#L70935)
- [`audio\mp3dec_load_buf`](../../docs/core_catalog/bindings/audio.lm2#L70936)
- [`audio\mp3dec_load_cb`](../../docs/core_catalog/bindings/audio.lm2#L70937)
- [`audio\mp3dec_load_w`](../../docs/core_catalog/bindings/audio.lm2#L70938)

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

- [`audio\ma_audio_buffer_read_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L70011)
- [`audio\ma_audio_buffer_ref_read_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L70018)


<a id="family-audio-source"></a>
### Data-source interface

| Arguments | Meaning and use |
| --- | --- |
| `pDataSource` | PCM source and its current read position. |
| `pFramesOut`, `frameCount`, `pFramesRead` | Output buffer, requested PCM frames and actual frames read. |

- [`audio\ma_data_source_read_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L70156)


<a id="family-audio-resource"></a>
### Resource management

| Arguments | Meaning and use |
| --- | --- |
| `pDataBuffer`, `pDataSource`, `pDataStream` | PCM source and its current read position. |
| `pFramesOut`, `frameCount`, `pFramesRead` | Output buffer, requested PCM frames and actual frames read. |
| `pResourceManager`, `pName`, `pData`, `format`, `channels`, `sampleRate` | PCM registration specifies manager, name, data, format, channels and sample rate in Hz. |

- [`audio\ma_resource_manager_data_buffer_read_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L70626)
- [`audio\ma_resource_manager_data_source_read_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L70641)
- [`audio\ma_resource_manager_data_stream_read_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L70654)
- [`audio\ma_resource_manager_register_decoded_data`](../../docs/core_catalog/bindings/audio.lm2#L70667)
- [`audio\ma_resource_manager_register_decoded_data_w`](../../docs/core_catalog/bindings/audio.lm2#L70668)


[All operator groups](../operators.en.md) · [Audio](audio.en.md)
