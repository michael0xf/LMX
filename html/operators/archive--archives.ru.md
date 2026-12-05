# Архивные записи и файлы

Архивные записи и файлы — библиотеки LZ4, LZMA SDK, microtar, miniz, MiniZip, zip и zlib.

[Все группы операторов](../operators.ru.md) · [Архивы и сжатие](archive.ru.md)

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

- `archive\mtar_find`
- `archive\mtar_next`
- `archive\mtar_read_data`
- `archive\mtar_read_header`
- `archive\mtar_write_data`
- `archive\mtar_write_dir_header`
- `archive\mtar_write_file_header`
- `archive\mtar_write_header`
- `archive\mz_zip_reader_extract_file_iter_new`
- `archive\mz_zip_reader_extract_file_to_callback`
- `archive\mz_zip_reader_extract_file_to_cfile`
- `archive\mz_zip_reader_extract_file_to_file`
- `archive\mz_zip_reader_extract_file_to_heap`
- `archive\mz_zip_reader_extract_file_to_mem`
- `archive\mz_zip_reader_extract_file_to_mem_no_alloc`
- `archive\mz_zip_reader_extract_iter_free`
- `archive\mz_zip_reader_extract_iter_new`
- `archive\mz_zip_reader_extract_iter_read`
- `archive\mz_zip_reader_extract_to_callback`
- `archive\mz_zip_reader_extract_to_cfile`
- `archive\mz_zip_reader_extract_to_file`
- `archive\mz_zip_reader_extract_to_heap`
- `archive\mz_zip_reader_extract_to_mem`
- `archive\mz_zip_reader_extract_to_mem_no_alloc`
- `archive\mz_zip_writer_add_cfile`
- `archive\mz_zip_writer_add_file`
- `archive\mz_zip_writer_add_from_zip_reader`
- `archive\mz_zip_writer_add_mem`
- `archive\mz_zip_writer_add_mem_ex`
- `archive\mz_zip_writer_add_mem_ex_v2`
- `archive\mz_zip_writer_add_read_buf_callback`
- `archive\unzCloseCurrentFile`
- `archive\unzOpenCurrentFile`
- `archive\unzOpenCurrentFile2`
- `archive\unzOpenCurrentFile3`
- `archive\unzOpenCurrentFilePassword`
- `archive\unzReadCurrentFile`
- `archive\zipOpenNewFileInZip`
- `archive\zipOpenNewFileInZip2`
- `archive\zipOpenNewFileInZip2_64`
- `archive\zipOpenNewFileInZip3`
- `archive\zipOpenNewFileInZip3_64`
- `archive\zipOpenNewFileInZip4`
- `archive\zipOpenNewFileInZip4_64`
- `archive\zipOpenNewFileInZip64`
- `archive\zip_entry_close` — Закрыть элемент ZIP, сбросить буфер и освободить ресурсы.
- `archive\zip_entry_extract` — Извлечь текущий элемент ZIP через callback `on_extract`.
- `archive\zip_entry_fread` — Извлечь текущий элемент ZIP в файл.
- `archive\zip_entry_fwrite` — Сжать файл в текущий элемент ZIP.
- `archive\zip_entry_noallocread` — Извлечь текущий элемент ZIP в готовый буфер без выделения памяти.
- `archive\zip_entry_noallocreadwithoffset` — Извлечь часть текущего элемента ZIP в готовый буфер без выделения памяти.
- `archive\zip_entry_open` — Открыть элемент ZIP-архива по имени.
- `archive\zip_entry_openbyindex` — Открыть элемент ZIP-архива по индексу.
- `archive\zip_entry_opencasesensitive` — Открыть элемент ZIP-архива по имени.
- `archive\zip_entry_read` — Извлечь текущий элемент ZIP в выходной буфер.
- `archive\zip_entry_write` — Сжать входной буфер в текущий элемент ZIP.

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

- `archive\SzArEx_GetFileNameUtf16`
- `archive\SzArEx_GetFolderFullPackSize`
- `archive\SzArEx_GetFolderStreamPos`
- `archive\mz_zip_get_archive_file_start_offset`
- `archive\mz_zip_reader_file_stat`
- `archive\mz_zip_reader_get_filename`
- `archive\mz_zip_reader_get_num_files`
- `archive\mz_zip_reader_is_file_a_directory`
- `archive\mz_zip_reader_is_file_encrypted`
- `archive\mz_zip_reader_is_file_supported`
- `archive\mz_zip_validate_archive`
- `archive\mz_zip_validate_file`
- `archive\mz_zip_validate_file_archive`
- `archive\mz_zip_validate_mem_archive`
- `archive\unzGetCurrentFileInfo`
- `archive\unzGetCurrentFileInfo64`
- `archive\unzGetFilePos`
- `archive\unzGetFilePos64`
- `archive\unzGetGlobalInfo`
- `archive\unzGetGlobalInfo64`
- `archive\unzGetOffset`
- `archive\unzGetOffset64`
- `archive\unzGoToFilePos`
- `archive\unzGoToFilePos64`
- `archive\unzGoToFirstFile`
- `archive\unzGoToNextFile`
- `archive\unzLocateFile`
- `archive\unzSetOffset`
- `archive\unzSetOffset64`
- `archive\unzStringFileNameCompare`
- `archive\zip_entry_comp_size`
- `archive\zip_entry_dir_offset`
- `archive\zip_entry_header_offset`
- `archive\zip_entry_index`
- `archive\zip_entry_isdir` — Проверить, является ли текущий элемент ZIP каталогом.
- `archive\zip_entry_issymlink` — Проверить, является ли текущий элемент ZIP символической ссылкой.
- `archive\zip_entry_name`
- `archive\zip_entry_size`
- `archive\zip_entry_uncomp_size`
- `archive\zip_offset`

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

- `archive\gzerror`
- `archive\mtar_strerror`
- `archive\mz_zip_clear_last_error`
- `archive\mz_zip_get_archive_size`
- `archive\mz_zip_get_central_dir_size`
- `archive\mz_zip_get_cfile`
- `archive\mz_zip_get_error_string`
- `archive\mz_zip_get_last_error`
- `archive\mz_zip_get_mode`
- `archive\mz_zip_get_type`
- `archive\mz_zip_is_zip64`
- `archive\mz_zip_peek_last_error`
- `archive\mz_zip_set_last_error`
- `archive\unzGetCurrentFileZStreamPos64`
- `archive\unzGetGlobalComment`
- `archive\unzGetLocalExtrafield`
- `archive\unzeof`
- `archive\unztell`
- `archive\unztell64`
- `archive\zip_cstream_openwitherror` — Открыть ZIP-архив из существующего потока `FILE` с заданными режимом и уровнем сжатия.
- `archive\zip_entries_total`
- `archive\zip_is64` — Проверить наличие заголовков конца центрального каталога ZIP64.
- `archive\zip_open_with_password_and_error` — Открыть ZIP-архив с паролем и отдельным кодом ошибки.
- `archive\zip_openwitherror` — Открыть ZIP-архив с заданными режимом и уровнем сжатия.
- `archive\zip_stream_openwitherror` — Открыть ZIP-поток в памяти.
- `archive\zip_strerror` — Получить текст ошибки по её номеру.

### Извлечение и изменение записей

- `archive\SzArEx_Extract` — Извлечь файл из архива.
- `archive\mz_zip_add_mem_to_archive_file_in_place`
- `archive\mz_zip_add_mem_to_archive_file_in_place_v2`
- `archive\mz_zip_extract_archive_file_to_heap`
- `archive\mz_zip_extract_archive_file_to_heap_v2`
- `archive\zip_entries_delete` — Удалить элементы ZIP-архива.
- `archive\zip_entries_deletebyindex` — Удалить элементы ZIP-архива.
- `archive\zip_extract` — Распаковать ZIP-файл в каталог.
- `archive\zip_stream_extract` — Распаковать ZIP-поток в каталог.

### Открытие и завершение архива

- `archive\SzArEx_Free`
- `archive\SzArEx_Init`
- `archive\SzArEx_Open` — Открыть архив; возможны ошибки `SZ_ERROR_NO_ARCHIVE`, `SZ_ERROR_ARCHIVE`, `SZ_ERROR_UNSUPPORTED`, `SZ_ERROR_MEM`, `SZ_ERROR_CRC`, `SZ_ERROR_INPUT_EOF`, `SZ_ERROR_FAIL`.
- `archive\mtar_close`
- `archive\mtar_finalize`
- `archive\mtar_open`
- `archive\mtar_rewind`
- `archive\mtar_seek`
- `archive\mz_zip_end`
- `archive\mz_zip_read_archive_data`
- `archive\mz_zip_reader_end`
- `archive\mz_zip_reader_init`
- `archive\mz_zip_reader_init_cfile`
- `archive\mz_zip_reader_init_file`
- `archive\mz_zip_reader_init_file_v2`
- `archive\mz_zip_reader_init_mem`
- `archive\mz_zip_reader_locate_file`
- `archive\mz_zip_reader_locate_file_v2`
- `archive\mz_zip_writer_end`
- `archive\mz_zip_writer_finalize_archive`
- `archive\mz_zip_writer_finalize_heap_archive`
- `archive\mz_zip_writer_init`
- `archive\mz_zip_writer_init_cfile`
- `archive\mz_zip_writer_init_file`
- `archive\mz_zip_writer_init_file_v2`
- `archive\mz_zip_writer_init_from_reader`
- `archive\mz_zip_writer_init_from_reader_v2`
- `archive\mz_zip_writer_init_heap`
- `archive\mz_zip_writer_init_heap_v2`
- `archive\mz_zip_writer_init_v2`
- `archive\mz_zip_zero_struct`
- `archive\unzClose`
- `archive\unzOpen`
- `archive\unzOpen2`
- `archive\unzOpen2_64`
- `archive\unzOpen64`
- `archive\unzRepair`
- `archive\zip_close` — Закрыть ZIP-архив, завершить запись и освободить ресурсы.
- `archive\zip_create` — Создать один ZIP-архив из файлов.
- `archive\zip_cstream_close` — Закрыть ZIP-архив, завершить запись и освободить ресурсы.
- `archive\zip_cstream_open` — Открыть ZIP-архив из существующего потока `FILE` с заданными режимом и уровнем сжатия.
- `archive\zip_open` — Открыть ZIP-архив с заданными режимом и уровнем сжатия.
- `archive\zip_open_with_password` — Открыть ZIP-архив с паролем для шифрования или расшифрования Traditional PKWARE Encryption.
- `archive\zip_stream_close` — Закрыть ZIP-поток и освободить ресурсы.
- `archive\zip_stream_copy` — Скопировать выходной буфер потока ZIP-архива.
- `archive\zip_stream_open` — Открыть ZIP-поток в памяти.
- `archive\zip_stream_open_with_password` — Открыть ZIP-поток в памяти с паролем.

### Файлы и потоки байтов

- `archive\FileInStream_CreateVTable`
- `archive\FileOutStream_CreateVTable`
- `archive\FileSeqInStream_CreateVTable`
- `archive\File_Close`
- `archive\File_Construct`
- `archive\File_GetLength`
- `archive\File_Read`
- `archive\File_Seek`
- `archive\File_Write`
- `archive\InFile_Open`
- `archive\InFile_OpenW`
- `archive\LookInStream_LookRead`
- `archive\LookInStream_Read`
- `archive\LookInStream_Read2`
- `archive\LookInStream_SeekTo`
- `archive\OutFile_Open`
- `archive\OutFile_OpenW`
- `archive\SeqInStream_ReadByte`
- `archive\SeqInStream_ReadMax`
- `archive\gzclearerr` — Сбросить признаки ошибки и конца файла.
- `archive\gzclose` — Сбросить ожидающие записи данные, при необходимости закрыть файл и освободить состояние сжатия или распаковки.
- `archive\gzclose_r`
- `archive\gzclose_w` — Закрыть поток как `gzclose()`; `gzclose_r()` предназначен для чтения, `gzclose_w()` — для записи и дополнения.
- `archive\gzeof`
- `archive\gzflush`
- `archive\gzgetc` — Прочитать и распаковать один байт; вернуть `-1` при конце файла или ошибке.
- `archive\gzgetc_`
- `archive\gzopen`
- `archive\gzopen64`
- `archive\gzopen_w`
- `archive\gzprintf`
- `archive\gzputc` — Сжать и записать `c` как `unsigned char`; вернуть записанное значение или `-1` при ошибке.
- `archive\gzputs` — Сжать и записать строку `s` без завершающего нулевого символа.
- `archive\gzread` — Прочитать и распаковать до `len` байтов в `buf`.
- `archive\gzseek`
- `archive\gzseek64`
- `archive\gztell`
- `archive\gztell64`
- `archive\gzwrite` — Сжать и записать `len` байтов из `buf`; вернуть число исходных байтов или `0` при ошибке либо `len = 0`.
- `archive\zipWriteInFileInZip`

### Буферы и поиск повторов

- `archive\Bt3Zip_MatchFinder_GetMatches`
- `archive\Bt3Zip_MatchFinder_Skip`
- `archive\Buf_Create`
- `archive\Buf_Free`
- `archive\Buf_Init`
- `archive\DynBuf_Construct`
- `archive\DynBuf_Free`
- `archive\DynBuf_SeekToBeg`
- `archive\DynBuf_Write`
- `archive\Hc3Zip_MatchFinder_GetMatches`
- `archive\Hc3Zip_MatchFinder_Skip`
- `archive\LZ4F_read` — Прочитать открытый файл LZ4 в буфер `buf` размера `size`.
- `archive\LZ4F_readClose` — Закрыть `lz4file`, ранее открытый для чтения.
- `archive\LZ4F_readOpen` — Открыть файл LZ4 для чтения.
- `archive\LZ4F_readOpen_advanced` — Открыть файл LZ4 для чтения, выполняя все выделения памяти через `customMem`.
- `archive\LZ4F_seek` — Переместить позицию чтения распакованных данных относительно начала (`SEEK_SET`) или текущей позиции (`SEEK_CUR`).
- `archive\LZ4F_tell`
- `archive\LZ4F_write` — Записать `size` байтов из `buf` в файл, открытый через `LZ4F_writeOpen`.
- `archive\LZ4F_writeClose` — Закрыть `lz4file`, ранее открытый через `LZ4F_writeOpen`.
- `archive\LZ4F_writeOpen` — Открыть файл LZ4 для записи.
- `archive\LZ4F_writeOpen_advanced` — Открыть файл LZ4 для записи, выполняя все выделения памяти через `customMem`.
- `archive\LookToRead2_CreateVTable`
- `archive\Ppmd7z_EncodeSymbols`
- `archive\Ppmd7z_Flush_RangeEnc`
- `archive\Ppmd7z_Init_RangeEnc`
- `archive\SecToLook_CreateVTable`
- `archive\SecToRead_CreateVTable`
- `archive\SzAlloc`
- `archive\SzAllocTemp`
- `archive\SzFree`
- `archive\SzFreeTemp`
- `archive\SzGetNextFolderItem`
- `archive\fill_fopen64_filefunc`
- `archive\fill_fopen_filefunc`
- `archive\fill_zlib_filefunc64_32_def_from_filefunc32`
- `archive\tdefl_create_comp_flags_from_zip_params`
- `archive\tdefl_write_image_to_png_file_in_memory`
- `archive\tdefl_write_image_to_png_file_in_memory_ex`
- `archive\zipAlreadyThere`
- `archive\zipClose`
- `archive\zipCloseFileInZip`
- `archive\zipCloseFileInZipRaw`
- `archive\zipCloseFileInZipRaw64`
- `archive\zipOpen`
- `archive\zipOpen2`
- `archive\zipOpen2_64`
- `archive\zipOpen3`
- `archive\zipOpen64`
- `archive\zipRemoveExtraInfoBlock`

[Все группы операторов](../operators.ru.md) · [Архивы и сжатие](archive.ru.md)
