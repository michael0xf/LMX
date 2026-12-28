# Архивные записи и файлы

Архивные записи и файлы — библиотеки LZ4, LZMA SDK, microtar, miniz, MiniZip, zip и zlib.

[Все группы операторов](../operators.ru.md) · [Архивы и сжатие](archive.ru.md)

**Adapter** — метод LMX, который передаёт аргументы функции внешней библиотеки. Таблицы используют имена её параметров. [Имена полей LMX, вызов и результат adapter](../operators.ru.md#adapter-use).

Группа: `archive`.

| Библиотека | Справка | Adapters | Что делает |
| --- | --- | --- | --- |
| zip | [Справка](../../docs/core_catalog/bindings/archives_kuba_zip.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/archives_kuba_zip.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/archive.lm2#L277) | Создание, чтение и дополнение ZIP-архивов через дескриптор архива и явно открытую текущую запись. |
| LZMA SDK | [Справка](../../docs/core_catalog/bindings/archives_lzma_sdk.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/archive.lm2#L3150) | Кодирование LZMA/LZMA2, архивные операции и контрольные суммы. |
| zlib | [Справка](../../docs/core_catalog/bindings/base_zlib.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/base_zlib.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/archive.lm2#L11899) | Сжатие DEFLATE/zlib, контрольные суммы и потоковое состояние. |
| LZ4 | [Справка](../../docs/core_catalog/bindings/systems_lz4.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/archive.lm2#L965) | Быстрое сжатие блоков без потерь. |
| microtar | [Справка](../../docs/core_catalog/bindings/systems_microtar.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/systems_microtar.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/archive.lm2#L8059) | Компактное чтение и запись TAR с явно заданными функциями read, write, seek и close. |
| miniz | [Справка](../../docs/core_catalog/bindings/systems_miniz.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/archive.lm2#L8258) | Deflate, zlib-совместимое сжатие, ZIP и самостоятельные операции контрольных сумм. |
| MiniZip | [Справка](../../docs/core_catalog/bindings/xlsxio_minizip.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/archive.lm2#L10618) | Чтение и запись ZIP-архивов и поиск записей по имени. |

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

- [`archive.mtar_find`](../../docs/core_catalog/bindings/archive.lm2#L8107)

  **Форма вызова [`mtar_find`](../../docs/core_catalog/bindings/archive.lm2#L8107):**

  ```lm2
  archive.microtar\mtar_find(input_tar input_name input_h)
  ```

  **Реализация C:** [microtar.c:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.c&lang=ru#line-244)

  Источник: [microtar.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.h&lang=ru#line-71) · [LMX adapter: archive.lm2:8098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8098)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_microtar.ru.md#method-capi_11a12f4594220cea).

  <a id="reading-method-capi_11a12f4594220cea"></a>

  [По теме: Как archive объединяет файлы и возвращает их при extraction](../read.html?doc=html/reading/archives.ru.md&lang=ru)

- [`archive.mtar_next`](../../docs/core_catalog/bindings/archive.lm2#L8205)

  **Форма вызова [`mtar_next`](../../docs/core_catalog/bindings/archive.lm2#L8205):**

  ```lm2
  archive.microtar\mtar_next(input_tar)
  ```

  **Реализация C:** [microtar.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.c&lang=ru#line-230)

  Источник: [microtar.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.h&lang=ru#line-70) · [LMX adapter: archive.lm2:8190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8190)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_microtar.ru.md#method-capi_d1ae9b003cb45e02).

  <a id="reading-method-capi_d1ae9b003cb45e02"></a>

  [По теме: Как archive объединяет файлы и возвращает их при extraction](../read.html?doc=html/reading/archives.ru.md&lang=ru)

- [`archive.mtar_read_data`](../../docs/core_catalog/bindings/archive.lm2#L8149)

  **Форма вызова [`mtar_read_data`](../../docs/core_catalog/bindings/archive.lm2#L8149):**

  ```lm2
  archive.microtar\mtar_read_data(input_tar input_ptr input_size)
  ```

  **Реализация C:** [microtar.c:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.c&lang=ru#line-290)

  Источник: [microtar.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.h&lang=ru#line-73) · [LMX adapter: archive.lm2:8140](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8140)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_microtar.ru.md#method-capi_423c7d59fa1ed388).

  <a id="reading-method-capi_423c7d59fa1ed388"></a>

  [По теме: Как archive объединяет файлы и возвращает их при extraction](../read.html?doc=html/reading/archives.ru.md&lang=ru)

- [`archive.mtar_read_header`](../../docs/core_catalog/bindings/archive.lm2#L8173)

  **Форма вызова [`mtar_read_header`](../../docs/core_catalog/bindings/archive.lm2#L8173):**

  ```lm2
  archive.microtar\mtar_read_header(input_tar input_h)
  ```

  **Реализация C:** [microtar.c:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.c&lang=ru#line-270)

  Источник: [microtar.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.h&lang=ru#line-72) · [LMX adapter: archive.lm2:8166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8166)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_microtar.ru.md#method-capi_77ed8f2eca2347c3).

  <a id="reading-method-capi_77ed8f2eca2347c3"></a>

  [По теме: Как archive объединяет файлы и возвращает их при extraction](../read.html?doc=html/reading/archives.ru.md&lang=ru)

- [`archive.mtar_write_data`](../../docs/core_catalog/bindings/archive.lm2#L8135)

  **Форма вызова [`mtar_write_data`](../../docs/core_catalog/bindings/archive.lm2#L8135):**

  ```lm2
  archive.microtar\mtar_write_data(input_tar input_data input_size)
  ```

  **Реализация C:** [microtar.c:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.c&lang=ru#line-357)

  Источник: [microtar.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.h&lang=ru#line-78) · [LMX adapter: archive.lm2:8126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8126)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_microtar.ru.md#method-capi_a77791e16179c5fb).

  <a id="reading-method-capi_a77791e16179c5fb"></a>

  [По теме: Как archive объединяет файлы и возвращает их при extraction](../read.html?doc=html/reading/archives.ru.md&lang=ru)

- [`archive.mtar_write_dir_header`](../../docs/core_catalog/bindings/archive.lm2#L8080)

  **Форма вызова [`mtar_write_dir_header`](../../docs/core_catalog/bindings/archive.lm2#L8080):**

  ```lm2
  archive.microtar\mtar_write_dir_header(input_tar input_name)
  ```

  **Реализация C:** [microtar.c:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.c&lang=ru#line-345)

  Источник: [microtar.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.h&lang=ru#line-77) · [LMX adapter: archive.lm2:8073](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8073)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_microtar.ru.md#method-capi_5d1c70396ff66794).

  <a id="reading-method-capi_5d1c70396ff66794"></a>

  [По теме: Как archive объединяет файлы и возвращает их при extraction](../read.html?doc=html/reading/archives.ru.md&lang=ru)

- [`archive.mtar_write_file_header`](../../docs/core_catalog/bindings/archive.lm2#L8121)

  **Форма вызова [`mtar_write_file_header`](../../docs/core_catalog/bindings/archive.lm2#L8121):**

  ```lm2
  archive.microtar\mtar_write_file_header(input_tar input_name input_size)
  ```

  **Реализация C:** [microtar.c:332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.c&lang=ru#line-332)

  Источник: [microtar.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.h&lang=ru#line-76) · [LMX adapter: archive.lm2:8112](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8112)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_microtar.ru.md#method-capi_b20585f4eb9815a5).

  <a id="reading-method-capi_b20585f4eb9815a5"></a>

  [По теме: Как archive объединяет файлы и возвращает их при extraction](../read.html?doc=html/reading/archives.ru.md&lang=ru)

- [`archive.mtar_write_header`](../../docs/core_catalog/bindings/archive.lm2#L8161)

  **Форма вызова [`mtar_write_header`](../../docs/core_catalog/bindings/archive.lm2#L8161):**

  ```lm2
  archive.microtar\mtar_write_header(input_tar input_h)
  ```

  **Реализация C:** [microtar.c:323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.c&lang=ru#line-323)

  Источник: [microtar.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.h&lang=ru#line-75) · [LMX adapter: archive.lm2:8154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8154)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_microtar.ru.md#method-capi_6d312216e6c118e2).

  <a id="reading-method-capi_6d312216e6c118e2"></a>

  [По теме: Как archive объединяет файлы и возвращает их при extraction](../read.html?doc=html/reading/archives.ru.md&lang=ru)

- [`archive.mz_zip_reader_extract_file_iter_new`](../../docs/core_catalog/bindings/archive.lm2#L9054)

  **Форма вызова [`mz_zip_reader_extract_file_iter_new`](../../docs/core_catalog/bindings/archive.lm2#L9054):**

  ```lm2
  archive.miniz\mz_zip_reader_extract_file_iter_new(input_pZip input_pFilename input_flags)
  ```

  **Реализация C:** [miniz_zip.c:2099](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-2099)

  Источник: [miniz_zip.h:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-313) · [LMX adapter: archive.lm2:9044](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9044)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_0a7e6b12cbd734fc).

  <a id="reading-method-capi_0a7e6b12cbd734fc"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.mz_zip_reader_extract_file_to_callback`](../../docs/core_catalog/bindings/archive.lm2#L9026)

  **Форма вызова [`mz_zip_reader_extract_file_to_callback`](../../docs/core_catalog/bindings/archive.lm2#L9026):**

  ```lm2
  archive.miniz\mz_zip_reader_extract_file_to_callback(input_pZip input_pFilename input_pCallback input_pOpaque input_flags)
  ```

  **Реализация C:** [miniz_zip.c:1962](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-1962)

  Источник: [miniz_zip.h:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-309) · [LMX adapter: archive.lm2:9011](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9011)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_3c403419bfe8ba2d).

  <a id="reading-method-capi_3c403419bfe8ba2d"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.mz_zip_reader_extract_file_to_cfile`](../../docs/core_catalog/bindings/archive.lm2#L9136)

  **Форма вызова [`mz_zip_reader_extract_file_to_cfile`](../../docs/core_catalog/bindings/archive.lm2#L9136):**

  ```lm2
  archive.miniz\mz_zip_reader_extract_file_to_cfile(input_pZip input_pArchive_filename input_pFile input_flags)
  ```

  **Реализация C:** [miniz_zip.c:2333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-2333)

  Источник: [miniz_zip.h:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-325) · [LMX adapter: archive.lm2:9124](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9124)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_274a0399d14e2618).

  <a id="reading-method-capi_274a0399d14e2618"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.mz_zip_reader_extract_file_to_file`](../../docs/core_catalog/bindings/archive.lm2#L8843)

  **Форма вызова [`mz_zip_reader_extract_file_to_file`](../../docs/core_catalog/bindings/archive.lm2#L8843):**

  ```lm2
  archive.miniz\mz_zip_reader_extract_file_to_file(input_pZip input_pArchive_filename input_pDst_filename input_flags)
  ```

  **Реализация C:** [miniz_zip.c:2311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-2311)

  Источник: [miniz_zip.h:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-321) · [LMX adapter: archive.lm2:8832](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8832)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_d0ba2680377fa30b).

  <a id="reading-method-capi_d0ba2680377fa30b"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.mz_zip_reader_extract_file_to_heap`](../../docs/core_catalog/bindings/archive.lm2#L9232)

  **Форма вызова [`mz_zip_reader_extract_file_to_heap`](../../docs/core_catalog/bindings/archive.lm2#L9232):**

  ```lm2
  archive.miniz\mz_zip_reader_extract_file_to_heap(input_pZip input_pFilename input_pSize input_flags)
  ```

  **Реализация C:** [miniz_zip.c:1750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-1750)

  Источник: [miniz_zip.h:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-305) · [LMX adapter: archive.lm2:9220](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9220)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_256f055ca4bbe4ac).

  <a id="reading-method-capi_256f055ca4bbe4ac"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.mz_zip_reader_extract_file_to_mem`](../../docs/core_catalog/bindings/archive.lm2#L9191)

  **Форма вызова [`mz_zip_reader_extract_file_to_mem`](../../docs/core_catalog/bindings/archive.lm2#L9191):**

  ```lm2
  archive.miniz\mz_zip_reader_extract_file_to_mem(input_pZip input_pFilename input_pBuf input_buf_size input_flags)
  ```

  **Реализация C:** [miniz_zip.c:1709](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-1709)

  Источник: [miniz_zip.h:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-299) · [LMX adapter: archive.lm2:9177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9177)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_d66a0a92147ec435).

  <a id="reading-method-capi_d66a0a92147ec435"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.mz_zip_reader_extract_file_to_mem_no_alloc`](../../docs/core_catalog/bindings/archive.lm2#L9215)

  **Форма вызова [`mz_zip_reader_extract_file_to_mem_no_alloc`](../../docs/core_catalog/bindings/archive.lm2#L9215):**

  ```lm2
  archive.miniz\mz_zip_reader_extract_file_to_mem_no_alloc(input_pZip input_pFilename input_pBuf input_buf_size input_flags input_pUser_read_buf input_user_read_buf_size)
  ```

  **Реализация C:** [miniz_zip.c:1696](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-1696)

  Источник: [miniz_zip.h:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-295) · [LMX adapter: archive.lm2:9196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9196)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_8bfd2ca7927e2929).

  <a id="reading-method-capi_8bfd2ca7927e2929"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.mz_zip_reader_extract_iter_free`](../../docs/core_catalog/bindings/archive.lm2#L10113)

  **Форма вызова [`mz_zip_reader_extract_iter_free`](../../docs/core_catalog/bindings/archive.lm2#L10113):**

  ```lm2
  archive.miniz\mz_zip_reader_extract_iter_free(input_pState)
  ```

  **Реализация C:** [miniz_zip.c:2228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-2228)

  Источник: [miniz_zip.h:315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-315) · [LMX adapter: archive.lm2:10107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10107)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_1e1886203588749f).

  <a id="reading-method-capi_1e1886203588749f"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.mz_zip_reader_extract_iter_new`](../../docs/core_catalog/bindings/archive.lm2#L9418)

  Итерационное извлечение файла

  **Форма вызова [`mz_zip_reader_extract_iter_new`](../../docs/core_catalog/bindings/archive.lm2#L9418):**

  ```lm2
  archive.miniz\mz_zip_reader_extract_iter_new(input_pZip input_file_index input_flags)
  ```

  **Реализация C:** [miniz_zip.c:1971](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-1971)

  Источник: [miniz_zip.h:311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-311) · [LMX adapter: archive.lm2:9408](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9408) · [miniz_zip.h:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-312) · [LMX adapter: archive.lm2:9408](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9408)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_787cc5e02ce1c355).

  <a id="reading-method-capi_787cc5e02ce1c355"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.mz_zip_reader_extract_iter_read`](../../docs/core_catalog/bindings/archive.lm2#L9653)

  **Форма вызова [`mz_zip_reader_extract_iter_read`](../../docs/core_catalog/bindings/archive.lm2#L9653):**

  ```lm2
  archive.miniz\mz_zip_reader_extract_iter_read(input_pState input_pvBuf input_buf_size)
  ```

  **Реализация C:** [miniz_zip.c:2111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-2111)

  Источник: [miniz_zip.h:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-314) · [LMX adapter: archive.lm2:9643](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9643)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_0ea483ef97211220).

  <a id="reading-method-capi_0ea483ef97211220"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.mz_zip_reader_extract_to_callback`](../../docs/core_catalog/bindings/archive.lm2#L9388)

  Извлекает архивный файл, используя callback для вывода данных файла.

  **Форма вызова [`mz_zip_reader_extract_to_callback`](../../docs/core_catalog/bindings/archive.lm2#L9388):**

  ```lm2
  archive.miniz\mz_zip_reader_extract_to_callback(input_pZip input_file_index input_pCallback input_pOpaque input_flags)
  ```

  **Реализация C:** [miniz_zip.c:1762](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-1762)

  Источник: [miniz_zip.h:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-307) · [LMX adapter: archive.lm2:9372](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9372) · [miniz_zip.h:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-308) · [LMX adapter: archive.lm2:9372](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9372)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_a70757ed9760c2f4).

  <a id="reading-method-capi_a70757ed9760c2f4"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.mz_zip_reader_extract_to_cfile`](../../docs/core_catalog/bindings/archive.lm2#L9436)

  Извлекает архивный файл, начиная с текущей позиции в целевом stream FILE.

  **Форма вызова [`mz_zip_reader_extract_to_cfile`](../../docs/core_catalog/bindings/archive.lm2#L9436):**

  ```lm2
  archive.miniz\mz_zip_reader_extract_to_cfile(input_pZip input_file_index input_File input_flags)
  ```

  **Реализация C:** [miniz_zip.c:2320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-2320)

  Источник: [miniz_zip.h:323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-323) · [LMX adapter: archive.lm2:9423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9423) · [miniz_zip.h:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-324) · [LMX adapter: archive.lm2:9423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9423)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_c50dc4a3c9cd1dc9).

  <a id="reading-method-capi_c50dc4a3c9cd1dc9"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.mz_zip_reader_extract_to_file`](../../docs/core_catalog/bindings/archive.lm2#L9367)

  Эта function извлекает только файлы, а не record каталога архива.

  **Форма вызова [`mz_zip_reader_extract_to_file`](../../docs/core_catalog/bindings/archive.lm2#L9367):**

  ```lm2
  archive.miniz\mz_zip_reader_extract_to_file(input_pZip input_file_index input_pDst_filename input_flags)
  ```

  **Реализация C:** [miniz_zip.c:2277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-2277)

  Источник: [miniz_zip.h:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-319) · [LMX adapter: archive.lm2:9354](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9354) · [miniz_zip.h:320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-320) · [LMX adapter: archive.lm2:9354](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9354)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_1ef9142980cb1ef6).

  <a id="reading-method-capi_1ef9142980cb1ef6"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.mz_zip_reader_extract_to_heap`](../../docs/core_catalog/bindings/archive.lm2#L9533)

  Возвращает NULL и устанавливает последнюю ошибку в случае сбоя.

  **Форма вызова [`mz_zip_reader_extract_to_heap`](../../docs/core_catalog/bindings/archive.lm2#L9533):**

  ```lm2
  archive.miniz\mz_zip_reader_extract_to_heap(input_pZip input_file_index input_pSize input_flags)
  ```

  **Реализация C:** [miniz_zip.c:1714](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-1714)

  Источник: [miniz_zip.h:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-303) · [LMX adapter: archive.lm2:9520](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9520) · [miniz_zip.h:304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-304) · [LMX adapter: archive.lm2:9520](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9520)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_b6d82fc62d83f0ad).

  <a id="reading-method-capi_b6d82fc62d83f0ad"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.mz_zip_reader_extract_to_mem`](../../docs/core_catalog/bindings/archive.lm2#L9456)

  Извлекает архивный файл в buffer memory.

  **Форма вызова [`mz_zip_reader_extract_to_mem`](../../docs/core_catalog/bindings/archive.lm2#L9456):**

  ```lm2
  archive.miniz\mz_zip_reader_extract_to_mem(input_pZip input_file_index input_pBuf input_buf_size input_flags)
  ```

  **Реализация C:** [miniz_zip.c:1704](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-1704)

  Источник: [miniz_zip.h:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-297) · [LMX adapter: archive.lm2:9441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9441) · [miniz_zip.h:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-298) · [LMX adapter: archive.lm2:9441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9441)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_5f7cff571d993140).

  <a id="reading-method-capi_5f7cff571d993140"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.mz_zip_reader_extract_to_mem_no_alloc`](../../docs/core_catalog/bindings/archive.lm2#L9481)

  В stack должно быть как минимум достаточно места для хранения состояния инфлятора (~34 КБ или около того).

  **Форма вызова [`mz_zip_reader_extract_to_mem_no_alloc`](../../docs/core_catalog/bindings/archive.lm2#L9481):**

  ```lm2
  archive.miniz\mz_zip_reader_extract_to_mem_no_alloc(input_pZip input_file_index input_pBuf input_buf_size input_flags input_pUser_read_buf input_user_read_buf_size)
  ```

  **Реализация C:** [miniz_zip.c:1691](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-1691)

  Источник: [miniz_zip.h:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-293) · [LMX adapter: archive.lm2:9461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9461) · [miniz_zip.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-294) · [LMX adapter: archive.lm2:9461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9461)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_4557f8f117573eef).

  <a id="reading-method-capi_4557f8f117573eef"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.mz_zip_writer_add_cfile`](../../docs/core_catalog/bindings/archive.lm2#L9172)

  Аналогично mz_zip_writer_add_file(), за исключением того, что данные файла считываются из указанного stream FILE.

  **Форма вызова [`mz_zip_writer_add_cfile`](../../docs/core_catalog/bindings/archive.lm2#L9172):**

  ```lm2
  archive.miniz\mz_zip_writer_add_cfile(input_pZip input_pArchive_name input_pSrc_file input_max_size input_pFile_time input_pComment input_comment_size input_level_and_flags input_user_extra_data_local input_user_extra_data_local_len input_user_extra_data_central input_user_extra_data_central_len)
  ```

  **Реализация C:** [miniz_zip.c:3925](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-3925)

  Источник: [miniz_zip.h:408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-408) · [LMX adapter: archive.lm2:9141](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9141) · [miniz_zip.h:409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-409) · [LMX adapter: archive.lm2:9141](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9141)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_4b395dcb01a81447).

  <a id="reading-method-capi_4b395dcb01a81447"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.mz_zip_writer_add_file`](../../docs/core_catalog/bindings/archive.lm2#L8827)

  level_and_flags — уровень сжатия (0-10, см. MZ_BEST_SPEED, MZ_BEST_COMPRESSION, etc.) логически OR с нулевым или более mz_zip_flags или просто установленным на MZ_DEFAULT_COMPRESSION.

  **Форма вызова [`mz_zip_writer_add_file`](../../docs/core_catalog/bindings/archive.lm2#L8827):**

  ```lm2
  archive.miniz\mz_zip_writer_add_file(input_pZip input_pArchive_name input_pSrc_filename input_pComment input_comment_size input_level_and_flags)
  ```

  **Реализация C:** [miniz_zip.c:3932](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-3932)

  Источник: [miniz_zip.h:405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-405) · [LMX adapter: archive.lm2:8808](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8808) · [miniz_zip.h:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-406) · [LMX adapter: archive.lm2:8808](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8808)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_9c7988bc4af24edd).

  <a id="reading-method-capi_9c7988bc4af24edd"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.mz_zip_writer_add_from_zip_reader`](../../docs/core_catalog/bindings/archive.lm2#L9595)

  Эта function полностью клонирует сжатые данные исходного файла (без повторного сжатия), а также его полное имя файла, дополнительные данные (она может добавлять или изменять field дополнительных данных локального заголовка zip64) и необязательный descriptor, следующий за сжатыми данными.

  **Форма вызова [`mz_zip_writer_add_from_zip_reader`](../../docs/core_catalog/bindings/archive.lm2#L9595):**

  ```lm2
  archive.miniz\mz_zip_writer_add_from_zip_reader(input_pZip input_pSource_zip input_src_file_index)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  TODO: Эта функция теперь чертовски сложна из-за zip64, разделить ее?

  </details>

  **Реализация C:** [miniz_zip.c:4044](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-4044)

  Источник: [miniz_zip.c:4043](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-4043) · [miniz_zip.h:415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-415) · [LMX adapter: archive.lm2:9584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9584)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_f8f87816cfd0bfa6).

  <a id="reading-method-capi_f8f87816cfd0bfa6"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.mz_zip_writer_add_mem`](../../docs/core_catalog/bindings/archive.lm2#L8967)

  level_and_flags — уровень сжатия (0-10, см. MZ_BEST_SPEED, MZ_BEST_COMPRESSION, etc.) логически OR с нулевым или более mz_zip_flags или просто установленным на MZ_DEFAULT_COMPRESSION.

  **Форма вызова [`mz_zip_writer_add_mem`](../../docs/core_catalog/bindings/archive.lm2#L8967):**

  ```lm2
  archive.miniz\mz_zip_writer_add_mem(input_pZip input_pArchive_name input_pBuf input_buf_size input_level_and_flags)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  TODO: pArchive_name  — это ужасное имя!

  </details>

  **Реализация C:** [miniz_zip.c:3081](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-3081)

  Источник: [miniz_zip.c:3080](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-3080) · [miniz_zip.h:385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-385) · [LMX adapter: archive.lm2:8950](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8950)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_ad54bcfb5a8e1925).

  <a id="reading-method-capi_ad54bcfb5a8e1925"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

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
          archive.miniz\mz_zip_archive: writer reader
          standard.memset(@writer 0 sizeof(writer))
          standard.memset(@reader 0 sizeof(reader))
          zipData :@ 0
          zipSize :size_t 0
          if: archive.mz_zip_writer_init_heap(@writer 0 0) = 0
              return: 1
          ok :int archive.mz_zip_writer_add_mem(@writer @entryName[0] @payload[0] 12 9)
          if: ok != 0
              ok := archive.mz_zip_writer_finalize_heap_archive(@writer @zipData @zipSize)
          closed :int archive.mz_zip_writer_end(@writer)
          if: ok = 0 || closed = 0
              archive.mz_free(zipData)
              return: 1
          if: archive.mz_zip_reader_init_mem(@reader zipData zipSize 0) = 0
              archive.mz_free(zipData)
              return: 1
          index :int archive.mz_zip_reader_locate_file(@reader @entryName[0] 0 0)
          restored :[12]char
          ok := index >= 0
          if: ok != 0
              ok := archive.mz_zip_reader_extract_to_mem(@reader index @restored[0] 12 0)
          if: ok != 0
              ok := standard.memcmp(@restored[0] @payload[0] 12) = 0
          if: archive.mz_zip_reader_locate_file(@reader @missingName[0] 0 0) >= 0
              ok := 0
          closed := archive.mz_zip_reader_end(@reader)
          archive.mz_free(zipData)
          if: ok = 0 || closed = 0
              return: 1
          standard.puts("miniz-memory-zip: ok")
          return: 0
  ```

  Прочитанные 12 байтов совпадают с исходным текстом; поиск отсутствующего имени возвращает отказ. Писатель, читатель и буфер архива освобождаются отдельно.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fminiz-memory-zip.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fminiz-memory-zip.lm3&lang=ru&ref=main#line-1)

- [`archive.mz_zip_writer_add_mem_ex`](../../docs/core_catalog/bindings/archive.lm2#L8905)

  uncomp_size/uncomp_crc32 ar используется только в том случае, если указан flag MZ_ZIP_FLAG_COMPRESSED_DATA.

  **Форма вызова [`mz_zip_writer_add_mem_ex`](../../docs/core_catalog/bindings/archive.lm2#L8905):**

  ```lm2
  archive.miniz\mz_zip_writer_add_mem_ex(input_pZip input_pArchive_name input_pBuf input_buf_size input_pComment input_comment_size input_level_and_flags input_uncomp_size input_uncomp_crc32)
  ```

  **Реализация C:** [miniz_zip.c:3260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-3260)

  Источник: [miniz_zip.h:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-389) · [LMX adapter: archive.lm2:8880](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8880) · [miniz_zip.h:390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-390) · [LMX adapter: archive.lm2:8880](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8880)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_ef1b429c0f61b7f1).

  <a id="reading-method-capi_ef1b429c0f61b7f1"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.mz_zip_writer_add_mem_ex_v2`](../../docs/core_catalog/bindings/archive.lm2#L8945)

  **Форма вызова [`mz_zip_writer_add_mem_ex_v2`](../../docs/core_catalog/bindings/archive.lm2#L8945):**

  ```lm2
  archive.miniz\mz_zip_writer_add_mem_ex_v2(input_pZip input_pArchive_name input_pBuf input_buf_size input_pComment input_comment_size input_level_and_flags input_uncomp_size input_uncomp_crc32 input_last_modified input_user_extra_data_local input_user_extra_data_local_len input_user_extra_data_central input_user_extra_data_central_len)
  ```

  **Реализация C:** [miniz_zip.c:3266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-3266)

  Источник: [miniz_zip.h:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-393) · [LMX adapter: archive.lm2:8910](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8910)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_c56c3269c554a3e3).

  <a id="reading-method-capi_c56c3269c554a3e3"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.mz_zip_writer_add_read_buf_callback`](../../docs/core_catalog/bindings/archive.lm2#L9006)

  Данные файла передаются через callback чтения. Пользователь mz_zip_writer_add_(c)file для непосредственного добавления файла.

  **Форма вызова [`mz_zip_writer_add_read_buf_callback`](../../docs/core_catalog/bindings/archive.lm2#L9006):**

  ```lm2
  archive.miniz\mz_zip_writer_add_read_buf_callback(input_pZip input_pArchive_name input_read_callback input_callback_opaque input_max_size input_pFile_time input_pComment input_comment_size input_level_and_flags input_user_extra_data_local input_user_extra_data_local_len input_user_extra_data_central input_user_extra_data_central_len)
  ```

  **Реализация C:** [miniz_zip.c:3552](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-3552)

  Источник: [miniz_zip.h:398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-398) · [LMX adapter: archive.lm2:8972](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8972) · [miniz_zip.h:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-399) · [LMX adapter: archive.lm2:8972](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8972)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_dc9aa06dd54011f6).

  <a id="reading-method-capi_dc9aa06dd54011f6"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.unzCloseCurrentFile`](../../docs/core_catalog/bindings/archive.lm2#L11549)

  То же, что и unzOpenCurrentFile, но открыть файл для чтения в необработанном виде (не распаковать). Если method raw==1 получит method сжатия, *level получит уровень сжатия.

  **Форма вызова [`unzCloseCurrentFile`](../../docs/core_catalog/bindings/archive.lm2#L11549):**

  ```lm2
  archive.minizip\unzCloseCurrentFile(input_file)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  То же, что и unzOpenCurrentFile, но открыть файл для чтения в необработанном виде (не распаковать). Если method raw==1 получит method сжатия, *level получит уровень сжатия.

  Примечание: вы можете установить parameter уровня как NULL (если вам не нужен известный уровень, но вы CANNOT установите parameter method как NULL

  Закройте файл в zip-архиве, открытый с помощью unzOpenCurrentFile. Верните UNZ_CRCERROR, если весь файл был прочитан, но CRC не подходит.

  </details>

  **Реализация C:** [unzip.c:1867](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-1867)

  Источник: [unzip.c:1863](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-1863) · [unzip.h:369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=ru#line-369) · [LMX adapter: archive.lm2:11534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11534)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_060bf366faa7d41b).

  <a id="reading-method-capi_060bf366faa7d41b"></a>

  [По теме: Как archive объединяет файлы и возвращает их при extraction](../read.html?doc=html/reading/archives.ru.md&lang=ru)

- [`archive.unzOpenCurrentFile`](../../docs/core_catalog/bindings/archive.lm2#L11568)

  для чтения содержимого текущего zip-файла вы можете открыть его, прочитать из него данные и закрыть (вы можете закрыть его перед чтением всего файла)

  **Форма вызова [`unzOpenCurrentFile`](../../docs/core_catalog/bindings/archive.lm2#L11568):**

  ```lm2
  archive.minizip\unzOpenCurrentFile(input_file)
  ```

  **Реализация C:** [unzip.c:1510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-1510)

  Источник: [unzip.h:333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=ru#line-333) · [LMX adapter: archive.lm2:11534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11534) · [unzip.h:337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=ru#line-337) · [LMX adapter: archive.lm2:11534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11534)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_92019bb2d44087d9).

  <a id="reading-method-capi_92019bb2d44087d9"></a>

  [По теме: Как archive объединяет файлы и возвращает их при extraction](../read.html?doc=html/reading/archives.ru.md&lang=ru)

- [`archive.unzOpenCurrentFile2`](../../docs/core_catalog/bindings/archive.lm2#L10967)

  Открыть для чтения данных текущий файл в zip-архиве. пароль — это зашифрованный пароль. Если ошибок нет, return value — UNZ_OK.

  **Форма вызова [`unzOpenCurrentFile2`](../../docs/core_catalog/bindings/archive.lm2#L10967):**

  ```lm2
  archive.minizip\unzOpenCurrentFile2(input_file input_method input_level input_raw)
  ```

  **Реализация C:** [unzip.c:1518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-1518)

  Источник: [unzip.h:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=ru#line-345) · [LMX adapter: archive.lm2:10955](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10955) · [unzip.h:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=ru#line-351) · [LMX adapter: archive.lm2:10955](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10955)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_4bb39c54ace803a6).

  <a id="reading-method-capi_4bb39c54ace803a6"></a>

  [По теме: Как archive объединяет файлы и возвращает их при extraction](../read.html?doc=html/reading/archives.ru.md&lang=ru)

- [`archive.unzOpenCurrentFile3`](../../docs/core_catalog/bindings/archive.lm2#L10987)

  То же, что и unzOpenCurrentFile, но открыть файл для чтения в необработанном виде (не распаковать). Если method raw==1 получит method сжатия, *level получит уровень сжатия.

  **Форма вызова [`unzOpenCurrentFile3`](../../docs/core_catalog/bindings/archive.lm2#L10987):**

  ```lm2
  archive.minizip\unzOpenCurrentFile3(input_file input_method input_level input_raw input_password)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  То же, что и unzOpenCurrentFile, но открыть файл для чтения в необработанном виде (не распаковать). Если method raw==1 получит method сжатия, *level получит уровень сжатия.

  Примечание: вы можете установить parameter уровня как NULL (если вам не нужен известный уровень, но вы CANNOT установите parameter method как NULL

  Открыть для чтения данных текущий файл в zip-архиве.
  Если ошибок нет и файл открыт, return value — UNZ_OK.

  </details>

  **Реализация C:** [unzip.c:1340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-1340)

  Источник: [unzip.c:1336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-1336) · [unzip.h:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=ru#line-355) · [LMX adapter: archive.lm2:10972](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10972)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_783ed20d27140428).

  <a id="reading-method-capi_783ed20d27140428"></a>

  [По теме: Как archive объединяет файлы и возвращает их при extraction](../read.html?doc=html/reading/archives.ru.md&lang=ru)

- [`archive.unzOpenCurrentFilePassword`](../../docs/core_catalog/bindings/archive.lm2#L10903)

  Открыть для чтения данных текущий файл в zip-архиве. Если ошибок нет, return value — UNZ_OK.

  **Форма вызова [`unzOpenCurrentFilePassword`](../../docs/core_catalog/bindings/archive.lm2#L10903):**

  ```lm2
  archive.minizip\unzOpenCurrentFilePassword(input_file input_password)
  ```

  **Реализация C:** [unzip.c:1514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-1514)

  Источник: [unzip.h:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=ru#line-338) · [LMX adapter: archive.lm2:10895](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10895) · [unzip.h:343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=ru#line-343) · [LMX adapter: archive.lm2:10895](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10895)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_ef97593434351b20).

  <a id="reading-method-capi_ef97593434351b20"></a>

  [По теме: Как archive объединяет файлы и возвращает их при extraction](../read.html?doc=html/reading/archives.ru.md&lang=ru)

- [`archive.unzReadCurrentFile`](../../docs/core_catalog/bindings/archive.lm2#L11138)

  Закройте файл в zip-архиве, открытый с помощью unzOpenCurrentFile. Верните UNZ_CRCERROR, если весь файл был прочитан, но CRC не подходит.

  **Форма вызова [`unzReadCurrentFile`](../../docs/core_catalog/bindings/archive.lm2#L11138):**

  ```lm2
  archive.minizip\unzReadCurrentFile(input_file input_buf input_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Чтение byte из текущего файла.
  buf содержит buffer, в который должны быть скопированы данные, размером с buf.

  вернуть количество скопированных byte, если скопированы некоторые byte, вернуть 0, если был достигнут конец файла, вернуть <0 с error code, если есть ошибка (UNZ_ERRNO для ошибки IO или ошибка zLib для ошибки распаковки)

  </details>

  **Реализация C:** [unzip.c:1549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-1549)

  Источник: [unzip.c:1539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-1539) · [unzip.h:380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=ru#line-380) · [LMX adapter: archive.lm2:11119](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11119)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_09af489c1808d665).

  <a id="reading-method-capi_09af489c1808d665"></a>

  [По теме: Как archive объединяет файлы и возвращает их при extraction](../read.html?doc=html/reading/archives.ru.md&lang=ru)

- [`archive.zipOpenNewFileInZip`](../../docs/core_catalog/bindings/archive.lm2#L11418)

  **Форма вызова [`zipOpenNewFileInZip`](../../docs/core_catalog/bindings/archive.lm2#L11418):**

  ```lm2
  archive.minizip\zipOpenNewFileInZip(input_file input_filename input_zipfi input_extrafield_local input_size_extrafield_local input_extrafield_global input_size_extrafield_global input_comment input_method input_level)
  ```

  **Реализация C:** [zip.c:1578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=ru#line-1578)

  Источник: [zip.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.h&lang=ru#line-153) · [LMX adapter: archive.lm2:11396](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11396)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_7a03b01b20c55bee).

  <a id="reading-method-capi_7a03b01b20c55bee"></a>

  [По теме: Как archive объединяет файлы и возвращает их при extraction](../read.html?doc=html/reading/archives.ru.md&lang=ru)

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
          writer :archive.minizip\zipFile archive.zipOpen("value.zip", xlsxio_minizip.APPEND_STATUS_CREATE())
          text :[3]char
          standard.memset(@text[0], 0, 3)
          standard.assert(writer != 0)
          standard.assert(archive.zipOpenNewFileInZip(writer, "value.txt", 0, 0, 0, 0, 0, 0, xlsxio_minizip.Z_DEFLATED(), 6) = xlsxio_minizip.ZIP_OK())
          standard.assert(archive.zipWriteInFileInZip(writer, "42", 2) = xlsxio_minizip.ZIP_OK())
          standard.assert(archive.zipCloseFileInZip(writer) = xlsxio_minizip.ZIP_OK() && archive.zipClose(writer, 0) = xlsxio_minizip.ZIP_OK())
          reader :archive.minizip\unzFile archive.unzOpen("value.zip")
          standard.assert(reader != 0)
          standard.assert(archive.unzLocateFile(reader, "value.txt", 1) = xlsxio_minizip.UNZ_OK() && archive.unzOpenCurrentFile(reader) = xlsxio_minizip.UNZ_OK())
          standard.assert(archive.unzReadCurrentFile(reader, @text[0], 2) = 2 && standard.strcmp(@text[0], "42") = 0)
          standard.assert(archive.unzReadCurrentFile(reader, @text[2], 1) = 0)
          standard.assert(archive.unzCloseCurrentFile(reader) = xlsxio_minizip.UNZ_OK() && archive.unzClose(reader) = xlsxio_minizip.UNZ_OK())
          standard.assert(standard.remove("value.zip") = 0)
          standard.puts("MiniZip value.txt: 42; checksum valid")
          return: 0
  ```

  Проверим два байта 42 и конец данных записи. Закрытие текущей записи также проверяет её контрольную сумму; затем закроем архив и удалим файл.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_minizip_entry.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_minizip_entry.lm3&lang=ru&ref=main#line-1)

- [`archive.zipOpenNewFileInZip2`](../../docs/core_catalog/bindings/archive.lm2#L11319)

  Откройте файл в ZIP для записи. zipfi содержат дополнительную информацию, если extrafield_local!=NULL и size_extrafield_local>0, extrafield_local содержит данные дополнительных полей для локального заголовка, если extrafield_global!=NULL и size_extrafield_global>0, extrafield_global содержит данные дополнительных полей для глобального заголовка size_extrafield_local и size_extrafield_global ограничены 65535 по format или меньше, в зависимости от наличия подполей Zip64 - size_extrafield_local необходимо оставить место для 20-байтового подполя Zip64, если zip64 истинно, и size_extrafield_global необходимо оставить место для байтового подполя 12 - 28 Zip64 на случай, если offset или длина превышает 2^32-1 if comment != NULL, комментарий содержит method string комментария, содержащий method сжатия (0 для хранилища, Уровень Z_DEFLATED для дефляции) содержит уровень сжатия (может быть Z_DEFAULT_COMPRESSION).

  **Форма вызова [`zipOpenNewFileInZip2`](../../docs/core_catalog/bindings/archive.lm2#L11319):**

  ```lm2
  archive.minizip\zipOpenNewFileInZip2(input_file input_filename input_zipfi input_extrafield_local input_size_extrafield_local input_extrafield_global input_size_extrafield_global input_comment input_method input_level input_raw)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Откройте файл в ZIP для записи. zipfi содержат дополнительную информацию, если extrafield_local!=NULL и size_extrafield_local>0, extrafield_local содержит данные дополнительных полей для локального заголовка, если extrafield_global!=NULL и size_extrafield_global>0, extrafield_global содержит данные дополнительных полей для глобального заголовка size_extrafield_local и size_extrafield_global ограничены 65535 по format или меньше, в зависимости от наличия подполей Zip64 - size_extrafield_local необходимо оставить место для 20-байтового подполя Zip64, если zip64 истинно, и size_extrafield_global необходимо оставить место для байтового подполя 12 - 28 Zip64 на случай, если offset или длина превышает 2^32-1 if comment != NULL, комментарий содержит method string комментария, содержащий method сжатия (0 для хранилища, Уровень Z_DEFLATED для дефляции) содержит уровень сжатия (может быть Z_DEFAULT_COMPRESSION).

  Для zip64 устанавливается значение 1, если в заголовок локального файла необходимо добавить блок расширенной информации zip64. это должен быть '1', если несжатый размер >= 0xffffffff.

  </details>

  **Реализация C:** [zip.c:1542](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=ru#line-1542)

  Источник: [zip.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.h&lang=ru#line-176) · [LMX adapter: archive.lm2:11292](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11292) · [zip.h:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.h&lang=ru#line-198) · [LMX adapter: archive.lm2:11292](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11292)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_84de1cc0699c54b6).

  <a id="reading-method-capi_84de1cc0699c54b6"></a>

  [По теме: Как archive объединяет файлы и возвращает их при extraction](../read.html?doc=html/reading/archives.ru.md&lang=ru)

- [`archive.zipOpenNewFileInZip2_64`](../../docs/core_catalog/bindings/archive.lm2#L11287)

  **Форма вызова [`zipOpenNewFileInZip2_64`](../../docs/core_catalog/bindings/archive.lm2#L11287):**

  ```lm2
  archive.minizip\zipOpenNewFileInZip2_64(input_file input_filename input_zipfi input_extrafield_local input_size_extrafield_local input_extrafield_global input_size_extrafield_global input_comment input_method input_level input_raw input_zip64)
  ```

  **Реализация C:** [zip.c:1554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=ru#line-1554)

  Источник: [zip.h:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.h&lang=ru#line-211) · [LMX adapter: archive.lm2:11262](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11262)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_5075e2554c4099b3).

  <a id="reading-method-capi_5075e2554c4099b3"></a>

  [По теме: Как archive объединяет файлы и возвращает их при extraction](../read.html?doc=html/reading/archives.ru.md&lang=ru)

- [`archive.zipOpenNewFileInZip3`](../../docs/core_catalog/bindings/archive.lm2#L11218)

  То же, что и zipOpenNewFileInZip, за исключением того, что если raw=1, мы записываем необработанный файл.

  **Форма вызова [`zipOpenNewFileInZip3`](../../docs/core_catalog/bindings/archive.lm2#L11218):**

  ```lm2
  archive.minizip\zipOpenNewFileInZip3(input_file input_filename input_zipfi input_extrafield_local input_size_extrafield_local input_extrafield_global input_size_extrafield_global input_comment input_method input_level input_raw input_windowBits input_memLevel input_strategy input_password input_crcForCrypting)
  ```

  **Реализация C:** [zip.c:1514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=ru#line-1514)

  Источник: [zip.h:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.h&lang=ru#line-223) · [LMX adapter: archive.lm2:11185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11185) · [zip.h:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.h&lang=ru#line-227) · [LMX adapter: archive.lm2:11185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11185)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_0a60ca66d565f827).

  <a id="reading-method-capi_0a60ca66d565f827"></a>

  [По теме: Как archive объединяет файлы и возвращает их при extraction](../read.html?doc=html/reading/archives.ru.md&lang=ru)

- [`archive.zipOpenNewFileInZip3_64`](../../docs/core_catalog/bindings/archive.lm2#L11458)

  **Форма вызова [`zipOpenNewFileInZip3_64`](../../docs/core_catalog/bindings/archive.lm2#L11458):**

  ```lm2
  archive.minizip\zipOpenNewFileInZip3_64(input_file input_filename input_zipfi input_extrafield_local input_size_extrafield_local input_extrafield_global input_size_extrafield_global input_comment input_method input_level input_raw input_windowBits input_memLevel input_strategy input_password input_crcForCrypting input_zip64)
  ```

  **Реализация C:** [zip.c:1528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=ru#line-1528)

  Источник: [zip.h:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.h&lang=ru#line-244) · [LMX adapter: archive.lm2:11423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11423)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_7534e31f1393b419).

  <a id="reading-method-capi_7534e31f1393b419"></a>

  [По теме: Как archive объединяет файлы и возвращает их при extraction](../read.html?doc=html/reading/archives.ru.md&lang=ru)

- [`archive.zipOpenNewFileInZip4`](../../docs/core_catalog/bindings/archive.lm2#L11257)

  То же, что zipOpenNewFileInZip2, за исключением windowBits,memLevel,,strategy: см. стратегию parameter в deflateInit2.

  **Форма вызова [`zipOpenNewFileInZip4`](../../docs/core_catalog/bindings/archive.lm2#L11257):**

  ```lm2
  archive.minizip\zipOpenNewFileInZip4(input_file input_filename input_zipfi input_extrafield_local input_size_extrafield_local input_extrafield_global input_size_extrafield_global input_comment input_method input_level input_raw input_windowBits input_memLevel input_strategy input_password input_crcForCrypting input_versionMadeBy input_flagBase)
  ```

  **Реализация C:** [zip.c:1499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=ru#line-1499)

  Источник: [zip.h:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.h&lang=ru#line-262) · [LMX adapter: archive.lm2:11223](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11223) · [zip.h:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.h&lang=ru#line-269) · [LMX adapter: archive.lm2:11223](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11223)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_1a19b90f198dc304).

  <a id="reading-method-capi_1a19b90f198dc304"></a>

  [По теме: Как archive объединяет файлы и возвращает их при extraction](../read.html?doc=html/reading/archives.ru.md&lang=ru)

- [`archive.zipOpenNewFileInZip4_64`](../../docs/core_catalog/bindings/archive.lm2#L11391)

  Примечание. При записи RAW расширенную информацию ZIP64 в extrafield_local и extrafield_global необходимо удалить перед вызовом этой function, это можно сделать с помощью zipRemoveExtraInfoBlock.

  **Форма вызова [`zipOpenNewFileInZip4_64`](../../docs/core_catalog/bindings/archive.lm2#L11391):**

  ```lm2
  archive.minizip\zipOpenNewFileInZip4_64(input_file input_filename input_zipfi input_extrafield_local input_size_extrafield_local input_extrafield_global input_size_extrafield_global input_comment input_method input_level input_raw input_windowBits input_memLevel input_strategy input_password input_crcForCrypting input_versionMadeBy input_flagBase input_zip64)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Здесь это не делается, потому что тогда нам нужно перераспределить новый buffer, поскольку parameter являются 'const', и я хочу свести к минимуму ненужные выделения.

  </details>

  **Реализация C:** [zip.c:1275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=ru#line-1275)

  Источник: [zip.c:1267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=ru#line-1267) · [zip.h:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.h&lang=ru#line-289) · [LMX adapter: archive.lm2:11352](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11352)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_3ef6beb11dd92c2a).

  <a id="reading-method-capi_3ef6beb11dd92c2a"></a>

  [По теме: Как archive объединяет файлы и возвращает их при extraction](../read.html?doc=html/reading/archives.ru.md&lang=ru)

- [`archive.zipOpenNewFileInZip64`](../../docs/core_catalog/bindings/archive.lm2#L11347)

  **Форма вызова [`zipOpenNewFileInZip64`](../../docs/core_catalog/bindings/archive.lm2#L11347):**

  ```lm2
  archive.minizip\zipOpenNewFileInZip64(input_file input_filename input_zipfi input_extrafield_local input_size_extrafield_local input_extrafield_global input_size_extrafield_global input_comment input_method input_level input_zip64)
  ```

  **Реализация C:** [zip.c:1566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=ru#line-1566)

  Источник: [zip.h:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.h&lang=ru#line-164) · [LMX adapter: archive.lm2:11323](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11323)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_780c5fa16b887faa).

  <a id="reading-method-capi_780c5fa16b887faa"></a>

  [По теме: Как archive объединяет файлы и возвращает их при extraction](../read.html?doc=html/reading/archives.ru.md&lang=ru)

- [`archive.zip_entry_close`](../../docs/core_catalog/bindings/archive.lm2#L738)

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

  **Форма вызова [`zip_entry_close`](../../docs/core_catalog/bindings/archive.lm2#L738):**

  ```lm2
  archive.kuba_zip\zip_entry_close(input_zip)
  ```

  <a id="worked-capi_a9d9a36d16d6e7df"></a>
  **Пример на LMX · `zip_entry_close`**

  Проверим, успешно ли завершился вызов `zip_entry_close`.

  ```lm2
  int:
      status := archive.kuba_zip\zip_entry_close(zip), succeeded := status = 0
  ```

  При успехе получим 1. При ошибке исходный код остаётся в `status`, по нему можно уточнить причину.

  **Реализация C:** [zip.c:2098](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-2098)

  Источник: [zip.h:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-280) · [LMX adapter: archive.lm2:731](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-731) · [zip.h:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-287) · [LMX adapter: archive.lm2:731](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-731)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_kuba_zip.ru.md#method-capi_a9d9a36d16d6e7df).

  <a id="reading-method-capi_a9d9a36d16d6e7df"></a>

  [По теме: Как archive объединяет файлы и возвращает их при extraction](../read.html?doc=html/reading/archives.ru.md&lang=ru)

- [`archive.zip_entry_extract`](../../docs/core_catalog/bindings/archive.lm2#L715)

  Извлекает текущую запись zip с помощью callback (on_extract).

  **Результат:** код возврата — 0 в случае успеха, отрицательное число (< 0) в случае ошибки.

  **Форма вызова [`zip_entry_extract`](../../docs/core_catalog/bindings/archive.lm2#L715):**

  ```lm2
  archive.kuba_zip\zip_entry_extract(input_zip input_on_extract input_arg)
  ```

  **Реализация C:** [zip.c:2906](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-2906)

  Источник: [zip.h:487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-487) · [LMX adapter: archive.lm2:703](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-703) · [zip.h:498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-498) · [LMX adapter: archive.lm2:703](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-703)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_kuba_zip.ru.md#method-capi_2c6db1713f7cb10c).

  <a id="reading-method-capi_2c6db1713f7cb10c"></a>

  [По теме: Как archive объединяет файлы и возвращает их при extraction](../read.html?doc=html/reading/archives.ru.md&lang=ru)

- [`archive.zip_entry_fread`](../../docs/core_catalog/bindings/archive.lm2#L569)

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

  **Форма вызова [`zip_entry_fread`](../../docs/core_catalog/bindings/archive.lm2#L569):**

  ```lm2
  archive.kuba_zip\zip_entry_fread(input_zip input_filename)
  ```

  **Реализация C:** [zip.c:2837](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-2837)

  Источник: [zip.h:477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-477) · [LMX adapter: archive.lm2:560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-560) · [zip.h:485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-485) · [LMX adapter: archive.lm2:560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-560)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_kuba_zip.ru.md#method-capi_a5c7a6280c53f37b).

  <a id="reading-method-capi_a5c7a6280c53f37b"></a>

  [По теме: Как archive объединяет файлы и возвращает их при extraction](../read.html?doc=html/reading/archives.ru.md&lang=ru)

- [`archive.zip_entry_fwrite`](../../docs/core_catalog/bindings/archive.lm2#L577)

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

  **Форма вызова [`zip_entry_fwrite`](../../docs/core_catalog/bindings/archive.lm2#L577):**

  ```lm2
  archive.kuba_zip\zip_entry_fwrite(input_zip input_filename)
  ```

  **Реализация C:** [zip.c:2461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-2461)

  Источник: [zip.h:404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-404) · [LMX adapter: archive.lm2:560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-560) · [zip.h:412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-412) · [LMX adapter: archive.lm2:560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-560)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_kuba_zip.ru.md#method-capi_53802a76bc6d0a84).

  <a id="reading-method-capi_53802a76bc6d0a84"></a>

  [По теме: Как archive объединяет файлы и возвращает их при extraction](../read.html?doc=html/reading/archives.ru.md&lang=ru)

- [`archive.zip_entry_noallocread`](../../docs/core_catalog/bindings/archive.lm2#L610)

  Извлекает текущую запись zip в buffer memory, не выделяя memory.

  **Результат:** код возврата — количество byte, фактически прочитанных в случае успеха.
  В противном случае отрицательное число (< 0) в случае ошибки (например, размер буфера недостаточно велик).

  **Форма вызова [`zip_entry_noallocread`](../../docs/core_catalog/bindings/archive.lm2#L610):**

  ```lm2
  archive.kuba_zip\zip_entry_noallocread(input_zip input_buf input_bufsize)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  примечание: убедитесь, что предоставленный output buffer достаточно велик.
  function zip_entry_size (возвращает несжатый размер текущей записи) может быть полезна для оценки необходимого размера buffer.
  Для больших записей используйте function zip_entry_extract.

  </details>

  **Реализация C:** [zip.c:2713](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-2713)

  Источник: [zip.h:436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-436) · [LMX adapter: archive.lm2:598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-598) · [zip.h:453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-453) · [LMX adapter: archive.lm2:598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-598)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_kuba_zip.ru.md#method-capi_2f6646e260c16e97).

  <a id="reading-method-capi_2f6646e260c16e97"></a>

  [По теме: Как archive объединяет файлы и возвращает их при extraction](../read.html?doc=html/reading/archives.ru.md&lang=ru)

- [`archive.zip_entry_noallocreadwithoffset`](../../docs/core_catalog/bindings/archive.lm2#L698)

  Извлекает часть текущей записи zip в buffer memory, не выделяя memory для buffer.

  **Результат:** код возврата — количество byte, фактически прочитанных в случае успеха.
  В противном случае отрицательное число (< 0) в случае ошибки (например, offset слишком велико).

  **Форма вызова [`zip_entry_noallocreadwithoffset`](../../docs/core_catalog/bindings/archive.lm2#L698):**

  ```lm2
  archive.kuba_zip\zip_entry_noallocreadwithoffset(input_zip input_offset input_size input_buf)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  примечание: API-интерфейс iterator использует выделение для создания своего состояния
  примечание: каждый вызов будет повторяться с начала записи

  </details>

  **Реализация C:** [zip.c:2758](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-2758)

  Источник: [zip.h:456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-456) · [LMX adapter: archive.lm2:685](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-685) · [zip.h:472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-472) · [LMX adapter: archive.lm2:685](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-685)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_kuba_zip.ru.md#method-capi_365c13157eb57695).

  <a id="reading-method-capi_365c13157eb57695"></a>

  [По теме: Как archive объединяет файлы и возвращает их при extraction](../read.html?doc=html/reading/archives.ru.md&lang=ru)

- [`archive.zip_entry_open`](../../docs/core_catalog/bindings/archive.lm2#L548)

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

  **Форма вызова [`zip_entry_open`](../../docs/core_catalog/bindings/archive.lm2#L548):**

  ```lm2
  archive.kuba_zip\zip_entry_open(input_zip input_entryname)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Для zip-архива, открытого в режиме 'w' или 'a', function добавит новую запись. В режиме только для чтения function пытается найти запись в глобальном словаре.

  </details>

  **Реализация C:** [zip.c:2011](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-2011)

  Источник: [zip.h:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-238) · [LMX adapter: archive.lm2:539](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-539) · [zip.h:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-250) · [LMX adapter: archive.lm2:539](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-539)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_kuba_zip.ru.md#method-capi_6b944e7fb95e80e3).

  <a id="reading-method-capi_6b944e7fb95e80e3"></a>

  [По теме: Как archive объединяет файлы и возвращает их при extraction](../read.html?doc=html/reading/archives.ru.md&lang=ru)

- [`archive.zip_entry_openbyindex`](../../docs/core_catalog/bindings/archive.lm2#L664)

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

  **Форма вызова [`zip_entry_openbyindex`](../../docs/core_catalog/bindings/archive.lm2#L664):**

  ```lm2
  archive.kuba_zip\zip_entry_openbyindex(input_zip input_index)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function действительна только в том случае, если zip-архив был открыт в режиме 'r' (только чтение).

  </details>

  **Реализация C:** [zip.c:2019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-2019)

  Источник: [zip.h:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-267) · [LMX adapter: archive.lm2:655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-655) · [zip.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-278) · [LMX adapter: archive.lm2:655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-655)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_kuba_zip.ru.md#method-capi_2395e31527190e2f).

  <a id="reading-method-capi_2395e31527190e2f"></a>

  [По теме: Как archive объединяет файлы и возвращает их при extraction](../read.html?doc=html/reading/archives.ru.md&lang=ru)

- [`archive.zip_entry_opencasesensitive`](../../docs/core_catalog/bindings/archive.lm2#L556)

  Открывает запись по имени в zip-архиве.

  **Результат:** код возврата — 0 в случае успеха, отрицательное число (< 0) в случае ошибки.

  **Форма вызова [`zip_entry_opencasesensitive`](../../docs/core_catalog/bindings/archive.lm2#L556):**

  ```lm2
  archive.kuba_zip\zip_entry_opencasesensitive(input_zip input_entryname)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Для zip-архива, открытого в режиме 'w' или 'a', function добавит новую запись. В режиме только для чтения function пытается найти запись в глобальном словаре (с учетом регистра).

  </details>

  **Реализация C:** [zip.c:2015](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-2015)

  Источник: [zip.h:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-252) · [LMX adapter: archive.lm2:539](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-539) · [zip.h:264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-264) · [LMX adapter: archive.lm2:539](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-539)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_kuba_zip.ru.md#method-capi_b9101252565df1f9).

  <a id="reading-method-capi_b9101252565df1f9"></a>

  [По теме: Как archive объединяет файлы и возвращает их при extraction](../read.html?doc=html/reading/archives.ru.md&lang=ru)

- [`archive.zip_entry_read`](../../docs/core_catalog/bindings/archive.lm2#L627)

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

  **Форма вызова [`zip_entry_read`](../../docs/core_catalog/bindings/archive.lm2#L627):**

  ```lm2
  archive.kuba_zip\zip_entry_read(input_zip input_buf input_bufsize)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  function выделяет достаточно memory для output buffer.

  примечание: не забудьте освободить memory, выделенную для output buffer.
  для больших записей обратите внимание на function zip_entry_extract.

  </details>

  **Реализация C:** [zip.c:2679](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-2679)

  Источник: [zip.h:418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-418) · [LMX adapter: archive.lm2:615](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-615) · [zip.h:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-433) · [LMX adapter: archive.lm2:615](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-615)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_kuba_zip.ru.md#method-capi_4f17861b68c605b4).

  <a id="reading-method-capi_4f17861b68c605b4"></a>

  [По теме: Как archive объединяет файлы и возвращает их при extraction](../read.html?doc=html/reading/archives.ru.md&lang=ru)

- [`archive.zip_entry_write`](../../docs/core_catalog/bindings/archive.lm2#L593)

  Сжимает input buffer для текущей записи zip.

  **Результат:** код возврата — 0 в случае успеха, отрицательное число (< 0) в случае ошибки.

  **Форма вызова [`zip_entry_write`](../../docs/core_catalog/bindings/archive.lm2#L593):**

  ```lm2
  archive.kuba_zip\zip_entry_write(input_zip input_buf input_bufsize)
  ```

  **Реализация C:** [zip.c:2407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-2407)

  Источник: [zip.h:392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-392) · [LMX adapter: archive.lm2:582](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-582) · [zip.h:401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-401) · [LMX adapter: archive.lm2:582](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-582)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_kuba_zip.ru.md#method-capi_7a31ad0555924465).

  <a id="reading-method-capi_7a31ad0555924465"></a>

  [По теме: Как archive объединяет файлы и возвращает их при extraction](../read.html?doc=html/reading/archives.ru.md&lang=ru)

  <a id="scenario-more_data_kuba_zip_entry"></a>
  **Сохранить именованный файл в ZIP**

  Создадим ZIP с одной записью notes.txt, затем откроем архив для чтения. Имя записи позволяет найти содержимое без распаковки остальных файлов.

  ```lm3
  include: "../bindings/archive.lm2"
  include: "../bindings/standard.lm2"

  KubaZipEntry:
      return: int
      run:
          zipArchive :@archive.kuba_zip\struct_zip_t archive.zip_open("notes.zip", 6, 'w')
          text :[6]char
          standard.memset(@text[0], 0, 6)
          standard.assert(zipArchive != 0)
          standard.assert(archive.zip_entry_open(zipArchive, "notes.txt") = 0)
          standard.assert(archive.zip_entry_write(zipArchive, "hello", 5) = 0)
          standard.assert(archive.zip_entry_close(zipArchive) = 0)
          archive.zip_close(zipArchive)
          zipArchive := archive.zip_open("notes.zip", 0, 'r')
          standard.assert(zipArchive != 0 && archive.zip_entry_open(zipArchive, "notes.txt") = 0)
          standard.assert(archive.zip_entry_size(zipArchive) = 5)
          standard.assert(archive.zip_entry_noallocread(zipArchive, @text[0], 5) = 5 && standard.strcmp(@text[0], "hello") = 0)
          standard.assert(archive.zip_entry_close(zipArchive) = 0)
          archive.zip_close(zipArchive)
          standard.assert(standard.remove("notes.zip") = 0)
          standard.puts("ZIP notes.txt: hello")
          return: 0
  ```

  Размер записи равен пяти байтам, прочитанный текст — hello. Закроем запись перед архивом и удалим временный ZIP после проверки.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_kuba_zip_entry.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_kuba_zip_entry.lm3&lang=ru&ref=main#line-1)

<a id="example-capi_77ed8f2eca2347c3"></a>
#### Пример на LMX · `mtar_read_header`

Считаем очередной заголовок TAR из блока в 512 нулевых байтов. Для заголовка подготовим отдельное поле.

```lm2
EndOfArchive:
    archiveFile :@archive.microtar\mtar_t
    header :@archive.microtar\mtar_header_t
    return: int
    run:
        return: archive.microtar\mtar_read_header(archiveFile header)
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

- [`archive.SzArEx_GetFileNameUtf16`](../../docs/core_catalog/bindings/archive.lm2#L6398)

  если dest == NULL, return value указывает требуемый размер buffer в битовых символах 16, включая символ, завершающийся нулем. если dest != NULL, return value определяет количество битовых символов 16, записываемых в dest, включая символ, заканчивающийся нулем.

  **Форма вызова [`SzArEx_GetFileNameUtf16`](../../docs/core_catalog/bindings/archive.lm2#L6398):**

  ```lm2
  archive.lzma_sdk\SzArEx_GetFileNameUtf16(input_p input_fileIndex input_dest)
  ```

  **Реализация C:** [7zArcIn.c:1680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zArcIn.c&lang=ru#line-1680)

  Источник: [7z.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7z.h&lang=ru#line-140) · [LMX adapter: archive.lm2:6385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-6385) · [7z.h:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7z.h&lang=ru#line-146) · [LMX adapter: archive.lm2:6385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-6385)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_7915902e2274ebd4).

  <a id="reading-method-capi_7915902e2274ebd4"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.SzArEx_GetFolderFullPackSize`](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_891e9f66a39807ee)

  **Форма вызова `SzArEx_GetFolderFullPackSize`:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

  Источник: [7z.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7z.h&lang=ru#line-138) · [Описание LMX: archives_lzma_sdk.lmx:452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_lzma_sdk.lmx&lang=ru#line-452)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_891e9f66a39807ee).

  <a id="reading-method-capi_891e9f66a39807ee"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.SzArEx_GetFolderStreamPos`](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_402528a16b0f02bc)

  **Форма вызова `SzArEx_GetFolderStreamPos`:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

  Источник: [7z.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7z.h&lang=ru#line-137) · [Описание LMX: archives_lzma_sdk.lmx:453](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_lzma_sdk.lmx&lang=ru#line-453)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_402528a16b0f02bc).

  <a id="reading-method-capi_402528a16b0f02bc"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.mz_zip_get_archive_file_start_offset`](../../docs/core_catalog/bindings/archive.lm2#L10031)

  **Форма вызова [`mz_zip_get_archive_file_start_offset`](../../docs/core_catalog/bindings/archive.lm2#L10031):**

  ```lm2
  archive.miniz\mz_zip_get_archive_file_start_offset(input_pZip)
  ```

  **Реализация C:** [miniz_zip.c:4828](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-4828)

  Источник: [miniz_zip.h:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-248) · [LMX adapter: archive.lm2:10026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10026)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_ac5ab639c45b18fd).

  <a id="reading-method-capi_ac5ab639c45b18fd"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.mz_zip_reader_file_stat`](../../docs/core_catalog/bindings/archive.lm2#L9515)

  Возвращает подробную информацию о записи архивного файла.

  **Форма вызова [`mz_zip_reader_file_stat`](../../docs/core_catalog/bindings/archive.lm2#L9515):**

  ```lm2
  archive.miniz\mz_zip_reader_file_stat(input_pZip input_file_index input_pStat)
  ```

  **Реализация C:** [miniz_zip.c:4871](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-4871)

  Источник: [miniz_zip.h:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-281) · [LMX adapter: archive.lm2:9504](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9504) · [miniz_zip.h:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-282) · [LMX adapter: archive.lm2:9504](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9504)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_4eb6730c2964e017).

  <a id="reading-method-capi_4eb6730c2964e017"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.mz_zip_reader_get_filename`](../../docs/core_catalog/bindings/archive.lm2#L9499)

  Возвращает количество byte, записанных в pFilename, или, если filename_buf_size равно 0, эта function возвращает количество byte, необходимое для полного сохранения имени файла.

  **Форма вызова [`mz_zip_reader_get_filename`](../../docs/core_catalog/bindings/archive.lm2#L9499):**

  ```lm2
  archive.miniz\mz_zip_reader_get_filename(input_pZip input_file_index input_pFilename input_filename_buf_size)
  ```

  **Реализация C:** [miniz_zip.c:4850](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-4850)

  Источник: [miniz_zip.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-272) · [LMX adapter: archive.lm2:9486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9486) · [miniz_zip.h:273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-273) · [LMX adapter: archive.lm2:9486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9486)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_50d8d4d64180a519).

  <a id="reading-method-capi_50d8d4d64180a519"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.mz_zip_reader_get_num_files`](../../docs/core_catalog/bindings/archive.lm2#L10022)

  Возвращает общее количество файлов в архиве.

  **Форма вызова [`mz_zip_reader_get_num_files`](../../docs/core_catalog/bindings/archive.lm2#L10022):**

  ```lm2
  archive.miniz\mz_zip_reader_get_num_files(input_pZip)
  ```

  **Реализация C:** [miniz_zip.c:4816](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-4816)

  Источник: [miniz_zip.h:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-244) · [LMX adapter: archive.lm2:10016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10016) · [miniz_zip.h:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-245) · [LMX adapter: archive.lm2:10016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10016)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_e7b8bf4625e1259b).

  <a id="reading-method-capi_e7b8bf4625e1259b"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.mz_zip_reader_is_file_a_directory`](../../docs/core_catalog/bindings/archive.lm2#L9262)

  MZ_TRUE, если запись архивного файла является записью каталога.

  **Форма вызова [`mz_zip_reader_is_file_a_directory`](../../docs/core_catalog/bindings/archive.lm2#L9262):**

  ```lm2
  archive.miniz\mz_zip_reader_is_file_a_directory(input_pZip input_file_index)
  ```

  **Реализация C:** [miniz_zip.c:1250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-1250)

  Источник: [miniz_zip.h:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-262) · [LMX adapter: archive.lm2:9254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9254) · [miniz_zip.h:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-263) · [LMX adapter: archive.lm2:9254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9254)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_32cb31bb1efc3d54).

  <a id="reading-method-capi_32cb31bb1efc3d54"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.mz_zip_reader_is_file_encrypted`](../../docs/core_catalog/bindings/archive.lm2#L9269)

  MZ_TRUE, если файл зашифрован/надежно зашифрован.

  **Форма вызова [`mz_zip_reader_is_file_encrypted`](../../docs/core_catalog/bindings/archive.lm2#L9269):**

  ```lm2
  archive.miniz\mz_zip_reader_is_file_encrypted(input_pZip input_file_index)
  ```

  **Реализация C:** [miniz_zip.c:1200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-1200)

  Источник: [miniz_zip.h:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-265) · [LMX adapter: archive.lm2:9254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9254) · [miniz_zip.h:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-266) · [LMX adapter: archive.lm2:9254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9254)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_68da552852528ac2).

  <a id="reading-method-capi_68da552852528ac2"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.mz_zip_reader_is_file_supported`](../../docs/core_catalog/bindings/archive.lm2#L9277)

  MZ_TRUE, если method сжатия поддерживается, файл не зашифрован и не является сжатым файлом исправления.

  **Форма вызова [`mz_zip_reader_is_file_supported`](../../docs/core_catalog/bindings/archive.lm2#L9277):**

  ```lm2
  archive.miniz\mz_zip_reader_is_file_supported(input_pZip input_file_index)
  ```

  **Реализация C:** [miniz_zip.c:1214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-1214)

  Источник: [miniz_zip.h:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-268) · [LMX adapter: archive.lm2:9254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9254) · [miniz_zip.h:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-269) · [LMX adapter: archive.lm2:9254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9254)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_cb8be476965a67ec).

  <a id="reading-method-capi_cb8be476965a67ec"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.mz_zip_validate_archive`](../../docs/core_catalog/bindings/archive.lm2#L9290)

  Проверяет весь архив, вызывая mz_zip_validate_file() для каждого файла.

  **Форма вызова [`mz_zip_validate_archive`](../../docs/core_catalog/bindings/archive.lm2#L9290):**

  ```lm2
  archive.miniz\mz_zip_validate_archive(input_pZip input_flags)
  ```

  **Реализация C:** [miniz_zip.c:2566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-2566)

  Источник: [miniz_zip.h:343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-343) · [LMX adapter: archive.lm2:9281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9281) · [miniz_zip.h:344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-344) · [LMX adapter: archive.lm2:9281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9281)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_f8fbc6c1d3c1e544).

  <a id="reading-method-capi_f8fbc6c1d3c1e544"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.mz_zip_validate_file`](../../docs/core_catalog/bindings/archive.lm2#L9404)

  Он также проверяет, что каждый файл может быть успешно распакован, если не указан MZ_ZIP_FLAG_VALIDATE_HEADERS_ONLY.

  **Форма вызова [`mz_zip_validate_file`](../../docs/core_catalog/bindings/archive.lm2#L9404):**

  ```lm2
  archive.miniz\mz_zip_validate_file(input_pZip input_file_index input_flags)
  ```

  **Реализация C:** [miniz_zip.c:2351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-2351)

  Источник: [miniz_zip.h:340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-340) · [LMX adapter: archive.lm2:9393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9393) · [miniz_zip.h:341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-341) · [LMX adapter: archive.lm2:9393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9393)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_40fd7c8600304036).

  <a id="reading-method-capi_40fd7c8600304036"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.mz_zip_validate_file_archive`](../../docs/core_catalog/bindings/archive.lm2#L8410)

  **Форма вызова [`mz_zip_validate_file_archive`](../../docs/core_catalog/bindings/archive.lm2#L8410):**

  ```lm2
  archive.miniz\mz_zip_validate_file_archive(input_pFilename input_flags input_pErr)
  ```

  **Реализация C:** [miniz_zip.c:2658](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-2658)

  Источник: [miniz_zip.h:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-349) · [LMX adapter: archive.lm2:8400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8400)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_2b04a0b726419578).

  <a id="reading-method-capi_2b04a0b726419578"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.mz_zip_validate_mem_archive`](../../docs/core_catalog/bindings/archive.lm2#L8486)

  Разные утилиты/помощники, действительны для чтения или записи ZIP.

  **Форма вызова [`mz_zip_validate_mem_archive`](../../docs/core_catalog/bindings/archive.lm2#L8486):**

  ```lm2
  archive.miniz\mz_zip_validate_mem_archive(input_pMem input_size input_flags input_pErr)
  ```

  **Реализация C:** [miniz_zip.c:2616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-2616)

  Источник: [miniz_zip.h:346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-346) · [LMX adapter: archive.lm2:8473](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8473) · [miniz_zip.h:347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-347) · [LMX adapter: archive.lm2:8473](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8473)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_6149d9992cf253b7).

  <a id="reading-method-capi_6149d9992cf253b7"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.unzGetCurrentFileInfo`](../../docs/core_catalog/bindings/archive.lm2#L11054)

  **Форма вызова [`unzGetCurrentFileInfo`](../../docs/core_catalog/bindings/archive.lm2#L11054):**

  ```lm2
  archive.minizip\unzGetCurrentFileInfo(input_file input_pfile_info input_szFileName input_fileNameBufferSize input_extraField input_extraFieldBufferSize input_szComment input_commentBufferSize)
  ```

  **Реализация C:** [unzip.c:1019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-1019)

  Источник: [unzip.h:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=ru#line-298) · [LMX adapter: archive.lm2:11034](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11034)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_658d1495b170d3e4).

  <a id="reading-method-capi_658d1495b170d3e4"></a>

  [По теме: Как archive объединяет файлы и возвращает их при extraction](../read.html?doc=html/reading/archives.ru.md&lang=ru)

- [`archive.unzGetCurrentFileInfo64`](../../docs/core_catalog/bindings/archive.lm2#L11029)

  Запишите информацию о ZipFile в structure *pglobal_info. Никакой подготовки конструкции не требуется, верните UNZ_OK, если проблем нет.

  **Форма вызова [`unzGetCurrentFileInfo64`](../../docs/core_catalog/bindings/archive.lm2#L11029):**

  ```lm2
  archive.minizip\unzGetCurrentFileInfo64(input_file input_pfile_info input_szFileName input_fileNameBufferSize input_extraField input_extraFieldBufferSize input_szComment input_commentBufferSize)
  ```

  **Реализация C:** [unzip.c:1008](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-1008)

  Источник: [unzip.c:1003](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-1003) · [unzip.h:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=ru#line-289) · [LMX adapter: archive.lm2:11007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11007)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_e4570cbb5862b97d).

  <a id="reading-method-capi_e4570cbb5862b97d"></a>

  [По теме: Как archive объединяет файлы и возвращает их при extraction](../read.html?doc=html/reading/archives.ru.md&lang=ru)

- [`archive.unzGetFilePos`](../../docs/core_catalog/bindings/archive.lm2#L11067)

  **Форма вызова [`unzGetFilePos`](../../docs/core_catalog/bindings/archive.lm2#L11067):**

  ```lm2
  archive.minizip\unzGetFilePos(input_file input_file_pos)
  ```

  **Реализация C:** [unzip.c:1201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-1201)

  Источник: [unzip.h:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=ru#line-265) · [LMX adapter: archive.lm2:11059](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11059)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_33db17ed768f4f15).

  <a id="reading-method-capi_33db17ed768f4f15"></a>

  [По теме: Как archive объединяет файлы и возвращает их при extraction](../read.html?doc=html/reading/archives.ru.md&lang=ru)

- [`archive.unzGetFilePos64`](../../docs/core_catalog/bindings/archive.lm2#L11002)

  typedef struct unz_file_pos_s { ZPOS64_T pos_in_zip_directory; // offset в файле ZPOS64_T num_of_file; // # файла } unz_file_pos;

  **Форма вызова [`unzGetFilePos64`](../../docs/core_catalog/bindings/archive.lm2#L11002):**

  ```lm2
  archive.minizip\unzGetFilePos64(input_file input_file_pos)
  ```

  **Реализация C:** [unzip.c:1186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-1186)

  Источник: [unzip.c:1178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-1178) · [unzip.h:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=ru#line-279) · [LMX adapter: archive.lm2:10992](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10992)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_96ab2e37489b222f).

  <a id="reading-method-capi_96ab2e37489b222f"></a>

  [По теме: Как archive объединяет файлы и возвращает их при extraction](../read.html?doc=html/reading/archives.ru.md&lang=ru)

- [`archive.unzGetGlobalInfo`](../../docs/core_catalog/bindings/archive.lm2#L11088)

  Закройте ZipFile, открытый с помощью unzOpen. Если внутри .Zip есть файлы, открытые с помощью unzOpenCurrentFile (см. ниже), эти файлы необходимо закрыть с помощью unzCloseCurrentFile перед вызовом unzClose. верните UNZ_OK, если проблем нет.

  **Форма вызова [`unzGetGlobalInfo`](../../docs/core_catalog/bindings/archive.lm2#L11088):**

  ```lm2
  archive.minizip\unzGetGlobalInfo(input_file input_pglobal_info)
  ```

  **Реализация C:** [unzip.c:696](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-696)

  Источник: [unzip.h:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=ru#line-200) · [LMX adapter: archive.lm2:11078](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11078) · [unzip.h:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=ru#line-206) · [LMX adapter: archive.lm2:11078](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11078)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_b6d41243e73d8c91).

  <a id="reading-method-capi_b6d41243e73d8c91"></a>

  [По теме: Как archive объединяет файлы и возвращает их при extraction](../read.html?doc=html/reading/archives.ru.md&lang=ru)

- [`archive.unzGetGlobalInfo64`](../../docs/core_catalog/bindings/archive.lm2#L11102)

  Запишите информацию о ZipFile в structure *pglobal_info. Никакой подготовки конструкции не требуется, верните UNZ_OK, если проблем нет.

  **Форма вызова [`unzGetGlobalInfo64`](../../docs/core_catalog/bindings/archive.lm2#L11102):**

  ```lm2
  archive.minizip\unzGetGlobalInfo64(input_file input_pglobal_info)
  ```

  **Реализация C:** [unzip.c:687](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-687)

  Источник: [unzip.c:683](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-683) · [unzip.h:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=ru#line-209) · [LMX adapter: archive.lm2:11093](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11093)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_466001e5c810b993).

  <a id="reading-method-capi_466001e5c810b993"></a>

  [По теме: Как archive объединяет файлы и возвращает их при extraction](../read.html?doc=html/reading/archives.ru.md&lang=ru)

- [`archive.unzGetOffset`](../../docs/core_catalog/bindings/archive.lm2#L11583)

  **Форма вызова [`unzGetOffset`](../../docs/core_catalog/bindings/archive.lm2#L11583):**

  ```lm2
  archive.minizip\unzGetOffset(input_file)
  ```

  **Реализация C:** [unzip.c:1954](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-1954)

  Источник: [unzip.h:431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=ru#line-431) · [LMX adapter: archive.lm2:11578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11578)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_f620c092b8f55548).

  <a id="reading-method-capi_f620c092b8f55548"></a>

  [По теме: Как archive объединяет файлы и возвращает их при extraction](../read.html?doc=html/reading/archives.ru.md&lang=ru)

- [`archive.unzGetOffset64`](../../docs/core_catalog/bindings/archive.lm2#L11525)

  Получить текущее offset файла

  **Форма вызова [`unzGetOffset64`](../../docs/core_catalog/bindings/archive.lm2#L11525):**

  ```lm2
  archive.minizip\unzGetOffset64(input_file)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Дополнения RX '2004

  </details>

  **Реализация C:** [unzip.c:1940](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-1940)

  Источник: [unzip.c:1939](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-1939) · [unzip.h:429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=ru#line-429) · [LMX adapter: archive.lm2:11513](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11513)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_696813c9ed34092e).

  <a id="reading-method-capi_696813c9ed34092e"></a>

  [По теме: Как archive объединяет файлы и возвращает их при extraction](../read.html?doc=html/reading/archives.ru.md&lang=ru)

- [`archive.unzGoToFilePos`](../../docs/core_catalog/bindings/archive.lm2#L11073)

  **Форма вызова [`unzGoToFilePos`](../../docs/core_catalog/bindings/archive.lm2#L11073):**

  ```lm2
  archive.minizip\unzGoToFilePos(input_file input_file_pos)
  ```

  **Реализация C:** [unzip.c:1233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-1233)

  Источник: [unzip.h:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=ru#line-269) · [LMX adapter: archive.lm2:11059](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11059)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_0032e1989976e501).

  <a id="reading-method-capi_0032e1989976e501"></a>

  [По теме: Как archive объединяет файлы и возвращает их при extraction](../read.html?doc=html/reading/archives.ru.md&lang=ru)

- [`archive.unzGoToFilePos64`](../../docs/core_catalog/bindings/archive.lm2#L10950)

  **Форма вызова [`unzGoToFilePos64`](../../docs/core_catalog/bindings/archive.lm2#L10950):**

  ```lm2
  archive.minizip\unzGoToFilePos64(input_file input_file_pos)
  ```

  **Реализация C:** [unzip.c:1212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-1212)

  Источник: [unzip.h:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=ru#line-283) · [LMX adapter: archive.lm2:10943](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10943)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_84bd2d59413cb3ba).

  <a id="reading-method-capi_84bd2d59413cb3ba"></a>

  [По теме: Как archive объединяет файлы и возвращает их при extraction](../read.html?doc=html/reading/archives.ru.md&lang=ru)

- [`archive.unzGoToFirstFile`](../../docs/core_catalog/bindings/archive.lm2#L11555)

  Пакет распаковки позволяет просматривать каталог zip-файла.

  **Форма вызова [`unzGoToFirstFile`](../../docs/core_catalog/bindings/archive.lm2#L11555):**

  ```lm2
  archive.minizip\unzGoToFirstFile(input_file)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Установите текущий файл zip-файла в качестве первого файла.
  верните UNZ_OK, если проблем нет.

  </details>

  **Реализация C:** [unzip.c:1060](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-1060)

  Источник: [unzip.c:1056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-1056) · [unzip.h:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=ru#line-228) · [LMX adapter: archive.lm2:11534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11534)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_d0f4c7de13fd12e0).

  <a id="reading-method-capi_d0f4c7de13fd12e0"></a>

  [По теме: Как archive объединяет файлы и возвращает их при extraction](../read.html?doc=html/reading/archives.ru.md&lang=ru)

- [`archive.unzGoToNextFile`](../../docs/core_catalog/bindings/archive.lm2#L11561)

  Установите текущий файл zip-файла в качестве первого файла. верните UNZ_OK, если проблем нет.

  **Форма вызова [`unzGoToNextFile`](../../docs/core_catalog/bindings/archive.lm2#L11561):**

  ```lm2
  archive.minizip\unzGoToNextFile(input_file)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Установите текущий файл zip-файла на следующий файл.
  верните UNZ_OK, если проблем нет, верните UNZ_END_OF_LIST_OF_FILE, если фактический файл был самым последним.

  </details>

  **Реализация C:** [unzip.c:1080](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-1080)

  Источник: [unzip.c:1075](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-1075) · [unzip.h:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=ru#line-231) · [LMX adapter: archive.lm2:11534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11534)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_a7d25b7166257f0e).

  <a id="reading-method-capi_a7d25b7166257f0e"></a>

  [По теме: Как archive объединяет файлы и возвращает их при extraction](../read.html?doc=html/reading/archives.ru.md&lang=ru)

- [`archive.unzLocateFile`](../../docs/core_catalog/bindings/archive.lm2#L10922)

  Установите текущий файл zip-файла на следующий файл. верните UNZ_OK, если проблем нет, верните UNZ_END_OF_LIST_OF_FILE, если фактический файл был самым последним.

  **Результат:** UNZ_OK, если файл найден. Он становится текущим файлом.
  UNZ_END_OF_LIST_OF_FILE, если файл не найден

  **Форма вызова [`unzLocateFile`](../../docs/core_catalog/bindings/archive.lm2#L10922):**

  ```lm2
  archive.minizip\unzLocateFile(input_file input_szFileName input_iCaseSensitivity)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Попробуйте найти файл szFileName в zip-файле.
  Значение iCaseSensitivity см. в unzStringFileNameCompare.

  </details>

  **Реализация C:** [unzip.c:1112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-1112)

  Источник: [unzip.c:1104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-1104) · [unzip.h:237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=ru#line-237) · [LMX adapter: archive.lm2:10908](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10908)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_66e0e9bcdded63f0).

  <a id="reading-method-capi_66e0e9bcdded63f0"></a>

  [По теме: Как archive объединяет файлы и возвращает их при extraction](../read.html?doc=html/reading/archives.ru.md&lang=ru)

- [`archive.unzSetOffset`](../../docs/core_catalog/bindings/archive.lm2#L11114)

  **Форма вызова [`unzSetOffset`](../../docs/core_catalog/bindings/archive.lm2#L11114):**

  ```lm2
  archive.minizip\unzSetOffset(input_file input_pos)
  ```

  **Реализация C:** [unzip.c:1980](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-1980)

  Источник: [unzip.h:435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=ru#line-435) · [LMX adapter: archive.lm2:11107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11107)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_7168f26e441cb5a5).

  <a id="reading-method-capi_7168f26e441cb5a5"></a>

  [По теме: Как archive объединяет файлы и возвращает их при extraction](../read.html?doc=html/reading/archives.ru.md&lang=ru)

- [`archive.unzSetOffset64`](../../docs/core_catalog/bindings/archive.lm2#L10890)

  Установить текущее offset файла

  **Форма вызова [`unzSetOffset64`](../../docs/core_catalog/bindings/archive.lm2#L10890):**

  ```lm2
  archive.minizip\unzSetOffset64(input_file input_pos)
  ```

  **Реализация C:** [unzip.c:1963](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-1963)

  Источник: [unzip.h:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=ru#line-433) · [LMX adapter: archive.lm2:10882](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10882) · [unzip.h:434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=ru#line-434) · [LMX adapter: archive.lm2:10882](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10882)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_97d995308904cca8).

  <a id="reading-method-capi_97d995308904cca8"></a>

  [По теме: Как archive объединяет файлы и возвращает их при extraction](../read.html?doc=html/reading/archives.ru.md&lang=ru)

- [`archive.unzStringFileNameCompare`](../../docs/core_catalog/bindings/archive.lm2#L10684)

  Сравните два имени файла (fileName1,fileName2). Если iCaseSensitivity = 1, comparison чувствителен к регистру (например, strcmp) Если iCaseSensitivity = 2, comparison не чувствителен к регистру (например, strcmpi или strcasecmp) Если iCaseSensitivity = 0, чувствительность к регистру используется по умолчанию в вашей операционной системе (например, 1 в Unix, 2 в Windows)

  **Форма вызова [`unzStringFileNameCompare`](../../docs/core_catalog/bindings/archive.lm2#L10684):**

  ```lm2
  archive.minizip\unzStringFileNameCompare(input_fileName1 input_fileName2 input_iCaseSensitivity)
  ```

  **Реализация C:** [unzip.c:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-301)

  Источник: [unzip.c:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-292) · [unzip.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=ru#line-154) · [LMX adapter: archive.lm2:10672](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10672)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_7663e78276659375).

  <a id="reading-method-capi_7663e78276659375"></a>

  [По теме: Как archive объединяет файлы и возвращает их при extraction](../read.html?doc=html/reading/archives.ru.md&lang=ru)

- [`archive.zip_entry_comp_size`](../../docs/core_catalog/bindings/archive.lm2#L799)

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

  **Форма вызова [`zip_entry_comp_size`](../../docs/core_catalog/bindings/archive.lm2#L799):**

  ```lm2
  archive.kuba_zip\zip_entry_comp_size(input_zip)
  ```

  <a id="worked-capi_00c60ebb8e58b467"></a>
  **Пример на LMX · `zip_entry_comp_size`**

  Сравним результат `zip_entry_comp_size` с порогом 16, включая саму границу.

  ```lm2
  measured :ulonglong archive.kuba_zip\zip_entry_comp_size(zip)
  atLeast16 :int (measured >= 16)
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  **Реализация C:** [zip.c:2389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-2389)

  Источник: [zip.h:353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-353) · [LMX adapter: archive.lm2:792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-792) · [zip.h:360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-360) · [LMX adapter: archive.lm2:792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-792)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_kuba_zip.ru.md#method-capi_00c60ebb8e58b467).

  <a id="reading-method-capi_00c60ebb8e58b467"></a>

  [По теме: Как archive объединяет файлы и возвращает их при extraction](../read.html?doc=html/reading/archives.ru.md&lang=ru)

- [`archive.zip_entry_dir_offset`](../../docs/core_catalog/bindings/archive.lm2#L806)

  Возвращает offset в byte текущей записи zip в центральном каталоге архива.

  **Результат:** offset в byte.

  **Форма вызова [`zip_entry_dir_offset`](../../docs/core_catalog/bindings/archive.lm2#L806):**

  ```lm2
  archive.kuba_zip\zip_entry_dir_offset(input_zip)
  ```

  **Реализация C:** [zip.c:2397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-2397)

  Источник: [zip.h:371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-371) · [LMX adapter: archive.lm2:792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-792) · [zip.h:379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-379) · [LMX adapter: archive.lm2:792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-792)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_kuba_zip.ru.md#method-capi_2beb7545f08ce267).

  <a id="reading-method-capi_2beb7545f08ce267"></a>

  [По теме: Как archive объединяет файлы и возвращает их при extraction](../read.html?doc=html/reading/archives.ru.md&lang=ru)

- [`archive.zip_entry_header_offset`](../../docs/core_catalog/bindings/archive.lm2#L813)

  Возвращает offset локального файла заголовка текущей записи zip в byte.

  **Результат:** offset локального файла заголовка записи в byte.

  **Форма вызова [`zip_entry_header_offset`](../../docs/core_catalog/bindings/archive.lm2#L813):**

  ```lm2
  archive.kuba_zip\zip_entry_header_offset(input_zip)
  ```

  **Реализация C:** [zip.c:2401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-2401)

  Источник: [zip.h:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-381) · [LMX adapter: archive.lm2:792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-792) · [zip.h:388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-388) · [LMX adapter: archive.lm2:792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-792)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_kuba_zip.ru.md#method-capi_2e8ec1f70a1f0c9b).

  <a id="reading-method-capi_2e8ec1f70a1f0c9b"></a>

  [По теме: Как archive объединяет файлы и возвращает их при extraction](../read.html?doc=html/reading/archives.ru.md&lang=ru)

- [`archive.zip_entry_index`](../../docs/core_catalog/bindings/archive.lm2#L777)

  Возвращает index текущей записи zip.

  **Результат:** index успеха, отрицательное число (< 0) — ошибка.

  **Форма вызова [`zip_entry_index`](../../docs/core_catalog/bindings/archive.lm2#L777):**

  ```lm2
  archive.kuba_zip\zip_entry_index(input_zip)
  ```

  **Реализация C:** [zip.c:2334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-2334)

  Источник: [zip.h:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-305) · [LMX adapter: archive.lm2:763](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-763) · [zip.h:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-312) · [LMX adapter: archive.lm2:763](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-763)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_kuba_zip.ru.md#method-capi_a6c3caf17c7afbd3).

  <a id="reading-method-capi_a6c3caf17c7afbd3"></a>

  [По теме: Как archive объединяет файлы и возвращает их при extraction](../read.html?doc=html/reading/archives.ru.md&lang=ru)

- [`archive.zip_entry_isdir`](../../docs/core_catalog/bindings/archive.lm2#L745)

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

  **Форма вызова [`zip_entry_isdir`](../../docs/core_catalog/bindings/archive.lm2#L745):**

  ```lm2
  archive.kuba_zip\zip_entry_isdir(input_zip)
  ```

  **Реализация C:** [zip.c:2343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-2343)

  Источник: [zip.h:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-314) · [LMX adapter: archive.lm2:731](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-731) · [zip.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-322) · [LMX adapter: archive.lm2:731](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-731)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_kuba_zip.ru.md#method-capi_912de4f45cdab70e).

  <a id="reading-method-capi_912de4f45cdab70e"></a>

  [По теме: Как archive объединяет файлы и возвращает их при extraction](../read.html?doc=html/reading/archives.ru.md&lang=ru)

- [`archive.zip_entry_issymlink`](../../docs/core_catalog/bindings/archive.lm2#L752)

  Определяет, является ли текущая запись zip символической ссылкой.

  **Результат:** код возврата - 1 (истина), 0 (ложь), отрицательное число (< 0) при ошибке.

  **Форма вызова [`zip_entry_issymlink`](../../docs/core_catalog/bindings/archive.lm2#L752):**

  ```lm2
  archive.kuba_zip\zip_entry_issymlink(input_zip)
  ```

  **Реализация C:** [zip.c:2366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-2366)

  Источник: [zip.h:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-324) · [LMX adapter: archive.lm2:731](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-731) · [zip.h:332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-332) · [LMX adapter: archive.lm2:731](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-731)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_kuba_zip.ru.md#method-capi_24fc15f4a09683db).

  <a id="reading-method-capi_24fc15f4a09683db"></a>

  [По теме: Как archive объединяет файлы и возвращает их при extraction](../read.html?doc=html/reading/archives.ru.md&lang=ru)

- [`archive.zip_entry_name`](../../docs/core_catalog/bindings/archive.lm2#L727)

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

  **Форма вызова [`zip_entry_name`](../../docs/core_catalog/bindings/archive.lm2#L727):**

  ```lm2
  archive.kuba_zip\zip_entry_name(input_zip)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Основное различие между именем пользовательской записи и именем локальной записи — это необязательный относительный путь.
  В соответствии со спецификацией format файла .ZIP — сохраненный путь не должен содержать букву диска или устройства или косую черту в начале.
  Все косые черты должны быть прямыми '/', а не обратными косыми чертами '\' для совместимости с файловыми системами Amiga, UNIX и т. д.

  </details>

  **Реализация C:** [zip.c:2326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-2326)

  Источник: [zip.h:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-289) · [LMX adapter: archive.lm2:720](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-720) · [zip.h:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-303) · [LMX adapter: archive.lm2:720](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-720)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_kuba_zip.ru.md#method-capi_3b5826a9745bb4f1).

  <a id="reading-method-capi_3b5826a9745bb4f1"></a>

  [По теме: Как archive объединяет файлы и возвращает их при extraction](../read.html?doc=html/reading/archives.ru.md&lang=ru)

- [`archive.zip_entry_size`](../../docs/core_catalog/bindings/archive.lm2#L821)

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

  **Форма вызова [`zip_entry_size`](../../docs/core_catalog/bindings/archive.lm2#L821):**

  ```lm2
  archive.kuba_zip\zip_entry_size(input_zip)
  ```

  **Реализация C:** [zip.c:2381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-2381)

  Источник: [zip.h:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-334) · [LMX adapter: archive.lm2:792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-792) · [zip.h:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-342) · [LMX adapter: archive.lm2:792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-792)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_kuba_zip.ru.md#method-capi_f65ca532064869ff).

  <a id="reading-method-capi_f65ca532064869ff"></a>

  [По теме: Как archive объединяет файлы и возвращает их при extraction](../read.html?doc=html/reading/archives.ru.md&lang=ru)

- [`archive.zip_entry_uncomp_size`](../../docs/core_catalog/bindings/archive.lm2#L828)

  Возвращает несжатый размер текущей записи zip.

  **Результат:** несжатый размер в byte.

  **Форма вызова [`zip_entry_uncomp_size`](../../docs/core_catalog/bindings/archive.lm2#L828):**

  ```lm2
  archive.kuba_zip\zip_entry_uncomp_size(input_zip)
  ```

  **Реализация C:** [zip.c:2385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-2385)

  Источник: [zip.h:344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-344) · [LMX adapter: archive.lm2:792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-792) · [zip.h:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-351) · [LMX adapter: archive.lm2:792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-792)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_kuba_zip.ru.md#method-capi_229c88073ab9303c).

  <a id="reading-method-capi_229c88073ab9303c"></a>

  [По теме: Как archive объединяет файлы и возвращает их при extraction](../read.html?doc=html/reading/archives.ru.md&lang=ru)

- [`archive.zip_offset`](../../docs/core_catalog/bindings/archive.lm2#L650)

  Возвращает offset в stream, где находится zip-заголовок.

  **Результат:** код возврата — 0 в случае успеха, отрицательное число (< 0) в случае ошибки.

  **Форма вызова [`zip_offset`](../../docs/core_catalog/bindings/archive.lm2#L650):**

  ```lm2
  archive.kuba_zip\zip_offset(input_zip input_offset)
  ```

  **Реализация C:** [zip.c:1717](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-1717)

  Источник: [zip.h:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-228) · [LMX adapter: archive.lm2:641](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-641) · [zip.h:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-236) · [LMX adapter: archive.lm2:641](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-641)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_kuba_zip.ru.md#method-capi_9d75fc1847b88a41).

  <a id="reading-method-capi_9d75fc1847b88a41"></a>

  [По теме: Как archive объединяет файлы и возвращает их при extraction](../read.html?doc=html/reading/archives.ru.md&lang=ru)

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
            order := archive.minizip\unzStringFileNameCompare(first second mode)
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
    archiveFile :@archive.kuba_zip\struct_zip_t
    return: int
    run:
        size :ulonglong archive.kuba_zip\zip_entry_size(archiveFile)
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

- [`archive.gzerror`](../../docs/core_catalog/bindings/archive.lm2#L12169)

  То же, что и gzclose(), но gzclose_r() используется только при чтении, а gzclose_w() — только при записи или добавлении. Преимущество использования их вместо gzclose() заключается в том, что они позволяют избежать связывания кода сжатия или распаковки zlib, который не используется только при чтении или только записи соответственно. Если используется gzclose(), то код сжатия и распаковки будет включен в приложение при связывании со статической библиотекой zlib.

  **Форма вызова [`gzerror`](../../docs/core_catalog/bindings/archive.lm2#L12169):**

  ```lm2
  archive.zlib\gzerror(input_file input_errnum)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  -- см. zlib.h --

  </details>

  **Реализация C:** [gzlib.c:517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzlib.c&lang=ru#line-517)

  Источник: [gzlib.c:516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzlib.c&lang=ru#line-516) · [zlib.h:1774](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=ru#line-1774) · [LMX adapter: archive.lm2:12158](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-12158)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_2e5cfd16b44b5c42).

  <a id="reading-method-capi_2e5cfd16b44b5c42"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.mtar_strerror`](../../docs/core_catalog/bindings/archive.lm2#L8068)

  **Форма вызова [`mtar_strerror`](../../docs/core_catalog/bindings/archive.lm2#L8068):**

  ```lm2
  archive.microtar\mtar_strerror(input_err)
  ```

  **Реализация C:** [microtar.c:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.c&lang=ru#line-140)

  Источник: [microtar.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.h&lang=ru#line-63) · [LMX adapter: archive.lm2:8063](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8063)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_microtar.ru.md#method-capi_e87b93434283606d).

  <a id="reading-method-capi_e87b93434283606d"></a>

  [По теме: Как archive объединяет файлы и возвращает их при extraction](../read.html?doc=html/reading/archives.ru.md&lang=ru)

- [`archive.mz_zip_clear_last_error`](../../docs/core_catalog/bindings/archive.lm2#L10045)

  **Форма вызова [`mz_zip_clear_last_error`](../../docs/core_catalog/bindings/archive.lm2#L10045):**

  ```lm2
  archive.miniz\mz_zip_clear_last_error(input_pZip)
  ```

  **Реализация C:** [miniz_zip.c:4704](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-4704)

  Источник: [miniz_zip.h:258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-258) · [LMX adapter: archive.lm2:10040](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10040)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_099c57af46554ca3).

  <a id="reading-method-capi_099c57af46554ca3"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.mz_zip_get_archive_size`](../../docs/core_catalog/bindings/archive.lm2#L10036)

  **Форма вызова [`mz_zip_get_archive_size`](../../docs/core_catalog/bindings/archive.lm2#L10036):**

  ```lm2
  archive.miniz\mz_zip_get_archive_size(input_pZip)
  ```

  **Реализация C:** [miniz_zip.c:4821](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-4821)

  Источник: [miniz_zip.h:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-247) · [LMX adapter: archive.lm2:10026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10026)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_f720f9c2ca0bc019).

  <a id="reading-method-capi_f720f9c2ca0bc019"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.mz_zip_get_central_dir_size`](../../docs/core_catalog/bindings/archive.lm2#L10093)

  Текущий максимальный поддерживаемый размер: <= MZ_UINT32_MAX.

  **Форма вызова [`mz_zip_get_central_dir_size`](../../docs/core_catalog/bindings/archive.lm2#L10093):**

  ```lm2
  archive.miniz\mz_zip_get_central_dir_size(input_pZip)
  ```

  <a id="worked-capi_677316e56f9910b4"></a>
  **Пример на LMX · `mz_zip_get_central_dir_size`**

  Сравним результат `mz_zip_get_central_dir_size` с порогом 16, включая саму границу.

  ```lm2
  measured :size_t archive.miniz\mz_zip_get_central_dir_size(pZip)
  atLeast16 :int (measured >= 16)
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  **Реализация C:** [miniz_zip.c:4808](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-4808)

  Источник: [miniz_zip.h:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-289) · [LMX adapter: archive.lm2:10087](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10087) · [miniz_zip.h:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-290) · [LMX adapter: archive.lm2:10087](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10087)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_677316e56f9910b4).

  <a id="reading-method-capi_677316e56f9910b4"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.mz_zip_get_cfile`](../../docs/core_catalog/bindings/archive.lm2#L10083)

  **Форма вызова [`mz_zip_get_cfile`](../../docs/core_catalog/bindings/archive.lm2#L10083):**

  ```lm2
  archive.miniz\mz_zip_get_cfile(input_pZip)
  ```

  **Реализация C:** [miniz_zip.c:4835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-4835)

  Источник: [miniz_zip.h:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-249) · [LMX adapter: archive.lm2:10078](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10078)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_3df01b7b32766438).

  <a id="reading-method-capi_3df01b7b32766438"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.mz_zip_get_error_string`](../../docs/core_catalog/bindings/archive.lm2#L9925)

  **Форма вызова [`mz_zip_get_error_string`](../../docs/core_catalog/bindings/archive.lm2#L9925):**

  ```lm2
  archive.miniz\mz_zip_get_error_string(input_mz_err)
  ```

  **Реализация C:** [miniz_zip.c:4722](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-4722)

  Источник: [miniz_zip.h:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-260) · [LMX adapter: archive.lm2:9920](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9920)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_6df54e900dd639c6).

  <a id="reading-method-capi_6df54e900dd639c6"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.mz_zip_get_last_error`](../../docs/core_catalog/bindings/archive.lm2#L10050)

  **Форма вызова [`mz_zip_get_last_error`](../../docs/core_catalog/bindings/archive.lm2#L10050):**

  ```lm2
  archive.miniz\mz_zip_get_last_error(input_pZip)
  ```

  **Реализация C:** [miniz_zip.c:4709](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-4709)

  Источник: [miniz_zip.h:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-259) · [LMX adapter: archive.lm2:10040](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10040)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_ea8d3f33599b4797).

  <a id="reading-method-capi_ea8d3f33599b4797"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.mz_zip_get_mode`](../../docs/core_catalog/bindings/archive.lm2#L10065)

  ------------------- Разные утилиты

  **Форма вызова [`mz_zip_get_mode`](../../docs/core_catalog/bindings/archive.lm2#L10065):**

  ```lm2
  archive.miniz\mz_zip_get_mode(input_pZip)
  ```

  **Реализация C:** [miniz_zip.c:4673](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-4673)

  Источник: [miniz_zip.c:4671](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-4671) · [miniz_zip.h:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-241) · [LMX adapter: archive.lm2:10059](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10059)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_c95dbd979ed5591f).

  <a id="reading-method-capi_c95dbd979ed5591f"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.mz_zip_get_type`](../../docs/core_catalog/bindings/archive.lm2#L10074)

  **Форма вызова [`mz_zip_get_type`](../../docs/core_catalog/bindings/archive.lm2#L10074):**

  ```lm2
  archive.miniz\mz_zip_get_type(input_pZip)
  ```

  **Реализация C:** [miniz_zip.c:4678](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-4678)

  Источник: [miniz_zip.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-242) · [LMX adapter: archive.lm2:10069](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10069)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_6d359dfce558031b).

  <a id="reading-method-capi_6d359dfce558031b"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.mz_zip_is_zip64`](../../docs/core_catalog/bindings/archive.lm2#L9992)

  Файл считается zip64, если он содержит маркер конца центрального каталога zip64 или если он содержит какие-либо field расширенной информации о файле zip64 в центральном каталоге.

  **Форма вызова [`mz_zip_is_zip64`](../../docs/core_catalog/bindings/archive.lm2#L9992):**

  ```lm2
  archive.miniz\mz_zip_is_zip64(input_pZip)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. Тот факт, что архив не в формате zip64, не обязательно означает, что в нем нет дополнительного field расширенной информации Zip64, ага.

  </details>

  **Реализация C:** [miniz_zip.c:4800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-4800)

  Источник: [miniz_zip.c:4799](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-4799) · [miniz_zip.h:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-285) · [LMX adapter: archive.lm2:9979](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9979)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_fc118c6b35ce121c).

  <a id="reading-method-capi_fc118c6b35ce121c"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.mz_zip_peek_last_error`](../../docs/core_catalog/bindings/archive.lm2#L10055)

  **Форма вызова [`mz_zip_peek_last_error`](../../docs/core_catalog/bindings/archive.lm2#L10055):**

  ```lm2
  archive.miniz\mz_zip_peek_last_error(input_pZip)
  ```

  **Реализация C:** [miniz_zip.c:4696](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-4696)

  Источник: [miniz_zip.h:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-257) · [LMX adapter: archive.lm2:10040](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10040)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_e9df8140cd0e9383).

  <a id="reading-method-capi_e9df8140cd0e9383"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.mz_zip_set_last_error`](../../docs/core_catalog/bindings/archive.lm2#L9546)

  Обратите внимание, что функция m_last_error не является thread-safe.

  **Форма вызова [`mz_zip_set_last_error`](../../docs/core_catalog/bindings/archive.lm2#L9546):**

  ```lm2
  archive.miniz\mz_zip_set_last_error(input_pZip input_err_num)
  ```

  **Реализация C:** [miniz_zip.c:4683](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-4683)

  Источник: [miniz_zip.h:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-255) · [LMX adapter: archive.lm2:9538](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9538) · [miniz_zip.h:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-256) · [LMX adapter: archive.lm2:9538](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9538)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_77f6932b6bb735b5).

  <a id="reading-method-capi_77f6932b6bb735b5"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.unzGetCurrentFileZStreamPos64`](../../docs/core_catalog/bindings/archive.lm2#L11519)

  Дополнение для GDAL : START

  **Форма вызова [`unzGetCurrentFileZStreamPos64`](../../docs/core_catalog/bindings/archive.lm2#L11519):**

  ```lm2
  archive.minizip\unzGetCurrentFileZStreamPos64(input_file)
  ```

  **Реализация C:** [unzip.c:1524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-1524)

  Источник: [unzip.c:1522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-1522) · [unzip.h:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=ru#line-325) · [LMX adapter: archive.lm2:11513](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11513)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_fa8be89d24bf47e5).

  <a id="reading-method-capi_fa8be89d24bf47e5"></a>

  [По теме: Как archive объединяет файлы и возвращает их при extraction](../read.html?doc=html/reading/archives.ru.md&lang=ru)

- [`archive.unzGetGlobalComment`](../../docs/core_catalog/bindings/archive.lm2#L10938)

  Запишите информацию о ZipFile в structure *pglobal_info. Никакой подготовки конструкции не требуется, верните UNZ_OK, если проблем нет.

  **Форма вызова [`unzGetGlobalComment`](../../docs/core_catalog/bindings/archive.lm2#L10938):**

  ```lm2
  archive.minizip\unzGetGlobalComment(input_file input_szComment input_uSizeBuf)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Получите глобальную string комментария ZipFile в buffer szComment.
  uSizeBuf — размер buffer szComment.
  вернуть количество скопированных byte или error code <0

  </details>

  **Реализация C:** [unzip.c:1913](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-1913)

  Источник: [unzip.c:1908](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-1908) · [unzip.h:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=ru#line-211) · [LMX adapter: archive.lm2:10927](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10927)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_e1c12f37dd13b9a3).

  <a id="reading-method-capi_e1c12f37dd13b9a3"></a>

  [По теме: Как archive объединяет файлы и возвращает их при extraction](../read.html?doc=html/reading/archives.ru.md&lang=ru)

- [`archive.unzGetLocalExtrafield`](../../docs/core_catalog/bindings/archive.lm2#L11129)

  вернуть 1, если был достигнут конец файла, 0 в другом месте

  **Форма вызова [`unzGetLocalExtrafield`](../../docs/core_catalog/bindings/archive.lm2#L11129):**

  ```lm2
  archive.minizip\unzGetLocalExtrafield(input_file input_buf input_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Прочитать дополнительное field из текущего файла (открытого unzOpenCurrentFile). Это версия дополнительного field с локальным заголовком (иногда в версии с локальным заголовком содержится больше информации, чем в центральном заголовке).

  если buf==NULL, он возвращает размер локального дополнительного field, которое можно прочитать

  если buf!=NULL, len — размер buffer, дополнительный заголовок копируется в buf.
  return value — это количество byte, скопированных в buf, или (если <0) error code.

  </details>

  **Реализация C:** [unzip.c:1820](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-1820)

  Источник: [unzip.c:1808](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-1808) · [unzip.h:407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=ru#line-407) · [LMX adapter: archive.lm2:11119](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11119)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_0b2b96eeee1a3952).

  <a id="reading-method-capi_0b2b96eeee1a3952"></a>

  [По теме: Как archive объединяет файлы и возвращает их при extraction](../read.html?doc=html/reading/archives.ru.md&lang=ru)

- [`archive.unzeof`](../../docs/core_catalog/bindings/archive.lm2#L11574)

  Укажите текущую позицию в несжатых данных

  **Форма вызова [`unzeof`](../../docs/core_catalog/bindings/archive.lm2#L11574):**

  ```lm2
  archive.minizip\unzeof(input_file)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  вернуть 1, если был достигнут конец файла, 0 в другом месте

  </details>

  **Реализация C:** [unzip.c:1789](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-1789)

  Источник: [unzip.c:1786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-1786) · [unzip.h:402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=ru#line-402) · [LMX adapter: archive.lm2:11534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11534)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_1ee9a514ffe55428).

  <a id="reading-method-capi_1ee9a514ffe55428"></a>

  [По теме: Как archive объединяет файлы и возвращает их при extraction](../read.html?doc=html/reading/archives.ru.md&lang=ru)

- [`archive.unztell`](../../docs/core_catalog/bindings/archive.lm2#L11594)

  Чтение byte из текущего файла (открытого unzOpenCurrentFile), buf содержит buffer, куда необходимо скопировать данные, размером len.

  **Форма вызова [`unztell`](../../docs/core_catalog/bindings/archive.lm2#L11594):**

  ```lm2
  archive.minizip\unztell(input_file)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  вернуть количество скопированных byte, если скопированы некоторые byte, вернуть 0, если был достигнут конец файла, вернуть <0 с error code, если есть ошибка (UNZ_ERRNO для ошибки IO или ошибка zLib для ошибки распаковки)

  Укажите текущую позицию в несжатых данных

  </details>

  **Реализация C:** [unzip.c:1756](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-1756)

  Источник: [unzip.c:1753](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-1753) · [unzip.h:388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=ru#line-388) · [LMX adapter: archive.lm2:11587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11587)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_77e0ca4e49272a13).

  <a id="reading-method-capi_77e0ca4e49272a13"></a>

  [По теме: Как archive объединяет файлы и возвращает их при extraction](../read.html?doc=html/reading/archives.ru.md&lang=ru)

- [`archive.unztell64`](../../docs/core_catalog/bindings/archive.lm2#L11530)

  **Форма вызова [`unztell64`](../../docs/core_catalog/bindings/archive.lm2#L11530):**

  ```lm2
  archive.minizip\unztell64(input_file)
  ```

  **Реализация C:** [unzip.c:1770](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-1770)

  Источник: [unzip.h:401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=ru#line-401) · [LMX adapter: archive.lm2:11513](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11513)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_3cab8238d2b9846a).

  <a id="reading-method-capi_3cab8238d2b9846a"></a>

  [По теме: Как archive объединяет файлы и возвращает их при extraction](../read.html?doc=html/reading/archives.ru.md&lang=ru)

- [`archive.zip_cstream_openwitherror`](../../docs/core_catalog/bindings/archive.lm2#L518)

  Открывает zip-архив из существующего stream FILE с уровнем сжатия, используя заданный режим. function дополнительно возвращает @param errnum — stream не будет закрыт при вызове zip_close.

  **Результат:** обработчик zip-архива или NULL при ошибке

  **Форма вызова [`zip_cstream_openwitherror`](../../docs/core_catalog/bindings/archive.lm2#L518):**

  ```lm2
  archive.kuba_zip\zip_cstream_openwitherror(input_stream input_level input_mode input_errnum)
  ```

  **Реализация C:** [zip.c:3237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-3237)

  Источник: [zip.h:662](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-662) · [LMX adapter: archive.lm2:503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-503) · [zip.h:678](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-678) · [LMX adapter: archive.lm2:503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-503)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_kuba_zip.ru.md#method-capi_e02077be556131c7).

  <a id="reading-method-capi_e02077be556131c7"></a>

  [По теме: Как archive объединяет файлы и возвращает их при extraction](../read.html?doc=html/reading/archives.ru.md&lang=ru)

- [`archive.zip_entries_total`](../../docs/core_catalog/bindings/archive.lm2#L770)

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

  **Форма вызова [`zip_entries_total`](../../docs/core_catalog/bindings/archive.lm2#L770):**

  ```lm2
  archive.kuba_zip\zip_entries_total(input_zip)
  ```

  **Реализация C:** [zip.c:2947](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-2947)

  Источник: [zip.h:505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-505) · [LMX adapter: archive.lm2:763](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-763) · [zip.h:514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-514) · [LMX adapter: archive.lm2:763](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-763)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_kuba_zip.ru.md#method-capi_cafd60720e1ee524).

  <a id="reading-method-capi_cafd60720e1ee524"></a>

  [По теме: Как archive объединяет файлы и возвращает их при extraction](../read.html?doc=html/reading/archives.ru.md&lang=ru)

- [`archive.zip_is64`](../../docs/core_catalog/bindings/archive.lm2#L759)

  Определяет, имеет ли архив конец заголовков центрального каталога в формате zip64.

  **Результат:** код возврата - 1 (истина), 0 (ложь), отрицательное число (< 0) при ошибке.

  **Форма вызова [`zip_is64`](../../docs/core_catalog/bindings/archive.lm2#L759):**

  ```lm2
  archive.kuba_zip\zip_is64(input_zip)
  ```

  **Реализация C:** [zip.c:1708](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-1708)

  Источник: [zip.h:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-218) · [LMX adapter: archive.lm2:731](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-731) · [zip.h:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-226) · [LMX adapter: archive.lm2:731](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-731)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_kuba_zip.ru.md#method-capi_530dcb56943e3feb).

  <a id="reading-method-capi_530dcb56943e3feb"></a>

  [По теме: Как archive объединяет файлы и возвращает их при extraction](../read.html?doc=html/reading/archives.ru.md&lang=ru)

- [`archive.zip_open_with_password_and_error`](../../docs/core_catalog/bindings/archive.lm2#L378)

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

  **Форма вызова [`zip_open_with_password_and_error`](../../docs/core_catalog/bindings/archive.lm2#L378):**

  ```lm2
  archive.kuba_zip\zip_open_with_password_and_error(input_zipname input_level input_mode input_password input_errnum)
  ```

  **Реализация C:** [zip.c:1594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-1594)

  Источник: [zip.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-195) · [LMX adapter: archive.lm2:362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-362) · [zip.h:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-208) · [LMX adapter: archive.lm2:362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-362)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_kuba_zip.ru.md#method-capi_4c9bd5bcf68436db).

  <a id="reading-method-capi_4c9bd5bcf68436db"></a>

  [По теме: Как archive объединяет файлы и возвращает их при extraction](../read.html?doc=html/reading/archives.ru.md&lang=ru)

- [`archive.zip_openwitherror`](../../docs/core_catalog/bindings/archive.lm2#L397)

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

  **Форма вызова [`zip_openwitherror`](../../docs/core_catalog/bindings/archive.lm2#L397):**

  ```lm2
  archive.kuba_zip\zip_openwitherror(input_zipname input_level input_mode input_errnum)
  ```

  **Реализация C:** [zip.c:1487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-1487)

  Источник: [zip.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-162) · [LMX adapter: archive.lm2:383](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-383) · [zip.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-177) · [LMX adapter: archive.lm2:383](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-383)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_kuba_zip.ru.md#method-capi_91d8527519970d95).

  <a id="reading-method-capi_91d8527519970d95"></a>

  [По теме: Как archive объединяет файлы и возвращает их при extraction](../read.html?doc=html/reading/archives.ru.md&lang=ru)

- [`archive.zip_stream_openwitherror`](../../docs/core_catalog/bindings/archive.lm2#L479)

  Открывает stream zip-архива в memory. function дополнительно возвращает @param errnum —

  **Результат:** обработчик zip-архива или NULL при ошибке

  **Форма вызова [`zip_stream_openwitherror`](../../docs/core_catalog/bindings/archive.lm2#L479):**

  ```lm2
  archive.kuba_zip\zip_stream_openwitherror(input_stream input_size input_level input_mode input_errnum)
  ```

  **Реализация C:** [zip.c:3077](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-3077)

  Источник: [zip.h:602](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-602) · [LMX adapter: archive.lm2:462](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-462) · [zip.h:619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-619) · [LMX adapter: archive.lm2:462](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-462)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_kuba_zip.ru.md#method-capi_954666ac4401e4b1).

  <a id="reading-method-capi_954666ac4401e4b1"></a>

  [По теме: Как archive объединяет файлы и возвращает их при extraction](../read.html?doc=html/reading/archives.ru.md&lang=ru)

- [`archive.zip_strerror`](../../docs/core_catalog/bindings/archive.lm2#L288)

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

  **Форма вызова [`zip_strerror`](../../docs/core_catalog/bindings/archive.lm2#L288):**

  ```lm2
  archive.kuba_zip\zip_strerror(input_errnum)
  ```

  **Реализация C:** [zip.c:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-355)

  Источник: [zip.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-131) · [LMX adapter: archive.lm2:281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-281) · [zip.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-137) · [LMX adapter: archive.lm2:281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-281)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_kuba_zip.ru.md#method-capi_28d1d364fc475166).

  <a id="reading-method-capi_28d1d364fc475166"></a>

  [По теме: Как archive объединяет файлы и возвращает их при extraction](../read.html?doc=html/reading/archives.ru.md&lang=ru)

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

- [`archive.SzArEx_Extract`](../../docs/core_catalog/bindings/archive.lm2#L6380)

  SzArEx_Extract извлекает файл из архива

  **Форма вызова [`SzArEx_Extract`](../../docs/core_catalog/bindings/archive.lm2#L6380):**

  ```lm2
  archive.lzma_sdk\SzArEx_Extract(input_db input_inStream input_fileIndex input_blockIndex input_outBuffer input_outBufferSize input_offset input_outSizeProcessed input_allocMain input_allocTemp)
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

  Источник: [7z.h:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7z.h&lang=ru#line-155) · [LMX adapter: archive.lm2:6359](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-6359) · [7z.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7z.h&lang=ru#line-175) · [LMX adapter: archive.lm2:6359](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-6359)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_129fb708ed963e15).

  <a id="reading-method-capi_129fb708ed963e15"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.mz_zip_add_mem_to_archive_file_in_place`](../../docs/core_catalog/bindings/archive.lm2#L8352)

  TODO: Возможно, добавить возможность оставить существующий центральный каталог на месте на случай, если дополнение закроется? Затем мы могли бы обрезать файл (чтобы старый центральный каталог был в конце), если что-то пойдет не так.

  **Форма вызова [`mz_zip_add_mem_to_archive_file_in_place`](../../docs/core_catalog/bindings/archive.lm2#L8352):**

  ```lm2
  archive.miniz\mz_zip_add_mem_to_archive_file_in_place(input_pZip_filename input_pArchive_name input_pBuf input_buf_size input_pComment input_comment_size input_level_and_flags)
  ```

  **Реализация C:** [miniz_zip.c:4525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-4525)

  Источник: [miniz_zip.h:436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-436) · [LMX adapter: archive.lm2:8332](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8332) · [miniz_zip.h:437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-437) · [LMX adapter: archive.lm2:8332](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8332)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_a41c31a5fb0745bc).

  <a id="reading-method-capi_a41c31a5fb0745bc"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.mz_zip_add_mem_to_archive_file_in_place_v2`](../../docs/core_catalog/bindings/archive.lm2#L8377)

  **Форма вызова [`mz_zip_add_mem_to_archive_file_in_place_v2`](../../docs/core_catalog/bindings/archive.lm2#L8377):**

  ```lm2
  archive.miniz\mz_zip_add_mem_to_archive_file_in_place_v2(input_pZip_filename input_pArchive_name input_pBuf input_buf_size input_pComment input_comment_size input_level_and_flags input_pErr)
  ```

  **Реализация C:** [miniz_zip.c:4530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-4530)

  Источник: [miniz_zip.h:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-438) · [LMX adapter: archive.lm2:8357](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8357)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_aa4632b7dca09c00).

  <a id="reading-method-capi_aa4632b7dca09c00"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.mz_zip_extract_archive_file_to_heap`](../../docs/core_catalog/bindings/archive.lm2#L8395)

  Возвращает NULL в случае ошибки.

  **Форма вызова [`mz_zip_extract_archive_file_to_heap`](../../docs/core_catalog/bindings/archive.lm2#L8395):**

  ```lm2
  archive.miniz\mz_zip_extract_archive_file_to_heap(input_pZip_filename input_pArchive_name input_pSize input_flags)
  ```

  **Реализация C:** [miniz_zip.c:4662](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-4662)

  Источник: [miniz_zip.h:443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-443) · [LMX adapter: archive.lm2:8382](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8382) · [miniz_zip.h:444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-444) · [LMX adapter: archive.lm2:8382](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8382)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_606d07360d716d0f).

  <a id="reading-method-capi_606d07360d716d0f"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.mz_zip_extract_archive_file_to_heap_v2`](../../docs/core_catalog/bindings/archive.lm2#L8327)

  **Форма вызова [`mz_zip_extract_archive_file_to_heap_v2`](../../docs/core_catalog/bindings/archive.lm2#L8327):**

  ```lm2
  archive.miniz\mz_zip_extract_archive_file_to_heap_v2(input_pZip_filename input_pArchive_name input_pComment input_pSize input_flags input_pErr)
  ```

  **Реализация C:** [miniz_zip.c:4623](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-4623)

  Источник: [miniz_zip.h:445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-445) · [LMX adapter: archive.lm2:8312](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8312)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_8e41cdb6c3e1f423).

  <a id="reading-method-capi_8e41cdb6c3e1f423"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.zip_entries_delete`](../../docs/core_catalog/bindings/archive.lm2#L534)

  Удаляет записи zip-архива.

  **Результат:** количество удаленных записей или отрицательное число (< 0) в случае ошибки.

  **Форма вызова [`zip_entries_delete`](../../docs/core_catalog/bindings/archive.lm2#L534):**

  ```lm2
  archive.kuba_zip\zip_entries_delete(input_zip input_entries input_len)
  ```

  <a id="worked-capi_58c22a1bf46c20dd"></a>
  **Пример на LMX · `zip_entries_delete`**

  Соберём входные данные для `zip_entries_delete` в одном описании метода.

  ```lm2
  ReadZipEntriesDelete:
      zip :@archive.kuba_zip\struct_zip_t
      const: entries :@[]@char
      len :size_t
      return: native_ssize_t
      run:
          return: archive.kuba_zip\zip_entries_delete(zip entries len)
  ```

  При вызове `run` получим значение типа `native_ssize_t`. Его можно передать следующему методу с таким же типом входа.

  **Реализация C:** [zip.c:2958](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-2958)

  Источник: [zip.h:518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-518) · [LMX adapter: archive.lm2:523](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-523) · [zip.h:526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-526) · [LMX adapter: archive.lm2:523](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-523)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_kuba_zip.ru.md#method-capi_58c22a1bf46c20dd).

  <a id="reading-method-capi_58c22a1bf46c20dd"></a>

  [По теме: Как archive объединяет файлы и возвращает их при extraction](../read.html?doc=html/reading/archives.ru.md&lang=ru)

- [`archive.zip_entries_deletebyindex`](../../docs/core_catalog/bindings/archive.lm2#L680)

  Удаляет записи zip-архива.

  **Результат:** количество удаленных записей или отрицательное число (< 0) в случае ошибки.

  **Форма вызова [`zip_entries_deletebyindex`](../../docs/core_catalog/bindings/archive.lm2#L680):**

  ```lm2
  archive.kuba_zip\zip_entries_deletebyindex(input_zip input_entries input_len)
  ```

  **Реализация C:** [zip.c:2996](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-2996)

  Источник: [zip.h:529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-529) · [LMX adapter: archive.lm2:669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-669) · [zip.h:537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-537) · [LMX adapter: archive.lm2:669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-669)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_kuba_zip.ru.md#method-capi_7310ee83d2f9a8a6).

  <a id="reading-method-capi_7310ee83d2f9a8a6"></a>

  [По теме: Как archive объединяет файлы и возвращает их при extraction](../read.html?doc=html/reading/archives.ru.md&lang=ru)

- [`archive.zip_extract`](../../docs/core_catalog/bindings/archive.lm2#L321)

  Извлекает файл zip-архива в каталог.

  **Результат:** код возврата — 0 в случае успеха, отрицательное число (< 0) в случае ошибки.

  **Форма вызова [`zip_extract`](../../docs/core_catalog/bindings/archive.lm2#L321):**

  ```lm2
  archive.kuba_zip\zip_extract(input_zipname input_dir input_on_extract_entry input_arg)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если on_extract_entry не NULL, callback будет вызван после успешного извлечения каждой записи zip.
  Возврат отрицательного значения из callback приведет к прерыванию и возврату ошибки. Последний argument (void *arg) является необязательным, его можно использовать для передачи данных в callback on_extract_entry.

  </details>

  **Реализация C:** [zip.c:3382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-3382)

  Источник: [zip.h:706](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-706) · [LMX adapter: archive.lm2:309](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-309) · [zip.h:722](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-722) · [LMX adapter: archive.lm2:309](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-309)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_kuba_zip.ru.md#method-capi_d77a201e748c0329).

  <a id="reading-method-capi_d77a201e748c0329"></a>

  [По теме: Как archive объединяет файлы и возвращает их при extraction](../read.html?doc=html/reading/archives.ru.md&lang=ru)

- [`archive.zip_stream_extract`](../../docs/core_catalog/bindings/archive.lm2#L417)

  Извлекает stream zip-архива в каталог.

  **Результат:** код возврата — 0 в случае успеха, отрицательное число (< 0) в случае ошибки.

  **Форма вызова [`zip_stream_extract`](../../docs/core_catalog/bindings/archive.lm2#L417):**

  ```lm2
  archive.kuba_zip\zip_stream_extract(input_stream input_size input_dir input_on_extract input_arg)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если on_extract не NULL, callback будет вызван после успешного извлечения каждой записи zip.
  Возврат отрицательного значения из callback приведет к прерыванию и возврату ошибки. Последний argument (void *arg) является необязательным, его можно использовать для передачи данных в callback on_extract.

  </details>

  **Реализация C:** [zip.c:3039](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-3039)

  Источник: [zip.h:545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-545) · [LMX adapter: archive.lm2:402](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-402) · [zip.h:563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-563) · [LMX adapter: archive.lm2:402](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-402)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_kuba_zip.ru.md#method-capi_4fa962875eff8aa2).

  <a id="reading-method-capi_4fa962875eff8aa2"></a>

  [По теме: Как archive объединяет файлы и возвращает их при extraction](../read.html?doc=html/reading/archives.ru.md&lang=ru)

### Открытие и завершение архива

| Аргументы | Назначение и использование |
| --- | --- |
| `pZip`, `tar`, `zip`, `zipname`, `file`, `inStream` | Открытый архив, его поток или путь к файлу. Операции над текущей записью используют тот же архив, в котором она была открыта. |
| `size`, `buf`, `pBuf`, `pMem`, `bufsize`, `len` | Буфер содержимого и его размер в байтах. Для read предоставляют место для данных, для write — записываемые данные. |
| `flags`, `level`, `password` | Формат и параметры записи: метод и уровень сжатия, флаги, режим raw/ZIP64 и параметры защиты там, где они предусмотрены операцией. |
| `pFilename`, `path`, `size`, `stream`, `pName`, `pFile`, `archive_size`, `existing_size` | Источник или назначение архива: путь, уже открытый файл либо область памяти с длиной. |
| `size_to_reserve_at_beginning`, `initial_allocation_size`, `file_start_ofs`, `file_ofs`, `ppBuf`, `pSize` | Резерв памяти и смещения задают размещение архива. При завершении heap-архива ppBuf и pSize получают готовый буфер и его размер. |
| `p`, `pzlib_filefunc_def`, `alloc`, `allocMain`, `allocTemp` | Состояние архивного API и выбранные аллокаторы или файловые callbacks. Освобождение использует тот же комплект функций, что и создание. |

- [`archive.SzArEx_Free`](../../docs/core_catalog/bindings/archive.lm2#L5746)

  **Форма вызова [`SzArEx_Free`](../../docs/core_catalog/bindings/archive.lm2#L5746):**

  ```lm2
  archive.lzma_sdk\SzArEx_Free(input_p input_alloc)
  ```

  Источник: [7z.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7z.h&lang=ru#line-136) · [LMX adapter: archive.lm2:5740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-5740)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_045ea1790a6ee0bc).

  <a id="reading-method-capi_045ea1790a6ee0bc"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.SzArEx_Init`](../../docs/core_catalog/bindings/archive.lm2#L7261)

  **Форма вызова [`SzArEx_Init`](../../docs/core_catalog/bindings/archive.lm2#L7261):**

  ```lm2
  archive.lzma_sdk\SzArEx_Init(input_p)
  ```

  Источник: [7z.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7z.h&lang=ru#line-135) · [LMX adapter: archive.lm2:7257](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-7257)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_e593529153a14804).

  <a id="reading-method-capi_e593529153a14804"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.SzArEx_Open`](../../docs/core_catalog/bindings/archive.lm2#L5735)

  SzArEx_Open Ошибки: SZ_ERROR_NO_ARCHIVE SZ_ERROR_ARCHIVE SZ_ERROR_UNSUPPORTED SZ_ERROR_MEM SZ_ERROR_CRC SZ_ERROR_INPUT_EOF SZ_ERROR_FAIL

  **Форма вызова [`SzArEx_Open`](../../docs/core_catalog/bindings/archive.lm2#L5735):**

  ```lm2
  archive.lzma_sdk\SzArEx_Open(input_p input_inStream input_allocMain input_allocTemp)
  ```

  **Реализация C:** [7zArcIn.c:1593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zArcIn.c&lang=ru#line-1593)

  Источник: [7z.h:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7z.h&lang=ru#line-188) · [LMX adapter: archive.lm2:5723](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-5723) · [7z.h:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7z.h&lang=ru#line-199) · [LMX adapter: archive.lm2:5723](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-5723)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_095cda4e784a1bfd).

  <a id="reading-method-capi_095cda4e784a1bfd"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.mtar_close`](../../docs/core_catalog/bindings/archive.lm2#L8195)

  **Форма вызова [`mtar_close`](../../docs/core_catalog/bindings/archive.lm2#L8195):**

  ```lm2
  archive.microtar\mtar_close(input_tar)
  ```

  **Реализация C:** [microtar.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.c&lang=ru#line-211)

  Источник: [microtar.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.h&lang=ru#line-66) · [LMX adapter: archive.lm2:8190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8190)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_microtar.ru.md#method-capi_cca171f37c2023c0).

  <a id="reading-method-capi_cca171f37c2023c0"></a>

  [По теме: Как archive объединяет файлы и возвращает их при extraction](../read.html?doc=html/reading/archives.ru.md&lang=ru)

- [`archive.mtar_finalize`](../../docs/core_catalog/bindings/archive.lm2#L8200)

  **Форма вызова [`mtar_finalize`](../../docs/core_catalog/bindings/archive.lm2#L8200):**

  ```lm2
  archive.microtar\mtar_finalize(input_tar)
  ```

  **Реализация C:** [microtar.c:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.c&lang=ru#line-373)

  Источник: [microtar.h:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.h&lang=ru#line-79) · [LMX adapter: archive.lm2:8190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8190)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_microtar.ru.md#method-capi_111876a16fbcacac).

  <a id="reading-method-capi_111876a16fbcacac"></a>

  [По теме: Как archive объединяет файлы и возвращает их при extraction](../read.html?doc=html/reading/archives.ru.md&lang=ru)

- [`archive.mtar_open`](../../docs/core_catalog/bindings/archive.lm2#L8093)

  **Форма вызова [`mtar_open`](../../docs/core_catalog/bindings/archive.lm2#L8093):**

  ```lm2
  archive.microtar\mtar_open(input_tar input_filename input_mode)
  ```

  **Реализация C:** [microtar.c:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.c&lang=ru#line-177)

  Источник: [microtar.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.h&lang=ru#line-65) · [LMX adapter: archive.lm2:8085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8085)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_microtar.ru.md#method-capi_0ee291788cf66b28).

  <a id="reading-method-capi_0ee291788cf66b28"></a>

  [По теме: Как archive объединяет файлы и возвращает их при extraction](../read.html?doc=html/reading/archives.ru.md&lang=ru)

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
          tar :archive.microtar\mtar_t
          header :archive.microtar\mtar_header_t
          text :[]char "milk, bread"
          restored :[12]char
          standard.memset(@restored[0] 0 12)
          standard.assert(archive.microtar\mtar_open(@tar "notes.tar" "w") = systems_microtar.MTAR_ESUCCESS())
          standard.assert(archive.microtar\mtar_write_file_header(@tar "notes.txt" 11) = systems_microtar.MTAR_ESUCCESS())
          standard.assert(archive.microtar\mtar_write_data(@tar @text[0] 11) = systems_microtar.MTAR_ESUCCESS())
          standard.assert(archive.microtar\mtar_finalize(@tar) = systems_microtar.MTAR_ESUCCESS())
          standard.assert(archive.microtar\mtar_close(@tar) = systems_microtar.MTAR_ESUCCESS())
          standard.assert(archive.microtar\mtar_open(@tar "notes.tar" "r") = systems_microtar.MTAR_ESUCCESS())
          standard.assert(archive.microtar\mtar_find(@tar "notes.txt" @header) = systems_microtar.MTAR_ESUCCESS())
          standard.assert(header\size = 11)
          standard.assert(archive.microtar\mtar_read_data(@tar @restored[0] 11) = systems_microtar.MTAR_ESUCCESS())
          standard.assert(standard.strcmp(@restored[0] @text[0]) = 0)
          standard.assert(archive.microtar\mtar_close(@tar) = systems_microtar.MTAR_ESUCCESS())
          standard.assert(standard.remove("notes.tar") = 0)
          standard.puts("TAR: notes.txt contains 11 bytes")
          return: 0
  ```

  Поиск по имени возвращает правильную длину; чтение восстанавливает все 11 байтов. Закроем архив и удалим временный файл.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_tar_member.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_tar_member.lm3&lang=ru&ref=main#line-1)

- [`archive.mtar_rewind`](../../docs/core_catalog/bindings/archive.lm2#L8210)

  **Форма вызова [`mtar_rewind`](../../docs/core_catalog/bindings/archive.lm2#L8210):**

  ```lm2
  archive.microtar\mtar_rewind(input_tar)
  ```

  **Реализация C:** [microtar.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.c&lang=ru#line-223)

  Источник: [microtar.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.h&lang=ru#line-69) · [LMX adapter: archive.lm2:8190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8190)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_microtar.ru.md#method-capi_06b4c6c00e0ad7a1).

  <a id="reading-method-capi_06b4c6c00e0ad7a1"></a>

  [По теме: Как archive объединяет файлы и возвращает их при extraction](../read.html?doc=html/reading/archives.ru.md&lang=ru)

- [`archive.mtar_seek`](../../docs/core_catalog/bindings/archive.lm2#L8185)

  **Форма вызова [`mtar_seek`](../../docs/core_catalog/bindings/archive.lm2#L8185):**

  ```lm2
  archive.microtar\mtar_seek(input_tar input_pos)
  ```

  **Реализация C:** [microtar.c:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.c&lang=ru#line-216)

  Источник: [microtar.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.h&lang=ru#line-68) · [LMX adapter: archive.lm2:8178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8178)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_microtar.ru.md#method-capi_a978d58cd6b21922).

  <a id="reading-method-capi_a978d58cd6b21922"></a>

  [По теме: Как archive объединяет файлы и возвращает их при extraction](../read.html?doc=html/reading/archives.ru.md&lang=ru)

- [`archive.mz_zip_end`](../../docs/core_catalog/bindings/archive.lm2#L9985)

  Универсальная завершающая function — вызывает либо mz_zip_reader_end(), либо mz_zip_writer_end().

  **Форма вызова [`mz_zip_end`](../../docs/core_catalog/bindings/archive.lm2#L9985):**

  ```lm2
  archive.miniz\mz_zip_end(input_pZip)
  ```

  **Реализация C:** [miniz_zip.c:4876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-4876)

  Источник: [miniz_zip.h:352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-352) · [LMX adapter: archive.lm2:9979](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9979) · [miniz_zip.h:353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-353) · [LMX adapter: archive.lm2:9979](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9979)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_21edc3a5dfdb25e9).

  <a id="reading-method-capi_21edc3a5dfdb25e9"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.mz_zip_read_archive_data`](../../docs/core_catalog/bindings/archive.lm2#L9349)

  Считывает n byte необработанных архивных данных, начиная со offset файла file_ofs до pBuf.

  **Форма вызова [`mz_zip_read_archive_data`](../../docs/core_catalog/bindings/archive.lm2#L9349):**

  ```lm2
  archive.miniz\mz_zip_read_archive_data(input_pZip input_file_ofs input_pBuf input_n)
  ```

  **Реализация C:** [miniz_zip.c:4842](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-4842)

  Источник: [miniz_zip.h:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-251) · [LMX adapter: archive.lm2:9337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9337) · [miniz_zip.h:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-252) · [LMX adapter: archive.lm2:9337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9337)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_cfe6ba38ba6a2fd1).

  <a id="reading-method-capi_cfe6ba38ba6a2fd1"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.mz_zip_reader_end`](../../docs/core_catalog/bindings/archive.lm2#L9999)

  Завершает чтение архива, освобождает все выделения и закрывает входной файл архива, если использовался mz_zip_reader_init_file().

  **Форма вызова [`mz_zip_reader_end`](../../docs/core_catalog/bindings/archive.lm2#L9999):**

  ```lm2
  archive.miniz\mz_zip_reader_end(input_pZip)
  ```

  **Реализация C:** [miniz_zip.c:1012](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-1012)

  Источник: [miniz_zip.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-232) · [LMX adapter: archive.lm2:9979](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9979) · [miniz_zip.h:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-233) · [LMX adapter: archive.lm2:9979](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9979)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_df964912ef8e0cf4).

  <a id="reading-method-capi_df964912ef8e0cf4"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.mz_zip_reader_init`](../../docs/core_catalog/bindings/archive.lm2#L9332)

  Эти function читают и проверяют центральный каталог архива.

  **Форма вызова [`mz_zip_reader_init`](../../docs/core_catalog/bindings/archive.lm2#L9332):**

  ```lm2
  archive.miniz\mz_zip_reader_init(input_pZip input_size input_flags)
  ```

  **Реализация C:** [miniz_zip.c:1016](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-1016)

  Источник: [miniz_zip.h:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-214) · [LMX adapter: archive.lm2:9321](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9321) · [miniz_zip.h:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-215) · [LMX adapter: archive.lm2:9321](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9321)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_e4c7bf92a2047e04).

  <a id="reading-method-capi_e4c7bf92a2047e04"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.mz_zip_reader_init_cfile`](../../docs/core_catalog/bindings/archive.lm2#L9579)

  FILE не будет закрыт при вызове mz_zip_reader_end().

  **Форма вызова [`mz_zip_reader_init_cfile`](../../docs/core_catalog/bindings/archive.lm2#L9579):**

  ```lm2
  archive.miniz\mz_zip_reader_init_cfile(input_pZip input_pFile input_archive_size input_flags)
  ```

  **Реализация C:** [miniz_zip.c:1151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-1151)

  Источник: [miniz_zip.h:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-228) · [LMX adapter: archive.lm2:9565](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9565) · [miniz_zip.h:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-229) · [LMX adapter: archive.lm2:9565](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9565)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_7636df47a151009c).

  <a id="reading-method-capi_7636df47a151009c"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.mz_zip_reader_init_file`](../../docs/core_catalog/bindings/archive.lm2#L9071)

  actual_archive_size — это истинный общий размер архива, который может быть меньше фактического размера файла на диске. Если ноль, весь файл рассматривается как архив.

  **Форма вызова [`mz_zip_reader_init_file`](../../docs/core_catalog/bindings/archive.lm2#L9071):**

  ```lm2
  archive.miniz\mz_zip_reader_init_file(input_pZip input_pFilename input_flags)
  ```

  **Реализация C:** [miniz_zip.c:1092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-1092)

  Источник: [miniz_zip.h:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-222) · [LMX adapter: archive.lm2:9059](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9059) · [miniz_zip.h:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-223) · [LMX adapter: archive.lm2:9059](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9059)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_3d02419a21deb369).

  <a id="reading-method-capi_3d02419a21deb369"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.mz_zip_reader_init_file_v2`](../../docs/core_catalog/bindings/archive.lm2#L9119)

  **Форма вызова [`mz_zip_reader_init_file_v2`](../../docs/core_catalog/bindings/archive.lm2#L9119):**

  ```lm2
  archive.miniz\mz_zip_reader_init_file_v2(input_pZip input_pFilename input_flags input_file_start_ofs input_archive_size)
  ```

  **Реализация C:** [miniz_zip.c:1097](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-1097)

  Источник: [miniz_zip.h:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-224) · [LMX adapter: archive.lm2:9106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9106)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_0fa82d35d7c05e01).

  <a id="reading-method-capi_0fa82d35d7c05e01"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.mz_zip_reader_init_mem`](../../docs/core_catalog/bindings/archive.lm2#L9249)

  **Форма вызова [`mz_zip_reader_init_mem`](../../docs/core_catalog/bindings/archive.lm2#L9249):**

  ```lm2
  archive.miniz\mz_zip_reader_init_mem(input_pZip input_pMem input_size input_flags)
  ```

  **Реализация C:** [miniz_zip.c:1044](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-1044)

  Источник: [miniz_zip.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-217) · [LMX adapter: archive.lm2:9237](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9237)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_292fc6aa020da570).

  <a id="reading-method-capi_292fc6aa020da570"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.mz_zip_reader_locate_file`](../../docs/core_catalog/bindings/archive.lm2#L8858)

  Возвращает -1, если файл не найден.

  **Форма вызова [`mz_zip_reader_locate_file`](../../docs/core_catalog/bindings/archive.lm2#L8858):**

  ```lm2
  archive.miniz\mz_zip_reader_locate_file(input_pZip input_pName input_pComment input_flags)
  ```

  **Реализация C:** [miniz_zip.c:1470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-1470)

  Источник: [miniz_zip.h:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-277) · [LMX adapter: archive.lm2:8847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8847) · [miniz_zip.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-278) · [LMX adapter: archive.lm2:8847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8847)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_84c7483c28731ef1).

  <a id="reading-method-capi_84c7483c28731ef1"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.mz_zip_reader_locate_file_v2`](../../docs/core_catalog/bindings/archive.lm2#L8875)

  **Форма вызова [`mz_zip_reader_locate_file_v2`](../../docs/core_catalog/bindings/archive.lm2#L8875):**

  ```lm2
  archive.miniz\mz_zip_reader_locate_file_v2(input_pZip input_pName input_pComment input_flags input_file_index)
  ```

  **Реализация C:** [miniz_zip.c:1479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-1479)

  Источник: [miniz_zip.h:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-279) · [LMX adapter: archive.lm2:8863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8863)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_f4f78a04726e62a3).

  <a id="reading-method-capi_f4f78a04726e62a3"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.mz_zip_writer_end`](../../docs/core_catalog/bindings/archive.lm2#L10006)

  Обратите внимание, что для того, чтобы архив был действительным, он *должен* быть финализирован перед завершением (эта function не сделает это за вас).

  **Форма вызова [`mz_zip_writer_end`](../../docs/core_catalog/bindings/archive.lm2#L10006):**

  ```lm2
  archive.miniz\mz_zip_writer_end(input_pZip)
  ```

  **Реализация C:** [miniz_zip.c:4519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-4519)

  Источник: [miniz_zip.h:428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-428) · [LMX adapter: archive.lm2:9979](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9979) · [miniz_zip.h:429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-429) · [LMX adapter: archive.lm2:9979](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9979)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_20b479f72a9b9e72).

  <a id="reading-method-capi_20b479f72a9b9e72"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.mz_zip_writer_finalize_archive`](../../docs/core_catalog/bindings/archive.lm2#L10012)

  Архив должен быть финализирован вручную путем вызова этой function, чтобы он был действительным.

  **Форма вызова [`mz_zip_writer_finalize_archive`](../../docs/core_catalog/bindings/archive.lm2#L10012):**

  ```lm2
  archive.miniz\mz_zip_writer_finalize_archive(input_pZip)
  ```

  **Реализация C:** [miniz_zip.c:4406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-4406)

  Источник: [miniz_zip.h:420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-420) · [LMX adapter: archive.lm2:9979](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9979) · [miniz_zip.h:421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-421) · [LMX adapter: archive.lm2:9979](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9979)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_70e24b1555acbb44).

  <a id="reading-method-capi_70e24b1555acbb44"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.mz_zip_writer_finalize_heap_archive`](../../docs/core_catalog/bindings/archive.lm2#L9610)

  Блок heap будет выделен с использованием callback alloc/realloc mz_zip_archive.

  **Форма вызова [`mz_zip_writer_finalize_heap_archive`](../../docs/core_catalog/bindings/archive.lm2#L9610):**

  ```lm2
  archive.miniz\mz_zip_writer_finalize_heap_archive(input_pZip input_ppBuf input_pSize)
  ```

  **Реализация C:** [miniz_zip.c:4494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-4494)

  Источник: [miniz_zip.h:424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-424) · [LMX adapter: archive.lm2:9600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9600) · [miniz_zip.h:425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-425) · [LMX adapter: archive.lm2:9600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9600)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_9aa063607a9573ca).

  <a id="reading-method-capi_9aa063607a9573ca"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.mz_zip_writer_init`](../../docs/core_catalog/bindings/archive.lm2#L9303)

  Вывод является потоковым, т. е. file_ofs в mz_file_write_func всегда увеличивается только на n.

  **Форма вызова [`mz_zip_writer_init`](../../docs/core_catalog/bindings/archive.lm2#L9303):**

  ```lm2
  archive.miniz\mz_zip_writer_init(input_pZip input_existing_size)
  ```

  **Реализация C:** [miniz_zip.c:2859](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-2859)

  Источник: [miniz_zip.h:361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-361) · [LMX adapter: archive.lm2:9295](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9295) · [miniz_zip.h:362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-362) · [LMX adapter: archive.lm2:9295](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9295)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_5d3c30f1d34ec896).

  <a id="reading-method-capi_5d3c30f1d34ec896"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.mz_zip_writer_init_cfile`](../../docs/core_catalog/bindings/archive.lm2#L9560)

  **Форма вызова [`mz_zip_writer_init_cfile`](../../docs/core_catalog/bindings/archive.lm2#L9560):**

  ```lm2
  archive.miniz\mz_zip_writer_init_cfile(input_pZip input_pFile input_flags)
  ```

  **Реализация C:** [miniz_zip.c:2966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-2966)

  Источник: [miniz_zip.h:371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-371) · [LMX adapter: archive.lm2:9551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9551)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_d3f3879afaa98d9e).

  <a id="reading-method-capi_d3f3879afaa98d9e"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.mz_zip_writer_init_file`](../../docs/core_catalog/bindings/archive.lm2#L9085)

  **Форма вызова [`mz_zip_writer_init_file`](../../docs/core_catalog/bindings/archive.lm2#L9085):**

  ```lm2
  archive.miniz\mz_zip_writer_init_file(input_pZip input_pFilename input_size_to_reserve_at_beginning)
  ```

  **Реализация C:** [miniz_zip.c:2914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-2914)

  Источник: [miniz_zip.h:369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-369) · [LMX adapter: archive.lm2:9076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9076)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_67c431d4531c4df0).

  <a id="reading-method-capi_67c431d4531c4df0"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.mz_zip_writer_init_file_v2`](../../docs/core_catalog/bindings/archive.lm2#L9101)

  **Форма вызова [`mz_zip_writer_init_file_v2`](../../docs/core_catalog/bindings/archive.lm2#L9101):**

  ```lm2
  archive.miniz\mz_zip_writer_init_file_v2(input_pZip input_pFilename input_size_to_reserve_at_beginning input_flags)
  ```

  **Реализация C:** [miniz_zip.c:2919](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-2919)

  Источник: [miniz_zip.h:370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-370) · [LMX adapter: archive.lm2:9090](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9090)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_99d878f08204a54f).

  <a id="reading-method-capi_99d878f08204a54f"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.mz_zip_writer_init_from_reader`](../../docs/core_catalog/bindings/archive.lm2#L8803)

  архив завершен, центральный каталог файла будет удален.

  **Форма вызова [`mz_zip_writer_init_from_reader`](../../docs/core_catalog/bindings/archive.lm2#L8803):**

  ```lm2
  archive.miniz\mz_zip_writer_init_from_reader(input_pZip input_pFilename)
  ```

  **Реализация C:** [miniz_zip.c:3075](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-3075)

  Источник: [miniz_zip.h:379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-379) · [LMX adapter: archive.lm2:8795](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8795) · [miniz_zip.h:380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-380) · [LMX adapter: archive.lm2:8795](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8795)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_d5809562365996a8).

  <a id="reading-method-capi_d5809562365996a8"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.mz_zip_writer_init_from_reader_v2`](../../docs/core_catalog/bindings/archive.lm2#L9040)

  **Форма вызова [`mz_zip_writer_init_from_reader_v2`](../../docs/core_catalog/bindings/archive.lm2#L9040):**

  ```lm2
  archive.miniz\mz_zip_writer_init_from_reader_v2(input_pZip input_pFilename input_flags)
  ```

  **Реализация C:** [miniz_zip.c:2987](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-2987)

  Источник: [miniz_zip.h:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-381) · [LMX adapter: archive.lm2:9031](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9031)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_f3820213b9243617).

  <a id="reading-method-capi_f3820213b9243617"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.mz_zip_writer_init_heap`](../../docs/core_catalog/bindings/archive.lm2#L9623)

  **Форма вызова [`mz_zip_writer_init_heap`](../../docs/core_catalog/bindings/archive.lm2#L9623):**

  ```lm2
  archive.miniz\mz_zip_writer_init_heap(input_pZip input_size_to_reserve_at_beginning input_initial_allocation_size)
  ```

  **Реализация C:** [miniz_zip.c:2892](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-2892)

  Источник: [miniz_zip.h:365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-365) · [LMX adapter: archive.lm2:9615](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9615)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_ea7a21b05a1a8db5).

  <a id="reading-method-capi_ea7a21b05a1a8db5"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.mz_zip_writer_init_heap_v2`](../../docs/core_catalog/bindings/archive.lm2#L9638)

  **Форма вызова [`mz_zip_writer_init_heap_v2`](../../docs/core_catalog/bindings/archive.lm2#L9638):**

  ```lm2
  archive.miniz\mz_zip_writer_init_heap_v2(input_pZip input_size_to_reserve_at_beginning input_initial_allocation_size input_flags)
  ```

  **Реализация C:** [miniz_zip.c:2864](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-2864)

  Источник: [miniz_zip.h:366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-366) · [LMX adapter: archive.lm2:9628](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9628)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_d44c78959e5cd605).

  <a id="reading-method-capi_d44c78959e5cd605"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.mz_zip_writer_init_v2`](../../docs/core_catalog/bindings/archive.lm2#L9317)

  **Форма вызова [`mz_zip_writer_init_v2`](../../docs/core_catalog/bindings/archive.lm2#L9317):**

  ```lm2
  archive.miniz\mz_zip_writer_init_v2(input_pZip input_existing_size input_flags)
  ```

  **Реализация C:** [miniz_zip.c:2810](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-2810)

  Источник: [miniz_zip.h:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-363) · [LMX adapter: archive.lm2:9308](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9308)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_db91236935cc660b).

  <a id="reading-method-capi_db91236935cc660b"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.mz_zip_zero_struct`](../../docs/core_catalog/bindings/archive.lm2#L10102)

  Важно: это необходимо сделать перед передачей структуры в любую function mz_zip.

  **Форма вызова [`mz_zip_zero_struct`](../../docs/core_catalog/bindings/archive.lm2#L10102):**

  ```lm2
  archive.miniz\mz_zip_zero_struct(input_pZip)
  ```

  **Реализация C:** [miniz_zip.c:959](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-959)

  Источник: [miniz_zip.h:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-238) · [LMX adapter: archive.lm2:10097](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10097) · [miniz_zip.h:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-239) · [LMX adapter: archive.lm2:10097](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10097)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_0719b95f14a76238).

  <a id="reading-method-capi_0719b95f14a76238"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.unzClose`](../../docs/core_catalog/bindings/archive.lm2#L11541)

  Откройте Zip-файл, например unz64Open, но предоставьте набор файлов низкого уровня API для чтения/записи zip-файла (см. ioapi.h).

  **Форма вызова [`unzClose`](../../docs/core_catalog/bindings/archive.lm2#L11541):**

  ```lm2
  archive.minizip\unzClose(input_file)
  ```

  <a id="worked-capi_e62997b436c6391e"></a>
  **Пример на LMX · `unzClose`**

  Сверим ответ `unzClose` с контрольным значением `expected` того же типа.

  ```lm2
  int:
      observed := archive.minizip\unzClose(file), matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Закройте ZipFile, открытый с помощью unzOpen.
  Если внутри .Zip есть файлы, открытые с помощью unzOpenCurrentFile (см. ниже), эти файлы необходимо закрыть с помощью unzCloseCurrentFile перед вызовом unzClose.
  верните UNZ_OK, если проблем нет.

  </details>

  **Реализация C:** [unzip.c:668](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-668)

  Источник: [unzip.c:663](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-663) · [unzip.h:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=ru#line-194) · [LMX adapter: archive.lm2:11534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11534)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_e62997b436c6391e).

  <a id="reading-method-capi_e62997b436c6391e"></a>

  [По теме: Как archive объединяет файлы и возвращает их при extraction](../read.html?doc=html/reading/archives.ru.md&lang=ru)

- [`archive.unzOpen`](../../docs/core_catalog/bindings/archive.lm2#L10640)

  Сравните два имени файла (fileName1,fileName2). Если iCaseSensitivity = 1, comparison чувствителен к регистру (например, strcmp) Если iCaseSensitivity = 2, comparison не чувствителен к регистру (например, strcmpi или strcasecmp) Если iCaseSensitivity = 0, чувствительность к регистру используется по умолчанию в вашей операционной системе (например, 1 в Unix, 2 в Windows)

  **Форма вызова [`unzOpen`](../../docs/core_catalog/bindings/archive.lm2#L10640):**

  ```lm2
  archive.minizip\unzOpen(input_path)
  ```

  **Реализация C:** [unzip.c:655](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-655)

  Источник: [unzip.h:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=ru#line-157) · [LMX adapter: archive.lm2:10632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10632) · [unzip.h:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=ru#line-167) · [LMX adapter: archive.lm2:10632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10632)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_7ffb05db4a74ddd6).

  <a id="reading-method-capi_7ffb05db4a74ddd6"></a>

  [По теме: Как archive объединяет файлы и возвращает их при extraction](../read.html?doc=html/reading/archives.ru.md&lang=ru)

- [`archive.unzOpen2`](../../docs/core_catalog/bindings/archive.lm2#L10733)

  Откройте ZIP-файл. путь содержит полное имя пути (например, на компьютере Windows XP "c:\\zlib\\zlib113.zip" или на компьютере Unix "zlib/zlib113.zip".

  **Форма вызова [`unzOpen2`](../../docs/core_catalog/bindings/archive.lm2#L10733):**

  ```lm2
  archive.minizip\unzOpen2(input_path input_pzlib_filefunc_def)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Откройте ZIP-файл. путь содержит полное имя пути (например, на компьютере Windows XP "c:\\zlib\\zlib113.zip" или на компьютере Unix "zlib/zlib113.zip". Если zip-файл не может быть открыт (файл не существует или недействителен), return value является NULL. В противном случае return value является handle unzFile, который можно использовать с другой function этот пакет распаковки "64" принимает константный pointer void*, поскольку путь — это просто значение, передаваемое callback open64_file_func. В Windows, если UNICODE определен с использованием fill_fopen64_filefunc, путь представляет собой pointer на широкую string в Юникоде (LPCTSTR). LPCWSTR), поэтому const char* не описывает реальность

  </details>

  **Реализация C:** [unzip.c:628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-628)

  Источник: [unzip.h:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=ru#line-169) · [LMX adapter: archive.lm2:10723](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10723) · [unzip.h:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=ru#line-185) · [LMX adapter: archive.lm2:10723](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10723)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_26f05af6945b412b).

  <a id="reading-method-capi_26f05af6945b412b"></a>

  [По теме: Как archive объединяет файлы и возвращает их при extraction](../read.html?doc=html/reading/archives.ru.md&lang=ru)

- [`archive.unzOpen2_64`](../../docs/core_catalog/bindings/archive.lm2#L10802)

  Откройте zip-файл, например unzOpen, но предоставьте набор файлов низкого уровня API для чтения/записи zip-файла (см. ioapi.h).

  **Форма вызова [`unzOpen2_64`](../../docs/core_catalog/bindings/archive.lm2#L10802):**

  ```lm2
  archive.minizip\unzOpen2_64(input_path input_pzlib_filefunc_def)
  ```

  **Реализация C:** [unzip.c:640](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-640)

  Источник: [unzip.h:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=ru#line-187) · [LMX adapter: archive.lm2:10792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10792) · [unzip.h:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=ru#line-192) · [LMX adapter: archive.lm2:10792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10792)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_0cef6383b6d85974).

  <a id="reading-method-capi_0cef6383b6d85974"></a>

  [По теме: Как archive объединяет файлы и возвращает их при extraction](../read.html?doc=html/reading/archives.ru.md&lang=ru)

- [`archive.unzOpen64`](../../docs/core_catalog/bindings/archive.lm2#L10651)

  **Форма вызова [`unzOpen64`](../../docs/core_catalog/bindings/archive.lm2#L10651):**

  ```lm2
  archive.minizip\unzOpen64(input_path)
  ```

  **Реализация C:** [unzip.c:659](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-659)

  Источник: [unzip.h:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=ru#line-168) · [LMX adapter: archive.lm2:10645](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10645)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_df6cfdd7f86c6f30).

  <a id="reading-method-capi_df6cfdd7f86c6f30"></a>

  [По теме: Как archive объединяет файлы и возвращает их при extraction](../read.html?doc=html/reading/archives.ru.md&lang=ru)

- [`archive.unzRepair`](../../docs/core_catalog/bindings/archive.lm2#L10667)

  Восстановить файл ZIP (отсутствует центральный каталог)

  **Форма вызова [`unzRepair`](../../docs/core_catalog/bindings/archive.lm2#L10667):**

  ```lm2
  archive.minizip\unzRepair(input_file input_fileOut input_fileOutTmp input_nRecovered input_bytesRecovered)
  ```

  **Реализация C:** [mztools.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fmztools.c&lang=ru#line-33)

  Источник: [mztools.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fmztools.h&lang=ru#line-20) · [LMX adapter: archive.lm2:10656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10656) · [mztools.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fmztools.h&lang=ru#line-25) · [LMX adapter: archive.lm2:10656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10656)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_8eee807b56a7a573).

  <a id="reading-method-capi_8eee807b56a7a573"></a>

  [По теме: Как archive объединяет файлы и возвращает их при extraction](../read.html?doc=html/reading/archives.ru.md&lang=ru)

- [`archive.zip_close`](../../docs/core_catalog/bindings/archive.lm2#L837)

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

  **Форма вызова [`zip_close`](../../docs/core_catalog/bindings/archive.lm2#L837):**

  ```lm2
  archive.kuba_zip\zip_close(input_zip)
  ```

  **Реализация C:** [zip.c:1685](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-1685)

  Источник: [zip.h:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-211) · [LMX adapter: archive.lm2:832](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-832) · [zip.h:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-216) · [LMX adapter: archive.lm2:832](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-832)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_kuba_zip.ru.md#method-capi_8ac385023df4bdf0).

  <a id="reading-method-capi_8ac385023df4bdf0"></a>

  [По теме: Как archive объединяет файлы и возвращает их при extraction](../read.html?doc=html/reading/archives.ru.md&lang=ru)

- [`archive.zip_create`](../../docs/core_catalog/bindings/archive.lm2#L304)

  Создает новый архив и помещает файлы в один zip-архив.

  **Результат:** код возврата — 0 в случае успеха, отрицательное число (< 0) в случае ошибки.

  **Форма вызова [`zip_create`](../../docs/core_catalog/bindings/archive.lm2#L304):**

  ```lm2
  archive.kuba_zip\zip_create(input_zipname input_filenames input_len)
  ```

  **Реализация C:** [zip.c:3333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-3333)

  Источник: [zip.h:690](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-690) · [LMX adapter: archive.lm2:293](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-293) · [zip.h:699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-699) · [LMX adapter: archive.lm2:293](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-293)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_kuba_zip.ru.md#method-capi_cd79a07b71af3108).

  <a id="reading-method-capi_cd79a07b71af3108"></a>

  [По теме: Как archive объединяет файлы и возвращает их при extraction](../read.html?doc=html/reading/archives.ru.md&lang=ru)

- [`archive.zip_cstream_close`](../../docs/core_catalog/bindings/archive.lm2#L843)

  Закрывает zip-архив, освобождает ресурсы — всегда финализируйте. Эта function является псевдонимом function zip_close.

  **Форма вызова [`zip_cstream_close`](../../docs/core_catalog/bindings/archive.lm2#L843):**

  ```lm2
  archive.kuba_zip\zip_cstream_close(input_zip)
  ```

  **Реализация C:** [zip.c:3327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-3327)

  Источник: [zip.h:680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-680) · [LMX adapter: archive.lm2:832](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-832) · [zip.h:686](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-686) · [LMX adapter: archive.lm2:832](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-832)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_kuba_zip.ru.md#method-capi_51d14c89a1023d41).

  <a id="reading-method-capi_51d14c89a1023d41"></a>

  [По теме: Как archive объединяет файлы и возвращает их при extraction](../read.html?doc=html/reading/archives.ru.md&lang=ru)

- [`archive.zip_cstream_open`](../../docs/core_catalog/bindings/archive.lm2#L498)

  Открывает zip-архив из существующего stream FILE с уровнем сжатия, используя заданный режим. stream не закроется при вызове zip_close.

  **Результат:** обработчик zip-архива или NULL при ошибке

  **Форма вызова [`zip_cstream_open`](../../docs/core_catalog/bindings/archive.lm2#L498):**

  ```lm2
  archive.kuba_zip\zip_cstream_open(input_stream input_level input_mode)
  ```

  **Реализация C:** [zip.c:3232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-3232)

  Источник: [zip.h:645](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-645) · [LMX adapter: archive.lm2:484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-484) · [zip.h:659](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-659) · [LMX adapter: archive.lm2:484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-484)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_kuba_zip.ru.md#method-capi_605708a1f79615e9).

  <a id="reading-method-capi_605708a1f79615e9"></a>

  [По теме: Как archive объединяет файлы и возвращает их при extraction](../read.html?doc=html/reading/archives.ru.md&lang=ru)

- [`archive.zip_open`](../../docs/core_catalog/bindings/archive.lm2#L338)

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

  **Форма вызова [`zip_open`](../../docs/core_catalog/bindings/archive.lm2#L338):**

  ```lm2
  archive.kuba_zip\zip_open(input_zipname input_level input_mode)
  ```

  **Реализация C:** [zip.c:1482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-1482)

  Источник: [zip.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-147) · [LMX adapter: archive.lm2:326](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-326) · [zip.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-159) · [LMX adapter: archive.lm2:326](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-326)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_kuba_zip.ru.md#method-capi_04eb4cc70b84b6f0).

  <a id="reading-method-capi_04eb4cc70b84b6f0"></a>

  [По теме: Как archive объединяет файлы и возвращает их при extraction](../read.html?doc=html/reading/archives.ru.md&lang=ru)

- [`archive.zip_open_with_password`](../../docs/core_catalog/bindings/archive.lm2#L357)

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

  **Форма вызова [`zip_open_with_password`](../../docs/core_catalog/bindings/archive.lm2#L357):**

  ```lm2
  archive.kuba_zip\zip_open_with_password(input_zipname input_level input_mode input_password)
  ```

  **Реализация C:** [zip.c:1587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-1587)

  Источник: [zip.h:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-179) · [LMX adapter: archive.lm2:343](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-343) · [zip.h:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-191) · [LMX adapter: archive.lm2:343](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-343)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_kuba_zip.ru.md#method-capi_91cecfc8b91873e3).

  <a id="reading-method-capi_91cecfc8b91873e3"></a>

  [По теме: Как archive объединяет файлы и возвращает их при extraction](../read.html?doc=html/reading/archives.ru.md&lang=ru)

- [`archive.zip_stream_close`](../../docs/core_catalog/bindings/archive.lm2#L849)

  Закрытие zip-архива освобождает ресурсы.

  **Форма вызова [`zip_stream_close`](../../docs/core_catalog/bindings/archive.lm2#L849):**

  ```lm2
  archive.kuba_zip\zip_stream_close(input_zip)
  ```

  **Реализация C:** [zip.c:3207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-3207)

  Источник: [zip.h:636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-636) · [LMX adapter: archive.lm2:832](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-832) · [zip.h:643](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-643) · [LMX adapter: archive.lm2:832](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-832)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_kuba_zip.ru.md#method-capi_852d4628b1e51572).

  <a id="reading-method-capi_852d4628b1e51572"></a>

  [По теме: Как archive объединяет файлы и возвращает их при extraction](../read.html?doc=html/reading/archives.ru.md&lang=ru)

- [`archive.zip_stream_copy`](../../docs/core_catalog/bindings/archive.lm2#L636)

  Скопируйте output buffer stream zip-архива.

  **Результат:** размер копии

  **Форма вызова [`zip_stream_copy`](../../docs/core_catalog/bindings/archive.lm2#L636):**

  ```lm2
  archive.kuba_zip\zip_stream_copy(input_zip input_buf input_bufsize)
  ```

  **Реализация C:** [zip.c:3176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-3176)

  Источник: [zip.h:624](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-624) · [LMX adapter: archive.lm2:615](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-615) · [zip.h:633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-633) · [LMX adapter: archive.lm2:615](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-615)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_kuba_zip.ru.md#method-capi_3e8e7542a5e49038).

  <a id="reading-method-capi_3e8e7542a5e49038"></a>

  [По теме: Как archive объединяет файлы и возвращает их при extraction](../read.html?doc=html/reading/archives.ru.md&lang=ru)

- [`archive.zip_stream_open`](../../docs/core_catalog/bindings/archive.lm2#L437)

  Открывает stream zip-архива в memory.

  **Результат:** обработчик zip-архива или NULL при ошибке

  **Форма вызова [`zip_stream_open`](../../docs/core_catalog/bindings/archive.lm2#L437):**

  ```lm2
  archive.kuba_zip\zip_stream_open(input_stream input_size input_level input_mode)
  ```

  **Реализация C:** [zip.c:3059](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-3059)

  Источник: [zip.h:569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-569) · [LMX adapter: archive.lm2:422](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-422) · [zip.h:584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-584) · [LMX adapter: archive.lm2:422](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-422)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_kuba_zip.ru.md#method-capi_6cf5f7a2e65c7a2d).

  <a id="reading-method-capi_6cf5f7a2e65c7a2d"></a>

  [По теме: Как archive объединяет файлы и возвращает их при extraction](../read.html?doc=html/reading/archives.ru.md&lang=ru)

- [`archive.zip_stream_open_with_password`](../../docs/core_catalog/bindings/archive.lm2#L457)

  Открывает stream zip-архива в memory с паролем.

  **Результат:** обработчик zip-архива или NULL при ошибке

  **Форма вызова [`zip_stream_open_with_password`](../../docs/core_catalog/bindings/archive.lm2#L457):**

  ```lm2
  archive.kuba_zip\zip_stream_open_with_password(input_stream input_size input_level input_mode input_password)
  ```

  **Реализация C:** [zip.c:3065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-3065)

  Источник: [zip.h:587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-587) · [LMX adapter: archive.lm2:442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-442) · [zip.h:599](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-599) · [LMX adapter: archive.lm2:442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-442)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_kuba_zip.ru.md#method-capi_f55c5dab39ed07d4).

  <a id="reading-method-capi_f55c5dab39ed07d4"></a>

  [По теме: Как archive объединяет файлы и возвращает их при extraction](../read.html?doc=html/reading/archives.ru.md&lang=ru)

### Файлы и потоки байтов

| Аргументы | Назначение и использование |
| --- | --- |
| `file` | Открытый архив, его поток или путь к файлу. Операции над текущей записью используют тот же архив, в котором она была открыта. |
| `buf`, `size`, `len`, `data` | Буфер содержимого и его размер в байтах. Для read предоставляют место для данных, для write — записываемые данные. |
| `file`, `p`, `stream` | Состояние файла, потока или поиска совпадений. Передают объект, подготовленный соответствующим open/init, и сохраняют его между последовательными операциями. |
| `name`, `path`, `mode`, `pos`, `origin`, `offset`, `processedSize`, `flush` | Имя и режим открытия выбирают файл; позиция вместе с origin задаёт перемещение. processedSize сообщает число переданных байтов, flush управляет завершением буферизованной записи. |

- [`archive.FileInStream_CreateVTable`](../../docs/core_catalog/bindings/archive.lm2#L6865)

  **Форма вызова [`FileInStream_CreateVTable`](../../docs/core_catalog/bindings/archive.lm2#L6865):**

  ```lm2
  archive.lzma_sdk\FileInStream_CreateVTable(input_p)
  ```

  **Реализация C:** [7zFile.c:423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.c&lang=ru#line-423)

  Источник: [7zFile.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.h&lang=ru#line-77) · [LMX adapter: archive.lm2:6860](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-6860) · [7zFile.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.h&lang=ru#line-75) · [LMX adapter: archive.lm2:6860](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-6860)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_1ae921a255d716a5).

  <a id="reading-method-capi_1ae921a255d716a5"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.FileOutStream_CreateVTable`](../../docs/core_catalog/bindings/archive.lm2#L6875)

  **Форма вызова [`FileOutStream_CreateVTable`](../../docs/core_catalog/bindings/archive.lm2#L6875):**

  ```lm2
  archive.lzma_sdk\FileOutStream_CreateVTable(input_p)
  ```

  **Реализация C:** [7zFile.c:440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.c&lang=ru#line-440)

  Источник: [7zFile.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.h&lang=ru#line-87) · [LMX adapter: archive.lm2:6870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-6870) · [7zFile.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.h&lang=ru#line-85) · [LMX adapter: archive.lm2:6870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-6870)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_e5c38d8c75813511).

  <a id="reading-method-capi_e5c38d8c75813511"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.FileSeqInStream_CreateVTable`](../../docs/core_catalog/bindings/archive.lm2#L6885)

  **Форма вызова [`FileSeqInStream_CreateVTable`](../../docs/core_catalog/bindings/archive.lm2#L6885):**

  ```lm2
  archive.lzma_sdk\FileSeqInStream_CreateVTable(input_p)
  ```

  **Реализация C:** [7zFile.c:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.c&lang=ru#line-399)

  Источник: [7zFile.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.h&lang=ru#line-67) · [LMX adapter: archive.lm2:6880](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-6880) · [7zFile.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.h&lang=ru#line-65) · [LMX adapter: archive.lm2:6880](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-6880)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_ba03e4c3ec966d20).

  <a id="reading-method-capi_ba03e4c3ec966d20"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.File_Close`](../../docs/core_catalog/bindings/archive.lm2#L7271)

  **Форма вызова [`File_Close`](../../docs/core_catalog/bindings/archive.lm2#L7271):**

  ```lm2
  archive.lzma_sdk\File_Close(input_p)
  ```

  **Реализация C:** [7zFile.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.c&lang=ru#line-115)

  Источник: [7zFile.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.h&lang=ru#line-46) · [LMX adapter: archive.lm2:7266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-7266)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_bfcf00c1bb1e0d60).

  <a id="reading-method-capi_bfcf00c1bb1e0d60"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.File_Construct`](../../docs/core_catalog/bindings/archive.lm2#L7283)

  function ReadFile и WriteFile в Windows имеют BUG: если вы читаете или записываете 64 МБ или более (вероятно, min_failure_size = 64 МБ - 32 КБ + 1) из/в сетевой файл, он возвращает ERROR_NO_SYSTEM_RESOURCES (недостаточно системных ресурсов для завершения запрошенной службы). Вероятно в какой-то версии Windows проблемы с другими размерами: для 32 MB (, возможно, и для 16 MB). , а сообщение может быть "Network connection was lost".

  **Форма вызова [`File_Construct`](../../docs/core_catalog/bindings/archive.lm2#L7283):**

  ```lm2
  archive.lzma_sdk\File_Construct(input_p)
  ```

  **Реализация C:** [7zFile.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.c&lang=ru#line-40)

  Источник: [7zFile.c:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.c&lang=ru#line-26) · [7zFile.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.h&lang=ru#line-37) · [LMX adapter: archive.lm2:7275](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-7275)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_cef4c69fcb86a3ed).

  <a id="reading-method-capi_cef4c69fcb86a3ed"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.File_GetLength`](../../docs/core_catalog/bindings/archive.lm2#L5805)

  **Форма вызова [`File_GetLength`](../../docs/core_catalog/bindings/archive.lm2#L5805):**

  ```lm2
  archive.lzma_sdk\File_GetLength(input_p input_length)
  ```

  <a id="worked-capi_1c281f14de85fefe"></a>
  **Пример на LMX · `File_GetLength`**

  Соберём входные данные для `File_GetLength` в одном описании метода.

  ```lm2
  ReadFileGetLength:
      p :@archive.lzma_sdk\CSzFile
      length :@archive.lzma_sdk\UInt64
      return: archive.lzma_sdk\WRes
      run:
          return: archive.lzma_sdk\File_GetLength(p length)
  ```

  При вызове `run` получим значение типа `WRes`. Его можно передать следующему методу с таким же типом входа.

  **Реализация C:** [7zFile.c:344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.c&lang=ru#line-344)

  Источник: [7zFile.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.h&lang=ru#line-55) · [LMX adapter: archive.lm2:5798](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-5798)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_1c281f14de85fefe).

  <a id="reading-method-capi_1c281f14de85fefe"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.File_Read`](../../docs/core_catalog/bindings/archive.lm2#L5820)

  читает max(*size, оставшийся размер файла) byte

  **Форма вызова [`File_Read`](../../docs/core_catalog/bindings/archive.lm2#L5820):**

  ```lm2
  archive.lzma_sdk\File_Read(input_p input_data input_size)
  ```

  **Реализация C:** [7zFile.c:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.c&lang=ru#line-155)

  Источник: [7zFile.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.h&lang=ru#line-48) · [LMX adapter: archive.lm2:5810](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-5810) · [7zFile.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.h&lang=ru#line-49) · [LMX adapter: archive.lm2:5810](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-5810)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_88b7ec68c55a7bc7).

  <a id="reading-method-capi_88b7ec68c55a7bc7"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.File_Seek`](../../docs/core_catalog/bindings/archive.lm2#L5793)

  **Форма вызова [`File_Seek`](../../docs/core_catalog/bindings/archive.lm2#L5793):**

  ```lm2
  archive.lzma_sdk\File_Seek(input_p input_pos input_origin)
  ```

  **Реализация C:** [7zFile.c:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.c&lang=ru#line-283)

  Источник: [7zFile.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.h&lang=ru#line-54) · [LMX adapter: archive.lm2:5784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-5784)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_8adcec46ac4d9fed).

  <a id="reading-method-capi_8adcec46ac4d9fed"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.File_Write`](../../docs/core_catalog/bindings/archive.lm2#L5779)

  записывает *размер в byte

  **Форма вызова [`File_Write`](../../docs/core_catalog/bindings/archive.lm2#L5779):**

  ```lm2
  archive.lzma_sdk\File_Write(input_p input_data input_size)
  ```

  **Реализация C:** [7zFile.c:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.c&lang=ru#line-221)

  Источник: [7zFile.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.h&lang=ru#line-51) · [LMX adapter: archive.lm2:5769](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-5769) · [7zFile.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.h&lang=ru#line-52) · [LMX adapter: archive.lm2:5769](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-5769)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_2ac31661116890ca).

  <a id="reading-method-capi_2ac31661116890ca"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.InFile_Open`](../../docs/core_catalog/bindings/archive.lm2#L5758)

  **Форма вызова [`InFile_Open`](../../docs/core_catalog/bindings/archive.lm2#L5758):**

  ```lm2
  archive.lzma_sdk\InFile_Open(input_p input_name)
  ```

  **Реализация C:** [7zFile.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.c&lang=ru#line-86)

  Источник: [7zFile.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.h&lang=ru#line-39) · [LMX adapter: archive.lm2:5751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-5751)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_9230b9fb3288f6ac).

  <a id="reading-method-capi_9230b9fb3288f6ac"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.InFile_OpenW`](../../docs/core_catalog/bindings/archive.lm2#L5832)

  **Форма вызова [`InFile_OpenW`](../../docs/core_catalog/bindings/archive.lm2#L5832):**

  ```lm2
  archive.lzma_sdk\InFile_OpenW(input_p input_name)
  ```

  **Реализация C:** [7zFile.c:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.c&lang=ru#line-111)

  Источник: [7zFile.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.h&lang=ru#line-43) · [LMX adapter: archive.lm2:5825](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-5825)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_b9e19c1fd3036a0a).

  <a id="reading-method-capi_b9e19c1fd3036a0a"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.LookInStream_LookRead`](../../docs/core_catalog/bindings/archive.lm2#L4557)

  **Форма вызова [`LookInStream_LookRead`](../../docs/core_catalog/bindings/archive.lm2#L4557):**

  ```lm2
  archive.lzma_sdk\LookInStream_LookRead(input_stream input_buf input_size)
  ```

  **Реализация C:** [7zStream.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zStream.c&lang=ru#line-67)

  Источник: [7zTypes.h:402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zTypes.h&lang=ru#line-402) · [LMX adapter: archive.lm2:4547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-4547)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_601d0a1570807f6a).

  <a id="reading-method-capi_601d0a1570807f6a"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.LookInStream_Read`](../../docs/core_catalog/bindings/archive.lm2#L4571)

  **Форма вызова [`LookInStream_Read`](../../docs/core_catalog/bindings/archive.lm2#L4571):**

  ```lm2
  archive.lzma_sdk\LookInStream_Read(input_stream input_buf input_size)
  ```

  **Реализация C:** [7zStream.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zStream.c&lang=ru#line-91)

  Источник: [7zTypes.h:407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zTypes.h&lang=ru#line-407) · [LMX adapter: archive.lm2:4562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-4562)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_5d8f69b62c82dc20).

  <a id="reading-method-capi_5d8f69b62c82dc20"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.LookInStream_Read2`](../../docs/core_catalog/bindings/archive.lm2#L4588)

  читает через ILookInStream::Read

  **Форма вызова [`LookInStream_Read2`](../../docs/core_catalog/bindings/archive.lm2#L4588):**

  ```lm2
  archive.lzma_sdk\LookInStream_Read2(input_stream input_buf input_size input_errorType)
  ```

  **Реализация C:** [7zStream.c:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zStream.c&lang=ru#line-77)

  Источник: [7zTypes.h:405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zTypes.h&lang=ru#line-405) · [LMX adapter: archive.lm2:4576](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-4576) · [7zTypes.h:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zTypes.h&lang=ru#line-406) · [LMX adapter: archive.lm2:4576](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-4576)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_56f634c61f74c9bb).

  <a id="reading-method-capi_56f634c61f74c9bb"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.LookInStream_SeekTo`](../../docs/core_catalog/bindings/archive.lm2#L4542)

  **Форма вызова [`LookInStream_SeekTo`](../../docs/core_catalog/bindings/archive.lm2#L4542):**

  ```lm2
  archive.lzma_sdk\LookInStream_SeekTo(input_stream input_offset)
  ```

  **Реализация C:** [7zStream.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zStream.c&lang=ru#line-61)

  Источник: [7zTypes.h:403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zTypes.h&lang=ru#line-403) · [LMX adapter: archive.lm2:4535](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-4535)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_abcac241f253cb48).

  <a id="reading-method-capi_abcac241f253cb48"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.OutFile_Open`](../../docs/core_catalog/bindings/archive.lm2#L5764)

  **Форма вызова [`OutFile_Open`](../../docs/core_catalog/bindings/archive.lm2#L5764):**

  ```lm2
  archive.lzma_sdk\OutFile_Open(input_p input_name)
  ```

  **Реализация C:** [7zFile.c:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.c&lang=ru#line-88)

  Источник: [7zFile.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.h&lang=ru#line-40) · [LMX adapter: archive.lm2:5751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-5751)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_bb3fcdeabc8cc937).

  <a id="reading-method-capi_bb3fcdeabc8cc937"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.OutFile_OpenW`](../../docs/core_catalog/bindings/archive.lm2#L5838)

  **Форма вызова [`OutFile_OpenW`](../../docs/core_catalog/bindings/archive.lm2#L5838):**

  ```lm2
  archive.lzma_sdk\OutFile_OpenW(input_p input_name)
  ```

  **Реализация C:** [7zFile.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.c&lang=ru#line-112)

  Источник: [7zFile.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.h&lang=ru#line-44) · [LMX adapter: archive.lm2:5825](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-5825)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_28118bd0c223b982).

  <a id="reading-method-capi_28118bd0c223b982"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.SeqInStream_ReadByte`](../../docs/core_catalog/bindings/archive.lm2#L4602)

  SRes SeqInStream_Read (stream ISeqInStreamPtr, void *buf, размер size_t); SRes SeqInStream_Read2 (stream ISeqInStreamPtr, void *buf, размер size_t, SRes errorType);

  **Форма вызова [`SeqInStream_ReadByte`](../../docs/core_catalog/bindings/archive.lm2#L4602):**

  ```lm2
  archive.lzma_sdk\SeqInStream_ReadByte(input_stream input_buf)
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

  Источник: [7zStream.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zStream.c&lang=ru#line-30) · [7zTypes.h:353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zTypes.h&lang=ru#line-353) · [LMX adapter: archive.lm2:4593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-4593)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_3af223889aafd1b0).

  <a id="reading-method-capi_3af223889aafd1b0"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.SeqInStream_ReadMax`](../../docs/core_catalog/bindings/archive.lm2#L4618)

  попробуйте прочитать столько, сколько доступно в stream и ограничено (*processedSize)

  **Форма вызова [`SeqInStream_ReadMax`](../../docs/core_catalog/bindings/archive.lm2#L4618):**

  ```lm2
  archive.lzma_sdk\SeqInStream_ReadMax(input_stream input_buf input_processedSize)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  7zStream.c -- 7z Потоковые function 2023-04-02 : Игорь Павлов : Общественное достояние

  </details>

  **Реализация C:** [7zStream.c:11](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zStream.c&lang=ru#line-11)

  Источник: [7zStream.c:1](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zStream.c&lang=ru#line-1) · [7zTypes.h:350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zTypes.h&lang=ru#line-350) · [LMX adapter: archive.lm2:4607](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-4607)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_e604efaf8baf89a2).

  <a id="reading-method-capi_e604efaf8baf89a2"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.gzclearerr`](../../docs/core_catalog/bindings/archive.lm2#L12033)

  Возвращает сообщение об ошибке для последней ошибки, произошедшей в файле. Если errnum не NULL, *errnum задается как номер ошибки zlib. Если ошибка произошла в файловой системе, а не в библиотеке сжатия, для *errnum устанавливается значение Z_ERRNO, и приложение может обратиться к errno, чтобы получить точный error code. Об ошибке сообщает gzerror() сразу после ее обнаружения, что может произойти до того, как будут возвращены все данные, прочитанные до ошибки.

  **Форма вызова [`gzclearerr`](../../docs/core_catalog/bindings/archive.lm2#L12033):**

  ```lm2
  archive.zlib\gzclearerr(input_file)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Приложение не должно изменять возвращаемую string.  Будущие вызовы этой function могут сделать недействительной ранее возвращенную string.  Если файл закрыт, string, ранее возвращенная gzerror, больше не будет доступна.

  gzerror() следует использовать для различения ошибок от конца файла для тех function, которые указаны выше, которые не различают эти случаи в своих return value.

  -- см. zlib.h --

  </details>

  **Реализация C:** [gzlib.c:535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzlib.c&lang=ru#line-535)

  Источник: [gzlib.c:534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzlib.c&lang=ru#line-534) · [zlib.h:1785](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=ru#line-1785) · [LMX adapter: archive.lm2:12025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-12025)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_1810fb9c7e729028).

  <a id="reading-method-capi_1810fb9c7e729028"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.gzclose`](../../docs/core_catalog/bindings/archive.lm2#L11973)

  Возвращайте true (1), если файл копируется непосредственно во время чтения, или false (0), если файл представляет собой распаковываемый stream gzip.

  **Форма вызова [`gzclose`](../../docs/core_catalog/bindings/archive.lm2#L11973):**

  ```lm2
  archive.zlib\gzclose(input_file)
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

  Источник: [gzclose.c:8](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzclose.c&lang=ru#line-8) · [zlib.h:1736](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=ru#line-1736) · [LMX adapter: archive.lm2:11966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11966)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_6d54667e67cd07d8).

  <a id="reading-method-capi_6d54667e67cd07d8"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.gzclose_r`](../../docs/core_catalog/bindings/archive.lm2#L11981)

  Очистите весь ожидающий вывод для файла, при необходимости закройте файл и освободите состояние (де) сжатия. Обратите внимание, что после закрытия файла вы не можете вызвать gzerror с файлом, поскольку его structure были освобождены. gzclose не должен вызываться более одного раза для одного и того же файла, так же как free не должен вызываться более одного раза в одном и том же месте.

  **Форма вызова [`gzclose_r`](../../docs/core_catalog/bindings/archive.lm2#L11981):**

  ```lm2
  archive.zlib\gzclose_r(input_file)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  gzclose вернет Z_STREAM_ERROR, если файл недействителен, Z_ERRNO при ошибке операции с файлом, Z_MEM_ERROR, если недостаточно memory, Z_BUF_ERROR, если последнее чтение завершилось в середине stream gzip, или Z_OK в случае успеха.

  -- см. zlib.h --

  </details>

  **Реализация C:** [gzread.c:704](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzread.c&lang=ru#line-704)

  Источник: [gzread.c:703](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzread.c&lang=ru#line-703) · [zlib.h:1760](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=ru#line-1760) · [LMX adapter: archive.lm2:11966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11966)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_79a3d1a6a6c1cc3e).

  <a id="reading-method-capi_79a3d1a6a6c1cc3e"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.gzclose_w`](../../docs/core_catalog/bindings/archive.lm2#L11987)

  -- см. zlib.h --

  **Форма вызова [`gzclose_w`](../../docs/core_catalog/bindings/archive.lm2#L11987):**

  ```lm2
  archive.zlib\gzclose_w(input_file)
  ```

  **Реализация C:** [gzwrite.c:702](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzwrite.c&lang=ru#line-702)

  Источник: [gzwrite.c:701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzwrite.c&lang=ru#line-701) · [zlib.h:1773](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=ru#line-1773) · [LMX adapter: archive.lm2:11966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11966)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_031f6828d460df24).

  <a id="reading-method-capi_031f6828d460df24"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.gzeof`](../../docs/core_catalog/bindings/archive.lm2#L12002)

  ZEXTERN z_off_t ZEXPORT gzoffset (файл gzFile);

  **Форма вызова [`gzeof`](../../docs/core_catalog/bindings/archive.lm2#L12002):**

  ```lm2
  archive.zlib\gzeof(input_file)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Возвращает текущее сжатое (фактическое) offset чтения или записи файла.  Это offset включает в себя количество byte, предшествующих stream gzip, например, при добавлении или при использовании gzdopen() для чтения.  При чтении offset не включает еще неиспользованный буферизованный ввод.  Эту информацию можно использовать для индикатора прогресса.  В случае ошибки gzoffset() возвращает -1.

  -- см. zlib.h --

  </details>

  **Реализация C:** [gzlib.c:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzlib.c&lang=ru#line-502)

  Источник: [gzlib.c:501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzlib.c&lang=ru#line-501) · [zlib.h:1710](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=ru#line-1710) · [LMX adapter: archive.lm2:11966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11966)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_170b26f56b8111e3).

  <a id="reading-method-capi_170b26f56b8111e3"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.gzflush`](../../docs/core_catalog/bindings/archive.lm2#L12120)

  Нажмите c обратно в stream, чтобы файл был прочитан как первый символ при следующем чтении. Всегда разрешен хотя бы один символ возврата. gzungetc() возвращает введенный символ или -1 в случае ошибки. gzungetc() завершится ошибкой, если c равен -1, и может завершиться ошибкой, если символ был отправлен, но еще не прочитан. Если gzungetc используется сразу после gzopen или gzdopen, допускается, по крайней мере, размер output buffer для передаваемых символов. (См. gzbuffer выше.) Вставленный символ будет отброшен, если положение stream будет изменено с помощью gzseek() или gzrewind().

  **Форма вызова [`gzflush`](../../docs/core_catalog/bindings/archive.lm2#L12120):**

  ```lm2
  archive.zlib\gzflush(input_file input_flush)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  gzungetc(-1, file) заставит выполнить любой ожидающий поиск. Затем gztell() сообщит о позиции, даже если запрошенный поиск достиг конца файла.
  Это можно использовать для определения количества несжатых byte в файле gzip без необходимости чтения его в buffer.

  -- см. zlib.h --

  </details>

  **Реализация C:** [gzwrite.c:638](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzwrite.c&lang=ru#line-638)

  Источник: [gzwrite.c:637](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzwrite.c&lang=ru#line-637) · [zlib.h:1638](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=ru#line-1638) · [LMX adapter: archive.lm2:12108](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-12108)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_39c9b673b8c6afb6).

  <a id="reading-method-capi_39c9b673b8c6afb6"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.gzgetc`](../../docs/core_catalog/bindings/archive.lm2#L12009)

  Сожмите и запишите c, преобразованный в unsigned char, в файл. gzputc возвращает записанное значение или -1 в случае ошибки.

  **Форма вызова [`gzgetc`](../../docs/core_catalog/bindings/archive.lm2#L12009):**

  ```lm2
  archive.zlib\gzgetc(input_file)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  -- см. zlib.h --

  </details>

  **Реализация C:** [gzread.c:515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzread.c&lang=ru#line-515)

  Источник: [gzread.c:509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzread.c&lang=ru#line-509) · [zlib.h:1615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=ru#line-1615) · [LMX adapter: archive.lm2:11966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11966)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_be5fc5f0501c8383).

  <a id="reading-method-capi_be5fc5f0501c8383"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.gzgetc_`](../../docs/core_catalog/bindings/archive.lm2#L12015)

  обратная совместимость

  **Форма вызова [`gzgetc_`](../../docs/core_catalog/bindings/archive.lm2#L12015):**

  ```lm2
  archive.zlib\gzgetc_(input_file)
  ```

  **Реализация C:** [gzread.c:546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzread.c&lang=ru#line-546)

  Источник: [zlib.h:1971](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=ru#line-1971) · [LMX adapter: archive.lm2:11966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11966)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_d9c28913cbc51c6e).

  <a id="reading-method-capi_d9c28913cbc51c6e"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.gzopen`](../../docs/core_catalog/bindings/archive.lm2#L11920)

  -- см. zlib.h --

  **Форма вызова [`gzopen`](../../docs/core_catalog/bindings/archive.lm2#L11920):**

  ```lm2
  archive.zlib\gzopen(input_arg1 input_arg2)
  ```

  **Реализация C:** [gzlib.c:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzlib.c&lang=ru#line-293)

  Источник: [gzlib.c:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzlib.c&lang=ru#line-292) · [zlib.h:2026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=ru#line-2026) · [LMX adapter: archive.lm2:11913](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11913)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_17cd3a7d21342928).

  <a id="reading-method-capi_17cd3a7d21342928"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.gzopen64`](../../docs/core_catalog/bindings/archive.lm2#L11929)

  предоставить function offset bit 64, если определен _LARGEFILE64_SOURCE, и/или изменить обычные function на bit 64, если _FILE_OFFSET_BITS равно 64 (если оба значения верны, приложение получает function *64, а обычные function изменяются на 64 bit) — если они установлены в системах без поддержки больших файлов, _LFS64_LARGEFILE также должно быть истинным, за исключением родной Windows, где всегда доступны offset bit 64.

  **Форма вызова [`gzopen64`](../../docs/core_catalog/bindings/archive.lm2#L11929):**

  ```lm2
  archive.zlib\gzopen64(input_arg1 input_arg2)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  -- см. zlib.h --

  </details>

  **Реализация C:** [gzlib.c:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzlib.c&lang=ru#line-298)

  Источник: [gzlib.c:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzlib.c&lang=ru#line-297) · [zlib.h:1981](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=ru#line-1981) · [LMX adapter: archive.lm2:11913](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11913)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_51bf3d064f33db40).

  <a id="reading-method-capi_51bf3d064f33db40"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.gzopen_w`](../../docs/core_catalog/bindings/archive.lm2#L12057)

  -- см. zlib.h --

  **Форма вызова [`gzopen_w`](../../docs/core_catalog/bindings/archive.lm2#L12057):**

  ```lm2
  archive.zlib\gzopen_w(input_path input_mode)
  ```

  **Реализация C:** [gzlib.c:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzlib.c&lang=ru#line-321)

  Источник: [gzlib.c:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzlib.c&lang=ru#line-319) · [zlib.h:2053](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=ru#line-2053) · [LMX adapter: archive.lm2:12049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-12049)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_08c1d54b709ca484).

  <a id="reading-method-capi_08c1d54b709ca484"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.gzprintf`](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_5b87b4f410281082)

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

  <a id="reading-method-capi_5b87b4f410281082"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.gzputc`](../../docs/core_catalog/bindings/archive.lm2#L12104)

  Чтение и распаковка byte из файла в buf до тех пор, пока не будут прочитаны символы len-1, или пока символ новой string не будет прочитан и передан в buf, или пока не встретится условие конца файла. Если читаются какие-либо символы или если len равен единице, string завершается нулевым символом. Если символы не считываются из-за конца файла или len меньше единицы, то buffer остается нетронутым.

  **Форма вызова [`gzputc`](../../docs/core_catalog/bindings/archive.lm2#L12104):**

  ```lm2
  archive.zlib\gzputc(input_file input_c)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  gzgets возвращает buf, который представляет собой строку с нулевым завершением, или возвращает NULL для конца файла или в случае ошибки. Если какие-то данные были прочитаны до ошибки, то эти данные возвращаются до тех пор, пока не будут исчерпаны, после чего следующий вызов вернет NULL, чтобы сигнализировать об ошибке.

  gzgets можно использовать как для одновременно записываемого файла, так и для неблокирующего устройства, как для gzread(). Однако строки могут быть разбиты посередине, и при необходимости приложение сможет собрать их заново.

  -- см. zlib.h --

  </details>

  **Реализация C:** [gzwrite.c:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzwrite.c&lang=ru#line-322)

  Источник: [gzwrite.c:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzwrite.c&lang=ru#line-321) · [zlib.h:1596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=ru#line-1596) · [LMX adapter: archive.lm2:12093](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-12093)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_3d5b0067bcb615e0).

  <a id="reading-method-capi_3d5b0067bcb615e0"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.gzputs`](../../docs/core_catalog/bindings/archive.lm2#L12073)

  Преобразование, форматирование, сжатие и запись argument (...) в файл под управлением строкового format, как в fprintf. gzprintf возвращает количество фактически записанных несжатых byte или отрицательный error code zlib в случае ошибки. Количество записываемых несжатых byte ограничено 8191 или на единицу меньше размера buffer, заданного gzbuffer(). Вызывающий абонент должен убедиться, что этот предел не превышен. Если оно превышено, то gzprintf() вернет ошибку (0), в которой ничего не будет записано.

  **Форма вызова [`gzputs`](../../docs/core_catalog/bindings/archive.lm2#L12073):**

  ```lm2
  archive.zlib\gzputs(input_file input_s)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  В последнем случае также может произойти переполнение buffer с непредсказуемыми последствиями, что возможно только в том случае, если zlib был скомпилирован с небезопасными function sprintf() или vsprintf(), поскольку безопасные function snprintf() и vsnprintf() были недоступны. Это справедливо только для compiler C, отличного от ANSI. Возможно, zlib был создан без gzprintf(), поскольку безопасные function были недоступны, а небезопасный вариант gzprintf() был невозможен, и в этом случае gzprintf() возвращает Z_STREAM_ERROR. Все эти возможности можно определить с помощью zlibCompileFlags().

  Если возвращается Z_BUF_ERROR, значит ничего не было записано из-за остановки в неблокируемом пункте назначения записи. Операцию можно повторить.

  -- см. zlib.h --

  </details>

  **Реализация C:** [gzwrite.c:365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzwrite.c&lang=ru#line-365)

  Источник: [gzwrite.c:364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzwrite.c&lang=ru#line-364) · [zlib.h:1560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=ru#line-1560) · [LMX adapter: archive.lm2:12062](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-12062)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_35d590cff62f0579).

  <a id="reading-method-capi_35d590cff62f0579"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.gzread`](../../docs/core_catalog/bindings/archive.lm2#L12201)

  Динамически обновляйте уровень сжатия и стратегию для файла. Значение этих parameter см. в описании deflateInit2. Ранее предоставленные данные сбрасываются перед применением изменений parameter.

  **Форма вызова [`gzread`](../../docs/core_catalog/bindings/archive.lm2#L12201):**

  ```lm2
  archive.zlib\gzread(input_file input_buf input_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  gzsetparams возвращает Z_OK в случае успеха, Z_STREAM_ERROR, если файл не был открыт для записи, Z_ERRNO, если произошла ошибка при записи сброшенных данных, или Z_MEM_ERROR, если возникла ошибка memory allocation.

  -- см. zlib.h --

  </details>

  **Реализация C:** [gzread.c:425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzread.c&lang=ru#line-425)

  Источник: [gzread.c:424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzread.c&lang=ru#line-424) · [zlib.h:1450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=ru#line-1450) · [LMX adapter: archive.lm2:12190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-12190)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_7dbf06d55aafa756).

  <a id="reading-method-capi_7dbf06d55aafa756"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.gzseek`](../../docs/core_catalog/bindings/archive.lm2#L12249)

  -- см. zlib.h --

  **Форма вызова [`gzseek`](../../docs/core_catalog/bindings/archive.lm2#L12249):**

  ```lm2
  archive.zlib\gzseek(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [gzlib.c:442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzlib.c&lang=ru#line-442)

  Источник: [gzlib.c:441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzlib.c&lang=ru#line-441) · [zlib.h:2027](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=ru#line-2027) · [LMX adapter: archive.lm2:12239](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-12239)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_87e00f770687a721).

  <a id="reading-method-capi_87e00f770687a721"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.gzseek64`](../../docs/core_catalog/bindings/archive.lm2#L12234)

  -- см. zlib.h --

  **Форма вызова [`gzseek64`](../../docs/core_catalog/bindings/archive.lm2#L12234):**

  ```lm2
  archive.zlib\gzseek64(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [gzlib.c:372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzlib.c&lang=ru#line-372)

  Источник: [gzlib.c:371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzlib.c&lang=ru#line-371) · [zlib.h:1990](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=ru#line-1990) · [LMX adapter: archive.lm2:12224](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-12224)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_0b19132193476a02).

  <a id="reading-method-capi_0b19132193476a02"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.gztell`](../../docs/core_catalog/bindings/archive.lm2#L11962)

  -- см. zlib.h --

  **Форма вызова [`gztell`](../../docs/core_catalog/bindings/archive.lm2#L11962):**

  ```lm2
  archive.zlib\gztell(input_arg1)
  ```

  **Реализация C:** [gzlib.c:465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzlib.c&lang=ru#line-465)

  Источник: [gzlib.c:464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzlib.c&lang=ru#line-464) · [zlib.h:2028](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=ru#line-2028) · [LMX adapter: archive.lm2:11950](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11950)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_298564dd244a2d0a).

  <a id="reading-method-capi_298564dd244a2d0a"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.gztell64`](../../docs/core_catalog/bindings/archive.lm2#L11946)

  -- см. zlib.h --

  **Форма вызова [`gztell64`](../../docs/core_catalog/bindings/archive.lm2#L11946):**

  ```lm2
  archive.zlib\gztell64(input_arg1)
  ```

  **Реализация C:** [gzlib.c:450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzlib.c&lang=ru#line-450)

  Источник: [gzlib.c:449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzlib.c&lang=ru#line-449) · [zlib.h:1991](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=ru#line-1991) · [LMX adapter: archive.lm2:11934](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11934)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_d7b505a2f7facb20).

  <a id="reading-method-capi_d7b505a2f7facb20"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.gzwrite`](../../docs/core_catalog/bindings/archive.lm2#L12219)

  Считайте и распакуйте элементы размером до нескольких элементов из файла в buf, в противном случае действуйте так же, как это делает gzread(). Это дублирует интерфейс stdio fread() с type запроса и возврата size_t. Если библиотека определяет size_t, то z_size_t идентичен size_t. Если нет, то z_size_t — это integer type без знака, который может содержать pointer.

  **Форма вызова [`gzwrite`](../../docs/core_catalog/bindings/archive.lm2#L12219):**

  ```lm2
  archive.zlib\gzwrite(input_file input_buf input_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  gzfread() возвращает количество прочитанных полных элементов размера size или ноль, если был достигнут конец файла и полный элемент не удалось прочитать, или если произошла ошибка.  Если возвращается ноль, необходимо обратиться к gzerror(), чтобы определить, произошла ли ошибка.  Если какие-то данные были прочитаны до ошибки, то эти данные возвращаются до тех пор, пока не будут исчерпаны, после чего следующий вызов вернет ноль, а gzerror() сообщит об ошибке.  Если умножение размера и числа переполняется, т. е. товар не помещается в z_size_t, то ничего не считывается, возвращается ноль и устанавливается состояние ошибки Z_STREAM_ERROR.

  В случае, если достигнут конец файла и в конце доступен только частичный элемент, т. е. оставшаяся длина несжатых данных не кратна размеру, тогда последний частичный элемент все равно считывается в buf и устанавливается flag конца файла.  Длина прочитанного частичного элемента не указывается, но ее можно определить по результату gztell().  Это поведение такое же, как и у реализаций fread() в обычных библиотеках. Это может привести к потере данных, если использовать размер != 1 при чтении одновременно записываемого файла или неблокирующего файла. В этом случае вместо этого используйте size == 1 или gzread().

  -- см. zlib.h --

  </details>

  **Реализация C:** [gzwrite.c:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzwrite.c&lang=ru#line-270)

  Источник: [gzwrite.c:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzwrite.c&lang=ru#line-269) · [zlib.h:1498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=ru#line-1498) · [LMX adapter: archive.lm2:12206](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-12206)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_941515acb3004feb).

  <a id="reading-method-capi_941515acb3004feb"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.zipWriteInFileInZip`](../../docs/core_catalog/bindings/archive.lm2#L11474)

  То же, что zipOpenNewFileInZip4, за исключением versionMadeBy: значение для версии, созданной по field flag: значение для field flag (будет добавлена информация об уровне сжатия)

  **Форма вызова [`zipWriteInFileInZip`](../../docs/core_catalog/bindings/archive.lm2#L11474):**

  ```lm2
  archive.minizip\zipWriteInFileInZip(input_file input_buf input_len)
  ```

  **Реализация C:** [zip.c:1628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=ru#line-1628)

  Источник: [zip.h:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.h&lang=ru#line-308) · [LMX adapter: archive.lm2:11463](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11463) · [zip.h:315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.h&lang=ru#line-315) · [LMX adapter: archive.lm2:11463](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11463)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_47af86519d9a5e47).

  <a id="reading-method-capi_47af86519d9a5e47"></a>

  [По теме: Как archive объединяет файлы и возвращает их при extraction](../read.html?doc=html/reading/archives.ru.md&lang=ru)

### Буферы и поиск повторов

| Аргументы | Назначение и использование |
| --- | --- |
| `file` | Открытый архив, его поток или путь к файлу. Операции над текущей записью используют тот же архив, в котором она была открыта. |
| `size`, `buf` | Буфер содержимого и его размер в байтах. Для read предоставляют место для данных, для write — записываемые данные. |
| `p`, `lz4fRead`, `file`, `fp`, `lz4fWrite` | Состояние файла, потока или поиска совпадений. Передают объект, подготовленный соответствующим open/init, и сохраняют его между последовательными операциями. |
| `distances`, `num`, `lim`, `lookahead`, `offset`, `origin` | Для match-finder distances принимает найденные длины и расстояния, num задаёт число пропускаемых позиций. В seek-операциях offset и origin задают новую позицию потока. |
| `pImage`, `w`, `h`, `num_chans`, `pLen_out`, `flip` | Для PNG-помощника задают пиксели, ширину, высоту, число каналов и направление строк; pLen_out принимает длину полученного изображения. |

- [`archive.Bt3Zip_MatchFinder_GetMatches`](../../docs/core_catalog/bindings/archive.lm2#L5526)

  **Форма вызова [`Bt3Zip_MatchFinder_GetMatches`](../../docs/core_catalog/bindings/archive.lm2#L5526):**

  ```lm2
  archive.lzma_sdk\Bt3Zip_MatchFinder_GetMatches(input_p input_distances)
  ```

  Источник: [LzFind.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzFind.h&lang=ru#line-150) · [LMX adapter: archive.lm2:5518](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-5518)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_f66efaa964e1378f).

  <a id="reading-method-capi_f66efaa964e1378f"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.Bt3Zip_MatchFinder_Skip`](../../docs/core_catalog/bindings/archive.lm2#L5477)

  **Форма вызова [`Bt3Zip_MatchFinder_Skip`](../../docs/core_catalog/bindings/archive.lm2#L5477):**

  ```lm2
  archive.lzma_sdk\Bt3Zip_MatchFinder_Skip(input_p input_num)
  ```

  Источник: [LzFind.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzFind.h&lang=ru#line-153) · [LMX adapter: archive.lm2:5471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-5471)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_f5de13fc57269c4c).

  <a id="reading-method-capi_f5de13fc57269c4c"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.Buf_Create`](../../docs/core_catalog/bindings/archive.lm2#L5161)

  **Форма вызова [`Buf_Create`](../../docs/core_catalog/bindings/archive.lm2#L5161):**

  ```lm2
  archive.lzma_sdk\Buf_Create(input_p input_size input_alloc)
  ```

  **Реализация C:** [7zBuf.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zBuf.c&lang=ru#line-14)

  Источник: [7zBuf.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zBuf.h&lang=ru#line-18) · [LMX adapter: archive.lm2:5152](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-5152) · [7zBuf.h:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zBuf.h&lang=ru#line-15) · [LMX adapter: archive.lm2:5152](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-5152)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_0c38f24d9a2682f0).

  <a id="reading-method-capi_0c38f24d9a2682f0"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.Buf_Free`](../../docs/core_catalog/bindings/archive.lm2#L5147)

  **Форма вызова [`Buf_Free`](../../docs/core_catalog/bindings/archive.lm2#L5147):**

  ```lm2
  archive.lzma_sdk\Buf_Free(input_p input_alloc)
  ```

  **Реализация C:** [7zBuf.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zBuf.c&lang=ru#line-31)

  Источник: [7zBuf.h:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zBuf.h&lang=ru#line-19) · [LMX adapter: archive.lm2:5141](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-5141) · [7zBuf.h:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zBuf.h&lang=ru#line-15) · [LMX adapter: archive.lm2:5141](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-5141)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_1b70b6dc7a2d51c0).

  <a id="reading-method-capi_1b70b6dc7a2d51c0"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.Buf_Init`](../../docs/core_catalog/bindings/archive.lm2#L6787)

  7zBuf.c — Байтовый buffer 2017-04-03 : Игорь Павлов: Общественное достояние

  **Форма вызова [`Buf_Init`](../../docs/core_catalog/bindings/archive.lm2#L6787):**

  ```lm2
  archive.lzma_sdk\Buf_Init(input_p)
  ```

  **Реализация C:** [7zBuf.c:8](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zBuf.c&lang=ru#line-8)

  Источник: [7zBuf.c:1](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zBuf.c&lang=ru#line-1) · [7zBuf.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zBuf.h&lang=ru#line-17) · [LMX adapter: archive.lm2:6782](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-6782)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_63c5cf29c35b6006).

  <a id="reading-method-capi_63c5cf29c35b6006"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.DynBuf_Construct`](../../docs/core_catalog/bindings/archive.lm2#L6825)

  7zBuf2.c -- Байтовый buffer 2017-04-03 : Игорь Павлов : Общественное достояние

  **Форма вызова [`DynBuf_Construct`](../../docs/core_catalog/bindings/archive.lm2#L6825):**

  ```lm2
  archive.lzma_sdk\DynBuf_Construct(input_p)
  ```

  **Реализация C:** [7zBuf2.c:10](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zBuf2.c&lang=ru#line-10)

  Источник: [7zBuf2.c:1](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zBuf2.c&lang=ru#line-1) · [7zBuf.h:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zBuf.h&lang=ru#line-28) · [LMX adapter: archive.lm2:6820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-6820)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_c48af674e304c716).

  <a id="reading-method-capi_c48af674e304c716"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.DynBuf_Free`](../../docs/core_catalog/bindings/archive.lm2#L5172)

  **Форма вызова [`DynBuf_Free`](../../docs/core_catalog/bindings/archive.lm2#L5172):**

  ```lm2
  archive.lzma_sdk\DynBuf_Free(input_p input_alloc)
  ```

  **Реализация C:** [7zBuf2.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zBuf2.c&lang=ru#line-46)

  Источник: [7zBuf.h:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zBuf.h&lang=ru#line-31) · [LMX adapter: archive.lm2:5166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-5166) · [7zBuf.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zBuf.h&lang=ru#line-26) · [LMX adapter: archive.lm2:5166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-5166)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_80f32b08facb9c83).

  <a id="reading-method-capi_80f32b08facb9c83"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.DynBuf_SeekToBeg`](../../docs/core_catalog/bindings/archive.lm2#L6830)

  **Форма вызова [`DynBuf_SeekToBeg`](../../docs/core_catalog/bindings/archive.lm2#L6830):**

  ```lm2
  archive.lzma_sdk\DynBuf_SeekToBeg(input_p)
  ```

  **Реализация C:** [7zBuf2.c:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zBuf2.c&lang=ru#line-17)

  Источник: [7zBuf.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zBuf.h&lang=ru#line-29) · [LMX adapter: archive.lm2:6820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-6820) · [7zBuf.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zBuf.h&lang=ru#line-26) · [LMX adapter: archive.lm2:6820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-6820)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_14104f65dd6358ab).

  <a id="reading-method-capi_14104f65dd6358ab"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.DynBuf_Write`](../../docs/core_catalog/bindings/archive.lm2#L5188)

  **Форма вызова [`DynBuf_Write`](../../docs/core_catalog/bindings/archive.lm2#L5188):**

  ```lm2
  archive.lzma_sdk\DynBuf_Write(input_p input_buf input_size input_alloc)
  ```

  **Реализация C:** [7zBuf2.c:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zBuf2.c&lang=ru#line-22)

  Источник: [7zBuf.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zBuf.h&lang=ru#line-30) · [LMX adapter: archive.lm2:5177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-5177) · [7zBuf.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zBuf.h&lang=ru#line-26) · [LMX adapter: archive.lm2:5177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-5177)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_98a720ba8fdfaefb).

  <a id="reading-method-capi_98a720ba8fdfaefb"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.Hc3Zip_MatchFinder_GetMatches`](../../docs/core_catalog/bindings/archive.lm2#L5533)

  **Форма вызова [`Hc3Zip_MatchFinder_GetMatches`](../../docs/core_catalog/bindings/archive.lm2#L5533):**

  ```lm2
  archive.lzma_sdk\Hc3Zip_MatchFinder_GetMatches(input_p input_distances)
  ```

  Источник: [LzFind.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzFind.h&lang=ru#line-151) · [LMX adapter: archive.lm2:5518](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-5518)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_5d5cb52426b75b50).

  <a id="reading-method-capi_5d5cb52426b75b50"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.Hc3Zip_MatchFinder_Skip`](../../docs/core_catalog/bindings/archive.lm2#L5483)

  **Форма вызова [`Hc3Zip_MatchFinder_Skip`](../../docs/core_catalog/bindings/archive.lm2#L5483):**

  ```lm2
  archive.lzma_sdk\Hc3Zip_MatchFinder_Skip(input_p input_num)
  ```

  Источник: [LzFind.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzFind.h&lang=ru#line-154) · [LMX adapter: archive.lm2:5471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-5471)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_3dc5590b434607c3).

  <a id="reading-method-capi_3dc5590b434607c3"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.LZ4F_read`](../../docs/core_catalog/bindings/archive.lm2#L1899)

  Считайте содержимое lz4file в buffer. `lz4f` должен использовать LZ4_readOpen для установки первым. `buf` читает buffer данных. `size` Размер buffer чтения данных.

  **Результат:** : количество прочитанных byte, 0 в конце файла или error code (можно проверить с помощью LZ4F_isError()).
  Файл, заканчивающийся внутри фрейма (усеченный), считается ошибкой (ERROR_io_read).
  После ошибки декодирования (поврежденные данные) он продолжает возвращать эту ошибку до тех пор, пока не будет выполнен обратный вызов LZ4F_seek().

  **Форма вызова [`LZ4F_read`](../../docs/core_catalog/bindings/archive.lm2#L1899):**

  ```lm2
  archive.lz4\LZ4F_read(input_lz4fRead input_buf input_size)
  ```

  **Реализация C:** [lz4file.c:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4file.c&lang=ru#line-292)

  Источник: [lz4file.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4file.h&lang=ru#line-74) · [LMX adapter: archive.lm2:1885](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-1885) · [lz4file.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4file.h&lang=ru#line-83) · [LMX adapter: archive.lm2:1885](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-1885)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_be6f4b92f91ba64e).

  <a id="reading-method-capi_be6f4b92f91ba64e"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.LZ4F_readClose`](../../docs/core_catalog/bindings/archive.lm2#L2777)

  Закройте handle lz4file. `lz4f` должен использовать LZ4_readOpen для установки первым.

  **Форма вызова [`LZ4F_readClose`](../../docs/core_catalog/bindings/archive.lm2#L2777):**

  ```lm2
  archive.lz4\LZ4F_readClose(input_lz4fRead)
  ```

  **Реализация C:** [lz4file.c:448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4file.c&lang=ru#line-448)

  Источник: [lz4file.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4file.h&lang=ru#line-104) · [LMX adapter: archive.lm2:2771](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-2771) · [lz4file.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4file.h&lang=ru#line-108) · [LMX adapter: archive.lm2:2771](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-2771)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_67cb41926cdfbb18).

  <a id="reading-method-capi_67cb41926cdfbb18"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.LZ4F_readOpen`](../../docs/core_catalog/bindings/archive.lm2#L2514)

  Открывает файл LZ4 для чтения. Обратите внимание, что handle FILE* `fp` должен быть открыт в двоичном режиме.

  **Результат:** LZ4F_OK_NoError в случае успеха или error code в случае неудачи.
  Можно протестировать с помощью LZ4F_isError().

  **Форма вызова [`LZ4F_readOpen`](../../docs/core_catalog/bindings/archive.lm2#L2514):**

  ```lm2
  archive.lz4\LZ4F_readOpen(input_lz4fRead input_fp)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  примечание: после завершения необходимо закрыть с помощью LZ4F_readClose().

  </details>

  **Реализация C:** [lz4file.c:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4file.c&lang=ru#line-222)

  Источник: [lz4file.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4file.h&lang=ru#line-51) · [LMX adapter: archive.lm2:2503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-2503) · [lz4file.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4file.h&lang=ru#line-66) · [LMX adapter: archive.lm2:2503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-2503)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_32e69b164d929bb7).

  <a id="reading-method-capi_32e69b164d929bb7"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.LZ4F_readOpen_advanced`](../../docs/core_catalog/bindings/archive.lm2#L2531)

  v1.11.0+ То же, что и LZ4F_readOpen(), со всеми выделениями, выполняемыми @customMem : handle, его buffer и context распаковки, вплоть до LZ4F_readClose().

  **Форма вызова [`LZ4F_readOpen_advanced`](../../docs/core_catalog/bindings/archive.lm2#L2531):**

  ```lm2
  archive.lz4\LZ4F_readOpen_advanced(input_lz4fRead input_fp input_customMem)
  ```

  **Реализация C:** [lz4file.c:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4file.c&lang=ru#line-180)

  Источник: [lz4file.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4file.h&lang=ru#line-68) · [LMX adapter: archive.lm2:2519](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-2519) · [lz4file.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4file.h&lang=ru#line-72) · [LMX adapter: archive.lm2:2519](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-2519)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_027bf0813a7a4eb3).

  <a id="reading-method-capi_027bf0813a7a4eb3"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.LZ4F_seek`](../../docs/core_catalog/bindings/archive.lm2#L1880)

  v1.11.0+ Перемещает позицию чтения в декодированных данных, например fseek(). : SEEK_SET (с начала) или SEEK_CUR (с текущей позиции).

  **Результат:** : 0 в случае успеха или error code (можно проверить с помощью LZ4F_isError()).
  Поиск за пределами декодированных данных останавливается в конце и возвращает ошибку.

  **Форма вызова [`LZ4F_seek`](../../docs/core_catalog/bindings/archive.lm2#L1880):**

  ```lm2
  archive.lz4\LZ4F_seek(input_lz4fRead input_offset input_origin)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  v1.11.0+ Перемещает позицию чтения в декодированных данных, например fseek(). : SEEK_SET (с начала) или SEEK_CUR (с текущей позиции). SEEK_END не поддерживается. Поиск вперед декодирует и отбрасывает данные до запрошенной позиции. Для поиска назад требуется, чтобы FILE* был доступным для поиска: декодирование возобновляется с ближайшей предыдущей точки возобновления, записываемой автоматически во время чтения: начинается frame, и блок начинается внутри frame с использованием независимых блоков. Внутри frame, использующих связанные блоки, декодирование возобновляется с начала frame: отдавайте предпочтение независимым блокам для файлов, предназначенных для произвольного доступа.

  </details>

  **Реализация C:** [lz4file.c:397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4file.c&lang=ru#line-397)

  Источник: [lz4file.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4file.h&lang=ru#line-85) · [LMX adapter: archive.lm2:1865](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-1865) · [lz4file.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4file.h&lang=ru#line-97) · [LMX adapter: archive.lm2:1865](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-1865)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_66bf90bcd786c72d).

  <a id="reading-method-capi_66bf90bcd786c72d"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.LZ4F_tell`](../../docs/core_catalog/bindings/archive.lm2#L2888)

  v1.11.0+

  **Результат:** : текущая позиция чтения в декодированных данных.

  **Форма вызова [`LZ4F_tell`](../../docs/core_catalog/bindings/archive.lm2#L2888):**

  ```lm2
  archive.lz4\LZ4F_tell(input_lz4fRead)
  ```

  <a id="worked-capi_c34335bc4eeab175"></a>
  **Пример на LMX · `LZ4F_tell`**

  Сверим ответ `LZ4F_tell` с контрольным значением `expected` того же типа.

  ```lm2
  observed :ulonglong archive.lz4\LZ4F_tell(lz4fRead)
  matches :int (observed = expected)
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  **Реализация C:** [lz4file.c:443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4file.c&lang=ru#line-443)

  Источник: [lz4file.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4file.h&lang=ru#line-99) · [LMX adapter: archive.lm2:2880](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-2880) · [lz4file.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4file.h&lang=ru#line-102) · [LMX adapter: archive.lm2:2880](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-2880)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_c34335bc4eeab175).

  <a id="reading-method-capi_c34335bc4eeab175"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.LZ4F_write`](../../docs/core_catalog/bindings/archive.lm2#L2200)

  buffer записи в lz4file. `lz4f` должен использовать LZ4F_writeOpen для установки первым. `buf` buffer записи данных. `size` Размер buffer данных записи.

  **Форма вызова [`LZ4F_write`](../../docs/core_catalog/bindings/archive.lm2#L2200):**

  ```lm2
  archive.lz4\LZ4F_write(input_lz4fWrite input_buf input_size)
  ```

  **Реализация C:** [lz4file.c:558](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4file.c&lang=ru#line-558)

  Источник: [lz4file.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4file.h&lang=ru#line-136) · [LMX adapter: archive.lm2:2189](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-2189) · [lz4file.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4file.h&lang=ru#line-142) · [LMX adapter: archive.lm2:2189](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-2189)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_f695ee67bdc6b0ed).

  <a id="reading-method-capi_f695ee67bdc6b0ed"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.LZ4F_writeClose`](../../docs/core_catalog/bindings/archive.lm2#L2832)

  Закройте handle lz4file. `lz4f` должен использовать LZ4F_writeOpen для установки первым.

  **Результат:** LZ4F_OK_NoError в случае успеха или error code в случае сбоя, включая код из предыдущего LZ4F_write() : тогда frame будет неполным.
  Ресурсы освобождаются во всех случаях.

  **Форма вызова [`LZ4F_writeClose`](../../docs/core_catalog/bindings/archive.lm2#L2832):**

  ```lm2
  archive.lz4\LZ4F_writeClose(input_lz4fWrite)
  ```

  **Реализация C:** [lz4file.c:593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4file.c&lang=ru#line-593)

  Источник: [lz4file.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4file.h&lang=ru#line-144) · [LMX adapter: archive.lm2:2824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-2824) · [lz4file.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4file.h&lang=ru#line-151) · [LMX adapter: archive.lm2:2824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-2824)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_ca77e4e57f45a637).

  <a id="reading-method-capi_ca77e4e57f45a637"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.LZ4F_writeOpen`](../../docs/core_catalog/bindings/archive.lm2#L2550)

  Открывает файл LZ4 для записи. Обратите внимание, что handle FILE* `fp` должен быть открыт в двоичном режиме записи.

  **Результат:** LZ4F_OK_NoError в случае успеха или error code в случае неудачи.
  Можно протестировать с помощью LZ4F_isError().

  **Форма вызова [`LZ4F_writeOpen`](../../docs/core_catalog/bindings/archive.lm2#L2550):**

  ```lm2
  archive.lz4\LZ4F_writeOpen(input_lz4fWrite input_fp input_prefsPtr)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  примечание: после завершения необходимо закрыть с помощью LZ4F_writeClose().

  </details>

  **Реализация C:** [lz4file.c:553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4file.c&lang=ru#line-553)

  Источник: [lz4file.h:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4file.h&lang=ru#line-112) · [LMX adapter: archive.lm2:2536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-2536) · [lz4file.h:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4file.h&lang=ru#line-127) · [LMX adapter: archive.lm2:2536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-2536)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_9f7c9d1543b4b367).

  <a id="reading-method-capi_9f7c9d1543b4b367"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.LZ4F_writeOpen_advanced`](../../docs/core_catalog/bindings/archive.lm2#L2570)

  v1.11.0+ То же, что и LZ4F_writeOpen(), со всеми выделениями, выполняемыми @customMem : handle, его buffer и context сжатия, вплоть до LZ4F_writeClose().

  **Форма вызова [`LZ4F_writeOpen_advanced`](../../docs/core_catalog/bindings/archive.lm2#L2570):**

  ```lm2
  archive.lz4\LZ4F_writeOpen_advanced(input_lz4fWrite input_fp input_prefsPtr input_customMem)
  ```

  **Реализация C:** [lz4file.c:497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4file.c&lang=ru#line-497)

  Источник: [lz4file.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4file.h&lang=ru#line-129) · [LMX adapter: archive.lm2:2555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-2555) · [lz4file.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4file.h&lang=ru#line-133) · [LMX adapter: archive.lm2:2555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-2555)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_01133ac1c3853fb0).

  <a id="reading-method-capi_01133ac1c3853fb0"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.LookToRead2_CreateVTable`](../../docs/core_catalog/bindings/archive.lm2#L5200)

  **Форма вызова [`LookToRead2_CreateVTable`](../../docs/core_catalog/bindings/archive.lm2#L5200):**

  ```lm2
  archive.lzma_sdk\LookToRead2_CreateVTable(input_p input_lookahead)
  ```

  **Реализация C:** [7zStream.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zStream.c&lang=ru#line-167)

  Источник: [7zTypes.h:423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zTypes.h&lang=ru#line-423) · [LMX adapter: archive.lm2:5193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-5193) · [7zTypes.h:421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zTypes.h&lang=ru#line-421) · [LMX adapter: archive.lm2:5193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-5193)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_e185c0c5cb4c4dcc).

  <a id="reading-method-capi_e185c0c5cb4c4dcc"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.Ppmd7z_EncodeSymbols`](../../docs/core_catalog/bindings/archive.lm2#L5621)

  void Ppmd7z_EncodeSymbol(CPpmd7 *p, int symbol);

  **Форма вызова [`Ppmd7z_EncodeSymbols`](../../docs/core_catalog/bindings/archive.lm2#L5621):**

  ```lm2
  archive.lzma_sdk\Ppmd7z_EncodeSymbols(input_p input_buf input_lim)
  ```

  Источник: [Ppmd7.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FPpmd7.h&lang=ru#line-176) · [LMX adapter: archive.lm2:5613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-5613) · [Ppmd7.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FPpmd7.h&lang=ru#line-177) · [LMX adapter: archive.lm2:5613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-5613)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_cffad1c5bc3d1803).

  <a id="reading-method-capi_cffad1c5bc3d1803"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.Ppmd7z_Flush_RangeEnc`](../../docs/core_catalog/bindings/archive.lm2#L7176)

  **Форма вызова [`Ppmd7z_Flush_RangeEnc`](../../docs/core_catalog/bindings/archive.lm2#L7176):**

  ```lm2
  archive.lzma_sdk\Ppmd7z_Flush_RangeEnc(input_p)
  ```

  Источник: [Ppmd7.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FPpmd7.h&lang=ru#line-175) · [LMX adapter: archive.lm2:7150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-7150)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_7a7443e8c6e09c65).

  <a id="reading-method-capi_7a7443e8c6e09c65"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.Ppmd7z_Init_RangeEnc`](../../docs/core_catalog/bindings/archive.lm2#L7181)

  **Форма вызова [`Ppmd7z_Init_RangeEnc`](../../docs/core_catalog/bindings/archive.lm2#L7181):**

  ```lm2
  archive.lzma_sdk\Ppmd7z_Init_RangeEnc(input_p)
  ```

  Источник: [Ppmd7.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FPpmd7.h&lang=ru#line-174) · [LMX adapter: archive.lm2:7150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-7150)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_dc4661165c5a4a2b).

  <a id="reading-method-capi_dc4661165c5a4a2b"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.SecToLook_CreateVTable`](../../docs/core_catalog/bindings/archive.lm2#L7209)

  **Форма вызова [`SecToLook_CreateVTable`](../../docs/core_catalog/bindings/archive.lm2#L7209):**

  ```lm2
  archive.lzma_sdk\SecToLook_CreateVTable(input_p)
  ```

  **Реализация C:** [7zStream.c:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zStream.c&lang=ru#line-185)

  Источник: [7zTypes.h:434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zTypes.h&lang=ru#line-434) · [LMX adapter: archive.lm2:7205](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-7205) · [7zTypes.h:432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zTypes.h&lang=ru#line-432) · [LMX adapter: archive.lm2:7205](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-7205)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_c83bc8c5436dd03e).

  <a id="reading-method-capi_c83bc8c5436dd03e"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.SecToRead_CreateVTable`](../../docs/core_catalog/bindings/archive.lm2#L7218)

  **Форма вызова [`SecToRead_CreateVTable`](../../docs/core_catalog/bindings/archive.lm2#L7218):**

  ```lm2
  archive.lzma_sdk\SecToRead_CreateVTable(input_p)
  ```

  **Реализация C:** [7zStream.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zStream.c&lang=ru#line-196)

  Источник: [7zTypes.h:444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zTypes.h&lang=ru#line-444) · [LMX adapter: archive.lm2:7214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-7214) · [7zTypes.h:442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zTypes.h&lang=ru#line-442) · [LMX adapter: archive.lm2:7214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-7214)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_6c3761bb2a237aab).

  <a id="reading-method-capi_6c3761bb2a237aab"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.SzAlloc`](../../docs/core_catalog/bindings/archive.lm2#L4676)

  7zAlloc.h -- function распределения 2023-03-04 : Игорь Павлов : Общественное достояние

  **Форма вызова [`SzAlloc`](../../docs/core_catalog/bindings/archive.lm2#L4676):**

  ```lm2
  archive.lzma_sdk\SzAlloc(input_p input_size)
  ```

  **Реализация C:** [7zAlloc.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zAlloc.c&lang=ru#line-38)

  Источник: [7zAlloc.h:1](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zAlloc.h&lang=ru#line-1) · [LMX adapter: archive.lm2:4668](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-4668) · [7zAlloc.h:11](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zAlloc.h&lang=ru#line-11) · [LMX adapter: archive.lm2:4668](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-4668)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_46dd6a691edb7b39).

  <a id="reading-method-capi_46dd6a691edb7b39"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.SzAllocTemp`](../../docs/core_catalog/bindings/archive.lm2#L4664)

  **Форма вызова [`SzAllocTemp`](../../docs/core_catalog/bindings/archive.lm2#L4664):**

  ```lm2
  archive.lzma_sdk\SzAllocTemp(input_p input_size)
  ```

  **Реализация C:** [7zAlloc.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zAlloc.c&lang=ru#line-59)

  Источник: [7zAlloc.h:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zAlloc.h&lang=ru#line-14) · [LMX adapter: archive.lm2:4657](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-4657)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_a8513a999a59f4c9).

  <a id="reading-method-capi_a8513a999a59f4c9"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.SzFree`](../../docs/core_catalog/bindings/archive.lm2#L4646)

  **Форма вызова [`SzFree`](../../docs/core_catalog/bindings/archive.lm2#L4646):**

  ```lm2
  archive.lzma_sdk\SzFree(input_p input_address)
  ```

  **Реализация C:** [7zAlloc.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zAlloc.c&lang=ru#line-49)

  Источник: [7zAlloc.h:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zAlloc.h&lang=ru#line-12) · [LMX adapter: archive.lm2:4640](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-4640)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_0fde5807fe2e6492).

  <a id="reading-method-capi_0fde5807fe2e6492"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.SzFreeTemp`](../../docs/core_catalog/bindings/archive.lm2#L4652)

  **Форма вызова [`SzFreeTemp`](../../docs/core_catalog/bindings/archive.lm2#L4652):**

  ```lm2
  archive.lzma_sdk\SzFreeTemp(input_p input_address)
  ```

  **Реализация C:** [7zAlloc.c:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zAlloc.c&lang=ru#line-75)

  Источник: [7zAlloc.h:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zAlloc.h&lang=ru#line-15) · [LMX adapter: archive.lm2:4640](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-4640)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_6380116b057a9c7a).

  <a id="reading-method-capi_6380116b057a9c7a"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.SzGetNextFolderItem`](../../docs/core_catalog/bindings/archive.lm2#L5850)

  **Форма вызова [`SzGetNextFolderItem`](../../docs/core_catalog/bindings/archive.lm2#L5850):**

  ```lm2
  archive.lzma_sdk\SzGetNextFolderItem(input_f input_sd)
  ```

  **Реализация C:** [7zArcIn.c:424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zArcIn.c&lang=ru#line-424)

  Источник: [7z.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7z.h&lang=ru#line-54) · [LMX adapter: archive.lm2:5843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-5843) · [7z.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7z.h&lang=ru#line-51) · [LMX adapter: archive.lm2:5843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-5843)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_b7c78653b4b87f51).

  <a id="reading-method-capi_b7c78653b4b87f51"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.fill_fopen64_filefunc`](../../docs/core_catalog/bindings/archive.lm2#L11498)

  **Форма вызова [`fill_fopen64_filefunc`](../../docs/core_catalog/bindings/archive.lm2#L11498):**

  ```lm2
  archive.minizip\fill_fopen64_filefunc(input_pzlib_filefunc_def)
  ```

  **Реализация C:** [ioapi.c:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fioapi.c&lang=ru#line-222)

  Источник: [ioapi.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fioapi.h&lang=ru#line-149) · [LMX adapter: archive.lm2:11493](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11493)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_f85d4a1843b7361c).

  <a id="reading-method-capi_f85d4a1843b7361c"></a>

  [По теме: Как archive объединяет файлы и возвращает их при extraction](../read.html?doc=html/reading/archives.ru.md&lang=ru)

- [`archive.fill_fopen_filefunc`](../../docs/core_catalog/bindings/archive.lm2#L11508)

  **Форма вызова [`fill_fopen_filefunc`](../../docs/core_catalog/bindings/archive.lm2#L11508):**

  ```lm2
  archive.minizip\fill_fopen_filefunc(input_pzlib_filefunc_def)
  ```

  **Реализация C:** [ioapi.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fioapi.c&lang=ru#line-211)

  Источник: [ioapi.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fioapi.h&lang=ru#line-150) · [LMX adapter: archive.lm2:11503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11503)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_36a8aa57a3417ebf).

  <a id="reading-method-capi_36a8aa57a3417ebf"></a>

  [По теме: Как archive объединяет файлы и возвращает их при extraction](../read.html?doc=html/reading/archives.ru.md&lang=ru)

- [`archive.fill_zlib_filefunc64_32_def_from_filefunc32`](../../docs/core_catalog/bindings/archive.lm2#L10877)

  **Форма вызова [`fill_zlib_filefunc64_32_def_from_filefunc32`](../../docs/core_catalog/bindings/archive.lm2#L10877):**

  ```lm2
  archive.minizip\fill_zlib_filefunc64_32_def_from_filefunc32(input_p_filefunc64_32 input_p_filefunc32)
  ```

  **Реализация C:** [ioapi.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fioapi.c&lang=ru#line-66)

  Источник: [ioapi.h:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fioapi.h&lang=ru#line-173) · [LMX adapter: archive.lm2:10870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10870)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_9bd14a0bfea4b759).

  <a id="reading-method-capi_9bd14a0bfea4b759"></a>

  [По теме: Как archive объединяет файлы и возвращает их при extraction](../read.html?doc=html/reading/archives.ru.md&lang=ru)

- [`archive.tdefl_create_comp_flags_from_zip_params`](../../docs/core_catalog/bindings/archive.lm2#L8307)

  стратегия может быть либо MZ_DEFAULT_STRATEGY, MZ_FILTERED, MZ_HUFFMAN_ONLY, MZ_RLE, , либо MZ_FIXED.

  **Форма вызова [`tdefl_create_comp_flags_from_zip_params`](../../docs/core_catalog/bindings/archive.lm2#L8307):**

  ```lm2
  archive.miniz\tdefl_create_comp_flags_from_zip_params(input_level input_window_bits input_strategy)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  уровень на самом деле может варьироваться от [0,10] (10  — это максимальный уровень "hidden", где нам нужно немного больше сжатия, и это нормально, если пропускная способность для некоторых файлов резко упадет).

  </details>

  **Реализация C:** [miniz_tdef.c:1462](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.c&lang=ru#line-1462)

  Источник: [miniz_tdef.c:1461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.c&lang=ru#line-1461) · [miniz_tdef.h:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.h&lang=ru#line-184) · [LMX adapter: archive.lm2:8297](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8297)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_fe101b284fd175d5).

  <a id="reading-method-capi_fe101b284fd175d5"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.tdefl_write_image_to_png_file_in_memory`](../../docs/core_catalog/bindings/archive.lm2#L8426)

  **Форма вызова [`tdefl_write_image_to_png_file_in_memory`](../../docs/core_catalog/bindings/archive.lm2#L8426):**

  ```lm2
  archive.miniz\tdefl_write_image_to_png_file_in_memory(input_pImage input_w input_h input_num_chans input_pLen_out)
  ```

  **Реализация C:** [miniz_tdef.c:1573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.c&lang=ru#line-1573)

  Источник: [miniz_tdef.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.h&lang=ru#line-73) · [LMX adapter: archive.lm2:8415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8415)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_8874763e3c9bfeae).

  <a id="reading-method-capi_8874763e3c9bfeae"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.tdefl_write_image_to_png_file_in_memory_ex`](../../docs/core_catalog/bindings/archive.lm2#L8448)

  Вызывающий должен mz_free() вернуть блок heap (который обычно больше *pLen_out), когда он больше не нужен.

  **Форма вызова [`tdefl_write_image_to_png_file_in_memory_ex`](../../docs/core_catalog/bindings/archive.lm2#L8448):**

  ```lm2
  archive.miniz\tdefl_write_image_to_png_file_in_memory_ex(input_pImage input_w input_h input_num_chans input_pLen_out input_level input_flip)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Простая function записи PNG от Алекса Эванса, 2011. Выпущено в общественное достояние: https://gist.github.com/908299,. Дополнительный context: http://altdevblogaday.org/2011/04/06/a-smaller-jpg-encoder/.. На самом деле это модификация исходного кода Алекса, поэтому файлы PNG, сгенерированные этой function, проходят проверку pngcheck.

  </details>

  **Реализация C:** [miniz_tdef.c:1490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.c&lang=ru#line-1490)

  Источник: [miniz_tdef.c:1487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.c&lang=ru#line-1487) · [miniz_tdef.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.h&lang=ru#line-71) · [LMX adapter: archive.lm2:8431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8431)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_cb266e447308f882).

  <a id="reading-method-capi_cb266e447308f882"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.zipAlreadyThere`](../../docs/core_catalog/bindings/archive.lm2#L11180)

  Верните 0, если имя еще не находится в центральном каталоге, 1, если оно есть, -1, если центральный каталог недействителен, -2, если недостаточно memory, или ZIP_PARAMERROR, если файл NULL.

  **Форма вызова [`zipAlreadyThere`](../../docs/core_catalog/bindings/archive.lm2#L11180):**

  ```lm2
  archive.minizip\zipAlreadyThere(input_file input_name)
  ```

  **Реализация C:** [zip.c:470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=ru#line-470)

  Источник: [zip.c:467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=ru#line-467) · [zip.h:335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.h&lang=ru#line-335) · [LMX adapter: archive.lm2:11171](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11171)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_117b749d313fa3eb).

  <a id="reading-method-capi_117b749d313fa3eb"></a>

  [По теме: Как archive объединяет файлы и возвращает их при extraction](../read.html?doc=html/reading/archives.ru.md&lang=ru)

- [`archive.zipClose`](../../docs/core_catalog/bindings/archive.lm2#L11167)

  Закройте текущий файл в zip-файле, для файла, открытого с parameter raw=1 в zipOpenNewFileInZip2 uncompressed_size  и crc32 являются значениями для несжатого размера.

  **Форма вызова [`zipClose`](../../docs/core_catalog/bindings/archive.lm2#L11167):**

  ```lm2
  archive.minizip\zipClose(input_file input_global_comment)
  ```

  **Реализация C:** [zip.c:2107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=ru#line-2107)

  Источник: [zip.h:341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.h&lang=ru#line-341) · [LMX adapter: archive.lm2:11158](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11158) · [zip.h:347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.h&lang=ru#line-347) · [LMX adapter: archive.lm2:11158](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11158)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_b6ce2a1878178583).

  <a id="reading-method-capi_b6ce2a1878178583"></a>

  [По теме: Как archive объединяет файлы и возвращает их при extraction](../read.html?doc=html/reading/archives.ru.md&lang=ru)

- [`archive.zipCloseFileInZip`](../../docs/core_catalog/bindings/archive.lm2#L11605)

  Записать данные в zip-файл

  **Форма вызова [`zipCloseFileInZip`](../../docs/core_catalog/bindings/archive.lm2#L11605):**

  ```lm2
  archive.minizip\zipCloseFileInZip(input_file)
  ```

  **Реализация C:** [zip.c:1979](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=ru#line-1979)

  Источник: [zip.h:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.h&lang=ru#line-318) · [LMX adapter: archive.lm2:11599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11599) · [zip.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.h&lang=ru#line-322) · [LMX adapter: archive.lm2:11599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11599)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_ba5531c475088d1b).

  <a id="reading-method-capi_ba5531c475088d1b"></a>

  [По теме: Как archive объединяет файлы и возвращает их при extraction](../read.html?doc=html/reading/archives.ru.md&lang=ru)

- [`archive.zipCloseFileInZipRaw`](../../docs/core_catalog/bindings/archive.lm2#L11488)

  Закройте текущий файл в zip-файле

  **Форма вызова [`zipCloseFileInZipRaw`](../../docs/core_catalog/bindings/archive.lm2#L11488):**

  ```lm2
  archive.minizip\zipCloseFileInZipRaw(input_file input_uncompressed_size input_crc32)
  ```

  **Реализация C:** [zip.c:1729](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=ru#line-1729)

  Источник: [zip.h:323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.h&lang=ru#line-323) · [LMX adapter: archive.lm2:11479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11479) · [zip.h:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.h&lang=ru#line-327) · [LMX adapter: archive.lm2:11479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11479)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_33523d0cb3332d3e).

  <a id="reading-method-capi_33523d0cb3332d3e"></a>

  [По теме: Как archive объединяет файлы и возвращает их при extraction](../read.html?doc=html/reading/archives.ru.md&lang=ru)

- [`archive.zipCloseFileInZipRaw64`](../../docs/core_catalog/bindings/archive.lm2#L11153)

  **Форма вызова [`zipCloseFileInZipRaw64`](../../docs/core_catalog/bindings/archive.lm2#L11153):**

  ```lm2
  archive.minizip\zipCloseFileInZipRaw64(input_file input_uncompressed_size input_crc32)
  ```

  **Реализация C:** [zip.c:1733](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=ru#line-1733)

  Источник: [zip.h:331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.h&lang=ru#line-331) · [LMX adapter: archive.lm2:11143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11143)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_cbfb00ff16015f23).

  <a id="reading-method-capi_cbfb00ff16015f23"></a>

  [По теме: Как archive объединяет файлы и возвращает их при extraction](../read.html?doc=html/reading/archives.ru.md&lang=ru)

- [`archive.zipOpen`](../../docs/core_catalog/bindings/archive.lm2#L10697)

  **Форма вызова [`zipOpen`](../../docs/core_catalog/bindings/archive.lm2#L10697):**

  ```lm2
  archive.minizip\zipOpen(input_pathname input_append)
  ```

  **Реализация C:** [zip.c:1131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=ru#line-1131)

  Источник: [zip.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.h&lang=ru#line-117) · [LMX adapter: archive.lm2:10689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10689)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_1cd9d54730ac100a).

  <a id="reading-method-capi_1cd9d54730ac100a"></a>

  [По теме: Как archive объединяет файлы и возвращает их при extraction](../read.html?doc=html/reading/archives.ru.md&lang=ru)

- [`archive.zipOpen2`](../../docs/core_catalog/bindings/archive.lm2#L10718)

  Примечание. В zip-файле нет function удаления. Если вы хотите удалить файл в zip-файл, вы должны открыть zip-файл и создать другой. Конечно, вы можете использовать чтение и запись RAW, чтобы скопировать файл, который вы не хотели удалять.

  **Форма вызова [`zipOpen2`](../../docs/core_catalog/bindings/archive.lm2#L10718):**

  ```lm2
  archive.minizip\zipOpen2(input_pathname input_append input_globalcomment input_pzlib_filefunc_def)
  ```

  **Реализация C:** [zip.c:1104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=ru#line-1104)

  Источник: [zip.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.h&lang=ru#line-133) · [LMX adapter: archive.lm2:10702](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10702) · [zip.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.h&lang=ru#line-138) · [LMX adapter: archive.lm2:10702](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10702)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_e6d33797337cf63e).

  <a id="reading-method-capi_e6d33797337cf63e"></a>

  [По теме: Как archive объединяет файлы и возвращает их при extraction](../read.html?doc=html/reading/archives.ru.md&lang=ru)

- [`archive.zipOpen2_64`](../../docs/core_catalog/bindings/archive.lm2#L10787)

  **Форма вызова [`zipOpen2_64`](../../docs/core_catalog/bindings/archive.lm2#L10787):**

  ```lm2
  archive.minizip\zipOpen2_64(input_pathname input_append input_globalcomment input_pzlib_filefunc_def)
  ```

  **Реализация C:** [zip.c:1115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=ru#line-1115)

  Источник: [zip.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.h&lang=ru#line-143) · [LMX adapter: archive.lm2:10772](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10772)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_178e1f0e96ece663).

  <a id="reading-method-capi_178e1f0e96ece663"></a>

  [По теме: Как archive объединяет файлы и возвращает их при extraction](../read.html?doc=html/reading/archives.ru.md&lang=ru)

- [`archive.zipOpen3`](../../docs/core_catalog/bindings/archive.lm2#L10767)

  **Форма вызова [`zipOpen3`](../../docs/core_catalog/bindings/archive.lm2#L10767):**

  ```lm2
  archive.minizip\zipOpen3(input_pathname input_append input_globalcomment input_pzlib_filefunc64_32_def)
  ```

  **Реализация C:** [zip.c:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=ru#line-1030)

  Источник: [zip.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.h&lang=ru#line-148) · [LMX adapter: archive.lm2:10752](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10752)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_f83ead02103c95db).

  <a id="reading-method-capi_f83ead02103c95db"></a>

  [По теме: Как archive объединяет файлы и возвращает их при extraction](../read.html?doc=html/reading/archives.ru.md&lang=ru)

- [`archive.zipOpen64`](../../docs/core_catalog/bindings/archive.lm2#L10747)

  **Форма вызова [`zipOpen64`](../../docs/core_catalog/bindings/archive.lm2#L10747):**

  ```lm2
  archive.minizip\zipOpen64(input_pathname input_append)
  ```

  **Реализация C:** [zip.c:1135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=ru#line-1135)

  Источник: [zip.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.h&lang=ru#line-118) · [LMX adapter: archive.lm2:10738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10738)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_88278fe620d004fc).

  <a id="reading-method-capi_88278fe620d004fc"></a>

  [По теме: Как archive объединяет файлы и возвращает их при extraction](../read.html?doc=html/reading/archives.ru.md&lang=ru)

- [`archive.zipRemoveExtraInfoBlock`](../../docs/core_catalog/bindings/archive.lm2#L10817)

  Закройте zip-файл

  **Форма вызова [`zipRemoveExtraInfoBlock`](../../docs/core_catalog/bindings/archive.lm2#L10817):**

  ```lm2
  archive.minizip\zipRemoveExtraInfoBlock(input_pData input_dataLen input_sHeader)
  ```

  **Реализация C:** [zip.c:2177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=ru#line-2177)

  Источник: [zip.h:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.h&lang=ru#line-349) · [LMX adapter: archive.lm2:10807](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10807) · [zip.h:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.h&lang=ru#line-354) · [LMX adapter: archive.lm2:10807](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10807)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_23b4d34b529f338e).

  <a id="reading-method-capi_23b4d34b529f338e"></a>

  [По теме: Как archive объединяет файлы и возвращает их при extraction](../read.html?doc=html/reading/archives.ru.md&lang=ru)

[Все группы операторов](../operators.ru.md) · [Архивы и сжатие](archive.ru.md)
