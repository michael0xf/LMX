# Files, containers and seeking

Files, containers and seeking — the dr_wav and miniaudio libraries.

[All operator groups](../operators.en.md) · [Audio](audio.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `audio`.

The file interface manages a container and read position. Audio lengths and positions are often measured in PCM frames; byte operations address the container itself. Close an open file when reading or writing is complete.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| dr_wav | [Help](../../docs/core_catalog/bindings/media_dr_wav.help.lmx) | [Adapters](../../docs/core_catalog/bindings/media_dr_wav.lm3) | Read and write WAV audio and convert packed sample bytes independently of host byte order. |
| miniaudio | [Help](../../docs/core_catalog/bindings/media_miniaudio.help.lmx) | [Adapters](../../docs/core_catalog/bindings/media_miniaudio.lm3) | Create audio devices and process PCM with explicit ownership; scalar gain conversion needs no audio device. |

<a id="purpose-files"></a>
## Files, containers and seeking


<a id="family-audio-wav"></a>
### WAV data

| Arguments | Meaning and use |
| --- | --- |
| `pWav` | WAV-file state with the current read position. |
| `pIn`, `pOut`, `sampleCount` | Format-conversion buffers and individual sample count across all channels. |
| `data`, `dataSize`, `filename` | WAV bytes in memory and their size, or a filename. |
| `onRead`, `onSeek`, `onTell`, `pUserData`, `onChunk`, `pChunkUserData` | Read/seek/tell and chunk-processing callbacks with their respective user data. |
| `flags`, `pAllocationCallbacks` | Opening flags and memory-allocation callbacks. |

- [`audio\drwav_alaw_to_f32`](../../docs/core_catalog/bindings/media_dr_wav.lm3#L855)
- [`audio\drwav_alaw_to_s16`](../../docs/core_catalog/bindings/media_dr_wav.lm3#L869)
- [`audio\drwav_alaw_to_s32`](../../docs/core_catalog/bindings/media_dr_wav.lm3#L883)
- [`audio\drwav_bytes_to_f32`](../../docs/core_catalog/bindings/media_dr_wav.lm3#L897)
- [`audio\drwav_bytes_to_s16`](../../docs/core_catalog/bindings/media_dr_wav.lm3#L909)
- [`audio\drwav_bytes_to_s32`](../../docs/core_catalog/bindings/media_dr_wav.lm3#L921)
- [`audio\drwav_bytes_to_s64`](../../docs/core_catalog/bindings/media_dr_wav.lm3#L933)
- [`audio\drwav_bytes_to_u16`](../../docs/core_catalog/bindings/media_dr_wav.lm3#L945)
- [`audio\drwav_bytes_to_u32`](../../docs/core_catalog/bindings/media_dr_wav.lm3#L957)
- [`audio\drwav_bytes_to_u64`](../../docs/core_catalog/bindings/media_dr_wav.lm3#L969)
- [`audio\drwav_f32_to_s16`](../../docs/core_catalog/bindings/media_dr_wav.lm3#L981)
- [`audio\drwav_f32_to_s32`](../../docs/core_catalog/bindings/media_dr_wav.lm3#L995)
- [`audio\drwav_f64_to_f32`](../../docs/core_catalog/bindings/media_dr_wav.lm3#L1009)
- [`audio\drwav_f64_to_s16`](../../docs/core_catalog/bindings/media_dr_wav.lm3#L1023)
- [`audio\drwav_f64_to_s32`](../../docs/core_catalog/bindings/media_dr_wav.lm3#L1037)
- [`audio\drwav_fmt_get_format`](../../docs/core_catalog/bindings/media_dr_wav.lm3#L1051)
- [`audio\drwav_fourcc_equal`](../../docs/core_catalog/bindings/media_dr_wav.lm3#L1063)
- [`audio\drwav_free`](../../docs/core_catalog/bindings/media_dr_wav.lm3#L1076)
- [`audio\drwav_get_cursor_in_pcm_frames`](../../docs/core_catalog/bindings/media_dr_wav.lm3#L1089)
- [`audio\drwav_get_length_in_pcm_frames`](../../docs/core_catalog/bindings/media_dr_wav.lm3#L1102)
- [`audio\drwav_guid_equal`](../../docs/core_catalog/bindings/media_dr_wav.lm3#L1115)
- [`audio\drwav_init`](../../docs/core_catalog/bindings/media_dr_wav.lm3#L1128)
- [`audio\drwav_init_ex`](../../docs/core_catalog/bindings/media_dr_wav.lm3#L1145)
- [`audio\drwav_init_file`](../../docs/core_catalog/bindings/media_dr_wav.lm3#L1165)
- [`audio\drwav_init_file_ex`](../../docs/core_catalog/bindings/media_dr_wav.lm3#L1179)
- [`audio\drwav_init_file_ex_w`](../../docs/core_catalog/bindings/media_dr_wav.lm3#L1196)
- [`audio\drwav_init_file_w`](../../docs/core_catalog/bindings/media_dr_wav.lm3#L1213)
- [`audio\drwav_init_file_with_metadata`](../../docs/core_catalog/bindings/media_dr_wav.lm3#L1227)
- [`audio\drwav_init_file_with_metadata_w`](../../docs/core_catalog/bindings/media_dr_wav.lm3#L1242)
- [`audio\drwav_init_memory`](../../docs/core_catalog/bindings/media_dr_wav.lm3#L1351)
- [`audio\drwav_init_memory_ex`](../../docs/core_catalog/bindings/media_dr_wav.lm3#L1366)
- [`audio\drwav_init_memory_with_metadata`](../../docs/core_catalog/bindings/media_dr_wav.lm3#L1384)
- [`audio\drwav_init_with_metadata`](../../docs/core_catalog/bindings/media_dr_wav.lm3#L1450)
- [`audio\drwav_mulaw_to_f32`](../../docs/core_catalog/bindings/media_dr_wav.lm3#L1538)
- [`audio\drwav_mulaw_to_s16`](../../docs/core_catalog/bindings/media_dr_wav.lm3#L1552)
- [`audio\drwav_mulaw_to_s32`](../../docs/core_catalog/bindings/media_dr_wav.lm3#L1566)
- [`audio\drwav_s16_to_f32`](../../docs/core_catalog/bindings/media_dr_wav.lm3#L1966)
- [`audio\drwav_s16_to_s32`](../../docs/core_catalog/bindings/media_dr_wav.lm3#L1980)
- [`audio\drwav_s24_to_f32`](../../docs/core_catalog/bindings/media_dr_wav.lm3#L1994)
- [`audio\drwav_s24_to_s16`](../../docs/core_catalog/bindings/media_dr_wav.lm3#L2008)
- [`audio\drwav_s24_to_s32`](../../docs/core_catalog/bindings/media_dr_wav.lm3#L2022)
- [`audio\drwav_s32_to_f32`](../../docs/core_catalog/bindings/media_dr_wav.lm3#L2036)
- [`audio\drwav_s32_to_s16`](../../docs/core_catalog/bindings/media_dr_wav.lm3#L2050)
- [`audio\drwav_seek_to_pcm_frame`](../../docs/core_catalog/bindings/media_dr_wav.lm3#L2064)
- [`audio\drwav_take_ownership_of_metadata`](../../docs/core_catalog/bindings/media_dr_wav.lm3#L2077)
- [`audio\drwav_u8_to_f32`](../../docs/core_catalog/bindings/media_dr_wav.lm3#L2104)
- [`audio\drwav_u8_to_s16`](../../docs/core_catalog/bindings/media_dr_wav.lm3#L2118)
- [`audio\drwav_u8_to_s32`](../../docs/core_catalog/bindings/media_dr_wav.lm3#L2132)
- [`audio\drwav_uninit`](../../docs/core_catalog/bindings/media_dr_wav.lm3#L2146)
- [`audio\drwav_version`](../../docs/core_catalog/bindings/media_dr_wav.lm3#L2158)
- [`audio\drwav_version_string`](../../docs/core_catalog/bindings/media_dr_wav.lm3#L2172)

<a id="example-capi_019ad58396e9b129"></a>
#### Example: `audio\drwav_bytes_to_s16`

Convert bytes [52,18] to signed sample 4660 (0x1234).

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_media_dr_wav\capi_019ad58396e9b129(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `data` | Two readable uint8_t bytes [52,18], least significant byte first. |

The example check expects: `4660`.

[LMX example](../../docs/core_catalog/bindings/media_dr_wav.help.lmx#L43) · [LMX test](../../docs/core_catalog/bindings/media_dr_wav.help.lmx#L60)


<a id="family-audio-file"></a>
### Files and virtual I/O

| Arguments | Meaning and use |
| --- | --- |
| `pVFS`, `file`, `pFile`, `pFilePath`, `openMode` | Virtual I/O interface, open file or handle destination, path and opening mode. |
| `pDst`, `pSrc`, `sizeInBytes`, `pBytesRead`, `pBytesWritten` | Read/write buffer, requested byte count and actual bytes transferred. |
| `offset`, `origin`, `pCursor` | Byte offset, seek origin and destination for the current position. |
| `ppData`, `pSize`, `pInfo` | Whole-file read result and size, or file information. |

- [`audio\ma_default_vfs_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L11267)
- [`audio\ma_vfs_close`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L20732)
- [`audio\ma_vfs_info`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L20745)
- [`audio\ma_vfs_open`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L20759)
- [`audio\ma_vfs_open_and_read_file`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L20774)
- [`audio\ma_vfs_open_w`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L20790)
- [`audio\ma_vfs_read`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L20805)
- [`audio\ma_vfs_seek`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L20821)
- [`audio\ma_vfs_tell`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L20836)
- [`audio\ma_vfs_write`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L20850)


[All operator groups](../operators.en.md) · [Audio](audio.en.md)
