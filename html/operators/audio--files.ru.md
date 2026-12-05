# Файлы, контейнеры и позиционирование

Файлы, контейнеры и позиционирование — библиотеки dr_wav и miniaudio.

[Все группы операторов](../operators.ru.md) · [Звук](audio.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `audio`.

Файловый интерфейс управляет контейнером и положением чтения. Для звуковых данных длина и позиция часто выражаются в PCM-кадрах; байтовые операции работают с самим контейнером. Открытый файл закрывается после завершения чтения или записи.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| dr_wav | [Справка](../../docs/core_catalog/bindings/media_dr_wav.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/audio.lm2#L3026) | Чтение и запись WAV и преобразование упакованных отсчётов независимо от порядка байтов платформы. |
| miniaudio | [Справка](../../docs/core_catalog/bindings/media_miniaudio.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/audio.lm2#L43170) | Создание аудиоустройств и обработка PCM с явным владением. |

<a id="purpose-files"></a>
## Файлы, контейнеры и позиционирование


<a id="family-audio-wav"></a>
### Данные WAV

| Аргументы | Назначение и использование |
| --- | --- |
| `pWav` | Состояние WAV-файла с текущей позицией чтения. |
| `pIn`, `pOut`, `sampleCount` | Буферы преобразования формата и число отдельных отсчётов, включая все каналы. |
| `data`, `dataSize`, `filename` | Байты WAV в памяти и их размер либо имя файла. |
| `onRead`, `onSeek`, `onTell`, `pUserData`, `onChunk`, `pChunkUserData` | Callback чтения/позиционирования и обработки chunk с соответствующими пользовательскими данными. |
| `flags`, `pAllocationCallbacks` | Режим открытия и функции управления выделяемой памятью. |

- [`audio\drwav_alaw_to_f32`](../../docs/core_catalog/bindings/audio.lm2#L3386)
- [`audio\drwav_alaw_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L3391)
- [`audio\drwav_alaw_to_s32`](../../docs/core_catalog/bindings/audio.lm2#L3396)
- [`audio\drwav_bytes_to_f32`](../../docs/core_catalog/bindings/audio.lm2#L3646)
- [`audio\drwav_bytes_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L3651)
- [`audio\drwav_bytes_to_s32`](../../docs/core_catalog/bindings/audio.lm2#L3656)
- [`audio\drwav_bytes_to_s64`](../../docs/core_catalog/bindings/audio.lm2#L3661)
- [`audio\drwav_bytes_to_u16`](../../docs/core_catalog/bindings/audio.lm2#L3666)
- [`audio\drwav_bytes_to_u32`](../../docs/core_catalog/bindings/audio.lm2#L3671)
- [`audio\drwav_bytes_to_u64`](../../docs/core_catalog/bindings/audio.lm2#L3676)
- [`audio\drwav_f32_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L3401)
- [`audio\drwav_f32_to_s32`](../../docs/core_catalog/bindings/audio.lm2#L3406)
- [`audio\drwav_f64_to_f32`](../../docs/core_catalog/bindings/audio.lm2#L3411)
- [`audio\drwav_f64_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L3416)
- [`audio\drwav_f64_to_s32`](../../docs/core_catalog/bindings/audio.lm2#L3421)
- [`audio\drwav_fmt_get_format`](../../docs/core_catalog/bindings/audio.lm2#L3725)
- [`audio\drwav_fourcc_equal`](../../docs/core_catalog/bindings/audio.lm2#L3636)
- [`audio\drwav_free`](../../docs/core_catalog/bindings/audio.lm2#L3834)
- [`audio\drwav_get_cursor_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L3798)
- [`audio\drwav_get_length_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L3809)
- [`audio\drwav_guid_equal`](../../docs/core_catalog/bindings/audio.lm2#L3624)
- [`audio\drwav_init`](../../docs/core_catalog/bindings/audio.lm2#L3065)
- [`audio\drwav_init_ex`](../../docs/core_catalog/bindings/audio.lm2#L3101)
- [`audio\drwav_init_file`](../../docs/core_catalog/bindings/audio.lm2#L3764)
- [`audio\drwav_init_file_ex`](../../docs/core_catalog/bindings/audio.lm2#L3329)
- [`audio\drwav_init_file_ex_w`](../../docs/core_catalog/bindings/audio.lm2#L3334)
- [`audio\drwav_init_file_w`](../../docs/core_catalog/bindings/audio.lm2#L3769)
- [`audio\drwav_init_file_with_metadata`](../../docs/core_catalog/bindings/audio.lm2#L3546)
- [`audio\drwav_init_file_with_metadata_w`](../../docs/core_catalog/bindings/audio.lm2#L3551)
- [`audio\drwav_init_memory`](../../docs/core_catalog/bindings/audio.lm2#L3517)
- [`audio\drwav_init_memory_ex`](../../docs/core_catalog/bindings/audio.lm2#L3503)
- [`audio\drwav_init_memory_with_metadata`](../../docs/core_catalog/bindings/audio.lm2#L3532)
- [`audio\drwav_init_with_metadata`](../../docs/core_catalog/bindings/audio.lm2#L3082)
- [`audio\drwav_mulaw_to_f32`](../../docs/core_catalog/bindings/audio.lm2#L3426)
- [`audio\drwav_mulaw_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L3431)
- [`audio\drwav_mulaw_to_s32`](../../docs/core_catalog/bindings/audio.lm2#L3436)
- [`audio\drwav_s16_to_f32`](../../docs/core_catalog/bindings/audio.lm2#L3441)
- [`audio\drwav_s16_to_s32`](../../docs/core_catalog/bindings/audio.lm2#L3446)
- [`audio\drwav_s24_to_f32`](../../docs/core_catalog/bindings/audio.lm2#L3451)
- [`audio\drwav_s24_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L3456)
- [`audio\drwav_s24_to_s32`](../../docs/core_catalog/bindings/audio.lm2#L3461)
- [`audio\drwav_s32_to_f32`](../../docs/core_catalog/bindings/audio.lm2#L3466)
- [`audio\drwav_s32_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L3471)
- [`audio\drwav_seek_to_pcm_frame`](../../docs/core_catalog/bindings/audio.lm2#L3113)
- [`audio\drwav_take_ownership_of_metadata`](../../docs/core_catalog/bindings/audio.lm2#L3747)
- [`audio\drwav_u8_to_f32`](../../docs/core_catalog/bindings/audio.lm2#L3476)
- [`audio\drwav_u8_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L3481)
- [`audio\drwav_u8_to_s32`](../../docs/core_catalog/bindings/audio.lm2#L3486)
- [`audio\drwav_uninit`](../../docs/core_catalog/bindings/audio.lm2#L3752)
- [`audio\drwav_version`](../../docs/core_catalog/bindings/audio.lm2#L3737)
- [`audio\drwav_version_string`](../../docs/core_catalog/bindings/audio.lm2#L3612)

<a id="example-capi_019ad58396e9b129"></a>
#### Пример: `audio\drwav_bytes_to_s16`

Преобразование байтов [52,18] в знаковый отсчёт 4660 (0x1234).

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

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `data` | Два доступных для чтения байта `uint8_t`: `[52,18]`, младший байт первым. |

В проверке примера ожидается: `4660`.

[Пример на LMX](../../docs/core_catalog/bindings/media_dr_wav.help.lmx#L45) · [Тест на LMX](../../docs/core_catalog/bindings/media_dr_wav.help.lmx#L61)


<a id="family-audio-file"></a>
### Чтение файлов и виртуальный ввод-вывод

| Аргументы | Назначение и использование |
| --- | --- |
| `pVFS`, `file`, `pFile`, `pFilePath`, `openMode` | Интерфейс виртуального ввода-вывода, открытый файл либо место для его handle, путь и режим открытия. |
| `pDst`, `pSrc`, `sizeInBytes`, `pBytesRead`, `pBytesWritten` | Буфер чтения/записи, запрошенный размер в байтах и фактически переданное число байтов. |
| `offset`, `origin`, `pCursor` | Смещение в байтах, точка отсчёта для seek и место для текущей позиции. |
| `ppData`, `pSize`, `pInfo` | Результат чтения всего файла, его размер либо сведения о файле. |

- [`audio\ma_default_vfs_init`](../../docs/core_catalog/bindings/audio.lm2#L51217)
- [`audio\ma_vfs_close`](../../docs/core_catalog/bindings/audio.lm2#L45278)
- [`audio\ma_vfs_info`](../../docs/core_catalog/bindings/audio.lm2#L46051)
- [`audio\ma_vfs_open`](../../docs/core_catalog/bindings/audio.lm2#L47033)
- [`audio\ma_vfs_open_and_read_file`](../../docs/core_catalog/bindings/audio.lm2#L51281)
- [`audio\ma_vfs_open_w`](../../docs/core_catalog/bindings/audio.lm2#L47038)
- [`audio\ma_vfs_read`](../../docs/core_catalog/bindings/audio.lm2#L45583)
- [`audio\ma_vfs_seek`](../../docs/core_catalog/bindings/audio.lm2#L45664)
- [`audio\ma_vfs_tell`](../../docs/core_catalog/bindings/audio.lm2#L46039)
- [`audio\ma_vfs_write`](../../docs/core_catalog/bindings/audio.lm2#L45597)


[Все группы операторов](../operators.ru.md) · [Звук](audio.ru.md)
