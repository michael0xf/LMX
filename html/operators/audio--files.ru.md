# Файлы, контейнеры и позиционирование

Файлы, контейнеры и позиционирование — библиотеки dr_wav и miniaudio.

[Все группы операторов](../operators.ru.md) · [Звук](audio.ru.md)

Группа: `audio`.

| Библиотека | Справка | Адаптеры | Каталог |
| --- | --- | --- | --- |
| dr_wav | [Справка](../../docs/core_catalog/bindings/media_dr_wav.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/media_dr_wav.lm3) | [Каталог](../../docs/core_catalog/catalog/media_dr_wav.lmx) |
| miniaudio | [Справка](../../docs/core_catalog/bindings/media_miniaudio.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/media_miniaudio.lm3) | [Каталог](../../docs/core_catalog/catalog/media_miniaudio.lmx) |

<a id="purpose-files"></a>
## Файлы, контейнеры и позиционирование

- [`audio\drwav_alaw_to_f32`](../../docs/core_catalog/catalog/media_dr_wav.lmx#L170)
- [`audio\drwav_alaw_to_s16`](../../docs/core_catalog/catalog/media_dr_wav.lmx#L171)
- [`audio\drwav_alaw_to_s32`](../../docs/core_catalog/catalog/media_dr_wav.lmx#L172)
- [`audio\drwav_bytes_to_f32`](../../docs/core_catalog/catalog/media_dr_wav.lmx#L180)
- [`audio\drwav_bytes_to_s16`](../../docs/core_catalog/catalog/media_dr_wav.lmx#L182)
- [`audio\drwav_bytes_to_s32`](../../docs/core_catalog/catalog/media_dr_wav.lmx#L183)
- [`audio\drwav_bytes_to_s64`](../../docs/core_catalog/catalog/media_dr_wav.lmx#L184)
- [`audio\drwav_bytes_to_u16`](../../docs/core_catalog/catalog/media_dr_wav.lmx#L185)
- [`audio\drwav_bytes_to_u32`](../../docs/core_catalog/catalog/media_dr_wav.lmx#L189)
- [`audio\drwav_bytes_to_u64`](../../docs/core_catalog/catalog/media_dr_wav.lmx#L193)
- [`audio\drwav_f32_to_s16`](../../docs/core_catalog/catalog/media_dr_wav.lmx#L199)
- [`audio\drwav_f32_to_s32`](../../docs/core_catalog/catalog/media_dr_wav.lmx#L200)
- [`audio\drwav_f64_to_f32`](../../docs/core_catalog/catalog/media_dr_wav.lmx#L201)
- [`audio\drwav_f64_to_s16`](../../docs/core_catalog/catalog/media_dr_wav.lmx#L202)
- [`audio\drwav_f64_to_s32`](../../docs/core_catalog/catalog/media_dr_wav.lmx#L203)
- [`audio\drwav_fmt_get_format`](../../docs/core_catalog/catalog/media_dr_wav.lmx#L204)
- [`audio\drwav_fourcc_equal`](../../docs/core_catalog/catalog/media_dr_wav.lmx#L206)
- [`audio\drwav_free`](../../docs/core_catalog/catalog/media_dr_wav.lmx#L207)
- [`audio\drwav_get_cursor_in_pcm_frames`](../../docs/core_catalog/catalog/media_dr_wav.lmx#L209)
- [`audio\drwav_get_length_in_pcm_frames`](../../docs/core_catalog/catalog/media_dr_wav.lmx#L210)
- [`audio\drwav_guid_equal`](../../docs/core_catalog/catalog/media_dr_wav.lmx#L211)
- [`audio\drwav_init`](../../docs/core_catalog/catalog/media_dr_wav.lmx#L212)
- [`audio\drwav_init_ex`](../../docs/core_catalog/catalog/media_dr_wav.lmx#L214)
- [`audio\drwav_init_file`](../../docs/core_catalog/catalog/media_dr_wav.lmx#L215)
- [`audio\drwav_init_file_ex`](../../docs/core_catalog/catalog/media_dr_wav.lmx#L217)
- [`audio\drwav_init_file_ex_w`](../../docs/core_catalog/catalog/media_dr_wav.lmx#L218)
- [`audio\drwav_init_file_w`](../../docs/core_catalog/catalog/media_dr_wav.lmx#L219)
- [`audio\drwav_init_file_with_metadata`](../../docs/core_catalog/catalog/media_dr_wav.lmx#L220)
- [`audio\drwav_init_file_with_metadata_w`](../../docs/core_catalog/catalog/media_dr_wav.lmx#L221)
- [`audio\drwav_init_memory`](../../docs/core_catalog/catalog/media_dr_wav.lmx#L231)
- [`audio\drwav_init_memory_ex`](../../docs/core_catalog/catalog/media_dr_wav.lmx#L232)
- [`audio\drwav_init_memory_with_metadata`](../../docs/core_catalog/catalog/media_dr_wav.lmx#L233)
- [`audio\drwav_init_with_metadata`](../../docs/core_catalog/catalog/media_dr_wav.lmx#L238)
- [`audio\drwav_mulaw_to_f32`](../../docs/core_catalog/catalog/media_dr_wav.lmx#L247)
- [`audio\drwav_mulaw_to_s16`](../../docs/core_catalog/catalog/media_dr_wav.lmx#L248)
- [`audio\drwav_mulaw_to_s32`](../../docs/core_catalog/catalog/media_dr_wav.lmx#L249)
- [`audio\drwav_s16_to_f32`](../../docs/core_catalog/catalog/media_dr_wav.lmx#L296)
- [`audio\drwav_s16_to_s32`](../../docs/core_catalog/catalog/media_dr_wav.lmx#L297)
- [`audio\drwav_s24_to_f32`](../../docs/core_catalog/catalog/media_dr_wav.lmx#L298)
- [`audio\drwav_s24_to_s16`](../../docs/core_catalog/catalog/media_dr_wav.lmx#L299)
- [`audio\drwav_s24_to_s32`](../../docs/core_catalog/catalog/media_dr_wav.lmx#L300)
- [`audio\drwav_s32_to_f32`](../../docs/core_catalog/catalog/media_dr_wav.lmx#L301)
- [`audio\drwav_s32_to_s16`](../../docs/core_catalog/catalog/media_dr_wav.lmx#L302)
- [`audio\drwav_seek_to_pcm_frame`](../../docs/core_catalog/catalog/media_dr_wav.lmx#L306)
- [`audio\drwav_take_ownership_of_metadata`](../../docs/core_catalog/catalog/media_dr_wav.lmx#L307)
- [`audio\drwav_u8_to_f32`](../../docs/core_catalog/catalog/media_dr_wav.lmx#L310)
- [`audio\drwav_u8_to_s16`](../../docs/core_catalog/catalog/media_dr_wav.lmx#L311)
- [`audio\drwav_u8_to_s32`](../../docs/core_catalog/catalog/media_dr_wav.lmx#L312)
- [`audio\drwav_uninit`](../../docs/core_catalog/catalog/media_dr_wav.lmx#L313)
- [`audio\drwav_version`](../../docs/core_catalog/catalog/media_dr_wav.lmx#L314)
- [`audio\drwav_version_string`](../../docs/core_catalog/catalog/media_dr_wav.lmx#L315)
- [`audio\ma_default_vfs_init`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L1672)
- [`audio\ma_vfs_close`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L4037)
- [`audio\ma_vfs_info`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L4038)
- [`audio\ma_vfs_open`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L4039)
- [`audio\ma_vfs_open_and_read_file`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L4040)
- [`audio\ma_vfs_open_w`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L4043)
- [`audio\ma_vfs_read`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L4052)
- [`audio\ma_vfs_seek`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L4053)
- [`audio\ma_vfs_tell`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L4054)
- [`audio\ma_vfs_write`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L4055)

<a id="example-capi_019ad58396e9b129"></a>
### Пример: `audio\drwav_bytes_to_s16`

Преобразование байтов [52,18] в знаковый отсчёт 4660 (0x1234).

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

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `data` | Два доступных для чтения байта `uint8_t`: `[52,18]`, младший байт первым. |

В проверке примера ожидается: `4660`.

[Пример и проверка результата](../../docs/core_catalog/bindings/media_dr_wav.help.lmx)

[Все группы операторов](../operators.ru.md) · [Звук](audio.ru.md)
