# Файлы, контейнеры и позиционирование

Файлы, контейнеры и позиционирование — библиотеки dr_wav и miniaudio.

[Все группы операторов](../operators.ru.md) · [Звук](audio.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `audio`.

Файловый интерфейс управляет контейнером и положением чтения. Для звуковых данных длина и позиция часто выражаются в PCM-кадрах; байтовые операции работают с самим контейнером. Открытый файл закрывается после завершения чтения или записи.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| dr_wav | [Справка](../../docs/core_catalog/bindings/media_dr_wav.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/audio.lm2#L3359) | Чтение и запись WAV и преобразование упакованных отсчётов независимо от порядка байтов платформы. |
| miniaudio | [Справка](../../docs/core_catalog/bindings/media_miniaudio.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/audio.lm2#L48473) | Создание аудиоустройств и обработка PCM с явным владением. |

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


[Все группы операторов](../operators.ru.md) · [Звук](audio.ru.md)
