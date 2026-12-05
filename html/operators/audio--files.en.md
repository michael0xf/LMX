# Files, containers and seeking

Files, containers and seeking — the dr_wav and miniaudio libraries.

[All operator groups](../operators.en.md) · [Audio](audio.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `audio`.

The file interface manages a container and read position. Audio lengths and positions are often measured in PCM frames; byte operations address the container itself. Close an open file when reading or writing is complete.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| dr_wav | [Help](../../docs/core_catalog/bindings/media_dr_wav.help.lmx) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L3359) | Read and write WAV audio and convert packed sample bytes independently of host byte order. |
| miniaudio | [Help](../../docs/core_catalog/bindings/media_miniaudio.help.lmx) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L48473) | Create audio devices and process PCM with explicit ownership; scalar gain conversion needs no audio device. |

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

- [`audio\drwav_alaw_to_f32`](../../docs/core_catalog/bindings/audio.lm2#L69887)
- [`audio\drwav_alaw_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L69888)
- [`audio\drwav_alaw_to_s32`](../../docs/core_catalog/bindings/audio.lm2#L69889)
- [`audio\drwav_bytes_to_f32`](../../docs/core_catalog/bindings/audio.lm2#L69890)
- [`audio\drwav_bytes_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L69891)
- [`audio\drwav_bytes_to_s32`](../../docs/core_catalog/bindings/audio.lm2#L69892)
- [`audio\drwav_bytes_to_s64`](../../docs/core_catalog/bindings/audio.lm2#L69893)
- [`audio\drwav_bytes_to_u16`](../../docs/core_catalog/bindings/audio.lm2#L69894)
- [`audio\drwav_bytes_to_u32`](../../docs/core_catalog/bindings/audio.lm2#L69895)
- [`audio\drwav_bytes_to_u64`](../../docs/core_catalog/bindings/audio.lm2#L69896)
- [`audio\drwav_f32_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L69897)
- [`audio\drwav_f32_to_s32`](../../docs/core_catalog/bindings/audio.lm2#L69898)
- [`audio\drwav_f64_to_f32`](../../docs/core_catalog/bindings/audio.lm2#L69899)
- [`audio\drwav_f64_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L69900)
- [`audio\drwav_f64_to_s32`](../../docs/core_catalog/bindings/audio.lm2#L69901)
- [`audio\drwav_fmt_get_format`](../../docs/core_catalog/bindings/audio.lm2#L69902)
- [`audio\drwav_fourcc_equal`](../../docs/core_catalog/bindings/audio.lm2#L69903)
- [`audio\drwav_free`](../../docs/core_catalog/bindings/audio.lm2#L69904)
- [`audio\drwav_get_cursor_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L69905)
- [`audio\drwav_get_length_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L69906)
- [`audio\drwav_guid_equal`](../../docs/core_catalog/bindings/audio.lm2#L69907)
- [`audio\drwav_init`](../../docs/core_catalog/bindings/audio.lm2#L69908)
- [`audio\drwav_init_ex`](../../docs/core_catalog/bindings/audio.lm2#L69909)
- [`audio\drwav_init_file`](../../docs/core_catalog/bindings/audio.lm2#L69910)
- [`audio\drwav_init_file_ex`](../../docs/core_catalog/bindings/audio.lm2#L69911)
- [`audio\drwav_init_file_ex_w`](../../docs/core_catalog/bindings/audio.lm2#L69912)
- [`audio\drwav_init_file_w`](../../docs/core_catalog/bindings/audio.lm2#L69913)
- [`audio\drwav_init_file_with_metadata`](../../docs/core_catalog/bindings/audio.lm2#L69914)
- [`audio\drwav_init_file_with_metadata_w`](../../docs/core_catalog/bindings/audio.lm2#L69915)
- [`audio\drwav_init_memory`](../../docs/core_catalog/bindings/audio.lm2#L69922)
- [`audio\drwav_init_memory_ex`](../../docs/core_catalog/bindings/audio.lm2#L69923)
- [`audio\drwav_init_memory_with_metadata`](../../docs/core_catalog/bindings/audio.lm2#L69924)
- [`audio\drwav_init_with_metadata`](../../docs/core_catalog/bindings/audio.lm2#L69928)
- [`audio\drwav_mulaw_to_f32`](../../docs/core_catalog/bindings/audio.lm2#L69933)
- [`audio\drwav_mulaw_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L69934)
- [`audio\drwav_mulaw_to_s32`](../../docs/core_catalog/bindings/audio.lm2#L69935)
- [`audio\drwav_s16_to_f32`](../../docs/core_catalog/bindings/audio.lm2#L69961)
- [`audio\drwav_s16_to_s32`](../../docs/core_catalog/bindings/audio.lm2#L69962)
- [`audio\drwav_s24_to_f32`](../../docs/core_catalog/bindings/audio.lm2#L69963)
- [`audio\drwav_s24_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L69964)
- [`audio\drwav_s24_to_s32`](../../docs/core_catalog/bindings/audio.lm2#L69965)
- [`audio\drwav_s32_to_f32`](../../docs/core_catalog/bindings/audio.lm2#L69966)
- [`audio\drwav_s32_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L69967)
- [`audio\drwav_seek_to_pcm_frame`](../../docs/core_catalog/bindings/audio.lm2#L69968)
- [`audio\drwav_take_ownership_of_metadata`](../../docs/core_catalog/bindings/audio.lm2#L69969)
- [`audio\drwav_u8_to_f32`](../../docs/core_catalog/bindings/audio.lm2#L69971)
- [`audio\drwav_u8_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L69972)
- [`audio\drwav_u8_to_s32`](../../docs/core_catalog/bindings/audio.lm2#L69973)
- [`audio\drwav_uninit`](../../docs/core_catalog/bindings/audio.lm2#L69974)
- [`audio\drwav_version`](../../docs/core_catalog/bindings/audio.lm2#L69975)
- [`audio\drwav_version_string`](../../docs/core_catalog/bindings/audio.lm2#L69976)

<a id="example-capi_019ad58396e9b129"></a>
#### Example: `audio\drwav_bytes_to_s16`

Convert bytes [52,18] to signed sample 4660 (0x1234).

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: audio\dr_wav\prepared\drwav_bytes_to_s16(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `data` | Two readable uint8_t bytes [52,18], least significant byte first. |

The example check expects: `4660`.

[LMX example](../../docs/core_catalog/bindings/media_dr_wav.help.lmx#L45) · [LMX test](../../docs/core_catalog/bindings/media_dr_wav.help.lmx#L61)


<a id="family-audio-file"></a>
### Files and virtual I/O

| Arguments | Meaning and use |
| --- | --- |
| `pVFS`, `file`, `pFile`, `pFilePath`, `openMode` | Virtual I/O interface, open file or handle destination, path and opening mode. |
| `pDst`, `pSrc`, `sizeInBytes`, `pBytesRead`, `pBytesWritten` | Read/write buffer, requested byte count and actual bytes transferred. |
| `offset`, `origin`, `pCursor` | Byte offset, seek origin and destination for the current position. |
| `ppData`, `pSize`, `pInfo` | Whole-file read result and size, or file information. |

- [`audio\ma_default_vfs_init`](../../docs/core_catalog/bindings/audio.lm2#L70187)
- [`audio\ma_vfs_close`](../../docs/core_catalog/bindings/audio.lm2#L70896)
- [`audio\ma_vfs_info`](../../docs/core_catalog/bindings/audio.lm2#L70897)
- [`audio\ma_vfs_open`](../../docs/core_catalog/bindings/audio.lm2#L70898)
- [`audio\ma_vfs_open_and_read_file`](../../docs/core_catalog/bindings/audio.lm2#L70899)
- [`audio\ma_vfs_open_w`](../../docs/core_catalog/bindings/audio.lm2#L70900)
- [`audio\ma_vfs_read`](../../docs/core_catalog/bindings/audio.lm2#L70901)
- [`audio\ma_vfs_seek`](../../docs/core_catalog/bindings/audio.lm2#L70902)
- [`audio\ma_vfs_tell`](../../docs/core_catalog/bindings/audio.lm2#L70903)
- [`audio\ma_vfs_write`](../../docs/core_catalog/bindings/audio.lm2#L70904)


[All operator groups](../operators.en.md) · [Audio](audio.en.md)
