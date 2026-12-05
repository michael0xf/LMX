# Files, containers and seeking

Files, containers and seeking — the dr_wav and miniaudio libraries.

[All operator groups](../operators.en.md) · [Audio](audio.en.md)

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

- `audio\drwav_alaw_to_f32`
- `audio\drwav_alaw_to_s16`
- `audio\drwav_alaw_to_s32`
- `audio\drwav_bytes_to_f32`
- `audio\drwav_bytes_to_s16`
- `audio\drwav_bytes_to_s32`
- `audio\drwav_bytes_to_s64`
- `audio\drwav_bytes_to_u16`
- `audio\drwav_bytes_to_u32`
- `audio\drwav_bytes_to_u64`
- `audio\drwav_f32_to_s16`
- `audio\drwav_f32_to_s32`
- `audio\drwav_f64_to_f32`
- `audio\drwav_f64_to_s16`
- `audio\drwav_f64_to_s32`
- `audio\drwav_fmt_get_format`
- `audio\drwav_fourcc_equal`
- `audio\drwav_free`
- `audio\drwav_get_cursor_in_pcm_frames`
- `audio\drwav_get_length_in_pcm_frames`
- `audio\drwav_guid_equal`
- `audio\drwav_init`
- `audio\drwav_init_ex`
- `audio\drwav_init_file`
- `audio\drwav_init_file_ex`
- `audio\drwav_init_file_ex_w`
- `audio\drwav_init_file_w`
- `audio\drwav_init_file_with_metadata`
- `audio\drwav_init_file_with_metadata_w`
- `audio\drwav_init_memory`
- `audio\drwav_init_memory_ex`
- `audio\drwav_init_memory_with_metadata`
- `audio\drwav_init_with_metadata`
- `audio\drwav_mulaw_to_f32`
- `audio\drwav_mulaw_to_s16`
- `audio\drwav_mulaw_to_s32`
- `audio\drwav_s16_to_f32`
- `audio\drwav_s16_to_s32`
- `audio\drwav_s24_to_f32`
- `audio\drwav_s24_to_s16`
- `audio\drwav_s24_to_s32`
- `audio\drwav_s32_to_f32`
- `audio\drwav_s32_to_s16`
- `audio\drwav_seek_to_pcm_frame`
- `audio\drwav_take_ownership_of_metadata`
- `audio\drwav_u8_to_f32`
- `audio\drwav_u8_to_s16`
- `audio\drwav_u8_to_s32`
- `audio\drwav_uninit`
- `audio\drwav_version`
- `audio\drwav_version_string`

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

- `audio\ma_default_vfs_init`
- `audio\ma_vfs_close`
- `audio\ma_vfs_info`
- `audio\ma_vfs_open`
- `audio\ma_vfs_open_and_read_file`
- `audio\ma_vfs_open_w`
- `audio\ma_vfs_read`
- `audio\ma_vfs_seek`
- `audio\ma_vfs_tell`
- `audio\ma_vfs_write`


[All operator groups](../operators.en.md) · [Audio](audio.en.md)
