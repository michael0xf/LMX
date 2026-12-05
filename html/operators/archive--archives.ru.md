# Архивные записи и файлы

Архивные записи и файлы — библиотеки LZ4, LZMA SDK, microtar, miniz, MiniZip, zip и zlib.

[Все группы операторов](../operators.ru.md) · [Архивы и сжатие](archive.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `archive`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| zip | [Справка](../../docs/core_catalog/bindings/archives_kuba_zip.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/archives_kuba_zip.lm3) | Создание, чтение и дополнение ZIP-архивов через дескриптор архива и явно открытую текущую запись. |
| LZMA SDK | [Справка](../../docs/core_catalog/bindings/archives_lzma_sdk.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3) | Кодирование LZMA/LZMA2, архивные операции и контрольные суммы. |
| zlib | [Справка](../../docs/core_catalog/bindings/base_zlib.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/base_zlib.lm3) | Сжатие DEFLATE/zlib, контрольные суммы и потоковое состояние. |
| LZ4 | [Справка](../../docs/core_catalog/bindings/systems_lz4.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/systems_lz4.lm3) | Быстрое сжатие блоков без потерь. |
| microtar | [Справка](../../docs/core_catalog/bindings/systems_microtar.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/systems_microtar.lm3) | Компактное чтение и запись TAR с явно заданными функциями read, write, seek и close. |
| miniz | [Справка](../../docs/core_catalog/bindings/systems_miniz.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/systems_miniz.lm3) | Deflate, zlib-совместимое сжатие, ZIP и самостоятельные операции контрольных сумм. |
| MiniZip | [Справка](../../docs/core_catalog/bindings/xlsxio_minizip.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/xlsxio_minizip.lm3) | Чтение и запись ZIP-архивов и поиск записей по имени. |

<a id="purpose-archives"></a>
## Архивные записи и файлы

Архив содержит записи с именами, размерами и данными. Сначала открывают архив, затем выбирают запись; запись закрывают до закрытия архива. Потоки gzip и TAR имеют собственные операции чтения и завершения.

### Открытие и содержимое записи

| Аргументы | Назначение и использование |
| --- | --- |
| `pZip`, `file`, `zip`, `tar`, `pArchive_filename` | Открытый архив, его поток или путь к файлу. Операции над текущей записью используют тот же архив, в котором она была открыта. |
| `filename`, `file_index`, `pArchive_name`, `pFilename`, `name`, `entryname`, `src_file_index` | Имя или индекс выбирает запись внутри архива; путь к извлекаемому файлу задаётся отдельно. |
| `buf_size`, `pBuf`, `buf`, `size`, `bufsize`, `data`, `pvBuf`, `ptr` | Буфер содержимого и его размер в байтах. Для read предоставляют место для данных, для write — записываемые данные. |
| `flags`, `method`, `level`, `raw`, `level_and_flags`, `password`, `zip64`, `windowBits` | Формат и параметры записи: метод и уровень сжатия, флаги, режим raw/ZIP64 и параметры защиты там, где они предусмотрены операцией. |
| `zipfi`, `h` | Заголовок и метаданные записи или архива. В get-операциях передают место для результата; размер текстового буфера ограничивает запись имени или комментария. |
| `comment`, `extrafield_local`, `size_extrafield_local`, `extrafield_global`, `size_extrafield_global`, `pComment`, `comment_size` | Комментарий и дополнительные поля ZIP. Каждое поле передаётся вместе с собственной длиной. |
| `pCallback`, `pOpaque`, `read_callback`, `callback_opaque`, `on_extract`, `arg` | Обработчик чтения или извлечения и данные, которые архивный API передаст этому обработчику. |

- [`archive\mtar_find`](../../docs/core_catalog/bindings/systems_microtar.lm3#L159)
- [`archive\mtar_next`](../../docs/core_catalog/bindings/systems_microtar.lm3#L173)
- [`archive\mtar_read_data`](../../docs/core_catalog/bindings/systems_microtar.lm3#L199)
- [`archive\mtar_read_header`](../../docs/core_catalog/bindings/systems_microtar.lm3#L213)
- [`archive\mtar_write_data`](../../docs/core_catalog/bindings/systems_microtar.lm3#L263)
- [`archive\mtar_write_dir_header`](../../docs/core_catalog/bindings/systems_microtar.lm3#L277)
- [`archive\mtar_write_file_header`](../../docs/core_catalog/bindings/systems_microtar.lm3#L290)
- [`archive\mtar_write_header`](../../docs/core_catalog/bindings/systems_microtar.lm3#L304)
- [`archive\mz_zip_reader_extract_file_iter_new`](../../docs/core_catalog/bindings/systems_miniz.lm3#L1988)
- [`archive\mz_zip_reader_extract_file_to_callback`](../../docs/core_catalog/bindings/systems_miniz.lm3#L2002)
- [`archive\mz_zip_reader_extract_file_to_cfile`](../../docs/core_catalog/bindings/systems_miniz.lm3#L2018)
- [`archive\mz_zip_reader_extract_file_to_file`](../../docs/core_catalog/bindings/systems_miniz.lm3#L2033)
- [`archive\mz_zip_reader_extract_file_to_heap`](../../docs/core_catalog/bindings/systems_miniz.lm3#L2048)
- [`archive\mz_zip_reader_extract_file_to_mem`](../../docs/core_catalog/bindings/systems_miniz.lm3#L2063)
- [`archive\mz_zip_reader_extract_file_to_mem_no_alloc`](../../docs/core_catalog/bindings/systems_miniz.lm3#L2079)
- [`archive\mz_zip_reader_extract_iter_free`](../../docs/core_catalog/bindings/systems_miniz.lm3#L2097)
- [`archive\mz_zip_reader_extract_iter_new`](../../docs/core_catalog/bindings/systems_miniz.lm3#L2109)
- [`archive\mz_zip_reader_extract_iter_read`](../../docs/core_catalog/bindings/systems_miniz.lm3#L2123)
- [`archive\mz_zip_reader_extract_to_callback`](../../docs/core_catalog/bindings/systems_miniz.lm3#L2137)
- [`archive\mz_zip_reader_extract_to_cfile`](../../docs/core_catalog/bindings/systems_miniz.lm3#L2153)
- [`archive\mz_zip_reader_extract_to_file`](../../docs/core_catalog/bindings/systems_miniz.lm3#L2168)
- [`archive\mz_zip_reader_extract_to_heap`](../../docs/core_catalog/bindings/systems_miniz.lm3#L2183)
- [`archive\mz_zip_reader_extract_to_mem`](../../docs/core_catalog/bindings/systems_miniz.lm3#L2198)
- [`archive\mz_zip_reader_extract_to_mem_no_alloc`](../../docs/core_catalog/bindings/systems_miniz.lm3#L2214)
- [`archive\mz_zip_writer_add_cfile`](../../docs/core_catalog/bindings/systems_miniz.lm3#L2486)
- [`archive\mz_zip_writer_add_file`](../../docs/core_catalog/bindings/systems_miniz.lm3#L2509)
- [`archive\mz_zip_writer_add_from_zip_reader`](../../docs/core_catalog/bindings/systems_miniz.lm3#L2526)
- [`archive\mz_zip_writer_add_mem`](../../docs/core_catalog/bindings/systems_miniz.lm3#L2540)
- [`archive\mz_zip_writer_add_mem_ex`](../../docs/core_catalog/bindings/systems_miniz.lm3#L2556)
- [`archive\mz_zip_writer_add_mem_ex_v2`](../../docs/core_catalog/bindings/systems_miniz.lm3#L2576)
- [`archive\mz_zip_writer_add_read_buf_callback`](../../docs/core_catalog/bindings/systems_miniz.lm3#L2601)
- [`archive\unzCloseCurrentFile`](../../docs/core_catalog/bindings/xlsxio_minizip.lm3#L640)
- [`archive\unzOpenCurrentFile`](../../docs/core_catalog/bindings/xlsxio_minizip.lm3#L920)
- [`archive\unzOpenCurrentFile2`](../../docs/core_catalog/bindings/xlsxio_minizip.lm3#L932)
- [`archive\unzOpenCurrentFile3`](../../docs/core_catalog/bindings/xlsxio_minizip.lm3#L947)
- [`archive\unzOpenCurrentFilePassword`](../../docs/core_catalog/bindings/xlsxio_minizip.lm3#L963)
- [`archive\unzReadCurrentFile`](../../docs/core_catalog/bindings/xlsxio_minizip.lm3#L976)
- [`archive\zipOpenNewFileInZip`](../../docs/core_catalog/bindings/xlsxio_minizip.lm3#L1219)
- [`archive\zipOpenNewFileInZip2`](../../docs/core_catalog/bindings/xlsxio_minizip.lm3#L1240)
- [`archive\zipOpenNewFileInZip2_64`](../../docs/core_catalog/bindings/xlsxio_minizip.lm3#L1262)
- [`archive\zipOpenNewFileInZip3`](../../docs/core_catalog/bindings/xlsxio_minizip.lm3#L1285)
- [`archive\zipOpenNewFileInZip3_64`](../../docs/core_catalog/bindings/xlsxio_minizip.lm3#L1312)
- [`archive\zipOpenNewFileInZip4`](../../docs/core_catalog/bindings/xlsxio_minizip.lm3#L1340)
- [`archive\zipOpenNewFileInZip4_64`](../../docs/core_catalog/bindings/xlsxio_minizip.lm3#L1369)
- [`archive\zipOpenNewFileInZip64`](../../docs/core_catalog/bindings/xlsxio_minizip.lm3#L1399)
- [`archive\zip_entry_close`](../../docs/core_catalog/bindings/archives_kuba_zip.lm3#L503) — Закрыть элемент ZIP, сбросить буфер и освободить ресурсы.
- [`archive\zip_entry_extract`](../../docs/core_catalog/bindings/archives_kuba_zip.lm3#L551) — Извлечь текущий элемент ZIP через callback `on_extract`.
- [`archive\zip_entry_fread`](../../docs/core_catalog/bindings/archives_kuba_zip.lm3#L565) — Извлечь текущий элемент ZIP в файл.
- [`archive\zip_entry_fwrite`](../../docs/core_catalog/bindings/archives_kuba_zip.lm3#L578) — Сжать файл в текущий элемент ZIP.
- [`archive\zip_entry_noallocread`](../../docs/core_catalog/bindings/archives_kuba_zip.lm3#L651) — Извлечь текущий элемент ZIP в готовый буфер без выделения памяти.
- [`archive\zip_entry_noallocreadwithoffset`](../../docs/core_catalog/bindings/archives_kuba_zip.lm3#L665) — Извлечь часть текущего элемента ZIP в готовый буфер без выделения памяти.
- [`archive\zip_entry_open`](../../docs/core_catalog/bindings/archives_kuba_zip.lm3#L680) — Открыть элемент ZIP-архива по имени.
- [`archive\zip_entry_openbyindex`](../../docs/core_catalog/bindings/archives_kuba_zip.lm3#L693) — Открыть элемент ZIP-архива по индексу.
- [`archive\zip_entry_opencasesensitive`](../../docs/core_catalog/bindings/archives_kuba_zip.lm3#L706) — Открыть элемент ZIP-архива по имени.
- [`archive\zip_entry_read`](../../docs/core_catalog/bindings/archives_kuba_zip.lm3#L719) — Извлечь текущий элемент ZIP в выходной буфер.
- [`archive\zip_entry_write`](../../docs/core_catalog/bindings/archives_kuba_zip.lm3#L757) — Сжать входной буфер в текущий элемент ZIP.

<a id="example-capi_77ed8f2eca2347c3"></a>
#### Пример: `archive\mtar_read_header`

Распознавание полностью нулевого заголовка TAR как штатного конца архива.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_systems_microtar\capi_77ed8f2eca2347c3(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `arg_tar` | Корректный `mtar_t` с позицией 0 и синхронными callback чтения и перемещения по буферу как минимум из 512 нулевых байтов. |
| `arg_h` | Допустимый доступный для записи выходной `mtar_header_t`; при `MTAR_ENULLRECORD` его содержимое игнорируется. |

Условия примера:

- Callback чтения передаёт весь запрошенный заголовок и возвращает `MTAR_ESUCCESS`; callback перемещения допускает возврат к смещению 0.
- Пример владеет архивом в памяти и выходной структурой. Доступ к файловой системе или сети не требуется.

В проверке примера ожидается: `-7`.

[Пример на LMX](../../docs/core_catalog/bindings/systems_microtar.help.lmx#L48) · [Тест на LMX](../../docs/core_catalog/bindings/systems_microtar.help.lmx#L65)

### Имена, размеры и поиск записей

| Аргументы | Назначение и использование |
| --- | --- |
| `file`, `zip`, `pZip` | Открытый архив, его поток или путь к файлу. Операции над текущей записью используют тот же архив, в котором она была открыта. |
| `file_index`, `pFilename`, `fileIndex` | Имя или индекс выбирает запись внутри архива; путь к извлекаемому файлу задаётся отдельно. |
| `pMem`, `size` | Буфер содержимого и его размер в байтах. Для read предоставляют место для данных, для write — записываемые данные. |
| `szFileName`, `pfile_info`, `pglobal_info`, `fileNameBufferSize`, `szComment`, `commentBufferSize`, `pStat` | Заголовок и метаданные записи или архива. В get-операциях передают место для результата; размер текстового буфера ограничивает запись имени или комментария. |
| `file_pos`, `pos`, `folderIndex`, `offset`, `indexInFolder` | Сохранённая позиция или индекс в структуре архива. Эти значения используют для возврата к записи и адресации её содержимого. |

- [`archive\SzArEx_GetFileNameUtf16`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L5554)
- [`archive\SzArEx_GetFolderFullPackSize`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L5568)
- [`archive\SzArEx_GetFolderStreamPos`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L5582)
- [`archive\mz_zip_get_archive_file_start_offset`](../../docs/core_catalog/bindings/systems_miniz.lm3#L1841)
- [`archive\mz_zip_reader_file_stat`](../../docs/core_catalog/bindings/systems_miniz.lm3#L2232)
- [`archive\mz_zip_reader_get_filename`](../../docs/core_catalog/bindings/systems_miniz.lm3#L2246)
- [`archive\mz_zip_reader_get_num_files`](../../docs/core_catalog/bindings/systems_miniz.lm3#L2261)
- [`archive\mz_zip_reader_is_file_a_directory`](../../docs/core_catalog/bindings/systems_miniz.lm3#L2347)
- [`archive\mz_zip_reader_is_file_encrypted`](../../docs/core_catalog/bindings/systems_miniz.lm3#L2360)
- [`archive\mz_zip_reader_is_file_supported`](../../docs/core_catalog/bindings/systems_miniz.lm3#L2373)
- [`archive\mz_zip_validate_archive`](../../docs/core_catalog/bindings/systems_miniz.lm3#L2430)
- [`archive\mz_zip_validate_file`](../../docs/core_catalog/bindings/systems_miniz.lm3#L2443)
- [`archive\mz_zip_validate_file_archive`](../../docs/core_catalog/bindings/systems_miniz.lm3#L2457)
- [`archive\mz_zip_validate_mem_archive`](../../docs/core_catalog/bindings/systems_miniz.lm3#L2471)
- [`archive\unzGetCurrentFileInfo`](../../docs/core_catalog/bindings/xlsxio_minizip.lm3#L652)
- [`archive\unzGetCurrentFileInfo64`](../../docs/core_catalog/bindings/xlsxio_minizip.lm3#L671)
- [`archive\unzGetFilePos`](../../docs/core_catalog/bindings/xlsxio_minizip.lm3#L702)
- [`archive\unzGetFilePos64`](../../docs/core_catalog/bindings/xlsxio_minizip.lm3#L715)
- [`archive\unzGetGlobalInfo`](../../docs/core_catalog/bindings/xlsxio_minizip.lm3#L742)
- [`archive\unzGetGlobalInfo64`](../../docs/core_catalog/bindings/xlsxio_minizip.lm3#L755)
- [`archive\unzGetOffset`](../../docs/core_catalog/bindings/xlsxio_minizip.lm3#L782)
- [`archive\unzGetOffset64`](../../docs/core_catalog/bindings/xlsxio_minizip.lm3#L794)
- [`archive\unzGoToFilePos`](../../docs/core_catalog/bindings/xlsxio_minizip.lm3#L806)
- [`archive\unzGoToFilePos64`](../../docs/core_catalog/bindings/xlsxio_minizip.lm3#L819)
- [`archive\unzGoToFirstFile`](../../docs/core_catalog/bindings/xlsxio_minizip.lm3#L832)
- [`archive\unzGoToNextFile`](../../docs/core_catalog/bindings/xlsxio_minizip.lm3#L844)
- [`archive\unzLocateFile`](../../docs/core_catalog/bindings/xlsxio_minizip.lm3#L856)
- [`archive\unzSetOffset`](../../docs/core_catalog/bindings/xlsxio_minizip.lm3#L1006)
- [`archive\unzSetOffset64`](../../docs/core_catalog/bindings/xlsxio_minizip.lm3#L1019)
- [`archive\unzStringFileNameCompare`](../../docs/core_catalog/bindings/xlsxio_minizip.lm3#L1032)
- [`archive\zip_entry_comp_size`](../../docs/core_catalog/bindings/archives_kuba_zip.lm3#L515)
- [`archive\zip_entry_dir_offset`](../../docs/core_catalog/bindings/archives_kuba_zip.lm3#L539)
- [`archive\zip_entry_header_offset`](../../docs/core_catalog/bindings/archives_kuba_zip.lm3#L591)
- [`archive\zip_entry_index`](../../docs/core_catalog/bindings/archives_kuba_zip.lm3#L603)
- [`archive\zip_entry_isdir`](../../docs/core_catalog/bindings/archives_kuba_zip.lm3#L615) — Проверить, является ли текущий элемент ZIP каталогом.
- [`archive\zip_entry_issymlink`](../../docs/core_catalog/bindings/archives_kuba_zip.lm3#L627) — Проверить, является ли текущий элемент ZIP символической ссылкой.
- [`archive\zip_entry_name`](../../docs/core_catalog/bindings/archives_kuba_zip.lm3#L639)
- [`archive\zip_entry_size`](../../docs/core_catalog/bindings/archives_kuba_zip.lm3#L733)
- [`archive\zip_entry_uncomp_size`](../../docs/core_catalog/bindings/archives_kuba_zip.lm3#L745)
- [`archive\zip_offset`](../../docs/core_catalog/bindings/archives_kuba_zip.lm3#L798)

<a id="example-capi_7663e78276659375"></a>
#### Пример: `archive\unzStringFileNameCompare`

Сравнение Report.xml и report.XML с явно заданным игнорированием регистра.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_xlsxio_minizip\capi_7663e78276659375(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `arg_fileName1` | Доступная для чтения строка `Report.xml` с завершающим NUL. |
| `arg_fileName2` | Доступная для чтения строка `report.XML` с завершающим NUL. |
| `arg_iCaseSensitivity` | `2` — Явный режим сравнения без учёта регистра; платформенно зависимый режим 0 не используется. |

Условия примера:

- Оба имени заимствуются только для чтения. Вспомогательная функция не открывает ZIP-архив.

В проверке примера ожидается: `0`.

[Пример на LMX](../../docs/core_catalog/bindings/xlsxio_minizip.help.lmx#L51) · [Тест на LMX](../../docs/core_catalog/bindings/xlsxio_minizip.help.lmx#L68)

<a id="example-capi_f65ca532064869ff"></a>
#### Пример: `archive\zip_entry_size`

Чтение несжатого размера записи ZIP в памяти, содержащей abc.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_archives_kuba_zip\capi_f65ca532064869ff(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `zip` | Живой `zip_t` в режиме чтения с открытой записью `sample.txt`, распакованное содержимое которой — ровно три ASCII-байта `abc`. |

Условия примера:

- Создайте или загрузите в память ZIP с записью `sample.txt` длиной ровно три байта. Архив и его буфер должны жить до завершения запроса.

В проверке примера ожидается: `3`.

[Пример на LMX](../../docs/core_catalog/bindings/archives_kuba_zip.help.lmx#L44) · [Тест на LMX](../../docs/core_catalog/bindings/archives_kuba_zip.help.lmx#L61)

### Состояние архива и диагностика

| Аргументы | Назначение и использование |
| --- | --- |
| `pZip`, `file`, `zip`, `zipname` | Открытый архив, его поток или путь к файлу. Операции над текущей записью используют тот же архив, в котором она была открыта. |
| `buf`, `size`, `len` | Буфер содержимого и его размер в байтах. Для read предоставляют место для данных, для write — записываемые данные. |
| `errnum`, `err`, `mz_err`, `err_num` | Код ошибки для получения текста или очистки состояния. В gzerror errnum — место, куда записывается код последней ошибки потока. |
| `szComment`, `uSizeBuf`, `buf`, `len` | Место для комментария или дополнительного поля и допустимая длина записи. |
| `level`, `mode`, `stream`, `zipname`, `password`, `size` | Параметры потока ZIP: источник, режим открытия, уровень сжатия и пароль; size задаёт длину источника в памяти. |

- [`archive\gzerror`](../../docs/core_catalog/bindings/base_zlib.lm3#L1452)
- [`archive\mtar_strerror`](../../docs/core_catalog/bindings/systems_microtar.lm3#L251)
- [`archive\mz_zip_clear_last_error`](../../docs/core_catalog/bindings/systems_miniz.lm3#L1785)
- [`archive\mz_zip_get_archive_size`](../../docs/core_catalog/bindings/systems_miniz.lm3#L1853)
- [`archive\mz_zip_get_central_dir_size`](../../docs/core_catalog/bindings/systems_miniz.lm3#L1865)
- [`archive\mz_zip_get_cfile`](../../docs/core_catalog/bindings/systems_miniz.lm3#L1877)
- [`archive\mz_zip_get_error_string`](../../docs/core_catalog/bindings/systems_miniz.lm3#L1889)
- [`archive\mz_zip_get_last_error`](../../docs/core_catalog/bindings/systems_miniz.lm3#L1901)
- [`archive\mz_zip_get_mode`](../../docs/core_catalog/bindings/systems_miniz.lm3#L1913)
- [`archive\mz_zip_get_type`](../../docs/core_catalog/bindings/systems_miniz.lm3#L1925)
- [`archive\mz_zip_is_zip64`](../../docs/core_catalog/bindings/systems_miniz.lm3#L1937)
- [`archive\mz_zip_peek_last_error`](../../docs/core_catalog/bindings/systems_miniz.lm3#L1949)
- [`archive\mz_zip_set_last_error`](../../docs/core_catalog/bindings/systems_miniz.lm3#L2417)
- [`archive\unzGetCurrentFileZStreamPos64`](../../docs/core_catalog/bindings/xlsxio_minizip.lm3#L690)
- [`archive\unzGetGlobalComment`](../../docs/core_catalog/bindings/xlsxio_minizip.lm3#L728)
- [`archive\unzGetLocalExtrafield`](../../docs/core_catalog/bindings/xlsxio_minizip.lm3#L768)
- [`archive\unzeof`](../../docs/core_catalog/bindings/xlsxio_minizip.lm3#L1046)
- [`archive\unztell`](../../docs/core_catalog/bindings/xlsxio_minizip.lm3#L1058)
- [`archive\unztell64`](../../docs/core_catalog/bindings/xlsxio_minizip.lm3#L1070)
- [`archive\zip_cstream_openwitherror`](../../docs/core_catalog/bindings/archives_kuba_zip.lm3#L448) — Открыть ZIP-архив из существующего потока `FILE` с заданными режимом и уровнем сжатия.
- [`archive\zip_entries_total`](../../docs/core_catalog/bindings/archives_kuba_zip.lm3#L491)
- [`archive\zip_is64`](../../docs/core_catalog/bindings/archives_kuba_zip.lm3#L786) — Проверить наличие заголовков конца центрального каталога ZIP64.
- [`archive\zip_open_with_password_and_error`](../../docs/core_catalog/bindings/archives_kuba_zip.lm3#L840) — Открыть ZIP-архив с паролем и отдельным кодом ошибки.
- [`archive\zip_openwitherror`](../../docs/core_catalog/bindings/archives_kuba_zip.lm3#L856) — Открыть ZIP-архив с заданными режимом и уровнем сжатия.
- [`archive\zip_stream_openwitherror`](../../docs/core_catalog/bindings/archives_kuba_zip.lm3#L944) — Открыть ZIP-поток в памяти.
- [`archive\zip_strerror`](../../docs/core_catalog/bindings/archives_kuba_zip.lm3#L960) — Получить текст ошибки по её номеру.

### Извлечение и изменение записей

| Аргументы | Назначение и использование |
| --- | --- |
| `pZip_filename`, `zip`, `db`, `inStream`, `zipname` | Открытый архив, его поток или путь к файлу. Операции над текущей записью используют тот же архив, в котором она была открыта. |
| `pArchive_name`, `fileIndex` | Имя или индекс выбирает запись внутри архива; путь к извлекаемому файлу задаётся отдельно. |
| `pBuf`, `buf_size`, `len`, `size` | Буфер содержимого и его размер в байтах. Для read предоставляют место для данных, для write — записываемые данные. |
| `pComment`, `comment_size` | Комментарий и дополнительные поля ZIP. Каждое поле передаётся вместе с собственной длиной. |
| `arg`, `on_extract`, `on_extract_entry` | Обработчик чтения или извлечения и данные, которые архивный API передаст этому обработчику. |
| `outBuffer`, `outBufferSize`, `offset`, `outSizeProcessed`, `blockIndex` | В SzArEx_Extract буфер и его размер сохраняют распакованный блок; offset и outSizeProcessed выделяют данные нужного файла внутри него. blockIndex позволяет повторно использовать уже распакованный блок. |
| `entries`, `len`, `dir` | Список удаляемых записей и его длина либо каталог и имя назначения при извлечении. |

- [`archive\SzArEx_Extract`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L5520) — Извлечь файл из архива.
- [`archive\mz_zip_add_mem_to_archive_file_in_place`](../../docs/core_catalog/bindings/systems_miniz.lm3#L1748)
- [`archive\mz_zip_add_mem_to_archive_file_in_place_v2`](../../docs/core_catalog/bindings/systems_miniz.lm3#L1766)
- [`archive\mz_zip_extract_archive_file_to_heap`](../../docs/core_catalog/bindings/systems_miniz.lm3#L1809)
- [`archive\mz_zip_extract_archive_file_to_heap_v2`](../../docs/core_catalog/bindings/systems_miniz.lm3#L1824)
- [`archive\zip_entries_delete`](../../docs/core_catalog/bindings/archives_kuba_zip.lm3#L463) — Удалить элементы ZIP-архива.
- [`archive\zip_entries_deletebyindex`](../../docs/core_catalog/bindings/archives_kuba_zip.lm3#L477) — Удалить элементы ZIP-архива.
- [`archive\zip_extract`](../../docs/core_catalog/bindings/archives_kuba_zip.lm3#L771) — Распаковать ZIP-файл в каталог.
- [`archive\zip_stream_extract`](../../docs/core_catalog/bindings/archives_kuba_zip.lm3#L897) — Распаковать ZIP-поток в каталог.

### Открытие и завершение архива

| Аргументы | Назначение и использование |
| --- | --- |
| `pZip`, `tar`, `zip`, `zipname`, `file`, `inStream` | Открытый архив, его поток или путь к файлу. Операции над текущей записью используют тот же архив, в котором она была открыта. |
| `size`, `buf`, `pBuf`, `pMem`, `bufsize`, `len` | Буфер содержимого и его размер в байтах. Для read предоставляют место для данных, для write — записываемые данные. |
| `flags`, `level`, `password` | Формат и параметры записи: метод и уровень сжатия, флаги, режим raw/ZIP64 и параметры защиты там, где они предусмотрены операцией. |
| `pFilename`, `path`, `size`, `stream`, `pName`, `pFile`, `archive_size`, `existing_size` | Источник или назначение архива: путь, уже открытый файл либо область памяти с длиной. |
| `size_to_reserve_at_beginning`, `initial_allocation_size`, `file_start_ofs`, `file_ofs`, `ppBuf`, `pSize` | Резерв памяти и смещения задают размещение архива. При завершении heap-архива ppBuf и pSize получают готовый буфер и его размер. |
| `p`, `pzlib_filefunc_def`, `alloc`, `allocMain`, `allocTemp` | Состояние архивного API и выбранные аллокаторы или файловые callbacks. Освобождение использует тот же комплект функций, что и создание. |

- [`archive\SzArEx_Free`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L5541)
- [`archive\SzArEx_Init`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L5596)
- [`archive\SzArEx_Open`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L5608) — Открыть архив; возможны ошибки `SZ_ERROR_NO_ARCHIVE`, `SZ_ERROR_ARCHIVE`, `SZ_ERROR_UNSUPPORTED`, `SZ_ERROR_MEM`, `SZ_ERROR_CRC`, `SZ_ERROR_INPUT_EOF`, `SZ_ERROR_FAIL`.
- [`archive\mtar_close`](../../docs/core_catalog/bindings/systems_microtar.lm3#L135)
- [`archive\mtar_finalize`](../../docs/core_catalog/bindings/systems_microtar.lm3#L147)
- [`archive\mtar_open`](../../docs/core_catalog/bindings/systems_microtar.lm3#L185)
- [`archive\mtar_rewind`](../../docs/core_catalog/bindings/systems_microtar.lm3#L226)
- [`archive\mtar_seek`](../../docs/core_catalog/bindings/systems_microtar.lm3#L238)
- [`archive\mz_zip_end`](../../docs/core_catalog/bindings/systems_miniz.lm3#L1797)
- [`archive\mz_zip_read_archive_data`](../../docs/core_catalog/bindings/systems_miniz.lm3#L1961)
- [`archive\mz_zip_reader_end`](../../docs/core_catalog/bindings/systems_miniz.lm3#L1976)
- [`archive\mz_zip_reader_init`](../../docs/core_catalog/bindings/systems_miniz.lm3#L2273)
- [`archive\mz_zip_reader_init_cfile`](../../docs/core_catalog/bindings/systems_miniz.lm3#L2287)
- [`archive\mz_zip_reader_init_file`](../../docs/core_catalog/bindings/systems_miniz.lm3#L2302)
- [`archive\mz_zip_reader_init_file_v2`](../../docs/core_catalog/bindings/systems_miniz.lm3#L2316)
- [`archive\mz_zip_reader_init_mem`](../../docs/core_catalog/bindings/systems_miniz.lm3#L2332)
- [`archive\mz_zip_reader_locate_file`](../../docs/core_catalog/bindings/systems_miniz.lm3#L2386)
- [`archive\mz_zip_reader_locate_file_v2`](../../docs/core_catalog/bindings/systems_miniz.lm3#L2401)
- [`archive\mz_zip_writer_end`](../../docs/core_catalog/bindings/systems_miniz.lm3#L2625)
- [`archive\mz_zip_writer_finalize_archive`](../../docs/core_catalog/bindings/systems_miniz.lm3#L2637)
- [`archive\mz_zip_writer_finalize_heap_archive`](../../docs/core_catalog/bindings/systems_miniz.lm3#L2649)
- [`archive\mz_zip_writer_init`](../../docs/core_catalog/bindings/systems_miniz.lm3#L2663)
- [`archive\mz_zip_writer_init_cfile`](../../docs/core_catalog/bindings/systems_miniz.lm3#L2676)
- [`archive\mz_zip_writer_init_file`](../../docs/core_catalog/bindings/systems_miniz.lm3#L2690)
- [`archive\mz_zip_writer_init_file_v2`](../../docs/core_catalog/bindings/systems_miniz.lm3#L2704)
- [`archive\mz_zip_writer_init_from_reader`](../../docs/core_catalog/bindings/systems_miniz.lm3#L2719)
- [`archive\mz_zip_writer_init_from_reader_v2`](../../docs/core_catalog/bindings/systems_miniz.lm3#L2732)
- [`archive\mz_zip_writer_init_heap`](../../docs/core_catalog/bindings/systems_miniz.lm3#L2746)
- [`archive\mz_zip_writer_init_heap_v2`](../../docs/core_catalog/bindings/systems_miniz.lm3#L2760)
- [`archive\mz_zip_writer_init_v2`](../../docs/core_catalog/bindings/systems_miniz.lm3#L2775)
- [`archive\mz_zip_zero_struct`](../../docs/core_catalog/bindings/systems_miniz.lm3#L2789)
- [`archive\unzClose`](../../docs/core_catalog/bindings/xlsxio_minizip.lm3#L628)
- [`archive\unzOpen`](../../docs/core_catalog/bindings/xlsxio_minizip.lm3#L870)
- [`archive\unzOpen2`](../../docs/core_catalog/bindings/xlsxio_minizip.lm3#L882)
- [`archive\unzOpen2_64`](../../docs/core_catalog/bindings/xlsxio_minizip.lm3#L895)
- [`archive\unzOpen64`](../../docs/core_catalog/bindings/xlsxio_minizip.lm3#L908)
- [`archive\unzRepair`](../../docs/core_catalog/bindings/xlsxio_minizip.lm3#L990)
- [`archive\zip_close`](../../docs/core_catalog/bindings/archives_kuba_zip.lm3#L396) — Закрыть ZIP-архив, завершить запись и освободить ресурсы.
- [`archive\zip_create`](../../docs/core_catalog/bindings/archives_kuba_zip.lm3#L408) — Создать один ZIP-архив из файлов.
- [`archive\zip_cstream_close`](../../docs/core_catalog/bindings/archives_kuba_zip.lm3#L422) — Закрыть ZIP-архив, завершить запись и освободить ресурсы.
- [`archive\zip_cstream_open`](../../docs/core_catalog/bindings/archives_kuba_zip.lm3#L434) — Открыть ZIP-архив из существующего потока `FILE` с заданными режимом и уровнем сжатия.
- [`archive\zip_open`](../../docs/core_catalog/bindings/archives_kuba_zip.lm3#L811) — Открыть ZIP-архив с заданными режимом и уровнем сжатия.
- [`archive\zip_open_with_password`](../../docs/core_catalog/bindings/archives_kuba_zip.lm3#L825) — Открыть ZIP-архив с паролем для шифрования или расшифрования Traditional PKWARE Encryption.
- [`archive\zip_stream_close`](../../docs/core_catalog/bindings/archives_kuba_zip.lm3#L871) — Закрыть ZIP-поток и освободить ресурсы.
- [`archive\zip_stream_copy`](../../docs/core_catalog/bindings/archives_kuba_zip.lm3#L883) — Скопировать выходной буфер потока ZIP-архива.
- [`archive\zip_stream_open`](../../docs/core_catalog/bindings/archives_kuba_zip.lm3#L913) — Открыть ZIP-поток в памяти.
- [`archive\zip_stream_open_with_password`](../../docs/core_catalog/bindings/archives_kuba_zip.lm3#L928) — Открыть ZIP-поток в памяти с паролем.

### Файлы и потоки байтов

| Аргументы | Назначение и использование |
| --- | --- |
| `file` | Открытый архив, его поток или путь к файлу. Операции над текущей записью используют тот же архив, в котором она была открыта. |
| `buf`, `size`, `len`, `data` | Буфер содержимого и его размер в байтах. Для read предоставляют место для данных, для write — записываемые данные. |
| `file`, `p`, `stream` | Состояние файла, потока или поиска совпадений. Передают объект, подготовленный соответствующим open/init, и сохраняют его между последовательными операциями. |
| `name`, `path`, `mode`, `pos`, `origin`, `offset`, `processedSize`, `flush` | Имя и режим открытия выбирают файл; позиция вместе с origin задаёт перемещение. processedSize сообщает число переданных байтов, flush управляет завершением буферизованной записи. |

- [`archive\FileInStream_CreateVTable`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L3540)
- [`archive\FileOutStream_CreateVTable`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L3552)
- [`archive\FileSeqInStream_CreateVTable`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L3564)
- [`archive\File_Close`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L3576)
- [`archive\File_Construct`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L3588)
- [`archive\File_GetLength`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L3600)
- [`archive\File_Read`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L3613)
- [`archive\File_Seek`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L3627)
- [`archive\File_Write`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L3641)
- [`archive\InFile_Open`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L3739)
- [`archive\InFile_OpenW`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L3752)
- [`archive\LookInStream_LookRead`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L3789)
- [`archive\LookInStream_Read`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L3803)
- [`archive\LookInStream_Read2`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L3817)
- [`archive\LookInStream_SeekTo`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L3832)
- [`archive\OutFile_Open`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L5088)
- [`archive\OutFile_OpenW`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L5101)
- [`archive\SeqInStream_ReadByte`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L5403)
- [`archive\SeqInStream_ReadMax`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L5416)
- [`archive\gzclearerr`](../../docs/core_catalog/bindings/base_zlib.lm3#L1367) — Сбросить признаки ошибки и конца файла.
- [`archive\gzclose`](../../docs/core_catalog/bindings/base_zlib.lm3#L1379) — Сбросить ожидающие записи данные, при необходимости закрыть файл и освободить состояние сжатия или распаковки.
- [`archive\gzclose_r`](../../docs/core_catalog/bindings/base_zlib.lm3#L1391)
- [`archive\gzclose_w`](../../docs/core_catalog/bindings/base_zlib.lm3#L1403) — Закрыть поток как `gzclose()`; `gzclose_r()` предназначен для чтения, `gzclose_w()` — для записи и дополнения.
- [`archive\gzeof`](../../docs/core_catalog/bindings/base_zlib.lm3#L1440)
- [`archive\gzflush`](../../docs/core_catalog/bindings/base_zlib.lm3#L1465)
- [`archive\gzgetc`](../../docs/core_catalog/bindings/base_zlib.lm3#L1508) — Прочитать и распаковать один байт; вернуть `-1` при конце файла или ошибке.
- [`archive\gzgetc_`](../../docs/core_catalog/bindings/base_zlib.lm3#L1520)
- [`archive\gzopen`](../../docs/core_catalog/bindings/base_zlib.lm3#L1570)
- [`archive\gzopen64`](../../docs/core_catalog/bindings/base_zlib.lm3#L1583)
- [`archive\gzopen_w`](../../docs/core_catalog/bindings/base_zlib.lm3#L1596)
- [`archive\gzprintf`](../../docs/core_catalog/bindings/base_zlib.lm3#L1609)
- [`archive\gzputc`](../../docs/core_catalog/bindings/base_zlib.lm3#L1623) — Сжать и записать `c` как `unsigned char`; вернуть записанное значение или `-1` при ошибке.
- [`archive\gzputs`](../../docs/core_catalog/bindings/base_zlib.lm3#L1636) — Сжать и записать строку `s` без завершающего нулевого символа.
- [`archive\gzread`](../../docs/core_catalog/bindings/base_zlib.lm3#L1649) — Прочитать и распаковать до `len` байтов в `buf`.
- [`archive\gzseek`](../../docs/core_catalog/bindings/base_zlib.lm3#L1675)
- [`archive\gzseek64`](../../docs/core_catalog/bindings/base_zlib.lm3#L1689)
- [`archive\gztell`](../../docs/core_catalog/bindings/base_zlib.lm3#L1717)
- [`archive\gztell64`](../../docs/core_catalog/bindings/base_zlib.lm3#L1729)
- [`archive\gzwrite`](../../docs/core_catalog/bindings/base_zlib.lm3#L1768) — Сжать и записать `len` байтов из `buf`; вернуть число исходных байтов или `0` при ошибке либо `len = 0`.
- [`archive\zipWriteInFileInZip`](../../docs/core_catalog/bindings/xlsxio_minizip.lm3#L1435)

### Буферы и поиск повторов

| Аргументы | Назначение и использование |
| --- | --- |
| `file` | Открытый архив, его поток или путь к файлу. Операции над текущей записью используют тот же архив, в котором она была открыта. |
| `size`, `buf` | Буфер содержимого и его размер в байтах. Для read предоставляют место для данных, для write — записываемые данные. |
| `p`, `lz4fRead`, `file`, `fp`, `lz4fWrite` | Состояние файла, потока или поиска совпадений. Передают объект, подготовленный соответствующим open/init, и сохраняют его между последовательными операциями. |
| `distances`, `num`, `lim`, `lookahead`, `offset`, `origin` | Для match-finder distances принимает найденные длины и расстояния, num задаёт число пропускаемых позиций. В seek-операциях offset и origin задают новую позицию потока. |
| `pImage`, `w`, `h`, `num_chans`, `pLen_out`, `flip` | Для PNG-помощника задают пиксели, ширину, высоту, число каналов и направление строк; pLen_out принимает длину полученного изображения. |

- [`archive\Bt3Zip_MatchFinder_GetMatches`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L3035)
- [`archive\Bt3Zip_MatchFinder_Skip`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L3048)
- [`archive\Buf_Create`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L3061)
- [`archive\Buf_Free`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L3075)
- [`archive\Buf_Init`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L3088)
- [`archive\DynBuf_Construct`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L3440)
- [`archive\DynBuf_Free`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L3452)
- [`archive\DynBuf_SeekToBeg`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L3465)
- [`archive\DynBuf_Write`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L3477)
- [`archive\Hc3Zip_MatchFinder_GetMatches`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L3700)
- [`archive\Hc3Zip_MatchFinder_Skip`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L3713)
- [`archive\LZ4F_read`](../../docs/core_catalog/bindings/systems_lz4.lm3#L1415) — Прочитать открытый файл LZ4 в буфер `buf` размера `size`.
- [`archive\LZ4F_readClose`](../../docs/core_catalog/bindings/systems_lz4.lm3#L1429) — Закрыть `lz4file`, ранее открытый для чтения.
- [`archive\LZ4F_readOpen`](../../docs/core_catalog/bindings/systems_lz4.lm3#L1441) — Открыть файл LZ4 для чтения.
- [`archive\LZ4F_readOpen_advanced`](../../docs/core_catalog/bindings/systems_lz4.lm3#L1454) — Открыть файл LZ4 для чтения, выполняя все выделения памяти через `customMem`.
- [`archive\LZ4F_seek`](../../docs/core_catalog/bindings/systems_lz4.lm3#L1496) — Переместить позицию чтения распакованных данных относительно начала (`SEEK_SET`) или текущей позиции (`SEEK_CUR`).
- [`archive\LZ4F_tell`](../../docs/core_catalog/bindings/systems_lz4.lm3#L1510)
- [`archive\LZ4F_write`](../../docs/core_catalog/bindings/systems_lz4.lm3#L1539) — Записать `size` байтов из `buf` в файл, открытый через `LZ4F_writeOpen`.
- [`archive\LZ4F_writeClose`](../../docs/core_catalog/bindings/systems_lz4.lm3#L1553) — Закрыть `lz4file`, ранее открытый через `LZ4F_writeOpen`.
- [`archive\LZ4F_writeOpen`](../../docs/core_catalog/bindings/systems_lz4.lm3#L1565) — Открыть файл LZ4 для записи.
- [`archive\LZ4F_writeOpen_advanced`](../../docs/core_catalog/bindings/systems_lz4.lm3#L1579) — Открыть файл LZ4 для записи, выполняя все выделения памяти через `customMem`.
- [`archive\LookToRead2_CreateVTable`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L3845)
- [`archive\Ppmd7z_EncodeSymbols`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L5252)
- [`archive\Ppmd7z_Flush_RangeEnc`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L5266)
- [`archive\Ppmd7z_Init_RangeEnc`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L5278)
- [`archive\SecToLook_CreateVTable`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L5302)
- [`archive\SecToRead_CreateVTable`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L5314)
- [`archive\SzAlloc`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L5494)
- [`archive\SzAllocTemp`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L5507)
- [`archive\SzFree`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L5654)
- [`archive\SzFreeTemp`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L5667)
- [`archive\SzGetNextFolderItem`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L5680)
- [`archive\fill_fopen64_filefunc`](../../docs/core_catalog/bindings/xlsxio_minizip.lm3#L591)
- [`archive\fill_fopen_filefunc`](../../docs/core_catalog/bindings/xlsxio_minizip.lm3#L603)
- [`archive\fill_zlib_filefunc64_32_def_from_filefunc32`](../../docs/core_catalog/bindings/xlsxio_minizip.lm3#L615)
- [`archive\tdefl_create_comp_flags_from_zip_params`](../../docs/core_catalog/bindings/systems_miniz.lm3#L2903)
- [`archive\tdefl_write_image_to_png_file_in_memory`](../../docs/core_catalog/bindings/systems_miniz.lm3#L2956)
- [`archive\tdefl_write_image_to_png_file_in_memory_ex`](../../docs/core_catalog/bindings/systems_miniz.lm3#L2972)
- [`archive\zipAlreadyThere`](../../docs/core_catalog/bindings/xlsxio_minizip.lm3#L1082)
- [`archive\zipClose`](../../docs/core_catalog/bindings/xlsxio_minizip.lm3#L1095)
- [`archive\zipCloseFileInZip`](../../docs/core_catalog/bindings/xlsxio_minizip.lm3#L1108)
- [`archive\zipCloseFileInZipRaw`](../../docs/core_catalog/bindings/xlsxio_minizip.lm3#L1120)
- [`archive\zipCloseFileInZipRaw64`](../../docs/core_catalog/bindings/xlsxio_minizip.lm3#L1134)
- [`archive\zipOpen`](../../docs/core_catalog/bindings/xlsxio_minizip.lm3#L1148)
- [`archive\zipOpen2`](../../docs/core_catalog/bindings/xlsxio_minizip.lm3#L1161)
- [`archive\zipOpen2_64`](../../docs/core_catalog/bindings/xlsxio_minizip.lm3#L1176)
- [`archive\zipOpen3`](../../docs/core_catalog/bindings/xlsxio_minizip.lm3#L1191)
- [`archive\zipOpen64`](../../docs/core_catalog/bindings/xlsxio_minizip.lm3#L1206)
- [`archive\zipRemoveExtraInfoBlock`](../../docs/core_catalog/bindings/xlsxio_minizip.lm3#L1421)

[Все группы операторов](../operators.ru.md) · [Архивы и сжатие](archive.ru.md)
