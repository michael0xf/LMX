# Архивные записи и файлы

Архивные записи и файлы — библиотеки LZ4, LZMA SDK, microtar, miniz, MiniZip, zip и zlib.

[Все группы операторов](../operators.ru.md) · [Архивы и сжатие](archive.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `archive`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| zip | [Справка](../../docs/core_catalog/bindings/archives_kuba_zip.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/archives_kuba_zip.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/archive.lm2#L278) | Создание, чтение и дополнение ZIP-архивов через дескриптор архива и явно открытую текущую запись. |
| LZMA SDK | [Справка](../../docs/core_catalog/bindings/archives_lzma_sdk.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/archive.lm2#L3151) | Кодирование LZMA/LZMA2, архивные операции и контрольные суммы. |
| zlib | [Справка](../../docs/core_catalog/bindings/base_zlib.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/base_zlib.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/archive.lm2#L11900) | Сжатие DEFLATE/zlib, контрольные суммы и потоковое состояние. |
| LZ4 | [Справка](../../docs/core_catalog/bindings/systems_lz4.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/archive.lm2#L966) | Быстрое сжатие блоков без потерь. |
| microtar | [Справка](../../docs/core_catalog/bindings/systems_microtar.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/systems_microtar.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/archive.lm2#L8060) | Компактное чтение и запись TAR с явно заданными функциями read, write, seek и close. |
| miniz | [Справка](../../docs/core_catalog/bindings/systems_miniz.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/archive.lm2#L8259) | Deflate, zlib-совместимое сжатие, ZIP и самостоятельные операции контрольных сумм. |
| MiniZip | [Справка](../../docs/core_catalog/bindings/xlsxio_minizip.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/archive.lm2#L10619) | Чтение и запись ZIP-архивов и поиск записей по имени. |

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

- [`archive\mtar_find`](../../docs/core_catalog/bindings/archive.lm2#L8108)

  **Форма вызова [`mtar_find`](../../docs/core_catalog/bindings/archive.lm2#L8108):**

  ```lm2
  archive\microtar\mtar_find(input_tar input_name input_h)
  ```

  **Реализация C:** [microtar.c:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.c&lang=ru#line-244)

  Источник: [microtar.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.h&lang=ru#line-71) · [Адаптер LMX: archive.lm2:8099](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8099)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_microtar.ru.md#method-capi_11a12f4594220cea).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Tar](https://ru.wikipedia.org/wiki/Tar) · [Исходник C: microtar.h:71 (microtar: mtar_find)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.h&lang=ru#line-71) · [Адаптер LMX: archive.lm2:8099](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8099)

- [`archive\mtar_next`](../../docs/core_catalog/bindings/archive.lm2#L8206)

  **Форма вызова [`mtar_next`](../../docs/core_catalog/bindings/archive.lm2#L8206):**

  ```lm2
  archive\microtar\mtar_next(input_tar)
  ```

  **Реализация C:** [microtar.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.c&lang=ru#line-230)

  Источник: [microtar.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.h&lang=ru#line-70) · [Адаптер LMX: archive.lm2:8191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8191)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_microtar.ru.md#method-capi_d1ae9b003cb45e02).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Tar](https://ru.wikipedia.org/wiki/Tar) · [Исходник C: microtar.h:70 (microtar: mtar_next)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.h&lang=ru#line-70) · [Адаптер LMX: archive.lm2:8191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8191)

- [`archive\mtar_read_data`](../../docs/core_catalog/bindings/archive.lm2#L8150)

  **Форма вызова [`mtar_read_data`](../../docs/core_catalog/bindings/archive.lm2#L8150):**

  ```lm2
  archive\microtar\mtar_read_data(input_tar input_ptr input_size)
  ```

  **Реализация C:** [microtar.c:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.c&lang=ru#line-290)

  Источник: [microtar.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.h&lang=ru#line-73) · [Адаптер LMX: archive.lm2:8141](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8141)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_microtar.ru.md#method-capi_423c7d59fa1ed388).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Tar](https://ru.wikipedia.org/wiki/Tar) · [Исходник C: microtar.h:73 (microtar: mtar_read_data)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.h&lang=ru#line-73) · [Адаптер LMX: archive.lm2:8141](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8141)

- [`archive\mtar_read_header`](../../docs/core_catalog/bindings/archive.lm2#L8174)

  **Форма вызова [`mtar_read_header`](../../docs/core_catalog/bindings/archive.lm2#L8174):**

  ```lm2
  archive\microtar\mtar_read_header(input_tar input_h)
  ```

  **Реализация C:** [microtar.c:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.c&lang=ru#line-270)

  Источник: [microtar.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.h&lang=ru#line-72) · [Адаптер LMX: archive.lm2:8167](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8167)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_microtar.ru.md#method-capi_77ed8f2eca2347c3).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Tar](https://ru.wikipedia.org/wiki/Tar) · [Исходник C: microtar.h:72 (microtar: mtar_read_header)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.h&lang=ru#line-72) · [Адаптер LMX: archive.lm2:8167](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8167)

- [`archive\mtar_write_data`](../../docs/core_catalog/bindings/archive.lm2#L8136)

  **Форма вызова [`mtar_write_data`](../../docs/core_catalog/bindings/archive.lm2#L8136):**

  ```lm2
  archive\microtar\mtar_write_data(input_tar input_data input_size)
  ```

  **Реализация C:** [microtar.c:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.c&lang=ru#line-357)

  Источник: [microtar.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.h&lang=ru#line-78) · [Адаптер LMX: archive.lm2:8127](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8127)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_microtar.ru.md#method-capi_a77791e16179c5fb).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Tar](https://ru.wikipedia.org/wiki/Tar) · [Исходник C: microtar.h:78 (microtar: mtar_write_data)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.h&lang=ru#line-78) · [Адаптер LMX: archive.lm2:8127](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8127)

- [`archive\mtar_write_dir_header`](../../docs/core_catalog/bindings/archive.lm2#L8081)

  **Форма вызова [`mtar_write_dir_header`](../../docs/core_catalog/bindings/archive.lm2#L8081):**

  ```lm2
  archive\microtar\mtar_write_dir_header(input_tar input_name)
  ```

  **Реализация C:** [microtar.c:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.c&lang=ru#line-345)

  Источник: [microtar.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.h&lang=ru#line-77) · [Адаптер LMX: archive.lm2:8074](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8074)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_microtar.ru.md#method-capi_5d1c70396ff66794).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Tar](https://ru.wikipedia.org/wiki/Tar) · [Исходник C: microtar.h:77 (microtar: mtar_write_dir_header)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.h&lang=ru#line-77) · [Адаптер LMX: archive.lm2:8074](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8074)

- [`archive\mtar_write_file_header`](../../docs/core_catalog/bindings/archive.lm2#L8122)

  **Форма вызова [`mtar_write_file_header`](../../docs/core_catalog/bindings/archive.lm2#L8122):**

  ```lm2
  archive\microtar\mtar_write_file_header(input_tar input_name input_size)
  ```

  **Реализация C:** [microtar.c:332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.c&lang=ru#line-332)

  Источник: [microtar.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.h&lang=ru#line-76) · [Адаптер LMX: archive.lm2:8113](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8113)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_microtar.ru.md#method-capi_b20585f4eb9815a5).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Tar](https://ru.wikipedia.org/wiki/Tar) · [Исходник C: microtar.h:76 (microtar: mtar_write_file_header)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.h&lang=ru#line-76) · [Адаптер LMX: archive.lm2:8113](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8113)

- [`archive\mtar_write_header`](../../docs/core_catalog/bindings/archive.lm2#L8162)

  **Форма вызова [`mtar_write_header`](../../docs/core_catalog/bindings/archive.lm2#L8162):**

  ```lm2
  archive\microtar\mtar_write_header(input_tar input_h)
  ```

  **Реализация C:** [microtar.c:323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.c&lang=ru#line-323)

  Источник: [microtar.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.h&lang=ru#line-75) · [Адаптер LMX: archive.lm2:8155](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8155)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_microtar.ru.md#method-capi_6d312216e6c118e2).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Tar](https://ru.wikipedia.org/wiki/Tar) · [Исходник C: microtar.h:75 (microtar: mtar_write_header)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.h&lang=ru#line-75) · [Адаптер LMX: archive.lm2:8155](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8155)

- [`archive\mz_zip_reader_extract_file_iter_new`](../../docs/core_catalog/bindings/archive.lm2#L9055)

  **Форма вызова [`mz_zip_reader_extract_file_iter_new`](../../docs/core_catalog/bindings/archive.lm2#L9055):**

  ```lm2
  archive\miniz\mz_zip_reader_extract_file_iter_new(input_pZip input_pFilename input_flags)
  ```

  **Реализация C:** [miniz_zip.c:2099](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-2099)

  Источник: [miniz_zip.h:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-313) · [Адаптер LMX: archive.lm2:9045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9045)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_0a7e6b12cbd734fc).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_zip.h:313 (miniz: mz_zip_reader_extract_file_iter_new)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-313) · [Адаптер LMX: archive.lm2:9045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9045)

- [`archive\mz_zip_reader_extract_file_to_callback`](../../docs/core_catalog/bindings/archive.lm2#L9027)

  **Форма вызова [`mz_zip_reader_extract_file_to_callback`](../../docs/core_catalog/bindings/archive.lm2#L9027):**

  ```lm2
  archive\miniz\mz_zip_reader_extract_file_to_callback(input_pZip input_pFilename input_pCallback input_pOpaque input_flags)
  ```

  **Реализация C:** [miniz_zip.c:1962](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-1962)

  Источник: [miniz_zip.h:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-309) · [Адаптер LMX: archive.lm2:9012](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9012)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_3c403419bfe8ba2d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_zip.h:309 (miniz: mz_zip_reader_extract_file_to_callback)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-309) · [Адаптер LMX: archive.lm2:9012](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9012)

- [`archive\mz_zip_reader_extract_file_to_cfile`](../../docs/core_catalog/bindings/archive.lm2#L9137)

  **Форма вызова [`mz_zip_reader_extract_file_to_cfile`](../../docs/core_catalog/bindings/archive.lm2#L9137):**

  ```lm2
  archive\miniz\mz_zip_reader_extract_file_to_cfile(input_pZip input_pArchive_filename input_pFile input_flags)
  ```

  **Реализация C:** [miniz_zip.c:2333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-2333)

  Источник: [miniz_zip.h:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-325) · [Адаптер LMX: archive.lm2:9125](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9125)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_274a0399d14e2618).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_zip.h:325 (miniz: mz_zip_reader_extract_file_to_cfile)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-325) · [Адаптер LMX: archive.lm2:9125](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9125)

- [`archive\mz_zip_reader_extract_file_to_file`](../../docs/core_catalog/bindings/archive.lm2#L8844)

  **Форма вызова [`mz_zip_reader_extract_file_to_file`](../../docs/core_catalog/bindings/archive.lm2#L8844):**

  ```lm2
  archive\miniz\mz_zip_reader_extract_file_to_file(input_pZip input_pArchive_filename input_pDst_filename input_flags)
  ```

  **Реализация C:** [miniz_zip.c:2311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-2311)

  Источник: [miniz_zip.h:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-321) · [Адаптер LMX: archive.lm2:8833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8833)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_d0ba2680377fa30b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_zip.h:321 (miniz: mz_zip_reader_extract_file_to_file)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-321) · [Адаптер LMX: archive.lm2:8833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8833)

- [`archive\mz_zip_reader_extract_file_to_heap`](../../docs/core_catalog/bindings/archive.lm2#L9233)

  **Форма вызова [`mz_zip_reader_extract_file_to_heap`](../../docs/core_catalog/bindings/archive.lm2#L9233):**

  ```lm2
  archive\miniz\mz_zip_reader_extract_file_to_heap(input_pZip input_pFilename input_pSize input_flags)
  ```

  **Реализация C:** [miniz_zip.c:1750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-1750)

  Источник: [miniz_zip.h:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-305) · [Адаптер LMX: archive.lm2:9221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9221)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_256f055ca4bbe4ac).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_zip.h:305 (miniz: mz_zip_reader_extract_file_to_heap)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-305) · [Адаптер LMX: archive.lm2:9221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9221)

- [`archive\mz_zip_reader_extract_file_to_mem`](../../docs/core_catalog/bindings/archive.lm2#L9192)

  **Форма вызова [`mz_zip_reader_extract_file_to_mem`](../../docs/core_catalog/bindings/archive.lm2#L9192):**

  ```lm2
  archive\miniz\mz_zip_reader_extract_file_to_mem(input_pZip input_pFilename input_pBuf input_buf_size input_flags)
  ```

  **Реализация C:** [miniz_zip.c:1709](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-1709)

  Источник: [miniz_zip.h:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-299) · [Адаптер LMX: archive.lm2:9178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9178)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_d66a0a92147ec435).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_zip.h:299 (miniz: mz_zip_reader_extract_file_to_mem)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-299) · [Адаптер LMX: archive.lm2:9178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9178)

- [`archive\mz_zip_reader_extract_file_to_mem_no_alloc`](../../docs/core_catalog/bindings/archive.lm2#L9216)

  **Форма вызова [`mz_zip_reader_extract_file_to_mem_no_alloc`](../../docs/core_catalog/bindings/archive.lm2#L9216):**

  ```lm2
  archive\miniz\mz_zip_reader_extract_file_to_mem_no_alloc(input_pZip input_pFilename input_pBuf input_buf_size input_flags input_pUser_read_buf input_user_read_buf_size)
  ```

  **Реализация C:** [miniz_zip.c:1696](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-1696)

  Источник: [miniz_zip.h:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-295) · [Адаптер LMX: archive.lm2:9197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9197)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_8bfd2ca7927e2929).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_zip.h:295 (miniz: mz_zip_reader_extract_file_to_mem_no_alloc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-295) · [Адаптер LMX: archive.lm2:9197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9197)

- [`archive\mz_zip_reader_extract_iter_free`](../../docs/core_catalog/bindings/archive.lm2#L10114)

  **Форма вызова [`mz_zip_reader_extract_iter_free`](../../docs/core_catalog/bindings/archive.lm2#L10114):**

  ```lm2
  archive\miniz\mz_zip_reader_extract_iter_free(input_pState)
  ```

  **Реализация C:** [miniz_zip.c:2228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-2228)

  Источник: [miniz_zip.h:315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-315) · [Адаптер LMX: archive.lm2:10108](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10108)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_1e1886203588749f).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_zip.h:315 (miniz: mz_zip_reader_extract_iter_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-315) · [Адаптер LMX: archive.lm2:10108](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10108)

- [`archive\mz_zip_reader_extract_iter_new`](../../docs/core_catalog/bindings/archive.lm2#L9419)

  Итерационное извлечение файла

  **Форма вызова [`mz_zip_reader_extract_iter_new`](../../docs/core_catalog/bindings/archive.lm2#L9419):**

  ```lm2
  archive\miniz\mz_zip_reader_extract_iter_new(input_pZip input_file_index input_flags)
  ```

  **Реализация C:** [miniz_zip.c:1971](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-1971)

  Источник: [miniz_zip.h:311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-311) · [Адаптер LMX: archive.lm2:9409](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9409) · [miniz_zip.h:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-312) · [Адаптер LMX: archive.lm2:9409](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9409)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_787cc5e02ce1c355).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_zip.h:312 (miniz: mz_zip_reader_extract_iter_new)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-312) · [Адаптер LMX: archive.lm2:9409](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9409)

- [`archive\mz_zip_reader_extract_iter_read`](../../docs/core_catalog/bindings/archive.lm2#L9654)

  **Форма вызова [`mz_zip_reader_extract_iter_read`](../../docs/core_catalog/bindings/archive.lm2#L9654):**

  ```lm2
  archive\miniz\mz_zip_reader_extract_iter_read(input_pState input_pvBuf input_buf_size)
  ```

  **Реализация C:** [miniz_zip.c:2111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-2111)

  Источник: [miniz_zip.h:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-314) · [Адаптер LMX: archive.lm2:9644](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9644)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_0ea483ef97211220).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_zip.h:314 (miniz: mz_zip_reader_extract_iter_read)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-314) · [Адаптер LMX: archive.lm2:9644](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9644)

- [`archive\mz_zip_reader_extract_to_callback`](../../docs/core_catalog/bindings/archive.lm2#L9389)

  Извлекает архивный файл, используя callback для вывода данных файла.

  **Форма вызова [`mz_zip_reader_extract_to_callback`](../../docs/core_catalog/bindings/archive.lm2#L9389):**

  ```lm2
  archive\miniz\mz_zip_reader_extract_to_callback(input_pZip input_file_index input_pCallback input_pOpaque input_flags)
  ```

  **Реализация C:** [miniz_zip.c:1762](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-1762)

  Источник: [miniz_zip.h:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-307) · [Адаптер LMX: archive.lm2:9373](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9373) · [miniz_zip.h:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-308) · [Адаптер LMX: archive.lm2:9373](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9373)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_a70757ed9760c2f4).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_zip.h:308 (miniz: mz_zip_reader_extract_to_callback)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-308) · [Адаптер LMX: archive.lm2:9373](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9373)

- [`archive\mz_zip_reader_extract_to_cfile`](../../docs/core_catalog/bindings/archive.lm2#L9437)

  Извлекает архивный файл, начиная с текущей позиции в целевом stream FILE.

  **Форма вызова [`mz_zip_reader_extract_to_cfile`](../../docs/core_catalog/bindings/archive.lm2#L9437):**

  ```lm2
  archive\miniz\mz_zip_reader_extract_to_cfile(input_pZip input_file_index input_File input_flags)
  ```

  **Реализация C:** [miniz_zip.c:2320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-2320)

  Источник: [miniz_zip.h:323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-323) · [Адаптер LMX: archive.lm2:9424](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9424) · [miniz_zip.h:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-324) · [Адаптер LMX: archive.lm2:9424](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9424)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_c50dc4a3c9cd1dc9).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_zip.h:324 (miniz: mz_zip_reader_extract_to_cfile)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-324) · [Адаптер LMX: archive.lm2:9424](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9424)

- [`archive\mz_zip_reader_extract_to_file`](../../docs/core_catalog/bindings/archive.lm2#L9368)

  Эта function извлекает только файлы, а не record каталога архива.

  **Форма вызова [`mz_zip_reader_extract_to_file`](../../docs/core_catalog/bindings/archive.lm2#L9368):**

  ```lm2
  archive\miniz\mz_zip_reader_extract_to_file(input_pZip input_file_index input_pDst_filename input_flags)
  ```

  **Реализация C:** [miniz_zip.c:2277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-2277)

  Источник: [miniz_zip.h:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-319) · [Адаптер LMX: archive.lm2:9355](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9355) · [miniz_zip.h:320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-320) · [Адаптер LMX: archive.lm2:9355](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9355)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_1ef9142980cb1ef6).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_zip.h:320 (miniz: mz_zip_reader_extract_to_file)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-320) · [Адаптер LMX: archive.lm2:9355](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9355)

- [`archive\mz_zip_reader_extract_to_heap`](../../docs/core_catalog/bindings/archive.lm2#L9534)

  Возвращает NULL и устанавливает последнюю ошибку в случае сбоя.

  **Форма вызова [`mz_zip_reader_extract_to_heap`](../../docs/core_catalog/bindings/archive.lm2#L9534):**

  ```lm2
  archive\miniz\mz_zip_reader_extract_to_heap(input_pZip input_file_index input_pSize input_flags)
  ```

  **Реализация C:** [miniz_zip.c:1714](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-1714)

  Источник: [miniz_zip.h:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-303) · [Адаптер LMX: archive.lm2:9521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9521) · [miniz_zip.h:304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-304) · [Адаптер LMX: archive.lm2:9521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9521)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_b6d82fc62d83f0ad).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_zip.h:304 (miniz: mz_zip_reader_extract_to_heap)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-304) · [Адаптер LMX: archive.lm2:9521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9521)

- [`archive\mz_zip_reader_extract_to_mem`](../../docs/core_catalog/bindings/archive.lm2#L9457)

  Извлекает архивный файл в buffer memory.

  **Форма вызова [`mz_zip_reader_extract_to_mem`](../../docs/core_catalog/bindings/archive.lm2#L9457):**

  ```lm2
  archive\miniz\mz_zip_reader_extract_to_mem(input_pZip input_file_index input_pBuf input_buf_size input_flags)
  ```

  **Реализация C:** [miniz_zip.c:1704](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-1704)

  Источник: [miniz_zip.h:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-297) · [Адаптер LMX: archive.lm2:9442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9442) · [miniz_zip.h:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-298) · [Адаптер LMX: archive.lm2:9442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9442)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_5f7cff571d993140).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_zip.h:298 (miniz: mz_zip_reader_extract_to_mem)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-298) · [Адаптер LMX: archive.lm2:9442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9442)

- [`archive\mz_zip_reader_extract_to_mem_no_alloc`](../../docs/core_catalog/bindings/archive.lm2#L9482)

  В stack должно быть как минимум достаточно места для хранения состояния инфлятора (~34 КБ или около того).

  **Форма вызова [`mz_zip_reader_extract_to_mem_no_alloc`](../../docs/core_catalog/bindings/archive.lm2#L9482):**

  ```lm2
  archive\miniz\mz_zip_reader_extract_to_mem_no_alloc(input_pZip input_file_index input_pBuf input_buf_size input_flags input_pUser_read_buf input_user_read_buf_size)
  ```

  **Реализация C:** [miniz_zip.c:1691](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-1691)

  Источник: [miniz_zip.h:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-293) · [Адаптер LMX: archive.lm2:9462](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9462) · [miniz_zip.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-294) · [Адаптер LMX: archive.lm2:9462](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9462)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_4557f8f117573eef).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_zip.h:294 (miniz: mz_zip_reader_extract_to_mem_no_alloc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-294) · [Адаптер LMX: archive.lm2:9462](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9462)

- [`archive\mz_zip_writer_add_cfile`](../../docs/core_catalog/bindings/archive.lm2#L9173)

  Аналогично mz_zip_writer_add_file(), за исключением того, что данные файла считываются из указанного stream FILE.

  **Форма вызова [`mz_zip_writer_add_cfile`](../../docs/core_catalog/bindings/archive.lm2#L9173):**

  ```lm2
  archive\miniz\mz_zip_writer_add_cfile(input_pZip input_pArchive_name input_pSrc_file input_max_size input_pFile_time input_pComment input_comment_size input_level_and_flags input_user_extra_data_local input_user_extra_data_local_len input_user_extra_data_central input_user_extra_data_central_len)
  ```

  **Реализация C:** [miniz_zip.c:3925](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-3925)

  Источник: [miniz_zip.h:408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-408) · [Адаптер LMX: archive.lm2:9142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9142) · [miniz_zip.h:409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-409) · [Адаптер LMX: archive.lm2:9142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9142)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_4b395dcb01a81447).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_zip.h:409 (miniz: mz_zip_writer_add_cfile)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-409) · [Адаптер LMX: archive.lm2:9142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9142)

- [`archive\mz_zip_writer_add_file`](../../docs/core_catalog/bindings/archive.lm2#L8828)

  level_and_flags — уровень сжатия (0-10, см. MZ_BEST_SPEED, MZ_BEST_COMPRESSION, etc.) логически OR с нулевым или более mz_zip_flags или просто установленным на MZ_DEFAULT_COMPRESSION.

  **Форма вызова [`mz_zip_writer_add_file`](../../docs/core_catalog/bindings/archive.lm2#L8828):**

  ```lm2
  archive\miniz\mz_zip_writer_add_file(input_pZip input_pArchive_name input_pSrc_filename input_pComment input_comment_size input_level_and_flags)
  ```

  **Реализация C:** [miniz_zip.c:3932](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-3932)

  Источник: [miniz_zip.h:405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-405) · [Адаптер LMX: archive.lm2:8809](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8809) · [miniz_zip.h:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-406) · [Адаптер LMX: archive.lm2:8809](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8809)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_9c7988bc4af24edd).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_zip.h:406 (miniz: mz_zip_writer_add_file)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-406) · [Адаптер LMX: archive.lm2:8809](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8809)

- [`archive\mz_zip_writer_add_from_zip_reader`](../../docs/core_catalog/bindings/archive.lm2#L9596)

  Эта function полностью клонирует сжатые данные исходного файла (без повторного сжатия), а также его полное имя файла, дополнительные данные (она может добавлять или изменять field дополнительных данных локального заголовка zip64) и необязательный descriptor, следующий за сжатыми данными.

  **Форма вызова [`mz_zip_writer_add_from_zip_reader`](../../docs/core_catalog/bindings/archive.lm2#L9596):**

  ```lm2
  archive\miniz\mz_zip_writer_add_from_zip_reader(input_pZip input_pSource_zip input_src_file_index)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  TODO: Эта функция теперь чертовски сложна из-за zip64, разделить ее?

  </details>

  **Реализация C:** [miniz_zip.c:4044](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-4044)

  Источник: [miniz_zip.c:4043](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-4043) · [miniz_zip.h:415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-415) · [Адаптер LMX: archive.lm2:9585](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9585)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_f8f87816cfd0bfa6).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_zip.h:416 (miniz: mz_zip_writer_add_from_zip_reader)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-416) · [Адаптер LMX: archive.lm2:9585](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9585)

- [`archive\mz_zip_writer_add_mem`](../../docs/core_catalog/bindings/archive.lm2#L8968)

  level_and_flags — уровень сжатия (0-10, см. MZ_BEST_SPEED, MZ_BEST_COMPRESSION, etc.) логически OR с нулевым или более mz_zip_flags или просто установленным на MZ_DEFAULT_COMPRESSION.

  **Форма вызова [`mz_zip_writer_add_mem`](../../docs/core_catalog/bindings/archive.lm2#L8968):**

  ```lm2
  archive\miniz\mz_zip_writer_add_mem(input_pZip input_pArchive_name input_pBuf input_buf_size input_level_and_flags)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  TODO: pArchive_name  — это ужасное имя!

  </details>

  **Реализация C:** [miniz_zip.c:3081](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-3081)

  Источник: [miniz_zip.c:3080](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-3080) · [miniz_zip.h:385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-385) · [Адаптер LMX: archive.lm2:8951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8951)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_ad54bcfb5a8e1925).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_zip.h:386 (miniz: mz_zip_writer_add_mem)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-386) · [Адаптер LMX: archive.lm2:8951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8951)

  <a id="scenario-miniz-memory-zip"></a>
  **Записать и прочитать именованную запись ZIP в памяти**

  Создадим ZIP без файлов на диске и положим в него запись config.txt с текстом «mode=offline». Затем откроем готовый архив как читатель и найдём запись по имени.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/archive.lm2"

  MinizMemoryZip:
      return: int
      run:
          []char:
              payload := "mode=offline"
              entryName := "config.txt\0"
              missingName := "missing.txt\0"
          archive\miniz\mz_zip_archive: writer reader
          Standard\memset(@writer 0 sizeof(writer))
          Standard\memset(@reader 0 sizeof(reader))
          zipData :@ 0
          zipSize :size_t 0
          if: archive\mz_zip_writer_init_heap(@writer 0 0) = 0
              return: 1
          ok :int archive\mz_zip_writer_add_mem(@writer @entryName[0] @payload[0] 12 9)
          if: ok != 0
              ok := archive\mz_zip_writer_finalize_heap_archive(@writer @zipData @zipSize)
          closed :int archive\mz_zip_writer_end(@writer)
          if: ok = 0 || closed = 0
              archive\mz_free(zipData)
              return: 1
          if: archive\mz_zip_reader_init_mem(@reader zipData zipSize 0) = 0
              archive\mz_free(zipData)
              return: 1
          index :int archive\mz_zip_reader_locate_file(@reader @entryName[0] 0 0)
          restored :[12]char
          ok := index >= 0
          if: ok != 0
              ok := archive\mz_zip_reader_extract_to_mem(@reader index @restored[0] 12 0)
          if: ok != 0
              ok := Standard\memcmp(@restored[0] @payload[0] 12) = 0
          if: archive\mz_zip_reader_locate_file(@reader @missingName[0] 0 0) >= 0
              ok := 0
          closed := archive\mz_zip_reader_end(@reader)
          archive\mz_free(zipData)
          if: ok = 0 || closed = 0
              return: 1
          Standard\puts("miniz-memory-zip: ok")
          return: 0
  ```

  Прочитанные 12 байтов совпадают с исходным текстом; поиск отсутствующего имени возвращает отказ. Писатель, читатель и буфер архива освобождаются отдельно.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fminiz-memory-zip.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fminiz-memory-zip.lm3&lang=ru&ref=main#line-1)

- [`archive\mz_zip_writer_add_mem_ex`](../../docs/core_catalog/bindings/archive.lm2#L8906)

  uncomp_size/uncomp_crc32 ar используется только в том случае, если указан flag MZ_ZIP_FLAG_COMPRESSED_DATA.

  **Форма вызова [`mz_zip_writer_add_mem_ex`](../../docs/core_catalog/bindings/archive.lm2#L8906):**

  ```lm2
  archive\miniz\mz_zip_writer_add_mem_ex(input_pZip input_pArchive_name input_pBuf input_buf_size input_pComment input_comment_size input_level_and_flags input_uncomp_size input_uncomp_crc32)
  ```

  **Реализация C:** [miniz_zip.c:3260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-3260)

  Источник: [miniz_zip.h:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-389) · [Адаптер LMX: archive.lm2:8881](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8881) · [miniz_zip.h:390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-390) · [Адаптер LMX: archive.lm2:8881](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8881)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_ef1b429c0f61b7f1).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_zip.h:390 (miniz: mz_zip_writer_add_mem_ex)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-390) · [Адаптер LMX: archive.lm2:8881](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8881)

- [`archive\mz_zip_writer_add_mem_ex_v2`](../../docs/core_catalog/bindings/archive.lm2#L8946)

  **Форма вызова [`mz_zip_writer_add_mem_ex_v2`](../../docs/core_catalog/bindings/archive.lm2#L8946):**

  ```lm2
  archive\miniz\mz_zip_writer_add_mem_ex_v2(input_pZip input_pArchive_name input_pBuf input_buf_size input_pComment input_comment_size input_level_and_flags input_uncomp_size input_uncomp_crc32 input_last_modified input_user_extra_data_local input_user_extra_data_local_len input_user_extra_data_central input_user_extra_data_central_len)
  ```

  **Реализация C:** [miniz_zip.c:3266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-3266)

  Источник: [miniz_zip.h:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-393) · [Адаптер LMX: archive.lm2:8911](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8911)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_c56c3269c554a3e3).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_zip.h:393 (miniz: mz_zip_writer_add_mem_ex_v2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-393) · [Адаптер LMX: archive.lm2:8911](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8911)

- [`archive\mz_zip_writer_add_read_buf_callback`](../../docs/core_catalog/bindings/archive.lm2#L9007)

  Данные файла передаются через callback чтения. Пользователь mz_zip_writer_add_(c)file для непосредственного добавления файла.

  **Форма вызова [`mz_zip_writer_add_read_buf_callback`](../../docs/core_catalog/bindings/archive.lm2#L9007):**

  ```lm2
  archive\miniz\mz_zip_writer_add_read_buf_callback(input_pZip input_pArchive_name input_read_callback input_callback_opaque input_max_size input_pFile_time input_pComment input_comment_size input_level_and_flags input_user_extra_data_local input_user_extra_data_local_len input_user_extra_data_central input_user_extra_data_central_len)
  ```

  **Реализация C:** [miniz_zip.c:3552](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-3552)

  Источник: [miniz_zip.h:398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-398) · [Адаптер LMX: archive.lm2:8973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8973) · [miniz_zip.h:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-399) · [Адаптер LMX: archive.lm2:8973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8973)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_dc9aa06dd54011f6).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_zip.h:399 (miniz: mz_zip_writer_add_read_buf_callback)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-399) · [Адаптер LMX: archive.lm2:8973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8973)

- [`archive\unzCloseCurrentFile`](../../docs/core_catalog/bindings/archive.lm2#L11550)

  То же, что и unzOpenCurrentFile, но открыть файл для чтения в необработанном виде (не распаковать). Если method raw==1 получит method сжатия, *level получит уровень сжатия.

  **Форма вызова [`unzCloseCurrentFile`](../../docs/core_catalog/bindings/archive.lm2#L11550):**

  ```lm2
  archive\minizip\unzCloseCurrentFile(input_file)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  То же, что и unzOpenCurrentFile, но открыть файл для чтения в необработанном виде (не распаковать). Если method raw==1 получит method сжатия, *level получит уровень сжатия.

  Примечание: вы можете установить parameter уровня как NULL (если вам не нужен известный уровень, но вы CANNOT установите parameter method как NULL

  Закройте файл в zip-архиве, открытый с помощью unzOpenCurrentFile. Верните UNZ_CRCERROR, если весь файл был прочитан, но CRC не подходит.

  </details>

  **Реализация C:** [unzip.c:1867](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-1867)

  Источник: [unzip.c:1863](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-1863) · [unzip.h:369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=ru#line-369) · [Адаптер LMX: archive.lm2:11535](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11535)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_060bf366faa7d41b).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)

- [`archive\unzOpenCurrentFile`](../../docs/core_catalog/bindings/archive.lm2#L11569)

  для чтения содержимого текущего zip-файла вы можете открыть его, прочитать из него данные и закрыть (вы можете закрыть его перед чтением всего файла)

  **Форма вызова [`unzOpenCurrentFile`](../../docs/core_catalog/bindings/archive.lm2#L11569):**

  ```lm2
  archive\minizip\unzOpenCurrentFile(input_file)
  ```

  **Реализация C:** [unzip.c:1510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-1510)

  Источник: [unzip.h:333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=ru#line-333) · [Адаптер LMX: archive.lm2:11535](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11535) · [unzip.h:337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=ru#line-337) · [Адаптер LMX: archive.lm2:11535](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11535)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_92019bb2d44087d9).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)

- [`archive\unzOpenCurrentFile2`](../../docs/core_catalog/bindings/archive.lm2#L10968)

  Открыть для чтения данных текущий файл в zip-архиве. пароль — это зашифрованный пароль. Если ошибок нет, return value — UNZ_OK.

  **Форма вызова [`unzOpenCurrentFile2`](../../docs/core_catalog/bindings/archive.lm2#L10968):**

  ```lm2
  archive\minizip\unzOpenCurrentFile2(input_file input_method input_level input_raw)
  ```

  **Реализация C:** [unzip.c:1518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-1518)

  Источник: [unzip.h:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=ru#line-345) · [Адаптер LMX: archive.lm2:10956](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10956) · [unzip.h:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=ru#line-351) · [Адаптер LMX: archive.lm2:10956](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10956)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_4bb39c54ace803a6).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)

- [`archive\unzOpenCurrentFile3`](../../docs/core_catalog/bindings/archive.lm2#L10988)

  То же, что и unzOpenCurrentFile, но открыть файл для чтения в необработанном виде (не распаковать). Если method raw==1 получит method сжатия, *level получит уровень сжатия.

  **Форма вызова [`unzOpenCurrentFile3`](../../docs/core_catalog/bindings/archive.lm2#L10988):**

  ```lm2
  archive\minizip\unzOpenCurrentFile3(input_file input_method input_level input_raw input_password)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  То же, что и unzOpenCurrentFile, но открыть файл для чтения в необработанном виде (не распаковать). Если method raw==1 получит method сжатия, *level получит уровень сжатия.

  Примечание: вы можете установить parameter уровня как NULL (если вам не нужен известный уровень, но вы CANNOT установите parameter method как NULL

  Открыть для чтения данных текущий файл в zip-архиве.
  Если ошибок нет и файл открыт, return value — UNZ_OK.

  </details>

  **Реализация C:** [unzip.c:1340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-1340)

  Источник: [unzip.c:1336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-1336) · [unzip.h:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=ru#line-355) · [Адаптер LMX: archive.lm2:10973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10973)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_783ed20d27140428).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)

- [`archive\unzOpenCurrentFilePassword`](../../docs/core_catalog/bindings/archive.lm2#L10904)

  Открыть для чтения данных текущий файл в zip-архиве. Если ошибок нет, return value — UNZ_OK.

  **Форма вызова [`unzOpenCurrentFilePassword`](../../docs/core_catalog/bindings/archive.lm2#L10904):**

  ```lm2
  archive\minizip\unzOpenCurrentFilePassword(input_file input_password)
  ```

  **Реализация C:** [unzip.c:1514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-1514)

  Источник: [unzip.h:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=ru#line-338) · [Адаптер LMX: archive.lm2:10896](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10896) · [unzip.h:343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=ru#line-343) · [Адаптер LMX: archive.lm2:10896](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10896)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_ef97593434351b20).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)

- [`archive\unzReadCurrentFile`](../../docs/core_catalog/bindings/archive.lm2#L11139)

  Закройте файл в zip-архиве, открытый с помощью unzOpenCurrentFile. Верните UNZ_CRCERROR, если весь файл был прочитан, но CRC не подходит.

  **Форма вызова [`unzReadCurrentFile`](../../docs/core_catalog/bindings/archive.lm2#L11139):**

  ```lm2
  archive\minizip\unzReadCurrentFile(input_file input_buf input_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Чтение byte из текущего файла.
  buf содержит buffer, в который должны быть скопированы данные, размером с buf.

  вернуть количество скопированных byte, если скопированы некоторые byte, вернуть 0, если был достигнут конец файла, вернуть <0 с error code, если есть ошибка (UNZ_ERRNO для ошибки IO или ошибка zLib для ошибки распаковки)

  </details>

  **Реализация C:** [unzip.c:1549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-1549)

  Источник: [unzip.c:1539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-1539) · [unzip.h:380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=ru#line-380) · [Адаптер LMX: archive.lm2:11120](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11120)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_09af489c1808d665).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)

- [`archive\zipOpenNewFileInZip`](../../docs/core_catalog/bindings/archive.lm2#L11419)

  **Форма вызова [`zipOpenNewFileInZip`](../../docs/core_catalog/bindings/archive.lm2#L11419):**

  ```lm2
  archive\minizip\zipOpenNewFileInZip(input_file input_filename input_zipfi input_extrafield_local input_size_extrafield_local input_extrafield_global input_size_extrafield_global input_comment input_method input_level)
  ```

  **Реализация C:** [zip.c:1578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=ru#line-1578)

  Источник: [zip.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.h&lang=ru#line-153) · [Адаптер LMX: archive.lm2:11397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11397)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_7a03b01b20c55bee).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)

  <a id="scenario-more_data_minizip_entry"></a>
  **Записать ZIP через классический MiniZip**

  Создадим сжатую запись value.txt с числом 42 и прочитаем её через интерфейс unz. Запись архива и чтение текущей записи используют разные типы дескрипторов.

  ```lm3
  include: "../bindings/archive.lm2"
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/xlsxio_minizip.lm2"

  MinizipEntry:
      return: int
      run:
          writer :archive\minizip\zipFile archive\zipOpen("value.zip", MinizipNative\APPEND_STATUS_CREATE())
          text :[3]char
          Standard\memset(@text[0], 0, 3)
          Standard\assert(writer != 0)
          Standard\assert(archive\zipOpenNewFileInZip(writer, "value.txt", 0, 0, 0, 0, 0, 0, MinizipNative\Z_DEFLATED(), 6) = MinizipNative\ZIP_OK())
          Standard\assert(archive\zipWriteInFileInZip(writer, "42", 2) = MinizipNative\ZIP_OK())
          Standard\assert(archive\zipCloseFileInZip(writer) = MinizipNative\ZIP_OK() && archive\zipClose(writer, 0) = MinizipNative\ZIP_OK())
          reader :archive\minizip\unzFile archive\unzOpen("value.zip")
          Standard\assert(reader != 0)
          Standard\assert(archive\unzLocateFile(reader, "value.txt", 1) = MinizipNative\UNZ_OK() && archive\unzOpenCurrentFile(reader) = MinizipNative\UNZ_OK())
          Standard\assert(archive\unzReadCurrentFile(reader, @text[0], 2) = 2 && Standard\strcmp(@text[0], "42") = 0)
          Standard\assert(archive\unzReadCurrentFile(reader, @text[2], 1) = 0)
          Standard\assert(archive\unzCloseCurrentFile(reader) = MinizipNative\UNZ_OK() && archive\unzClose(reader) = MinizipNative\UNZ_OK())
          Standard\assert(Standard\remove("value.zip") = 0)
          Standard\puts("MiniZip value.txt: 42; checksum valid")
          return: 0
  ```

  Проверим два байта 42 и конец данных записи. Закрытие текущей записи также проверяет её контрольную сумму; затем закроем архив и удалим файл.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_minizip_entry.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_minizip_entry.lm3&lang=ru&ref=main#line-1)

- [`archive\zipOpenNewFileInZip2`](../../docs/core_catalog/bindings/archive.lm2#L11320)

  Откройте файл в ZIP для записи. zipfi содержат дополнительную информацию, если extrafield_local!=NULL и size_extrafield_local>0, extrafield_local содержит данные дополнительных полей для локального заголовка, если extrafield_global!=NULL и size_extrafield_global>0, extrafield_global содержит данные дополнительных полей для глобального заголовка size_extrafield_local и size_extrafield_global ограничены 65535 по format или меньше, в зависимости от наличия подполей Zip64 - size_extrafield_local необходимо оставить место для 20-байтового подполя Zip64, если zip64 истинно, и size_extrafield_global необходимо оставить место для байтового подполя 12 - 28 Zip64 на случай, если offset или длина превышает 2^32-1 if comment != NULL, комментарий содержит method string комментария, содержащий method сжатия (0 для хранилища, Уровень Z_DEFLATED для дефляции) содержит уровень сжатия (может быть Z_DEFAULT_COMPRESSION).

  **Форма вызова [`zipOpenNewFileInZip2`](../../docs/core_catalog/bindings/archive.lm2#L11320):**

  ```lm2
  archive\minizip\zipOpenNewFileInZip2(input_file input_filename input_zipfi input_extrafield_local input_size_extrafield_local input_extrafield_global input_size_extrafield_global input_comment input_method input_level input_raw)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Откройте файл в ZIP для записи. zipfi содержат дополнительную информацию, если extrafield_local!=NULL и size_extrafield_local>0, extrafield_local содержит данные дополнительных полей для локального заголовка, если extrafield_global!=NULL и size_extrafield_global>0, extrafield_global содержит данные дополнительных полей для глобального заголовка size_extrafield_local и size_extrafield_global ограничены 65535 по format или меньше, в зависимости от наличия подполей Zip64 - size_extrafield_local необходимо оставить место для 20-байтового подполя Zip64, если zip64 истинно, и size_extrafield_global необходимо оставить место для байтового подполя 12 - 28 Zip64 на случай, если offset или длина превышает 2^32-1 if comment != NULL, комментарий содержит method string комментария, содержащий method сжатия (0 для хранилища, Уровень Z_DEFLATED для дефляции) содержит уровень сжатия (может быть Z_DEFAULT_COMPRESSION).

  Для zip64 устанавливается значение 1, если в заголовок локального файла необходимо добавить блок расширенной информации zip64. это должен быть '1', если несжатый размер >= 0xffffffff.

  </details>

  **Реализация C:** [zip.c:1542](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=ru#line-1542)

  Источник: [zip.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.h&lang=ru#line-176) · [Адаптер LMX: archive.lm2:11293](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11293) · [zip.h:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.h&lang=ru#line-198) · [Адаптер LMX: archive.lm2:11293](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11293)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_84de1cc0699c54b6).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)

- [`archive\zipOpenNewFileInZip2_64`](../../docs/core_catalog/bindings/archive.lm2#L11288)

  **Форма вызова [`zipOpenNewFileInZip2_64`](../../docs/core_catalog/bindings/archive.lm2#L11288):**

  ```lm2
  archive\minizip\zipOpenNewFileInZip2_64(input_file input_filename input_zipfi input_extrafield_local input_size_extrafield_local input_extrafield_global input_size_extrafield_global input_comment input_method input_level input_raw input_zip64)
  ```

  **Реализация C:** [zip.c:1554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=ru#line-1554)

  Источник: [zip.h:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.h&lang=ru#line-211) · [Адаптер LMX: archive.lm2:11263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11263)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_5075e2554c4099b3).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)

- [`archive\zipOpenNewFileInZip3`](../../docs/core_catalog/bindings/archive.lm2#L11219)

  То же, что и zipOpenNewFileInZip, за исключением того, что если raw=1, мы записываем необработанный файл.

  **Форма вызова [`zipOpenNewFileInZip3`](../../docs/core_catalog/bindings/archive.lm2#L11219):**

  ```lm2
  archive\minizip\zipOpenNewFileInZip3(input_file input_filename input_zipfi input_extrafield_local input_size_extrafield_local input_extrafield_global input_size_extrafield_global input_comment input_method input_level input_raw input_windowBits input_memLevel input_strategy input_password input_crcForCrypting)
  ```

  **Реализация C:** [zip.c:1514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=ru#line-1514)

  Источник: [zip.h:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.h&lang=ru#line-223) · [Адаптер LMX: archive.lm2:11186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11186) · [zip.h:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.h&lang=ru#line-227) · [Адаптер LMX: archive.lm2:11186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11186)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_0a60ca66d565f827).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)

- [`archive\zipOpenNewFileInZip3_64`](../../docs/core_catalog/bindings/archive.lm2#L11459)

  **Форма вызова [`zipOpenNewFileInZip3_64`](../../docs/core_catalog/bindings/archive.lm2#L11459):**

  ```lm2
  archive\minizip\zipOpenNewFileInZip3_64(input_file input_filename input_zipfi input_extrafield_local input_size_extrafield_local input_extrafield_global input_size_extrafield_global input_comment input_method input_level input_raw input_windowBits input_memLevel input_strategy input_password input_crcForCrypting input_zip64)
  ```

  **Реализация C:** [zip.c:1528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=ru#line-1528)

  Источник: [zip.h:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.h&lang=ru#line-244) · [Адаптер LMX: archive.lm2:11424](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11424)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_7534e31f1393b419).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)

- [`archive\zipOpenNewFileInZip4`](../../docs/core_catalog/bindings/archive.lm2#L11258)

  То же, что zipOpenNewFileInZip2, за исключением windowBits,memLevel,,strategy: см. стратегию parameter в deflateInit2.

  **Форма вызова [`zipOpenNewFileInZip4`](../../docs/core_catalog/bindings/archive.lm2#L11258):**

  ```lm2
  archive\minizip\zipOpenNewFileInZip4(input_file input_filename input_zipfi input_extrafield_local input_size_extrafield_local input_extrafield_global input_size_extrafield_global input_comment input_method input_level input_raw input_windowBits input_memLevel input_strategy input_password input_crcForCrypting input_versionMadeBy input_flagBase)
  ```

  **Реализация C:** [zip.c:1499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=ru#line-1499)

  Источник: [zip.h:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.h&lang=ru#line-262) · [Адаптер LMX: archive.lm2:11224](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11224) · [zip.h:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.h&lang=ru#line-269) · [Адаптер LMX: archive.lm2:11224](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11224)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_1a19b90f198dc304).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)

- [`archive\zipOpenNewFileInZip4_64`](../../docs/core_catalog/bindings/archive.lm2#L11392)

  Примечание. При записи RAW расширенную информацию ZIP64 в extrafield_local и extrafield_global необходимо удалить перед вызовом этой function, это можно сделать с помощью zipRemoveExtraInfoBlock.

  **Форма вызова [`zipOpenNewFileInZip4_64`](../../docs/core_catalog/bindings/archive.lm2#L11392):**

  ```lm2
  archive\minizip\zipOpenNewFileInZip4_64(input_file input_filename input_zipfi input_extrafield_local input_size_extrafield_local input_extrafield_global input_size_extrafield_global input_comment input_method input_level input_raw input_windowBits input_memLevel input_strategy input_password input_crcForCrypting input_versionMadeBy input_flagBase input_zip64)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Здесь это не делается, потому что тогда нам нужно перераспределить новый buffer, поскольку parameter являются 'const', и я хочу свести к минимуму ненужные выделения.

  </details>

  **Реализация C:** [zip.c:1275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=ru#line-1275)

  Источник: [zip.c:1267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=ru#line-1267) · [zip.h:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.h&lang=ru#line-289) · [Адаптер LMX: archive.lm2:11353](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11353)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_3ef6beb11dd92c2a).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)

- [`archive\zipOpenNewFileInZip64`](../../docs/core_catalog/bindings/archive.lm2#L11348)

  **Форма вызова [`zipOpenNewFileInZip64`](../../docs/core_catalog/bindings/archive.lm2#L11348):**

  ```lm2
  archive\minizip\zipOpenNewFileInZip64(input_file input_filename input_zipfi input_extrafield_local input_size_extrafield_local input_extrafield_global input_size_extrafield_global input_comment input_method input_level input_zip64)
  ```

  **Реализация C:** [zip.c:1566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=ru#line-1566)

  Источник: [zip.h:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.h&lang=ru#line-164) · [Адаптер LMX: archive.lm2:11324](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11324)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_780c5fa16b887faa).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)

- [`archive\zip_entry_close`](../../docs/core_catalog/bindings/archive.lm2#L739)

  Закрывает запись zip, очищает buffer и освобождает ресурсы.

  **Результат:** код возврата — 0 в случае успеха, отрицательное число (< 0) в случае ошибки.

  **Фрагмент исходного примера:**

  ```c
      zip_close(zip);
      return 1;
    }
    if (zip_entry_fwrite(zip, fname) != 0) {
      fprintf(stderr, "Error: cannot write '%s'\n", fname);
      zip_entry_close(zip);
      zip_close(zip);
      return 1;
    }
    zip_entry_close(zip);

    printf("  adding: %s\n", fname);
  }
  ```

  Имена файлов, архив и режим работы задаются в аргументах команды. Лицензия примера — MIT; bundled miniz retains MIT and Unlicense notices.

  **Форма вызова [`zip_entry_close`](../../docs/core_catalog/bindings/archive.lm2#L739):**

  ```lm2
  archive\kuba_zip\zip_entry_close(input_zip)
  ```

  <a id="worked-capi_a9d9a36d16d6e7df"></a>
  **Пример на LMX · `zip_entry_close`**

  Проверим, успешно ли завершился вызов `zip_entry_close`.

  ```lm2
  int: status := archive\kuba_zip\zip_entry_close(zip), succeeded := status = 0
  ```

  При успехе получим 1. При ошибке исходный код остаётся в `status`, по нему можно уточнить причину.

  **Реализация C:** [zip.c:2098](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-2098)

  Источник: [zip.h:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-280) · [Адаптер LMX: archive.lm2:732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-732) · [zip.h:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-287) · [Адаптер LMX: archive.lm2:732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-732)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_kuba_zip.ru.md#method-capi_a9d9a36d16d6e7df).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Исходник C: zip.h:287 (kuba_zip: zip_entry_close)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-287) · [Адаптер LMX: archive.lm2:732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-732)

- [`archive\zip_entry_extract`](../../docs/core_catalog/bindings/archive.lm2#L716)

  Извлекает текущую запись zip с помощью callback (on_extract).

  **Результат:** код возврата — 0 в случае успеха, отрицательное число (< 0) в случае ошибки.

  **Форма вызова [`zip_entry_extract`](../../docs/core_catalog/bindings/archive.lm2#L716):**

  ```lm2
  archive\kuba_zip\zip_entry_extract(input_zip input_on_extract input_arg)
  ```

  **Реализация C:** [zip.c:2906](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-2906)

  Источник: [zip.h:487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-487) · [Адаптер LMX: archive.lm2:704](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-704) · [zip.h:498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-498) · [Адаптер LMX: archive.lm2:704](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-704)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_kuba_zip.ru.md#method-capi_2c6db1713f7cb10c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Исходник C: zip.h:498 (kuba_zip: zip_entry_extract)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-498) · [Адаптер LMX: archive.lm2:704](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-704)

- [`archive\zip_entry_fread`](../../docs/core_catalog/bindings/archive.lm2#L570)

  Извлекает текущую запись zip в выходной файл.

  **Результат:** код возврата — 0 в случае успеха, отрицательное число (< 0) в случае ошибки.

  **Фрагмент исходного примера:**

  ```c
    }
    fwrite(buf, 1, (size_t)n, fp);
    fclose(fp);
    free(buf);
  } else {
    if (zip_entry_fread(zip, fullpath) != 0) {
      fprintf(stderr, "  error: cannot extract '%s'\n", name);
      zip_entry_close(zip);
      continue;
    }
  }

  unsigned long long sz = zip_entry_size(zip);
  ```

  Имена файлов, архив и режим работы задаются в аргументах команды. Лицензия примера — MIT; bundled miniz retains MIT and Unlicense notices.

  **Форма вызова [`zip_entry_fread`](../../docs/core_catalog/bindings/archive.lm2#L570):**

  ```lm2
  archive\kuba_zip\zip_entry_fread(input_zip input_filename)
  ```

  **Реализация C:** [zip.c:2837](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-2837)

  Источник: [zip.h:477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-477) · [Адаптер LMX: archive.lm2:561](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-561) · [zip.h:485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-485) · [Адаптер LMX: archive.lm2:561](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-561)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_kuba_zip.ru.md#method-capi_a5c7a6280c53f37b).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Исходник C: zip.h:485 (kuba_zip: zip_entry_fread)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-485) · [Адаптер LMX: archive.lm2:561](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-561)

- [`archive\zip_entry_fwrite`](../../docs/core_catalog/bindings/archive.lm2#L578)

  Сжимает файл для текущей записи zip.

  **Результат:** код возврата — 0 в случае успеха, отрицательное число (< 0) в случае ошибки.

  **Фрагмент исходного примера:**

  ```c
  if (zip_entry_open(zip, fname) != 0) {
    fprintf(stderr, "Error: cannot create entry '%s'\n", fname);
    zip_close(zip);
    return 1;
  }
  if (zip_entry_fwrite(zip, fname) != 0) {
    fprintf(stderr, "Error: cannot write '%s'\n", fname);
    zip_entry_close(zip);
    zip_close(zip);
    return 1;
  }
  zip_entry_close(zip);

  ```

  Имена файлов, архив и режим работы задаются в аргументах команды. Лицензия примера — MIT; bundled miniz retains MIT and Unlicense notices.

  **Форма вызова [`zip_entry_fwrite`](../../docs/core_catalog/bindings/archive.lm2#L578):**

  ```lm2
  archive\kuba_zip\zip_entry_fwrite(input_zip input_filename)
  ```

  **Реализация C:** [zip.c:2461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-2461)

  Источник: [zip.h:404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-404) · [Адаптер LMX: archive.lm2:561](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-561) · [zip.h:412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-412) · [Адаптер LMX: archive.lm2:561](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-561)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_kuba_zip.ru.md#method-capi_53802a76bc6d0a84).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Исходник C: zip.h:412 (kuba_zip: zip_entry_fwrite)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-412) · [Адаптер LMX: archive.lm2:561](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-561)

- [`archive\zip_entry_noallocread`](../../docs/core_catalog/bindings/archive.lm2#L611)

  Извлекает текущую запись zip в buffer memory, не выделяя memory.

  **Результат:** код возврата — количество byte, фактически прочитанных в случае успеха.
  В противном случае отрицательное число (< 0) в случае ошибки (например, размер буфера недостаточно велик).

  **Форма вызова [`zip_entry_noallocread`](../../docs/core_catalog/bindings/archive.lm2#L611):**

  ```lm2
  archive\kuba_zip\zip_entry_noallocread(input_zip input_buf input_bufsize)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  примечание: убедитесь, что предоставленный output buffer достаточно велик.
  function zip_entry_size (возвращает несжатый размер текущей записи) может быть полезна для оценки необходимого размера buffer.
  Для больших записей используйте function zip_entry_extract.

  </details>

  **Реализация C:** [zip.c:2713](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-2713)

  Источник: [zip.h:436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-436) · [Адаптер LMX: archive.lm2:599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-599) · [zip.h:453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-453) · [Адаптер LMX: archive.lm2:599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-599)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_kuba_zip.ru.md#method-capi_2f6646e260c16e97).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Исходник C: zip.h:453 (kuba_zip: zip_entry_noallocread)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-453) · [Адаптер LMX: archive.lm2:599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-599)

- [`archive\zip_entry_noallocreadwithoffset`](../../docs/core_catalog/bindings/archive.lm2#L699)

  Извлекает часть текущей записи zip в buffer memory, не выделяя memory для buffer.

  **Результат:** код возврата — количество byte, фактически прочитанных в случае успеха.
  В противном случае отрицательное число (< 0) в случае ошибки (например, offset слишком велико).

  **Форма вызова [`zip_entry_noallocreadwithoffset`](../../docs/core_catalog/bindings/archive.lm2#L699):**

  ```lm2
  archive\kuba_zip\zip_entry_noallocreadwithoffset(input_zip input_offset input_size input_buf)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  примечание: API-интерфейс iterator использует выделение для создания своего состояния
  примечание: каждый вызов будет повторяться с начала записи

  </details>

  **Реализация C:** [zip.c:2758](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-2758)

  Источник: [zip.h:456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-456) · [Адаптер LMX: archive.lm2:686](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-686) · [zip.h:472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-472) · [Адаптер LMX: archive.lm2:686](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-686)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_kuba_zip.ru.md#method-capi_365c13157eb57695).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Исходник C: zip.h:472 (kuba_zip: zip_entry_noallocreadwithoffset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-472) · [Адаптер LMX: archive.lm2:686](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-686)

- [`archive\zip_entry_open`](../../docs/core_catalog/bindings/archive.lm2#L549)

  Открывает запись по имени в zip-архиве.

  **Результат:** код возврата — 0 в случае успеха, отрицательное число (< 0) в случае ошибки.

  **Фрагмент исходного примера:**

  ```c
  }

  for (i = file_start; i < argc; i++) {
    const char *fname = argv[i];

    if (zip_entry_open(zip, fname) != 0) {
      fprintf(stderr, "Error: cannot create entry '%s'\n", fname);
      zip_close(zip);
      return 1;
    }
    if (zip_entry_fwrite(zip, fname) != 0) {
      fprintf(stderr, "Error: cannot write '%s'\n", fname);
      zip_entry_close(zip);
  ```

  Имена файлов, архив и режим работы задаются в аргументах команды. Лицензия примера — MIT; bundled miniz retains MIT and Unlicense notices.

  **Форма вызова [`zip_entry_open`](../../docs/core_catalog/bindings/archive.lm2#L549):**

  ```lm2
  archive\kuba_zip\zip_entry_open(input_zip input_entryname)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Для zip-архива, открытого в режиме 'w' или 'a', function добавит новую запись. В режиме только для чтения function пытается найти запись в глобальном словаре.

  </details>

  **Реализация C:** [zip.c:2011](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-2011)

  Источник: [zip.h:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-238) · [Адаптер LMX: archive.lm2:540](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-540) · [zip.h:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-250) · [Адаптер LMX: archive.lm2:540](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-540)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_kuba_zip.ru.md#method-capi_6b944e7fb95e80e3).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Исходник C: zip.h:250 (kuba_zip: zip_entry_open)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-250) · [Адаптер LMX: archive.lm2:540](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-540)

- [`archive\zip_entry_openbyindex`](../../docs/core_catalog/bindings/archive.lm2#L665)

  Открывает новую запись по index в zip-архиве.

  **Результат:** код возврата — 0 в случае успеха, отрицательное число (< 0) в случае ошибки.

  **Фрагмент исходного примера:**

  ```c
  printf(" %-11s %-11s %-5s  %s\n", "Size", "Compressed", "CRC32", "Name");
  printf(" %-11s %-11s %-5s  %s\n", "-----------", "-----------", "--------",
         "----");

  for (i = 0; i < total; i++) {
    if (zip_entry_openbyindex(zip, (size_t)i) != 0)
      continue;

    const char *name = zip_entry_name(zip);
    if (!should_process(name, entries, nentries)) {
      zip_entry_close(zip);
      continue;
    }
  ```

  Имена файлов, архив и режим работы задаются в аргументах команды. Лицензия примера — MIT; bundled miniz retains MIT and Unlicense notices.

  **Форма вызова [`zip_entry_openbyindex`](../../docs/core_catalog/bindings/archive.lm2#L665):**

  ```lm2
  archive\kuba_zip\zip_entry_openbyindex(input_zip input_index)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function действительна только в том случае, если zip-архив был открыт в режиме 'r' (только чтение).

  </details>

  **Реализация C:** [zip.c:2019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-2019)

  Источник: [zip.h:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-267) · [Адаптер LMX: archive.lm2:656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-656) · [zip.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-278) · [Адаптер LMX: archive.lm2:656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-656)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_kuba_zip.ru.md#method-capi_2395e31527190e2f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Исходник C: zip.h:278 (kuba_zip: zip_entry_openbyindex)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-278) · [Адаптер LMX: archive.lm2:656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-656)

- [`archive\zip_entry_opencasesensitive`](../../docs/core_catalog/bindings/archive.lm2#L557)

  Открывает запись по имени в zip-архиве.

  **Результат:** код возврата — 0 в случае успеха, отрицательное число (< 0) в случае ошибки.

  **Форма вызова [`zip_entry_opencasesensitive`](../../docs/core_catalog/bindings/archive.lm2#L557):**

  ```lm2
  archive\kuba_zip\zip_entry_opencasesensitive(input_zip input_entryname)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Для zip-архива, открытого в режиме 'w' или 'a', function добавит новую запись. В режиме только для чтения function пытается найти запись в глобальном словаре (с учетом регистра).

  </details>

  **Реализация C:** [zip.c:2015](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-2015)

  Источник: [zip.h:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-252) · [Адаптер LMX: archive.lm2:540](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-540) · [zip.h:264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-264) · [Адаптер LMX: archive.lm2:540](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-540)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_kuba_zip.ru.md#method-capi_b9101252565df1f9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Исходник C: zip.h:264 (kuba_zip: zip_entry_opencasesensitive)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-264) · [Адаптер LMX: archive.lm2:540](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-540)

- [`archive\zip_entry_read`](../../docs/core_catalog/bindings/archive.lm2#L628)

  Извлекает текущую запись zip в output buffer.

  **Результат:** код возврата — количество byte, фактически прочитанных в случае успеха.
  В противном случае в случае ошибки — отрицательное число (< 0).

  **Фрагмент исходного примера:**

  ```c
  }

  if (password) {
    void *buf = NULL;
    size_t bufsize = 0;
    ssize_t n = zip_entry_read(zip, &buf, &bufsize);
    if (n < 0) {
      fprintf(stderr, "  error: %s: %s\n", name, zip_strerror((int)n));
      zip_entry_close(zip);
      continue;
    }
    FILE *fp = fopen(fullpath, "wb");
    if (!fp) {
  ```

  Имена файлов, архив и режим работы задаются в аргументах команды. Лицензия примера — MIT; bundled miniz retains MIT and Unlicense notices.

  **Форма вызова [`zip_entry_read`](../../docs/core_catalog/bindings/archive.lm2#L628):**

  ```lm2
  archive\kuba_zip\zip_entry_read(input_zip input_buf input_bufsize)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  function выделяет достаточно memory для output buffer.

  примечание: не забудьте освободить memory, выделенную для output buffer.
  для больших записей обратите внимание на function zip_entry_extract.

  </details>

  **Реализация C:** [zip.c:2679](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-2679)

  Источник: [zip.h:418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-418) · [Адаптер LMX: archive.lm2:616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-616) · [zip.h:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-433) · [Адаптер LMX: archive.lm2:616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-616)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_kuba_zip.ru.md#method-capi_4f17861b68c605b4).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Исходник C: zip.h:433 (kuba_zip: zip_entry_read)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-433) · [Адаптер LMX: archive.lm2:616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-616)

- [`archive\zip_entry_write`](../../docs/core_catalog/bindings/archive.lm2#L594)

  Сжимает input buffer для текущей записи zip.

  **Результат:** код возврата — 0 в случае успеха, отрицательное число (< 0) в случае ошибки.

  **Форма вызова [`zip_entry_write`](../../docs/core_catalog/bindings/archive.lm2#L594):**

  ```lm2
  archive\kuba_zip\zip_entry_write(input_zip input_buf input_bufsize)
  ```

  **Реализация C:** [zip.c:2407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-2407)

  Источник: [zip.h:392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-392) · [Адаптер LMX: archive.lm2:583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-583) · [zip.h:401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-401) · [Адаптер LMX: archive.lm2:583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-583)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_kuba_zip.ru.md#method-capi_7a31ad0555924465).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Исходник C: zip.h:401 (kuba_zip: zip_entry_write)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-401) · [Адаптер LMX: archive.lm2:583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-583)

  <a id="scenario-more_data_kuba_zip_entry"></a>
  **Сохранить именованный файл в ZIP**

  Создадим ZIP с одной записью notes.txt, затем откроем архив для чтения. Имя записи позволяет найти содержимое без распаковки остальных файлов.

  ```lm3
  include: "../bindings/archive.lm2"
  include: "../bindings/standard.lm2"

  KubaZipEntry:
      return: int
      run:
          zipArchive :@archive\kuba_zip\struct_zip_t archive\zip_open("notes.zip", 6, 'w')
          text :[6]char
          Standard\memset(@text[0], 0, 6)
          Standard\assert(zipArchive != 0)
          Standard\assert(archive\zip_entry_open(zipArchive, "notes.txt") = 0)
          Standard\assert(archive\zip_entry_write(zipArchive, "hello", 5) = 0)
          Standard\assert(archive\zip_entry_close(zipArchive) = 0)
          archive\zip_close(zipArchive)
          zipArchive := archive\zip_open("notes.zip", 0, 'r')
          Standard\assert(zipArchive != 0 && archive\zip_entry_open(zipArchive, "notes.txt") = 0)
          Standard\assert(archive\zip_entry_size(zipArchive) = 5)
          Standard\assert(archive\zip_entry_noallocread(zipArchive, @text[0], 5) = 5 && Standard\strcmp(@text[0], "hello") = 0)
          Standard\assert(archive\zip_entry_close(zipArchive) = 0)
          archive\zip_close(zipArchive)
          Standard\assert(Standard\remove("notes.zip") = 0)
          Standard\puts("ZIP notes.txt: hello")
          return: 0
  ```

  Размер записи равен пяти байтам, прочитанный текст — hello. Закроем запись перед архивом и удалим временный ZIP после проверки.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_kuba_zip_entry.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_kuba_zip_entry.lm3&lang=ru&ref=main#line-1)

<a id="example-capi_77ed8f2eca2347c3"></a>
#### Пример на LMX · `mtar_read_header`

Считаем очередной заголовок TAR из блока в 512 нулевых байтов. Для заголовка подготовим отдельное поле.

```lm2
EndOfArchive:
    archiveFile :@archive\microtar\mtar_t
    header :@archive\microtar\mtar_header_t
    return: int
    run:
        return: archive\microtar\mtar_read_header(archiveFile header)
```

Код −7 обозначает нормальный конец архива. Обрабатывать содержимое `header` как описание файла в этом случае не нужно.

[`mtar_read_header`](../../docs/core_catalog/bindings/help/systems_microtar.ru.md#method-capi_77ed8f2eca2347c3) · [Исходные данные](../../docs/core_catalog/bindings/systems_microtar.help.lm2#L52) · [Проверка вызова](../../docs/core_catalog/bindings/systems_microtar.help.lm2#L66)

**Практические примеры**

- [Записать именованный файл в TAR и найти его](../../docs/core_catalog/bindings/help/systems_microtar.ru.md#scenario-more_systems_tar_member)

### Имена, размеры и поиск записей

| Аргументы | Назначение и использование |
| --- | --- |
| `file`, `zip`, `pZip` | Открытый архив, его поток или путь к файлу. Операции над текущей записью используют тот же архив, в котором она была открыта. |
| `file_index`, `pFilename`, `fileIndex` | Имя или индекс выбирает запись внутри архива; путь к извлекаемому файлу задаётся отдельно. |
| `pMem`, `size` | Буфер содержимого и его размер в байтах. Для read предоставляют место для данных, для write — записываемые данные. |
| `szFileName`, `pfile_info`, `pglobal_info`, `fileNameBufferSize`, `szComment`, `commentBufferSize`, `pStat` | Заголовок и метаданные записи или архива. В get-операциях передают место для результата; размер текстового буфера ограничивает запись имени или комментария. |
| `file_pos`, `pos`, `folderIndex`, `offset`, `indexInFolder` | Сохранённая позиция или индекс в структуре архива. Эти значения используют для возврата к записи и адресации её содержимого. |

- [`archive\SzArEx_GetFileNameUtf16`](../../docs/core_catalog/bindings/archive.lm2#L6399)

  если dest == NULL, return value указывает требуемый размер buffer в битовых символах 16, включая символ, завершающийся нулем. если dest != NULL, return value определяет количество битовых символов 16, записываемых в dest, включая символ, заканчивающийся нулем.

  **Форма вызова [`SzArEx_GetFileNameUtf16`](../../docs/core_catalog/bindings/archive.lm2#L6399):**

  ```lm2
  archive\lzma_sdk\SzArEx_GetFileNameUtf16(input_p input_fileIndex input_dest)
  ```

  **Реализация C:** [7zArcIn.c:1680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zArcIn.c&lang=ru#line-1680)

  Источник: [7z.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7z.h&lang=ru#line-140) · [Адаптер LMX: archive.lm2:6386](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-6386) · [7z.h:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7z.h&lang=ru#line-146) · [Адаптер LMX: archive.lm2:6386](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-6386)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_7915902e2274ebd4).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\SzArEx_GetFolderFullPackSize`](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_891e9f66a39807ee)

  **Форма вызова `SzArEx_GetFolderFullPackSize`:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

  Источник: [7z.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7z.h&lang=ru#line-138) · [Описание LMX: archives_lzma_sdk.lmx:452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_lzma_sdk.lmx&lang=ru#line-452)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_891e9f66a39807ee).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\SzArEx_GetFolderStreamPos`](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_402528a16b0f02bc)

  **Форма вызова `SzArEx_GetFolderStreamPos`:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

  Источник: [7z.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7z.h&lang=ru#line-137) · [Описание LMX: archives_lzma_sdk.lmx:453](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_lzma_sdk.lmx&lang=ru#line-453)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_402528a16b0f02bc).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\mz_zip_get_archive_file_start_offset`](../../docs/core_catalog/bindings/archive.lm2#L10032)

  **Форма вызова [`mz_zip_get_archive_file_start_offset`](../../docs/core_catalog/bindings/archive.lm2#L10032):**

  ```lm2
  archive\miniz\mz_zip_get_archive_file_start_offset(input_pZip)
  ```

  **Реализация C:** [miniz_zip.c:4828](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-4828)

  Источник: [miniz_zip.h:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-248) · [Адаптер LMX: archive.lm2:10027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10027)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_ac5ab639c45b18fd).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_zip.h:248 (miniz: mz_zip_get_archive_file_start_offset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-248) · [Адаптер LMX: archive.lm2:10027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10027)

- [`archive\mz_zip_reader_file_stat`](../../docs/core_catalog/bindings/archive.lm2#L9516)

  Возвращает подробную информацию о записи архивного файла.

  **Форма вызова [`mz_zip_reader_file_stat`](../../docs/core_catalog/bindings/archive.lm2#L9516):**

  ```lm2
  archive\miniz\mz_zip_reader_file_stat(input_pZip input_file_index input_pStat)
  ```

  **Реализация C:** [miniz_zip.c:4871](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-4871)

  Источник: [miniz_zip.h:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-281) · [Адаптер LMX: archive.lm2:9505](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9505) · [miniz_zip.h:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-282) · [Адаптер LMX: archive.lm2:9505](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9505)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_4eb6730c2964e017).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_zip.h:282 (miniz: mz_zip_reader_file_stat)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-282) · [Адаптер LMX: archive.lm2:9505](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9505)

- [`archive\mz_zip_reader_get_filename`](../../docs/core_catalog/bindings/archive.lm2#L9500)

  Возвращает количество byte, записанных в pFilename, или, если filename_buf_size равно 0, эта function возвращает количество byte, необходимое для полного сохранения имени файла.

  **Форма вызова [`mz_zip_reader_get_filename`](../../docs/core_catalog/bindings/archive.lm2#L9500):**

  ```lm2
  archive\miniz\mz_zip_reader_get_filename(input_pZip input_file_index input_pFilename input_filename_buf_size)
  ```

  **Реализация C:** [miniz_zip.c:4850](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-4850)

  Источник: [miniz_zip.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-272) · [Адаптер LMX: archive.lm2:9487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9487) · [miniz_zip.h:273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-273) · [Адаптер LMX: archive.lm2:9487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9487)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_50d8d4d64180a519).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_zip.h:273 (miniz: mz_zip_reader_get_filename)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-273) · [Адаптер LMX: archive.lm2:9487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9487)

- [`archive\mz_zip_reader_get_num_files`](../../docs/core_catalog/bindings/archive.lm2#L10023)

  Возвращает общее количество файлов в архиве.

  **Форма вызова [`mz_zip_reader_get_num_files`](../../docs/core_catalog/bindings/archive.lm2#L10023):**

  ```lm2
  archive\miniz\mz_zip_reader_get_num_files(input_pZip)
  ```

  **Реализация C:** [miniz_zip.c:4816](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-4816)

  Источник: [miniz_zip.h:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-244) · [Адаптер LMX: archive.lm2:10017](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10017) · [miniz_zip.h:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-245) · [Адаптер LMX: archive.lm2:10017](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10017)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_e7b8bf4625e1259b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_zip.h:245 (miniz: mz_zip_reader_get_num_files)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-245) · [Адаптер LMX: archive.lm2:10017](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10017)

- [`archive\mz_zip_reader_is_file_a_directory`](../../docs/core_catalog/bindings/archive.lm2#L9263)

  MZ_TRUE, если запись архивного файла является записью каталога.

  **Форма вызова [`mz_zip_reader_is_file_a_directory`](../../docs/core_catalog/bindings/archive.lm2#L9263):**

  ```lm2
  archive\miniz\mz_zip_reader_is_file_a_directory(input_pZip input_file_index)
  ```

  **Реализация C:** [miniz_zip.c:1250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-1250)

  Источник: [miniz_zip.h:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-262) · [Адаптер LMX: archive.lm2:9255](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9255) · [miniz_zip.h:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-263) · [Адаптер LMX: archive.lm2:9255](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9255)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_32cb31bb1efc3d54).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_zip.h:263 (miniz: mz_zip_reader_is_file_a_directory)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-263) · [Адаптер LMX: archive.lm2:9255](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9255)

- [`archive\mz_zip_reader_is_file_encrypted`](../../docs/core_catalog/bindings/archive.lm2#L9270)

  MZ_TRUE, если файл зашифрован/надежно зашифрован.

  **Форма вызова [`mz_zip_reader_is_file_encrypted`](../../docs/core_catalog/bindings/archive.lm2#L9270):**

  ```lm2
  archive\miniz\mz_zip_reader_is_file_encrypted(input_pZip input_file_index)
  ```

  **Реализация C:** [miniz_zip.c:1200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-1200)

  Источник: [miniz_zip.h:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-265) · [Адаптер LMX: archive.lm2:9255](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9255) · [miniz_zip.h:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-266) · [Адаптер LMX: archive.lm2:9255](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9255)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_68da552852528ac2).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_zip.h:266 (miniz: mz_zip_reader_is_file_encrypted)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-266) · [Адаптер LMX: archive.lm2:9255](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9255)

- [`archive\mz_zip_reader_is_file_supported`](../../docs/core_catalog/bindings/archive.lm2#L9278)

  MZ_TRUE, если method сжатия поддерживается, файл не зашифрован и не является сжатым файлом исправления.

  **Форма вызова [`mz_zip_reader_is_file_supported`](../../docs/core_catalog/bindings/archive.lm2#L9278):**

  ```lm2
  archive\miniz\mz_zip_reader_is_file_supported(input_pZip input_file_index)
  ```

  **Реализация C:** [miniz_zip.c:1214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-1214)

  Источник: [miniz_zip.h:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-268) · [Адаптер LMX: archive.lm2:9255](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9255) · [miniz_zip.h:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-269) · [Адаптер LMX: archive.lm2:9255](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9255)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_cb8be476965a67ec).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_zip.h:269 (miniz: mz_zip_reader_is_file_supported)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-269) · [Адаптер LMX: archive.lm2:9255](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9255)

- [`archive\mz_zip_validate_archive`](../../docs/core_catalog/bindings/archive.lm2#L9291)

  Проверяет весь архив, вызывая mz_zip_validate_file() для каждого файла.

  **Форма вызова [`mz_zip_validate_archive`](../../docs/core_catalog/bindings/archive.lm2#L9291):**

  ```lm2
  archive\miniz\mz_zip_validate_archive(input_pZip input_flags)
  ```

  **Реализация C:** [miniz_zip.c:2566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-2566)

  Источник: [miniz_zip.h:343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-343) · [Адаптер LMX: archive.lm2:9282](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9282) · [miniz_zip.h:344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-344) · [Адаптер LMX: archive.lm2:9282](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9282)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_f8fbc6c1d3c1e544).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_zip.h:344 (miniz: mz_zip_validate_archive)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-344) · [Адаптер LMX: archive.lm2:9282](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9282)

- [`archive\mz_zip_validate_file`](../../docs/core_catalog/bindings/archive.lm2#L9405)

  Он также проверяет, что каждый файл может быть успешно распакован, если не указан MZ_ZIP_FLAG_VALIDATE_HEADERS_ONLY.

  **Форма вызова [`mz_zip_validate_file`](../../docs/core_catalog/bindings/archive.lm2#L9405):**

  ```lm2
  archive\miniz\mz_zip_validate_file(input_pZip input_file_index input_flags)
  ```

  **Реализация C:** [miniz_zip.c:2351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-2351)

  Источник: [miniz_zip.h:340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-340) · [Адаптер LMX: archive.lm2:9394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9394) · [miniz_zip.h:341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-341) · [Адаптер LMX: archive.lm2:9394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9394)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_40fd7c8600304036).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_zip.h:341 (miniz: mz_zip_validate_file)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-341) · [Адаптер LMX: archive.lm2:9394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9394)

- [`archive\mz_zip_validate_file_archive`](../../docs/core_catalog/bindings/archive.lm2#L8411)

  **Форма вызова [`mz_zip_validate_file_archive`](../../docs/core_catalog/bindings/archive.lm2#L8411):**

  ```lm2
  archive\miniz\mz_zip_validate_file_archive(input_pFilename input_flags input_pErr)
  ```

  **Реализация C:** [miniz_zip.c:2658](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-2658)

  Источник: [miniz_zip.h:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-349) · [Адаптер LMX: archive.lm2:8401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8401)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_2b04a0b726419578).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_zip.h:349 (miniz: mz_zip_validate_file_archive)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-349) · [Адаптер LMX: archive.lm2:8401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8401)

- [`archive\mz_zip_validate_mem_archive`](../../docs/core_catalog/bindings/archive.lm2#L8487)

  Разные утилиты/помощники, действительны для чтения или записи ZIP.

  **Форма вызова [`mz_zip_validate_mem_archive`](../../docs/core_catalog/bindings/archive.lm2#L8487):**

  ```lm2
  archive\miniz\mz_zip_validate_mem_archive(input_pMem input_size input_flags input_pErr)
  ```

  **Реализация C:** [miniz_zip.c:2616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-2616)

  Источник: [miniz_zip.h:346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-346) · [Адаптер LMX: archive.lm2:8474](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8474) · [miniz_zip.h:347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-347) · [Адаптер LMX: archive.lm2:8474](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8474)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_6149d9992cf253b7).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_zip.h:347 (miniz: mz_zip_validate_mem_archive)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-347) · [Адаптер LMX: archive.lm2:8474](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8474)

- [`archive\unzGetCurrentFileInfo`](../../docs/core_catalog/bindings/archive.lm2#L11055)

  **Форма вызова [`unzGetCurrentFileInfo`](../../docs/core_catalog/bindings/archive.lm2#L11055):**

  ```lm2
  archive\minizip\unzGetCurrentFileInfo(input_file input_pfile_info input_szFileName input_fileNameBufferSize input_extraField input_extraFieldBufferSize input_szComment input_commentBufferSize)
  ```

  **Реализация C:** [unzip.c:1019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-1019)

  Источник: [unzip.h:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=ru#line-298) · [Адаптер LMX: archive.lm2:11035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11035)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_658d1495b170d3e4).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)

- [`archive\unzGetCurrentFileInfo64`](../../docs/core_catalog/bindings/archive.lm2#L11030)

  Запишите информацию о ZipFile в structure *pglobal_info. Никакой подготовки конструкции не требуется, верните UNZ_OK, если проблем нет.

  **Форма вызова [`unzGetCurrentFileInfo64`](../../docs/core_catalog/bindings/archive.lm2#L11030):**

  ```lm2
  archive\minizip\unzGetCurrentFileInfo64(input_file input_pfile_info input_szFileName input_fileNameBufferSize input_extraField input_extraFieldBufferSize input_szComment input_commentBufferSize)
  ```

  **Реализация C:** [unzip.c:1008](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-1008)

  Источник: [unzip.c:1003](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-1003) · [unzip.h:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=ru#line-289) · [Адаптер LMX: archive.lm2:11008](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11008)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_e4570cbb5862b97d).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)

- [`archive\unzGetFilePos`](../../docs/core_catalog/bindings/archive.lm2#L11068)

  **Форма вызова [`unzGetFilePos`](../../docs/core_catalog/bindings/archive.lm2#L11068):**

  ```lm2
  archive\minizip\unzGetFilePos(input_file input_file_pos)
  ```

  **Реализация C:** [unzip.c:1201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-1201)

  Источник: [unzip.h:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=ru#line-265) · [Адаптер LMX: archive.lm2:11060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11060)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_33db17ed768f4f15).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)

- [`archive\unzGetFilePos64`](../../docs/core_catalog/bindings/archive.lm2#L11003)

  typedef struct unz_file_pos_s { ZPOS64_T pos_in_zip_directory; // offset в файле ZPOS64_T num_of_file; // # файла } unz_file_pos;

  **Форма вызова [`unzGetFilePos64`](../../docs/core_catalog/bindings/archive.lm2#L11003):**

  ```lm2
  archive\minizip\unzGetFilePos64(input_file input_file_pos)
  ```

  **Реализация C:** [unzip.c:1186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-1186)

  Источник: [unzip.c:1178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-1178) · [unzip.h:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=ru#line-279) · [Адаптер LMX: archive.lm2:10993](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10993)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_96ab2e37489b222f).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)

- [`archive\unzGetGlobalInfo`](../../docs/core_catalog/bindings/archive.lm2#L11089)

  Закройте ZipFile, открытый с помощью unzOpen. Если внутри .Zip есть файлы, открытые с помощью unzOpenCurrentFile (см. ниже), эти файлы необходимо закрыть с помощью unzCloseCurrentFile перед вызовом unzClose. верните UNZ_OK, если проблем нет.

  **Форма вызова [`unzGetGlobalInfo`](../../docs/core_catalog/bindings/archive.lm2#L11089):**

  ```lm2
  archive\minizip\unzGetGlobalInfo(input_file input_pglobal_info)
  ```

  **Реализация C:** [unzip.c:696](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-696)

  Источник: [unzip.h:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=ru#line-200) · [Адаптер LMX: archive.lm2:11079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11079) · [unzip.h:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=ru#line-206) · [Адаптер LMX: archive.lm2:11079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11079)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_b6d41243e73d8c91).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)

- [`archive\unzGetGlobalInfo64`](../../docs/core_catalog/bindings/archive.lm2#L11103)

  Запишите информацию о ZipFile в structure *pglobal_info. Никакой подготовки конструкции не требуется, верните UNZ_OK, если проблем нет.

  **Форма вызова [`unzGetGlobalInfo64`](../../docs/core_catalog/bindings/archive.lm2#L11103):**

  ```lm2
  archive\minizip\unzGetGlobalInfo64(input_file input_pglobal_info)
  ```

  **Реализация C:** [unzip.c:687](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-687)

  Источник: [unzip.c:683](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-683) · [unzip.h:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=ru#line-209) · [Адаптер LMX: archive.lm2:11094](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11094)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_466001e5c810b993).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)

- [`archive\unzGetOffset`](../../docs/core_catalog/bindings/archive.lm2#L11584)

  **Форма вызова [`unzGetOffset`](../../docs/core_catalog/bindings/archive.lm2#L11584):**

  ```lm2
  archive\minizip\unzGetOffset(input_file)
  ```

  **Реализация C:** [unzip.c:1954](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-1954)

  Источник: [unzip.h:431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=ru#line-431) · [Адаптер LMX: archive.lm2:11579](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11579)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_f620c092b8f55548).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)

- [`archive\unzGetOffset64`](../../docs/core_catalog/bindings/archive.lm2#L11526)

  Получить текущее offset файла

  **Форма вызова [`unzGetOffset64`](../../docs/core_catalog/bindings/archive.lm2#L11526):**

  ```lm2
  archive\minizip\unzGetOffset64(input_file)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Дополнения RX '2004

  </details>

  **Реализация C:** [unzip.c:1940](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-1940)

  Источник: [unzip.c:1939](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-1939) · [unzip.h:429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=ru#line-429) · [Адаптер LMX: archive.lm2:11514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11514)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_696813c9ed34092e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)

- [`archive\unzGoToFilePos`](../../docs/core_catalog/bindings/archive.lm2#L11074)

  **Форма вызова [`unzGoToFilePos`](../../docs/core_catalog/bindings/archive.lm2#L11074):**

  ```lm2
  archive\minizip\unzGoToFilePos(input_file input_file_pos)
  ```

  **Реализация C:** [unzip.c:1233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-1233)

  Источник: [unzip.h:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=ru#line-269) · [Адаптер LMX: archive.lm2:11060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11060)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_0032e1989976e501).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)

- [`archive\unzGoToFilePos64`](../../docs/core_catalog/bindings/archive.lm2#L10951)

  **Форма вызова [`unzGoToFilePos64`](../../docs/core_catalog/bindings/archive.lm2#L10951):**

  ```lm2
  archive\minizip\unzGoToFilePos64(input_file input_file_pos)
  ```

  **Реализация C:** [unzip.c:1212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-1212)

  Источник: [unzip.h:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=ru#line-283) · [Адаптер LMX: archive.lm2:10944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10944)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_84bd2d59413cb3ba).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)

- [`archive\unzGoToFirstFile`](../../docs/core_catalog/bindings/archive.lm2#L11556)

  Пакет распаковки позволяет просматривать каталог zip-файла.

  **Форма вызова [`unzGoToFirstFile`](../../docs/core_catalog/bindings/archive.lm2#L11556):**

  ```lm2
  archive\minizip\unzGoToFirstFile(input_file)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Установите текущий файл zip-файла в качестве первого файла.
  верните UNZ_OK, если проблем нет.

  </details>

  **Реализация C:** [unzip.c:1060](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-1060)

  Источник: [unzip.c:1056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-1056) · [unzip.h:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=ru#line-228) · [Адаптер LMX: archive.lm2:11535](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11535)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_d0f4c7de13fd12e0).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)

- [`archive\unzGoToNextFile`](../../docs/core_catalog/bindings/archive.lm2#L11562)

  Установите текущий файл zip-файла в качестве первого файла. верните UNZ_OK, если проблем нет.

  **Форма вызова [`unzGoToNextFile`](../../docs/core_catalog/bindings/archive.lm2#L11562):**

  ```lm2
  archive\minizip\unzGoToNextFile(input_file)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Установите текущий файл zip-файла на следующий файл.
  верните UNZ_OK, если проблем нет, верните UNZ_END_OF_LIST_OF_FILE, если фактический файл был самым последним.

  </details>

  **Реализация C:** [unzip.c:1080](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-1080)

  Источник: [unzip.c:1075](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-1075) · [unzip.h:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=ru#line-231) · [Адаптер LMX: archive.lm2:11535](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11535)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_a7d25b7166257f0e).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)

- [`archive\unzLocateFile`](../../docs/core_catalog/bindings/archive.lm2#L10923)

  Установите текущий файл zip-файла на следующий файл. верните UNZ_OK, если проблем нет, верните UNZ_END_OF_LIST_OF_FILE, если фактический файл был самым последним.

  **Результат:** UNZ_OK, если файл найден. Он становится текущим файлом.
  UNZ_END_OF_LIST_OF_FILE, если файл не найден

  **Форма вызова [`unzLocateFile`](../../docs/core_catalog/bindings/archive.lm2#L10923):**

  ```lm2
  archive\minizip\unzLocateFile(input_file input_szFileName input_iCaseSensitivity)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Попробуйте найти файл szFileName в zip-файле.
  Значение iCaseSensitivity см. в unzStringFileNameCompare.

  </details>

  **Реализация C:** [unzip.c:1112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-1112)

  Источник: [unzip.c:1104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-1104) · [unzip.h:237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=ru#line-237) · [Адаптер LMX: archive.lm2:10909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10909)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_66e0e9bcdded63f0).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)

- [`archive\unzSetOffset`](../../docs/core_catalog/bindings/archive.lm2#L11115)

  **Форма вызова [`unzSetOffset`](../../docs/core_catalog/bindings/archive.lm2#L11115):**

  ```lm2
  archive\minizip\unzSetOffset(input_file input_pos)
  ```

  **Реализация C:** [unzip.c:1980](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-1980)

  Источник: [unzip.h:435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=ru#line-435) · [Адаптер LMX: archive.lm2:11108](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11108)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_7168f26e441cb5a5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)

- [`archive\unzSetOffset64`](../../docs/core_catalog/bindings/archive.lm2#L10891)

  Установить текущее offset файла

  **Форма вызова [`unzSetOffset64`](../../docs/core_catalog/bindings/archive.lm2#L10891):**

  ```lm2
  archive\minizip\unzSetOffset64(input_file input_pos)
  ```

  **Реализация C:** [unzip.c:1963](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-1963)

  Источник: [unzip.h:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=ru#line-433) · [Адаптер LMX: archive.lm2:10883](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10883) · [unzip.h:434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=ru#line-434) · [Адаптер LMX: archive.lm2:10883](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10883)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_97d995308904cca8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)

- [`archive\unzStringFileNameCompare`](../../docs/core_catalog/bindings/archive.lm2#L10685)

  Сравните два имени файла (fileName1,fileName2). Если iCaseSensitivity = 1, comparison чувствителен к регистру (например, strcmp) Если iCaseSensitivity = 2, comparison не чувствителен к регистру (например, strcmpi или strcasecmp) Если iCaseSensitivity = 0, чувствительность к регистру используется по умолчанию в вашей операционной системе (например, 1 в Unix, 2 в Windows)

  **Форма вызова [`unzStringFileNameCompare`](../../docs/core_catalog/bindings/archive.lm2#L10685):**

  ```lm2
  archive\minizip\unzStringFileNameCompare(input_fileName1 input_fileName2 input_iCaseSensitivity)
  ```

  **Реализация C:** [unzip.c:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-301)

  Источник: [unzip.c:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-292) · [unzip.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=ru#line-154) · [Адаптер LMX: archive.lm2:10673](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10673)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_7663e78276659375).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)

- [`archive\zip_entry_comp_size`](../../docs/core_catalog/bindings/archive.lm2#L800)

  Возвращает сжатый размер текущей записи zip.

  **Результат:** сжатый размер в byte.

  **Фрагмент исходного примера:**

  ```c
    zip_entry_close(zip);
    continue;
  }

  unsigned long long uncomp = zip_entry_size(zip);
  unsigned long long comp = zip_entry_comp_size(zip);
  unsigned int crc = zip_entry_crc32(zip);
  int isdir = zip_entry_isdir(zip);

  size_human(uncomp, sbuf, sizeof(sbuf));
  printf(" %11s", sbuf);
  size_human(comp, sbuf, sizeof(sbuf));
  printf(" %11s", sbuf);
  ```

  Имена файлов, архив и режим работы задаются в аргументах команды. Лицензия примера — MIT; bundled miniz retains MIT and Unlicense notices.

  **Форма вызова [`zip_entry_comp_size`](../../docs/core_catalog/bindings/archive.lm2#L800):**

  ```lm2
  archive\kuba_zip\zip_entry_comp_size(input_zip)
  ```

  <a id="worked-capi_00c60ebb8e58b467"></a>
  **Пример на LMX · `zip_entry_comp_size`**

  Сравним результат `zip_entry_comp_size` с порогом 16, включая саму границу.

  ```lm2
  measured :ulonglong archive\kuba_zip\zip_entry_comp_size(zip)
  atLeast16 :int (measured >= 16)
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  **Реализация C:** [zip.c:2389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-2389)

  Источник: [zip.h:353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-353) · [Адаптер LMX: archive.lm2:793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-793) · [zip.h:360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-360) · [Адаптер LMX: archive.lm2:793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-793)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_kuba_zip.ru.md#method-capi_00c60ebb8e58b467).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Исходник C: zip.h:360 (kuba_zip: zip_entry_comp_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-360) · [Адаптер LMX: archive.lm2:793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-793)

- [`archive\zip_entry_dir_offset`](../../docs/core_catalog/bindings/archive.lm2#L807)

  Возвращает offset в byte текущей записи zip в центральном каталоге архива.

  **Результат:** offset в byte.

  **Форма вызова [`zip_entry_dir_offset`](../../docs/core_catalog/bindings/archive.lm2#L807):**

  ```lm2
  archive\kuba_zip\zip_entry_dir_offset(input_zip)
  ```

  **Реализация C:** [zip.c:2397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-2397)

  Источник: [zip.h:371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-371) · [Адаптер LMX: archive.lm2:793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-793) · [zip.h:379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-379) · [Адаптер LMX: archive.lm2:793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-793)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_kuba_zip.ru.md#method-capi_2beb7545f08ce267).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Исходник C: zip.h:379 (kuba_zip: zip_entry_dir_offset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-379) · [Адаптер LMX: archive.lm2:793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-793)

- [`archive\zip_entry_header_offset`](../../docs/core_catalog/bindings/archive.lm2#L814)

  Возвращает offset локального файла заголовка текущей записи zip в byte.

  **Результат:** offset локального файла заголовка записи в byte.

  **Форма вызова [`zip_entry_header_offset`](../../docs/core_catalog/bindings/archive.lm2#L814):**

  ```lm2
  archive\kuba_zip\zip_entry_header_offset(input_zip)
  ```

  **Реализация C:** [zip.c:2401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-2401)

  Источник: [zip.h:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-381) · [Адаптер LMX: archive.lm2:793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-793) · [zip.h:388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-388) · [Адаптер LMX: archive.lm2:793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-793)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_kuba_zip.ru.md#method-capi_2e8ec1f70a1f0c9b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Исходник C: zip.h:388 (kuba_zip: zip_entry_header_offset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-388) · [Адаптер LMX: archive.lm2:793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-793)

- [`archive\zip_entry_index`](../../docs/core_catalog/bindings/archive.lm2#L778)

  Возвращает index текущей записи zip.

  **Результат:** index успеха, отрицательное число (< 0) — ошибка.

  **Форма вызова [`zip_entry_index`](../../docs/core_catalog/bindings/archive.lm2#L778):**

  ```lm2
  archive\kuba_zip\zip_entry_index(input_zip)
  ```

  **Реализация C:** [zip.c:2334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-2334)

  Источник: [zip.h:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-305) · [Адаптер LMX: archive.lm2:764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-764) · [zip.h:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-312) · [Адаптер LMX: archive.lm2:764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-764)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_kuba_zip.ru.md#method-capi_a6c3caf17c7afbd3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Исходник C: zip.h:312 (kuba_zip: zip_entry_index)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-312) · [Адаптер LMX: archive.lm2:764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-764)

- [`archive\zip_entry_isdir`](../../docs/core_catalog/bindings/archive.lm2#L746)

  Определяет, является ли текущая запись zip записью каталога.

  **Результат:** код возврата - 1 (истина), 0 (ложь), отрицательное число (< 0) при ошибке.

  **Фрагмент исходного примера:**

  ```c
  }

  unsigned long long uncomp = zip_entry_size(zip);
  unsigned long long comp = zip_entry_comp_size(zip);
  unsigned int crc = zip_entry_crc32(zip);
  int isdir = zip_entry_isdir(zip);

  size_human(uncomp, sbuf, sizeof(sbuf));
  printf(" %11s", sbuf);
  size_human(comp, sbuf, sizeof(sbuf));
  printf(" %11s", sbuf);
  printf(" %08x", crc);
  printf("  %s%s\n", name, isdir ? "/" : "");
  ```

  Имена файлов, архив и режим работы задаются в аргументах команды. Лицензия примера — MIT; bundled miniz retains MIT and Unlicense notices.

  **Форма вызова [`zip_entry_isdir`](../../docs/core_catalog/bindings/archive.lm2#L746):**

  ```lm2
  archive\kuba_zip\zip_entry_isdir(input_zip)
  ```

  **Реализация C:** [zip.c:2343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-2343)

  Источник: [zip.h:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-314) · [Адаптер LMX: archive.lm2:732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-732) · [zip.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-322) · [Адаптер LMX: archive.lm2:732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-732)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_kuba_zip.ru.md#method-capi_912de4f45cdab70e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Исходник C: zip.h:322 (kuba_zip: zip_entry_isdir)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-322) · [Адаптер LMX: archive.lm2:732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-732)

- [`archive\zip_entry_issymlink`](../../docs/core_catalog/bindings/archive.lm2#L753)

  Определяет, является ли текущая запись zip символической ссылкой.

  **Результат:** код возврата - 1 (истина), 0 (ложь), отрицательное число (< 0) при ошибке.

  **Форма вызова [`zip_entry_issymlink`](../../docs/core_catalog/bindings/archive.lm2#L753):**

  ```lm2
  archive\kuba_zip\zip_entry_issymlink(input_zip)
  ```

  **Реализация C:** [zip.c:2366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-2366)

  Источник: [zip.h:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-324) · [Адаптер LMX: archive.lm2:732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-732) · [zip.h:332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-332) · [Адаптер LMX: archive.lm2:732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-732)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_kuba_zip.ru.md#method-capi_24fc15f4a09683db).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Исходник C: zip.h:332 (kuba_zip: zip_entry_issymlink)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-332) · [Адаптер LMX: archive.lm2:732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-732)

- [`archive\zip_entry_name`](../../docs/core_catalog/bindings/archive.lm2#L728)

  Возвращает локальное имя текущей записи zip.

  **Результат:** pointer на имя текущей записи zip или NULL в случае ошибки.

  **Фрагмент исходного примера:**

  ```c

  for (i = 0; i < total; i++) {
    if (zip_entry_openbyindex(zip, (size_t)i) != 0)
      continue;

    const char *name = zip_entry_name(zip);
    if (!should_process(name, entries, nentries)) {
      zip_entry_close(zip);
      continue;
    }

    unsigned long long uncomp = zip_entry_size(zip);
    unsigned long long comp = zip_entry_comp_size(zip);
  ```

  Имена файлов, архив и режим работы задаются в аргументах команды. Лицензия примера — MIT; bundled miniz retains MIT and Unlicense notices.

  **Форма вызова [`zip_entry_name`](../../docs/core_catalog/bindings/archive.lm2#L728):**

  ```lm2
  archive\kuba_zip\zip_entry_name(input_zip)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Основное различие между именем пользовательской записи и именем локальной записи — это необязательный относительный путь.
  В соответствии со спецификацией format файла .ZIP — сохраненный путь не должен содержать букву диска или устройства или косую черту в начале.
  Все косые черты должны быть прямыми '/', а не обратными косыми чертами '\' для совместимости с файловыми системами Amiga, UNIX и т. д.

  </details>

  **Реализация C:** [zip.c:2326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-2326)

  Источник: [zip.h:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-289) · [Адаптер LMX: archive.lm2:721](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-721) · [zip.h:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-303) · [Адаптер LMX: archive.lm2:721](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-721)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_kuba_zip.ru.md#method-capi_3b5826a9745bb4f1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Исходник C: zip.h:303 (kuba_zip: zip_entry_name)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-303) · [Адаптер LMX: archive.lm2:721](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-721)

- [`archive\zip_entry_size`](../../docs/core_catalog/bindings/archive.lm2#L822)

  Возвращает несжатый размер текущей записи zip. Псевдоним zip_entry_uncomp_size (для обратной совместимости).

  **Результат:** несжатый размер в byte.

  **Фрагмент исходного примера:**

  ```c
  if (!should_process(name, entries, nentries)) {
    zip_entry_close(zip);
    continue;
  }

  unsigned long long uncomp = zip_entry_size(zip);
  unsigned long long comp = zip_entry_comp_size(zip);
  unsigned int crc = zip_entry_crc32(zip);
  int isdir = zip_entry_isdir(zip);

  size_human(uncomp, sbuf, sizeof(sbuf));
  printf(" %11s", sbuf);
  size_human(comp, sbuf, sizeof(sbuf));
  ```

  Имена файлов, архив и режим работы задаются в аргументах команды. Лицензия примера — MIT; bundled miniz retains MIT and Unlicense notices.

  **Форма вызова [`zip_entry_size`](../../docs/core_catalog/bindings/archive.lm2#L822):**

  ```lm2
  archive\kuba_zip\zip_entry_size(input_zip)
  ```

  **Реализация C:** [zip.c:2381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-2381)

  Источник: [zip.h:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-334) · [Адаптер LMX: archive.lm2:793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-793) · [zip.h:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-342) · [Адаптер LMX: archive.lm2:793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-793)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_kuba_zip.ru.md#method-capi_f65ca532064869ff).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Исходник C: zip.h:342 (kuba_zip: zip_entry_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-342) · [Адаптер LMX: archive.lm2:793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-793)

- [`archive\zip_entry_uncomp_size`](../../docs/core_catalog/bindings/archive.lm2#L829)

  Возвращает несжатый размер текущей записи zip.

  **Результат:** несжатый размер в byte.

  **Форма вызова [`zip_entry_uncomp_size`](../../docs/core_catalog/bindings/archive.lm2#L829):**

  ```lm2
  archive\kuba_zip\zip_entry_uncomp_size(input_zip)
  ```

  **Реализация C:** [zip.c:2385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-2385)

  Источник: [zip.h:344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-344) · [Адаптер LMX: archive.lm2:793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-793) · [zip.h:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-351) · [Адаптер LMX: archive.lm2:793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-793)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_kuba_zip.ru.md#method-capi_229c88073ab9303c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Исходник C: zip.h:351 (kuba_zip: zip_entry_uncomp_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-351) · [Адаптер LMX: archive.lm2:793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-793)

- [`archive\zip_offset`](../../docs/core_catalog/bindings/archive.lm2#L651)

  Возвращает offset в stream, где находится zip-заголовок.

  **Результат:** код возврата — 0 в случае успеха, отрицательное число (< 0) в случае ошибки.

  **Форма вызова [`zip_offset`](../../docs/core_catalog/bindings/archive.lm2#L651):**

  ```lm2
  archive\kuba_zip\zip_offset(input_zip input_offset)
  ```

  **Реализация C:** [zip.c:1717](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-1717)

  Источник: [zip.h:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-228) · [Адаптер LMX: archive.lm2:642](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-642) · [zip.h:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-236) · [Адаптер LMX: archive.lm2:642](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-642)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_kuba_zip.ru.md#method-capi_9d75fc1847b88a41).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Исходник C: zip.h:236 (kuba_zip: zip_offset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-236) · [Адаптер LMX: archive.lm2:642](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-642)

<a id="example-capi_7663e78276659375"></a>
#### Пример на LMX · `unzStringFileNameCompare`

Передадим две строки C с именами `Report.xml` и `report.XML`. Выберем режим 2, чтобы не учитывать регистр букв.

```lm2
SameEntryName:
    const: first :@char
    const: second :@char
    return: int
    run:
        int:
            mode := 2
            order := archive\minizip\unzStringFileNameCompare(first second mode)
        return: order = 0
```

Функция сравнения вернёт 0. Метод распознаёт имена как совпадающие независимо от настроек платформы.

[`unzStringFileNameCompare`](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_7663e78276659375) · [Исходные данные](../../docs/core_catalog/bindings/xlsxio_minizip.help.lm2#L55) · [Проверка вызова](../../docs/core_catalog/bindings/xlsxio_minizip.help.lm2#L69)

**Практические примеры**

- [Записать ZIP через классический MiniZip](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#scenario-more_data_minizip_entry)

<a id="example-capi_f65ca532064869ff"></a>
#### Пример на LMX · `zip_entry_size`

Откроем в ZIP запись с тремя байтами `abc`. До чтения проверим, хватит ли четырёх байтов для её содержимого.

```lm2
EntryFitsBuffer:
    archiveFile :@archive\kuba_zip\struct_zip_t
    return: int
    run:
        size :ulonglong archive\kuba_zip\zip_entry_size(archiveFile)
        return: size <= 4
```

Размер после распаковки равен 3. Именно он определяет нужную ёмкость, даже если в архиве запись занимает больше места.

[`zip_entry_size`](../../docs/core_catalog/bindings/help/archives_kuba_zip.ru.md#method-capi_f65ca532064869ff) · [Исходные данные](../../docs/core_catalog/bindings/archives_kuba_zip.help.lm2#L47) · [Проверка вызова](../../docs/core_catalog/bindings/archives_kuba_zip.help.lm2#L60)

**Практические примеры**

- [Сохранить именованный файл в ZIP](../../docs/core_catalog/bindings/help/archives_kuba_zip.ru.md#scenario-more_data_kuba_zip_entry)

### Состояние архива и диагностика

| Аргументы | Назначение и использование |
| --- | --- |
| `pZip`, `file`, `zip`, `zipname` | Открытый архив, его поток или путь к файлу. Операции над текущей записью используют тот же архив, в котором она была открыта. |
| `buf`, `size`, `len` | Буфер содержимого и его размер в байтах. Для read предоставляют место для данных, для write — записываемые данные. |
| `errnum`, `err`, `mz_err`, `err_num` | Код ошибки для получения текста или очистки состояния. В gzerror errnum — место, куда записывается код последней ошибки потока. |
| `szComment`, `uSizeBuf`, `buf`, `len` | Место для комментария или дополнительного поля и допустимая длина записи. |
| `level`, `mode`, `stream`, `zipname`, `password`, `size` | Параметры потока ZIP: источник, режим открытия, уровень сжатия и пароль; size задаёт длину источника в памяти. |

- [`archive\gzerror`](../../docs/core_catalog/bindings/archive.lm2#L12170)

  То же, что и gzclose(), но gzclose_r() используется только при чтении, а gzclose_w() — только при записи или добавлении. Преимущество использования их вместо gzclose() заключается в том, что они позволяют избежать связывания кода сжатия или распаковки zlib, который не используется только при чтении или только записи соответственно. Если используется gzclose(), то код сжатия и распаковки будет включен в приложение при связывании со статической библиотекой zlib.

  **Форма вызова [`gzerror`](../../docs/core_catalog/bindings/archive.lm2#L12170):**

  ```lm2
  archive\zlib\gzerror(input_file input_errnum)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  -- см. zlib.h --

  </details>

  **Реализация C:** [gzlib.c:517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzlib.c&lang=ru#line-517)

  Источник: [gzlib.c:516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzlib.c&lang=ru#line-516) · [zlib.h:1774](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=ru#line-1774) · [Адаптер LMX: archive.lm2:12159](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-12159)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_2e5cfd16b44b5c42).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)

- [`archive\mtar_strerror`](../../docs/core_catalog/bindings/archive.lm2#L8069)

  **Форма вызова [`mtar_strerror`](../../docs/core_catalog/bindings/archive.lm2#L8069):**

  ```lm2
  archive\microtar\mtar_strerror(input_err)
  ```

  **Реализация C:** [microtar.c:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.c&lang=ru#line-140)

  Источник: [microtar.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.h&lang=ru#line-63) · [Адаптер LMX: archive.lm2:8064](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8064)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_microtar.ru.md#method-capi_e87b93434283606d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Tar](https://ru.wikipedia.org/wiki/Tar) · [Исходник C: microtar.h:63 (microtar: mtar_strerror)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.h&lang=ru#line-63) · [Адаптер LMX: archive.lm2:8064](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8064)

- [`archive\mz_zip_clear_last_error`](../../docs/core_catalog/bindings/archive.lm2#L10046)

  **Форма вызова [`mz_zip_clear_last_error`](../../docs/core_catalog/bindings/archive.lm2#L10046):**

  ```lm2
  archive\miniz\mz_zip_clear_last_error(input_pZip)
  ```

  **Реализация C:** [miniz_zip.c:4704](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-4704)

  Источник: [miniz_zip.h:258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-258) · [Адаптер LMX: archive.lm2:10041](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10041)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_099c57af46554ca3).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_zip.h:258 (miniz: mz_zip_clear_last_error)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-258) · [Адаптер LMX: archive.lm2:10041](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10041)

- [`archive\mz_zip_get_archive_size`](../../docs/core_catalog/bindings/archive.lm2#L10037)

  **Форма вызова [`mz_zip_get_archive_size`](../../docs/core_catalog/bindings/archive.lm2#L10037):**

  ```lm2
  archive\miniz\mz_zip_get_archive_size(input_pZip)
  ```

  **Реализация C:** [miniz_zip.c:4821](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-4821)

  Источник: [miniz_zip.h:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-247) · [Адаптер LMX: archive.lm2:10027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10027)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_f720f9c2ca0bc019).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_zip.h:247 (miniz: mz_zip_get_archive_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-247) · [Адаптер LMX: archive.lm2:10027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10027)

- [`archive\mz_zip_get_central_dir_size`](../../docs/core_catalog/bindings/archive.lm2#L10094)

  Текущий максимальный поддерживаемый размер: <= MZ_UINT32_MAX.

  **Форма вызова [`mz_zip_get_central_dir_size`](../../docs/core_catalog/bindings/archive.lm2#L10094):**

  ```lm2
  archive\miniz\mz_zip_get_central_dir_size(input_pZip)
  ```

  <a id="worked-capi_677316e56f9910b4"></a>
  **Пример на LMX · `mz_zip_get_central_dir_size`**

  Сравним результат `mz_zip_get_central_dir_size` с порогом 16, включая саму границу.

  ```lm2
  measured :size_t archive\miniz\mz_zip_get_central_dir_size(pZip)
  atLeast16 :int (measured >= 16)
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  **Реализация C:** [miniz_zip.c:4808](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-4808)

  Источник: [miniz_zip.h:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-289) · [Адаптер LMX: archive.lm2:10088](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10088) · [miniz_zip.h:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-290) · [Адаптер LMX: archive.lm2:10088](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10088)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_677316e56f9910b4).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_zip.h:290 (miniz: mz_zip_get_central_dir_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-290) · [Адаптер LMX: archive.lm2:10088](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10088)

- [`archive\mz_zip_get_cfile`](../../docs/core_catalog/bindings/archive.lm2#L10084)

  **Форма вызова [`mz_zip_get_cfile`](../../docs/core_catalog/bindings/archive.lm2#L10084):**

  ```lm2
  archive\miniz\mz_zip_get_cfile(input_pZip)
  ```

  **Реализация C:** [miniz_zip.c:4835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-4835)

  Источник: [miniz_zip.h:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-249) · [Адаптер LMX: archive.lm2:10079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10079)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_3df01b7b32766438).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_zip.h:249 (miniz: mz_zip_get_cfile)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-249) · [Адаптер LMX: archive.lm2:10079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10079)

- [`archive\mz_zip_get_error_string`](../../docs/core_catalog/bindings/archive.lm2#L9926)

  **Форма вызова [`mz_zip_get_error_string`](../../docs/core_catalog/bindings/archive.lm2#L9926):**

  ```lm2
  archive\miniz\mz_zip_get_error_string(input_mz_err)
  ```

  **Реализация C:** [miniz_zip.c:4722](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-4722)

  Источник: [miniz_zip.h:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-260) · [Адаптер LMX: archive.lm2:9921](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9921)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_6df54e900dd639c6).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_zip.h:260 (miniz: mz_zip_get_error_string)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-260) · [Адаптер LMX: archive.lm2:9921](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9921)

- [`archive\mz_zip_get_last_error`](../../docs/core_catalog/bindings/archive.lm2#L10051)

  **Форма вызова [`mz_zip_get_last_error`](../../docs/core_catalog/bindings/archive.lm2#L10051):**

  ```lm2
  archive\miniz\mz_zip_get_last_error(input_pZip)
  ```

  **Реализация C:** [miniz_zip.c:4709](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-4709)

  Источник: [miniz_zip.h:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-259) · [Адаптер LMX: archive.lm2:10041](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10041)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_ea8d3f33599b4797).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_zip.h:259 (miniz: mz_zip_get_last_error)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-259) · [Адаптер LMX: archive.lm2:10041](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10041)

- [`archive\mz_zip_get_mode`](../../docs/core_catalog/bindings/archive.lm2#L10066)

  ------------------- Разные утилиты

  **Форма вызова [`mz_zip_get_mode`](../../docs/core_catalog/bindings/archive.lm2#L10066):**

  ```lm2
  archive\miniz\mz_zip_get_mode(input_pZip)
  ```

  **Реализация C:** [miniz_zip.c:4673](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-4673)

  Источник: [miniz_zip.c:4671](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-4671) · [miniz_zip.h:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-241) · [Адаптер LMX: archive.lm2:10060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10060)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_c95dbd979ed5591f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_zip.h:241 (miniz: mz_zip_get_mode)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-241) · [Адаптер LMX: archive.lm2:10060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10060)

- [`archive\mz_zip_get_type`](../../docs/core_catalog/bindings/archive.lm2#L10075)

  **Форма вызова [`mz_zip_get_type`](../../docs/core_catalog/bindings/archive.lm2#L10075):**

  ```lm2
  archive\miniz\mz_zip_get_type(input_pZip)
  ```

  **Реализация C:** [miniz_zip.c:4678](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-4678)

  Источник: [miniz_zip.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-242) · [Адаптер LMX: archive.lm2:10070](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10070)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_6d359dfce558031b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_zip.h:242 (miniz: mz_zip_get_type)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-242) · [Адаптер LMX: archive.lm2:10070](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10070)

- [`archive\mz_zip_is_zip64`](../../docs/core_catalog/bindings/archive.lm2#L9993)

  Файл считается zip64, если он содержит маркер конца центрального каталога zip64 или если он содержит какие-либо field расширенной информации о файле zip64 в центральном каталоге.

  **Форма вызова [`mz_zip_is_zip64`](../../docs/core_catalog/bindings/archive.lm2#L9993):**

  ```lm2
  archive\miniz\mz_zip_is_zip64(input_pZip)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. Тот факт, что архив не в формате zip64, не обязательно означает, что в нем нет дополнительного field расширенной информации Zip64, ага.

  </details>

  **Реализация C:** [miniz_zip.c:4800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-4800)

  Источник: [miniz_zip.c:4799](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-4799) · [miniz_zip.h:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-285) · [Адаптер LMX: archive.lm2:9980](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9980)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_fc118c6b35ce121c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_zip.h:286 (miniz: mz_zip_is_zip64)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-286) · [Адаптер LMX: archive.lm2:9980](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9980)

- [`archive\mz_zip_peek_last_error`](../../docs/core_catalog/bindings/archive.lm2#L10056)

  **Форма вызова [`mz_zip_peek_last_error`](../../docs/core_catalog/bindings/archive.lm2#L10056):**

  ```lm2
  archive\miniz\mz_zip_peek_last_error(input_pZip)
  ```

  **Реализация C:** [miniz_zip.c:4696](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-4696)

  Источник: [miniz_zip.h:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-257) · [Адаптер LMX: archive.lm2:10041](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10041)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_e9df8140cd0e9383).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_zip.h:257 (miniz: mz_zip_peek_last_error)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-257) · [Адаптер LMX: archive.lm2:10041](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10041)

- [`archive\mz_zip_set_last_error`](../../docs/core_catalog/bindings/archive.lm2#L9547)

  Обратите внимание, что функция m_last_error не является thread-safe.

  **Форма вызова [`mz_zip_set_last_error`](../../docs/core_catalog/bindings/archive.lm2#L9547):**

  ```lm2
  archive\miniz\mz_zip_set_last_error(input_pZip input_err_num)
  ```

  **Реализация C:** [miniz_zip.c:4683](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-4683)

  Источник: [miniz_zip.h:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-255) · [Адаптер LMX: archive.lm2:9539](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9539) · [miniz_zip.h:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-256) · [Адаптер LMX: archive.lm2:9539](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9539)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_77f6932b6bb735b5).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_zip.h:256 (miniz: mz_zip_set_last_error)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-256) · [Адаптер LMX: archive.lm2:9539](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9539)

- [`archive\unzGetCurrentFileZStreamPos64`](../../docs/core_catalog/bindings/archive.lm2#L11520)

  Дополнение для GDAL : START

  **Форма вызова [`unzGetCurrentFileZStreamPos64`](../../docs/core_catalog/bindings/archive.lm2#L11520):**

  ```lm2
  archive\minizip\unzGetCurrentFileZStreamPos64(input_file)
  ```

  **Реализация C:** [unzip.c:1524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-1524)

  Источник: [unzip.c:1522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-1522) · [unzip.h:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=ru#line-325) · [Адаптер LMX: archive.lm2:11514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11514)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_fa8be89d24bf47e5).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)

- [`archive\unzGetGlobalComment`](../../docs/core_catalog/bindings/archive.lm2#L10939)

  Запишите информацию о ZipFile в structure *pglobal_info. Никакой подготовки конструкции не требуется, верните UNZ_OK, если проблем нет.

  **Форма вызова [`unzGetGlobalComment`](../../docs/core_catalog/bindings/archive.lm2#L10939):**

  ```lm2
  archive\minizip\unzGetGlobalComment(input_file input_szComment input_uSizeBuf)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Получите глобальную string комментария ZipFile в buffer szComment.
  uSizeBuf — размер buffer szComment.
  вернуть количество скопированных byte или error code <0

  </details>

  **Реализация C:** [unzip.c:1913](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-1913)

  Источник: [unzip.c:1908](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-1908) · [unzip.h:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=ru#line-211) · [Адаптер LMX: archive.lm2:10928](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10928)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_e1c12f37dd13b9a3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)

- [`archive\unzGetLocalExtrafield`](../../docs/core_catalog/bindings/archive.lm2#L11130)

  вернуть 1, если был достигнут конец файла, 0 в другом месте

  **Форма вызова [`unzGetLocalExtrafield`](../../docs/core_catalog/bindings/archive.lm2#L11130):**

  ```lm2
  archive\minizip\unzGetLocalExtrafield(input_file input_buf input_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Прочитать дополнительное field из текущего файла (открытого unzOpenCurrentFile). Это версия дополнительного field с локальным заголовком (иногда в версии с локальным заголовком содержится больше информации, чем в центральном заголовке).

  если buf==NULL, он возвращает размер локального дополнительного field, которое можно прочитать

  если buf!=NULL, len — размер buffer, дополнительный заголовок копируется в buf.
  return value — это количество byte, скопированных в buf, или (если <0) error code.

  </details>

  **Реализация C:** [unzip.c:1820](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-1820)

  Источник: [unzip.c:1808](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-1808) · [unzip.h:407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=ru#line-407) · [Адаптер LMX: archive.lm2:11120](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11120)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_0b2b96eeee1a3952).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)

- [`archive\unzeof`](../../docs/core_catalog/bindings/archive.lm2#L11575)

  Укажите текущую позицию в несжатых данных

  **Форма вызова [`unzeof`](../../docs/core_catalog/bindings/archive.lm2#L11575):**

  ```lm2
  archive\minizip\unzeof(input_file)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  вернуть 1, если был достигнут конец файла, 0 в другом месте

  </details>

  **Реализация C:** [unzip.c:1789](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-1789)

  Источник: [unzip.c:1786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-1786) · [unzip.h:402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=ru#line-402) · [Адаптер LMX: archive.lm2:11535](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11535)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_1ee9a514ffe55428).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)

- [`archive\unztell`](../../docs/core_catalog/bindings/archive.lm2#L11595)

  Чтение byte из текущего файла (открытого unzOpenCurrentFile), buf содержит buffer, куда необходимо скопировать данные, размером len.

  **Форма вызова [`unztell`](../../docs/core_catalog/bindings/archive.lm2#L11595):**

  ```lm2
  archive\minizip\unztell(input_file)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  вернуть количество скопированных byte, если скопированы некоторые byte, вернуть 0, если был достигнут конец файла, вернуть <0 с error code, если есть ошибка (UNZ_ERRNO для ошибки IO или ошибка zLib для ошибки распаковки)

  Укажите текущую позицию в несжатых данных

  </details>

  **Реализация C:** [unzip.c:1756](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-1756)

  Источник: [unzip.c:1753](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-1753) · [unzip.h:388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=ru#line-388) · [Адаптер LMX: archive.lm2:11588](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11588)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_77e0ca4e49272a13).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)

- [`archive\unztell64`](../../docs/core_catalog/bindings/archive.lm2#L11531)

  **Форма вызова [`unztell64`](../../docs/core_catalog/bindings/archive.lm2#L11531):**

  ```lm2
  archive\minizip\unztell64(input_file)
  ```

  **Реализация C:** [unzip.c:1770](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-1770)

  Источник: [unzip.h:401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=ru#line-401) · [Адаптер LMX: archive.lm2:11514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11514)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_3cab8238d2b9846a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)

- [`archive\zip_cstream_openwitherror`](../../docs/core_catalog/bindings/archive.lm2#L519)

  Открывает zip-архив из существующего stream FILE с уровнем сжатия, используя заданный режим. function дополнительно возвращает @param errnum — stream не будет закрыт при вызове zip_close.

  **Результат:** обработчик zip-архива или NULL при ошибке

  **Форма вызова [`zip_cstream_openwitherror`](../../docs/core_catalog/bindings/archive.lm2#L519):**

  ```lm2
  archive\kuba_zip\zip_cstream_openwitherror(input_stream input_level input_mode input_errnum)
  ```

  **Реализация C:** [zip.c:3237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-3237)

  Источник: [zip.h:662](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-662) · [Адаптер LMX: archive.lm2:504](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-504) · [zip.h:678](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-678) · [Адаптер LMX: archive.lm2:504](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-504)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_kuba_zip.ru.md#method-capi_e02077be556131c7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Исходник C: zip.h:678 (kuba_zip: zip_cstream_openwitherror)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-678) · [Адаптер LMX: archive.lm2:504](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-504)

- [`archive\zip_entries_total`](../../docs/core_catalog/bindings/archive.lm2#L771)

  Возвращает количество всех записей (файлов и каталогов) в zip-архиве.

  **Результат:** код возврата — количество записей в случае успеха, отрицательное число (< 0) в случае ошибки.

  **Фрагмент исходного примера:**

  ```c
  #endif
  }

  /* Lists archive entries in a tabular format (size, compressed, CRC, name). */
  static int list_archive(struct zip_t *zip, char *const *entries, int nentries) {
    ssize_t total = zip_entries_total(zip);
    ssize_t i;
    unsigned long long total_uncomp = 0, total_comp = 0;
    int count = 0;
    char sbuf[32];

    printf(" %-11s %-11s %-5s  %s\n", "Size", "Compressed", "CRC32", "Name");
    printf(" %-11s %-11s %-5s  %s\n", "-----------", "-----------", "--------",
  ```

  Имена файлов, архив и режим работы задаются в аргументах команды. Лицензия примера — MIT; bundled miniz retains MIT and Unlicense notices.

  **Форма вызова [`zip_entries_total`](../../docs/core_catalog/bindings/archive.lm2#L771):**

  ```lm2
  archive\kuba_zip\zip_entries_total(input_zip)
  ```

  **Реализация C:** [zip.c:2947](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-2947)

  Источник: [zip.h:505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-505) · [Адаптер LMX: archive.lm2:764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-764) · [zip.h:514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-514) · [Адаптер LMX: archive.lm2:764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-764)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_kuba_zip.ru.md#method-capi_cafd60720e1ee524).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Исходник C: zip.h:514 (kuba_zip: zip_entries_total)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-514) · [Адаптер LMX: archive.lm2:764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-764)

- [`archive\zip_is64`](../../docs/core_catalog/bindings/archive.lm2#L760)

  Определяет, имеет ли архив конец заголовков центрального каталога в формате zip64.

  **Результат:** код возврата - 1 (истина), 0 (ложь), отрицательное число (< 0) при ошибке.

  **Форма вызова [`zip_is64`](../../docs/core_catalog/bindings/archive.lm2#L760):**

  ```lm2
  archive\kuba_zip\zip_is64(input_zip)
  ```

  **Реализация C:** [zip.c:1708](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-1708)

  Источник: [zip.h:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-218) · [Адаптер LMX: archive.lm2:732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-732) · [zip.h:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-226) · [Адаптер LMX: archive.lm2:732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-732)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_kuba_zip.ru.md#method-capi_530dcb56943e3feb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Исходник C: zip.h:226 (kuba_zip: zip_is64)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-226) · [Адаптер LMX: archive.lm2:732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-732)

- [`archive\zip_open_with_password_and_error`](../../docs/core_catalog/bindings/archive.lm2#L379)

  Открывает zip-архив с паролем, дополнительно возвращая error code.

  **Результат:** обработчик zip-архива или NULL при ошибке

  **Фрагмент исходного примера:**

  ```c
    usage(argv[0]);
    return 1;
  }

  if (password) {
    zip = zip_open_with_password_and_error(outname, level, mode, password,
                                           &errnum);
  } else {
    zip = zip_openwitherror(outname, level, mode, &errnum);
  }
  if (!zip) {
    fprintf(stderr, "Error: cannot open '%s': %s\n", outname,
            zip_strerror(errnum));
  ```

  Имена файлов, архив и режим работы задаются в аргументах команды. Лицензия примера — MIT; bundled miniz retains MIT and Unlicense notices.

  **Форма вызова [`zip_open_with_password_and_error`](../../docs/core_catalog/bindings/archive.lm2#L379):**

  ```lm2
  archive\kuba_zip\zip_open_with_password_and_error(input_zipname input_level input_mode input_password input_errnum)
  ```

  **Реализация C:** [zip.c:1594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-1594)

  Источник: [zip.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-195) · [Адаптер LMX: archive.lm2:363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-363) · [zip.h:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-208) · [Адаптер LMX: archive.lm2:363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-363)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_kuba_zip.ru.md#method-capi_4c9bd5bcf68436db).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Исходник C: zip.h:208 (kuba_zip: zip_open_with_password_and_error)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-208) · [Адаптер LMX: archive.lm2:363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-363)

- [`archive\zip_openwitherror`](../../docs/core_catalog/bindings/archive.lm2#L398)

  Открывает zip-архив с заданным уровнем сжатия в заданном режиме. function дополнительно возвращает @param errnum —

  **Результат:** обработчик zip-архива или NULL при ошибке

  **Фрагмент исходного примера:**

  ```c

  if (password) {
    zip = zip_open_with_password_and_error(outname, level, mode, password,
                                           &errnum);
  } else {
    zip = zip_openwitherror(outname, level, mode, &errnum);
  }
  if (!zip) {
    fprintf(stderr, "Error: cannot open '%s': %s\n", outname,
            zip_strerror(errnum));
    return 1;
  }

  ```

  Имена файлов, архив и режим работы задаются в аргументах команды. Лицензия примера — MIT; bundled miniz retains MIT and Unlicense notices.

  **Форма вызова [`zip_openwitherror`](../../docs/core_catalog/bindings/archive.lm2#L398):**

  ```lm2
  archive\kuba_zip\zip_openwitherror(input_zipname input_level input_mode input_errnum)
  ```

  **Реализация C:** [zip.c:1487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-1487)

  Источник: [zip.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-162) · [Адаптер LMX: archive.lm2:384](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-384) · [zip.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-177) · [Адаптер LMX: archive.lm2:384](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-384)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_kuba_zip.ru.md#method-capi_91d8527519970d95).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Исходник C: zip.h:177 (kuba_zip: zip_openwitherror)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-177) · [Адаптер LMX: archive.lm2:384](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-384)

- [`archive\zip_stream_openwitherror`](../../docs/core_catalog/bindings/archive.lm2#L480)

  Открывает stream zip-архива в memory. function дополнительно возвращает @param errnum —

  **Результат:** обработчик zip-архива или NULL при ошибке

  **Форма вызова [`zip_stream_openwitherror`](../../docs/core_catalog/bindings/archive.lm2#L480):**

  ```lm2
  archive\kuba_zip\zip_stream_openwitherror(input_stream input_size input_level input_mode input_errnum)
  ```

  **Реализация C:** [zip.c:3077](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-3077)

  Источник: [zip.h:602](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-602) · [Адаптер LMX: archive.lm2:463](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-463) · [zip.h:619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-619) · [Адаптер LMX: archive.lm2:463](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-463)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_kuba_zip.ru.md#method-capi_954666ac4401e4b1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Исходник C: zip.h:619 (kuba_zip: zip_stream_openwitherror)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-619) · [Адаптер LMX: archive.lm2:463](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-463)

- [`archive\zip_strerror`](../../docs/core_catalog/bindings/archive.lm2#L289)

  Ищет string сообщения об ошибке, соответствующую номеру ошибки.

  **Результат:** string сообщения об ошибке, соответствующая errnum или NULL, если ошибка не найдена.

  **Фрагмент исходного примера:**

  ```c
  } else {
    zip = zip_openwitherror(outname, level, mode, &errnum);
  }
  if (!zip) {
    fprintf(stderr, "Error: cannot open '%s': %s\n", outname,
            zip_strerror(errnum));
    return 1;
  }

  for (i = file_start; i < argc; i++) {
    const char *fname = argv[i];

    if (zip_entry_open(zip, fname) != 0) {
  ```

  Имена файлов, архив и режим работы задаются в аргументах команды. Лицензия примера — MIT; bundled miniz retains MIT and Unlicense notices.

  **Форма вызова [`zip_strerror`](../../docs/core_catalog/bindings/archive.lm2#L289):**

  ```lm2
  archive\kuba_zip\zip_strerror(input_errnum)
  ```

  **Реализация C:** [zip.c:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-355)

  Источник: [zip.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-131) · [Адаптер LMX: archive.lm2:282](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-282) · [zip.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-137) · [Адаптер LMX: archive.lm2:282](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-282)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_kuba_zip.ru.md#method-capi_28d1d364fc475166).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Исходник C: zip.h:137 (kuba_zip: zip_strerror)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-137) · [Адаптер LMX: archive.lm2:282](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-282)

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

- [`archive\SzArEx_Extract`](../../docs/core_catalog/bindings/archive.lm2#L6381)

  SzArEx_Extract извлекает файл из архива

  **Форма вызова [`SzArEx_Extract`](../../docs/core_catalog/bindings/archive.lm2#L6381):**

  ```lm2
  archive\lzma_sdk\SzArEx_Extract(input_db input_inStream input_fileIndex input_blockIndex input_outBuffer input_outBufferSize input_offset input_outSizeProcessed input_allocMain input_allocTemp)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  outBuffer должен быть 0 перед первым вызовом для каждого нового архива.

  Извлечение cache:
  Если вам нужно распаковать более одного файла, вы можете отправить эти значения из предыдущего вызова:
  blockIndex,
  outBuffer,
  outBufferSize
  Вы можете рассматривать "*outBuffer" как cache сплошного блока. Если ваш архив надежный, это увеличит скорость распаковки.

  Если вы используете внешнюю function, вы можете объявить эти переменные cache 3 (blockIndex, outBuffer, outBufferSize) as static в этой внешней function.

  Освободите *outBuffer и установите для *outBuffer значение 0, если вы хотите очистить cache.

  </details>

  **Реализация C:** [7zArcIn.c:1603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zArcIn.c&lang=ru#line-1603)

  Источник: [7z.h:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7z.h&lang=ru#line-155) · [Адаптер LMX: archive.lm2:6360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-6360) · [7z.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7z.h&lang=ru#line-175) · [Адаптер LMX: archive.lm2:6360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-6360)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_129fb708ed963e15).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\mz_zip_add_mem_to_archive_file_in_place`](../../docs/core_catalog/bindings/archive.lm2#L8353)

  TODO: Возможно, добавить возможность оставить существующий центральный каталог на месте на случай, если дополнение закроется? Затем мы могли бы обрезать файл (чтобы старый центральный каталог был в конце), если что-то пойдет не так.

  **Форма вызова [`mz_zip_add_mem_to_archive_file_in_place`](../../docs/core_catalog/bindings/archive.lm2#L8353):**

  ```lm2
  archive\miniz\mz_zip_add_mem_to_archive_file_in_place(input_pZip_filename input_pArchive_name input_pBuf input_buf_size input_pComment input_comment_size input_level_and_flags)
  ```

  **Реализация C:** [miniz_zip.c:4525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-4525)

  Источник: [miniz_zip.h:436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-436) · [Адаптер LMX: archive.lm2:8333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8333) · [miniz_zip.h:437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-437) · [Адаптер LMX: archive.lm2:8333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8333)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_a41c31a5fb0745bc).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_zip.h:437 (miniz: mz_zip_add_mem_to_archive_file_in_place)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-437) · [Адаптер LMX: archive.lm2:8333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8333)

- [`archive\mz_zip_add_mem_to_archive_file_in_place_v2`](../../docs/core_catalog/bindings/archive.lm2#L8378)

  **Форма вызова [`mz_zip_add_mem_to_archive_file_in_place_v2`](../../docs/core_catalog/bindings/archive.lm2#L8378):**

  ```lm2
  archive\miniz\mz_zip_add_mem_to_archive_file_in_place_v2(input_pZip_filename input_pArchive_name input_pBuf input_buf_size input_pComment input_comment_size input_level_and_flags input_pErr)
  ```

  **Реализация C:** [miniz_zip.c:4530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-4530)

  Источник: [miniz_zip.h:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-438) · [Адаптер LMX: archive.lm2:8358](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8358)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_aa4632b7dca09c00).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_zip.h:438 (miniz: mz_zip_add_mem_to_archive_file_in_place_v2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-438) · [Адаптер LMX: archive.lm2:8358](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8358)

- [`archive\mz_zip_extract_archive_file_to_heap`](../../docs/core_catalog/bindings/archive.lm2#L8396)

  Возвращает NULL в случае ошибки.

  **Форма вызова [`mz_zip_extract_archive_file_to_heap`](../../docs/core_catalog/bindings/archive.lm2#L8396):**

  ```lm2
  archive\miniz\mz_zip_extract_archive_file_to_heap(input_pZip_filename input_pArchive_name input_pSize input_flags)
  ```

  **Реализация C:** [miniz_zip.c:4662](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-4662)

  Источник: [miniz_zip.h:443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-443) · [Адаптер LMX: archive.lm2:8383](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8383) · [miniz_zip.h:444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-444) · [Адаптер LMX: archive.lm2:8383](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8383)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_606d07360d716d0f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_zip.h:444 (miniz: mz_zip_extract_archive_file_to_heap)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-444) · [Адаптер LMX: archive.lm2:8383](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8383)

- [`archive\mz_zip_extract_archive_file_to_heap_v2`](../../docs/core_catalog/bindings/archive.lm2#L8328)

  **Форма вызова [`mz_zip_extract_archive_file_to_heap_v2`](../../docs/core_catalog/bindings/archive.lm2#L8328):**

  ```lm2
  archive\miniz\mz_zip_extract_archive_file_to_heap_v2(input_pZip_filename input_pArchive_name input_pComment input_pSize input_flags input_pErr)
  ```

  **Реализация C:** [miniz_zip.c:4623](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-4623)

  Источник: [miniz_zip.h:445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-445) · [Адаптер LMX: archive.lm2:8313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8313)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_8e41cdb6c3e1f423).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_zip.h:445 (miniz: mz_zip_extract_archive_file_to_heap_v2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-445) · [Адаптер LMX: archive.lm2:8313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8313)

- [`archive\zip_entries_delete`](../../docs/core_catalog/bindings/archive.lm2#L535)

  Удаляет записи zip-архива.

  **Результат:** количество удаленных записей или отрицательное число (< 0) в случае ошибки.

  **Форма вызова [`zip_entries_delete`](../../docs/core_catalog/bindings/archive.lm2#L535):**

  ```lm2
  archive\kuba_zip\zip_entries_delete(input_zip input_entries input_len)
  ```

  <a id="worked-capi_58c22a1bf46c20dd"></a>
  **Пример на LMX · `zip_entries_delete`**

  Соберём входные данные для `zip_entries_delete` в одном описании метода.

  ```lm2
  ReadZipEntriesDelete:
      zip :@archive\kuba_zip\struct_zip_t
      const: entries :@[]@char
      len :size_t
      return: native_ssize_t
      run:
          return: archive\kuba_zip\zip_entries_delete(zip entries len)
  ```

  При вызове `run` получим значение типа `native_ssize_t`. Его можно передать следующему методу с таким же типом входа.

  **Реализация C:** [zip.c:2958](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-2958)

  Источник: [zip.h:518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-518) · [Адаптер LMX: archive.lm2:524](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-524) · [zip.h:526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-526) · [Адаптер LMX: archive.lm2:524](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-524)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_kuba_zip.ru.md#method-capi_58c22a1bf46c20dd).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Исходник C: zip.h:526 (kuba_zip: zip_entries_delete)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-526) · [Адаптер LMX: archive.lm2:524](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-524)

- [`archive\zip_entries_deletebyindex`](../../docs/core_catalog/bindings/archive.lm2#L681)

  Удаляет записи zip-архива.

  **Результат:** количество удаленных записей или отрицательное число (< 0) в случае ошибки.

  **Форма вызова [`zip_entries_deletebyindex`](../../docs/core_catalog/bindings/archive.lm2#L681):**

  ```lm2
  archive\kuba_zip\zip_entries_deletebyindex(input_zip input_entries input_len)
  ```

  **Реализация C:** [zip.c:2996](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-2996)

  Источник: [zip.h:529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-529) · [Адаптер LMX: archive.lm2:670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-670) · [zip.h:537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-537) · [Адаптер LMX: archive.lm2:670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-670)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_kuba_zip.ru.md#method-capi_7310ee83d2f9a8a6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Исходник C: zip.h:537 (kuba_zip: zip_entries_deletebyindex)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-537) · [Адаптер LMX: archive.lm2:670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-670)

- [`archive\zip_extract`](../../docs/core_catalog/bindings/archive.lm2#L322)

  Извлекает файл zip-архива в каталог.

  **Результат:** код возврата — 0 в случае успеха, отрицательное число (< 0) в случае ошибки.

  **Форма вызова [`zip_extract`](../../docs/core_catalog/bindings/archive.lm2#L322):**

  ```lm2
  archive\kuba_zip\zip_extract(input_zipname input_dir input_on_extract_entry input_arg)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если on_extract_entry не NULL, callback будет вызван после успешного извлечения каждой записи zip.
  Возврат отрицательного значения из callback приведет к прерыванию и возврату ошибки. Последний argument (void *arg) является необязательным, его можно использовать для передачи данных в callback on_extract_entry.

  </details>

  **Реализация C:** [zip.c:3382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-3382)

  Источник: [zip.h:706](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-706) · [Адаптер LMX: archive.lm2:310](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-310) · [zip.h:722](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-722) · [Адаптер LMX: archive.lm2:310](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-310)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_kuba_zip.ru.md#method-capi_d77a201e748c0329).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Исходник C: zip.h:722 (kuba_zip: zip_extract)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-722) · [Адаптер LMX: archive.lm2:310](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-310)

- [`archive\zip_stream_extract`](../../docs/core_catalog/bindings/archive.lm2#L418)

  Извлекает stream zip-архива в каталог.

  **Результат:** код возврата — 0 в случае успеха, отрицательное число (< 0) в случае ошибки.

  **Форма вызова [`zip_stream_extract`](../../docs/core_catalog/bindings/archive.lm2#L418):**

  ```lm2
  archive\kuba_zip\zip_stream_extract(input_stream input_size input_dir input_on_extract input_arg)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если on_extract не NULL, callback будет вызван после успешного извлечения каждой записи zip.
  Возврат отрицательного значения из callback приведет к прерыванию и возврату ошибки. Последний argument (void *arg) является необязательным, его можно использовать для передачи данных в callback on_extract.

  </details>

  **Реализация C:** [zip.c:3039](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-3039)

  Источник: [zip.h:545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-545) · [Адаптер LMX: archive.lm2:403](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-403) · [zip.h:563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-563) · [Адаптер LMX: archive.lm2:403](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-403)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_kuba_zip.ru.md#method-capi_4fa962875eff8aa2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Исходник C: zip.h:563 (kuba_zip: zip_stream_extract)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-563) · [Адаптер LMX: archive.lm2:403](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-403)

### Открытие и завершение архива

| Аргументы | Назначение и использование |
| --- | --- |
| `pZip`, `tar`, `zip`, `zipname`, `file`, `inStream` | Открытый архив, его поток или путь к файлу. Операции над текущей записью используют тот же архив, в котором она была открыта. |
| `size`, `buf`, `pBuf`, `pMem`, `bufsize`, `len` | Буфер содержимого и его размер в байтах. Для read предоставляют место для данных, для write — записываемые данные. |
| `flags`, `level`, `password` | Формат и параметры записи: метод и уровень сжатия, флаги, режим raw/ZIP64 и параметры защиты там, где они предусмотрены операцией. |
| `pFilename`, `path`, `size`, `stream`, `pName`, `pFile`, `archive_size`, `existing_size` | Источник или назначение архива: путь, уже открытый файл либо область памяти с длиной. |
| `size_to_reserve_at_beginning`, `initial_allocation_size`, `file_start_ofs`, `file_ofs`, `ppBuf`, `pSize` | Резерв памяти и смещения задают размещение архива. При завершении heap-архива ppBuf и pSize получают готовый буфер и его размер. |
| `p`, `pzlib_filefunc_def`, `alloc`, `allocMain`, `allocTemp` | Состояние архивного API и выбранные аллокаторы или файловые callbacks. Освобождение использует тот же комплект функций, что и создание. |

- [`archive\SzArEx_Free`](../../docs/core_catalog/bindings/archive.lm2#L5747)

  **Форма вызова [`SzArEx_Free`](../../docs/core_catalog/bindings/archive.lm2#L5747):**

  ```lm2
  archive\lzma_sdk\SzArEx_Free(input_p input_alloc)
  ```

  Источник: [7z.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7z.h&lang=ru#line-136) · [Адаптер LMX: archive.lm2:5741](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-5741)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_045ea1790a6ee0bc).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\SzArEx_Init`](../../docs/core_catalog/bindings/archive.lm2#L7262)

  **Форма вызова [`SzArEx_Init`](../../docs/core_catalog/bindings/archive.lm2#L7262):**

  ```lm2
  archive\lzma_sdk\SzArEx_Init(input_p)
  ```

  Источник: [7z.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7z.h&lang=ru#line-135) · [Адаптер LMX: archive.lm2:7258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-7258)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_e593529153a14804).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\SzArEx_Open`](../../docs/core_catalog/bindings/archive.lm2#L5736)

  SzArEx_Open Ошибки: SZ_ERROR_NO_ARCHIVE SZ_ERROR_ARCHIVE SZ_ERROR_UNSUPPORTED SZ_ERROR_MEM SZ_ERROR_CRC SZ_ERROR_INPUT_EOF SZ_ERROR_FAIL

  **Форма вызова [`SzArEx_Open`](../../docs/core_catalog/bindings/archive.lm2#L5736):**

  ```lm2
  archive\lzma_sdk\SzArEx_Open(input_p input_inStream input_allocMain input_allocTemp)
  ```

  **Реализация C:** [7zArcIn.c:1593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zArcIn.c&lang=ru#line-1593)

  Источник: [7z.h:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7z.h&lang=ru#line-188) · [Адаптер LMX: archive.lm2:5724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-5724) · [7z.h:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7z.h&lang=ru#line-199) · [Адаптер LMX: archive.lm2:5724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-5724)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_095cda4e784a1bfd).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\mtar_close`](../../docs/core_catalog/bindings/archive.lm2#L8196)

  **Форма вызова [`mtar_close`](../../docs/core_catalog/bindings/archive.lm2#L8196):**

  ```lm2
  archive\microtar\mtar_close(input_tar)
  ```

  **Реализация C:** [microtar.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.c&lang=ru#line-211)

  Источник: [microtar.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.h&lang=ru#line-66) · [Адаптер LMX: archive.lm2:8191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8191)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_microtar.ru.md#method-capi_cca171f37c2023c0).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Tar](https://ru.wikipedia.org/wiki/Tar) · [Исходник C: microtar.h:66 (microtar: mtar_close)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.h&lang=ru#line-66) · [Адаптер LMX: archive.lm2:8191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8191)

- [`archive\mtar_finalize`](../../docs/core_catalog/bindings/archive.lm2#L8201)

  **Форма вызова [`mtar_finalize`](../../docs/core_catalog/bindings/archive.lm2#L8201):**

  ```lm2
  archive\microtar\mtar_finalize(input_tar)
  ```

  **Реализация C:** [microtar.c:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.c&lang=ru#line-373)

  Источник: [microtar.h:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.h&lang=ru#line-79) · [Адаптер LMX: archive.lm2:8191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8191)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_microtar.ru.md#method-capi_111876a16fbcacac).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Tar](https://ru.wikipedia.org/wiki/Tar) · [Исходник C: microtar.h:79 (microtar: mtar_finalize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.h&lang=ru#line-79) · [Адаптер LMX: archive.lm2:8191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8191)

- [`archive\mtar_open`](../../docs/core_catalog/bindings/archive.lm2#L8094)

  **Форма вызова [`mtar_open`](../../docs/core_catalog/bindings/archive.lm2#L8094):**

  ```lm2
  archive\microtar\mtar_open(input_tar input_filename input_mode)
  ```

  **Реализация C:** [microtar.c:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.c&lang=ru#line-177)

  Источник: [microtar.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.h&lang=ru#line-65) · [Адаптер LMX: archive.lm2:8086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8086)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_microtar.ru.md#method-capi_0ee291788cf66b28).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Tar](https://ru.wikipedia.org/wiki/Tar) · [Исходник C: microtar.h:65 (microtar: mtar_open)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.h&lang=ru#line-65) · [Адаптер LMX: archive.lm2:8086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8086)

  <a id="scenario-more_systems_tar_member"></a>
  **Записать именованный файл в TAR и найти его**

  Создадим TAR с файлом notes.txt и строкой «milk, bread». Завершение архива записывает конечные пустые блоки формата.

  ```lm3
  include: "../bindings/archive.lm2"
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/systems_microtar.lm2"

  MoreSystemsTarMember:
      return: int
      run:
          tar :archive\microtar\mtar_t
          header :archive\microtar\mtar_header_t
          text :[]char "milk, bread"
          restored :[12]char
          Standard\memset(@restored[0] 0 12)
          Standard\assert(archive\microtar\mtar_open(@tar "notes.tar" "w") = MicrotarNative\MTAR_ESUCCESS())
          Standard\assert(archive\microtar\mtar_write_file_header(@tar "notes.txt" 11) = MicrotarNative\MTAR_ESUCCESS())
          Standard\assert(archive\microtar\mtar_write_data(@tar @text[0] 11) = MicrotarNative\MTAR_ESUCCESS())
          Standard\assert(archive\microtar\mtar_finalize(@tar) = MicrotarNative\MTAR_ESUCCESS())
          Standard\assert(archive\microtar\mtar_close(@tar) = MicrotarNative\MTAR_ESUCCESS())
          Standard\assert(archive\microtar\mtar_open(@tar "notes.tar" "r") = MicrotarNative\MTAR_ESUCCESS())
          Standard\assert(archive\microtar\mtar_find(@tar "notes.txt" @header) = MicrotarNative\MTAR_ESUCCESS())
          Standard\assert(header\size = 11)
          Standard\assert(archive\microtar\mtar_read_data(@tar @restored[0] 11) = MicrotarNative\MTAR_ESUCCESS())
          Standard\assert(Standard\strcmp(@restored[0] @text[0]) = 0)
          Standard\assert(archive\microtar\mtar_close(@tar) = MicrotarNative\MTAR_ESUCCESS())
          Standard\assert(Standard\remove("notes.tar") = 0)
          Standard\puts("TAR: notes.txt contains 11 bytes")
          return: 0
  ```

  Поиск по имени возвращает правильную длину; чтение восстанавливает все 11 байтов. Закроем архив и удалим временный файл.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_tar_member.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_tar_member.lm3&lang=ru&ref=main#line-1)

- [`archive\mtar_rewind`](../../docs/core_catalog/bindings/archive.lm2#L8211)

  **Форма вызова [`mtar_rewind`](../../docs/core_catalog/bindings/archive.lm2#L8211):**

  ```lm2
  archive\microtar\mtar_rewind(input_tar)
  ```

  **Реализация C:** [microtar.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.c&lang=ru#line-223)

  Источник: [microtar.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.h&lang=ru#line-69) · [Адаптер LMX: archive.lm2:8191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8191)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_microtar.ru.md#method-capi_06b4c6c00e0ad7a1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Tar](https://ru.wikipedia.org/wiki/Tar) · [Исходник C: microtar.h:69 (microtar: mtar_rewind)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.h&lang=ru#line-69) · [Адаптер LMX: archive.lm2:8191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8191)

- [`archive\mtar_seek`](../../docs/core_catalog/bindings/archive.lm2#L8186)

  **Форма вызова [`mtar_seek`](../../docs/core_catalog/bindings/archive.lm2#L8186):**

  ```lm2
  archive\microtar\mtar_seek(input_tar input_pos)
  ```

  **Реализация C:** [microtar.c:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.c&lang=ru#line-216)

  Источник: [microtar.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.h&lang=ru#line-68) · [Адаптер LMX: archive.lm2:8179](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8179)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_microtar.ru.md#method-capi_a978d58cd6b21922).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Tar](https://ru.wikipedia.org/wiki/Tar) · [Исходник C: microtar.h:68 (microtar: mtar_seek)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.h&lang=ru#line-68) · [Адаптер LMX: archive.lm2:8179](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8179)

- [`archive\mz_zip_end`](../../docs/core_catalog/bindings/archive.lm2#L9986)

  Универсальная завершающая function — вызывает либо mz_zip_reader_end(), либо mz_zip_writer_end().

  **Форма вызова [`mz_zip_end`](../../docs/core_catalog/bindings/archive.lm2#L9986):**

  ```lm2
  archive\miniz\mz_zip_end(input_pZip)
  ```

  **Реализация C:** [miniz_zip.c:4876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-4876)

  Источник: [miniz_zip.h:352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-352) · [Адаптер LMX: archive.lm2:9980](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9980) · [miniz_zip.h:353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-353) · [Адаптер LMX: archive.lm2:9980](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9980)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_21edc3a5dfdb25e9).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_zip.h:353 (miniz: mz_zip_end)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-353) · [Адаптер LMX: archive.lm2:9980](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9980)

- [`archive\mz_zip_read_archive_data`](../../docs/core_catalog/bindings/archive.lm2#L9350)

  Считывает n byte необработанных архивных данных, начиная со offset файла file_ofs до pBuf.

  **Форма вызова [`mz_zip_read_archive_data`](../../docs/core_catalog/bindings/archive.lm2#L9350):**

  ```lm2
  archive\miniz\mz_zip_read_archive_data(input_pZip input_file_ofs input_pBuf input_n)
  ```

  **Реализация C:** [miniz_zip.c:4842](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-4842)

  Источник: [miniz_zip.h:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-251) · [Адаптер LMX: archive.lm2:9338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9338) · [miniz_zip.h:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-252) · [Адаптер LMX: archive.lm2:9338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9338)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_cfe6ba38ba6a2fd1).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_zip.h:252 (miniz: mz_zip_read_archive_data)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-252) · [Адаптер LMX: archive.lm2:9338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9338)

- [`archive\mz_zip_reader_end`](../../docs/core_catalog/bindings/archive.lm2#L10000)

  Завершает чтение архива, освобождает все выделения и закрывает входной файл архива, если использовался mz_zip_reader_init_file().

  **Форма вызова [`mz_zip_reader_end`](../../docs/core_catalog/bindings/archive.lm2#L10000):**

  ```lm2
  archive\miniz\mz_zip_reader_end(input_pZip)
  ```

  **Реализация C:** [miniz_zip.c:1012](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-1012)

  Источник: [miniz_zip.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-232) · [Адаптер LMX: archive.lm2:9980](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9980) · [miniz_zip.h:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-233) · [Адаптер LMX: archive.lm2:9980](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9980)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_df964912ef8e0cf4).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_zip.h:233 (miniz: mz_zip_reader_end)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-233) · [Адаптер LMX: archive.lm2:9980](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9980)

- [`archive\mz_zip_reader_init`](../../docs/core_catalog/bindings/archive.lm2#L9333)

  Эти function читают и проверяют центральный каталог архива.

  **Форма вызова [`mz_zip_reader_init`](../../docs/core_catalog/bindings/archive.lm2#L9333):**

  ```lm2
  archive\miniz\mz_zip_reader_init(input_pZip input_size input_flags)
  ```

  **Реализация C:** [miniz_zip.c:1016](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-1016)

  Источник: [miniz_zip.h:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-214) · [Адаптер LMX: archive.lm2:9322](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9322) · [miniz_zip.h:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-215) · [Адаптер LMX: archive.lm2:9322](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9322)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_e4c7bf92a2047e04).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_zip.h:215 (miniz: mz_zip_reader_init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-215) · [Адаптер LMX: archive.lm2:9322](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9322)

- [`archive\mz_zip_reader_init_cfile`](../../docs/core_catalog/bindings/archive.lm2#L9580)

  FILE не будет закрыт при вызове mz_zip_reader_end().

  **Форма вызова [`mz_zip_reader_init_cfile`](../../docs/core_catalog/bindings/archive.lm2#L9580):**

  ```lm2
  archive\miniz\mz_zip_reader_init_cfile(input_pZip input_pFile input_archive_size input_flags)
  ```

  **Реализация C:** [miniz_zip.c:1151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-1151)

  Источник: [miniz_zip.h:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-228) · [Адаптер LMX: archive.lm2:9566](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9566) · [miniz_zip.h:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-229) · [Адаптер LMX: archive.lm2:9566](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9566)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_7636df47a151009c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_zip.h:229 (miniz: mz_zip_reader_init_cfile)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-229) · [Адаптер LMX: archive.lm2:9566](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9566)

- [`archive\mz_zip_reader_init_file`](../../docs/core_catalog/bindings/archive.lm2#L9072)

  actual_archive_size — это истинный общий размер архива, который может быть меньше фактического размера файла на диске. Если ноль, весь файл рассматривается как архив.

  **Форма вызова [`mz_zip_reader_init_file`](../../docs/core_catalog/bindings/archive.lm2#L9072):**

  ```lm2
  archive\miniz\mz_zip_reader_init_file(input_pZip input_pFilename input_flags)
  ```

  **Реализация C:** [miniz_zip.c:1092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-1092)

  Источник: [miniz_zip.h:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-222) · [Адаптер LMX: archive.lm2:9060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9060) · [miniz_zip.h:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-223) · [Адаптер LMX: archive.lm2:9060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9060)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_3d02419a21deb369).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_zip.h:223 (miniz: mz_zip_reader_init_file)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-223) · [Адаптер LMX: archive.lm2:9060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9060)

- [`archive\mz_zip_reader_init_file_v2`](../../docs/core_catalog/bindings/archive.lm2#L9120)

  **Форма вызова [`mz_zip_reader_init_file_v2`](../../docs/core_catalog/bindings/archive.lm2#L9120):**

  ```lm2
  archive\miniz\mz_zip_reader_init_file_v2(input_pZip input_pFilename input_flags input_file_start_ofs input_archive_size)
  ```

  **Реализация C:** [miniz_zip.c:1097](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-1097)

  Источник: [miniz_zip.h:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-224) · [Адаптер LMX: archive.lm2:9107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9107)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_0fa82d35d7c05e01).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_zip.h:224 (miniz: mz_zip_reader_init_file_v2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-224) · [Адаптер LMX: archive.lm2:9107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9107)

- [`archive\mz_zip_reader_init_mem`](../../docs/core_catalog/bindings/archive.lm2#L9250)

  **Форма вызова [`mz_zip_reader_init_mem`](../../docs/core_catalog/bindings/archive.lm2#L9250):**

  ```lm2
  archive\miniz\mz_zip_reader_init_mem(input_pZip input_pMem input_size input_flags)
  ```

  **Реализация C:** [miniz_zip.c:1044](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-1044)

  Источник: [miniz_zip.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-217) · [Адаптер LMX: archive.lm2:9238](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9238)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_292fc6aa020da570).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_zip.h:217 (miniz: mz_zip_reader_init_mem)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-217) · [Адаптер LMX: archive.lm2:9238](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9238)

- [`archive\mz_zip_reader_locate_file`](../../docs/core_catalog/bindings/archive.lm2#L8859)

  Возвращает -1, если файл не найден.

  **Форма вызова [`mz_zip_reader_locate_file`](../../docs/core_catalog/bindings/archive.lm2#L8859):**

  ```lm2
  archive\miniz\mz_zip_reader_locate_file(input_pZip input_pName input_pComment input_flags)
  ```

  **Реализация C:** [miniz_zip.c:1470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-1470)

  Источник: [miniz_zip.h:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-277) · [Адаптер LMX: archive.lm2:8848](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8848) · [miniz_zip.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-278) · [Адаптер LMX: archive.lm2:8848](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8848)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_84c7483c28731ef1).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_zip.h:278 (miniz: mz_zip_reader_locate_file)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-278) · [Адаптер LMX: archive.lm2:8848](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8848)

- [`archive\mz_zip_reader_locate_file_v2`](../../docs/core_catalog/bindings/archive.lm2#L8876)

  **Форма вызова [`mz_zip_reader_locate_file_v2`](../../docs/core_catalog/bindings/archive.lm2#L8876):**

  ```lm2
  archive\miniz\mz_zip_reader_locate_file_v2(input_pZip input_pName input_pComment input_flags input_file_index)
  ```

  **Реализация C:** [miniz_zip.c:1479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-1479)

  Источник: [miniz_zip.h:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-279) · [Адаптер LMX: archive.lm2:8864](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8864)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_f4f78a04726e62a3).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_zip.h:279 (miniz: mz_zip_reader_locate_file_v2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-279) · [Адаптер LMX: archive.lm2:8864](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8864)

- [`archive\mz_zip_writer_end`](../../docs/core_catalog/bindings/archive.lm2#L10007)

  Обратите внимание, что для того, чтобы архив был действительным, он *должен* быть финализирован перед завершением (эта function не сделает это за вас).

  **Форма вызова [`mz_zip_writer_end`](../../docs/core_catalog/bindings/archive.lm2#L10007):**

  ```lm2
  archive\miniz\mz_zip_writer_end(input_pZip)
  ```

  **Реализация C:** [miniz_zip.c:4519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-4519)

  Источник: [miniz_zip.h:428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-428) · [Адаптер LMX: archive.lm2:9980](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9980) · [miniz_zip.h:429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-429) · [Адаптер LMX: archive.lm2:9980](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9980)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_20b479f72a9b9e72).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_zip.h:429 (miniz: mz_zip_writer_end)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-429) · [Адаптер LMX: archive.lm2:9980](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9980)

- [`archive\mz_zip_writer_finalize_archive`](../../docs/core_catalog/bindings/archive.lm2#L10013)

  Архив должен быть финализирован вручную путем вызова этой function, чтобы он был действительным.

  **Форма вызова [`mz_zip_writer_finalize_archive`](../../docs/core_catalog/bindings/archive.lm2#L10013):**

  ```lm2
  archive\miniz\mz_zip_writer_finalize_archive(input_pZip)
  ```

  **Реализация C:** [miniz_zip.c:4406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-4406)

  Источник: [miniz_zip.h:420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-420) · [Адаптер LMX: archive.lm2:9980](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9980) · [miniz_zip.h:421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-421) · [Адаптер LMX: archive.lm2:9980](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9980)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_70e24b1555acbb44).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_zip.h:421 (miniz: mz_zip_writer_finalize_archive)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-421) · [Адаптер LMX: archive.lm2:9980](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9980)

- [`archive\mz_zip_writer_finalize_heap_archive`](../../docs/core_catalog/bindings/archive.lm2#L9611)

  Блок heap будет выделен с использованием callback alloc/realloc mz_zip_archive.

  **Форма вызова [`mz_zip_writer_finalize_heap_archive`](../../docs/core_catalog/bindings/archive.lm2#L9611):**

  ```lm2
  archive\miniz\mz_zip_writer_finalize_heap_archive(input_pZip input_ppBuf input_pSize)
  ```

  **Реализация C:** [miniz_zip.c:4494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-4494)

  Источник: [miniz_zip.h:424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-424) · [Адаптер LMX: archive.lm2:9601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9601) · [miniz_zip.h:425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-425) · [Адаптер LMX: archive.lm2:9601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9601)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_9aa063607a9573ca).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_zip.h:425 (miniz: mz_zip_writer_finalize_heap_archive)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-425) · [Адаптер LMX: archive.lm2:9601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9601)

- [`archive\mz_zip_writer_init`](../../docs/core_catalog/bindings/archive.lm2#L9304)

  Вывод является потоковым, т. е. file_ofs в mz_file_write_func всегда увеличивается только на n.

  **Форма вызова [`mz_zip_writer_init`](../../docs/core_catalog/bindings/archive.lm2#L9304):**

  ```lm2
  archive\miniz\mz_zip_writer_init(input_pZip input_existing_size)
  ```

  **Реализация C:** [miniz_zip.c:2859](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-2859)

  Источник: [miniz_zip.h:361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-361) · [Адаптер LMX: archive.lm2:9296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9296) · [miniz_zip.h:362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-362) · [Адаптер LMX: archive.lm2:9296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9296)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_5d3c30f1d34ec896).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_zip.h:362 (miniz: mz_zip_writer_init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-362) · [Адаптер LMX: archive.lm2:9296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9296)

- [`archive\mz_zip_writer_init_cfile`](../../docs/core_catalog/bindings/archive.lm2#L9561)

  **Форма вызова [`mz_zip_writer_init_cfile`](../../docs/core_catalog/bindings/archive.lm2#L9561):**

  ```lm2
  archive\miniz\mz_zip_writer_init_cfile(input_pZip input_pFile input_flags)
  ```

  **Реализация C:** [miniz_zip.c:2966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-2966)

  Источник: [miniz_zip.h:371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-371) · [Адаптер LMX: archive.lm2:9552](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9552)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_d3f3879afaa98d9e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_zip.h:371 (miniz: mz_zip_writer_init_cfile)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-371) · [Адаптер LMX: archive.lm2:9552](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9552)

- [`archive\mz_zip_writer_init_file`](../../docs/core_catalog/bindings/archive.lm2#L9086)

  **Форма вызова [`mz_zip_writer_init_file`](../../docs/core_catalog/bindings/archive.lm2#L9086):**

  ```lm2
  archive\miniz\mz_zip_writer_init_file(input_pZip input_pFilename input_size_to_reserve_at_beginning)
  ```

  **Реализация C:** [miniz_zip.c:2914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-2914)

  Источник: [miniz_zip.h:369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-369) · [Адаптер LMX: archive.lm2:9077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9077)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_67c431d4531c4df0).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_zip.h:369 (miniz: mz_zip_writer_init_file)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-369) · [Адаптер LMX: archive.lm2:9077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9077)

- [`archive\mz_zip_writer_init_file_v2`](../../docs/core_catalog/bindings/archive.lm2#L9102)

  **Форма вызова [`mz_zip_writer_init_file_v2`](../../docs/core_catalog/bindings/archive.lm2#L9102):**

  ```lm2
  archive\miniz\mz_zip_writer_init_file_v2(input_pZip input_pFilename input_size_to_reserve_at_beginning input_flags)
  ```

  **Реализация C:** [miniz_zip.c:2919](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-2919)

  Источник: [miniz_zip.h:370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-370) · [Адаптер LMX: archive.lm2:9091](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9091)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_99d878f08204a54f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_zip.h:370 (miniz: mz_zip_writer_init_file_v2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-370) · [Адаптер LMX: archive.lm2:9091](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9091)

- [`archive\mz_zip_writer_init_from_reader`](../../docs/core_catalog/bindings/archive.lm2#L8804)

  архив завершен, центральный каталог файла будет удален.

  **Форма вызова [`mz_zip_writer_init_from_reader`](../../docs/core_catalog/bindings/archive.lm2#L8804):**

  ```lm2
  archive\miniz\mz_zip_writer_init_from_reader(input_pZip input_pFilename)
  ```

  **Реализация C:** [miniz_zip.c:3075](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-3075)

  Источник: [miniz_zip.h:379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-379) · [Адаптер LMX: archive.lm2:8796](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8796) · [miniz_zip.h:380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-380) · [Адаптер LMX: archive.lm2:8796](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8796)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_d5809562365996a8).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_zip.h:380 (miniz: mz_zip_writer_init_from_reader)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-380) · [Адаптер LMX: archive.lm2:8796](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8796)

- [`archive\mz_zip_writer_init_from_reader_v2`](../../docs/core_catalog/bindings/archive.lm2#L9041)

  **Форма вызова [`mz_zip_writer_init_from_reader_v2`](../../docs/core_catalog/bindings/archive.lm2#L9041):**

  ```lm2
  archive\miniz\mz_zip_writer_init_from_reader_v2(input_pZip input_pFilename input_flags)
  ```

  **Реализация C:** [miniz_zip.c:2987](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-2987)

  Источник: [miniz_zip.h:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-381) · [Адаптер LMX: archive.lm2:9032](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9032)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_f3820213b9243617).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_zip.h:381 (miniz: mz_zip_writer_init_from_reader_v2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-381) · [Адаптер LMX: archive.lm2:9032](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9032)

- [`archive\mz_zip_writer_init_heap`](../../docs/core_catalog/bindings/archive.lm2#L9624)

  **Форма вызова [`mz_zip_writer_init_heap`](../../docs/core_catalog/bindings/archive.lm2#L9624):**

  ```lm2
  archive\miniz\mz_zip_writer_init_heap(input_pZip input_size_to_reserve_at_beginning input_initial_allocation_size)
  ```

  **Реализация C:** [miniz_zip.c:2892](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-2892)

  Источник: [miniz_zip.h:365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-365) · [Адаптер LMX: archive.lm2:9616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9616)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_ea7a21b05a1a8db5).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_zip.h:365 (miniz: mz_zip_writer_init_heap)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-365) · [Адаптер LMX: archive.lm2:9616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9616)

- [`archive\mz_zip_writer_init_heap_v2`](../../docs/core_catalog/bindings/archive.lm2#L9639)

  **Форма вызова [`mz_zip_writer_init_heap_v2`](../../docs/core_catalog/bindings/archive.lm2#L9639):**

  ```lm2
  archive\miniz\mz_zip_writer_init_heap_v2(input_pZip input_size_to_reserve_at_beginning input_initial_allocation_size input_flags)
  ```

  **Реализация C:** [miniz_zip.c:2864](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-2864)

  Источник: [miniz_zip.h:366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-366) · [Адаптер LMX: archive.lm2:9629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9629)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_d44c78959e5cd605).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_zip.h:366 (miniz: mz_zip_writer_init_heap_v2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-366) · [Адаптер LMX: archive.lm2:9629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9629)

- [`archive\mz_zip_writer_init_v2`](../../docs/core_catalog/bindings/archive.lm2#L9318)

  **Форма вызова [`mz_zip_writer_init_v2`](../../docs/core_catalog/bindings/archive.lm2#L9318):**

  ```lm2
  archive\miniz\mz_zip_writer_init_v2(input_pZip input_existing_size input_flags)
  ```

  **Реализация C:** [miniz_zip.c:2810](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-2810)

  Источник: [miniz_zip.h:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-363) · [Адаптер LMX: archive.lm2:9309](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9309)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_db91236935cc660b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_zip.h:363 (miniz: mz_zip_writer_init_v2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-363) · [Адаптер LMX: archive.lm2:9309](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9309)

- [`archive\mz_zip_zero_struct`](../../docs/core_catalog/bindings/archive.lm2#L10103)

  Важно: это необходимо сделать перед передачей структуры в любую function mz_zip.

  **Форма вызова [`mz_zip_zero_struct`](../../docs/core_catalog/bindings/archive.lm2#L10103):**

  ```lm2
  archive\miniz\mz_zip_zero_struct(input_pZip)
  ```

  **Реализация C:** [miniz_zip.c:959](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-959)

  Источник: [miniz_zip.h:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-238) · [Адаптер LMX: archive.lm2:10098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10098) · [miniz_zip.h:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-239) · [Адаптер LMX: archive.lm2:10098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10098)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_0719b95f14a76238).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_zip.h:239 (miniz: mz_zip_zero_struct)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-239) · [Адаптер LMX: archive.lm2:10098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10098)

- [`archive\unzClose`](../../docs/core_catalog/bindings/archive.lm2#L11542)

  Откройте Zip-файл, например unz64Open, но предоставьте набор файлов низкого уровня API для чтения/записи zip-файла (см. ioapi.h).

  **Форма вызова [`unzClose`](../../docs/core_catalog/bindings/archive.lm2#L11542):**

  ```lm2
  archive\minizip\unzClose(input_file)
  ```

  <a id="worked-capi_e62997b436c6391e"></a>
  **Пример на LMX · `unzClose`**

  Сверим ответ `unzClose` с контрольным значением `expected` того же типа.

  ```lm2
  int: observed := archive\minizip\unzClose(file), matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Закройте ZipFile, открытый с помощью unzOpen.
  Если внутри .Zip есть файлы, открытые с помощью unzOpenCurrentFile (см. ниже), эти файлы необходимо закрыть с помощью unzCloseCurrentFile перед вызовом unzClose.
  верните UNZ_OK, если проблем нет.

  </details>

  **Реализация C:** [unzip.c:668](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-668)

  Источник: [unzip.c:663](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-663) · [unzip.h:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=ru#line-194) · [Адаптер LMX: archive.lm2:11535](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11535)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_e62997b436c6391e).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)

- [`archive\unzOpen`](../../docs/core_catalog/bindings/archive.lm2#L10641)

  Сравните два имени файла (fileName1,fileName2). Если iCaseSensitivity = 1, comparison чувствителен к регистру (например, strcmp) Если iCaseSensitivity = 2, comparison не чувствителен к регистру (например, strcmpi или strcasecmp) Если iCaseSensitivity = 0, чувствительность к регистру используется по умолчанию в вашей операционной системе (например, 1 в Unix, 2 в Windows)

  **Форма вызова [`unzOpen`](../../docs/core_catalog/bindings/archive.lm2#L10641):**

  ```lm2
  archive\minizip\unzOpen(input_path)
  ```

  **Реализация C:** [unzip.c:655](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-655)

  Источник: [unzip.h:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=ru#line-157) · [Адаптер LMX: archive.lm2:10633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10633) · [unzip.h:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=ru#line-167) · [Адаптер LMX: archive.lm2:10633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10633)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_7ffb05db4a74ddd6).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)

- [`archive\unzOpen2`](../../docs/core_catalog/bindings/archive.lm2#L10734)

  Откройте ZIP-файл. путь содержит полное имя пути (например, на компьютере Windows XP "c:\\zlib\\zlib113.zip" или на компьютере Unix "zlib/zlib113.zip".

  **Форма вызова [`unzOpen2`](../../docs/core_catalog/bindings/archive.lm2#L10734):**

  ```lm2
  archive\minizip\unzOpen2(input_path input_pzlib_filefunc_def)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Откройте ZIP-файл. путь содержит полное имя пути (например, на компьютере Windows XP "c:\\zlib\\zlib113.zip" или на компьютере Unix "zlib/zlib113.zip". Если zip-файл не может быть открыт (файл не существует или недействителен), return value является NULL. В противном случае return value является handle unzFile, который можно использовать с другой function этот пакет распаковки "64" принимает константный pointer void*, поскольку путь — это просто значение, передаваемое callback open64_file_func. В Windows, если UNICODE определен с использованием fill_fopen64_filefunc, путь представляет собой pointer на широкую string в Юникоде (LPCTSTR). LPCWSTR), поэтому const char* не описывает реальность

  </details>

  **Реализация C:** [unzip.c:628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-628)

  Источник: [unzip.h:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=ru#line-169) · [Адаптер LMX: archive.lm2:10724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10724) · [unzip.h:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=ru#line-185) · [Адаптер LMX: archive.lm2:10724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10724)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_26f05af6945b412b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)

- [`archive\unzOpen2_64`](../../docs/core_catalog/bindings/archive.lm2#L10803)

  Откройте zip-файл, например unzOpen, но предоставьте набор файлов низкого уровня API для чтения/записи zip-файла (см. ioapi.h).

  **Форма вызова [`unzOpen2_64`](../../docs/core_catalog/bindings/archive.lm2#L10803):**

  ```lm2
  archive\minizip\unzOpen2_64(input_path input_pzlib_filefunc_def)
  ```

  **Реализация C:** [unzip.c:640](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-640)

  Источник: [unzip.h:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=ru#line-187) · [Адаптер LMX: archive.lm2:10793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10793) · [unzip.h:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=ru#line-192) · [Адаптер LMX: archive.lm2:10793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10793)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_0cef6383b6d85974).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)

- [`archive\unzOpen64`](../../docs/core_catalog/bindings/archive.lm2#L10652)

  **Форма вызова [`unzOpen64`](../../docs/core_catalog/bindings/archive.lm2#L10652):**

  ```lm2
  archive\minizip\unzOpen64(input_path)
  ```

  **Реализация C:** [unzip.c:659](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-659)

  Источник: [unzip.h:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=ru#line-168) · [Адаптер LMX: archive.lm2:10646](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10646)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_df6cfdd7f86c6f30).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)

- [`archive\unzRepair`](../../docs/core_catalog/bindings/archive.lm2#L10668)

  Восстановить файл ZIP (отсутствует центральный каталог)

  **Форма вызова [`unzRepair`](../../docs/core_catalog/bindings/archive.lm2#L10668):**

  ```lm2
  archive\minizip\unzRepair(input_file input_fileOut input_fileOutTmp input_nRecovered input_bytesRecovered)
  ```

  **Реализация C:** [mztools.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fmztools.c&lang=ru#line-33)

  Источник: [mztools.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fmztools.h&lang=ru#line-20) · [Адаптер LMX: archive.lm2:10657](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10657) · [mztools.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fmztools.h&lang=ru#line-25) · [Адаптер LMX: archive.lm2:10657](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10657)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_8eee807b56a7a573).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)

- [`archive\zip_close`](../../docs/core_catalog/bindings/archive.lm2#L838)

  Закрывает zip-архив, освобождает ресурсы — всегда финализируйте.

  **Фрагмент исходного примера:**

  ```c
  for (i = file_start; i < argc; i++) {
    const char *fname = argv[i];

    if (zip_entry_open(zip, fname) != 0) {
      fprintf(stderr, "Error: cannot create entry '%s'\n", fname);
      zip_close(zip);
      return 1;
    }
    if (zip_entry_fwrite(zip, fname) != 0) {
      fprintf(stderr, "Error: cannot write '%s'\n", fname);
      zip_entry_close(zip);
      zip_close(zip);
      return 1;
  ```

  Имена файлов, архив и режим работы задаются в аргументах команды. Лицензия примера — MIT; bundled miniz retains MIT and Unlicense notices.

  **Форма вызова [`zip_close`](../../docs/core_catalog/bindings/archive.lm2#L838):**

  ```lm2
  archive\kuba_zip\zip_close(input_zip)
  ```

  **Реализация C:** [zip.c:1685](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-1685)

  Источник: [zip.h:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-211) · [Адаптер LMX: archive.lm2:833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-833) · [zip.h:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-216) · [Адаптер LMX: archive.lm2:833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-833)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_kuba_zip.ru.md#method-capi_8ac385023df4bdf0).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Исходник C: zip.h:216 (kuba_zip: zip_close)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-216) · [Адаптер LMX: archive.lm2:833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-833)

- [`archive\zip_create`](../../docs/core_catalog/bindings/archive.lm2#L305)

  Создает новый архив и помещает файлы в один zip-архив.

  **Результат:** код возврата — 0 в случае успеха, отрицательное число (< 0) в случае ошибки.

  **Форма вызова [`zip_create`](../../docs/core_catalog/bindings/archive.lm2#L305):**

  ```lm2
  archive\kuba_zip\zip_create(input_zipname input_filenames input_len)
  ```

  **Реализация C:** [zip.c:3333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-3333)

  Источник: [zip.h:690](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-690) · [Адаптер LMX: archive.lm2:294](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-294) · [zip.h:699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-699) · [Адаптер LMX: archive.lm2:294](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-294)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_kuba_zip.ru.md#method-capi_cd79a07b71af3108).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Исходник C: zip.h:699 (kuba_zip: zip_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-699) · [Адаптер LMX: archive.lm2:294](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-294)

- [`archive\zip_cstream_close`](../../docs/core_catalog/bindings/archive.lm2#L844)

  Закрывает zip-архив, освобождает ресурсы — всегда финализируйте. Эта function является псевдонимом function zip_close.

  **Форма вызова [`zip_cstream_close`](../../docs/core_catalog/bindings/archive.lm2#L844):**

  ```lm2
  archive\kuba_zip\zip_cstream_close(input_zip)
  ```

  **Реализация C:** [zip.c:3327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-3327)

  Источник: [zip.h:680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-680) · [Адаптер LMX: archive.lm2:833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-833) · [zip.h:686](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-686) · [Адаптер LMX: archive.lm2:833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-833)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_kuba_zip.ru.md#method-capi_51d14c89a1023d41).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Исходник C: zip.h:686 (kuba_zip: zip_cstream_close)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-686) · [Адаптер LMX: archive.lm2:833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-833)

- [`archive\zip_cstream_open`](../../docs/core_catalog/bindings/archive.lm2#L499)

  Открывает zip-архив из существующего stream FILE с уровнем сжатия, используя заданный режим. stream не закроется при вызове zip_close.

  **Результат:** обработчик zip-архива или NULL при ошибке

  **Форма вызова [`zip_cstream_open`](../../docs/core_catalog/bindings/archive.lm2#L499):**

  ```lm2
  archive\kuba_zip\zip_cstream_open(input_stream input_level input_mode)
  ```

  **Реализация C:** [zip.c:3232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-3232)

  Источник: [zip.h:645](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-645) · [Адаптер LMX: archive.lm2:485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-485) · [zip.h:659](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-659) · [Адаптер LMX: archive.lm2:485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-485)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_kuba_zip.ru.md#method-capi_605708a1f79615e9).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Исходник C: zip.h:659 (kuba_zip: zip_cstream_open)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-659) · [Адаптер LMX: archive.lm2:485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-485)

- [`archive\zip_open`](../../docs/core_catalog/bindings/archive.lm2#L339)

  Открывает zip-архив с заданным уровнем сжатия в заданном режиме.

  **Результат:** обработчик zip-архива или NULL при ошибке

  **Фрагмент исходного примера:**

  ```c
  char **entry_filters = (nentries > 0) ? &argv[entry_start] : NULL;

  if (password) {
    zip = zip_open_with_password(archive, 0, 'r', password);
  } else {
    zip = zip_open(archive, 0, 'r');
  }
  if (!zip) {
    fprintf(stderr, "Error: cannot open '%s'\n", archive);
    return 1;
  }

  printf("Archive:  %s\n", archive);
  ```

  Имена файлов, архив и режим работы задаются в аргументах команды. Лицензия примера — MIT; bundled miniz retains MIT and Unlicense notices.

  **Форма вызова [`zip_open`](../../docs/core_catalog/bindings/archive.lm2#L339):**

  ```lm2
  archive\kuba_zip\zip_open(input_zipname input_level input_mode)
  ```

  **Реализация C:** [zip.c:1482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-1482)

  Источник: [zip.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-147) · [Адаптер LMX: archive.lm2:327](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-327) · [zip.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-159) · [Адаптер LMX: archive.lm2:327](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-327)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_kuba_zip.ru.md#method-capi_04eb4cc70b84b6f0).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Исходник C: zip.h:159 (kuba_zip: zip_open)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-159) · [Адаптер LMX: archive.lm2:327](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-327)

- [`archive\zip_open_with_password`](../../docs/core_catalog/bindings/archive.lm2#L358)

  Открывает zip-архив с паролем для шифрования/дешифрования с использованием традиционного шифрования PKWARE.

  **Результат:** обработчик zip-архива или NULL при ошибке

  **Фрагмент исходного примера:**

  ```c
  int entry_start = positional_start + 1;
  int nentries = argc - entry_start;
  char **entry_filters = (nentries > 0) ? &argv[entry_start] : NULL;

  if (password) {
    zip = zip_open_with_password(archive, 0, 'r', password);
  } else {
    zip = zip_open(archive, 0, 'r');
  }
  if (!zip) {
    fprintf(stderr, "Error: cannot open '%s'\n", archive);
    return 1;
  }
  ```

  Имена файлов, архив и режим работы задаются в аргументах команды. Лицензия примера — MIT; bundled miniz retains MIT and Unlicense notices.

  **Форма вызова [`zip_open_with_password`](../../docs/core_catalog/bindings/archive.lm2#L358):**

  ```lm2
  archive\kuba_zip\zip_open_with_password(input_zipname input_level input_mode input_password)
  ```

  **Реализация C:** [zip.c:1587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-1587)

  Источник: [zip.h:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-179) · [Адаптер LMX: archive.lm2:344](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-344) · [zip.h:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-191) · [Адаптер LMX: archive.lm2:344](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-344)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_kuba_zip.ru.md#method-capi_91cecfc8b91873e3).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Исходник C: zip.h:191 (kuba_zip: zip_open_with_password)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-191) · [Адаптер LMX: archive.lm2:344](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-344)

- [`archive\zip_stream_close`](../../docs/core_catalog/bindings/archive.lm2#L850)

  Закрытие zip-архива освобождает ресурсы.

  **Форма вызова [`zip_stream_close`](../../docs/core_catalog/bindings/archive.lm2#L850):**

  ```lm2
  archive\kuba_zip\zip_stream_close(input_zip)
  ```

  **Реализация C:** [zip.c:3207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-3207)

  Источник: [zip.h:636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-636) · [Адаптер LMX: archive.lm2:833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-833) · [zip.h:643](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-643) · [Адаптер LMX: archive.lm2:833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-833)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_kuba_zip.ru.md#method-capi_852d4628b1e51572).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Исходник C: zip.h:643 (kuba_zip: zip_stream_close)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-643) · [Адаптер LMX: archive.lm2:833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-833)

- [`archive\zip_stream_copy`](../../docs/core_catalog/bindings/archive.lm2#L637)

  Скопируйте output buffer stream zip-архива.

  **Результат:** размер копии

  **Форма вызова [`zip_stream_copy`](../../docs/core_catalog/bindings/archive.lm2#L637):**

  ```lm2
  archive\kuba_zip\zip_stream_copy(input_zip input_buf input_bufsize)
  ```

  **Реализация C:** [zip.c:3176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-3176)

  Источник: [zip.h:624](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-624) · [Адаптер LMX: archive.lm2:616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-616) · [zip.h:633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-633) · [Адаптер LMX: archive.lm2:616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-616)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_kuba_zip.ru.md#method-capi_3e8e7542a5e49038).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Исходник C: zip.h:633 (kuba_zip: zip_stream_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-633) · [Адаптер LMX: archive.lm2:616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-616)

- [`archive\zip_stream_open`](../../docs/core_catalog/bindings/archive.lm2#L438)

  Открывает stream zip-архива в memory.

  **Результат:** обработчик zip-архива или NULL при ошибке

  **Форма вызова [`zip_stream_open`](../../docs/core_catalog/bindings/archive.lm2#L438):**

  ```lm2
  archive\kuba_zip\zip_stream_open(input_stream input_size input_level input_mode)
  ```

  **Реализация C:** [zip.c:3059](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-3059)

  Источник: [zip.h:569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-569) · [Адаптер LMX: archive.lm2:423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-423) · [zip.h:584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-584) · [Адаптер LMX: archive.lm2:423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-423)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_kuba_zip.ru.md#method-capi_6cf5f7a2e65c7a2d).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Исходник C: zip.h:584 (kuba_zip: zip_stream_open)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-584) · [Адаптер LMX: archive.lm2:423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-423)

- [`archive\zip_stream_open_with_password`](../../docs/core_catalog/bindings/archive.lm2#L458)

  Открывает stream zip-архива в memory с паролем.

  **Результат:** обработчик zip-архива или NULL при ошибке

  **Форма вызова [`zip_stream_open_with_password`](../../docs/core_catalog/bindings/archive.lm2#L458):**

  ```lm2
  archive\kuba_zip\zip_stream_open_with_password(input_stream input_size input_level input_mode input_password)
  ```

  **Реализация C:** [zip.c:3065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-3065)

  Источник: [zip.h:587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-587) · [Адаптер LMX: archive.lm2:443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-443) · [zip.h:599](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-599) · [Адаптер LMX: archive.lm2:443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-443)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_kuba_zip.ru.md#method-capi_f55c5dab39ed07d4).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Исходник C: zip.h:599 (kuba_zip: zip_stream_open_with_password)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-599) · [Адаптер LMX: archive.lm2:443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-443)

### Файлы и потоки байтов

| Аргументы | Назначение и использование |
| --- | --- |
| `file` | Открытый архив, его поток или путь к файлу. Операции над текущей записью используют тот же архив, в котором она была открыта. |
| `buf`, `size`, `len`, `data` | Буфер содержимого и его размер в байтах. Для read предоставляют место для данных, для write — записываемые данные. |
| `file`, `p`, `stream` | Состояние файла, потока или поиска совпадений. Передают объект, подготовленный соответствующим open/init, и сохраняют его между последовательными операциями. |
| `name`, `path`, `mode`, `pos`, `origin`, `offset`, `processedSize`, `flush` | Имя и режим открытия выбирают файл; позиция вместе с origin задаёт перемещение. processedSize сообщает число переданных байтов, flush управляет завершением буферизованной записи. |

- [`archive\FileInStream_CreateVTable`](../../docs/core_catalog/bindings/archive.lm2#L6866)

  **Форма вызова [`FileInStream_CreateVTable`](../../docs/core_catalog/bindings/archive.lm2#L6866):**

  ```lm2
  archive\lzma_sdk\FileInStream_CreateVTable(input_p)
  ```

  **Реализация C:** [7zFile.c:423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.c&lang=ru#line-423)

  Источник: [7zFile.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.h&lang=ru#line-77) · [Адаптер LMX: archive.lm2:6861](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-6861) · [7zFile.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.h&lang=ru#line-75) · [Адаптер LMX: archive.lm2:6861](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-6861)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_1ae921a255d716a5).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\FileOutStream_CreateVTable`](../../docs/core_catalog/bindings/archive.lm2#L6876)

  **Форма вызова [`FileOutStream_CreateVTable`](../../docs/core_catalog/bindings/archive.lm2#L6876):**

  ```lm2
  archive\lzma_sdk\FileOutStream_CreateVTable(input_p)
  ```

  **Реализация C:** [7zFile.c:440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.c&lang=ru#line-440)

  Источник: [7zFile.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.h&lang=ru#line-87) · [Адаптер LMX: archive.lm2:6871](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-6871) · [7zFile.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.h&lang=ru#line-85) · [Адаптер LMX: archive.lm2:6871](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-6871)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_e5c38d8c75813511).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\FileSeqInStream_CreateVTable`](../../docs/core_catalog/bindings/archive.lm2#L6886)

  **Форма вызова [`FileSeqInStream_CreateVTable`](../../docs/core_catalog/bindings/archive.lm2#L6886):**

  ```lm2
  archive\lzma_sdk\FileSeqInStream_CreateVTable(input_p)
  ```

  **Реализация C:** [7zFile.c:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.c&lang=ru#line-399)

  Источник: [7zFile.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.h&lang=ru#line-67) · [Адаптер LMX: archive.lm2:6881](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-6881) · [7zFile.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.h&lang=ru#line-65) · [Адаптер LMX: archive.lm2:6881](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-6881)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_ba03e4c3ec966d20).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\File_Close`](../../docs/core_catalog/bindings/archive.lm2#L7272)

  **Форма вызова [`File_Close`](../../docs/core_catalog/bindings/archive.lm2#L7272):**

  ```lm2
  archive\lzma_sdk\File_Close(input_p)
  ```

  **Реализация C:** [7zFile.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.c&lang=ru#line-115)

  Источник: [7zFile.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.h&lang=ru#line-46) · [Адаптер LMX: archive.lm2:7267](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-7267)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_bfcf00c1bb1e0d60).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\File_Construct`](../../docs/core_catalog/bindings/archive.lm2#L7284)

  function ReadFile и WriteFile в Windows имеют BUG: если вы читаете или записываете 64 МБ или более (вероятно, min_failure_size = 64 МБ - 32 КБ + 1) из/в сетевой файл, он возвращает ERROR_NO_SYSTEM_RESOURCES (недостаточно системных ресурсов для завершения запрошенной службы). Вероятно в какой-то версии Windows проблемы с другими размерами: для 32 MB (, возможно, и для 16 MB). , а сообщение может быть "Network connection was lost".

  **Форма вызова [`File_Construct`](../../docs/core_catalog/bindings/archive.lm2#L7284):**

  ```lm2
  archive\lzma_sdk\File_Construct(input_p)
  ```

  **Реализация C:** [7zFile.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.c&lang=ru#line-40)

  Источник: [7zFile.c:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.c&lang=ru#line-26) · [7zFile.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.h&lang=ru#line-37) · [Адаптер LMX: archive.lm2:7276](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-7276)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_cef4c69fcb86a3ed).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\File_GetLength`](../../docs/core_catalog/bindings/archive.lm2#L5806)

  **Форма вызова [`File_GetLength`](../../docs/core_catalog/bindings/archive.lm2#L5806):**

  ```lm2
  archive\lzma_sdk\File_GetLength(input_p input_length)
  ```

  <a id="worked-capi_1c281f14de85fefe"></a>
  **Пример на LMX · `File_GetLength`**

  Соберём входные данные для `File_GetLength` в одном описании метода.

  ```lm2
  ReadFileGetLength:
      p :@archive\lzma_sdk\CSzFile
      length :@archive\lzma_sdk\UInt64
      return: archive\lzma_sdk\WRes
      run:
          return: archive\lzma_sdk\File_GetLength(p length)
  ```

  При вызове `run` получим значение типа `WRes`. Его можно передать следующему методу с таким же типом входа.

  **Реализация C:** [7zFile.c:344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.c&lang=ru#line-344)

  Источник: [7zFile.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.h&lang=ru#line-55) · [Адаптер LMX: archive.lm2:5799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-5799)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_1c281f14de85fefe).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\File_Read`](../../docs/core_catalog/bindings/archive.lm2#L5821)

  читает max(*size, оставшийся размер файла) byte

  **Форма вызова [`File_Read`](../../docs/core_catalog/bindings/archive.lm2#L5821):**

  ```lm2
  archive\lzma_sdk\File_Read(input_p input_data input_size)
  ```

  **Реализация C:** [7zFile.c:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.c&lang=ru#line-155)

  Источник: [7zFile.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.h&lang=ru#line-48) · [Адаптер LMX: archive.lm2:5811](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-5811) · [7zFile.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.h&lang=ru#line-49) · [Адаптер LMX: archive.lm2:5811](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-5811)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_88b7ec68c55a7bc7).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\File_Seek`](../../docs/core_catalog/bindings/archive.lm2#L5794)

  **Форма вызова [`File_Seek`](../../docs/core_catalog/bindings/archive.lm2#L5794):**

  ```lm2
  archive\lzma_sdk\File_Seek(input_p input_pos input_origin)
  ```

  **Реализация C:** [7zFile.c:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.c&lang=ru#line-283)

  Источник: [7zFile.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.h&lang=ru#line-54) · [Адаптер LMX: archive.lm2:5785](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-5785)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_8adcec46ac4d9fed).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\File_Write`](../../docs/core_catalog/bindings/archive.lm2#L5780)

  записывает *размер в byte

  **Форма вызова [`File_Write`](../../docs/core_catalog/bindings/archive.lm2#L5780):**

  ```lm2
  archive\lzma_sdk\File_Write(input_p input_data input_size)
  ```

  **Реализация C:** [7zFile.c:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.c&lang=ru#line-221)

  Источник: [7zFile.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.h&lang=ru#line-51) · [Адаптер LMX: archive.lm2:5770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-5770) · [7zFile.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.h&lang=ru#line-52) · [Адаптер LMX: archive.lm2:5770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-5770)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_2ac31661116890ca).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\InFile_Open`](../../docs/core_catalog/bindings/archive.lm2#L5759)

  **Форма вызова [`InFile_Open`](../../docs/core_catalog/bindings/archive.lm2#L5759):**

  ```lm2
  archive\lzma_sdk\InFile_Open(input_p input_name)
  ```

  **Реализация C:** [7zFile.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.c&lang=ru#line-86)

  Источник: [7zFile.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.h&lang=ru#line-39) · [Адаптер LMX: archive.lm2:5752](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-5752)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_9230b9fb3288f6ac).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\InFile_OpenW`](../../docs/core_catalog/bindings/archive.lm2#L5833)

  **Форма вызова [`InFile_OpenW`](../../docs/core_catalog/bindings/archive.lm2#L5833):**

  ```lm2
  archive\lzma_sdk\InFile_OpenW(input_p input_name)
  ```

  **Реализация C:** [7zFile.c:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.c&lang=ru#line-111)

  Источник: [7zFile.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.h&lang=ru#line-43) · [Адаптер LMX: archive.lm2:5826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-5826)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_b9e19c1fd3036a0a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\LookInStream_LookRead`](../../docs/core_catalog/bindings/archive.lm2#L4558)

  **Форма вызова [`LookInStream_LookRead`](../../docs/core_catalog/bindings/archive.lm2#L4558):**

  ```lm2
  archive\lzma_sdk\LookInStream_LookRead(input_stream input_buf input_size)
  ```

  **Реализация C:** [7zStream.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zStream.c&lang=ru#line-67)

  Источник: [7zTypes.h:402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zTypes.h&lang=ru#line-402) · [Адаптер LMX: archive.lm2:4548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-4548)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_601d0a1570807f6a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\LookInStream_Read`](../../docs/core_catalog/bindings/archive.lm2#L4572)

  **Форма вызова [`LookInStream_Read`](../../docs/core_catalog/bindings/archive.lm2#L4572):**

  ```lm2
  archive\lzma_sdk\LookInStream_Read(input_stream input_buf input_size)
  ```

  **Реализация C:** [7zStream.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zStream.c&lang=ru#line-91)

  Источник: [7zTypes.h:407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zTypes.h&lang=ru#line-407) · [Адаптер LMX: archive.lm2:4563](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-4563)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_5d8f69b62c82dc20).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\LookInStream_Read2`](../../docs/core_catalog/bindings/archive.lm2#L4589)

  читает через ILookInStream::Read

  **Форма вызова [`LookInStream_Read2`](../../docs/core_catalog/bindings/archive.lm2#L4589):**

  ```lm2
  archive\lzma_sdk\LookInStream_Read2(input_stream input_buf input_size input_errorType)
  ```

  **Реализация C:** [7zStream.c:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zStream.c&lang=ru#line-77)

  Источник: [7zTypes.h:405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zTypes.h&lang=ru#line-405) · [Адаптер LMX: archive.lm2:4577](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-4577) · [7zTypes.h:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zTypes.h&lang=ru#line-406) · [Адаптер LMX: archive.lm2:4577](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-4577)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_56f634c61f74c9bb).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\LookInStream_SeekTo`](../../docs/core_catalog/bindings/archive.lm2#L4543)

  **Форма вызова [`LookInStream_SeekTo`](../../docs/core_catalog/bindings/archive.lm2#L4543):**

  ```lm2
  archive\lzma_sdk\LookInStream_SeekTo(input_stream input_offset)
  ```

  **Реализация C:** [7zStream.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zStream.c&lang=ru#line-61)

  Источник: [7zTypes.h:403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zTypes.h&lang=ru#line-403) · [Адаптер LMX: archive.lm2:4536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-4536)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_abcac241f253cb48).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\OutFile_Open`](../../docs/core_catalog/bindings/archive.lm2#L5765)

  **Форма вызова [`OutFile_Open`](../../docs/core_catalog/bindings/archive.lm2#L5765):**

  ```lm2
  archive\lzma_sdk\OutFile_Open(input_p input_name)
  ```

  **Реализация C:** [7zFile.c:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.c&lang=ru#line-88)

  Источник: [7zFile.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.h&lang=ru#line-40) · [Адаптер LMX: archive.lm2:5752](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-5752)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_bb3fcdeabc8cc937).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\OutFile_OpenW`](../../docs/core_catalog/bindings/archive.lm2#L5839)

  **Форма вызова [`OutFile_OpenW`](../../docs/core_catalog/bindings/archive.lm2#L5839):**

  ```lm2
  archive\lzma_sdk\OutFile_OpenW(input_p input_name)
  ```

  **Реализация C:** [7zFile.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.c&lang=ru#line-112)

  Источник: [7zFile.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.h&lang=ru#line-44) · [Адаптер LMX: archive.lm2:5826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-5826)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_28118bd0c223b982).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\SeqInStream_ReadByte`](../../docs/core_catalog/bindings/archive.lm2#L4603)

  SRes SeqInStream_Read (stream ISeqInStreamPtr, void *buf, размер size_t); SRes SeqInStream_Read2 (stream ISeqInStreamPtr, void *buf, размер size_t, SRes errorType);

  **Форма вызова [`SeqInStream_ReadByte`](../../docs/core_catalog/bindings/archive.lm2#L4603):**

  ```lm2
  archive\lzma_sdk\SeqInStream_ReadByte(input_stream input_buf)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  SRes SeqInStream_Read2(ISeqInStreamPtr stream, void *buf, size_t size, SRes errorType)
  {
  while (size != 0)
  {
  size_t processed = size;
  RINOK(ISeqInStream_Read(stream, buf, &processed))
  if (processed == 0)
  return errorType;
  buf = (void *)((Byte *)buf + processed);
  size -= processed;
  }
  return SZ_OK;
  }

  SRes SeqInStream_Read(ISeqInStreamPtr stream, void *buf, size_t size)
  {
  return SeqInStream_Read2(stream, buf, size, SZ_ERROR_INPUT_EOF);
  }

  </details>

  **Реализация C:** [7zStream.c:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zStream.c&lang=ru#line-52)

  Источник: [7zStream.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zStream.c&lang=ru#line-30) · [7zTypes.h:353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zTypes.h&lang=ru#line-353) · [Адаптер LMX: archive.lm2:4594](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-4594)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_3af223889aafd1b0).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\SeqInStream_ReadMax`](../../docs/core_catalog/bindings/archive.lm2#L4619)

  попробуйте прочитать столько, сколько доступно в stream и ограничено (*processedSize)

  **Форма вызова [`SeqInStream_ReadMax`](../../docs/core_catalog/bindings/archive.lm2#L4619):**

  ```lm2
  archive\lzma_sdk\SeqInStream_ReadMax(input_stream input_buf input_processedSize)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  7zStream.c -- 7z Потоковые function 2023-04-02 : Игорь Павлов : Общественное достояние

  </details>

  **Реализация C:** [7zStream.c:11](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zStream.c&lang=ru#line-11)

  Источник: [7zStream.c:1](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zStream.c&lang=ru#line-1) · [7zTypes.h:350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zTypes.h&lang=ru#line-350) · [Адаптер LMX: archive.lm2:4608](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-4608)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_e604efaf8baf89a2).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\gzclearerr`](../../docs/core_catalog/bindings/archive.lm2#L12034)

  Возвращает сообщение об ошибке для последней ошибки, произошедшей в файле. Если errnum не NULL, *errnum задается как номер ошибки zlib. Если ошибка произошла в файловой системе, а не в библиотеке сжатия, для *errnum устанавливается значение Z_ERRNO, и приложение может обратиться к errno, чтобы получить точный error code. Об ошибке сообщает gzerror() сразу после ее обнаружения, что может произойти до того, как будут возвращены все данные, прочитанные до ошибки.

  **Форма вызова [`gzclearerr`](../../docs/core_catalog/bindings/archive.lm2#L12034):**

  ```lm2
  archive\zlib\gzclearerr(input_file)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Приложение не должно изменять возвращаемую string.  Будущие вызовы этой function могут сделать недействительной ранее возвращенную string.  Если файл закрыт, string, ранее возвращенная gzerror, больше не будет доступна.

  gzerror() следует использовать для различения ошибок от конца файла для тех function, которые указаны выше, которые не различают эти случаи в своих return value.

  -- см. zlib.h --

  </details>

  **Реализация C:** [gzlib.c:535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzlib.c&lang=ru#line-535)

  Источник: [gzlib.c:534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzlib.c&lang=ru#line-534) · [zlib.h:1785](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=ru#line-1785) · [Адаптер LMX: archive.lm2:12026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-12026)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_1810fb9c7e729028).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)

- [`archive\gzclose`](../../docs/core_catalog/bindings/archive.lm2#L11974)

  Возвращайте true (1), если файл копируется непосредственно во время чтения, или false (0), если файл представляет собой распаковываемый stream gzip.

  **Форма вызова [`gzclose`](../../docs/core_catalog/bindings/archive.lm2#L11974):**

  ```lm2
  archive\zlib\gzclose(input_file)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если входной файл пуст, gzdirect() вернет true, поскольку входные данные не содержат stream gzip.

  Если gzdirect() используется сразу после gzopen() или gzdopen(), это приведет к выделению buffer, позволяющих прочитать файл и определить, является ли он файлом gzip. Поэтому, если используется gzbuffer(), его следует вызывать перед gzdirect(). Если входные данные записываются одновременно или устройство неблокируется, то gzdirect() может дать другой ответ после того, как будут накоплены четыре byte входных данных, что необходимо для подтверждения или отклонения заголовка gzip. До этого gzdirect() вернет true (1).

  При записи gzdirect() возвращает true (1), если была запрошена прозрачная запись ("wT" для режима gzopen()), или false (0) в противном случае.  (Примечание:
  gzdirect() не требуется при записи.  Прозрачная запись должна быть явно запрошена, чтобы приложение уже знало ответ.  При статическом связывании использование gzdirect() будет включать весь код zlib для чтения и распаковки файлов gzip, что может быть нежелательно.)

  gzclose() находится в отдельном файле, поэтому он подключается только в том случае, если он используется.
  Таким образом, вместо этого можно использовать другие function gzclose, чтобы избежать связывания ненужных процедур сжатия или распаковки.

  </details>

  **Реализация C:** [gzclose.c:11](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzclose.c&lang=ru#line-11)

  Источник: [gzclose.c:8](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzclose.c&lang=ru#line-8) · [zlib.h:1736](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=ru#line-1736) · [Адаптер LMX: archive.lm2:11967](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11967)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_6d54667e67cd07d8).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)

- [`archive\gzclose_r`](../../docs/core_catalog/bindings/archive.lm2#L11982)

  Очистите весь ожидающий вывод для файла, при необходимости закройте файл и освободите состояние (де) сжатия. Обратите внимание, что после закрытия файла вы не можете вызвать gzerror с файлом, поскольку его structure были освобождены. gzclose не должен вызываться более одного раза для одного и того же файла, так же как free не должен вызываться более одного раза в одном и том же месте.

  **Форма вызова [`gzclose_r`](../../docs/core_catalog/bindings/archive.lm2#L11982):**

  ```lm2
  archive\zlib\gzclose_r(input_file)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  gzclose вернет Z_STREAM_ERROR, если файл недействителен, Z_ERRNO при ошибке операции с файлом, Z_MEM_ERROR, если недостаточно memory, Z_BUF_ERROR, если последнее чтение завершилось в середине stream gzip, или Z_OK в случае успеха.

  -- см. zlib.h --

  </details>

  **Реализация C:** [gzread.c:704](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzread.c&lang=ru#line-704)

  Источник: [gzread.c:703](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzread.c&lang=ru#line-703) · [zlib.h:1760](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=ru#line-1760) · [Адаптер LMX: archive.lm2:11967](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11967)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_79a3d1a6a6c1cc3e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)

- [`archive\gzclose_w`](../../docs/core_catalog/bindings/archive.lm2#L11988)

  -- см. zlib.h --

  **Форма вызова [`gzclose_w`](../../docs/core_catalog/bindings/archive.lm2#L11988):**

  ```lm2
  archive\zlib\gzclose_w(input_file)
  ```

  **Реализация C:** [gzwrite.c:702](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzwrite.c&lang=ru#line-702)

  Источник: [gzwrite.c:701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzwrite.c&lang=ru#line-701) · [zlib.h:1773](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=ru#line-1773) · [Адаптер LMX: archive.lm2:11967](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11967)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_031f6828d460df24).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)

- [`archive\gzeof`](../../docs/core_catalog/bindings/archive.lm2#L12003)

  ZEXTERN z_off_t ZEXPORT gzoffset (файл gzFile);

  **Форма вызова [`gzeof`](../../docs/core_catalog/bindings/archive.lm2#L12003):**

  ```lm2
  archive\zlib\gzeof(input_file)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Возвращает текущее сжатое (фактическое) offset чтения или записи файла.  Это offset включает в себя количество byte, предшествующих stream gzip, например, при добавлении или при использовании gzdopen() для чтения.  При чтении offset не включает еще неиспользованный буферизованный ввод.  Эту информацию можно использовать для индикатора прогресса.  В случае ошибки gzoffset() возвращает -1.

  -- см. zlib.h --

  </details>

  **Реализация C:** [gzlib.c:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzlib.c&lang=ru#line-502)

  Источник: [gzlib.c:501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzlib.c&lang=ru#line-501) · [zlib.h:1710](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=ru#line-1710) · [Адаптер LMX: archive.lm2:11967](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11967)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_170b26f56b8111e3).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)

- [`archive\gzflush`](../../docs/core_catalog/bindings/archive.lm2#L12121)

  Нажмите c обратно в stream, чтобы файл был прочитан как первый символ при следующем чтении. Всегда разрешен хотя бы один символ возврата. gzungetc() возвращает введенный символ или -1 в случае ошибки. gzungetc() завершится ошибкой, если c равен -1, и может завершиться ошибкой, если символ был отправлен, но еще не прочитан. Если gzungetc используется сразу после gzopen или gzdopen, допускается, по крайней мере, размер output buffer для передаваемых символов. (См. gzbuffer выше.) Вставленный символ будет отброшен, если положение stream будет изменено с помощью gzseek() или gzrewind().

  **Форма вызова [`gzflush`](../../docs/core_catalog/bindings/archive.lm2#L12121):**

  ```lm2
  archive\zlib\gzflush(input_file input_flush)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  gzungetc(-1, file) заставит выполнить любой ожидающий поиск. Затем gztell() сообщит о позиции, даже если запрошенный поиск достиг конца файла.
  Это можно использовать для определения количества несжатых byte в файле gzip без необходимости чтения его в buffer.

  -- см. zlib.h --

  </details>

  **Реализация C:** [gzwrite.c:638](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzwrite.c&lang=ru#line-638)

  Источник: [gzwrite.c:637](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzwrite.c&lang=ru#line-637) · [zlib.h:1638](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=ru#line-1638) · [Адаптер LMX: archive.lm2:12109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-12109)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_39c9b673b8c6afb6).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)

- [`archive\gzgetc`](../../docs/core_catalog/bindings/archive.lm2#L12010)

  Сожмите и запишите c, преобразованный в unsigned char, в файл. gzputc возвращает записанное значение или -1 в случае ошибки.

  **Форма вызова [`gzgetc`](../../docs/core_catalog/bindings/archive.lm2#L12010):**

  ```lm2
  archive\zlib\gzgetc(input_file)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  -- см. zlib.h --

  </details>

  **Реализация C:** [gzread.c:515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzread.c&lang=ru#line-515)

  Источник: [gzread.c:509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzread.c&lang=ru#line-509) · [zlib.h:1615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=ru#line-1615) · [Адаптер LMX: archive.lm2:11967](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11967)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_be5fc5f0501c8383).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)

- [`archive\gzgetc_`](../../docs/core_catalog/bindings/archive.lm2#L12016)

  обратная совместимость

  **Форма вызова [`gzgetc_`](../../docs/core_catalog/bindings/archive.lm2#L12016):**

  ```lm2
  archive\zlib\gzgetc_(input_file)
  ```

  **Реализация C:** [gzread.c:546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzread.c&lang=ru#line-546)

  Источник: [zlib.h:1971](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=ru#line-1971) · [Адаптер LMX: archive.lm2:11967](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11967)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_d9c28913cbc51c6e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)

- [`archive\gzopen`](../../docs/core_catalog/bindings/archive.lm2#L11921)

  -- см. zlib.h --

  **Форма вызова [`gzopen`](../../docs/core_catalog/bindings/archive.lm2#L11921):**

  ```lm2
  archive\zlib\gzopen(input_arg1 input_arg2)
  ```

  **Реализация C:** [gzlib.c:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzlib.c&lang=ru#line-293)

  Источник: [gzlib.c:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzlib.c&lang=ru#line-292) · [zlib.h:2026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=ru#line-2026) · [Адаптер LMX: archive.lm2:11914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11914)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_17cd3a7d21342928).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)

- [`archive\gzopen64`](../../docs/core_catalog/bindings/archive.lm2#L11930)

  предоставить function offset bit 64, если определен _LARGEFILE64_SOURCE, и/или изменить обычные function на bit 64, если _FILE_OFFSET_BITS равно 64 (если оба значения верны, приложение получает function *64, а обычные function изменяются на 64 bit) — если они установлены в системах без поддержки больших файлов, _LFS64_LARGEFILE также должно быть истинным, за исключением родной Windows, где всегда доступны offset bit 64.

  **Форма вызова [`gzopen64`](../../docs/core_catalog/bindings/archive.lm2#L11930):**

  ```lm2
  archive\zlib\gzopen64(input_arg1 input_arg2)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  -- см. zlib.h --

  </details>

  **Реализация C:** [gzlib.c:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzlib.c&lang=ru#line-298)

  Источник: [gzlib.c:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzlib.c&lang=ru#line-297) · [zlib.h:1981](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=ru#line-1981) · [Адаптер LMX: archive.lm2:11914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11914)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_51bf3d064f33db40).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)

- [`archive\gzopen_w`](../../docs/core_catalog/bindings/archive.lm2#L12058)

  -- см. zlib.h --

  **Форма вызова [`gzopen_w`](../../docs/core_catalog/bindings/archive.lm2#L12058):**

  ```lm2
  archive\zlib\gzopen_w(input_path input_mode)
  ```

  **Реализация C:** [gzlib.c:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzlib.c&lang=ru#line-321)

  Источник: [gzlib.c:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzlib.c&lang=ru#line-319) · [zlib.h:2053](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=ru#line-2053) · [Адаптер LMX: archive.lm2:12050](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-12050)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_08c1d54b709ca484).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)

- [`archive\gzprintf`](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_5b87b4f410281082)

  Сжимайте и записывайте элементы данных размером size из buf в файл, дублируя интерфейс fwrite() stdio, с type запроса и возврата size_t. Если библиотека определяет size_t, то z_size_t идентичен size_t. Если нет, то z_size_t — это integer type без знака, который может содержать pointer.

  **Форма вызова `gzprintf`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  gzfwrite() возвращает количество полных записанных элементов размера size или ноль, если произошла ошибка.  Если произведение размера и нитемов переполняется, т.е. товар не помещается в z_size_t, то ничего не записывается, возвращается ноль и устанавливается состояние ошибки Z_STREAM_ERROR.

  При записи одновременно читаемого файла или неблокируемого файла размером != 1 может быть записан частичный элемент без возможности узнать, какая его часть не была записана, что приведет к потере данных.  В этом случае вместо этого используйте size == 1 или gzwrite().

  </details>

  **Реализация C:** [gzwrite.c:513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzwrite.c&lang=ru#line-513)

  Источник: [zlib.h:1538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=ru#line-1538) · [Описание LMX: base_zlib.lmx:116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_zlib.lmx&lang=ru#line-116) · [zlib.h:1556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=ru#line-1556) · [Описание LMX: base_zlib.lmx:116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_zlib.lmx&lang=ru#line-116)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_5b87b4f410281082).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)

- [`archive\gzputc`](../../docs/core_catalog/bindings/archive.lm2#L12105)

  Чтение и распаковка byte из файла в buf до тех пор, пока не будут прочитаны символы len-1, или пока символ новой string не будет прочитан и передан в buf, или пока не встретится условие конца файла. Если читаются какие-либо символы или если len равен единице, string завершается нулевым символом. Если символы не считываются из-за конца файла или len меньше единицы, то buffer остается нетронутым.

  **Форма вызова [`gzputc`](../../docs/core_catalog/bindings/archive.lm2#L12105):**

  ```lm2
  archive\zlib\gzputc(input_file input_c)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  gzgets возвращает buf, который представляет собой строку с нулевым завершением, или возвращает NULL для конца файла или в случае ошибки. Если какие-то данные были прочитаны до ошибки, то эти данные возвращаются до тех пор, пока не будут исчерпаны, после чего следующий вызов вернет NULL, чтобы сигнализировать об ошибке.

  gzgets можно использовать как для одновременно записываемого файла, так и для неблокирующего устройства, как для gzread(). Однако строки могут быть разбиты посередине, и при необходимости приложение сможет собрать их заново.

  -- см. zlib.h --

  </details>

  **Реализация C:** [gzwrite.c:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzwrite.c&lang=ru#line-322)

  Источник: [gzwrite.c:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzwrite.c&lang=ru#line-321) · [zlib.h:1596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=ru#line-1596) · [Адаптер LMX: archive.lm2:12094](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-12094)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_3d5b0067bcb615e0).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)

- [`archive\gzputs`](../../docs/core_catalog/bindings/archive.lm2#L12074)

  Преобразование, форматирование, сжатие и запись argument (...) в файл под управлением строкового format, как в fprintf. gzprintf возвращает количество фактически записанных несжатых byte или отрицательный error code zlib в случае ошибки. Количество записываемых несжатых byte ограничено 8191 или на единицу меньше размера buffer, заданного gzbuffer(). Вызывающий абонент должен убедиться, что этот предел не превышен. Если оно превышено, то gzprintf() вернет ошибку (0), в которой ничего не будет записано.

  **Форма вызова [`gzputs`](../../docs/core_catalog/bindings/archive.lm2#L12074):**

  ```lm2
  archive\zlib\gzputs(input_file input_s)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  В последнем случае также может произойти переполнение buffer с непредсказуемыми последствиями, что возможно только в том случае, если zlib был скомпилирован с небезопасными function sprintf() или vsprintf(), поскольку безопасные function snprintf() и vsnprintf() были недоступны. Это справедливо только для compiler C, отличного от ANSI. Возможно, zlib был создан без gzprintf(), поскольку безопасные function были недоступны, а небезопасный вариант gzprintf() был невозможен, и в этом случае gzprintf() возвращает Z_STREAM_ERROR. Все эти возможности можно определить с помощью zlibCompileFlags().

  Если возвращается Z_BUF_ERROR, значит ничего не было записано из-за остановки в неблокируемом пункте назначения записи. Операцию можно повторить.

  -- см. zlib.h --

  </details>

  **Реализация C:** [gzwrite.c:365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzwrite.c&lang=ru#line-365)

  Источник: [gzwrite.c:364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzwrite.c&lang=ru#line-364) · [zlib.h:1560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=ru#line-1560) · [Адаптер LMX: archive.lm2:12063](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-12063)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_35d590cff62f0579).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)

- [`archive\gzread`](../../docs/core_catalog/bindings/archive.lm2#L12202)

  Динамически обновляйте уровень сжатия и стратегию для файла. Значение этих parameter см. в описании deflateInit2. Ранее предоставленные данные сбрасываются перед применением изменений parameter.

  **Форма вызова [`gzread`](../../docs/core_catalog/bindings/archive.lm2#L12202):**

  ```lm2
  archive\zlib\gzread(input_file input_buf input_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  gzsetparams возвращает Z_OK в случае успеха, Z_STREAM_ERROR, если файл не был открыт для записи, Z_ERRNO, если произошла ошибка при записи сброшенных данных, или Z_MEM_ERROR, если возникла ошибка memory allocation.

  -- см. zlib.h --

  </details>

  **Реализация C:** [gzread.c:425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzread.c&lang=ru#line-425)

  Источник: [gzread.c:424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzread.c&lang=ru#line-424) · [zlib.h:1450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=ru#line-1450) · [Адаптер LMX: archive.lm2:12191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-12191)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_7dbf06d55aafa756).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)

- [`archive\gzseek`](../../docs/core_catalog/bindings/archive.lm2#L12250)

  -- см. zlib.h --

  **Форма вызова [`gzseek`](../../docs/core_catalog/bindings/archive.lm2#L12250):**

  ```lm2
  archive\zlib\gzseek(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [gzlib.c:442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzlib.c&lang=ru#line-442)

  Источник: [gzlib.c:441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzlib.c&lang=ru#line-441) · [zlib.h:2027](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=ru#line-2027) · [Адаптер LMX: archive.lm2:12240](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-12240)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_87e00f770687a721).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)

- [`archive\gzseek64`](../../docs/core_catalog/bindings/archive.lm2#L12235)

  -- см. zlib.h --

  **Форма вызова [`gzseek64`](../../docs/core_catalog/bindings/archive.lm2#L12235):**

  ```lm2
  archive\zlib\gzseek64(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [gzlib.c:372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzlib.c&lang=ru#line-372)

  Источник: [gzlib.c:371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzlib.c&lang=ru#line-371) · [zlib.h:1990](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=ru#line-1990) · [Адаптер LMX: archive.lm2:12225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-12225)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_0b19132193476a02).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)

- [`archive\gztell`](../../docs/core_catalog/bindings/archive.lm2#L11963)

  -- см. zlib.h --

  **Форма вызова [`gztell`](../../docs/core_catalog/bindings/archive.lm2#L11963):**

  ```lm2
  archive\zlib\gztell(input_arg1)
  ```

  **Реализация C:** [gzlib.c:465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzlib.c&lang=ru#line-465)

  Источник: [gzlib.c:464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzlib.c&lang=ru#line-464) · [zlib.h:2028](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=ru#line-2028) · [Адаптер LMX: archive.lm2:11951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11951)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_298564dd244a2d0a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)

- [`archive\gztell64`](../../docs/core_catalog/bindings/archive.lm2#L11947)

  -- см. zlib.h --

  **Форма вызова [`gztell64`](../../docs/core_catalog/bindings/archive.lm2#L11947):**

  ```lm2
  archive\zlib\gztell64(input_arg1)
  ```

  **Реализация C:** [gzlib.c:450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzlib.c&lang=ru#line-450)

  Источник: [gzlib.c:449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzlib.c&lang=ru#line-449) · [zlib.h:1991](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=ru#line-1991) · [Адаптер LMX: archive.lm2:11935](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11935)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_d7b505a2f7facb20).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)

- [`archive\gzwrite`](../../docs/core_catalog/bindings/archive.lm2#L12220)

  Считайте и распакуйте элементы размером до нескольких элементов из файла в buf, в противном случае действуйте так же, как это делает gzread(). Это дублирует интерфейс stdio fread() с type запроса и возврата size_t. Если библиотека определяет size_t, то z_size_t идентичен size_t. Если нет, то z_size_t — это integer type без знака, который может содержать pointer.

  **Форма вызова [`gzwrite`](../../docs/core_catalog/bindings/archive.lm2#L12220):**

  ```lm2
  archive\zlib\gzwrite(input_file input_buf input_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  gzfread() возвращает количество прочитанных полных элементов размера size или ноль, если был достигнут конец файла и полный элемент не удалось прочитать, или если произошла ошибка.  Если возвращается ноль, необходимо обратиться к gzerror(), чтобы определить, произошла ли ошибка.  Если какие-то данные были прочитаны до ошибки, то эти данные возвращаются до тех пор, пока не будут исчерпаны, после чего следующий вызов вернет ноль, а gzerror() сообщит об ошибке.  Если умножение размера и числа переполняется, т. е. товар не помещается в z_size_t, то ничего не считывается, возвращается ноль и устанавливается состояние ошибки Z_STREAM_ERROR.

  В случае, если достигнут конец файла и в конце доступен только частичный элемент, т. е. оставшаяся длина несжатых данных не кратна размеру, тогда последний частичный элемент все равно считывается в buf и устанавливается flag конца файла.  Длина прочитанного частичного элемента не указывается, но ее можно определить по результату gztell().  Это поведение такое же, как и у реализаций fread() в обычных библиотеках. Это может привести к потере данных, если использовать размер != 1 при чтении одновременно записываемого файла или неблокирующего файла. В этом случае вместо этого используйте size == 1 или gzread().

  -- см. zlib.h --

  </details>

  **Реализация C:** [gzwrite.c:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzwrite.c&lang=ru#line-270)

  Источник: [gzwrite.c:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzwrite.c&lang=ru#line-269) · [zlib.h:1498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=ru#line-1498) · [Адаптер LMX: archive.lm2:12207](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-12207)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_941515acb3004feb).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)

- [`archive\zipWriteInFileInZip`](../../docs/core_catalog/bindings/archive.lm2#L11475)

  То же, что zipOpenNewFileInZip4, за исключением versionMadeBy: значение для версии, созданной по field flag: значение для field flag (будет добавлена информация об уровне сжатия)

  **Форма вызова [`zipWriteInFileInZip`](../../docs/core_catalog/bindings/archive.lm2#L11475):**

  ```lm2
  archive\minizip\zipWriteInFileInZip(input_file input_buf input_len)
  ```

  **Реализация C:** [zip.c:1628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=ru#line-1628)

  Источник: [zip.h:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.h&lang=ru#line-308) · [Адаптер LMX: archive.lm2:11464](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11464) · [zip.h:315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.h&lang=ru#line-315) · [Адаптер LMX: archive.lm2:11464](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11464)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_47af86519d9a5e47).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)

### Буферы и поиск повторов

| Аргументы | Назначение и использование |
| --- | --- |
| `file` | Открытый архив, его поток или путь к файлу. Операции над текущей записью используют тот же архив, в котором она была открыта. |
| `size`, `buf` | Буфер содержимого и его размер в байтах. Для read предоставляют место для данных, для write — записываемые данные. |
| `p`, `lz4fRead`, `file`, `fp`, `lz4fWrite` | Состояние файла, потока или поиска совпадений. Передают объект, подготовленный соответствующим open/init, и сохраняют его между последовательными операциями. |
| `distances`, `num`, `lim`, `lookahead`, `offset`, `origin` | Для match-finder distances принимает найденные длины и расстояния, num задаёт число пропускаемых позиций. В seek-операциях offset и origin задают новую позицию потока. |
| `pImage`, `w`, `h`, `num_chans`, `pLen_out`, `flip` | Для PNG-помощника задают пиксели, ширину, высоту, число каналов и направление строк; pLen_out принимает длину полученного изображения. |

- [`archive\Bt3Zip_MatchFinder_GetMatches`](../../docs/core_catalog/bindings/archive.lm2#L5527)

  **Форма вызова [`Bt3Zip_MatchFinder_GetMatches`](../../docs/core_catalog/bindings/archive.lm2#L5527):**

  ```lm2
  archive\lzma_sdk\Bt3Zip_MatchFinder_GetMatches(input_p input_distances)
  ```

  Источник: [LzFind.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzFind.h&lang=ru#line-150) · [Адаптер LMX: archive.lm2:5519](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-5519)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_f66efaa964e1378f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Bt3Zip_MatchFinder_Skip`](../../docs/core_catalog/bindings/archive.lm2#L5478)

  **Форма вызова [`Bt3Zip_MatchFinder_Skip`](../../docs/core_catalog/bindings/archive.lm2#L5478):**

  ```lm2
  archive\lzma_sdk\Bt3Zip_MatchFinder_Skip(input_p input_num)
  ```

  Источник: [LzFind.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzFind.h&lang=ru#line-153) · [Адаптер LMX: archive.lm2:5472](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-5472)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_f5de13fc57269c4c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Buf_Create`](../../docs/core_catalog/bindings/archive.lm2#L5162)

  **Форма вызова [`Buf_Create`](../../docs/core_catalog/bindings/archive.lm2#L5162):**

  ```lm2
  archive\lzma_sdk\Buf_Create(input_p input_size input_alloc)
  ```

  **Реализация C:** [7zBuf.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zBuf.c&lang=ru#line-14)

  Источник: [7zBuf.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zBuf.h&lang=ru#line-18) · [Адаптер LMX: archive.lm2:5153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-5153) · [7zBuf.h:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zBuf.h&lang=ru#line-15) · [Адаптер LMX: archive.lm2:5153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-5153)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_0c38f24d9a2682f0).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Buf_Free`](../../docs/core_catalog/bindings/archive.lm2#L5148)

  **Форма вызова [`Buf_Free`](../../docs/core_catalog/bindings/archive.lm2#L5148):**

  ```lm2
  archive\lzma_sdk\Buf_Free(input_p input_alloc)
  ```

  **Реализация C:** [7zBuf.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zBuf.c&lang=ru#line-31)

  Источник: [7zBuf.h:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zBuf.h&lang=ru#line-19) · [Адаптер LMX: archive.lm2:5142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-5142) · [7zBuf.h:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zBuf.h&lang=ru#line-15) · [Адаптер LMX: archive.lm2:5142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-5142)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_1b70b6dc7a2d51c0).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Buf_Init`](../../docs/core_catalog/bindings/archive.lm2#L6788)

  7zBuf.c — Байтовый buffer 2017-04-03 : Игорь Павлов: Общественное достояние

  **Форма вызова [`Buf_Init`](../../docs/core_catalog/bindings/archive.lm2#L6788):**

  ```lm2
  archive\lzma_sdk\Buf_Init(input_p)
  ```

  **Реализация C:** [7zBuf.c:8](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zBuf.c&lang=ru#line-8)

  Источник: [7zBuf.c:1](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zBuf.c&lang=ru#line-1) · [7zBuf.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zBuf.h&lang=ru#line-17) · [Адаптер LMX: archive.lm2:6783](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-6783)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_63c5cf29c35b6006).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\DynBuf_Construct`](../../docs/core_catalog/bindings/archive.lm2#L6826)

  7zBuf2.c -- Байтовый buffer 2017-04-03 : Игорь Павлов : Общественное достояние

  **Форма вызова [`DynBuf_Construct`](../../docs/core_catalog/bindings/archive.lm2#L6826):**

  ```lm2
  archive\lzma_sdk\DynBuf_Construct(input_p)
  ```

  **Реализация C:** [7zBuf2.c:10](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zBuf2.c&lang=ru#line-10)

  Источник: [7zBuf2.c:1](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zBuf2.c&lang=ru#line-1) · [7zBuf.h:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zBuf.h&lang=ru#line-28) · [Адаптер LMX: archive.lm2:6821](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-6821)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_c48af674e304c716).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\DynBuf_Free`](../../docs/core_catalog/bindings/archive.lm2#L5173)

  **Форма вызова [`DynBuf_Free`](../../docs/core_catalog/bindings/archive.lm2#L5173):**

  ```lm2
  archive\lzma_sdk\DynBuf_Free(input_p input_alloc)
  ```

  **Реализация C:** [7zBuf2.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zBuf2.c&lang=ru#line-46)

  Источник: [7zBuf.h:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zBuf.h&lang=ru#line-31) · [Адаптер LMX: archive.lm2:5167](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-5167) · [7zBuf.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zBuf.h&lang=ru#line-26) · [Адаптер LMX: archive.lm2:5167](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-5167)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_80f32b08facb9c83).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\DynBuf_SeekToBeg`](../../docs/core_catalog/bindings/archive.lm2#L6831)

  **Форма вызова [`DynBuf_SeekToBeg`](../../docs/core_catalog/bindings/archive.lm2#L6831):**

  ```lm2
  archive\lzma_sdk\DynBuf_SeekToBeg(input_p)
  ```

  **Реализация C:** [7zBuf2.c:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zBuf2.c&lang=ru#line-17)

  Источник: [7zBuf.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zBuf.h&lang=ru#line-29) · [Адаптер LMX: archive.lm2:6821](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-6821) · [7zBuf.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zBuf.h&lang=ru#line-26) · [Адаптер LMX: archive.lm2:6821](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-6821)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_14104f65dd6358ab).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\DynBuf_Write`](../../docs/core_catalog/bindings/archive.lm2#L5189)

  **Форма вызова [`DynBuf_Write`](../../docs/core_catalog/bindings/archive.lm2#L5189):**

  ```lm2
  archive\lzma_sdk\DynBuf_Write(input_p input_buf input_size input_alloc)
  ```

  **Реализация C:** [7zBuf2.c:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zBuf2.c&lang=ru#line-22)

  Источник: [7zBuf.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zBuf.h&lang=ru#line-30) · [Адаптер LMX: archive.lm2:5178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-5178) · [7zBuf.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zBuf.h&lang=ru#line-26) · [Адаптер LMX: archive.lm2:5178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-5178)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_98a720ba8fdfaefb).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Hc3Zip_MatchFinder_GetMatches`](../../docs/core_catalog/bindings/archive.lm2#L5534)

  **Форма вызова [`Hc3Zip_MatchFinder_GetMatches`](../../docs/core_catalog/bindings/archive.lm2#L5534):**

  ```lm2
  archive\lzma_sdk\Hc3Zip_MatchFinder_GetMatches(input_p input_distances)
  ```

  Источник: [LzFind.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzFind.h&lang=ru#line-151) · [Адаптер LMX: archive.lm2:5519](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-5519)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_5d5cb52426b75b50).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Hc3Zip_MatchFinder_Skip`](../../docs/core_catalog/bindings/archive.lm2#L5484)

  **Форма вызова [`Hc3Zip_MatchFinder_Skip`](../../docs/core_catalog/bindings/archive.lm2#L5484):**

  ```lm2
  archive\lzma_sdk\Hc3Zip_MatchFinder_Skip(input_p input_num)
  ```

  Источник: [LzFind.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzFind.h&lang=ru#line-154) · [Адаптер LMX: archive.lm2:5472](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-5472)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_3dc5590b434607c3).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\LZ4F_read`](../../docs/core_catalog/bindings/archive.lm2#L1900)

  Считайте содержимое lz4file в buffer. `lz4f` должен использовать LZ4_readOpen для установки первым. `buf` читает buffer данных. `size` Размер buffer чтения данных.

  **Результат:** : количество прочитанных byte, 0 в конце файла или error code (можно проверить с помощью LZ4F_isError()).
  Файл, заканчивающийся внутри фрейма (усеченный), считается ошибкой (ERROR_io_read).
  После ошибки декодирования (поврежденные данные) он продолжает возвращать эту ошибку до тех пор, пока не будет выполнен обратный вызов LZ4F_seek().

  **Форма вызова [`LZ4F_read`](../../docs/core_catalog/bindings/archive.lm2#L1900):**

  ```lm2
  archive\lz4\LZ4F_read(input_lz4fRead input_buf input_size)
  ```

  **Реализация C:** [lz4file.c:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4file.c&lang=ru#line-292)

  Источник: [lz4file.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4file.h&lang=ru#line-74) · [Адаптер LMX: archive.lm2:1886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-1886) · [lz4file.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4file.h&lang=ru#line-83) · [Адаптер LMX: archive.lm2:1886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-1886)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_be6f4b92f91ba64e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4](https://github.com/lz4/lz4)

- [`archive\LZ4F_readClose`](../../docs/core_catalog/bindings/archive.lm2#L2778)

  Закройте handle lz4file. `lz4f` должен использовать LZ4_readOpen для установки первым.

  **Форма вызова [`LZ4F_readClose`](../../docs/core_catalog/bindings/archive.lm2#L2778):**

  ```lm2
  archive\lz4\LZ4F_readClose(input_lz4fRead)
  ```

  **Реализация C:** [lz4file.c:448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4file.c&lang=ru#line-448)

  Источник: [lz4file.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4file.h&lang=ru#line-104) · [Адаптер LMX: archive.lm2:2772](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-2772) · [lz4file.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4file.h&lang=ru#line-108) · [Адаптер LMX: archive.lm2:2772](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-2772)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_67cb41926cdfbb18).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4](https://github.com/lz4/lz4)

- [`archive\LZ4F_readOpen`](../../docs/core_catalog/bindings/archive.lm2#L2515)

  Открывает файл LZ4 для чтения. Обратите внимание, что handle FILE* `fp` должен быть открыт в двоичном режиме.

  **Результат:** LZ4F_OK_NoError в случае успеха или error code в случае неудачи.
  Можно протестировать с помощью LZ4F_isError().

  **Форма вызова [`LZ4F_readOpen`](../../docs/core_catalog/bindings/archive.lm2#L2515):**

  ```lm2
  archive\lz4\LZ4F_readOpen(input_lz4fRead input_fp)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  примечание: после завершения необходимо закрыть с помощью LZ4F_readClose().

  </details>

  **Реализация C:** [lz4file.c:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4file.c&lang=ru#line-222)

  Источник: [lz4file.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4file.h&lang=ru#line-51) · [Адаптер LMX: archive.lm2:2504](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-2504) · [lz4file.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4file.h&lang=ru#line-66) · [Адаптер LMX: archive.lm2:2504](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-2504)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_32e69b164d929bb7).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4](https://github.com/lz4/lz4)

- [`archive\LZ4F_readOpen_advanced`](../../docs/core_catalog/bindings/archive.lm2#L2532)

  v1.11.0+ То же, что и LZ4F_readOpen(), со всеми выделениями, выполняемыми @customMem : handle, его buffer и context распаковки, вплоть до LZ4F_readClose().

  **Форма вызова [`LZ4F_readOpen_advanced`](../../docs/core_catalog/bindings/archive.lm2#L2532):**

  ```lm2
  archive\lz4\LZ4F_readOpen_advanced(input_lz4fRead input_fp input_customMem)
  ```

  **Реализация C:** [lz4file.c:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4file.c&lang=ru#line-180)

  Источник: [lz4file.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4file.h&lang=ru#line-68) · [Адаптер LMX: archive.lm2:2520](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-2520) · [lz4file.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4file.h&lang=ru#line-72) · [Адаптер LMX: archive.lm2:2520](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-2520)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_027bf0813a7a4eb3).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4](https://github.com/lz4/lz4)

- [`archive\LZ4F_seek`](../../docs/core_catalog/bindings/archive.lm2#L1881)

  v1.11.0+ Перемещает позицию чтения в декодированных данных, например fseek(). : SEEK_SET (с начала) или SEEK_CUR (с текущей позиции).

  **Результат:** : 0 в случае успеха или error code (можно проверить с помощью LZ4F_isError()).
  Поиск за пределами декодированных данных останавливается в конце и возвращает ошибку.

  **Форма вызова [`LZ4F_seek`](../../docs/core_catalog/bindings/archive.lm2#L1881):**

  ```lm2
  archive\lz4\LZ4F_seek(input_lz4fRead input_offset input_origin)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  v1.11.0+ Перемещает позицию чтения в декодированных данных, например fseek(). : SEEK_SET (с начала) или SEEK_CUR (с текущей позиции). SEEK_END не поддерживается. Поиск вперед декодирует и отбрасывает данные до запрошенной позиции. Для поиска назад требуется, чтобы FILE* был доступным для поиска: декодирование возобновляется с ближайшей предыдущей точки возобновления, записываемой автоматически во время чтения: начинается frame, и блок начинается внутри frame с использованием независимых блоков. Внутри frame, использующих связанные блоки, декодирование возобновляется с начала frame: отдавайте предпочтение независимым блокам для файлов, предназначенных для произвольного доступа.

  </details>

  **Реализация C:** [lz4file.c:397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4file.c&lang=ru#line-397)

  Источник: [lz4file.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4file.h&lang=ru#line-85) · [Адаптер LMX: archive.lm2:1866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-1866) · [lz4file.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4file.h&lang=ru#line-97) · [Адаптер LMX: archive.lm2:1866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-1866)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_66bf90bcd786c72d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4](https://github.com/lz4/lz4)

- [`archive\LZ4F_tell`](../../docs/core_catalog/bindings/archive.lm2#L2889)

  v1.11.0+

  **Результат:** : текущая позиция чтения в декодированных данных.

  **Форма вызова [`LZ4F_tell`](../../docs/core_catalog/bindings/archive.lm2#L2889):**

  ```lm2
  archive\lz4\LZ4F_tell(input_lz4fRead)
  ```

  <a id="worked-capi_c34335bc4eeab175"></a>
  **Пример на LMX · `LZ4F_tell`**

  Сверим ответ `LZ4F_tell` с контрольным значением `expected` того же типа.

  ```lm2
  observed :ulonglong archive\lz4\LZ4F_tell(lz4fRead)
  matches :int (observed = expected)
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  **Реализация C:** [lz4file.c:443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4file.c&lang=ru#line-443)

  Источник: [lz4file.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4file.h&lang=ru#line-99) · [Адаптер LMX: archive.lm2:2881](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-2881) · [lz4file.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4file.h&lang=ru#line-102) · [Адаптер LMX: archive.lm2:2881](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-2881)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_c34335bc4eeab175).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4](https://github.com/lz4/lz4)

- [`archive\LZ4F_write`](../../docs/core_catalog/bindings/archive.lm2#L2201)

  buffer записи в lz4file. `lz4f` должен использовать LZ4F_writeOpen для установки первым. `buf` buffer записи данных. `size` Размер buffer данных записи.

  **Форма вызова [`LZ4F_write`](../../docs/core_catalog/bindings/archive.lm2#L2201):**

  ```lm2
  archive\lz4\LZ4F_write(input_lz4fWrite input_buf input_size)
  ```

  **Реализация C:** [lz4file.c:558](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4file.c&lang=ru#line-558)

  Источник: [lz4file.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4file.h&lang=ru#line-136) · [Адаптер LMX: archive.lm2:2190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-2190) · [lz4file.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4file.h&lang=ru#line-142) · [Адаптер LMX: archive.lm2:2190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-2190)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_f695ee67bdc6b0ed).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4](https://github.com/lz4/lz4)

- [`archive\LZ4F_writeClose`](../../docs/core_catalog/bindings/archive.lm2#L2833)

  Закройте handle lz4file. `lz4f` должен использовать LZ4F_writeOpen для установки первым.

  **Результат:** LZ4F_OK_NoError в случае успеха или error code в случае сбоя, включая код из предыдущего LZ4F_write() : тогда frame будет неполным.
  Ресурсы освобождаются во всех случаях.

  **Форма вызова [`LZ4F_writeClose`](../../docs/core_catalog/bindings/archive.lm2#L2833):**

  ```lm2
  archive\lz4\LZ4F_writeClose(input_lz4fWrite)
  ```

  **Реализация C:** [lz4file.c:593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4file.c&lang=ru#line-593)

  Источник: [lz4file.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4file.h&lang=ru#line-144) · [Адаптер LMX: archive.lm2:2825](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-2825) · [lz4file.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4file.h&lang=ru#line-151) · [Адаптер LMX: archive.lm2:2825](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-2825)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_ca77e4e57f45a637).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4](https://github.com/lz4/lz4)

- [`archive\LZ4F_writeOpen`](../../docs/core_catalog/bindings/archive.lm2#L2551)

  Открывает файл LZ4 для записи. Обратите внимание, что handle FILE* `fp` должен быть открыт в двоичном режиме записи.

  **Результат:** LZ4F_OK_NoError в случае успеха или error code в случае неудачи.
  Можно протестировать с помощью LZ4F_isError().

  **Форма вызова [`LZ4F_writeOpen`](../../docs/core_catalog/bindings/archive.lm2#L2551):**

  ```lm2
  archive\lz4\LZ4F_writeOpen(input_lz4fWrite input_fp input_prefsPtr)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  примечание: после завершения необходимо закрыть с помощью LZ4F_writeClose().

  </details>

  **Реализация C:** [lz4file.c:553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4file.c&lang=ru#line-553)

  Источник: [lz4file.h:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4file.h&lang=ru#line-112) · [Адаптер LMX: archive.lm2:2537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-2537) · [lz4file.h:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4file.h&lang=ru#line-127) · [Адаптер LMX: archive.lm2:2537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-2537)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_9f7c9d1543b4b367).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4](https://github.com/lz4/lz4)

- [`archive\LZ4F_writeOpen_advanced`](../../docs/core_catalog/bindings/archive.lm2#L2571)

  v1.11.0+ То же, что и LZ4F_writeOpen(), со всеми выделениями, выполняемыми @customMem : handle, его buffer и context сжатия, вплоть до LZ4F_writeClose().

  **Форма вызова [`LZ4F_writeOpen_advanced`](../../docs/core_catalog/bindings/archive.lm2#L2571):**

  ```lm2
  archive\lz4\LZ4F_writeOpen_advanced(input_lz4fWrite input_fp input_prefsPtr input_customMem)
  ```

  **Реализация C:** [lz4file.c:497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4file.c&lang=ru#line-497)

  Источник: [lz4file.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4file.h&lang=ru#line-129) · [Адаптер LMX: archive.lm2:2556](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-2556) · [lz4file.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4file.h&lang=ru#line-133) · [Адаптер LMX: archive.lm2:2556](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-2556)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_01133ac1c3853fb0).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4](https://github.com/lz4/lz4)

- [`archive\LookToRead2_CreateVTable`](../../docs/core_catalog/bindings/archive.lm2#L5201)

  **Форма вызова [`LookToRead2_CreateVTable`](../../docs/core_catalog/bindings/archive.lm2#L5201):**

  ```lm2
  archive\lzma_sdk\LookToRead2_CreateVTable(input_p input_lookahead)
  ```

  **Реализация C:** [7zStream.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zStream.c&lang=ru#line-167)

  Источник: [7zTypes.h:423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zTypes.h&lang=ru#line-423) · [Адаптер LMX: archive.lm2:5194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-5194) · [7zTypes.h:421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zTypes.h&lang=ru#line-421) · [Адаптер LMX: archive.lm2:5194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-5194)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_e185c0c5cb4c4dcc).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Ppmd7z_EncodeSymbols`](../../docs/core_catalog/bindings/archive.lm2#L5622)

  void Ppmd7z_EncodeSymbol(CPpmd7 *p, int symbol);

  **Форма вызова [`Ppmd7z_EncodeSymbols`](../../docs/core_catalog/bindings/archive.lm2#L5622):**

  ```lm2
  archive\lzma_sdk\Ppmd7z_EncodeSymbols(input_p input_buf input_lim)
  ```

  Источник: [Ppmd7.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FPpmd7.h&lang=ru#line-176) · [Адаптер LMX: archive.lm2:5614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-5614) · [Ppmd7.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FPpmd7.h&lang=ru#line-177) · [Адаптер LMX: archive.lm2:5614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-5614)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_cffad1c5bc3d1803).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Ppmd7z_Flush_RangeEnc`](../../docs/core_catalog/bindings/archive.lm2#L7177)

  **Форма вызова [`Ppmd7z_Flush_RangeEnc`](../../docs/core_catalog/bindings/archive.lm2#L7177):**

  ```lm2
  archive\lzma_sdk\Ppmd7z_Flush_RangeEnc(input_p)
  ```

  Источник: [Ppmd7.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FPpmd7.h&lang=ru#line-175) · [Адаптер LMX: archive.lm2:7151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-7151)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_7a7443e8c6e09c65).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Ppmd7z_Init_RangeEnc`](../../docs/core_catalog/bindings/archive.lm2#L7182)

  **Форма вызова [`Ppmd7z_Init_RangeEnc`](../../docs/core_catalog/bindings/archive.lm2#L7182):**

  ```lm2
  archive\lzma_sdk\Ppmd7z_Init_RangeEnc(input_p)
  ```

  Источник: [Ppmd7.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FPpmd7.h&lang=ru#line-174) · [Адаптер LMX: archive.lm2:7151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-7151)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_dc4661165c5a4a2b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\SecToLook_CreateVTable`](../../docs/core_catalog/bindings/archive.lm2#L7210)

  **Форма вызова [`SecToLook_CreateVTable`](../../docs/core_catalog/bindings/archive.lm2#L7210):**

  ```lm2
  archive\lzma_sdk\SecToLook_CreateVTable(input_p)
  ```

  **Реализация C:** [7zStream.c:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zStream.c&lang=ru#line-185)

  Источник: [7zTypes.h:434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zTypes.h&lang=ru#line-434) · [Адаптер LMX: archive.lm2:7206](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-7206) · [7zTypes.h:432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zTypes.h&lang=ru#line-432) · [Адаптер LMX: archive.lm2:7206](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-7206)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_c83bc8c5436dd03e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\SecToRead_CreateVTable`](../../docs/core_catalog/bindings/archive.lm2#L7219)

  **Форма вызова [`SecToRead_CreateVTable`](../../docs/core_catalog/bindings/archive.lm2#L7219):**

  ```lm2
  archive\lzma_sdk\SecToRead_CreateVTable(input_p)
  ```

  **Реализация C:** [7zStream.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zStream.c&lang=ru#line-196)

  Источник: [7zTypes.h:444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zTypes.h&lang=ru#line-444) · [Адаптер LMX: archive.lm2:7215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-7215) · [7zTypes.h:442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zTypes.h&lang=ru#line-442) · [Адаптер LMX: archive.lm2:7215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-7215)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_6c3761bb2a237aab).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\SzAlloc`](../../docs/core_catalog/bindings/archive.lm2#L4677)

  7zAlloc.h -- function распределения 2023-03-04 : Игорь Павлов : Общественное достояние

  **Форма вызова [`SzAlloc`](../../docs/core_catalog/bindings/archive.lm2#L4677):**

  ```lm2
  archive\lzma_sdk\SzAlloc(input_p input_size)
  ```

  **Реализация C:** [7zAlloc.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zAlloc.c&lang=ru#line-38)

  Источник: [7zAlloc.h:1](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zAlloc.h&lang=ru#line-1) · [Адаптер LMX: archive.lm2:4669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-4669) · [7zAlloc.h:11](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zAlloc.h&lang=ru#line-11) · [Адаптер LMX: archive.lm2:4669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-4669)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_46dd6a691edb7b39).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\SzAllocTemp`](../../docs/core_catalog/bindings/archive.lm2#L4665)

  **Форма вызова [`SzAllocTemp`](../../docs/core_catalog/bindings/archive.lm2#L4665):**

  ```lm2
  archive\lzma_sdk\SzAllocTemp(input_p input_size)
  ```

  **Реализация C:** [7zAlloc.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zAlloc.c&lang=ru#line-59)

  Источник: [7zAlloc.h:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zAlloc.h&lang=ru#line-14) · [Адаптер LMX: archive.lm2:4658](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-4658)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_a8513a999a59f4c9).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\SzFree`](../../docs/core_catalog/bindings/archive.lm2#L4647)

  **Форма вызова [`SzFree`](../../docs/core_catalog/bindings/archive.lm2#L4647):**

  ```lm2
  archive\lzma_sdk\SzFree(input_p input_address)
  ```

  **Реализация C:** [7zAlloc.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zAlloc.c&lang=ru#line-49)

  Источник: [7zAlloc.h:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zAlloc.h&lang=ru#line-12) · [Адаптер LMX: archive.lm2:4641](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-4641)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_0fde5807fe2e6492).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\SzFreeTemp`](../../docs/core_catalog/bindings/archive.lm2#L4653)

  **Форма вызова [`SzFreeTemp`](../../docs/core_catalog/bindings/archive.lm2#L4653):**

  ```lm2
  archive\lzma_sdk\SzFreeTemp(input_p input_address)
  ```

  **Реализация C:** [7zAlloc.c:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zAlloc.c&lang=ru#line-75)

  Источник: [7zAlloc.h:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zAlloc.h&lang=ru#line-15) · [Адаптер LMX: archive.lm2:4641](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-4641)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_6380116b057a9c7a).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\SzGetNextFolderItem`](../../docs/core_catalog/bindings/archive.lm2#L5851)

  **Форма вызова [`SzGetNextFolderItem`](../../docs/core_catalog/bindings/archive.lm2#L5851):**

  ```lm2
  archive\lzma_sdk\SzGetNextFolderItem(input_f input_sd)
  ```

  **Реализация C:** [7zArcIn.c:424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zArcIn.c&lang=ru#line-424)

  Источник: [7z.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7z.h&lang=ru#line-54) · [Адаптер LMX: archive.lm2:5844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-5844) · [7z.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7z.h&lang=ru#line-51) · [Адаптер LMX: archive.lm2:5844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-5844)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_b7c78653b4b87f51).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\fill_fopen64_filefunc`](../../docs/core_catalog/bindings/archive.lm2#L11499)

  **Форма вызова [`fill_fopen64_filefunc`](../../docs/core_catalog/bindings/archive.lm2#L11499):**

  ```lm2
  archive\minizip\fill_fopen64_filefunc(input_pzlib_filefunc_def)
  ```

  **Реализация C:** [ioapi.c:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fioapi.c&lang=ru#line-222)

  Источник: [ioapi.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fioapi.h&lang=ru#line-149) · [Адаптер LMX: archive.lm2:11494](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11494)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_f85d4a1843b7361c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)

- [`archive\fill_fopen_filefunc`](../../docs/core_catalog/bindings/archive.lm2#L11509)

  **Форма вызова [`fill_fopen_filefunc`](../../docs/core_catalog/bindings/archive.lm2#L11509):**

  ```lm2
  archive\minizip\fill_fopen_filefunc(input_pzlib_filefunc_def)
  ```

  **Реализация C:** [ioapi.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fioapi.c&lang=ru#line-211)

  Источник: [ioapi.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fioapi.h&lang=ru#line-150) · [Адаптер LMX: archive.lm2:11504](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11504)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_36a8aa57a3417ebf).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)

- [`archive\fill_zlib_filefunc64_32_def_from_filefunc32`](../../docs/core_catalog/bindings/archive.lm2#L10878)

  **Форма вызова [`fill_zlib_filefunc64_32_def_from_filefunc32`](../../docs/core_catalog/bindings/archive.lm2#L10878):**

  ```lm2
  archive\minizip\fill_zlib_filefunc64_32_def_from_filefunc32(input_p_filefunc64_32 input_p_filefunc32)
  ```

  **Реализация C:** [ioapi.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fioapi.c&lang=ru#line-66)

  Источник: [ioapi.h:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fioapi.h&lang=ru#line-173) · [Адаптер LMX: archive.lm2:10871](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10871)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_9bd14a0bfea4b759).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)

- [`archive\tdefl_create_comp_flags_from_zip_params`](../../docs/core_catalog/bindings/archive.lm2#L8308)

  стратегия может быть либо MZ_DEFAULT_STRATEGY, MZ_FILTERED, MZ_HUFFMAN_ONLY, MZ_RLE, , либо MZ_FIXED.

  **Форма вызова [`tdefl_create_comp_flags_from_zip_params`](../../docs/core_catalog/bindings/archive.lm2#L8308):**

  ```lm2
  archive\miniz\tdefl_create_comp_flags_from_zip_params(input_level input_window_bits input_strategy)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  уровень на самом деле может варьироваться от [0,10] (10  — это максимальный уровень "hidden", где нам нужно немного больше сжатия, и это нормально, если пропускная способность для некоторых файлов резко упадет).

  </details>

  **Реализация C:** [miniz_tdef.c:1462](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.c&lang=ru#line-1462)

  Источник: [miniz_tdef.c:1461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.c&lang=ru#line-1461) · [miniz_tdef.h:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.h&lang=ru#line-184) · [Адаптер LMX: archive.lm2:8298](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8298)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_fe101b284fd175d5).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_tdef.h:185 (miniz: tdefl_create_comp_flags_from_zip_params)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.h&lang=ru#line-185) · [Адаптер LMX: archive.lm2:8298](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8298)

- [`archive\tdefl_write_image_to_png_file_in_memory`](../../docs/core_catalog/bindings/archive.lm2#L8427)

  **Форма вызова [`tdefl_write_image_to_png_file_in_memory`](../../docs/core_catalog/bindings/archive.lm2#L8427):**

  ```lm2
  archive\miniz\tdefl_write_image_to_png_file_in_memory(input_pImage input_w input_h input_num_chans input_pLen_out)
  ```

  **Реализация C:** [miniz_tdef.c:1573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.c&lang=ru#line-1573)

  Источник: [miniz_tdef.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.h&lang=ru#line-73) · [Адаптер LMX: archive.lm2:8416](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8416)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_8874763e3c9bfeae).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_tdef.h:73 (miniz: tdefl_write_image_to_png_file_in_memory)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.h&lang=ru#line-73) · [Адаптер LMX: archive.lm2:8416](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8416)

- [`archive\tdefl_write_image_to_png_file_in_memory_ex`](../../docs/core_catalog/bindings/archive.lm2#L8449)

  Вызывающий должен mz_free() вернуть блок heap (который обычно больше *pLen_out), когда он больше не нужен.

  **Форма вызова [`tdefl_write_image_to_png_file_in_memory_ex`](../../docs/core_catalog/bindings/archive.lm2#L8449):**

  ```lm2
  archive\miniz\tdefl_write_image_to_png_file_in_memory_ex(input_pImage input_w input_h input_num_chans input_pLen_out input_level input_flip)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Простая function записи PNG от Алекса Эванса, 2011. Выпущено в общественное достояние: https://gist.github.com/908299,. Дополнительный context: http://altdevblogaday.org/2011/04/06/a-smaller-jpg-encoder/.. На самом деле это модификация исходного кода Алекса, поэтому файлы PNG, сгенерированные этой function, проходят проверку pngcheck.

  </details>

  **Реализация C:** [miniz_tdef.c:1490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.c&lang=ru#line-1490)

  Источник: [miniz_tdef.c:1487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.c&lang=ru#line-1487) · [miniz_tdef.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.h&lang=ru#line-71) · [Адаптер LMX: archive.lm2:8432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8432)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_cb266e447308f882).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_tdef.h:72 (miniz: tdefl_write_image_to_png_file_in_memory_ex)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.h&lang=ru#line-72) · [Адаптер LMX: archive.lm2:8432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8432)

- [`archive\zipAlreadyThere`](../../docs/core_catalog/bindings/archive.lm2#L11181)

  Верните 0, если имя еще не находится в центральном каталоге, 1, если оно есть, -1, если центральный каталог недействителен, -2, если недостаточно memory, или ZIP_PARAMERROR, если файл NULL.

  **Форма вызова [`zipAlreadyThere`](../../docs/core_catalog/bindings/archive.lm2#L11181):**

  ```lm2
  archive\minizip\zipAlreadyThere(input_file input_name)
  ```

  **Реализация C:** [zip.c:470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=ru#line-470)

  Источник: [zip.c:467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=ru#line-467) · [zip.h:335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.h&lang=ru#line-335) · [Адаптер LMX: archive.lm2:11172](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11172)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_117b749d313fa3eb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)

- [`archive\zipClose`](../../docs/core_catalog/bindings/archive.lm2#L11168)

  Закройте текущий файл в zip-файле, для файла, открытого с parameter raw=1 в zipOpenNewFileInZip2 uncompressed_size  и crc32 являются значениями для несжатого размера.

  **Форма вызова [`zipClose`](../../docs/core_catalog/bindings/archive.lm2#L11168):**

  ```lm2
  archive\minizip\zipClose(input_file input_global_comment)
  ```

  **Реализация C:** [zip.c:2107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=ru#line-2107)

  Источник: [zip.h:341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.h&lang=ru#line-341) · [Адаптер LMX: archive.lm2:11159](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11159) · [zip.h:347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.h&lang=ru#line-347) · [Адаптер LMX: archive.lm2:11159](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11159)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_b6ce2a1878178583).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)

- [`archive\zipCloseFileInZip`](../../docs/core_catalog/bindings/archive.lm2#L11606)

  Записать данные в zip-файл

  **Форма вызова [`zipCloseFileInZip`](../../docs/core_catalog/bindings/archive.lm2#L11606):**

  ```lm2
  archive\minizip\zipCloseFileInZip(input_file)
  ```

  **Реализация C:** [zip.c:1979](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=ru#line-1979)

  Источник: [zip.h:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.h&lang=ru#line-318) · [Адаптер LMX: archive.lm2:11600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11600) · [zip.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.h&lang=ru#line-322) · [Адаптер LMX: archive.lm2:11600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11600)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_ba5531c475088d1b).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)

- [`archive\zipCloseFileInZipRaw`](../../docs/core_catalog/bindings/archive.lm2#L11489)

  Закройте текущий файл в zip-файле

  **Форма вызова [`zipCloseFileInZipRaw`](../../docs/core_catalog/bindings/archive.lm2#L11489):**

  ```lm2
  archive\minizip\zipCloseFileInZipRaw(input_file input_uncompressed_size input_crc32)
  ```

  **Реализация C:** [zip.c:1729](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=ru#line-1729)

  Источник: [zip.h:323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.h&lang=ru#line-323) · [Адаптер LMX: archive.lm2:11480](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11480) · [zip.h:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.h&lang=ru#line-327) · [Адаптер LMX: archive.lm2:11480](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11480)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_33523d0cb3332d3e).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)

- [`archive\zipCloseFileInZipRaw64`](../../docs/core_catalog/bindings/archive.lm2#L11154)

  **Форма вызова [`zipCloseFileInZipRaw64`](../../docs/core_catalog/bindings/archive.lm2#L11154):**

  ```lm2
  archive\minizip\zipCloseFileInZipRaw64(input_file input_uncompressed_size input_crc32)
  ```

  **Реализация C:** [zip.c:1733](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=ru#line-1733)

  Источник: [zip.h:331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.h&lang=ru#line-331) · [Адаптер LMX: archive.lm2:11144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11144)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_cbfb00ff16015f23).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)

- [`archive\zipOpen`](../../docs/core_catalog/bindings/archive.lm2#L10698)

  **Форма вызова [`zipOpen`](../../docs/core_catalog/bindings/archive.lm2#L10698):**

  ```lm2
  archive\minizip\zipOpen(input_pathname input_append)
  ```

  **Реализация C:** [zip.c:1131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=ru#line-1131)

  Источник: [zip.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.h&lang=ru#line-117) · [Адаптер LMX: archive.lm2:10690](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10690)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_1cd9d54730ac100a).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)

- [`archive\zipOpen2`](../../docs/core_catalog/bindings/archive.lm2#L10719)

  Примечание. В zip-файле нет function удаления. Если вы хотите удалить файл в zip-файл, вы должны открыть zip-файл и создать другой. Конечно, вы можете использовать чтение и запись RAW, чтобы скопировать файл, который вы не хотели удалять.

  **Форма вызова [`zipOpen2`](../../docs/core_catalog/bindings/archive.lm2#L10719):**

  ```lm2
  archive\minizip\zipOpen2(input_pathname input_append input_globalcomment input_pzlib_filefunc_def)
  ```

  **Реализация C:** [zip.c:1104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=ru#line-1104)

  Источник: [zip.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.h&lang=ru#line-133) · [Адаптер LMX: archive.lm2:10703](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10703) · [zip.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.h&lang=ru#line-138) · [Адаптер LMX: archive.lm2:10703](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10703)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_e6d33797337cf63e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)

- [`archive\zipOpen2_64`](../../docs/core_catalog/bindings/archive.lm2#L10788)

  **Форма вызова [`zipOpen2_64`](../../docs/core_catalog/bindings/archive.lm2#L10788):**

  ```lm2
  archive\minizip\zipOpen2_64(input_pathname input_append input_globalcomment input_pzlib_filefunc_def)
  ```

  **Реализация C:** [zip.c:1115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=ru#line-1115)

  Источник: [zip.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.h&lang=ru#line-143) · [Адаптер LMX: archive.lm2:10773](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10773)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_178e1f0e96ece663).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)

- [`archive\zipOpen3`](../../docs/core_catalog/bindings/archive.lm2#L10768)

  **Форма вызова [`zipOpen3`](../../docs/core_catalog/bindings/archive.lm2#L10768):**

  ```lm2
  archive\minizip\zipOpen3(input_pathname input_append input_globalcomment input_pzlib_filefunc64_32_def)
  ```

  **Реализация C:** [zip.c:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=ru#line-1030)

  Источник: [zip.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.h&lang=ru#line-148) · [Адаптер LMX: archive.lm2:10753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10753)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_f83ead02103c95db).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)

- [`archive\zipOpen64`](../../docs/core_catalog/bindings/archive.lm2#L10748)

  **Форма вызова [`zipOpen64`](../../docs/core_catalog/bindings/archive.lm2#L10748):**

  ```lm2
  archive\minizip\zipOpen64(input_pathname input_append)
  ```

  **Реализация C:** [zip.c:1135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=ru#line-1135)

  Источник: [zip.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.h&lang=ru#line-118) · [Адаптер LMX: archive.lm2:10739](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10739)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_88278fe620d004fc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)

- [`archive\zipRemoveExtraInfoBlock`](../../docs/core_catalog/bindings/archive.lm2#L10818)

  Закройте zip-файл

  **Форма вызова [`zipRemoveExtraInfoBlock`](../../docs/core_catalog/bindings/archive.lm2#L10818):**

  ```lm2
  archive\minizip\zipRemoveExtraInfoBlock(input_pData input_dataLen input_sHeader)
  ```

  **Реализация C:** [zip.c:2177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=ru#line-2177)

  Источник: [zip.h:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.h&lang=ru#line-349) · [Адаптер LMX: archive.lm2:10808](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10808) · [zip.h:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.h&lang=ru#line-354) · [Адаптер LMX: archive.lm2:10808](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10808)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_23b4d34b529f338e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)

[Все группы операторов](../operators.ru.md) · [Архивы и сжатие](archive.ru.md)
