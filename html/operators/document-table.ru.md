# Табличные данные

Табличные данные — библиотека HDF5.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\table`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| HDF5 | [Справка](../../docs/core_catalog/bindings/scientific_formats_hdf5.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L95525) | Чтение и запись иерархических наборов данных, многомерных массивов и метаданных. |

## Содержание

- [Поля и чтение таблицы](#purpose-reading)
- [Запись данных](#purpose-writing)
- [Создание и изменение записей](#purpose-configuration)

<a id="purpose-reading"></a>
## Поля и чтение таблицы

H5TB представляет таблицу HDF5 как записи с именованными полями. Можно прочитать всю таблицу, диапазон записей или выбранные поля по именам либо индексам; описание полей задаёт размещение результата в памяти.

| Аргументы | Назначение и использование |
| --- | --- |
| `loc_id`, `dset_name`, `dset_id`, `table_title` | Место в файле HDF5, имя таблицы и её заголовок. Суффиксы 1/2/3 различают исходные таблицы и результат объединения. |
| `nrecords`, `start`, `nfields`, `field_name`, `field_names`, `field_index`, `position` | Начальная запись от 0, число записей и выбранные поля. Поля задают списком имён или индексов; position выбирает место вставки нового поля. |
| `type_size`, `dst_sizes`, `field_offset`, `dst_offset`, `dst_size`, `field_sizes`, `field_offsets`, `field_type` | Описание записи в памяти: общий размер, байтовые смещения/размеры полей и их типы. Оно связывает последовательность записей в buf с полями таблицы. |
| `buf`, `dst_buf`, `fill_data` | Данные записей: read заполняет буфер, write/append получает содержимое. Fill_data задаёт заполнение; chunk_size и compress настраивают хранение создаваемой таблицы. |

- [`document\table\H5TBAget_fill`](../../docs/core_catalog/bindings/document.lm2#L95920)

  -------------------------------------------------------------------------- H5TBget_fill() reads the table attribute fill values into the buffer `dst_buf` for the table specified by `dset_id` and `dset_name` located in `loc_id.`

  **Результат:** A return value of 1 indicates that a fill value is present.
  A return value of 0 indicates a fill value is not present.
  A return value <0 indicates an error.

  Success: true/false, Failure: -1

  Comments:

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\table\hdf5\H5TBAget_fill(loc_id := input_loc_id; dset_name := input_dset_name; dset_id := input_dset_id; dst_buf := input_dst_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5TB.c:2830](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5TB.c#L2830) · [H5TBpublic.h:723](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5TBpublic.h#L723)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_ca358577df2c63d6).

- [`document\table\H5TBAget_title`](../../docs/core_catalog/bindings/document.lm2#L95998)

  -------------------------------------------------------------------------- H5TBget_title() returns the title of the table identified by `loc_id` in a buffer `table_title.`

  **Результат:** \herr_t

  Success: 0, Failure: -1

  Comments:

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\table\hdf5\H5TBAget_title(loc_id := input_loc_id; table_title := input_table_title)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5TB.c:2808](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5TB.c#L2808) · [H5TBpublic.h:705](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5TBpublic.h#L705)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_922e0df6f22b67f8).

- [`document\table\H5TBdelete_field`](../../docs/core_catalog/bindings/document.lm2#L95543)

  -------------------------------------------------------------------------- H5TBdelete_field() deletes a field named `field_name` from the table `dset_name.` Note: this function requires the table to be re-created and rewritten in its entirety, and this can result in some unused space in the file, and can also take a great deal of time if the table is large.

  **Результат:** \herr_t

  Success: 0, Failure: -1

  Comments:

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\table\hdf5\H5TBdelete_field(loc_id := input_loc_id; dset_name := input_dset_name; field_name := input_field_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5TB.c:2350](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5TB.c#L2350) · [H5TBpublic.h:676](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5TBpublic.h#L676)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_b5aebd550a1f3dde).

- [`document\table\H5TBget_field_info`](../../docs/core_catalog/bindings/document.lm2#L95814)

  -------------------------------------------------------------------------- H5TBget_field_info() gets information about a dataset named `dset_name` attached to the object specified by the identifier `loc_id.`

  **Результат:** \herr_t

  Success: 0, Failure: -1

  Comments:

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\table\hdf5\H5TBget_field_info(loc_id := input_loc_id; dset_name := input_dset_name; field_names := input_field_names; field_sizes := input_field_sizes; field_offsets := input_field_offsets; type_size := input_type_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5TB.c:2977](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5TB.c#L2977) · [H5TBpublic.h:493](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5TBpublic.h#L493)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_e449f75908d025a9).

- [`document\table\H5TBget_table_info`](../../docs/core_catalog/bindings/document.lm2#L95587)

  -------------------------------------------------------------------------- H5TBget_table_info() retrieves the table dimensions from a dataset named `dset_name` attached to the object specified by the identifier `loc_id.`

  **Результат:** \herr_t

  Success: 0, Failure: -1

  Comments:

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\table\hdf5\H5TBget_table_info(loc_id := input_loc_id; dset_name := input_dset_name; nfields := input_nfields; nrecords := input_nrecords)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5TB.c:2896](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5TB.c#L2896) · [H5TBpublic.h:472](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5TBpublic.h#L472)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_c9e6b3eaf3ba7654).

- [`document\table\H5TBinsert_field`](../../docs/core_catalog/bindings/document.lm2#L95649)

  -------------------------------------------------------------------------- H5TBinsert_field() inserts a new field named `field_name` into the table `dset_name.` Note: this function requires the table to be re-created and rewritten in its entirety, and this can result in some unused space in the file, and can also take a great deal of time if the table is large.

  **Результат:** \herr_t

  Success: 0, Failure: -1

  Comments:

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\table\hdf5\H5TBinsert_field(loc_id := input_loc_id; dset_name := input_dset_name; field_name := input_field_name; field_type := input_field_type; position := input_position; fill_data := input_fill_data; buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5TB.c:1928](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5TB.c#L1928) · [H5TBpublic.h:647](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5TBpublic.h#L647)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_62b79a00ec5250d1).

- [`document\table\H5TBread_fields_index`](../../docs/core_catalog/bindings/document.lm2#L95682)

  -------------------------------------------------------------------------- field_index array.) fields to read H5TBread_fields_index() reads the fields identified by `field_index` from a dataset named `dset_name` attached to the object specified by the identifier `loc_id.`

  **Результат:** \herr_t

  Success: 0, Failure: -1

  Comments:

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\table\hdf5\H5TBread_fields_index(loc_id := input_loc_id; dset_name := input_dset_name; nfields := input_nfields; field_index := input_field_index; start := input_start; nrecords := input_nrecords; type_size := input_type_size; field_offset := input_field_offset; dst_sizes := input_dst_sizes; buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5TB.c:993](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5TB.c#L993) · [H5TBpublic.h:392](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5TBpublic.h#L392)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_6aaf18747b6e8cbf).

- [`document\table\H5TBread_fields_name`](../../docs/core_catalog/bindings/document.lm2#L95713)

  -------------------------------------------------------------------------- H5TBread_fields_name() reads the fields identified by `field_names` from a dataset named `dset_name` attached to the object specified by the identifier `loc_id.`

  **Результат:** \herr_t

  Success: 0, Failure: -1

  Comments:

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\table\hdf5\H5TBread_fields_name(loc_id := input_loc_id; dset_name := input_dset_name; field_names := input_field_names; start := input_start; nrecords := input_nrecords; type_size := input_type_size; field_offset := input_field_offset; dst_sizes := input_dst_sizes; buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5TB.c:840](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5TB.c#L840) · [H5TBpublic.h:358](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5TBpublic.h#L358)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_e8fd141e0202b2ae).

- [`document\table\H5TBread_records`](../../docs/core_catalog/bindings/document.lm2#L95898)

  -------------------------------------------------------------------------- H5TBread_records() reads some records identified from a dataset named `dset_name` attached to the object specified by the identifier `loc_id.`

  **Результат:** \herr_t

  Success: 0, Failure: -1

  Comments:

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\table\hdf5\H5TBread_records(loc_id := input_loc_id; dset_name := input_dset_name; start := input_start; nrecords := input_nrecords; type_size := input_type_size; dst_offset := input_dst_offset; dst_sizes := input_dst_sizes; buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5TB.c:778](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5TB.c#L778) · [H5TBpublic.h:431](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5TBpublic.h#L431)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_62bcf05ec8209220).

- [`document\table\H5TBread_table`](../../docs/core_catalog/bindings/document.lm2#L95764)

  -------------------------------------------------------------------------- H5TBread_table() reads a table named dset_name attached to the object specified by the identifier `loc_id.`

  **Результат:** \herr_t

  Success: 0, Failure: -1

  Comments:

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\table\hdf5\H5TBread_table(loc_id := input_loc_id; dset_name := input_dset_name; dst_size := input_dst_size; dst_offset := input_dst_offset; dst_sizes := input_dst_sizes; dst_buf := input_dst_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5TB.c:709](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5TB.c#L709) · [H5TBpublic.h:327](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5TBpublic.h#L327)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_d9610425e9a03995).

<a id="purpose-writing"></a>
## Запись данных

Перезапись записей сохраняет структуру таблицы и заменяет данные начиная с указанного индекса. Для записи отдельных полей передают их имена или индексы и соответствующее размещение буфера.

| Аргументы | Назначение и использование |
| --- | --- |
| `loc_id`, `dset_name` | Место в файле HDF5, имя таблицы и её заголовок. Суффиксы 1/2/3 различают исходные таблицы и результат объединения. |
| `start`, `nrecords`, `nfields`, `field_names`, `field_index` | Начальная запись от 0, число записей и выбранные поля. Поля задают списком имён или индексов; position выбирает место вставки нового поля. |
| `type_size`, `dst_sizes`, `field_offset` | Описание записи в памяти: общий размер, байтовые смещения/размеры полей и их типы. Оно связывает последовательность записей в buf с полями таблицы. |
| `buf` | Данные записей: read заполняет буфер, write/append получает содержимое. Fill_data задаёт заполнение; chunk_size и compress настраивают хранение создаваемой таблицы. |

- [`document\table\H5TBwrite_records`](../../docs/core_catalog/bindings/document.lm2#L95950)

  -------------------------------------------------------------------------- H5TBwrite_records() overwrites records starting at the zero index position start of the table named `dset_name` attached to the object specified by the identifier `loc_id.`

  **Результат:** \herr_t

  Success: 0, Failure: -1

  Comments: Uses memory offsets

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\table\hdf5\H5TBwrite_records(loc_id := input_loc_id; dset_name := input_dset_name; start := input_start; nrecords := input_nrecords; type_size := input_type_size; field_offset := input_field_offset; dst_sizes := input_dst_sizes; buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5TB.c:301](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5TB.c#L301) · [H5TBpublic.h:213](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5TBpublic.h#L213)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_9075c7fb5f39c955).

- [`document\table\H5TBwrite_fields_index`](../../docs/core_catalog/bindings/document.lm2#L95621)

  -------------------------------------------------------------------------- field_index array. H5TBwrite_fields_index() overwrites one or several fields specified by `field_index` with a buffer `buf` from a dataset named `dset_name` attached to the object specified by the identifier `loc_id.`

  **Результат:** \herr_t

  Success: 0, Failure: -1

  Comments: Uses memory offsets

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\table\hdf5\H5TBwrite_fields_index(loc_id := input_loc_id; dset_name := input_dset_name; nfields := input_nfields; field_index := input_field_index; start := input_start; nrecords := input_nrecords; type_size := input_type_size; field_offset := input_field_offset; dst_sizes := input_dst_sizes; buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5TB.c:548](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5TB.c#L548) · [H5TBpublic.h:281](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5TBpublic.h#L281)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_e313e7de1973f7b3).

- [`document\table\H5TBwrite_fields_name`](../../docs/core_catalog/bindings/document.lm2#L95982)

  -------------------------------------------------------------------------- H5TBwrite_fields_name() overwrites one or several fields specified by `field_names` with data in `buf` from a dataset named `dset_name` attached to the object specified by the identifier `loc_id.`

  **Результат:** \herr_t

  Success: 0, Failure: -1

  Comments:

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\table\hdf5\H5TBwrite_fields_name(loc_id := input_loc_id; dset_name := input_dset_name; field_names := input_field_names; start := input_start; nrecords := input_nrecords; type_size := input_type_size; field_offset := input_field_offset; dst_sizes := input_dst_sizes; buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5TB.c:389](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5TB.c#L389) · [H5TBpublic.h:246](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5TBpublic.h#L246)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_83cc1476aa59ffaf).

<a id="purpose-configuration"></a>
## Создание и изменение записей

Создание задаёт поля и исходные записи таблицы. Добавление, вставка и удаление меняют набор записей; объединение создаёт таблицу из данных двух источников.

| Аргументы | Назначение и использование |
| --- | --- |
| `loc_id`, `dset_name`, `dset_name1`, `dset_name2`, `loc_id1`, `loc_id2`, `dset_name3`, `table_title` | Место в файле HDF5, имя таблицы и её заголовок. Суффиксы 1/2/3 различают исходные таблицы и результат объединения. |
| `nrecords`, `start`, `start1`, `start2`, `nfields`, `field_names` | Начальная запись от 0, число записей и выбранные поля. Поля задают списком имён или индексов; position выбирает место вставки нового поля. |
| `type_size`, `dst_sizes`, `field_offset`, `dst_size`, `dst_offset`, `field_types` | Описание записи в памяти: общий размер, байтовые смещения/размеры полей и их типы. Оно связывает последовательность записей в buf с полями таблицы. |
| `buf`, `fill_data`, `chunk_size`, `compress` | Данные записей: read заполняет буфер, write/append получает содержимое. Fill_data задаёт заполнение; chunk_size и compress настраивают хранение создаваемой таблицы. |

- [`document\table\H5TBadd_records_from`](../../docs/core_catalog/bindings/document.lm2#L95738)

  -------------------------------------------------------------------------- H5TBadd_records_from() adds records from a dataset named dset_name1 to a dataset named `dset_name2.` Both tables are attached to the object specified by the identifier loc_id.

  **Результат:** \herr_t

  Success: 0, Failure: -1

  Comments:

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\table\hdf5\H5TBadd_records_from(loc_id := input_loc_id; dset_name1 := input_dset_name1; start1 := input_start1; nrecords := input_nrecords; dset_name2 := input_dset_name2; start2 := input_start2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5TB.c:1451](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5TB.c#L1451) · [H5TBpublic.h:590](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5TBpublic.h#L590)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_4e8afa64ba4396b9).

- [`document\table\H5TBappend_records`](../../docs/core_catalog/bindings/document.lm2#L95842)

  -------------------------------------------------------------------------- H5TBappend_records() adds records to the end of the table named `dset_name` attached to the object specified by the identifier `loc_id.` The dataset is extended to hold the new records.

  **Результат:** \herr_t

  Success: 0, Failure: -1

  Comments: Uses memory offsets

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\table\hdf5\H5TBappend_records(loc_id := input_loc_id; dset_name := input_dset_name; nrecords := input_nrecords; type_size := input_type_size; field_offset := input_field_offset; dst_sizes := input_dst_sizes; buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5TB.c:240](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5TB.c#L240) · [H5TBpublic.h:181](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5TBpublic.h#L181)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_62f4506d51860708).

- [`document\table\H5TBcombine_tables`](../../docs/core_catalog/bindings/document.lm2#L95567)

  -------------------------------------------------------------------------- H5TBcombine_tables() combines records from two datasets named dset_name1 and `dset_name2`, to a new table named dset_name3. These tables can be located on different files, identified by `loc_id1` and `loc_id2` (identifiers obtained with H5Fcreate()). They can also be located on the same file. In this case one uses the same identifier for both parameters loc_id1 and `loc_id2.` If two files are used, the third table is written in the first file.

  **Результат:** \herr_t

  Success: 0, Failure: -1

  Comments:

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\table\hdf5\H5TBcombine_tables(loc_id1 := input_loc_id1; dset_name1 := input_dset_name1; loc_id2 := input_loc_id2; dset_name2 := input_dset_name2; dset_name3 := input_dset_name3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5TB.c:1576](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5TB.c#L1576) · [H5TBpublic.h:617](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5TBpublic.h#L617)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_075453d797ecb596).

- [`document\table\H5TBdelete_record`](../../docs/core_catalog/bindings/document.lm2#L95785)

  -------------------------------------------------------------------------- H5TBdelete_record() deletes nrecords number of records starting from `start` from the middle of the table `dset_name` ("pulling up" all the records after it).

  **Результат:** \herr_t

  Success: 0, Failure: -1

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\table\hdf5\H5TBdelete_record(loc_id := input_loc_id; dset_name := input_dset_name; start := input_start; nrecords := input_nrecords)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5TB.c:1147](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5TB.c#L1147) · [H5TBpublic.h:536](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5TBpublic.h#L536)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_14386abbf30561c6).

- [`document\table\H5TBinsert_record`](../../docs/core_catalog/bindings/document.lm2#L95870)

  -------------------------------------------------------------------------- H5TBinsert_record() inserts records into the middle of the table ("pushing down" all the records after it)

  **Результат:** \herr_t

  Success: 0, Failure: -1

  Comments: Uses memory offsets

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\table\hdf5\H5TBinsert_record(loc_id := input_loc_id; dset_name := input_dset_name; start := input_start; nrecords := input_nrecords; dst_size := input_dst_size; dst_offset := input_dst_offset; dst_sizes := input_dst_sizes; buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5TB.c:1303](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5TB.c#L1303) · [H5TBpublic.h:557](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5TBpublic.h#L557)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_22f3e9d5099115f0).

- [`document\table\H5TBmake_table`](../../docs/core_catalog/bindings/document.lm2#L96037)

  -------------------------------------------------------------------------- H5TBmake_table() creates and writes a dataset named dset_name attached to the object specified by the identifier loc_id.

  **Результат:** \herr_t

  Success: 0, Failure: -1
  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\table\hdf5\H5TBmake_table(table_title := input_table_title; loc_id := input_loc_id; dset_name := input_dset_name; nfields := input_nfields; nrecords := input_nrecords; type_size := input_type_size; field_names := input_field_names; field_offset := input_field_offset; field_types := input_field_types; chunk_size := input_chunk_size; fill_data := input_fill_data; compress := input_compress; buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5TB.c:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5TB.c#L38) · [H5TBpublic.h:130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5TBpublic.h#L130)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_30f69b296f4d21c5).

[Все группы операторов](../operators.ru.md)
