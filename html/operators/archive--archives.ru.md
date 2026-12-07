# Архивные записи и файлы

Архивные записи и файлы — библиотеки LZ4, LZMA SDK, microtar, miniz, MiniZip, zip и zlib.

[Все группы операторов](../operators.ru.md) · [Архивы и сжатие](archive.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `archive`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| zip | [Справка](../../docs/core_catalog/bindings/archives_kuba_zip.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/archive.lm2#L189) | Создание, чтение и дополнение ZIP-архивов через дескриптор архива и явно открытую текущую запись. |
| LZMA SDK | [Справка](../../docs/core_catalog/bindings/archives_lzma_sdk.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/archive.lm2#L2748) | Кодирование LZMA/LZMA2, архивные операции и контрольные суммы. |
| zlib | [Справка](../../docs/core_catalog/bindings/base_zlib.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/archive.lm2#L9878) | Сжатие DEFLATE/zlib, контрольные суммы и потоковое состояние. |
| LZ4 | [Справка](../../docs/core_catalog/bindings/systems_lz4.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/archive.lm2#L838) | Быстрое сжатие блоков без потерь. |
| microtar | [Справка](../../docs/core_catalog/bindings/systems_microtar.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/archive.lm2#L6589) | Компактное чтение и запись TAR с явно заданными функциями read, write, seek и close. |
| miniz | [Справка](../../docs/core_catalog/bindings/systems_miniz.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/archive.lm2#L6768) | Deflate, zlib-совместимое сжатие, ZIP и самостоятельные операции контрольных сумм. |
| MiniZip | [Справка](../../docs/core_catalog/bindings/xlsxio_minizip.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/archive.lm2#L8789) | Чтение и запись ZIP-архивов и поиск записей по имени. |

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

- [`archive\mtar_find`](../../docs/core_catalog/bindings/archive.lm2#L6637)

  **Форма вызова:**

  ```lm2
  archive\microtar\mtar_find(tar := input_tar; name := input_name; h := input_h)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [microtar.h:71](https://github.com/rxi/microtar/blob/956791770defa4d06696b30db276e88a09ad3538/src/microtar.h#L71)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_microtar.ru.md#method-capi_11a12f4594220cea).

- [`archive\mtar_next`](../../docs/core_catalog/bindings/archive.lm2#L6735)

  **Форма вызова:**

  ```lm2
  archive\microtar\mtar_next(tar := input_tar)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [microtar.h:70](https://github.com/rxi/microtar/blob/956791770defa4d06696b30db276e88a09ad3538/src/microtar.h#L70)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_microtar.ru.md#method-capi_d1ae9b003cb45e02).

- [`archive\mtar_read_data`](../../docs/core_catalog/bindings/archive.lm2#L6691)

  **Форма вызова:**

  ```lm2
  archive\microtar\mtar_read_data(tar := input_tar; ptr := input_ptr; size := input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [microtar.h:73](https://github.com/rxi/microtar/blob/956791770defa4d06696b30db276e88a09ad3538/src/microtar.h#L73)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_microtar.ru.md#method-capi_423c7d59fa1ed388).

- [`archive\mtar_read_header`](../../docs/core_catalog/bindings/archive.lm2#L6703)

  **Форма вызова:**

  ```lm2
  archive\microtar\mtar_read_header(tar := input_tar; h := input_h)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [microtar.h:72](https://github.com/rxi/microtar/blob/956791770defa4d06696b30db276e88a09ad3538/src/microtar.h#L72)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_microtar.ru.md#method-capi_77ed8f2eca2347c3).

- [`archive\mtar_write_data`](../../docs/core_catalog/bindings/archive.lm2#L6677)

  **Форма вызова:**

  ```lm2
  archive\microtar\mtar_write_data(tar := input_tar; data := input_data; size := input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [microtar.h:78](https://github.com/rxi/microtar/blob/956791770defa4d06696b30db276e88a09ad3538/src/microtar.h#L78)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_microtar.ru.md#method-capi_a77791e16179c5fb).

- [`archive\mtar_write_dir_header`](../../docs/core_catalog/bindings/archive.lm2#L6609)

  **Форма вызова:**

  ```lm2
  archive\microtar\mtar_write_dir_header(tar := input_tar; name := input_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [microtar.h:77](https://github.com/rxi/microtar/blob/956791770defa4d06696b30db276e88a09ad3538/src/microtar.h#L77)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_microtar.ru.md#method-capi_5d1c70396ff66794).

- [`archive\mtar_write_file_header`](../../docs/core_catalog/bindings/archive.lm2#L6651)

  **Форма вызова:**

  ```lm2
  archive\microtar\mtar_write_file_header(tar := input_tar; name := input_name; size := input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [microtar.h:76](https://github.com/rxi/microtar/blob/956791770defa4d06696b30db276e88a09ad3538/src/microtar.h#L76)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_microtar.ru.md#method-capi_b20585f4eb9815a5).

- [`archive\mtar_write_header`](../../docs/core_catalog/bindings/archive.lm2#L6663)

  **Форма вызова:**

  ```lm2
  archive\microtar\mtar_write_header(tar := input_tar; h := input_h)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [microtar.h:75](https://github.com/rxi/microtar/blob/956791770defa4d06696b30db276e88a09ad3538/src/microtar.h#L75)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_microtar.ru.md#method-capi_6d312216e6c118e2).

- [`archive\mz_zip_reader_extract_file_iter_new`](../../docs/core_catalog/bindings/archive.lm2#L7466)

  **Форма вызова:**

  ```lm2
  archive\miniz\mz_zip_reader_extract_file_iter_new(pZip := input_pZip; pFilename := input_pFilename; flags := input_flags)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniz_zip.h:313](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L313)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_0a7e6b12cbd734fc).

- [`archive\mz_zip_reader_extract_file_to_callback`](../../docs/core_catalog/bindings/archive.lm2#L7718)

  **Форма вызова:**

  ```lm2
  archive\miniz\mz_zip_reader_extract_file_to_callback(pZip := input_pZip; pFilename := input_pFilename; pCallback := input_pCallback; pOpaque := input_pOpaque; flags := input_flags)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniz_zip.h:309](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L309)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_3c403419bfe8ba2d).

- [`archive\mz_zip_reader_extract_file_to_cfile`](../../docs/core_catalog/bindings/archive.lm2#L7528)

  **Форма вызова:**

  ```lm2
  archive\miniz\mz_zip_reader_extract_file_to_cfile(pZip := input_pZip; pArchive_filename := input_pArchive_filename; pFile := input_pFile; flags := input_flags)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniz_zip.h:325](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L325)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_274a0399d14e2618).

- [`archive\mz_zip_reader_extract_file_to_file`](../../docs/core_catalog/bindings/archive.lm2#L7622)

  **Форма вызова:**

  ```lm2
  archive\miniz\mz_zip_reader_extract_file_to_file(pZip := input_pZip; pArchive_filename := input_pArchive_filename; pDst_filename := input_pDst_filename; flags := input_flags)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniz_zip.h:321](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L321)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_d0ba2680377fa30b).

- [`archive\mz_zip_reader_extract_file_to_heap`](../../docs/core_catalog/bindings/archive.lm2#L7512)

  **Форма вызова:**

  ```lm2
  archive\miniz\mz_zip_reader_extract_file_to_heap(pZip := input_pZip; pFilename := input_pFilename; pSize := input_pSize; flags := input_flags)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniz_zip.h:305](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L305)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_256f055ca4bbe4ac).

- [`archive\mz_zip_reader_extract_file_to_mem`](../../docs/core_catalog/bindings/archive.lm2#L7787)

  **Форма вызова:**

  ```lm2
  archive\miniz\mz_zip_reader_extract_file_to_mem(pZip := input_pZip; pFilename := input_pFilename; pBuf := input_pBuf; buf_size := input_buf_size; flags := input_flags)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniz_zip.h:299](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L299)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_d66a0a92147ec435).

- [`archive\mz_zip_reader_extract_file_to_mem_no_alloc`](../../docs/core_catalog/bindings/archive.lm2#L7568)

  **Форма вызова:**

  ```lm2
  archive\miniz\mz_zip_reader_extract_file_to_mem_no_alloc(pZip := input_pZip; pFilename := input_pFilename; pBuf := input_pBuf; buf_size := input_buf_size; flags := input_flags; pUser_read_buf := input_pUser_read_buf; user_read_buf_size := input_user_read_buf_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniz_zip.h:295](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L295)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_8bfd2ca7927e2929).

- [`archive\mz_zip_reader_extract_iter_free`](../../docs/core_catalog/bindings/archive.lm2#L8518)

  **Форма вызова:**

  ```lm2
  archive\miniz\mz_zip_reader_extract_iter_free(pState := input_pState)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniz_zip.h:315](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L315)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_1e1886203588749f).

- [`archive\mz_zip_reader_extract_iter_new`](../../docs/core_catalog/bindings/archive.lm2#L8023)

  Итерационное извлечение файла

  **Форма вызова:**

  ```lm2
  archive\miniz\mz_zip_reader_extract_iter_new(pZip := input_pZip; file_index := input_file_index; flags := input_flags)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniz_zip.h:311](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L311) · [miniz_zip.h:312](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L312)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_787cc5e02ce1c355).

- [`archive\mz_zip_reader_extract_iter_read`](../../docs/core_catalog/bindings/archive.lm2#L8252)

  **Форма вызова:**

  ```lm2
  archive\miniz\mz_zip_reader_extract_iter_read(pState := input_pState; pvBuf := input_pvBuf; buf_size := input_buf_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniz_zip.h:314](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L314)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_0ea483ef97211220).

- [`archive\mz_zip_reader_extract_to_callback`](../../docs/core_catalog/bindings/archive.lm2#L7993)

  Извлекает архивный файл, используя callback для вывода данных файла.

  **Форма вызова:**

  ```lm2
  archive\miniz\mz_zip_reader_extract_to_callback(pZip := input_pZip; file_index := input_file_index; pCallback := input_pCallback; pOpaque := input_pOpaque; flags := input_flags)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniz_zip.h:307](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L307) · [miniz_zip.h:308](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L308)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_a70757ed9760c2f4).

- [`archive\mz_zip_reader_extract_to_cfile`](../../docs/core_catalog/bindings/archive.lm2#L8082)

  Извлекает архивный файл, начиная с текущей позиции в целевом stream FILE.

  **Форма вызова:**

  ```lm2
  archive\miniz\mz_zip_reader_extract_to_cfile(pZip := input_pZip; file_index := input_file_index; File := input_File; flags := input_flags)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniz_zip.h:323](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L323) · [miniz_zip.h:324](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L324)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_c50dc4a3c9cd1dc9).

- [`archive\mz_zip_reader_extract_to_file`](../../docs/core_catalog/bindings/archive.lm2#L7974)

  Эта function извлекает только файлы, а не record каталога архива.

  **Форма вызова:**

  ```lm2
  archive\miniz\mz_zip_reader_extract_to_file(pZip := input_pZip; file_index := input_file_index; pDst_filename := input_pDst_filename; flags := input_flags)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniz_zip.h:319](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L319) · [miniz_zip.h:320](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L320)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_1ef9142980cb1ef6).

- [`archive\mz_zip_reader_extract_to_heap`](../../docs/core_catalog/bindings/archive.lm2#L8132)

  Возвращает NULL и устанавливает последнюю ошибку в случае сбоя.

  **Форма вызова:**

  ```lm2
  archive\miniz\mz_zip_reader_extract_to_heap(pZip := input_pZip; file_index := input_file_index; pSize := input_pSize; flags := input_flags)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniz_zip.h:303](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L303) · [miniz_zip.h:304](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L304)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_b6d82fc62d83f0ad).

- [`archive\mz_zip_reader_extract_to_mem`](../../docs/core_catalog/bindings/archive.lm2#L8042)

  Извлекает архивный файл в buffer memory.

  **Форма вызова:**

  ```lm2
  archive\miniz\mz_zip_reader_extract_to_mem(pZip := input_pZip; file_index := input_file_index; pBuf := input_pBuf; buf_size := input_buf_size; flags := input_flags)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniz_zip.h:297](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L297) · [miniz_zip.h:298](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L298)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_5f7cff571d993140).

- [`archive\mz_zip_reader_extract_to_mem_no_alloc`](../../docs/core_catalog/bindings/archive.lm2#L8065)

  В stack должно быть как минимум достаточно места для хранения состояния инфлятора (~34 КБ или около того).

  **Форма вызова:**

  ```lm2
  archive\miniz\mz_zip_reader_extract_to_mem_no_alloc(pZip := input_pZip; file_index := input_file_index; pBuf := input_pBuf; buf_size := input_buf_size; flags := input_flags; pUser_read_buf := input_pUser_read_buf; user_read_buf_size := input_user_read_buf_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniz_zip.h:293](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L293) · [miniz_zip.h:294](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L294)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_4557f8f117573eef).

- [`archive\mz_zip_writer_add_cfile`](../../docs/core_catalog/bindings/archive.lm2#L7751)

  Аналогично mz_zip_writer_add_file(), за исключением того, что данные файла считываются из указанного stream FILE.

  **Форма вызова:**

  ```lm2
  archive\miniz\mz_zip_writer_add_cfile(pZip := input_pZip; pArchive_name := input_pArchive_name; pSrc_file := input_pSrc_file; max_size := input_max_size; pFile_time := input_pFile_time; pComment := input_pComment; comment_size := input_comment_size; level_and_flags := input_level_and_flags; user_extra_data_local := input_user_extra_data_local; user_extra_data_local_len := input_user_extra_data_local_len; user_extra_data_central := input_user_extra_data_central; user_extra_data_central_len := input_user_extra_data_central_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniz_zip.h:408](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L408) · [miniz_zip.h:409](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L409)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_4b395dcb01a81447).

- [`archive\mz_zip_writer_add_file`](../../docs/core_catalog/bindings/archive.lm2#L7590)

  level_and_flags — уровень сжатия (0-10, см. MZ_BEST_SPEED, MZ_BEST_COMPRESSION, etc.) логически OR с нулевым или более mz_zip_flags или просто установленным на MZ_DEFAULT_COMPRESSION.

  **Форма вызова:**

  ```lm2
  archive\miniz\mz_zip_writer_add_file(pZip := input_pZip; pArchive_name := input_pArchive_name; pSrc_filename := input_pSrc_filename; pComment := input_pComment; comment_size := input_comment_size; level_and_flags := input_level_and_flags)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniz_zip.h:405](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L405) · [miniz_zip.h:406](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L406)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_9c7988bc4af24edd).

- [`archive\mz_zip_writer_add_from_zip_reader`](../../docs/core_catalog/bindings/archive.lm2#L8193)

  Эта function полностью клонирует сжатые данные исходного файла (без повторного сжатия), а также его полное имя файла, дополнительные данные (она может добавлять или изменять field дополнительных данных локального заголовка zip64) и необязательный descriptor, следующий за сжатыми данными.

  **Форма вызова:**

  ```lm2
  archive\miniz\mz_zip_writer_add_from_zip_reader(pZip := input_pZip; pSource_zip := input_pSource_zip; src_file_index := input_src_file_index)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniz_zip.c:4043](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.c#L4043) · [miniz_zip.h:415](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L415)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_f8f87816cfd0bfa6).

- [`archive\mz_zip_writer_add_mem`](../../docs/core_catalog/bindings/archive.lm2#L7807)

  level_and_flags — уровень сжатия (0-10, см. MZ_BEST_SPEED, MZ_BEST_COMPRESSION, etc.) логически OR с нулевым или более mz_zip_flags или просто установленным на MZ_DEFAULT_COMPRESSION.

  **Форма вызова:**

  ```lm2
  archive\miniz\mz_zip_writer_add_mem(pZip := input_pZip; pArchive_name := input_pArchive_name; pBuf := input_pBuf; buf_size := input_buf_size; level_and_flags := input_level_and_flags)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniz_zip.c:3080](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.c#L3080) · [miniz_zip.h:385](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L385)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_ad54bcfb5a8e1925).

- [`archive\mz_zip_writer_add_mem_ex`](../../docs/core_catalog/bindings/archive.lm2#L7665)

  uncomp_size/uncomp_crc32 ar используется только в том случае, если указан flag MZ_ZIP_FLAG_COMPRESSED_DATA.

  **Форма вызова:**

  ```lm2
  archive\miniz\mz_zip_writer_add_mem_ex(pZip := input_pZip; pArchive_name := input_pArchive_name; pBuf := input_pBuf; buf_size := input_buf_size; pComment := input_pComment; comment_size := input_comment_size; level_and_flags := input_level_and_flags; uncomp_size := input_uncomp_size; uncomp_crc32 := input_uncomp_crc32)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniz_zip.h:389](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L389) · [miniz_zip.h:390](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L390)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_ef1b429c0f61b7f1).

- [`archive\mz_zip_writer_add_mem_ex_v2`](../../docs/core_catalog/bindings/archive.lm2#L7843)

  **Форма вызова:**

  ```lm2
  archive\miniz\mz_zip_writer_add_mem_ex_v2(pZip := input_pZip; pArchive_name := input_pArchive_name; pBuf := input_pBuf; buf_size := input_buf_size; pComment := input_pComment; comment_size := input_comment_size; level_and_flags := input_level_and_flags; uncomp_size := input_uncomp_size; uncomp_crc32 := input_uncomp_crc32; last_modified := input_last_modified; user_extra_data_local := input_user_extra_data_local; user_extra_data_local_len := input_user_extra_data_local_len; user_extra_data_central := input_user_extra_data_central; user_extra_data_central_len := input_user_extra_data_central_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniz_zip.h:393](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L393)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_c56c3269c554a3e3).

- [`archive\mz_zip_writer_add_read_buf_callback`](../../docs/core_catalog/bindings/archive.lm2#L7700)

  Данные файла передаются через callback чтения. Пользователь mz_zip_writer_add_(c)file для непосредственного добавления файла.

  **Форма вызова:**

  ```lm2
  archive\miniz\mz_zip_writer_add_read_buf_callback(pZip := input_pZip; pArchive_name := input_pArchive_name; read_callback := input_read_callback; callback_opaque := input_callback_opaque; max_size := input_max_size; pFile_time := input_pFile_time; pComment := input_pComment; comment_size := input_comment_size; level_and_flags := input_level_and_flags; user_extra_data_local := input_user_extra_data_local; user_extra_data_local_len := input_user_extra_data_local_len; user_extra_data_central := input_user_extra_data_central; user_extra_data_central_len := input_user_extra_data_central_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniz_zip.h:398](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L398) · [miniz_zip.h:399](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L399)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_dc9aa06dd54011f6).

- [`archive\unzCloseCurrentFile`](../../docs/core_catalog/bindings/archive.lm2#L8871)

  То же, что и unzOpenCurrentFile, но открыть файл для чтения в необработанном виде (не распаковать). Если method raw==1 получит method сжатия, *level получит уровень сжатия. Примечание: вы можете установить parameter уровня как NULL (если вам не нужен известный уровень, но вы CANNOT установите parameter method как NULL

  **Форма вызова:**

  ```lm2
  archive\minizip\unzCloseCurrentFile(file := input_file)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [unzip.c:1863](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.c#L1863) · [unzip.h:369](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L369)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_060bf366faa7d41b).

- [`archive\unzOpenCurrentFile`](../../docs/core_catalog/bindings/archive.lm2#L8890)

  для чтения содержимого текущего zip-файла вы можете открыть его, прочитать из него данные и закрыть (вы можете закрыть его перед чтением всего файла)

  **Форма вызова:**

  ```lm2
  archive\minizip\unzOpenCurrentFile(file := input_file)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [unzip.h:333](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L333) · [unzip.h:337](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L337)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_92019bb2d44087d9).

- [`archive\unzOpenCurrentFile2`](../../docs/core_catalog/bindings/archive.lm2#L9327)

  Открыть для чтения данных текущий файл в zip-архиве. пароль — это зашифрованный пароль. Если ошибок нет, return value — UNZ_OK.

  **Форма вызова:**

  ```lm2
  archive\minizip\unzOpenCurrentFile2(file := input_file; method := input_method; level := input_level; raw := input_raw)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [unzip.h:345](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L345) · [unzip.h:351](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L351)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_4bb39c54ace803a6).

- [`archive\unzOpenCurrentFile3`](../../docs/core_catalog/bindings/archive.lm2#L9348)

  То же, что и unzOpenCurrentFile, но открыть файл для чтения в необработанном виде (не распаковать). Если method raw==1 получит method сжатия, *level получит уровень сжатия. Примечание: вы можете установить parameter уровня как NULL (если вам не нужен известный уровень, но вы CANNOT установите parameter method как NULL

  **Форма вызова:**

  ```lm2
  archive\minizip\unzOpenCurrentFile3(file := input_file; method := input_method; level := input_level; raw := input_raw; password := input_password)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [unzip.c:1336](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.c#L1336) · [unzip.h:355](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L355)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_783ed20d27140428).

- [`archive\unzOpenCurrentFilePassword`](../../docs/core_catalog/bindings/archive.lm2#L9116)

  Открыть для чтения данных текущий файл в zip-архиве. Если ошибок нет, return value — UNZ_OK.

  **Форма вызова:**

  ```lm2
  archive\minizip\unzOpenCurrentFilePassword(file := input_file; password := input_password)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [unzip.h:338](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L338) · [unzip.h:343](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L343)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_ef97593434351b20).

- [`archive\unzReadCurrentFile`](../../docs/core_catalog/bindings/archive.lm2#L9182)

  Закройте файл в zip-архиве, открытый с помощью unzOpenCurrentFile. Верните UNZ_CRCERROR, если весь файл был прочитан, но CRC не подходит.

  **Форма вызова:**

  ```lm2
  archive\minizip\unzReadCurrentFile(file := input_file; buf := input_buf; len := input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [unzip.c:1539](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.c#L1539) · [unzip.h:380](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L380)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_09af489c1808d665).

- [`archive\zipOpenNewFileInZip`](../../docs/core_catalog/bindings/archive.lm2#L9501)

  **Форма вызова:**

  ```lm2
  archive\minizip\zipOpenNewFileInZip(file := input_file; filename := input_filename; zipfi := input_zipfi; extrafield_local := input_extrafield_local; size_extrafield_local := input_size_extrafield_local; extrafield_global := input_extrafield_global; size_extrafield_global := input_size_extrafield_global; comment := input_comment; method := input_method; level := input_level)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [zip.h:153](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L153)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_7a03b01b20c55bee).

- [`archive\zipOpenNewFileInZip2`](../../docs/core_catalog/bindings/archive.lm2#L9660)

  Откройте файл в ZIP для записи. zipfi содержат дополнительную информацию, если extrafield_local!=NULL и size_extrafield_local>0, extrafield_local содержит данные дополнительных полей для локального заголовка, если extrafield_global!=NULL и size_extrafield_global>0, extrafield_global содержит данные дополнительных полей для глобального заголовка size_extrafield_local и size_extrafield_global ограничены 65535 по format или меньше, в зависимости от наличия подполей Zip64 - size_extrafield_local необходимо оставить место для 20-байтового подполя Zip64, если zip64 истинно, и size_extrafield_global необходимо оставить место для байтового подполя 12 - 28 Zip64 на случай, если offset или длина превышает 2^32-1 if comment != NULL, комментарий содержит method string комментария, содержащий method сжатия (0 для хранилища, Уровень Z_DEFLATED для дефляции) содержит уровень сжатия (может быть Z_DEFAULT_COMPRESSION). Для zip64 устанавливается значение 1, если в заголовок локального файла необходимо добавить блок расширенной информации zip64. это должен быть '1', если несжатый размер >= 0xffffffff.

  **Форма вызова:**

  ```lm2
  archive\minizip\zipOpenNewFileInZip2(file := input_file; filename := input_filename; zipfi := input_zipfi; extrafield_local := input_extrafield_local; size_extrafield_local := input_size_extrafield_local; extrafield_global := input_extrafield_global; size_extrafield_global := input_size_extrafield_global; comment := input_comment; method := input_method; level := input_level; raw := input_raw)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [zip.h:176](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L176) · [zip.h:198](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L198)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_84de1cc0699c54b6).

- [`archive\zipOpenNewFileInZip2_64`](../../docs/core_catalog/bindings/archive.lm2#L9533)

  **Форма вызова:**

  ```lm2
  archive\minizip\zipOpenNewFileInZip2_64(file := input_file; filename := input_filename; zipfi := input_zipfi; extrafield_local := input_extrafield_local; size_extrafield_local := input_size_extrafield_local; extrafield_global := input_extrafield_global; size_extrafield_global := input_size_extrafield_global; comment := input_comment; method := input_method; level := input_level; raw := input_raw; zip64 := input_zip64)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [zip.h:211](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L211)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_5075e2554c4099b3).

- [`archive\zipOpenNewFileInZip3`](../../docs/core_catalog/bindings/archive.lm2#L9431)

  То же, что и zipOpenNewFileInZip, за исключением того, что если raw=1, мы записываем необработанный файл.

  **Форма вызова:**

  ```lm2
  archive\minizip\zipOpenNewFileInZip3(file := input_file; filename := input_filename; zipfi := input_zipfi; extrafield_local := input_extrafield_local; size_extrafield_local := input_size_extrafield_local; extrafield_global := input_extrafield_global; size_extrafield_global := input_size_extrafield_global; comment := input_comment; method := input_method; level := input_level; raw := input_raw; windowBits := input_windowBits; memLevel := input_memLevel; strategy := input_strategy; password := input_password; crcForCrypting := input_crcForCrypting)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [zip.h:223](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L223) · [zip.h:227](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L227)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_0a60ca66d565f827).

- [`archive\zipOpenNewFileInZip3_64`](../../docs/core_catalog/bindings/archive.lm2#L9473)

  **Форма вызова:**

  ```lm2
  archive\minizip\zipOpenNewFileInZip3_64(file := input_file; filename := input_filename; zipfi := input_zipfi; extrafield_local := input_extrafield_local; size_extrafield_local := input_size_extrafield_local; extrafield_global := input_extrafield_global; size_extrafield_global := input_size_extrafield_global; comment := input_comment; method := input_method; level := input_level; raw := input_raw; windowBits := input_windowBits; memLevel := input_memLevel; strategy := input_strategy; password := input_password; crcForCrypting := input_crcForCrypting; zip64 := input_zip64)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [zip.h:244](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L244)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_7534e31f1393b419).

- [`archive\zipOpenNewFileInZip4`](../../docs/core_catalog/bindings/archive.lm2#L9578)

  То же, что zipOpenNewFileInZip2, за исключением windowBits,memLevel,,strategy: см. стратегию parameter в deflateInit2.

  **Форма вызова:**

  ```lm2
  archive\minizip\zipOpenNewFileInZip4(file := input_file; filename := input_filename; zipfi := input_zipfi; extrafield_local := input_extrafield_local; size_extrafield_local := input_size_extrafield_local; extrafield_global := input_extrafield_global; size_extrafield_global := input_size_extrafield_global; comment := input_comment; method := input_method; level := input_level; raw := input_raw; windowBits := input_windowBits; memLevel := input_memLevel; strategy := input_strategy; password := input_password; crcForCrypting := input_crcForCrypting; versionMadeBy := input_versionMadeBy; flagBase := input_flagBase)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [zip.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L262) · [zip.h:269](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L269)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_1a19b90f198dc304).

- [`archive\zipOpenNewFileInZip4_64`](../../docs/core_catalog/bindings/archive.lm2#L9626)

  Примечание. При записи RAW расширенную информацию ZIP64 в extrafield_local и extrafield_global необходимо удалить перед вызовом этой function, это можно сделать с помощью zipRemoveExtraInfoBlock.

  **Форма вызова:**

  ```lm2
  archive\minizip\zipOpenNewFileInZip4_64(file := input_file; filename := input_filename; zipfi := input_zipfi; extrafield_local := input_extrafield_local; size_extrafield_local := input_size_extrafield_local; extrafield_global := input_extrafield_global; size_extrafield_global := input_size_extrafield_global; comment := input_comment; method := input_method; level := input_level; raw := input_raw; windowBits := input_windowBits; memLevel := input_memLevel; strategy := input_strategy; password := input_password; crcForCrypting := input_crcForCrypting; versionMadeBy := input_versionMadeBy; flagBase := input_flagBase; zip64 := input_zip64)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [zip.c:1267](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.c#L1267) · [zip.h:289](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L289)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_3ef6beb11dd92c2a).

- [`archive\zipOpenNewFileInZip64`](../../docs/core_catalog/bindings/archive.lm2#L9689)

  **Форма вызова:**

  ```lm2
  archive\minizip\zipOpenNewFileInZip64(file := input_file; filename := input_filename; zipfi := input_zipfi; extrafield_local := input_extrafield_local; size_extrafield_local := input_size_extrafield_local; extrafield_global := input_extrafield_global; size_extrafield_global := input_size_extrafield_global; comment := input_comment; method := input_method; level := input_level; zip64 := input_zip64)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [zip.h:164](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L164)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_780c5fa16b887faa).

- [`archive\zip_entry_close`](../../docs/core_catalog/bindings/archive.lm2#L268)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT; во включённом miniz сохранены уведомления MIT и Unlicense. Пример не запускался (NOT_RUN). Условия запуска: Имена файлов или архива и режим командной строки задаются аргументами.

  Источник: [zip.h:280](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L280) · [zip.h:287](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L287)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_kuba_zip.ru.md#method-capi_a9d9a36d16d6e7df).

- [`archive\zip_entry_extract`](../../docs/core_catalog/bindings/archive.lm2#L601)

  Извлекает текущую запись zip с помощью callback (on_extract).

  **Результат:** код возврата — 0 в случае успеха, отрицательное число (< 0) в случае ошибки.

  **Форма вызова:**

  ```lm2
  archive\kuba_zip\zip_entry_extract(zip := input_zip; on_extract := input_on_extract; arg := input_arg)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [zip.h:487](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L487) · [zip.h:498](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L498)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_kuba_zip.ru.md#method-capi_2c6db1713f7cb10c).

- [`archive\zip_entry_fread`](../../docs/core_catalog/bindings/archive.lm2#L576)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT; во включённом miniz сохранены уведомления MIT и Unlicense. Пример не запускался (NOT_RUN). Условия запуска: Имена файлов или архива и режим командной строки задаются аргументами.

  Источник: [zip.h:477](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L477) · [zip.h:485](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L485)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_kuba_zip.ru.md#method-capi_a5c7a6280c53f37b).

- [`archive\zip_entry_fwrite`](../../docs/core_catalog/bindings/archive.lm2#L584)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT; во включённом miniz сохранены уведомления MIT и Unlicense. Пример не запускался (NOT_RUN). Условия запуска: Имена файлов или архива и режим командной строки задаются аргументами.

  Источник: [zip.h:404](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L404) · [zip.h:412](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L412)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_kuba_zip.ru.md#method-capi_53802a76bc6d0a84).

- [`archive\zip_entry_noallocread`](../../docs/core_catalog/bindings/archive.lm2#L650)

  Извлекает текущую запись zip в buffer memory, не выделяя memory.

  **Результат:** код возврата — количество byte, фактически прочитанных в случае успеха.
  В противном случае отрицательное число (< 0) в случае ошибки (например, размер буфера недостаточно велик).

  **Форма вызова:**

  ```lm2
  archive\kuba_zip\zip_entry_noallocread(zip := input_zip; buf := input_buf; bufsize := input_bufsize)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [zip.h:436](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L436) · [zip.h:453](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L453)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_kuba_zip.ru.md#method-capi_2f6646e260c16e97).

- [`archive\zip_entry_noallocreadwithoffset`](../../docs/core_catalog/bindings/archive.lm2#L723)

  Извлекает часть текущей записи zip в buffer memory, не выделяя memory для buffer.

  **Результат:** код возврата — количество byte, фактически прочитанных в случае успеха.
  В противном случае отрицательное число (< 0) в случае ошибки (например, offset слишком велико).

  **Форма вызова:**

  ```lm2
  archive\kuba_zip\zip_entry_noallocreadwithoffset(zip := input_zip; offset := input_offset; size := input_size; buf := input_buf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [zip.h:456](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L456) · [zip.h:472](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L472)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_kuba_zip.ru.md#method-capi_365c13157eb57695).

- [`archive\zip_entry_open`](../../docs/core_catalog/bindings/archive.lm2#L555)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT; во включённом miniz сохранены уведомления MIT и Unlicense. Пример не запускался (NOT_RUN). Условия запуска: Имена файлов или архива и режим командной строки задаются аргументами.

  Источник: [zip.h:238](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L238) · [zip.h:250](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L250)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_kuba_zip.ru.md#method-capi_6b944e7fb95e80e3).

- [`archive\zip_entry_openbyindex`](../../docs/core_catalog/bindings/archive.lm2#L704)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT; во включённом miniz сохранены уведомления MIT и Unlicense. Пример не запускался (NOT_RUN). Условия запуска: Имена файлов или архива и режим командной строки задаются аргументами.

  Источник: [zip.h:267](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L267) · [zip.h:278](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L278)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_kuba_zip.ru.md#method-capi_2395e31527190e2f).

- [`archive\zip_entry_opencasesensitive`](../../docs/core_catalog/bindings/archive.lm2#L563)

  Открывает запись по имени в zip-архиве.

  **Результат:** код возврата — 0 в случае успеха, отрицательное число (< 0) в случае ошибки.

  **Форма вызова:**

  ```lm2
  archive\kuba_zip\zip_entry_opencasesensitive(zip := input_zip; entryname := input_entryname)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [zip.h:252](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L252) · [zip.h:264](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L264)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_kuba_zip.ru.md#method-capi_b9101252565df1f9).

- [`archive\zip_entry_read`](../../docs/core_catalog/bindings/archive.lm2#L681)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT; во включённом miniz сохранены уведомления MIT и Unlicense. Пример не запускался (NOT_RUN). Условия запуска: Имена файлов или архива и режим командной строки задаются аргументами.

  Источник: [zip.h:418](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L418) · [zip.h:433](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L433)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_kuba_zip.ru.md#method-capi_4f17861b68c605b4).

- [`archive\zip_entry_write`](../../docs/core_catalog/bindings/archive.lm2#L617)

  Сжимает input buffer для текущей записи zip.

  **Результат:** код возврата — 0 в случае успеха, отрицательное число (< 0) в случае ошибки.

  **Форма вызова:**

  ```lm2
  archive\kuba_zip\zip_entry_write(zip := input_zip; buf := input_buf; bufsize := input_bufsize)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [zip.h:392](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L392) · [zip.h:401](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L401)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_kuba_zip.ru.md#method-capi_7a31ad0555924465).

<a id="example-capi_77ed8f2eca2347c3"></a>
#### Шаблон вызова: `archive\mtar_read_header`

Распознавание полностью нулевого заголовка TAR как штатного конца архива.

Для этого вызова вызывающий код подготавливает значения DATA, описанные ниже. Шаблон использует уже созданные нативные ресурсы и буферы; их время жизни охватывает вызов.

```lm2
Examples:
    usage:
        @c.mtar_t: tar
        @c.mtar_header_t: h
        return: int
        run:
            return: archive\mtar_read_header(tar := tar; h := h)
```

Нативные входы этого примера:

| Аргумент | Значение и смысл |
| --- | --- |
| `tar` | A valid mtar_t with position zero and synchronous in-memory read/seek callbacks over at least 512 zero bytes. |
| `h` | An admitted writable mtar_header_t output object whose contents are ignored for MTAR_ENULLRECORD. |

Условия этого примера:

- The read callback supplies the entire requested header and returns MTAR_ESUCCESS; the seek callback accepts rewind to offset zero.
- The fixture owns both the memory-backed archive and output structure; no filesystem or network access is necessary.

Проверка ожидает нативный результат: `-7`.

[Пример LMX](../../docs/core_catalog/bindings/systems_microtar.help.lm2#L51) · [Проверка LMX](../../docs/core_catalog/bindings/systems_microtar.help.lm2#L65)

Статус исполнения проверок: `NOT_RUN`.

### Имена, размеры и поиск записей

| Аргументы | Назначение и использование |
| --- | --- |
| `file`, `zip`, `pZip` | Открытый архив, его поток или путь к файлу. Операции над текущей записью используют тот же архив, в котором она была открыта. |
| `file_index`, `pFilename`, `fileIndex` | Имя или индекс выбирает запись внутри архива; путь к извлекаемому файлу задаётся отдельно. |
| `pMem`, `size` | Буфер содержимого и его размер в байтах. Для read предоставляют место для данных, для write — записываемые данные. |
| `szFileName`, `pfile_info`, `pglobal_info`, `fileNameBufferSize`, `szComment`, `commentBufferSize`, `pStat` | Заголовок и метаданные записи или архива. В get-операциях передают место для результата; размер текстового буфера ограничивает запись имени или комментария. |
| `file_pos`, `pos`, `folderIndex`, `offset`, `indexInFolder` | Сохранённая позиция или индекс в структуре архива. Эти значения используют для возврата к записи и адресации её содержимого. |

- [`archive\SzArEx_GetFileNameUtf16`](../../docs/core_catalog/bindings/archive.lm2#L3561)

  если dest == NULL, return value указывает требуемый размер buffer в битовых символах 16, включая символ, завершающийся нулем. если dest != NULL, return value определяет количество битовых символов 16, записываемых в dest, включая символ, заканчивающийся нулем.

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\SzArEx_GetFileNameUtf16(p := input_p; fileIndex := input_fileIndex; dest := input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [7z.h:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7z.h#L140) · [7z.h:146](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7z.h#L146)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_7915902e2274ebd4).

- [`archive\SzArEx_GetFolderFullPackSize`](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_891e9f66a39807ee)

  **Форма вызова:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

  Источник: [7z.h:138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7z.h#L138)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_891e9f66a39807ee).

- [`archive\SzArEx_GetFolderStreamPos`](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_402528a16b0f02bc)

  **Форма вызова:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

  Источник: [7z.h:137](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7z.h#L137)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_402528a16b0f02bc).

- [`archive\mz_zip_get_archive_file_start_offset`](../../docs/core_catalog/bindings/archive.lm2#L8437)

  **Форма вызова:**

  ```lm2
  archive\miniz\mz_zip_get_archive_file_start_offset(pZip := input_pZip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniz_zip.h:248](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L248)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_ac5ab639c45b18fd).

- [`archive\mz_zip_reader_file_stat`](../../docs/core_catalog/bindings/archive.lm2#L8097)

  Возвращает подробную информацию о записи архивного файла.

  **Форма вызова:**

  ```lm2
  archive\miniz\mz_zip_reader_file_stat(pZip := input_pZip; file_index := input_file_index; pStat := input_pStat)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniz_zip.h:281](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L281) · [miniz_zip.h:282](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L282)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_4eb6730c2964e017).

- [`archive\mz_zip_reader_get_filename`](../../docs/core_catalog/bindings/archive.lm2#L8115)

  Возвращает количество byte, записанных в pFilename, или, если filename_buf_size равно 0, эта function возвращает количество byte, необходимое для полного сохранения имени файла.

  **Форма вызова:**

  ```lm2
  archive\miniz\mz_zip_reader_get_filename(pZip := input_pZip; file_index := input_file_index; pFilename := input_pFilename; filename_buf_size := input_filename_buf_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniz_zip.h:272](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L272) · [miniz_zip.h:273](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L273)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_50d8d4d64180a519).

- [`archive\mz_zip_reader_get_num_files`](../../docs/core_catalog/bindings/archive.lm2#L8428)

  Возвращает общее количество файлов в архиве.

  **Форма вызова:**

  ```lm2
  archive\miniz\mz_zip_reader_get_num_files(pZip := input_pZip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniz_zip.h:244](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L244) · [miniz_zip.h:245](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L245)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_e7b8bf4625e1259b).

- [`archive\mz_zip_reader_is_file_a_directory`](../../docs/core_catalog/bindings/archive.lm2#L7872)

  MZ_TRUE, если запись архивного файла является записью каталога.

  **Форма вызова:**

  ```lm2
  archive\miniz\mz_zip_reader_is_file_a_directory(pZip := input_pZip; file_index := input_file_index)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniz_zip.h:262](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L262) · [miniz_zip.h:263](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L263)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_32cb31bb1efc3d54).

- [`archive\mz_zip_reader_is_file_encrypted`](../../docs/core_catalog/bindings/archive.lm2#L7879)

  MZ_TRUE, если файл зашифрован/надежно зашифрован.

  **Форма вызова:**

  ```lm2
  archive\miniz\mz_zip_reader_is_file_encrypted(pZip := input_pZip; file_index := input_file_index)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniz_zip.h:265](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L265) · [miniz_zip.h:266](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L266)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_68da552852528ac2).

- [`archive\mz_zip_reader_is_file_supported`](../../docs/core_catalog/bindings/archive.lm2#L7887)

  MZ_TRUE, если method сжатия поддерживается, файл не зашифрован и не является сжатым файлом исправления.

  **Форма вызова:**

  ```lm2
  archive\miniz\mz_zip_reader_is_file_supported(pZip := input_pZip; file_index := input_file_index)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniz_zip.h:268](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L268) · [miniz_zip.h:269](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L269)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_cb8be476965a67ec).

- [`archive\mz_zip_validate_archive`](../../docs/core_catalog/bindings/archive.lm2#L7899)

  Проверяет весь архив, вызывая mz_zip_validate_file() для каждого файла.

  **Форма вызова:**

  ```lm2
  archive\miniz\mz_zip_validate_archive(pZip := input_pZip; flags := input_flags)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniz_zip.h:343](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L343) · [miniz_zip.h:344](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L344)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_f8fbc6c1d3c1e544).

- [`archive\mz_zip_validate_file`](../../docs/core_catalog/bindings/archive.lm2#L8009)

  Он также проверяет, что каждый файл может быть успешно распакован, если не указан MZ_ZIP_FLAG_VALIDATE_HEADERS_ONLY.

  **Форма вызова:**

  ```lm2
  archive\miniz\mz_zip_validate_file(pZip := input_pZip; file_index := input_file_index; flags := input_flags)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniz_zip.h:340](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L340) · [miniz_zip.h:341](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L341)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_40fd7c8600304036).

- [`archive\mz_zip_validate_file_archive`](../../docs/core_catalog/bindings/archive.lm2#L6985)

  **Форма вызова:**

  ```lm2
  archive\miniz\mz_zip_validate_file_archive(pFilename := input_pFilename; flags := input_flags; pErr := input_pErr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniz_zip.h:349](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L349)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_2b04a0b726419578).

- [`archive\mz_zip_validate_mem_archive`](../../docs/core_catalog/bindings/archive.lm2#L7062)

  Разные утилиты/помощники, действительны для чтения или записи ZIP.

  **Форма вызова:**

  ```lm2
  archive\miniz\mz_zip_validate_mem_archive(pMem := input_pMem; size := input_size; flags := input_flags; pErr := input_pErr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniz_zip.h:346](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L346) · [miniz_zip.h:347](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L347)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_6149d9992cf253b7).

- [`archive\unzGetCurrentFileInfo`](../../docs/core_catalog/bindings/archive.lm2#L9246)

  **Форма вызова:**

  ```lm2
  archive\minizip\unzGetCurrentFileInfo(file := input_file; pfile_info := input_pfile_info; szFileName := input_szFileName; fileNameBufferSize := input_fileNameBufferSize; extraField := input_extraField; extraFieldBufferSize := input_extraFieldBufferSize; szComment := input_szComment; commentBufferSize := input_commentBufferSize)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [unzip.h:298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L298)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_658d1495b170d3e4).

- [`archive\unzGetCurrentFileInfo64`](../../docs/core_catalog/bindings/archive.lm2#L9222)

  Запишите информацию о ZipFile в structure *pglobal_info. Никакой подготовки конструкции не требуется, верните UNZ_OK, если проблем нет.

  **Форма вызова:**

  ```lm2
  archive\minizip\unzGetCurrentFileInfo64(file := input_file; pfile_info := input_pfile_info; szFileName := input_szFileName; fileNameBufferSize := input_fileNameBufferSize; extraField := input_extraField; extraFieldBufferSize := input_extraFieldBufferSize; szComment := input_szComment; commentBufferSize := input_commentBufferSize)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [unzip.c:1003](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.c#L1003) · [unzip.h:289](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L289)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_e4570cbb5862b97d).

- [`archive\unzGetFilePos`](../../docs/core_catalog/bindings/archive.lm2#L9258)

  **Форма вызова:**

  ```lm2
  archive\minizip\unzGetFilePos(file := input_file; file_pos := input_file_pos)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [unzip.h:265](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L265)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_33db17ed768f4f15).

- [`archive\unzGetFilePos64`](../../docs/core_catalog/bindings/archive.lm2#L9196)

  typedef struct unz_file_pos_s { ZPOS64_T pos_in_zip_directory; // offset в файле ZPOS64_T num_of_file; // # файла } unz_file_pos;

  **Форма вызова:**

  ```lm2
  archive\minizip\unzGetFilePos64(file := input_file; file_pos := input_file_pos)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [unzip.c:1178](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.c#L1178) · [unzip.h:279](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L279)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_96ab2e37489b222f).

- [`archive\unzGetGlobalInfo`](../../docs/core_catalog/bindings/archive.lm2#L9279)

  Закройте ZipFile, открытый с помощью unzOpen. Если внутри .Zip есть файлы, открытые с помощью unzOpenCurrentFile (см. ниже), эти файлы необходимо закрыть с помощью unzCloseCurrentFile перед вызовом unzClose. верните UNZ_OK, если проблем нет.

  **Форма вызова:**

  ```lm2
  archive\minizip\unzGetGlobalInfo(file := input_file; pglobal_info := input_pglobal_info)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [unzip.h:200](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L200) · [unzip.h:206](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L206)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_b6d41243e73d8c91).

- [`archive\unzGetGlobalInfo64`](../../docs/core_catalog/bindings/archive.lm2#L9293)

  Запишите информацию о ZipFile в structure *pglobal_info. Никакой подготовки конструкции не требуется, верните UNZ_OK, если проблем нет.

  **Форма вызова:**

  ```lm2
  archive\minizip\unzGetGlobalInfo64(file := input_file; pglobal_info := input_pglobal_info)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [unzip.c:683](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.c#L683) · [unzip.h:209](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L209)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_466001e5c810b993).

- [`archive\unzGetOffset`](../../docs/core_catalog/bindings/archive.lm2#L8841)

  **Форма вызова:**

  ```lm2
  archive\minizip\unzGetOffset(file := input_file)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [unzip.h:431](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L431)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_f620c092b8f55548).

- [`archive\unzGetOffset64`](../../docs/core_catalog/bindings/archive.lm2#L8827)

  Получить текущее offset файла

  **Форма вызова:**

  ```lm2
  archive\minizip\unzGetOffset64(file := input_file)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [unzip.c:1939](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.c#L1939) · [unzip.h:429](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L429)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_696813c9ed34092e).

- [`archive\unzGoToFilePos`](../../docs/core_catalog/bindings/archive.lm2#L9264)

  **Форма вызова:**

  ```lm2
  archive\minizip\unzGoToFilePos(file := input_file; file_pos := input_file_pos)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [unzip.h:269](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L269)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_0032e1989976e501).

- [`archive\unzGoToFilePos64`](../../docs/core_catalog/bindings/archive.lm2#L9146)

  **Форма вызова:**

  ```lm2
  archive\minizip\unzGoToFilePos64(file := input_file; file_pos := input_file_pos)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [unzip.h:283](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L283)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_84bd2d59413cb3ba).

- [`archive\unzGoToFirstFile`](../../docs/core_catalog/bindings/archive.lm2#L8877)

  Пакет распаковки позволяет просматривать каталог zip-файла.

  **Форма вызова:**

  ```lm2
  archive\minizip\unzGoToFirstFile(file := input_file)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [unzip.c:1056](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.c#L1056) · [unzip.h:228](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L228)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_d0f4c7de13fd12e0).

- [`archive\unzGoToNextFile`](../../docs/core_catalog/bindings/archive.lm2#L8883)

  Установите текущий файл zip-файла в качестве первого файла. верните UNZ_OK, если проблем нет.

  **Форма вызова:**

  ```lm2
  archive\minizip\unzGoToNextFile(file := input_file)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [unzip.c:1075](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.c#L1075) · [unzip.h:231](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L231)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_a7d25b7166257f0e).

- [`archive\unzLocateFile`](../../docs/core_catalog/bindings/archive.lm2#L9134)

  Установите текущий файл zip-файла на следующий файл. верните UNZ_OK, если проблем нет, верните UNZ_END_OF_LIST_OF_FILE, если фактический файл был самым последним.

  **Результат:** UNZ_OK, если файл найден. Он становится текущим файлом.
  UNZ_END_OF_LIST_OF_FILE, если файл не найден

  **Форма вызова:**

  ```lm2
  archive\minizip\unzLocateFile(file := input_file; szFileName := input_szFileName; iCaseSensitivity := input_iCaseSensitivity)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [unzip.c:1104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.c#L1104) · [unzip.h:237](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L237)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_66e0e9bcdded63f0).

- [`archive\unzSetOffset`](../../docs/core_catalog/bindings/archive.lm2#L9158)

  **Форма вызова:**

  ```lm2
  archive\minizip\unzSetOffset(file := input_file; pos := input_pos)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [unzip.h:435](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L435)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_7168f26e441cb5a5).

- [`archive\unzSetOffset64`](../../docs/core_catalog/bindings/archive.lm2#L9103)

  Установить текущее offset файла

  **Форма вызова:**

  ```lm2
  archive\minizip\unzSetOffset64(file := input_file; pos := input_pos)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [unzip.h:433](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L433) · [unzip.h:434](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L434)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_97d995308904cca8).

- [`archive\unzStringFileNameCompare`](../../docs/core_catalog/bindings/archive.lm2#L8943)

  Сравните два имени файла (fileName1,fileName2). Если iCaseSensitivity = 1, comparison чувствителен к регистру (например, strcmp) Если iCaseSensitivity = 2, comparison не чувствителен к регистру (например, strcmpi или strcasecmp) Если iCaseSensitivity = 0, чувствительность к регистру используется по умолчанию в вашей операционной системе (например, 1 в Unix, 2 в Windows)

  **Форма вызова:**

  ```lm2
  archive\minizip\unzStringFileNameCompare(fileName1 := input_fileName1; fileName2 := input_fileName2; iCaseSensitivity := input_iCaseSensitivity)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [unzip.c:292](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.c#L292) · [unzip.h:154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L154)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_7663e78276659375).

- [`archive\zip_entry_comp_size`](../../docs/core_catalog/bindings/archive.lm2#L210)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT; во включённом miniz сохранены уведомления MIT и Unlicense. Пример не запускался (NOT_RUN). Условия запуска: Имена файлов или архива и режим командной строки задаются аргументами.

  Источник: [zip.h:353](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L353) · [zip.h:360](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L360)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_kuba_zip.ru.md#method-capi_00c60ebb8e58b467).

- [`archive\zip_entry_dir_offset`](../../docs/core_catalog/bindings/archive.lm2#L217)

  Возвращает offset в byte текущей записи zip в центральном каталоге архива.

  **Результат:** offset в byte.

  **Форма вызова:**

  ```lm2
  archive\kuba_zip\zip_entry_dir_offset(zip := input_zip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [zip.h:371](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L371) · [zip.h:379](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L379)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_kuba_zip.ru.md#method-capi_2beb7545f08ce267).

- [`archive\zip_entry_header_offset`](../../docs/core_catalog/bindings/archive.lm2#L224)

  Возвращает offset локального файла заголовка текущей записи zip в byte.

  **Результат:** offset локального файла заголовка записи в byte.

  **Форма вызова:**

  ```lm2
  archive\kuba_zip\zip_entry_header_offset(zip := input_zip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [zip.h:381](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L381) · [zip.h:388](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L388)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_kuba_zip.ru.md#method-capi_2e8ec1f70a1f0c9b).

- [`archive\zip_entry_index`](../../docs/core_catalog/bindings/archive.lm2#L257)

  Возвращает index текущей записи zip.

  **Результат:** index успеха, отрицательное число (< 0) — ошибка.

  **Форма вызова:**

  ```lm2
  archive\kuba_zip\zip_entry_index(zip := input_zip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [zip.h:305](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L305) · [zip.h:312](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L312)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_kuba_zip.ru.md#method-capi_a6c3caf17c7afbd3).

- [`archive\zip_entry_isdir`](../../docs/core_catalog/bindings/archive.lm2#L275)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT; во включённом miniz сохранены уведомления MIT и Unlicense. Пример не запускался (NOT_RUN). Условия запуска: Имена файлов или архива и режим командной строки задаются аргументами.

  Источник: [zip.h:314](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L314) · [zip.h:322](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L322)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_kuba_zip.ru.md#method-capi_912de4f45cdab70e).

- [`archive\zip_entry_issymlink`](../../docs/core_catalog/bindings/archive.lm2#L282)

  Определяет, является ли текущая запись zip символической ссылкой.

  **Результат:** код возврата - 1 (истина), 0 (ложь), отрицательное число (< 0) при ошибке.

  **Форма вызова:**

  ```lm2
  archive\kuba_zip\zip_entry_issymlink(zip := input_zip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [zip.h:324](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L324) · [zip.h:332](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L332)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_kuba_zip.ru.md#method-capi_24fc15f4a09683db).

- [`archive\zip_entry_name`](../../docs/core_catalog/bindings/archive.lm2#L199)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT; во включённом miniz сохранены уведомления MIT и Unlicense. Пример не запускался (NOT_RUN). Условия запуска: Имена файлов или архива и режим командной строки задаются аргументами.

  Источник: [zip.h:289](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L289) · [zip.h:303](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L303)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_kuba_zip.ru.md#method-capi_3b5826a9745bb4f1).

- [`archive\zip_entry_size`](../../docs/core_catalog/bindings/archive.lm2#L232)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT; во включённом miniz сохранены уведомления MIT и Unlicense. Пример не запускался (NOT_RUN). Условия запуска: Имена файлов или архива и режим командной строки задаются аргументами.

  Источник: [zip.h:334](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L334) · [zip.h:342](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L342)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_kuba_zip.ru.md#method-capi_f65ca532064869ff).

- [`archive\zip_entry_uncomp_size`](../../docs/core_catalog/bindings/archive.lm2#L239)

  Возвращает несжатый размер текущей записи zip.

  **Результат:** несжатый размер в byte.

  **Форма вызова:**

  ```lm2
  archive\kuba_zip\zip_entry_uncomp_size(zip := input_zip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [zip.h:344](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L344) · [zip.h:351](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L351)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_kuba_zip.ru.md#method-capi_229c88073ab9303c).

- [`archive\zip_offset`](../../docs/core_catalog/bindings/archive.lm2#L664)

  Возвращает offset в stream, где находится zip-заголовок.

  **Результат:** код возврата — 0 в случае успеха, отрицательное число (< 0) в случае ошибки.

  **Форма вызова:**

  ```lm2
  archive\kuba_zip\zip_offset(zip := input_zip; offset := input_offset)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [zip.h:228](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L228) · [zip.h:236](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L236)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_kuba_zip.ru.md#method-capi_9d75fc1847b88a41).

<a id="example-capi_7663e78276659375"></a>
#### Шаблон вызова: `archive\unzStringFileNameCompare`

Сравнение Report.xml и report.XML с явно заданным игнорированием регистра.

Для этого вызова вызывающий код подготавливает значения DATA, описанные ниже. Шаблон использует уже созданные нативные ресурсы и буферы; их время жизни охватывает вызов.

```lm2
Examples:
    usage:
        c.lmx_xlsxio_minizip_readonly_char_89fe709c25: fileName1
        c.lmx_xlsxio_minizip_readonly_char_89fe709c25: fileName2
        int: iCaseSensitivity
        return: int
        run:
            return: archive\unzStringFileNameCompare(fileName1 := fileName1; fileName2 := fileName2; iCaseSensitivity := iCaseSensitivity)
```

Нативные входы этого примера:

| Аргумент | Значение и смысл |
| --- | --- |
| `fileName1` | A readable NUL-terminated string Report.xml. |
| `fileName2` | A readable NUL-terminated string report.XML. |
| `iCaseSensitivity` | `2` — Explicit case-insensitive comparison mode; do not use platform-dependent mode zero. |

Условия этого примера:

- Both names are borrowed read-only. The helper does not open a ZIP archive.

Проверка ожидает нативный результат: `0`.

[Пример LMX](../../docs/core_catalog/bindings/xlsxio_minizip.help.lm2#L55) · [Проверка LMX](../../docs/core_catalog/bindings/xlsxio_minizip.help.lm2#L70)

Статус исполнения проверок: `NOT_RUN`.

<a id="example-capi_f65ca532064869ff"></a>
#### Шаблон вызова: `archive\zip_entry_size`

Чтение несжатого размера записи ZIP в памяти, содержащей abc.

Для этого вызова вызывающий код подготавливает значения DATA, описанные ниже. Шаблон использует уже созданные нативные ресурсы и буферы; их время жизни охватывает вызов.

```lm2
Examples:
    usage:
        c.lmx_archives_kuba_zip_struct_zip_t_f6244a5338: zip
        return: c.lmx_archives_kuba_zip_unsigned_long_long_defbd7650f
        run:
            return: archive\zip_entry_size(zip := zip)
```

Нативные входы этого примера:

| Аргумент | Значение и смысл |
| --- | --- |
| `zip` | A live read-mode zip_t with the entry sample.txt open; its exact uncompressed bytes are ASCII abc. |

Условия этого примера:

- Build or load an in-memory ZIP fixture with sample.txt containing exactly three bytes; retain the archive and its backing buffer during the query.

Проверка ожидает нативный результат: `3`.

[Пример LMX](../../docs/core_catalog/bindings/archives_kuba_zip.help.lm2#L46) · [Проверка LMX](../../docs/core_catalog/bindings/archives_kuba_zip.help.lm2#L59)

Статус исполнения проверок: `NOT_RUN`.

### Состояние архива и диагностика

| Аргументы | Назначение и использование |
| --- | --- |
| `pZip`, `file`, `zip`, `zipname` | Открытый архив, его поток или путь к файлу. Операции над текущей записью используют тот же архив, в котором она была открыта. |
| `buf`, `size`, `len` | Буфер содержимого и его размер в байтах. Для read предоставляют место для данных, для write — записываемые данные. |
| `errnum`, `err`, `mz_err`, `err_num` | Код ошибки для получения текста или очистки состояния. В gzerror errnum — место, куда записывается код последней ошибки потока. |
| `szComment`, `uSizeBuf`, `buf`, `len` | Место для комментария или дополнительного поля и допустимая длина записи. |
| `level`, `mode`, `stream`, `zipname`, `password`, `size` | Параметры потока ZIP: источник, режим открытия, уровень сжатия и пароль; size задаёт длину источника в памяти. |

- [`archive\gzerror`](../../docs/core_catalog/bindings/archive.lm2#L10367)

  То же, что и gzclose(), но gzclose_r() используется только при чтении, а gzclose_w() — только при записи или добавлении. Преимущество использования их вместо gzclose() заключается в том, что они позволяют избежать связывания кода сжатия или распаковки zlib, который не используется только при чтении или только записи соответственно. Если используется gzclose(), то код сжатия и распаковки будет включен в приложение при связывании со статической библиотекой zlib.

  **Форма вызова:**

  ```lm2
  archive\zlib\gzerror(file := input_file; errnum := input_errnum)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gzlib.c:516](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/gzlib.c#L516) · [zlib.h:1774](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1774)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_2e5cfd16b44b5c42).

- [`archive\mtar_strerror`](../../docs/core_catalog/bindings/archive.lm2#L6597)

  **Форма вызова:**

  ```lm2
  archive\microtar\mtar_strerror(err := input_err)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [microtar.h:63](https://github.com/rxi/microtar/blob/956791770defa4d06696b30db276e88a09ad3538/src/microtar.h#L63)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_microtar.ru.md#method-capi_e87b93434283606d).

- [`archive\mz_zip_clear_last_error`](../../docs/core_catalog/bindings/archive.lm2#L8451)

  **Форма вызова:**

  ```lm2
  archive\miniz\mz_zip_clear_last_error(pZip := input_pZip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniz_zip.h:258](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L258)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_099c57af46554ca3).

- [`archive\mz_zip_get_archive_size`](../../docs/core_catalog/bindings/archive.lm2#L8442)

  **Форма вызова:**

  ```lm2
  archive\miniz\mz_zip_get_archive_size(pZip := input_pZip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniz_zip.h:247](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L247)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_f720f9c2ca0bc019).

- [`archive\mz_zip_get_central_dir_size`](../../docs/core_catalog/bindings/archive.lm2#L8499)

  Текущий максимальный поддерживаемый размер: <= MZ_UINT32_MAX.

  **Форма вызова:**

  ```lm2
  archive\miniz\mz_zip_get_central_dir_size(pZip := input_pZip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniz_zip.h:289](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L289) · [miniz_zip.h:290](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L290)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_677316e56f9910b4).

- [`archive\mz_zip_get_cfile`](../../docs/core_catalog/bindings/archive.lm2#L8489)

  **Форма вызова:**

  ```lm2
  archive\miniz\mz_zip_get_cfile(pZip := input_pZip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniz_zip.h:249](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L249)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_3df01b7b32766438).

- [`archive\mz_zip_get_error_string`](../../docs/core_catalog/bindings/archive.lm2#L6856)

  **Форма вызова:**

  ```lm2
  archive\miniz\mz_zip_get_error_string(mz_err := input_mz_err)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniz_zip.h:260](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L260)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_6df54e900dd639c6).

- [`archive\mz_zip_get_last_error`](../../docs/core_catalog/bindings/archive.lm2#L8456)

  **Форма вызова:**

  ```lm2
  archive\miniz\mz_zip_get_last_error(pZip := input_pZip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniz_zip.h:259](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L259)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_ea8d3f33599b4797).

- [`archive\mz_zip_get_mode`](../../docs/core_catalog/bindings/archive.lm2#L8471)

  ------------------- Разные утилиты

  **Форма вызова:**

  ```lm2
  archive\miniz\mz_zip_get_mode(pZip := input_pZip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniz_zip.c:4671](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.c#L4671) · [miniz_zip.h:241](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L241)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_c95dbd979ed5591f).

- [`archive\mz_zip_get_type`](../../docs/core_catalog/bindings/archive.lm2#L8480)

  **Форма вызова:**

  ```lm2
  archive\miniz\mz_zip_get_type(pZip := input_pZip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniz_zip.h:242](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L242)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_6d359dfce558031b).

- [`archive\mz_zip_is_zip64`](../../docs/core_catalog/bindings/archive.lm2#L8398)

  Файл считается zip64, если он содержит маркер конца центрального каталога zip64 или если он содержит какие-либо field расширенной информации о файле zip64 в центральном каталоге.

  **Форма вызова:**

  ```lm2
  archive\miniz\mz_zip_is_zip64(pZip := input_pZip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniz_zip.c:4799](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.c#L4799) · [miniz_zip.h:285](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L285)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_fc118c6b35ce121c).

- [`archive\mz_zip_peek_last_error`](../../docs/core_catalog/bindings/archive.lm2#L8461)

  **Форма вызова:**

  ```lm2
  archive\miniz\mz_zip_peek_last_error(pZip := input_pZip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniz_zip.h:257](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L257)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_e9df8140cd0e9383).

- [`archive\mz_zip_set_last_error`](../../docs/core_catalog/bindings/archive.lm2#L8145)

  Обратите внимание, что функция m_last_error не является thread-safe.

  **Форма вызова:**

  ```lm2
  archive\miniz\mz_zip_set_last_error(pZip := input_pZip; err_num := input_err_num)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniz_zip.h:255](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L255) · [miniz_zip.h:256](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L256)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_77f6932b6bb735b5).

- [`archive\unzGetCurrentFileZStreamPos64`](../../docs/core_catalog/bindings/archive.lm2#L8821)

  Дополнение для GDAL : START

  **Форма вызова:**

  ```lm2
  archive\minizip\unzGetCurrentFileZStreamPos64(file := input_file)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [unzip.c:1522](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.c#L1522) · [unzip.h:325](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L325)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_fa8be89d24bf47e5).

- [`archive\unzGetGlobalComment`](../../docs/core_catalog/bindings/archive.lm2#L9309)

  Запишите информацию о ZipFile в structure *pglobal_info. Никакой подготовки конструкции не требуется, верните UNZ_OK, если проблем нет.

  **Форма вызова:**

  ```lm2
  archive\minizip\unzGetGlobalComment(file := input_file; szComment := input_szComment; uSizeBuf := input_uSizeBuf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [unzip.c:1908](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.c#L1908) · [unzip.h:211](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L211)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_e1c12f37dd13b9a3).

- [`archive\unzGetLocalExtrafield`](../../docs/core_catalog/bindings/archive.lm2#L9173)

  вернуть 1, если был достигнут конец файла, 0 в другом месте

  **Форма вызова:**

  ```lm2
  archive\minizip\unzGetLocalExtrafield(file := input_file; buf := input_buf; len := input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [unzip.c:1808](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.c#L1808) · [unzip.h:407](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L407)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_0b2b96eeee1a3952).

- [`archive\unzeof`](../../docs/core_catalog/bindings/archive.lm2#L8896)

  Укажите текущую позицию в несжатых данных

  **Форма вызова:**

  ```lm2
  archive\minizip\unzeof(file := input_file)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [unzip.c:1786](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.c#L1786) · [unzip.h:402](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L402)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_1ee9a514ffe55428).

- [`archive\unztell`](../../docs/core_catalog/bindings/archive.lm2#L8852)

  Чтение byte из текущего файла (открытого unzOpenCurrentFile), buf содержит buffer, куда необходимо скопировать данные, размером len.

  **Форма вызова:**

  ```lm2
  archive\minizip\unztell(file := input_file)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [unzip.c:1753](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.c#L1753) · [unzip.h:388](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L388)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_77e0ca4e49272a13).

- [`archive\unztell64`](../../docs/core_catalog/bindings/archive.lm2#L8832)

  **Форма вызова:**

  ```lm2
  archive\minizip\unztell64(file := input_file)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [unzip.h:401](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L401)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_3cab8238d2b9846a).

- [`archive\zip_cstream_openwitherror`](../../docs/core_catalog/bindings/archive.lm2#L762)

  Открывает zip-архив из существующего stream FILE с уровнем сжатия, используя заданный режим. function дополнительно возвращает @param errnum — stream не будет закрыт при вызове zip_close.

  **Результат:** обработчик zip-архива или NULL при ошибке

  **Форма вызова:**

  ```lm2
  archive\kuba_zip\zip_cstream_openwitherror(stream := input_stream; level := input_level; mode := input_mode; errnum := input_errnum)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [zip.h:662](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L662) · [zip.h:678](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L678)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_kuba_zip.ru.md#method-capi_e02077be556131c7).

- [`archive\zip_entries_total`](../../docs/core_catalog/bindings/archive.lm2#L250)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT; во включённом miniz сохранены уведомления MIT и Unlicense. Пример не запускался (NOT_RUN). Условия запуска: Имена файлов или архива и режим командной строки задаются аргументами.

  Источник: [zip.h:505](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L505) · [zip.h:514](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L514)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_kuba_zip.ru.md#method-capi_cafd60720e1ee524).

- [`archive\zip_is64`](../../docs/core_catalog/bindings/archive.lm2#L289)

  Определяет, имеет ли архив конец заголовков центрального каталога в формате zip64.

  **Результат:** код возврата - 1 (истина), 0 (ложь), отрицательное число (< 0) при ошибке.

  **Форма вызова:**

  ```lm2
  archive\kuba_zip\zip_is64(zip := input_zip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [zip.h:218](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L218) · [zip.h:226](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L226)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_kuba_zip.ru.md#method-capi_530dcb56943e3feb).

- [`archive\zip_open_with_password_and_error`](../../docs/core_catalog/bindings/archive.lm2#L405)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT; во включённом miniz сохранены уведомления MIT и Unlicense. Пример не запускался (NOT_RUN). Условия запуска: Имена файлов или архива и режим командной строки задаются аргументами.

  Источник: [zip.h:195](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L195) · [zip.h:208](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L208)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_kuba_zip.ru.md#method-capi_4c9bd5bcf68436db).

- [`archive\zip_openwitherror`](../../docs/core_catalog/bindings/archive.lm2#L443)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT; во включённом miniz сохранены уведомления MIT и Unlicense. Пример не запускался (NOT_RUN). Условия запуска: Имена файлов или архива и режим командной строки задаются аргументами.

  Источник: [zip.h:162](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L162) · [zip.h:177](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L177)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_kuba_zip.ru.md#method-capi_91d8527519970d95).

- [`archive\zip_stream_openwitherror`](../../docs/core_catalog/bindings/archive.lm2#L525)

  Открывает stream zip-архива в memory. function дополнительно возвращает @param errnum —

  **Результат:** обработчик zip-архива или NULL при ошибке

  **Форма вызова:**

  ```lm2
  archive\kuba_zip\zip_stream_openwitherror(stream := input_stream; size := input_size; level := input_level; mode := input_mode; errnum := input_errnum)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [zip.h:602](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L602) · [zip.h:619](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L619)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_kuba_zip.ru.md#method-capi_954666ac4401e4b1).

- [`archive\zip_strerror`](../../docs/core_catalog/bindings/archive.lm2#L333)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT; во включённом miniz сохранены уведомления MIT и Unlicense. Пример не запускался (NOT_RUN). Условия запуска: Имена файлов или архива и режим командной строки задаются аргументами.

  Источник: [zip.h:131](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L131) · [zip.h:137](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L137)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_kuba_zip.ru.md#method-capi_28d1d364fc475166).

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

- [`archive\SzArEx_Extract`](../../docs/core_catalog/bindings/archive.lm2#L3544)

  SzArEx_Extract извлекает файл из архива

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\SzArEx_Extract(db := input_db; inStream := input_inStream; fileIndex := input_fileIndex; blockIndex := input_blockIndex; outBuffer := input_outBuffer; outBufferSize := input_outBufferSize; offset := input_offset; outSizeProcessed := input_outSizeProcessed; allocMain := input_allocMain; allocTemp := input_allocTemp)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [7z.h:155](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7z.h#L155) · [7z.h:175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7z.h#L175)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_129fb708ed963e15).

- [`archive\mz_zip_add_mem_to_archive_file_in_place`](../../docs/core_catalog/bindings/archive.lm2#L6927)

  TODO: Возможно, добавить возможность оставить существующий центральный каталог на месте на случай, если дополнение закроется? Затем мы могли бы обрезать файл (чтобы старый центральный каталог был в конце), если что-то пойдет не так.

  **Форма вызова:**

  ```lm2
  archive\miniz\mz_zip_add_mem_to_archive_file_in_place(pZip_filename := input_pZip_filename; pArchive_name := input_pArchive_name; pBuf := input_pBuf; buf_size := input_buf_size; pComment := input_pComment; comment_size := input_comment_size; level_and_flags := input_level_and_flags)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniz_zip.h:436](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L436) · [miniz_zip.h:437](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L437)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_a41c31a5fb0745bc).

- [`archive\mz_zip_add_mem_to_archive_file_in_place_v2`](../../docs/core_catalog/bindings/archive.lm2#L6951)

  **Форма вызова:**

  ```lm2
  archive\miniz\mz_zip_add_mem_to_archive_file_in_place_v2(pZip_filename := input_pZip_filename; pArchive_name := input_pArchive_name; pBuf := input_pBuf; buf_size := input_buf_size; pComment := input_pComment; comment_size := input_comment_size; level_and_flags := input_level_and_flags; pErr := input_pErr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniz_zip.h:438](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L438)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_aa4632b7dca09c00).

- [`archive\mz_zip_extract_archive_file_to_heap`](../../docs/core_catalog/bindings/archive.lm2#L6903)

  Возвращает NULL в случае ошибки.

  **Форма вызова:**

  ```lm2
  archive\miniz\mz_zip_extract_archive_file_to_heap(pZip_filename := input_pZip_filename; pArchive_name := input_pArchive_name; pSize := input_pSize; flags := input_flags)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniz_zip.h:443](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L443) · [miniz_zip.h:444](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L444)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_606d07360d716d0f).

- [`archive\mz_zip_extract_archive_file_to_heap_v2`](../../docs/core_catalog/bindings/archive.lm2#L6971)

  **Форма вызова:**

  ```lm2
  archive\miniz\mz_zip_extract_archive_file_to_heap_v2(pZip_filename := input_pZip_filename; pArchive_name := input_pArchive_name; pComment := input_pComment; pSize := input_pSize; flags := input_flags; pErr := input_pErr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniz_zip.h:445](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L445)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_8e41cdb6c3e1f423).

- [`archive\zip_entries_delete`](../../docs/core_catalog/bindings/archive.lm2#L541)

  Удаляет записи zip-архива.

  **Результат:** количество удаленных записей или отрицательное число (< 0) в случае ошибки.

  **Форма вызова:**

  ```lm2
  archive\kuba_zip\zip_entries_delete(zip := input_zip; entries := input_entries; len := input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [zip.h:518](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L518) · [zip.h:526](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L526)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_kuba_zip.ru.md#method-capi_58c22a1bf46c20dd).

- [`archive\zip_entries_deletebyindex`](../../docs/core_catalog/bindings/archive.lm2#L633)

  Удаляет записи zip-архива.

  **Результат:** количество удаленных записей или отрицательное число (< 0) в случае ошибки.

  **Форма вызова:**

  ```lm2
  archive\kuba_zip\zip_entries_deletebyindex(zip := input_zip; entries := input_entries; len := input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [zip.h:529](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L529) · [zip.h:537](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L537)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_kuba_zip.ru.md#method-capi_7310ee83d2f9a8a6).

- [`archive\zip_extract`](../../docs/core_catalog/bindings/archive.lm2#L367)

  Извлекает файл zip-архива в каталог.

  **Результат:** код возврата — 0 в случае успеха, отрицательное число (< 0) в случае ошибки.

  **Форма вызова:**

  ```lm2
  archive\kuba_zip\zip_extract(zipname := input_zipname; dir := input_dir; on_extract_entry := input_on_extract_entry; arg := input_arg)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [zip.h:706](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L706) · [zip.h:722](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L722)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_kuba_zip.ru.md#method-capi_d77a201e748c0329).

- [`archive\zip_stream_extract`](../../docs/core_catalog/bindings/archive.lm2#L463)

  Извлекает stream zip-архива в каталог.

  **Результат:** код возврата — 0 в случае успеха, отрицательное число (< 0) в случае ошибки.

  **Форма вызова:**

  ```lm2
  archive\kuba_zip\zip_stream_extract(stream := input_stream; size := input_size; dir := input_dir; on_extract := input_on_extract; arg := input_arg)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [zip.h:545](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L545) · [zip.h:563](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L563)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_kuba_zip.ru.md#method-capi_4fa962875eff8aa2).

### Открытие и завершение архива

| Аргументы | Назначение и использование |
| --- | --- |
| `pZip`, `tar`, `zip`, `zipname`, `file`, `inStream` | Открытый архив, его поток или путь к файлу. Операции над текущей записью используют тот же архив, в котором она была открыта. |
| `size`, `buf`, `pBuf`, `pMem`, `bufsize`, `len` | Буфер содержимого и его размер в байтах. Для read предоставляют место для данных, для write — записываемые данные. |
| `flags`, `level`, `password` | Формат и параметры записи: метод и уровень сжатия, флаги, режим raw/ZIP64 и параметры защиты там, где они предусмотрены операцией. |
| `pFilename`, `path`, `size`, `stream`, `pName`, `pFile`, `archive_size`, `existing_size` | Источник или назначение архива: путь, уже открытый файл либо область памяти с длиной. |
| `size_to_reserve_at_beginning`, `initial_allocation_size`, `file_start_ofs`, `file_ofs`, `ppBuf`, `pSize` | Резерв памяти и смещения задают размещение архива. При завершении heap-архива ppBuf и pSize получают готовый буфер и его размер. |
| `p`, `pzlib_filefunc_def`, `alloc`, `allocMain`, `allocTemp` | Состояние архивного API и выбранные аллокаторы или файловые callbacks. Освобождение использует тот же комплект функций, что и создание. |

- [`archive\SzArEx_Free`](../../docs/core_catalog/bindings/archive.lm2#L4616)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\SzArEx_Free(p := input_p; alloc := input_alloc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [7z.h:136](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7z.h#L136)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_045ea1790a6ee0bc).

- [`archive\SzArEx_Init`](../../docs/core_catalog/bindings/archive.lm2#L5896)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\SzArEx_Init(p := input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [7z.h:135](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7z.h#L135)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_e593529153a14804).

- [`archive\SzArEx_Open`](../../docs/core_catalog/bindings/archive.lm2#L4605)

  SzArEx_Open Ошибки: SZ_ERROR_NO_ARCHIVE SZ_ERROR_ARCHIVE SZ_ERROR_UNSUPPORTED SZ_ERROR_MEM SZ_ERROR_CRC SZ_ERROR_INPUT_EOF SZ_ERROR_FAIL

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\SzArEx_Open(p := input_p; inStream := input_inStream; allocMain := input_allocMain; allocTemp := input_allocTemp)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [7z.h:188](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7z.h#L188) · [7z.h:199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7z.h#L199)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_095cda4e784a1bfd).

- [`archive\mtar_close`](../../docs/core_catalog/bindings/archive.lm2#L6725)

  **Форма вызова:**

  ```lm2
  archive\microtar\mtar_close(tar := input_tar)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [microtar.h:66](https://github.com/rxi/microtar/blob/956791770defa4d06696b30db276e88a09ad3538/src/microtar.h#L66)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_microtar.ru.md#method-capi_cca171f37c2023c0).

- [`archive\mtar_finalize`](../../docs/core_catalog/bindings/archive.lm2#L6730)

  **Форма вызова:**

  ```lm2
  archive\microtar\mtar_finalize(tar := input_tar)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [microtar.h:79](https://github.com/rxi/microtar/blob/956791770defa4d06696b30db276e88a09ad3538/src/microtar.h#L79)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_microtar.ru.md#method-capi_111876a16fbcacac).

- [`archive\mtar_open`](../../docs/core_catalog/bindings/archive.lm2#L6623)

  **Форма вызова:**

  ```lm2
  archive\microtar\mtar_open(tar := input_tar; filename := input_filename; mode := input_mode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [microtar.h:65](https://github.com/rxi/microtar/blob/956791770defa4d06696b30db276e88a09ad3538/src/microtar.h#L65)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_microtar.ru.md#method-capi_0ee291788cf66b28).

- [`archive\mtar_rewind`](../../docs/core_catalog/bindings/archive.lm2#L6740)

  **Форма вызова:**

  ```lm2
  archive\microtar\mtar_rewind(tar := input_tar)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [microtar.h:69](https://github.com/rxi/microtar/blob/956791770defa4d06696b30db276e88a09ad3538/src/microtar.h#L69)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_microtar.ru.md#method-capi_06b4c6c00e0ad7a1).

- [`archive\mtar_seek`](../../docs/core_catalog/bindings/archive.lm2#L6715)

  **Форма вызова:**

  ```lm2
  archive\microtar\mtar_seek(tar := input_tar; pos := input_pos)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [microtar.h:68](https://github.com/rxi/microtar/blob/956791770defa4d06696b30db276e88a09ad3538/src/microtar.h#L68)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_microtar.ru.md#method-capi_a978d58cd6b21922).

- [`archive\mz_zip_end`](../../docs/core_catalog/bindings/archive.lm2#L8391)

  Универсальная завершающая function — вызывает либо mz_zip_reader_end(), либо mz_zip_writer_end().

  **Форма вызова:**

  ```lm2
  archive\miniz\mz_zip_end(pZip := input_pZip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniz_zip.h:352](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L352) · [miniz_zip.h:353](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L353)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_21edc3a5dfdb25e9).

- [`archive\mz_zip_read_archive_data`](../../docs/core_catalog/bindings/archive.lm2#L7957)

  Считывает n byte необработанных архивных данных, начиная со offset файла file_ofs до pBuf.

  **Форма вызова:**

  ```lm2
  archive\miniz\mz_zip_read_archive_data(pZip := input_pZip; file_ofs := input_file_ofs; pBuf := input_pBuf; n := input_n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniz_zip.h:251](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L251) · [miniz_zip.h:252](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L252)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_cfe6ba38ba6a2fd1).

- [`archive\mz_zip_reader_end`](../../docs/core_catalog/bindings/archive.lm2#L8405)

  Завершает чтение архива, освобождает все выделения и закрывает входной файл архива, если использовался mz_zip_reader_init_file().

  **Форма вызова:**

  ```lm2
  archive\miniz\mz_zip_reader_end(pZip := input_pZip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniz_zip.h:232](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L232) · [miniz_zip.h:233](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L233)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_df964912ef8e0cf4).

- [`archive\mz_zip_reader_init`](../../docs/core_catalog/bindings/archive.lm2#L7940)

  Эти function читают и проверяют центральный каталог архива.

  **Форма вызова:**

  ```lm2
  archive\miniz\mz_zip_reader_init(pZip := input_pZip; size := input_size; flags := input_flags)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniz_zip.h:214](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L214) · [miniz_zip.h:215](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L215)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_e4c7bf92a2047e04).

- [`archive\mz_zip_reader_init_cfile`](../../docs/core_catalog/bindings/archive.lm2#L8176)

  FILE не будет закрыт при вызове mz_zip_reader_end().

  **Форма вызова:**

  ```lm2
  archive\miniz\mz_zip_reader_init_cfile(pZip := input_pZip; pFile := input_pFile; archive_size := input_archive_size; flags := input_flags)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniz_zip.h:228](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L228) · [miniz_zip.h:229](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L229)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_7636df47a151009c).

- [`archive\mz_zip_reader_init_file`](../../docs/core_catalog/bindings/archive.lm2#L7482)

  actual_archive_size — это истинный общий размер архива, который может быть меньше фактического размера файла на диске. Если ноль, весь файл рассматривается как архив.

  **Форма вызова:**

  ```lm2
  archive\miniz\mz_zip_reader_init_file(pZip := input_pZip; pFilename := input_pFilename; flags := input_flags)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniz_zip.h:222](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L222) · [miniz_zip.h:223](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L223)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_3d02419a21deb369).

- [`archive\mz_zip_reader_init_file_v2`](../../docs/core_catalog/bindings/archive.lm2#L7546)

  **Форма вызова:**

  ```lm2
  archive\miniz\mz_zip_reader_init_file_v2(pZip := input_pZip; pFilename := input_pFilename; flags := input_flags; file_start_ofs := input_file_start_ofs; archive_size := input_archive_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniz_zip.h:224](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L224)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_0fa82d35d7c05e01).

- [`archive\mz_zip_reader_init_mem`](../../docs/core_catalog/bindings/archive.lm2#L7859)

  **Форма вызова:**

  ```lm2
  archive\miniz\mz_zip_reader_init_mem(pZip := input_pZip; pMem := input_pMem; size := input_size; flags := input_flags)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniz_zip.h:217](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L217)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_292fc6aa020da570).

- [`archive\mz_zip_reader_locate_file`](../../docs/core_catalog/bindings/archive.lm2#L7638)

  Возвращает -1, если файл не найден.

  **Форма вызова:**

  ```lm2
  archive\miniz\mz_zip_reader_locate_file(pZip := input_pZip; pName := input_pName; pComment := input_pComment; flags := input_flags)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniz_zip.h:277](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L277) · [miniz_zip.h:278](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L278)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_84c7483c28731ef1).

- [`archive\mz_zip_reader_locate_file_v2`](../../docs/core_catalog/bindings/archive.lm2#L7769)

  **Форма вызова:**

  ```lm2
  archive\miniz\mz_zip_reader_locate_file_v2(pZip := input_pZip; pName := input_pName; pComment := input_pComment; flags := input_flags; file_index := input_file_index)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniz_zip.h:279](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L279)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_f4f78a04726e62a3).

- [`archive\mz_zip_writer_end`](../../docs/core_catalog/bindings/archive.lm2#L8412)

  Обратите внимание, что для того, чтобы архив был действительным, он *должен* быть финализирован перед завершением (эта function не сделает это за вас).

  **Форма вызова:**

  ```lm2
  archive\miniz\mz_zip_writer_end(pZip := input_pZip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniz_zip.h:428](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L428) · [miniz_zip.h:429](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L429)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_20b479f72a9b9e72).

- [`archive\mz_zip_writer_finalize_archive`](../../docs/core_catalog/bindings/archive.lm2#L8418)

  Архив должен быть финализирован вручную путем вызова этой function, чтобы он был действительным.

  **Форма вызова:**

  ```lm2
  archive\miniz\mz_zip_writer_finalize_archive(pZip := input_pZip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniz_zip.h:420](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L420) · [miniz_zip.h:421](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L421)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_70e24b1555acbb44).

- [`archive\mz_zip_writer_finalize_heap_archive`](../../docs/core_catalog/bindings/archive.lm2#L8208)

  Блок heap будет выделен с использованием callback alloc/realloc mz_zip_archive.

  **Форма вызова:**

  ```lm2
  archive\miniz\mz_zip_writer_finalize_heap_archive(pZip := input_pZip; ppBuf := input_ppBuf; pSize := input_pSize)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniz_zip.h:424](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L424) · [miniz_zip.h:425](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L425)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_9aa063607a9573ca).

- [`archive\mz_zip_writer_init`](../../docs/core_catalog/bindings/archive.lm2#L7912)

  Вывод является потоковым, т. е. file_ofs в mz_file_write_func всегда увеличивается только на n.

  **Форма вызова:**

  ```lm2
  archive\miniz\mz_zip_writer_init(pZip := input_pZip; existing_size := input_existing_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniz_zip.h:361](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L361) · [miniz_zip.h:362](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L362)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_5d3c30f1d34ec896).

- [`archive\mz_zip_writer_init_cfile`](../../docs/core_catalog/bindings/archive.lm2#L8159)

  **Форма вызова:**

  ```lm2
  archive\miniz\mz_zip_writer_init_cfile(pZip := input_pZip; pFile := input_pFile; flags := input_flags)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniz_zip.h:371](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L371)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_d3f3879afaa98d9e).

- [`archive\mz_zip_writer_init_file`](../../docs/core_catalog/bindings/archive.lm2#L7496)

  **Форма вызова:**

  ```lm2
  archive\miniz\mz_zip_writer_init_file(pZip := input_pZip; pFilename := input_pFilename; size_to_reserve_at_beginning := input_size_to_reserve_at_beginning)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniz_zip.h:369](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L369)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_67c431d4531c4df0).

- [`archive\mz_zip_writer_init_file_v2`](../../docs/core_catalog/bindings/archive.lm2#L7606)

  **Форма вызова:**

  ```lm2
  archive\miniz\mz_zip_writer_init_file_v2(pZip := input_pZip; pFilename := input_pFilename; size_to_reserve_at_beginning := input_size_to_reserve_at_beginning; flags := input_flags)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniz_zip.h:370](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L370)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_99d878f08204a54f).

- [`archive\mz_zip_writer_init_from_reader`](../../docs/core_catalog/bindings/archive.lm2#L7439)

  архив завершен, центральный каталог файла будет удален.

  **Форма вызова:**

  ```lm2
  archive\miniz\mz_zip_writer_init_from_reader(pZip := input_pZip; pFilename := input_pFilename)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniz_zip.h:379](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L379) · [miniz_zip.h:380](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L380)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_d5809562365996a8).

- [`archive\mz_zip_writer_init_from_reader_v2`](../../docs/core_catalog/bindings/archive.lm2#L7453)

  **Форма вызова:**

  ```lm2
  archive\miniz\mz_zip_writer_init_from_reader_v2(pZip := input_pZip; pFilename := input_pFilename; flags := input_flags)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniz_zip.h:381](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L381)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_f3820213b9243617).

- [`archive\mz_zip_writer_init_heap`](../../docs/core_catalog/bindings/archive.lm2#L8222)

  **Форма вызова:**

  ```lm2
  archive\miniz\mz_zip_writer_init_heap(pZip := input_pZip; size_to_reserve_at_beginning := input_size_to_reserve_at_beginning; initial_allocation_size := input_initial_allocation_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniz_zip.h:365](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L365)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_ea7a21b05a1a8db5).

- [`archive\mz_zip_writer_init_heap_v2`](../../docs/core_catalog/bindings/archive.lm2#L8238)

  **Форма вызова:**

  ```lm2
  archive\miniz\mz_zip_writer_init_heap_v2(pZip := input_pZip; size_to_reserve_at_beginning := input_size_to_reserve_at_beginning; initial_allocation_size := input_initial_allocation_size; flags := input_flags)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniz_zip.h:366](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L366)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_d44c78959e5cd605).

- [`archive\mz_zip_writer_init_v2`](../../docs/core_catalog/bindings/archive.lm2#L7926)

  **Форма вызова:**

  ```lm2
  archive\miniz\mz_zip_writer_init_v2(pZip := input_pZip; existing_size := input_existing_size; flags := input_flags)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniz_zip.h:363](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L363)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_db91236935cc660b).

- [`archive\mz_zip_zero_struct`](../../docs/core_catalog/bindings/archive.lm2#L8508)

  Важно: это необходимо сделать перед передачей структуры в любую function mz_zip.

  **Форма вызова:**

  ```lm2
  archive\miniz\mz_zip_zero_struct(pZip := input_pZip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniz_zip.h:238](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L238) · [miniz_zip.h:239](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L239)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_0719b95f14a76238).

- [`archive\unzClose`](../../docs/core_catalog/bindings/archive.lm2#L8863)

  Откройте Zip-файл, например unz64Open, но предоставьте набор файлов низкого уровня API для чтения/записи zip-файла (см. ioapi.h).

  **Форма вызова:**

  ```lm2
  archive\minizip\unzClose(file := input_file)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [unzip.c:663](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.c#L663) · [unzip.h:194](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L194)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_e62997b436c6391e).

- [`archive\unzOpen`](../../docs/core_catalog/bindings/archive.lm2#L8800)

  Сравните два имени файла (fileName1,fileName2). Если iCaseSensitivity = 1, comparison чувствителен к регистру (например, strcmp) Если iCaseSensitivity = 2, comparison не чувствителен к регистру (например, strcmpi или strcasecmp) Если iCaseSensitivity = 0, чувствительность к регистру используется по умолчанию в вашей операционной системе (например, 1 в Unix, 2 в Windows)

  **Форма вызова:**

  ```lm2
  archive\minizip\unzOpen(path := input_path)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [unzip.h:157](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L157) · [unzip.h:167](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L167)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_7ffb05db4a74ddd6).

- [`archive\unzOpen2`](../../docs/core_catalog/bindings/archive.lm2#L8989)

  Откройте ZIP-файл. путь содержит полное имя пути (например, на компьютере Windows XP "c:\\zlib\\zlib113.zip" или на компьютере Unix "zlib/zlib113.zip". Если zip-файл не может быть открыт (файл не существует или недействителен), return value является NULL. В противном случае return value является handle unzFile, который можно использовать с другой function этот пакет распаковки "64" принимает константный pointer void*, поскольку путь — это просто значение, передаваемое callback open64_file_func. В Windows, если UNICODE определен с использованием fill_fopen64_filefunc, путь представляет собой pointer на широкую string в Юникоде (LPCTSTR). LPCWSTR), поэтому const char* не описывает реальность

  **Форма вызова:**

  ```lm2
  archive\minizip\unzOpen2(path := input_path; pzlib_filefunc_def := input_pzlib_filefunc_def)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [unzip.h:169](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L169) · [unzip.h:185](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L185)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_26f05af6945b412b).

- [`archive\unzOpen2_64`](../../docs/core_catalog/bindings/archive.lm2#L9046)

  Откройте zip-файл, например unzOpen, но предоставьте набор файлов низкого уровня API для чтения/записи zip-файла (см. ioapi.h).

  **Форма вызова:**

  ```lm2
  archive\minizip\unzOpen2_64(path := input_path; pzlib_filefunc_def := input_pzlib_filefunc_def)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [unzip.h:187](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L187) · [unzip.h:192](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L192)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_0cef6383b6d85974).

- [`archive\unzOpen64`](../../docs/core_catalog/bindings/archive.lm2#L8810)

  **Форма вызова:**

  ```lm2
  archive\minizip\unzOpen64(path := input_path)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [unzip.h:168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L168)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_df6cfdd7f86c6f30).

- [`archive\unzRepair`](../../docs/core_catalog/bindings/archive.lm2#L8926)

  Восстановить файл ZIP (отсутствует центральный каталог)

  **Форма вызова:**

  ```lm2
  archive\minizip\unzRepair(file := input_file; fileOut := input_fileOut; fileOutTmp := input_fileOutTmp; nRecovered := input_nRecovered; bytesRecovered := input_bytesRecovered)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mztools.h:20](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/mztools.h#L20) · [mztools.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/mztools.h#L25)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_8eee807b56a7a573).

- [`archive\zip_close`](../../docs/core_catalog/bindings/archive.lm2#L309)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT; во включённом miniz сохранены уведомления MIT и Unlicense. Пример не запускался (NOT_RUN). Условия запуска: Имена файлов или архива и режим командной строки задаются аргументами.

  Источник: [zip.h:211](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L211) · [zip.h:216](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L216)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_kuba_zip.ru.md#method-capi_8ac385023df4bdf0).

- [`archive\zip_create`](../../docs/core_catalog/bindings/archive.lm2#L349)

  Создает новый архив и помещает файлы в один zip-архив.

  **Результат:** код возврата — 0 в случае успеха, отрицательное число (< 0) в случае ошибки.

  **Форма вызова:**

  ```lm2
  archive\kuba_zip\zip_create(zipname := input_zipname; filenames := input_filenames; len := input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [zip.h:690](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L690) · [zip.h:699](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L699)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_kuba_zip.ru.md#method-capi_cd79a07b71af3108).

- [`archive\zip_cstream_close`](../../docs/core_catalog/bindings/archive.lm2#L315)

  Закрывает zip-архив, освобождает ресурсы — всегда финализируйте. Эта function является псевдонимом function zip_close.

  **Форма вызова:**

  ```lm2
  archive\kuba_zip\zip_cstream_close(zip := input_zip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [zip.h:680](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L680) · [zip.h:686](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L686)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_kuba_zip.ru.md#method-capi_51d14c89a1023d41).

- [`archive\zip_cstream_open`](../../docs/core_catalog/bindings/archive.lm2#L742)

  Открывает zip-архив из существующего stream FILE с уровнем сжатия, используя заданный режим. stream не закроется при вызове zip_close.

  **Результат:** обработчик zip-архива или NULL при ошибке

  **Форма вызова:**

  ```lm2
  archive\kuba_zip\zip_cstream_open(stream := input_stream; level := input_level; mode := input_mode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [zip.h:645](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L645) · [zip.h:659](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L659)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_kuba_zip.ru.md#method-capi_605708a1f79615e9).

- [`archive\zip_open`](../../docs/core_catalog/bindings/archive.lm2#L384)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT; во включённом miniz сохранены уведомления MIT и Unlicense. Пример не запускался (NOT_RUN). Условия запуска: Имена файлов или архива и режим командной строки задаются аргументами.

  Источник: [zip.h:147](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L147) · [zip.h:159](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L159)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_kuba_zip.ru.md#method-capi_04eb4cc70b84b6f0).

- [`archive\zip_open_with_password`](../../docs/core_catalog/bindings/archive.lm2#L424)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT; во включённом miniz сохранены уведомления MIT и Unlicense. Пример не запускался (NOT_RUN). Условия запуска: Имена файлов или архива и режим командной строки задаются аргументами.

  Источник: [zip.h:179](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L179) · [zip.h:191](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L191)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_kuba_zip.ru.md#method-capi_91cecfc8b91873e3).

- [`archive\zip_stream_close`](../../docs/core_catalog/bindings/archive.lm2#L321)

  Закрытие zip-архива освобождает ресурсы.

  **Форма вызова:**

  ```lm2
  archive\kuba_zip\zip_stream_close(zip := input_zip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [zip.h:636](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L636) · [zip.h:643](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L643)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_kuba_zip.ru.md#method-capi_852d4628b1e51572).

- [`archive\zip_stream_copy`](../../docs/core_catalog/bindings/archive.lm2#L690)

  Скопируйте output buffer stream zip-архива.

  **Результат:** размер копии

  **Форма вызова:**

  ```lm2
  archive\kuba_zip\zip_stream_copy(zip := input_zip; buf := input_buf; bufsize := input_bufsize)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [zip.h:624](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L624) · [zip.h:633](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L633)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_kuba_zip.ru.md#method-capi_3e8e7542a5e49038).

- [`archive\zip_stream_open`](../../docs/core_catalog/bindings/archive.lm2#L503)

  Открывает stream zip-архива в memory.

  **Результат:** обработчик zip-архива или NULL при ошибке

  **Форма вызова:**

  ```lm2
  archive\kuba_zip\zip_stream_open(stream := input_stream; size := input_size; level := input_level; mode := input_mode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [zip.h:569](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L569) · [zip.h:584](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L584)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_kuba_zip.ru.md#method-capi_6cf5f7a2e65c7a2d).

- [`archive\zip_stream_open_with_password`](../../docs/core_catalog/bindings/archive.lm2#L483)

  Открывает stream zip-архива в memory с паролем.

  **Результат:** обработчик zip-архива или NULL при ошибке

  **Форма вызова:**

  ```lm2
  archive\kuba_zip\zip_stream_open_with_password(stream := input_stream; size := input_size; level := input_level; mode := input_mode; password := input_password)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [zip.h:587](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L587) · [zip.h:599](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L599)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_kuba_zip.ru.md#method-capi_f55c5dab39ed07d4).

### Файлы и потоки байтов

| Аргументы | Назначение и использование |
| --- | --- |
| `file` | Открытый архив, его поток или путь к файлу. Операции над текущей записью используют тот же архив, в котором она была открыта. |
| `buf`, `size`, `len`, `data` | Буфер содержимого и его размер в байтах. Для read предоставляют место для данных, для write — записываемые данные. |
| `file`, `p`, `stream` | Состояние файла, потока или поиска совпадений. Передают объект, подготовленный соответствующим open/init, и сохраняют его между последовательными операциями. |
| `name`, `path`, `mode`, `pos`, `origin`, `offset`, `processedSize`, `flush` | Имя и режим открытия выбирают файл; позиция вместе с origin задаёт перемещение. processedSize сообщает число переданных байтов, flush управляет завершением буферизованной записи. |

- [`archive\FileInStream_CreateVTable`](../../docs/core_catalog/bindings/archive.lm2#L5513)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\FileInStream_CreateVTable(p := input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [7zFile.h:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zFile.h#L77)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_1ae921a255d716a5).

- [`archive\FileOutStream_CreateVTable`](../../docs/core_catalog/bindings/archive.lm2#L5522)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\FileOutStream_CreateVTable(p := input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [7zFile.h:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zFile.h#L87)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_e5c38d8c75813511).

- [`archive\FileSeqInStream_CreateVTable`](../../docs/core_catalog/bindings/archive.lm2#L5531)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\FileSeqInStream_CreateVTable(p := input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [7zFile.h:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zFile.h#L67)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_ba03e4c3ec966d20).

- [`archive\File_Close`](../../docs/core_catalog/bindings/archive.lm2#L5906)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\File_Close(p := input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [7zFile.h:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zFile.h#L46)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_bfcf00c1bb1e0d60).

- [`archive\File_Construct`](../../docs/core_catalog/bindings/archive.lm2#L5918)

  function ReadFile и WriteFile в Windows имеют BUG: если вы читаете или записываете 64 МБ или более (вероятно, min_failure_size = 64 МБ - 32 КБ + 1) из/в сетевой файл, он возвращает ERROR_NO_SYSTEM_RESOURCES (недостаточно системных ресурсов для завершения запрошенной службы). Вероятно в какой-то версии Windows проблемы с другими размерами: для 32 MB (, возможно, и для 16 MB). , а сообщение может быть "Network connection was lost".

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\File_Construct(p := input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [7zFile.c:26](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zFile.c#L26) · [7zFile.h:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zFile.h#L37)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_cef4c69fcb86a3ed).

- [`archive\File_GetLength`](../../docs/core_catalog/bindings/archive.lm2#L4708)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\File_GetLength(p := input_p; length := input_length)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [7zFile.h:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zFile.h#L55)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_1c281f14de85fefe).

- [`archive\File_Read`](../../docs/core_catalog/bindings/archive.lm2#L4682)

  читает max(*size, оставшийся размер файла) byte

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\File_Read(p := input_p; data := input_data; size := input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [7zFile.h:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zFile.h#L48) · [7zFile.h:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zFile.h#L49)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_88b7ec68c55a7bc7).

- [`archive\File_Seek`](../../docs/core_catalog/bindings/archive.lm2#L4696)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\File_Seek(p := input_p; pos := input_pos; origin := input_origin)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [7zFile.h:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zFile.h#L54)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_8adcec46ac4d9fed).

- [`archive\File_Write`](../../docs/core_catalog/bindings/archive.lm2#L4667)

  записывает *размер в byte

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\File_Write(p := input_p; data := input_data; size := input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [7zFile.h:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zFile.h#L51) · [7zFile.h:52](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zFile.h#L52)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_2ac31661116890ca).

- [`archive\InFile_Open`](../../docs/core_catalog/bindings/archive.lm2#L4646)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\InFile_Open(p := input_p; name := input_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [7zFile.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zFile.h#L39)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_9230b9fb3288f6ac).

- [`archive\InFile_OpenW`](../../docs/core_catalog/bindings/archive.lm2#L4628)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\InFile_OpenW(p := input_p; name := input_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [7zFile.h:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zFile.h#L43)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_b9e19c1fd3036a0a).

- [`archive\LookInStream_LookRead`](../../docs/core_catalog/bindings/archive.lm2#L3272)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\LookInStream_LookRead(stream := input_stream; buf := input_buf; size := input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [7zTypes.h:402](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zTypes.h#L402)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_601d0a1570807f6a).

- [`archive\LookInStream_Read`](../../docs/core_catalog/bindings/archive.lm2#L3286)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\LookInStream_Read(stream := input_stream; buf := input_buf; size := input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [7zTypes.h:407](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zTypes.h#L407)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_5d8f69b62c82dc20).

- [`archive\LookInStream_Read2`](../../docs/core_catalog/bindings/archive.lm2#L3303)

  читает через ILookInStream::Read

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\LookInStream_Read2(stream := input_stream; buf := input_buf; size := input_size; errorType := input_errorType)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [7zTypes.h:405](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zTypes.h#L405) · [7zTypes.h:406](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zTypes.h#L406)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_56f634c61f74c9bb).

- [`archive\LookInStream_SeekTo`](../../docs/core_catalog/bindings/archive.lm2#L3258)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\LookInStream_SeekTo(stream := input_stream; offset := input_offset)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [7zTypes.h:403](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zTypes.h#L403)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_abcac241f253cb48).

- [`archive\OutFile_Open`](../../docs/core_catalog/bindings/archive.lm2#L4652)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\OutFile_Open(p := input_p; name := input_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [7zFile.h:40](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zFile.h#L40)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_bb3fcdeabc8cc937).

- [`archive\OutFile_OpenW`](../../docs/core_catalog/bindings/archive.lm2#L4634)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\OutFile_OpenW(p := input_p; name := input_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [7zFile.h:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zFile.h#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_28118bd0c223b982).

- [`archive\SeqInStream_ReadByte`](../../docs/core_catalog/bindings/archive.lm2#L3332)

  SRes SeqInStream_Read (stream ISeqInStreamPtr, void *buf, размер size_t); SRes SeqInStream_Read2 (stream ISeqInStreamPtr, void *buf, размер size_t, SRes errorType);

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\SeqInStream_ReadByte(stream := input_stream; buf := input_buf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [7zStream.c:30](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zStream.c#L30) · [7zTypes.h:353](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zTypes.h#L353)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_3af223889aafd1b0).

- [`archive\SeqInStream_ReadMax`](../../docs/core_catalog/bindings/archive.lm2#L3318)

  попробуйте прочитать столько, сколько доступно в stream и ограничено (*processedSize)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\SeqInStream_ReadMax(stream := input_stream; buf := input_buf; processedSize := input_processedSize)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [7zStream.c:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zStream.c#L1) · [7zTypes.h:350](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zTypes.h#L350)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_e604efaf8baf89a2).

- [`archive\gzclearerr`](../../docs/core_catalog/bindings/archive.lm2#L9980)

  Возвращает сообщение об ошибке для последней ошибки, произошедшей в файле. Если errnum не NULL, *errnum задается как номер ошибки zlib. Если ошибка произошла в файловой системе, а не в библиотеке сжатия, для *errnum устанавливается значение Z_ERRNO, и приложение может обратиться к errno, чтобы получить точный error code. Об ошибке сообщает gzerror() сразу после ее обнаружения, что может произойти до того, как будут возвращены все данные, прочитанные до ошибки.

  **Форма вызова:**

  ```lm2
  archive\zlib\gzclearerr(file := input_file)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gzlib.c:534](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/gzlib.c#L534) · [zlib.h:1785](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1785)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_1810fb9c7e729028).

- [`archive\gzclose`](../../docs/core_catalog/bindings/archive.lm2#L9920)

  Возвращайте true (1), если файл копируется непосредственно во время чтения, или false (0), если файл представляет собой распаковываемый stream gzip.

  **Форма вызова:**

  ```lm2
  archive\zlib\gzclose(file := input_file)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gzclose.c:8](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/gzclose.c#L8) · [zlib.h:1736](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1736)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_6d54667e67cd07d8).

- [`archive\gzclose_r`](../../docs/core_catalog/bindings/archive.lm2#L9928)

  Очистите весь ожидающий вывод для файла, при необходимости закройте файл и освободите состояние (де) сжатия. Обратите внимание, что после закрытия файла вы не можете вызвать gzerror с файлом, поскольку его structure были освобождены. gzclose не должен вызываться более одного раза для одного и того же файла, так же как free не должен вызываться более одного раза в одном и том же месте.

  **Форма вызова:**

  ```lm2
  archive\zlib\gzclose_r(file := input_file)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gzread.c:703](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/gzread.c#L703) · [zlib.h:1760](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1760)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_79a3d1a6a6c1cc3e).

- [`archive\gzclose_w`](../../docs/core_catalog/bindings/archive.lm2#L9934)

  -- см. zlib.h --

  **Форма вызова:**

  ```lm2
  archive\zlib\gzclose_w(file := input_file)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gzwrite.c:701](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/gzwrite.c#L701) · [zlib.h:1773](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1773)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_031f6828d460df24).

- [`archive\gzeof`](../../docs/core_catalog/bindings/archive.lm2#L9949)

  ZEXTERN z_off_t ZEXPORT gzoffset (файл gzFile);

  **Форма вызова:**

  ```lm2
  archive\zlib\gzeof(file := input_file)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gzlib.c:501](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/gzlib.c#L501) · [zlib.h:1710](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1710)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_170b26f56b8111e3).

- [`archive\gzflush`](../../docs/core_catalog/bindings/archive.lm2#L10318)

  Нажмите c обратно в stream, чтобы файл был прочитан как первый символ при следующем чтении. Всегда разрешен хотя бы один символ возврата. gzungetc() возвращает введенный символ или -1 в случае ошибки. gzungetc() завершится ошибкой, если c равен -1, и может завершиться ошибкой, если символ был отправлен, но еще не прочитан. Если gzungetc используется сразу после gzopen или gzdopen, допускается, по крайней мере, размер output buffer для передаваемых символов. (См. gzbuffer выше.) Вставленный символ будет отброшен, если положение stream будет изменено с помощью gzseek() или gzrewind().

  **Форма вызова:**

  ```lm2
  archive\zlib\gzflush(file := input_file; flush := input_flush)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gzwrite.c:637](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/gzwrite.c#L637) · [zlib.h:1638](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1638)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_39c9b673b8c6afb6).

- [`archive\gzgetc`](../../docs/core_catalog/bindings/archive.lm2#L9956)

  Сожмите и запишите c, преобразованный в unsigned char, в файл. gzputc возвращает записанное значение или -1 в случае ошибки.

  **Форма вызова:**

  ```lm2
  archive\zlib\gzgetc(file := input_file)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gzread.c:509](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/gzread.c#L509) · [zlib.h:1615](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1615)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_be5fc5f0501c8383).

- [`archive\gzgetc_`](../../docs/core_catalog/bindings/archive.lm2#L9962)

  обратная совместимость

  **Форма вызова:**

  ```lm2
  archive\zlib\gzgetc_(file := input_file)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [zlib.h:1971](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1971) · [zlib.h:1971](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1971)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_d9c28913cbc51c6e).

- [`archive\gzopen`](../../docs/core_catalog/bindings/archive.lm2#L9993)

  -- см. zlib.h --

  **Форма вызова:**

  ```lm2
  archive\zlib\gzopen(arg1 := input_arg1; arg2 := input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gzlib.c:292](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/gzlib.c#L292) · [zlib.h:2026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L2026)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_17cd3a7d21342928).

- [`archive\gzopen64`](../../docs/core_catalog/bindings/archive.lm2#L10002)

  предоставить function offset bit 64, если определен _LARGEFILE64_SOURCE, и/или изменить обычные function на bit 64, если _FILE_OFFSET_BITS равно 64 (если оба значения верны, приложение получает function *64, а обычные function изменяются на 64 bit) — если они установлены в системах без поддержки больших файлов, _LFS64_LARGEFILE также должно быть истинным, за исключением родной Windows, где всегда доступны offset bit 64.

  **Форма вызова:**

  ```lm2
  archive\zlib\gzopen64(arg1 := input_arg1; arg2 := input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gzlib.c:297](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/gzlib.c#L297) · [zlib.h:1981](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1981)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_51bf3d064f33db40).

- [`archive\gzopen_w`](../../docs/core_catalog/bindings/archive.lm2#L10396)

  -- см. zlib.h --

  **Форма вызова:**

  ```lm2
  archive\zlib\gzopen_w(path := input_path; mode := input_mode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gzlib.c:319](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/gzlib.c#L319) · [zlib.h:2053](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L2053)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_08c1d54b709ca484).

- [`archive\gzprintf`](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_5b87b4f410281082)

  Сжимайте и записывайте элементы данных размером size из buf в файл, дублируя интерфейс fwrite() stdio, с type запроса и возврата size_t. Если библиотека определяет size_t, то z_size_t идентичен size_t. Если нет, то z_size_t — это integer type без знака, который может содержать pointer.

  **Форма вызова:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  Источник: [zlib.h:1538](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1538) · [zlib.h:1556](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1556)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_5b87b4f410281082).

- [`archive\gzputc`](../../docs/core_catalog/bindings/archive.lm2#L10303)

  Чтение и распаковка byte из файла в buf до тех пор, пока не будут прочитаны символы len-1, или пока символ новой string не будет прочитан и передан в buf, или пока не встретится условие конца файла. Если читаются какие-либо символы или если len равен единице, string завершается нулевым символом. Если символы не считываются из-за конца файла или len меньше единицы, то buffer остается нетронутым.

  **Форма вызова:**

  ```lm2
  archive\zlib\gzputc(file := input_file; c := input_c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gzwrite.c:321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/gzwrite.c#L321) · [zlib.h:1596](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1596)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_3d5b0067bcb615e0).

- [`archive\gzputs`](../../docs/core_catalog/bindings/archive.lm2#L10208)

  Преобразование, форматирование, сжатие и запись argument (...) в файл под управлением строкового format, как в fprintf. gzprintf возвращает количество фактически записанных несжатых byte или отрицательный error code zlib в случае ошибки. Количество записываемых несжатых byte ограничено 8191 или на единицу меньше размера buffer, заданного gzbuffer(). Вызывающий абонент должен убедиться, что этот предел не превышен. Если оно превышено, то gzprintf() вернет ошибку (0), в которой ничего не будет записано.

  **Форма вызова:**

  ```lm2
  archive\zlib\gzputs(file := input_file; s := input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gzwrite.c:364](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/gzwrite.c#L364) · [zlib.h:1560](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1560)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_35d590cff62f0579).

- [`archive\gzread`](../../docs/core_catalog/bindings/archive.lm2#L10239)

  Динамически обновляйте уровень сжатия и стратегию для файла. Значение этих parameter см. в описании deflateInit2. Ранее предоставленные данные сбрасываются перед применением изменений parameter.

  **Форма вызова:**

  ```lm2
  archive\zlib\gzread(file := input_file; buf := input_buf; len := input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gzread.c:424](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/gzread.c#L424) · [zlib.h:1450](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1450)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_7dbf06d55aafa756).

- [`archive\gzseek`](../../docs/core_catalog/bindings/archive.lm2#L10287)

  -- см. zlib.h --

  **Форма вызова:**

  ```lm2
  archive\zlib\gzseek(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gzlib.c:441](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/gzlib.c#L441) · [zlib.h:2027](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L2027)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_87e00f770687a721).

- [`archive\gzseek64`](../../docs/core_catalog/bindings/archive.lm2#L10272)

  -- см. zlib.h --

  **Форма вызова:**

  ```lm2
  archive\zlib\gzseek64(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gzlib.c:371](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/gzlib.c#L371) · [zlib.h:1990](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1990)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_0b19132193476a02).

- [`archive\gztell`](../../docs/core_catalog/bindings/archive.lm2#L9909)

  -- см. zlib.h --

  **Форма вызова:**

  ```lm2
  archive\zlib\gztell(arg1 := input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gzlib.c:464](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/gzlib.c#L464) · [zlib.h:2028](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L2028)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_298564dd244a2d0a).

- [`archive\gztell64`](../../docs/core_catalog/bindings/archive.lm2#L9893)

  -- см. zlib.h --

  **Форма вызова:**

  ```lm2
  archive\zlib\gztell64(arg1 := input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gzlib.c:449](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/gzlib.c#L449) · [zlib.h:1991](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1991)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_d7b505a2f7facb20).

- [`archive\gzwrite`](../../docs/core_catalog/bindings/archive.lm2#L10257)

  Считайте и распакуйте элементы размером до нескольких элементов из файла в buf, в противном случае действуйте так же, как это делает gzread(). Это дублирует интерфейс stdio fread() с type запроса и возврата size_t. Если библиотека определяет size_t, то z_size_t идентичен size_t. Если нет, то z_size_t — это integer type без знака, который может содержать pointer.

  **Форма вызова:**

  ```lm2
  archive\zlib\gzwrite(file := input_file; buf := input_buf; len := input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gzwrite.c:269](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/gzwrite.c#L269) · [zlib.h:1498](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1498)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_941515acb3004feb).

- [`archive\zipWriteInFileInZip`](../../docs/core_catalog/bindings/archive.lm2#L9705)

  То же, что zipOpenNewFileInZip4, за исключением versionMadeBy: значение для версии, созданной по field flag: значение для field flag (будет добавлена информация об уровне сжатия)

  **Форма вызова:**

  ```lm2
  archive\minizip\zipWriteInFileInZip(file := input_file; buf := input_buf; len := input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [zip.h:308](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L308) · [zip.h:315](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L315)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_47af86519d9a5e47).

### Буферы и поиск повторов

| Аргументы | Назначение и использование |
| --- | --- |
| `file` | Открытый архив, его поток или путь к файлу. Операции над текущей записью используют тот же архив, в котором она была открыта. |
| `size`, `buf` | Буфер содержимого и его размер в байтах. Для read предоставляют место для данных, для write — записываемые данные. |
| `p`, `lz4fRead`, `file`, `fp`, `lz4fWrite` | Состояние файла, потока или поиска совпадений. Передают объект, подготовленный соответствующим open/init, и сохраняют его между последовательными операциями. |
| `distances`, `num`, `lim`, `lookahead`, `offset`, `origin` | Для match-finder distances принимает найденные длины и расстояния, num задаёт число пропускаемых позиций. В seek-операциях offset и origin задают новую позицию потока. |
| `pImage`, `w`, `h`, `num_chans`, `pLen_out`, `flip` | Для PNG-помощника задают пиксели, ширину, высоту, число каналов и направление строк; pLen_out принимает длину полученного изображения. |

- [`archive\Bt3Zip_MatchFinder_GetMatches`](../../docs/core_catalog/bindings/archive.lm2#L4397)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\Bt3Zip_MatchFinder_GetMatches(p := input_p; distances := input_distances)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [LzFind.h:150](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFind.h#L150)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_f66efaa964e1378f).

- [`archive\Bt3Zip_MatchFinder_Skip`](../../docs/core_catalog/bindings/archive.lm2#L4348)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\Bt3Zip_MatchFinder_Skip(p := input_p; num := input_num)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [LzFind.h:153](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFind.h#L153)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_f5de13fc57269c4c).

- [`archive\Buf_Create`](../../docs/core_catalog/bindings/archive.lm2#L4040)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\Buf_Create(p := input_p; size := input_size; alloc := input_alloc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [7zBuf.h:18](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zBuf.h#L18)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_0c38f24d9a2682f0).

- [`archive\Buf_Free`](../../docs/core_catalog/bindings/archive.lm2#L4026)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\Buf_Free(p := input_p; alloc := input_alloc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [7zBuf.h:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zBuf.h#L19)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_1b70b6dc7a2d51c0).

- [`archive\Buf_Init`](../../docs/core_catalog/bindings/archive.lm2#L5436)

  7zBuf.c — Байтовый buffer 2017-04-03 : Игорь Павлов: Общественное достояние

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\Buf_Init(p := input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [7zBuf.c:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zBuf.c#L1) · [7zBuf.h:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zBuf.h#L17)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_63c5cf29c35b6006).

- [`archive\DynBuf_Construct`](../../docs/core_catalog/bindings/archive.lm2#L5474)

  7zBuf2.c -- Байтовый buffer 2017-04-03 : Игорь Павлов : Общественное достояние

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\DynBuf_Construct(p := input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [7zBuf2.c:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zBuf2.c#L1) · [7zBuf.h:28](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zBuf.h#L28)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_c48af674e304c716).

- [`archive\DynBuf_Free`](../../docs/core_catalog/bindings/archive.lm2#L4051)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\DynBuf_Free(p := input_p; alloc := input_alloc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [7zBuf.h:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zBuf.h#L31)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_80f32b08facb9c83).

- [`archive\DynBuf_SeekToBeg`](../../docs/core_catalog/bindings/archive.lm2#L5479)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\DynBuf_SeekToBeg(p := input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [7zBuf.h:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zBuf.h#L29)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_14104f65dd6358ab).

- [`archive\DynBuf_Write`](../../docs/core_catalog/bindings/archive.lm2#L4067)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\DynBuf_Write(p := input_p; buf := input_buf; size := input_size; alloc := input_alloc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [7zBuf.h:30](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zBuf.h#L30)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_98a720ba8fdfaefb).

- [`archive\Hc3Zip_MatchFinder_GetMatches`](../../docs/core_catalog/bindings/archive.lm2#L4403)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\Hc3Zip_MatchFinder_GetMatches(p := input_p; distances := input_distances)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [LzFind.h:151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFind.h#L151)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_5d5cb52426b75b50).

- [`archive\Hc3Zip_MatchFinder_Skip`](../../docs/core_catalog/bindings/archive.lm2#L4354)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\Hc3Zip_MatchFinder_Skip(p := input_p; num := input_num)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [LzFind.h:154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFind.h#L154)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_3dc5590b434607c3).

- [`archive\LZ4F_read`](../../docs/core_catalog/bindings/archive.lm2#L1761)

  Считайте содержимое lz4file в buffer. `lz4f` должен использовать LZ4_readOpen для установки первым. `buf` читает buffer данных. `size` Размер buffer чтения данных.

  **Результат:** : количество прочитанных byte, 0 в конце файла или error code (можно проверить с помощью LZ4F_isError()).
  Файл, заканчивающийся внутри фрейма (усеченный), считается ошибкой (ERROR_io_read).
  После ошибки декодирования (поврежденные данные) он продолжает возвращать эту ошибку до тех пор, пока не будет выполнен обратный вызов LZ4F_seek().

  **Форма вызова:**

  ```lm2
  archive\lz4\LZ4F_read(lz4fRead := input_lz4fRead; buf := input_buf; size := input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lz4file.h:74](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4file.h#L74) · [lz4file.h:83](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4file.h#L83)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_be6f4b92f91ba64e).

- [`archive\LZ4F_readClose`](../../docs/core_catalog/bindings/archive.lm2#L2455)

  Закройте handle lz4file. `lz4f` должен использовать LZ4_readOpen для установки первым.

  **Форма вызова:**

  ```lm2
  archive\lz4\LZ4F_readClose(lz4fRead := input_lz4fRead)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lz4file.h:104](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4file.h#L104) · [lz4file.h:108](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4file.h#L108)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_67cb41926cdfbb18).

- [`archive\LZ4F_readOpen`](../../docs/core_catalog/bindings/archive.lm2#L2201)

  Открывает файл LZ4 для чтения. Обратите внимание, что handle FILE* `fp` должен быть открыт в двоичном режиме.

  **Результат:** LZ4F_OK_NoError в случае успеха или error code в случае неудачи.
  Можно протестировать с помощью LZ4F_isError().

  **Форма вызова:**

  ```lm2
  archive\lz4\LZ4F_readOpen(lz4fRead := input_lz4fRead; fp := input_fp)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lz4file.h:51](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4file.h#L51) · [lz4file.h:66](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4file.h#L66)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_32e69b164d929bb7).

- [`archive\LZ4F_readOpen_advanced`](../../docs/core_catalog/bindings/archive.lm2#L2217)

  v1.11.0+ То же, что и LZ4F_readOpen(), со всеми выделениями, выполняемыми @customMem : handle, его buffer и context распаковки, вплоть до LZ4F_readClose().

  **Форма вызова:**

  ```lm2
  archive\lz4\LZ4F_readOpen_advanced(lz4fRead := input_lz4fRead; fp := input_fp; customMem := input_customMem)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lz4file.h:68](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4file.h#L68) · [lz4file.h:72](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4file.h#L72)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_027bf0813a7a4eb3).

- [`archive\LZ4F_seek`](../../docs/core_catalog/bindings/archive.lm2#L1742)

  v1.11.0+ Перемещает позицию чтения в декодированных данных, например fseek(). : SEEK_SET (с начала) или SEEK_CUR (с текущей позиции). SEEK_END не поддерживается. Поиск вперед декодирует и отбрасывает данные до запрошенной позиции. Для поиска назад требуется, чтобы FILE* был доступным для поиска: декодирование возобновляется с ближайшей предыдущей точки возобновления, записываемой автоматически во время чтения: начинается frame, и блок начинается внутри frame с использованием независимых блоков. Внутри frame, использующих связанные блоки, декодирование возобновляется с начала frame: отдавайте предпочтение независимым блокам для файлов, предназначенных для произвольного доступа.

  **Результат:** : 0 в случае успеха или error code (можно проверить с помощью LZ4F_isError()).
  Поиск за пределами декодированных данных останавливается в конце и возвращает ошибку.

  **Форма вызова:**

  ```lm2
  archive\lz4\LZ4F_seek(lz4fRead := input_lz4fRead; offset := input_offset; origin := input_origin)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lz4file.h:85](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4file.h#L85) · [lz4file.h:97](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4file.h#L97)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_66bf90bcd786c72d).

- [`archive\LZ4F_tell`](../../docs/core_catalog/bindings/archive.lm2#L902)

  v1.11.0+

  **Результат:** : текущая позиция чтения в декодированных данных.

  **Форма вызова:**

  ```lm2
  archive\lz4\LZ4F_tell(lz4fRead := input_lz4fRead)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lz4file.h:99](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4file.h#L99) · [lz4file.h:102](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4file.h#L102)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_c34335bc4eeab175).

- [`archive\LZ4F_write`](../../docs/core_catalog/bindings/archive.lm2#L2052)

  buffer записи в lz4file. `lz4f` должен использовать LZ4F_writeOpen для установки первым. `buf` buffer записи данных. `size` Размер buffer данных записи.

  **Форма вызова:**

  ```lm2
  archive\lz4\LZ4F_write(lz4fWrite := input_lz4fWrite; buf := input_buf; size := input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lz4file.h:136](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4file.h#L136) · [lz4file.h:142](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4file.h#L142)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_f695ee67bdc6b0ed).

- [`archive\LZ4F_writeClose`](../../docs/core_catalog/bindings/archive.lm2#L2508)

  Закройте handle lz4file. `lz4f` должен использовать LZ4F_writeOpen для установки первым.

  **Результат:** LZ4F_OK_NoError в случае успеха или error code в случае сбоя, включая код из предыдущего LZ4F_write() : тогда frame будет неполным.
  Ресурсы освобождаются во всех случаях.

  **Форма вызова:**

  ```lm2
  archive\lz4\LZ4F_writeClose(lz4fWrite := input_lz4fWrite)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lz4file.h:144](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4file.h#L144) · [lz4file.h:151](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4file.h#L151)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_ca77e4e57f45a637).

- [`archive\LZ4F_writeOpen`](../../docs/core_catalog/bindings/archive.lm2#L2235)

  Открывает файл LZ4 для записи. Обратите внимание, что handle FILE* `fp` должен быть открыт в двоичном режиме записи.

  **Результат:** LZ4F_OK_NoError в случае успеха или error code в случае неудачи.
  Можно протестировать с помощью LZ4F_isError().

  **Форма вызова:**

  ```lm2
  archive\lz4\LZ4F_writeOpen(lz4fWrite := input_lz4fWrite; fp := input_fp; prefsPtr := input_prefsPtr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lz4file.h:112](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4file.h#L112) · [lz4file.h:127](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4file.h#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_9f7c9d1543b4b367).

- [`archive\LZ4F_writeOpen_advanced`](../../docs/core_catalog/bindings/archive.lm2#L2253)

  v1.11.0+ То же, что и LZ4F_writeOpen(), со всеми выделениями, выполняемыми @customMem : handle, его buffer и context сжатия, вплоть до LZ4F_writeClose().

  **Форма вызова:**

  ```lm2
  archive\lz4\LZ4F_writeOpen_advanced(lz4fWrite := input_lz4fWrite; fp := input_fp; prefsPtr := input_prefsPtr; customMem := input_customMem)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lz4file.h:129](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4file.h#L129) · [lz4file.h:133](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4file.h#L133)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_01133ac1c3853fb0).

- [`archive\LookToRead2_CreateVTable`](../../docs/core_catalog/bindings/archive.lm2#L4078)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\LookToRead2_CreateVTable(p := input_p; lookahead := input_lookahead)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [7zTypes.h:423](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zTypes.h#L423)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_e185c0c5cb4c4dcc).

- [`archive\Ppmd7z_EncodeSymbols`](../../docs/core_catalog/bindings/archive.lm2#L4490)

  void Ppmd7z_EncodeSymbol(CPpmd7 *p, int symbol);

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\Ppmd7z_EncodeSymbols(p := input_p; buf := input_buf; lim := input_lim)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Ppmd7.h:176](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Ppmd7.h#L176) · [Ppmd7.h:177](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Ppmd7.h#L177)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_cffad1c5bc3d1803).

- [`archive\Ppmd7z_Flush_RangeEnc`](../../docs/core_catalog/bindings/archive.lm2#L5813)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\Ppmd7z_Flush_RangeEnc(p := input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Ppmd7.h:175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Ppmd7.h#L175)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_7a7443e8c6e09c65).

- [`archive\Ppmd7z_Init_RangeEnc`](../../docs/core_catalog/bindings/archive.lm2#L5818)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\Ppmd7z_Init_RangeEnc(p := input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Ppmd7.h:174](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Ppmd7.h#L174)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_dc4661165c5a4a2b).

- [`archive\SecToLook_CreateVTable`](../../docs/core_catalog/bindings/archive.lm2#L5844)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\SecToLook_CreateVTable(p := input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [7zTypes.h:434](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zTypes.h#L434)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_c83bc8c5436dd03e).

- [`archive\SecToRead_CreateVTable`](../../docs/core_catalog/bindings/archive.lm2#L5853)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\SecToRead_CreateVTable(p := input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [7zTypes.h:444](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zTypes.h#L444)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_6c3761bb2a237aab).

- [`archive\SzAlloc`](../../docs/core_catalog/bindings/archive.lm2#L3378)

  7zAlloc.h -- function распределения 2023-03-04 : Игорь Павлов : Общественное достояние

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\SzAlloc(p := input_p; size := input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [7zAlloc.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zAlloc.h#L1) · [7zAlloc.h:11](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zAlloc.h#L11)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_46dd6a691edb7b39).

- [`archive\SzAllocTemp`](../../docs/core_catalog/bindings/archive.lm2#L3389)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\SzAllocTemp(p := input_p; size := input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [7zAlloc.h:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zAlloc.h#L14)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_a8513a999a59f4c9).

- [`archive\SzFree`](../../docs/core_catalog/bindings/archive.lm2#L3359)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\SzFree(p := input_p; address := input_address)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [7zAlloc.h:12](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zAlloc.h#L12)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_0fde5807fe2e6492).

- [`archive\SzFreeTemp`](../../docs/core_catalog/bindings/archive.lm2#L3365)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\SzFreeTemp(p := input_p; address := input_address)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [7zAlloc.h:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zAlloc.h#L15)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_6380116b057a9c7a).

- [`archive\SzGetNextFolderItem`](../../docs/core_catalog/bindings/archive.lm2#L4720)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\SzGetNextFolderItem(f := input_f; sd := input_sd)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [7z.h:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7z.h#L54)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_b7c78653b4b87f51).

- [`archive\fill_fopen64_filefunc`](../../docs/core_catalog/bindings/archive.lm2#L9755)

  **Форма вызова:**

  ```lm2
  archive\minizip\fill_fopen64_filefunc(pzlib_filefunc_def := input_pzlib_filefunc_def)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ioapi.h:149](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/ioapi.h#L149)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_f85d4a1843b7361c).

- [`archive\fill_fopen_filefunc`](../../docs/core_catalog/bindings/archive.lm2#L9764)

  **Форма вызова:**

  ```lm2
  archive\minizip\fill_fopen_filefunc(pzlib_filefunc_def := input_pzlib_filefunc_def)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ioapi.h:150](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/ioapi.h#L150)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_36a8aa57a3417ebf).

- [`archive\fill_zlib_filefunc64_32_def_from_filefunc32`](../../docs/core_catalog/bindings/archive.lm2#L9731)

  **Форма вызова:**

  ```lm2
  archive\minizip\fill_zlib_filefunc64_32_def_from_filefunc32(p_filefunc64_32 := input_p_filefunc64_32; p_filefunc32 := input_p_filefunc32)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ioapi.h:173](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/ioapi.h#L173)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_9bd14a0bfea4b759).

- [`archive\tdefl_create_comp_flags_from_zip_params`](../../docs/core_catalog/bindings/archive.lm2#L6886)

  стратегия может быть либо MZ_DEFAULT_STRATEGY, MZ_FILTERED, MZ_HUFFMAN_ONLY, MZ_RLE, , либо MZ_FIXED.

  **Форма вызова:**

  ```lm2
  archive\miniz\tdefl_create_comp_flags_from_zip_params(level := input_level; window_bits := input_window_bits; strategy := input_strategy)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniz_tdef.c:1461](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tdef.c#L1461) · [miniz_tdef.h:184](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tdef.h#L184)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_fe101b284fd175d5).

- [`archive\tdefl_write_image_to_png_file_in_memory`](../../docs/core_catalog/bindings/archive.lm2#L7027)

  **Форма вызова:**

  ```lm2
  archive\miniz\tdefl_write_image_to_png_file_in_memory(pImage := input_pImage; w := input_w; h := input_h; num_chans := input_num_chans; pLen_out := input_pLen_out)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniz_tdef.h:73](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tdef.h#L73)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_8874763e3c9bfeae).

- [`archive\tdefl_write_image_to_png_file_in_memory_ex`](../../docs/core_catalog/bindings/archive.lm2#L7009)

  Вызывающий должен mz_free() вернуть блок heap (который обычно больше *pLen_out), когда он больше не нужен.

  **Форма вызова:**

  ```lm2
  archive\miniz\tdefl_write_image_to_png_file_in_memory_ex(pImage := input_pImage; w := input_w; h := input_h; num_chans := input_num_chans; pLen_out := input_pLen_out; level := input_level; flip := input_flip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniz_tdef.c:1487](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tdef.c#L1487) · [miniz_tdef.h:71](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tdef.h#L71)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_cb266e447308f882).

- [`archive\zipAlreadyThere`](../../docs/core_catalog/bindings/archive.lm2#L9376)

  Верните 0, если имя еще не находится в центральном каталоге, 1, если оно есть, -1, если центральный каталог недействителен, -2, если недостаточно memory, или ZIP_PARAMERROR, если файл NULL.

  **Форма вызова:**

  ```lm2
  archive\minizip\zipAlreadyThere(file := input_file; name := input_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [zip.c:467](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.c#L467) · [zip.h:335](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L335)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_117b749d313fa3eb).

- [`archive\zipClose`](../../docs/core_catalog/bindings/archive.lm2#L9390)

  Закройте текущий файл в zip-файле, для файла, открытого с parameter raw=1 в zipOpenNewFileInZip2 uncompressed_size  и crc32 являются значениями для несжатого размера.

  **Форма вызова:**

  ```lm2
  archive\minizip\zipClose(file := input_file; global_comment := input_global_comment)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [zip.h:341](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L341) · [zip.h:347](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L347)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_b6ce2a1878178583).

- [`archive\zipCloseFileInZip`](../../docs/core_catalog/bindings/archive.lm2#L8907)

  Записать данные в zip-файл

  **Форма вызова:**

  ```lm2
  archive\minizip\zipCloseFileInZip(file := input_file)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [zip.h:318](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L318) · [zip.h:322](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L322)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_ba5531c475088d1b).

- [`archive\zipCloseFileInZipRaw`](../../docs/core_catalog/bindings/archive.lm2#L9720)

  Закройте текущий файл в zip-файле

  **Форма вызова:**

  ```lm2
  archive\minizip\zipCloseFileInZipRaw(file := input_file; uncompressed_size := input_uncompressed_size; crc32 := input_crc32)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [zip.h:323](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L323) · [zip.h:327](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L327)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_33523d0cb3332d3e).

- [`archive\zipCloseFileInZipRaw64`](../../docs/core_catalog/bindings/archive.lm2#L9362)

  **Форма вызова:**

  ```lm2
  archive\minizip\zipCloseFileInZipRaw64(file := input_file; uncompressed_size := input_uncompressed_size; crc32 := input_crc32)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [zip.h:331](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L331)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_cbfb00ff16015f23).

- [`archive\zipOpen`](../../docs/core_catalog/bindings/archive.lm2#L8955)

  **Форма вызова:**

  ```lm2
  archive\minizip\zipOpen(pathname := input_pathname; append := input_append)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [zip.h:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L117)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_1cd9d54730ac100a).

- [`archive\zipOpen2`](../../docs/core_catalog/bindings/archive.lm2#L8974)

  Примечание. В zip-файле нет function удаления. Если вы хотите удалить файл в zip-файл, вы должны открыть zip-файл и создать другой. Конечно, вы можете использовать чтение и запись RAW, чтобы скопировать файл, который вы не хотели удалять.

  **Форма вызова:**

  ```lm2
  archive\minizip\zipOpen2(pathname := input_pathname; append := input_append; globalcomment := input_globalcomment; pzlib_filefunc_def := input_pzlib_filefunc_def)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [zip.h:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L133) · [zip.h:138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L138)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_e6d33797337cf63e).

- [`archive\zipOpen2_64`](../../docs/core_catalog/bindings/archive.lm2#L9033)

  **Форма вызова:**

  ```lm2
  archive\minizip\zipOpen2_64(pathname := input_pathname; append := input_append; globalcomment := input_globalcomment; pzlib_filefunc_def := input_pzlib_filefunc_def)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [zip.h:143](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L143)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_178e1f0e96ece663).

- [`archive\zipOpen3`](../../docs/core_catalog/bindings/archive.lm2#L9017)

  **Форма вызова:**

  ```lm2
  archive\minizip\zipOpen3(pathname := input_pathname; append := input_append; globalcomment := input_globalcomment; pzlib_filefunc64_32_def := input_pzlib_filefunc64_32_def)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [zip.h:148](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L148)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_f83ead02103c95db).

- [`archive\zipOpen64`](../../docs/core_catalog/bindings/archive.lm2#L9001)

  **Форма вызова:**

  ```lm2
  archive\minizip\zipOpen64(pathname := input_pathname; append := input_append)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [zip.h:118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L118)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_88278fe620d004fc).

- [`archive\zipRemoveExtraInfoBlock`](../../docs/core_catalog/bindings/archive.lm2#L9746)

  Закройте zip-файл

  **Форма вызова:**

  ```lm2
  archive\minizip\zipRemoveExtraInfoBlock(pData := input_pData; dataLen := input_dataLen; sHeader := input_sHeader)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [zip.h:349](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L349) · [zip.h:354](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L354)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_23b4d34b529f338e).

[Все группы операторов](../operators.ru.md) · [Архивы и сжатие](archive.ru.md)
