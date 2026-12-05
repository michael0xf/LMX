# Файлы, контейнеры и позиционирование

Файлы, контейнеры и позиционирование — библиотеки dr_wav и miniaudio.

[Все группы операторов](../operators.ru.md) · [Звук](audio.ru.md)

Группа: `audio`.

Файловый интерфейс управляет контейнером и положением чтения. Для звуковых данных длина и позиция часто выражаются в PCM-кадрах; байтовые операции работают с самим контейнером. Открытый файл закрывается после завершения чтения или записи.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| dr_wav | [Справка](../../docs/core_catalog/bindings/media_dr_wav.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/media_dr_wav.lm3) | Чтение и запись WAV и преобразование упакованных отсчётов независимо от порядка байтов платформы. |
| miniaudio | [Справка](../../docs/core_catalog/bindings/media_miniaudio.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/media_miniaudio.lm3) | Создание аудиоустройств и обработка PCM с явным владением. |

<a id="purpose-files"></a>
## Файлы, контейнеры и позиционирование


<a id="family-audio-wav"></a>
### Данные WAV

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
#### Пример: `audio\drwav_bytes_to_s16`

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

[Пример на LMX](../../docs/core_catalog/bindings/media_dr_wav.help.lmx#L43) · [Тест на LMX](../../docs/core_catalog/bindings/media_dr_wav.help.lmx#L60)


<a id="family-audio-file"></a>
### Чтение файлов и виртуальный ввод-вывод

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


[Все группы операторов](../operators.ru.md) · [Звук](audio.ru.md)
