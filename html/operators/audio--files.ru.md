# Файлы, контейнеры и позиционирование

Файлы, контейнеры и позиционирование — библиотеки dr_wav и miniaudio.

[Все группы операторов](../operators.ru.md) · [Звук](audio.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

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

| Аргументы | Назначение и использование |
| --- | --- |
| `pWav` | Состояние WAV-файла с текущей позицией чтения. |
| `pIn`, `pOut`, `sampleCount` | Буферы преобразования формата и число отдельных отсчётов, включая все каналы. |
| `data`, `dataSize`, `filename` | Байты WAV в памяти и их размер либо имя файла. |
| `onRead`, `onSeek`, `onTell`, `pUserData`, `onChunk`, `pChunkUserData` | Callback чтения/позиционирования и обработки chunk с соответствующими пользовательскими данными. |
| `flags`, `pAllocationCallbacks` | Режим открытия и функции управления выделяемой памятью. |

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

| Аргументы | Назначение и использование |
| --- | --- |
| `pVFS`, `file`, `pFile`, `pFilePath`, `openMode` | Интерфейс виртуального ввода-вывода, открытый файл либо место для его handle, путь и режим открытия. |
| `pDst`, `pSrc`, `sizeInBytes`, `pBytesRead`, `pBytesWritten` | Буфер чтения/записи, запрошенный размер в байтах и фактически переданное число байтов. |
| `offset`, `origin`, `pCursor` | Смещение в байтах, точка отсчёта для seek и место для текущей позиции. |
| `ppData`, `pSize`, `pInfo` | Результат чтения всего файла, его размер либо сведения о файле. |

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


[Все группы операторов](../operators.ru.md) · [Звук](audio.ru.md)
