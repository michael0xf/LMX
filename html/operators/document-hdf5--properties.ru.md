# Параметры доступа и хранения

Параметры доступа и хранения — библиотека HDF5.

[Все группы операторов](../operators.ru.md) · [Иерархические научные данные](document-hdf5.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\hdf5`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| HDF5 | [Справка](../../docs/core_catalog/bindings/scientific_formats_hdf5.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L36111) | Чтение и запись иерархических наборов данных, многомерных массивов и метаданных. |

<a id="purpose-properties"></a>
## Параметры доступа и хранения

Property list настраивает создание, доступ и передачу данных. Выбирают нужный класс списка, задают параметры и передают его соответствующей операции; chunk, фильтры и cache относятся к разным аспектам хранения.

### Последовательные таблицы записей

| Аргументы | Назначение и использование |
| --- | --- |
| `table_id`, `loc_id` | Идентификатор открытого объекта HDF5. Loc_id задаёт объект, относительно которого разрешается имя; остальные идентификаторы выбирают файл, dataset, атрибут или группу напрямую. |
| `dset_name` | Имя объекта/атрибута или путь; src/dst и old/new различают исходное и новое имя. Имя задаётся относительно соответствующего loc_id. |
| `dtype_id` | Идентификатор типа значения. Mem_type_id описывает представление в памяти, отдельно от типа хранения dataset. |
| `plist_id` | Property lists для создания, доступа и передачи данных. Передают список класса, который указан данным аргументом: например fapl — доступ к файлу, dxpl — передача dataset. |
| `table_id`, `nrecords`, `data`, `pt_index`, `chunk_size`, `start`, `buff`, `bufflen` | Packet table, начальная запись и число записей для передачи. Буфер содержит записи, chunk_size и compression настраивают хранение при создании. |

- [`document\hdf5\H5PTappend`](../../docs/core_catalog/bindings/document.lm2#L48296)

  -------------------------------------------------------------------------- The H5PTappend() writes `nrecords` packets to the end of a packet table specified by `table_id.` `data` is a buffer containing the data to be written. For a packet table holding fixed-length packets, this data should be in the packet table's datatype. For a variable-length packet table, the data should be in the form of #hvl_t structs.

  **Результат:** \herr_t

  Success: SUCCEED, Failure: FAIL
  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5PTappend(table_id := input_table_id; nrecords := input_nrecords; data := input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5PT.c:453](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5PT.c#L453) · [H5PTpublic.h:249](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5PTpublic.h#L249)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_835dbd6858c147e0).

- [`document\hdf5\H5PTclose`](../../docs/core_catalog/bindings/document.lm2#L37671)

  -------------------------------------------------------------------------- The H5PTclose() ends access to a packet table specified by `table_id.`

  **Результат:** \herr_t

  Success: SUCCEED, Failure: FAIL
  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5PTclose(table_id := input_table_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5PT.c:408](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5PT.c#L408) · [H5PTpublic.h:183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5PTpublic.h#L183)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_29d5ba0ef8a4076f).

- [`document\hdf5\H5PTcreate`](../../docs/core_catalog/bindings/document.lm2#L41936)

  -------------------------------------------------------------------------- The H5PTcreate() creates and opens a packet table named dset_name attached to the object specified by the identifier `loc_id.` The created packet table should be closed with H5PTclose(), eventually.

  **Результат:** Returns an identifier for the new packet table or
  #H5I_INVALID_HID on error.

  Success: table ID, Failure: FAIL
  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5PTcreate(loc_id := input_loc_id; dset_name := input_dset_name; dtype_id := input_dtype_id; chunk_size := input_chunk_size; plist_id := input_plist_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5PT.c:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5PT.c#L42) · [H5PTpublic.h:122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5PTpublic.h#L122)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_6ceb8cce54449c46).

- [`document\hdf5\H5PTcreate_fl`](../../docs/core_catalog/bindings/document.lm2#L43209)

  This function may be removed from the packet table in release 1.8.19.

  **Результат:** Success: table ID, Failure: Negative

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5PTcreate_fl(loc_id := input_loc_id; dset_name := input_dset_name; dtype_id := input_dtype_id; chunk_size := input_chunk_size; compression := input_compression)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5PT.c:153](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5PT.c#L153) · [H5PTpublic.h:241](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5PTpublic.h#L241)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_e512d6430de51e7c).

- [`document\hdf5\H5PTcreate_index`](../../docs/core_catalog/bindings/document.lm2#L37682)

  -------------------------------------------------------------------------- Each packet table keeps an index of the "current" packet so that `get_next` can iterate through the packets in order. H5PTcreate_index() initializes a packet table's index, and should be called before using `get_next.` The index must be initialized every time a packet table is created or opened; this information is lost when the packet table is closed.

  **Результат:** \herr_t

  Success: SUCCEED, Failure: FAIL
  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5PTcreate_index(table_id := input_table_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5PT.c:607](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5PT.c#L607) · [H5PTpublic.h:445](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5PTpublic.h#L445)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_eb2287b39ef6be12).

- [`document\hdf5\H5PTfree_vlen_buff`](../../docs/core_catalog/bindings/document.lm2#L48315)

  -------------------------------------------------------------------------- When variable-length packets are read, memory is automatically allocated to hold them, and must be freed. H5PTfree_vlen_buff() frees this memory, and should be called whenever packets are read from a variable-length packet table.

  **Результат:** \herr_t

  Success: SUCCEED, Failure: FAIL
  -2 if memory was reclaimed but another error occurred
  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5PTfree_vlen_buff(table_id := input_table_id; bufflen := input_bufflen; buff := input_buff)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5PT.c:740](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5PT.c#L740) · [H5PTpublic.h:511](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5PTpublic.h#L511)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_a118c06844c68da0).

- [`document\hdf5\H5PTget_dataset`](../../docs/core_catalog/bindings/document.lm2#L37715)

  -------------------------------------------------------------------------- The H5PTget_dataset() returns the identifier of the dataset storing the packet table `table_id.` This dataset identifier will be closed by H5PTclose().

  **Результат:** Returns a dataset identifier or H5I_INVALID_HID on error.

  SUCCEED/FAIL
  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5PTget_dataset(table_id := input_table_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5PT.c:790](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5PT.c#L790) · [H5PTpublic.h:400](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5PTpublic.h#L400)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_060ecd13586b5ad6).

- [`document\hdf5\H5PTget_index`](../../docs/core_catalog/bindings/document.lm2#L46896)

  -------------------------------------------------------------------------- The H5PTget_index() returns the current record index pt_index for the table identified by `table_id.`

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5PTget_index(table_id := input_table_id; pt_index := input_pt_index)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5PTpublic.h:485](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5PTpublic.h#L485) · [H5PTpublic.h:502](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5PTpublic.h#L502)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_39ffe14d22c7fb1f).

- [`document\hdf5\H5PTget_next`](../../docs/core_catalog/bindings/document.lm2#L48334)

  -------------------------------------------------------------------------- The H5PTget_next() reads `nrecords` packets starting with the "current index" from a packet table specified by `table_id.` The packet table's index is set and reset with H5PTset_index() and H5PTcreate_index(). `data` is a buffer into which the data should be read.

  **Результат:** \herr_t

  Success: SUCCEED, Failure: FAIL
  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5PTget_next(table_id := input_table_id; nrecords := input_nrecords; data := input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5PT.c:492](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5PT.c#L492) · [H5PTpublic.h:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5PTpublic.h#L276)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_0eb804ddb6982b62).

- [`document\hdf5\H5PTget_num_packets`](../../docs/core_catalog/bindings/document.lm2#L46882)

  -------------------------------------------------------------------------- The H5PTget_num_packets() returns by reference the number of packets in a packet table specified by `table_id.`

  **Результат:** \herr_t

  Success: SUCCEED, Failure: FAIL
  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5PTget_num_packets(table_id := input_table_id; nrecords := input_nrecords)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5PT.c:658](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5PT.c#L658) · [H5PTpublic.h:334](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5PTpublic.h#L334)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_1e5fbf7fddd529f3).

- [`document\hdf5\H5PTget_type`](../../docs/core_catalog/bindings/document.lm2#L37725)

  -------------------------------------------------------------------------- The H5PTget_type() returns the identifier of the datatype used by the packet table `table_id.` This datatype identifier will be closed by H5PTclose().

  **Результат:** Returns a datatype identifier or H5I_INVALID_HID on error.

  Success: datatype ID, Failure: H5I_INVALID_HID
  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5PTget_type(table_id := input_table_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5PT.c:815](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5PT.c#L815) · [H5PTpublic.h:419](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5PTpublic.h#L419)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_fd72b182cd3371e1).

- [`document\hdf5\H5PTis_valid`](../../docs/core_catalog/bindings/document.lm2#L37691)

  -------------------------------------------------------------------------- The H5PTis_valid() returns a non-negative value if table_id corresponds to an open packet table, and returns a negative value otherwise.

  **Результат:** Returns a non-negative value if `table_id` is
  a valid packet table, otherwise returns a negative value.

  Success: SUCCEED, Failure: FAIL
  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5PTis_valid(table_id := input_table_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5PT.c:684](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5PT.c#L684) · [H5PTpublic.h:351](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5PTpublic.h#L351)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_749dae7362c62e9a).

- [`document\hdf5\H5PTis_varlen`](../../docs/core_catalog/bindings/document.lm2#L37701)

  -------------------------------------------------------------------------- The H5PTis_varlen() returns 1 (TRUE) if `table_id` is a packet table containing variable-length records. It returns 0 (FALSE) if `table_id` is a packet table containing fixed-length records. If `table_id` is not a packet table, a negative value is returned.

  **Результат:** Returns 1 for a variable-length packet table,
  0 for fixed-length, or a negative value on error.

  True: 1, False: 0, Failure: FAIL
  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5PTis_varlen(table_id := input_table_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5PT.c:702](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5PT.c#L702) · [H5PTpublic.h:369](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5PTpublic.h#L369)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_83aabe3eacfc255a).

- [`document\hdf5\H5PTopen`](../../docs/core_catalog/bindings/document.lm2#L41575)

  -------------------------------------------------------------------------- H5PTopen() opens an existing packet table in the file or group specified by `loc_id.` `dset_name` is the name of the packet table and is used to identify it in the file. This function is used to open both fixed-length packet tables and variable-length packet tables. The packet table should later be closed with H5PTclose().

  **Результат:** Returns an identifier for the packet table or
  #H5I_INVALID_HID on error.

  Success: table ID, Failure: Negative
  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5PTopen(loc_id := input_loc_id; dset_name := input_dset_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5PT.c:261](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5PT.c#L261) · [H5PTpublic.h:161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5PTpublic.h#L161)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_1013a9cb79f72a0a).

- [`document\hdf5\H5PTread_packets`](../../docs/core_catalog/bindings/document.lm2#L41235)

  -------------------------------------------------------------------------- The H5PTread_packets() reads `nrecords` packets starting at packet number `start` from a packet table specified by table_id. `data` is a buffer into which the data should be read.

  **Результат:** \herr_t

  Success: SUCCEED, Failure: FAIL
  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5PTread_packets(table_id := input_table_id; start := input_start; nrecords := input_nrecords; data := input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5PT.c:526](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5PT.c#L526) · [H5PTpublic.h:302](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5PTpublic.h#L302)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_9f8ca267378ebcfc).

- [`document\hdf5\H5PTset_index`](../../docs/core_catalog/bindings/document.lm2#L41116)

  -------------------------------------------------------------------------- Each packet table keeps an index of the "current" packet so that `get_next` can iterate through the packets in order. H5PTset_index() sets this index to point to a user-specified packet (the packets are zero-indexed).

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5PTset_index(table_id := input_table_id; pt_index := input_pt_index)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5PTpublic.h:466](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5PTpublic.h#L466) · [H5PTpublic.h:483](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5PTpublic.h#L483)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_d01a1fad9312396a).

### Выбор драйвера и параллельный доступ

| Аргументы | Назначение и использование |
| --- | --- |
| `fapl_id`, `plist_id`, `dxpl_id`, `lapl_id` | Property lists для создания, доступа и передачи данных. Передают список класса, который указан данным аргументом: например fapl — доступ к файлу, dxpl — передача dataset. |
| `fa`, `fa_out`, `block_size`, `comm`, `info`, `xfer_mode`, `driver_config`, `config_ptr` | MPI-коммуникатор/Info, режим I/O и настройки файлового драйвера. Get-варианты возвращают настройку через соответствующий результат, set-варианты получают её. |

- [`document\hdf5\H5Pget_driver`](../../docs/core_catalog/bindings/document.lm2#L37254)

  {doc} tables/fileDriverLists.dox supported_file_driver_table </div>

  **Результат:** Success:    A low-level driver ID which is the same ID
  used when the driver was set for the property
  list. The driver ID is only valid as long as
  the file driver remains registered.

  Failure:    Negative

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pget_driver(plist_id := input_plist_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Pfapl.c:1444](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pfapl.c#L1444) · [H5Ppublic.h:3486](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L3486)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_13872409af45d138).

- [`document\hdf5\H5Pget_driver_config_str`](../../docs/core_catalog/bindings/document.lm2#L47190)

  H5Pget_driver_config_str() retrieves a string representation of the configuration for the driver set on the given FAPL. The returned string can be used to configure the same driver in an identical way.

  **Результат:** Returns the length of the driver configuration string on
  success (not including the NUL terminator). Returns negative
  on failure.

  Length of the driver configuration string on success (not
  including the NUL terminator)
  Negative on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pget_driver_config_str(fapl_id := input_fapl_id; config_buf := input_config_buf; buf_size := input_buf_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Pfapl.c:1601](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pfapl.c#L1601) · [H5Ppublic.h:3556](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L3556)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_be7378db9d6e36d5).

- [`document\hdf5\H5Pget_driver_info`](../../docs/core_catalog/bindings/document.lm2#L37374)

  H5Pget_driver_info() returns a pointer to file driver-specific information for the low-level driver associated with the file access or data transfer property list `plist_id.`

  **Результат:** Returns a pointer to a struct containing low-level driver
  information. Otherwise returns NULL. NULL is also returned if
  no driver-specific properties have been registered. No error
  is pushed on the stack in this case.

  Success:    Ptr to *uncopied* driver specific data
  structure if any.

  Failure:    NULL. Null is also returned if the driver has
  not registered any driver-specific properties
  although no error is pushed on the stack in
  this case.

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pget_driver_info(plist_id := input_plist_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Pfapl.c:1517](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pfapl.c#L1517) · [H5Ppublic.h:3516](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L3516)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_04274cdf114a8d82).

- [`document\hdf5\H5Pget_dxpl_mpio`](../../docs/core_catalog/bindings/document.lm2#L45969)

  H5Pget_dxpl_mpio() queries the data transfer mode currently set in the data transfer property list `dxpl_id.`

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pget_dxpl_mpio(dxpl_id := input_dxpl_id; xfer_mode := input_xfer_mode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5FDmpio.h:152](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDmpio.h#L152) · [H5FDmpio.h:172](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDmpio.h#L172)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_334a063f44fa0b03).

- [`document\hdf5\H5Pget_elink_fapl`](../../docs/core_catalog/bindings/document.lm2#L36943)

  ------------------------------------------------------------------------- Function: H5Pget_elink_fapl

  **Результат:** Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pget_elink_fapl(lapl_id := input_lapl_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Plapl.c:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Plapl.c#L1022) · [H5Ppublic.h:9437](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L9437)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_921d74ea0f5bc193).

- [`document\hdf5\H5Pget_fapl_core`](../../docs/core_catalog/bindings/document.lm2#L47590)

  H5Pget_fapl_core() queries the #H5FD_CORE driver properties as set by H5Pset_fapl_core().

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pget_fapl_core(fapl_id := input_fapl_id; increment := input_increment; backing_store := input_backing_store)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5FDcore.h:83](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDcore.h#L83) · [H5FDcore.h:100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDcore.h#L100)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_aa2c1d25dc8b274a).

- [`document\hdf5\H5Pget_fapl_direct`](../../docs/core_catalog/bindings/document.lm2#L47688)

  H5Pget_fapl_direct() retrieves the required memory alignment (\p alignment), file system block size (`block_size`), and copy buffer size (`cbuf_size`) settings for the direct I/O driver, #H5FD_DIRECT, from the file access property list `fapl_id.`

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pget_fapl_direct(fapl_id := input_fapl_id; boundary := input_boundary; block_size := input_block_size; cbuf_size := input_cbuf_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5FDdirect.h:99](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDdirect.h#L99) · [H5FDdirect.h:121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDdirect.h#L121)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_55fe0032cc343e6c).

- [`document\hdf5\H5Pget_fapl_family`](../../docs/core_catalog/bindings/document.lm2#L46955)

  H5Pget_fapl_family() returns file access property list for use with the family driver. This information is returned through the output parameters.

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pget_fapl_family(fapl_id := input_fapl_id; memb_size := input_memb_size; memb_fapl_id := input_memb_fapl_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5FDfamily.h:89](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDfamily.h#L89) · [H5FDfamily.h:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDfamily.h#L107)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_49ecb019a4f817c3).

- [`document\hdf5\H5Pget_fapl_hdfs`](../../docs/core_catalog/bindings/document.lm2#L45844)

  H5Pget_fapl_hdfs() queries the #H5FD_HDFS driver properties as set by H5Pset_fapl_hdfs().

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pget_fapl_hdfs(fapl_id := input_fapl_id; fa_out := input_fa_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5FDhdfs.h:123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDhdfs.h#L123) · [H5FDhdfs.h:137](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDhdfs.h#L137)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_33ea4a0b9e1bc21e).

- [`document\hdf5\H5Pget_fapl_ioc`](../../docs/core_catalog/bindings/document.lm2#L45875)

  H5Pget_fapl_ioc() queries the specified File Access Property List for #H5FD_IOC driver properties as set by H5Pset_fapl_ioc(). If the #H5FD_IOC driver has not been set on the File Access Property List, a default configuration is returned. An HDF5 application may use this functionality to manually configure the #H5FD_IOC driver by calling H5Pget_fapl_ioc() on a newly-created File Access Property List, adjusting the default values and then calling H5Pset_fapl_ioc() with the configured H5FD_ioc_config_t structure.

  **Результат:** \herr_t

  SUCCEED/FAIL
  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pget_fapl_ioc(fapl_id := input_fapl_id; config_out := input_config_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5FDioc.c:347](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDsubfiling/H5FDioc.c#L347) · [H5FDioc.h:160](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDsubfiling/H5FDioc.h#L160)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_2681fd6bd430bea9).

- [`document\hdf5\H5Pget_fapl_mirror`](../../docs/core_catalog/bindings/document.lm2#L45942)

  H5Pget_fapl_mirror() queries the #H5FD_MIRROR driver properties as set by H5Pset_fapl_mirror().

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pget_fapl_mirror(fapl_id := input_fapl_id; fa_out := input_fa_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5FDmirror.h:85](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDmirror.h#L85) · [H5FDmirror.h:99](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDmirror.h#L99)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_cc155812d86e124c).

- [`document\hdf5\H5Pget_fapl_mpio`](../../docs/core_catalog/bindings/document.lm2#L46388)

  If the file access property list is set to the #H5FD_MPIO driver, H5Pget_fapl_mpio() returns duplicates of the stored MPI communicator and Info object through the `comm` and `info` pointers, if those values are non-null.

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pget_fapl_mpio(fapl_id := input_fapl_id; comm := input_comm; info := input_info)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5FDmpio.h:103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDmpio.h#L103) · [H5FDmpio.h:129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDmpio.h#L129)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_8c36402371872c76).

- [`document\hdf5\H5Pget_fapl_multi`](../../docs/core_catalog/bindings/document.lm2#L45928)

  H5Pget_fapl_multi() returns information about the multi-file access property list.

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pget_fapl_multi(fapl_id := input_fapl_id; memb_map := input_memb_map; memb_fapl := input_memb_fapl; memb_name := input_memb_name; memb_addr := input_memb_addr; relax := input_relax)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5FDmulti.h:166](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDmulti.h#L166) · [H5FDmulti.h:186](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDmulti.h#L186)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_d240c1fee2ae0d17).

- [`document\hdf5\H5Pget_fapl_onion`](../../docs/core_catalog/bindings/document.lm2#L45985)

  -------------------------------------------------------------------------- H5Pget_fapl_onion() retrieves the structure H5FD_onion_fapl_info_t from the file access property list that is set for the onion VFD driver.

  **Результат:** \herr_t

  Success: Non-negative value (SUCCEED).
  Failure: Negative value (FAIL).
  -----------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pget_fapl_onion(fapl_id := input_fapl_id; fa_out := input_fa_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5FDonion.c:260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDonion.c#L260) · [H5FDonion.h:125](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDonion.h#L125)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_3a2fed2090cb8f5c).

- [`document\hdf5\H5Pget_fapl_ros3`](../../docs/core_catalog/bindings/document.lm2#L45998)

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pget_fapl_ros3(fapl_id := input_fapl_id; fa_out := input_fa_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5FDros3.h:283](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDros3.h#L283) · [H5FDros3.h:292](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDros3.h#L292)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_9f307b3f5aae1e81).

- [`document\hdf5\H5Pget_fapl_ros3_block_caching`](../../docs/core_catalog/bindings/document.lm2#L47649)

  ------------------------------------------------------------------------- Function: H5Pget_fapl_ros3_block_caching

  **Результат:** \herr_t

  SUCCEED/FAIL
  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pget_fapl_ros3_block_caching(fapl_id := input_fapl_id; block_size := input_block_size; block_cache_size := input_block_cache_size; lock_superblock := input_lock_superblock)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5FDros3.c:1109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDros3.c#L1109) · [H5FDros3.h:397](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDros3.h#L397)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_ee441543f190061c).

- [`document\hdf5\H5Pget_fapl_ros3_endpoint`](../../docs/core_catalog/bindings/document.lm2#L48387)

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pget_fapl_ros3_endpoint(fapl_id := input_fapl_id; size := input_size; endpoint := input_endpoint)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5FDros3.h:351](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDros3.h#L351) · [H5FDros3.h:363](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDros3.h#L363)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_092187cd51eebefc).

- [`document\hdf5\H5Pget_fapl_ros3_token`](../../docs/core_catalog/bindings/document.lm2#L48401)

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pget_fapl_ros3_token(fapl_id := input_fapl_id; size := input_size; token := input_token)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5FDros3.h:313](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDros3.h#L313) · [H5FDros3.h:326](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDros3.h#L326)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_0f84ef2d6bb41b24).

- [`document\hdf5\H5Pget_fapl_splitter`](../../docs/core_catalog/bindings/document.lm2#L46012)

  H5Pset_fapl_splitter() sets the file access property list identifier, fapl_id, to use the splitter driver.

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pget_fapl_splitter(fapl_id := input_fapl_id; config_ptr := input_config_ptr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5FDsplitter.h:95](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDsplitter.h#L95) · [H5FDsplitter.h:116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDsplitter.h#L116)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_ce2d07a07bb2b73c).

- [`document\hdf5\H5Pget_fapl_subfiling`](../../docs/core_catalog/bindings/document.lm2#L46038)

  H5Pget_fapl_subfiling() queries the specified File Access Property List for #H5FD_SUBFILING driver properties as set by H5Pset_fapl_subfiling(). If the #H5FD_SUBFILING driver has not been set on the File Access Property List, a default configuration is returned. An HDF5 application may use this functionality to manually configure the #H5FD_SUBFILING driver by calling H5Pget_fapl_subfiling() on a newly-created File Access Property List, adjusting the default values and then calling H5Pset_fapl_subfiling() with the configured H5FD_subfiling_config_t structure.

  **Результат:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pget_fapl_subfiling(fapl_id := input_fapl_id; config_out := input_config_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5FDsubfiling.c:513](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDsubfiling/H5FDsubfiling.c#L513) · [H5FDsubfiling.h:379](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDsubfiling/H5FDsubfiling.h#L379)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_6123c3f1c12b3cd7).

- [`document\hdf5\H5Pget_mpio_actual_chunk_opt_mode`](../../docs/core_catalog/bindings/document.lm2#L45701)

  Motivation: A user can request collective I/O via a data transfer property list (DXPL) that has been suitably modified with H5Pset_dxpl_mpio(). However, HDF5 will sometimes ignore this request and perform independent I/O instead. This property allows the user to see what kind of I/O HDF5 actually performed. Used in conjunction with H5Pget_mpio_actual_io_mode(), this property allows the user to determine exactly what HDF5 did when attempting collective I/O.

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pget_mpio_actual_chunk_opt_mode(plist_id := input_plist_id; actual_chunk_opt_mode := input_actual_chunk_opt_mode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Ppublic.h:8403](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L8403) · [H5Ppublic.h:8434](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L8434)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_e8d5eb7e81fa1363).

- [`document\hdf5\H5Pget_mpio_actual_io_mode`](../../docs/core_catalog/bindings/document.lm2#L45718)

  Motivation: A user can request collective I/O via a data transfer property list (DXPL) that has been suitably modified with H5Pset_dxpl_mpio(). However, HDF5 will sometimes ignore this request and perform independent I/O instead. This property allows the user to see what kind of I/O HDF5 actually performed. Used in conjunction with H5Pget_mpio_actual_chunk_opt_mode(), this property allows the user to determine exactly HDF5 did when attempting collective I/O.

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pget_mpio_actual_io_mode(plist_id := input_plist_id; actual_io_mode := input_actual_io_mode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Ppublic.h:8436](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L8436) · [H5Ppublic.h:8476](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L8476)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_8e2ed63431920940).

- [`document\hdf5\H5Pget_mpio_no_collective_cause`](../../docs/core_catalog/bindings/document.lm2#L47027)

  Motivation: A user can request collective I/O via a data transfer property list (DXPL) that has been suitably modified with H5P_SET_DXPL_MPIO. However, there are conditions that can cause HDF5 to forgo collective I/O and perform independent I/O. Such causes can be different across the processes of a parallel application. This function allows the user to determine what caused the HDF5 library to skip collective I/O locally, that is in the local process, and globally, across all processes.

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pget_mpio_no_collective_cause(plist_id := input_plist_id; local_no_collective_cause := input_local_no_collective_cause; global_no_collective_cause := input_global_no_collective_cause)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Ppublic.h:8477](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L8477) · [H5Ppublic.h:8532](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L8532)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_e186c1865548ebda).

- [`document\hdf5\H5Pset_driver`](../../docs/core_catalog/bindings/document.lm2#L40600)

  H5Pset_driver() sets the file driver, driver_id, for a file access or data transfer property list, `plist_id`, and supplies an optional struct containing the driver-specific properties, `driver_info.`

  **Результат:** \herr_t

  Success:    Non-negative
  Failure:    Negative

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pset_driver(plist_id := input_plist_id; driver_id := input_driver_id; driver_info := input_driver_info)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Pfapl.c:1194](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pfapl.c#L1194) · [H5Ppublic.h:4390](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L4390)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_e2d7b897a6fde860).

- [`document\hdf5\H5Pset_driver_by_name`](../../docs/core_catalog/bindings/document.lm2#L42296)

  H5Pset_driver_by_name() sets the file driver, by the name driver_name, for a file access or data transfer property list, plist_id, and supplies an optional string containing the driver-specific properties, `driver_config.` The driver properties string will be copied into the property list.

  **Результат:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pset_driver_by_name(plist_id := input_plist_id; driver_name := input_driver_name; driver_config := input_driver_config)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Pfapl.c:1278](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pfapl.c#L1278) · [H5Ppublic.h:4419](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L4419)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_4ab894822b099f7f).

- [`document\hdf5\H5Pset_driver_by_value`](../../docs/core_catalog/bindings/document.lm2#L38781)

  H5Pset_driver_by_value() sets the file driver, by the value driver_value, for a file access or data transfer property list, plist_id, and supplies an optional string containing the driver-specific properties, `driver_config.` The driver properties string will be copied into the property list.

  **Результат:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pset_driver_by_value(plist_id := input_plist_id; driver_value := input_driver_value; driver_config := input_driver_config)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Pfapl.c:1365](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pfapl.c#L1365) · [H5Ppublic.h:4444](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L4444)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_5905af7e3411f59e).

- [`document\hdf5\H5Pset_dxpl_mpio`](../../docs/core_catalog/bindings/document.lm2#L38849)

  H5Pset_dxpl_mpio() sets the data transfer property list `dxpl_id` to use transfer mode `xfer_mode.` The property list can then be used to control the I/O transfer mode during data I/O operations.

  **Результат:** \herr_t

  Success:    Non-negative
  Failure:    Negative

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pset_dxpl_mpio(dxpl_id := input_dxpl_id; xfer_mode := input_xfer_mode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5FDmpio.c:522](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDmpio.c#L522) · [H5FDmpio.h:131](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDmpio.h#L131)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_45afd92cbca1227d).

- [`document\hdf5\H5Pset_dxpl_mpio_chunk_opt`](../../docs/core_catalog/bindings/document.lm2#L38815)

  H5Pset_dxpl_mpio_chunk_opt() specifies whether I/O is to be performed as linked-chunk I/O or as multi-chunk I/O. This function overrides the HDF5 library's internal algorithm for determining which mechanism to use.

  **Результат:** \herr_t

  Success:    Non-negative
  Failure:    Negative

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pset_dxpl_mpio_chunk_opt(dxpl_id := input_dxpl_id; opt_mode := input_opt_mode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5FDmpio.c:652](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDmpio.c#L652) · [H5FDmpio.h:201](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDmpio.h#L201)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_33bfd08bdd55a113).

- [`document\hdf5\H5Pset_dxpl_mpio_chunk_opt_num`](../../docs/core_catalog/bindings/document.lm2#L48680)

  H5Pset_dxpl_mpio_chunk_opt_num() sets a numeric threshold for the use of linked-chunk I/O.

  **Результат:** \herr_t

  Success:    Non-negative
  Failure:    Negative

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pset_dxpl_mpio_chunk_opt_num(dxpl_id := input_dxpl_id; num_chunk_per_proc := input_num_chunk_per_proc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5FDmpio.c:695](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDmpio.c#L695) · [H5FDmpio.h:243](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDmpio.h#L243)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_7b8052692efb06bc).

- [`document\hdf5\H5Pset_dxpl_mpio_chunk_opt_ratio`](../../docs/core_catalog/bindings/document.lm2#L48696)

  H5Pset_dxpl_mpio_chunk_opt_ratio() sets a threshold for the use of collective I/O based on the ratio of processes with collective access to a dataset with chunked storage. The decision whether to use collective I/O is made on a per-chunk basis.

  **Результат:** \herr_t

  Success:    Non-negative
  Failure:    Negative

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pset_dxpl_mpio_chunk_opt_ratio(dxpl_id := input_dxpl_id; percent_num_proc_per_chunk := input_percent_num_proc_per_chunk)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5FDmpio.c:736](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDmpio.c#L736) · [H5FDmpio.h:267](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDmpio.h#L267)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_40ea1f89bb1681ea).

- [`document\hdf5\H5Pset_dxpl_mpio_collective_opt`](../../docs/core_catalog/bindings/document.lm2#L38833)

  H5Pset_dxpl_mpio_collective_opt() sets the data transfer property list `dxpl_id` to use transfer mode `opt_mode` when performing I/O. This allows the application to specify collective I/O at the HDF5 interface level (with the H5Pset_dxpl_mpio() API routine), while controlling whether the actual I/O is performed collectively (e.g., via MPI_File_write_at_all) or independently (e.g., via MPI_File_write_at). If the collectivity setting at the HDF5 interface level (set via H5Pset_dxpl_mpio()) is not set to H5FD_MPIO_COLLECTIVE, this setting will be ignored.

  **Результат:** \herr_t

  Success:    Non-negative
  Failure:    Negative

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pset_dxpl_mpio_collective_opt(dxpl_id := input_dxpl_id; opt_mode := input_opt_mode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5FDmpio.c:609](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDmpio.c#L609) · [H5FDmpio.h:174](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDmpio.h#L174)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_7616d24c6fd8e28e).

- [`document\hdf5\H5Pset_elink_fapl`](../../docs/core_catalog/bindings/document.lm2#L36957)

  fapl_id, to be used when accessing the target file of an external link associated with `lapl_id.`

  **Результат:** Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pset_elink_fapl(lapl_id := input_lapl_id; fapl_id := input_fapl_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Plapl.c:993](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Plapl.c#L993) · [H5Ppublic.h:9641](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L9641)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_772b3803a43001f5).

- [`document\hdf5\H5Pset_fapl_core`](../../docs/core_catalog/bindings/document.lm2#L48257)

  H5Pset_fapl_core() modifies the file access property list to use the #H5FD_CORE driver.

  **Результат:** \herr_t

  SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pset_fapl_core(fapl_id := input_fapl_id; increment := input_increment; backing_store := input_backing_store)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5FDcore.c:571](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDcore.c#L571) · [H5FDcore.h:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDcore.h#L38)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_05767aad8d113360).

- [`document\hdf5\H5Pset_fapl_direct`](../../docs/core_catalog/bindings/document.lm2#L48583)

  H5Pset_fapl_direct() sets the file access property list, `fapl_id`, to use the direct I/O driver, #H5FD_DIRECT. With this driver, data is written to or read from the file synchronously without being cached by the system.

  **Результат:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pset_fapl_direct(fapl_id := input_fapl_id; alignment := input_alignment; block_size := input_block_size; cbuf_size := input_cbuf_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5FDdirect.c:207](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDdirect.c#L207) · [H5FDdirect.h:60](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDdirect.h#L60)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_a5bb5f96ff48cc90).

- [`document\hdf5\H5Pset_fapl_family`](../../docs/core_catalog/bindings/document.lm2#L41133)

  H5Pset_fapl_family() sets the file access property list identifier, fapl_id, to use the family driver.

  **Результат:** \herr_t

  Success:    Non-negative

  Failure:    Negative

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pset_fapl_family(fapl_id := input_fapl_id; memb_size := input_memb_size; memb_fapl_id := input_memb_fapl_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5FDfamily.c:312](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDfamily.c#L312) · [H5FDfamily.h:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDfamily.h#L38)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_2ce4d96b83a40458).

- [`document\hdf5\H5Pset_fapl_hdfs`](../../docs/core_catalog/bindings/document.lm2#L45857)

  H5Pset_fapl_hdfs() modifies the file access property list to use the #H5FD_HDFS driver.

  **Результат:** \herr_t

  SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pset_fapl_hdfs(fapl_id := input_fapl_id; fa := input_fa)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5FDhdfs.c:559](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDhdfs.c#L559) · [H5FDhdfs.h:106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDhdfs.h#L106)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_a1365e8796df1e5f).

- [`document\hdf5\H5Pset_fapl_ioc`](../../docs/core_catalog/bindings/document.lm2#L45888)

  H5Pset_fapl_ioc() modifies the File Access Property List to use the #H5FD_IOC driver.

  **Результат:** \herr_t

  SUCCEED/FAIL
  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pset_fapl_ioc(fapl_id := input_fapl_id; vfd_config := input_vfd_config)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5FDioc.c:304](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDsubfiling/H5FDioc.c#L304) · [H5FDioc.h:129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDsubfiling/H5FDioc.h#L129)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_8890d6cbd20222c7).

- [`document\hdf5\H5Pset_fapl_log`](../../docs/core_catalog/bindings/document.lm2#L42081)

  H5Pset_fapl_log() modifies the file access property list to use the logging driver, #H5FD_LOG. The logging virtual file driver (VFD) is a clone of the standard SEC2 (#H5FD_SEC2) driver with additional facilities for logging VFD metrics and activity to a file.

  **Результат:** \herr_t

  SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pset_fapl_log(fapl_id := input_fapl_id; logfile := input_logfile; flags := input_flags; buf_size := input_buf_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5FDlog.c:248](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDlog.c#L248) · [H5FDlog.h:98](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDlog.h#L98)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_445019f7f08459b6).

- [`document\hdf5\H5Pset_fapl_mirror`](../../docs/core_catalog/bindings/document.lm2#L45955)

  H5Pset_fapl_mirror() modifies the file access property list to use the #H5FD_MIRROR driver.

  **Результат:** \herr_t

  SUCCEED/FAIL
  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pset_fapl_mirror(fapl_id := input_fapl_id; fa := input_fa)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5FDmirror.c:1268](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDmirror.c#L1268) · [H5FDmirror.h:101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDmirror.h#L101)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_ec440af50abd95f0).

- [`document\hdf5\H5Pset_fapl_mpio`](../../docs/core_catalog/bindings/document.lm2#L39937)

  H5Pset_fapl_mpio() stores the user-supplied MPI IO parameters \p comm, for communicator, and `info`, for information, in the file access property list `fapl_id.` That property list can then be used to create and/or open a file.

  **Результат:** \herr_t

  Success:    Non-negative
  Failure:    Negative

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pset_fapl_mpio(fapl_id := input_fapl_id; comm := input_comm; info := input_info)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5FDmpio.c:391](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDmpio.c#L391) · [H5FDmpio.h:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDmpio.h#L55)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_1f72049abd7aa781).

- [`document\hdf5\H5Pset_fapl_multi`](../../docs/core_catalog/bindings/document.lm2#L41365)

  H5Pset_fapl_multi() sets the file access property list `fapl_id` to use the multi-file driver.

  **Результат:** \herr_t

  Success:    Non-negative

  Failure:    Negative

  -------------------------------------------------------------------------

  **Пример из документации:**

  ```c
  H5FD_mem_t mt, memb_map[H5FD_MEM_NTYPES];
  hid_t memb_fapl[H5FD_MEM_NTYPES];
  const char *memb[H5FD_MEM_NTYPES];
  haddr_t memb_addr[H5FD_MEM_NTYPES];

  // The mapping...
  for (mt=0; mt<H5FD_MEM_NTYPES; mt++) {
    memb_map[mt] = H5FD_MEM_SUPER;
  }
  memb_map[H5FD_MEM_DRAW] = H5FD_MEM_DRAW;

  // Member information
  memb_fapl[H5FD_MEM_SUPER] = H5P_DEFAULT;
  memb_name[H5FD_MEM_SUPER] = "%s.meta";
  memb_addr[H5FD_MEM_SUPER] = 0;

  memb_fapl[H5FD_MEM_DRAW] = H5P_DEFAULT;
  memb_name[H5FD_MEM_DRAW] = "%s.raw";
  memb_addr[H5FD_MEM_DRAW] = HADDR_MAX/2;

  hid_t fapl = H5Pcreate(H5P_FILE_ACCESS);
  H5Pset_fapl_multi(fapl, memb_map, memb_fapl,
                    memb_name, memb_addr, true);
  ```

  Example included in the pinned source documentation; not executed here.

  Источник: [H5FDmulti.c:221](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDmulti.c#L221) · [H5FDmulti.h:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDmulti.h#L35)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_e91f2858a48ec7d0).

- [`document\hdf5\H5Pset_fapl_onion`](../../docs/core_catalog/bindings/document.lm2#L41381)

  -------------------------------------------------------------------------- H5Pset_fapl_onion() sets the structure H5FD_onion_fapl_info_t for the file access property list that is set for the onion VFD driver.

  **Результат:** \herr_t

  Success: Non-negative value (SUCCEED).
  Failure: Negative value (FAIL).
  -----------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pset_fapl_onion(fapl_id := input_fapl_id; fa := input_fa)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5FDonion.c:298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDonion.c#L298) · [H5FDonion.h:144](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDonion.h#L144)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_a83583a781106f70).

- [`document\hdf5\H5Pset_fapl_ros3`](../../docs/core_catalog/bindings/document.lm2#L41395)

  ------------------------------------------------------------------------- Function: H5Pset_fapl_ros3

  **Результат:** \herr_t

  SUCCEED/FAIL
  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pset_fapl_ros3(fapl_id := input_fapl_id; fa := input_fa)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5FDros3.c:420](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDros3.c#L420) · [H5FDros3.h:294](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDros3.h#L294)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_25c4d6428b1afe4c).

- [`document\hdf5\H5Pset_fapl_ros3_block_caching`](../../docs/core_catalog/bindings/document.lm2#L48500)

  H5Pset_fapl_ros3_block_caching() sets parameters that control how the #H5FD_ROS3 driver caches I/O to reduce requests to S3. By default, the #H5FD_ROS3 driver performs I/O in large, fixed-size (#HDF5_ROS3_VFD_DEFAULT_BLOCK_SIZE bytes, by default) blocks which are cached in memory and used to serve I/O requests. This function can be used to modify the default parameters to better suit a particular I/O pattern.

  **Результат:** SUCCEED/FAIL
  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pset_fapl_ros3_block_caching(fapl_id := input_fapl_id; block_size := input_block_size; block_cache_size := input_block_cache_size; lock_superblock := input_lock_superblock)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5FDros3.c:1050](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDros3.c#L1050) · [H5FDros3.h:424](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDros3.h#L424)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_ce4dff3e40e94fa7).

- [`document\hdf5\H5Pset_fapl_ros3_endpoint`](../../docs/core_catalog/bindings/document.lm2#L41528)

  H5Pset_fapl_ros3_endpoint() modifies an existing File Access Property List which is used by #H5FD_ROS3 driver by adding or updating the endpoint URL of the property list. When not specified, the #H5FD_ROS3 driver uses the standard s3.<region-code>.amazonaws.com, unless an alternative endpoint URL is specified in the AWS_ENDPOINT_URL_S3 or AWS_ENDPOINT_URL environment variable. Be aware, to set the endpoint first you need to create a proper File Access Property List using H5Pset_fapl_ros3() and use this list as input argument of the function H5Pset_fapl_ros3_endpoint().

  **Результат:** \herr_t

  Non-negative on success/Negative on failure
  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pset_fapl_ros3_endpoint(fapl_id := input_fapl_id; endpoint := input_endpoint)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5FDros3.c:924](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDros3.c#L924) · [H5FDros3.h:365](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDros3.h#L365)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_87232d12a080b40a).

- [`document\hdf5\H5Pset_fapl_ros3_token`](../../docs/core_catalog/bindings/document.lm2#L41544)

  H5Pset_fapl_ros3_token() modifies an existing File Access Property List which is used by #H5FD_ROS3 driver by adding or updating the session/security token of the property list. Be aware, to set the token first you need to create a proper File Access Property List using H5Pset_fapl_ros() and use this list as input argument of the function H5Pset_fapl_ros3_token().

  **Результат:** \herr_t

  Non-negative on success/Negative on failure
  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pset_fapl_ros3_token(fapl_id := input_fapl_id; token := input_token)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5FDros3.c:767](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDros3.c#L767) · [H5FDros3.h:328](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDros3.h#L328)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_a5decdc7de1a0573).

- [`document\hdf5\H5Pset_fapl_sec2`](../../docs/core_catalog/bindings/document.lm2#L36679)

  ------------------------------------------------------------------------- Function: H5Pset_fapl_sec2

  **Результат:** SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pset_fapl_sec2(fapl_id := input_fapl_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5FDsec2.c:207](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDsec2.c#L207) · [H5FDsec2.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDsec2.h#L39)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_85f37aa27b00ce41).

- [`document\hdf5\H5Pset_fapl_split`](../../docs/core_catalog/bindings/document.lm2#L43304)

  H5Pset_fapl_split() is a compatibility function that enables the multi-file driver to emulate the split driver from HDF5 Releases 1.0 and 1.2. The split file driver stored metadata and raw data in separate files but provided no mechanism for separating types of metadata.

  **Результат:** \herr_t

  Success:    0

  Failure:    -1

  -------------------------------------------------------------------------

  **Пример из документации:**

  ```c
  // Example 1: Both metadata and raw data files are in the same
  //            directory. Use Station1-m.h5 and Station1-r.h5 as
  //            the metadata and raw data files.
  hid_t fapl, fid;
  fapl = H5Pcreate(H5P_FILE_ACCESS);
  H5Pset_fapl_split(fapl, "-m.h5", H5P_DEFAULT, "-r.h5", H5P_DEFAULT);
  fid=H5Fcreate("Station1",H5F_ACC_TRUNC,H5P_DEFAULT,fapl);

  // Example 2: metadata and raw data files are in different
  //            directories.  Use PointA-m.h5 and /pfs/PointA-r.h5 as
  //            the metadata and raw data files.
  hid_t fapl, fid;
  fapl = H5Pcreate(H5P_FILE_ACCESS);
  H5Pset_fapl_split(fapl, "-m.h5", H5P_DEFAULT, "/pfs/%s-r.h5", H5P_DEFAULT);
  fid=H5Fcreate("PointA",H5F_ACC_TRUNC,H5P_DEFAULT,fapl);
  ```

  Example included in the pinned source documentation; not executed here.

  Источник: [H5FDmulti.c:192](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDmulti.c#L192) · [H5FDmulti.h:189](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDmulti.h#L189)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_b5dfd45641e69d9a).

- [`document\hdf5\H5Pset_fapl_splitter`](../../docs/core_catalog/bindings/document.lm2#L46020)

  H5Pset_fapl_splitter() sets the file access property list identifier, fapl_id, to use the splitter driver.

  **Результат:** \herr_t

  SUCCEED/FAIL
  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pset_fapl_splitter(fapl_id := input_fapl_id; config_ptr := input_config_ptr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5FDsplitter.c:250](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDsplitter.c#L250) · [H5FDsplitter.h:72](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDsplitter.h#L72)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_f5e786bafdc5cae1).

- [`document\hdf5\H5Pset_fapl_stdio`](../../docs/core_catalog/bindings/document.lm2#L36687)

  ------------------------------------------------------------------------- Function: H5Pset_fapl_stdio

  **Результат:** Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pset_fapl_stdio(fapl_id := input_fapl_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5FDstdio.c:255](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDstdio.c#L255) · [H5FDstdio.h:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDstdio.h#L35)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_bfa7150faa909c2a).

- [`document\hdf5\H5Pset_fapl_subfiling`](../../docs/core_catalog/bindings/document.lm2#L41410)

  H5Pset_fapl_subfiling() modifies the File Access Property List to use the #H5FD_SUBFILING driver.

  **Результат:** \herr_t

  SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pset_fapl_subfiling(fapl_id := input_fapl_id; vfd_config := input_vfd_config)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5FDsubfiling.c:428](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDsubfiling/H5FDsubfiling.c#L428) · [H5FDsubfiling.h:332](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDsubfiling/H5FDsubfiling.h#L332)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_51c4da2d5a1c683a).

- [`document\hdf5\H5Pset_fapl_windows`](../../docs/core_catalog/bindings/document.lm2#L36695)

  ------------------------------------------------------------------------- Function: H5Pset_fapl_windows

  **Результат:** Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pset_fapl_windows(fapl_id := input_fapl_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5FDwindows.c:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDwindows.c#L25) · [H5FDwindows.h:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDwindows.h#L34)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_64039ee07a212183).

### Размещение, блоки и фильтры

| Аргументы | Назначение и использование |
| --- | --- |
| `name` | Имя объекта/атрибута или путь; src/dst и old/new различают исходное и новое имя. Имя задаётся относительно соответствующего loc_id. |
| `type_id` | Идентификатор типа значения. Mem_type_id описывает представление в памяти, отдельно от типа хранения dataset. |
| `plist_id`, `dcpl_id`, `dapl_id` | Property lists для создания, доступа и передачи данных. Передают список класса, который указан данным аргументом: например fapl — доступ к файлу, dxpl — передача dataset. |
| `op_data`, `func` | Callback обхода/преобразования и передаваемое ему пользовательское состояние. Callback получает сведения о текущем объекте по своему контракту. |
| `cd_nelmts`, `cd_values`, `flags`, `filter`, `dim`, `fill_time`, `alloc_time`, `value` | Размеры chunk, фильтр и массив его параметров, уровень сжатия и режим заполнения/выделения. Значение fill передают с type_id. |

- [`document\hdf5\H5Pall_filters_avail`](../../docs/core_catalog/bindings/document.lm2#L37358)

  1.8.5 Function extended to work with group creation property lists.

  **Результат:** Success:    true if all filters available, false if one or
  more filters not currently available.
  Failure:    FAIL on error

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pall_filters_avail(plist_id := input_plist_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Pocpl.c:917](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pocpl.c#L917) · [H5Ppublic.h:1975](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L1975)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_bfc9d9864bfd4502).

- [`document\hdf5\H5Pfill_value_defined`](../../docs/core_catalog/bindings/document.lm2#L45683)

  H5Pfill_value_defined() determines whether a fill value is defined in the dataset creation property list `plist.` Valid values returned in status are as follows:

  **Результат:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pfill_value_defined(plist := input_plist; status := input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Pdcpl.c:3374](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pdcpl.c#L3374) · [H5Ppublic.h:5887](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L5887)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_b423843e91771bb1).

- [`document\hdf5\H5Pget_alloc_time`](../../docs/core_catalog/bindings/document.lm2#L45640)

  H5Pget_alloc_time() retrieves the timing for allocating storage space for a dataset's raw data. This property is set in the dataset creation property list `plist_id.` The timing setting is returned in `alloc_time` as one of the following values:

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pget_alloc_time(plist_id := input_plist_id; alloc_time := input_alloc_time)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Ppublic.h:5920](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L5920) · [H5Ppublic.h:5967](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L5967)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_ce034d0de3d62768).

- [`document\hdf5\H5Pget_chunk`](../../docs/core_catalog/bindings/document.lm2#L45296)

  H5Pget_chunk() retrieves the size of chunks for the raw data of a chunked layout dataset. This function is only valid for dataset creation property lists. At most, `max_ndims` elements of `dim` will be initialized.

  **Результат:** Returns chunk dimensionality if successful;
  otherwise returns a negative value.

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pget_chunk(plist_id := input_plist_id; max_ndims := input_max_ndims; dim := input_dim)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Ppublic.h:5968](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L5968) · [H5Ppublic.h:5989](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L5989)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_55fd136050832bba).

- [`document\hdf5\H5Pget_chunk_cache`](../../docs/core_catalog/bindings/document.lm2#L47668)

  H5Pget_chunk_cache() retrieves the number of chunk slots in the raw data chunk cache hash table, the maximum possible number of bytes in the raw data chunk cache, and the preemption policy value.

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pget_chunk_cache(dapl_id := input_dapl_id; rdcc_nslots := input_rdcc_nslots; rdcc_nbytes := input_rdcc_nbytes; rdcc_w0 := input_rdcc_w0)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Ppublic.h:7343](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L7343) · [H5Ppublic.h:7373](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L7373)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_762e75df3d158d30).

- [`document\hdf5\H5Pget_chunk_opts`](../../docs/core_catalog/bindings/document.lm2#L47947)

  H5Pget_chunk_opts() retrieves the edge chunk option setting stored in the dataset creation property list `plist_id.`

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pget_chunk_opts(plist_id := input_plist_id; opts := input_opts)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Ppublic.h:5990](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L5990) · [H5Ppublic.h:6015](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L6015)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_02770b92c5284250).

- [`document\hdf5\H5Pget_external`](../../docs/core_catalog/bindings/document.lm2#L49259)

  H5Pget_external() returns information about an external file. The external file is specified by its index, `idx`, which is a number from zero to N-1, where N is the value returned by H5Pget_external_count(). At most `name_size` characters are copied into the `name` array. If the external file name is longer than `name_size` with the null terminator, the return value is not null terminated (similar to strncpy()).

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pget_external(plist_id := input_plist_id; idx := input_idx; name_size := input_name_size; name := input_name; offset := input_offset; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Ppublic.h:6073](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L6073) · [H5Ppublic.h:6110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L6110)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_3ad5beb765137509).

- [`document\hdf5\H5Pget_external_count`](../../docs/core_catalog/bindings/document.lm2#L37386)

  ------------------------------------------------------------------------- Function: H5Pget_external_count

  **Результат:** Success:	Number of external files

  Failure:	Negative

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pget_external_count(plist_id := input_plist_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Pdcpl.c:2776](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pdcpl.c#L2776) · [H5Ppublic.h:6112](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L6112)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_1de738d357c04e3b).

- [`document\hdf5\H5Pget_fill_time`](../../docs/core_catalog/bindings/document.lm2#L45667)

  H5Pget_fill_time() examines the dataset creation property list plist_id to determine when fill values are to be written to a dataset. Valid values returned in `fill_time` are as follows:

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pget_fill_time(plist_id := input_plist_id; fill_time := input_fill_time)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Ppublic.h:6129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L6129) · [H5Ppublic.h:6172](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L6172)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_be646090f00f23da).

- [`document\hdf5\H5Pget_fill_value`](../../docs/core_catalog/bindings/document.lm2#L40823)

  value H5Pget_fill_value() returns the dataset fill value defined in the dataset creation property list `plist_id.` The fill value is returned through the `value` pointer and will be converted to the datatype specified by `type_id.` This datatype may differ from the fill value datatype in the property list, but the HDF5 library must be able to convert between the two datatypes.

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pget_fill_value(plist_id := input_plist_id; type_id := input_type_id; value := input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Ppublic.h:6173](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L6173) · [H5Ppublic.h:6209](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L6209)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_02de394fb483fee3).

- [`document\hdf5\H5Pget_filter1`](../../docs/core_catalog/bindings/document.lm2#L49102)

  H5Pget_filter1() returns information about a filter, specified by its filter number, in a filter pipeline, specified by the property list with which it is associated.

  **Результат:** Returns the filter identifier if successful;  Otherwise returns
  a negative value. See: #H5Z_filter_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pget_filter1(plist_id := input_plist_id; filter := input_filter; flags := input_flags; cd_nelmts := input_cd_nelmts; cd_values := input_cd_values; namelen := input_namelen; name := input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Ppublic.h:10420](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L10420) · [H5Ppublic.h:10475](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L10475)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_4fc4faf838eab19e).

- [`document\hdf5\H5Pget_filter2`](../../docs/core_catalog/bindings/document.lm2#L49134)

  H5Pget_filter2() returns information about a filter specified by its filter number, in a filter pipeline specified by the property list with which it is associated.

  **Результат:** Returns a negative value on failure, and the filter identifier
  if successful (see #H5Z_filter_t):
  - #H5Z_FILTER_DEFLATE     Data compression filter,
  employing the gzip algorithm
  - #H5Z_FILTER_SHUFFLE     Data shuffling filter
  - #H5Z_FILTER_FLETCHER32  Error detection filter, employing the
  Fletcher32 checksum algorithm
  - #H5Z_FILTER_SZIP        Data compression filter, employing the
  SZIP algorithm
  - #H5Z_FILTER_NBIT        Data compression filter, employing the
  N-bit algorithm
  - #H5Z_FILTER_SCALEOFFSET Data compression filter, employing the
  scale-offset algorithm

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pget_filter2(plist_id := input_plist_id; idx := input_idx; flags := input_flags; cd_nelmts := input_cd_nelmts; cd_values := input_cd_values; namelen := input_namelen; name := input_name; filter_config := input_filter_config)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Ppublic.h:2075](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L2075) · [H5Ppublic.h:2136](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L2136)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_db838ca24061b40b).

- [`document\hdf5\H5Pget_filter_by_id1`](../../docs/core_catalog/bindings/document.lm2#L39647)

  H5Pget_filter_by_id1() returns information about a filter, specified in `id`, a filter identifier.

  **Результат:** Returns a non-negative value if successful;  Otherwise returns
  a negative value.

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pget_filter_by_id1(plist_id := input_plist_id; id := input_id; flags := input_flags; cd_nelmts := input_cd_nelmts; cd_values := input_cd_values; namelen := input_namelen; name := input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Ppublic.h:10478](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L10478) · [H5Ppublic.h:10532](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L10532)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_294fa83d295d95bf).

- [`document\hdf5\H5Pget_filter_by_id2`](../../docs/core_catalog/bindings/document.lm2#L39623)

  H5Pget_filter_by_id2() returns information about the filter specified in `filter_id`, a filter identifier.

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pget_filter_by_id2(plist_id := input_plist_id; filter_id := input_filter_id; flags := input_flags; cd_nelmts := input_cd_nelmts; cd_values := input_cd_values; namelen := input_namelen; name := input_name; filter_config := input_filter_config)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Ppublic.h:2139](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L2139) · [H5Ppublic.h:2194](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L2194)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_a3607476dd3a0206).

- [`document\hdf5\H5Pget_layout`](../../docs/core_catalog/bindings/document.lm2#L37278)

  1.10.0 #H5D_VIRTUAL added in this release.

  **Результат:** Success:	The layout type

  Failure:	H5D_LAYOUT_ERROR (negative)

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pget_layout(plist_id := input_plist_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Pdcpl.c:1956](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pdcpl.c#L1956) · [H5Ppublic.h:6210](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L6210)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_560f15d0e02a24bd).

- [`document\hdf5\H5Pget_nfilters`](../../docs/core_catalog/bindings/document.lm2#L37394)

  ------------------------------------------------------------------------- Function: H5Pget_nfilters

  **Результат:** Success:    Number of filters or zero if there are none.

  Failure:    Negative

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pget_nfilters(plist_id := input_plist_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Pocpl.c:685](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pocpl.c#L685) · [H5Ppublic.h:2197](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L2197)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_79220331d46095d3).

- [`document\hdf5\H5Pget_virtual_count`](../../docs/core_catalog/bindings/document.lm2#L47466)

  H5Pget_virtual_count() gets the number of mappings for a virtual dataset that has the creation property list specified by `dcpl_id.`

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pget_virtual_count(dcpl_id := input_dcpl_id; count := input_count)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Ppublic.h:6245](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L6245) · [H5Ppublic.h:6264](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L6264)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_9f1eb96f0da15501).

- [`document\hdf5\H5Pget_virtual_dsetname`](../../docs/core_catalog/bindings/document.lm2#L48423)

  H5Pget_virtual_dsetname() takes the dataset creation property list for the virtual dataset, `dcpl_id`, the mapping index, index, the size of the dataset name for a source dataset, size, and retrieves the name of the source dataset used in the mapping.

  **Результат:** Returns the length of the dataset name if successful;
  otherwise returns a negative value.

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pget_virtual_dsetname(dcpl_id := input_dcpl_id; index := input_index; name := input_name; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Ppublic.h:6265](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L6265) · [H5Ppublic.h:6300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L6300)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_4fcce685634f382a).

- [`document\hdf5\H5Pget_virtual_filename`](../../docs/core_catalog/bindings/document.lm2#L48437)

  H5Pget_virtual_filename() takes the dataset creation property list for the virtual dataset, `dcpl_id`, the mapping index, index, the size of the filename for a source dataset, size, and retrieves the name of the file for a source dataset used in the mapping.

  **Результат:** Returns the length of the filename if successful; otherwise
  returns a negative value.

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pget_virtual_filename(dcpl_id := input_dcpl_id; index := input_index; name := input_name; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Ppublic.h:6301](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L6301) · [H5Ppublic.h:6337](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L6337)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_dbd4476ee1273b55).

- [`document\hdf5\H5Pget_virtual_prefix`](../../docs/core_catalog/bindings/document.lm2#L47154)

  H5Pget_virtual_prefix() retrieves the prefix applied to the path of any VDS source files traversed.

  **Результат:** If successful, returns a non-negative value specifying the size
  in bytes of the prefix without the NULL terminator; otherwise
  returns a negative value.

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pget_virtual_prefix(dapl_id := input_dapl_id; prefix := input_prefix; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Ppublic.h:7415](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L7415) · [H5Ppublic.h:7448](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L7448)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_2226dcec307636c1).

- [`document\hdf5\H5Pget_virtual_printf_gap`](../../docs/core_catalog/bindings/document.lm2#L46759)

  H5Pget_virtual_printf_gap() returns the maximum number of missing printf-style files and/or datasets for determining the extent of an unlimited virtual dataaset, `gap_size`, using the access property list for the virtual dataset, `dapl_id.`

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pget_virtual_printf_gap(dapl_id := input_dapl_id; gap_size := input_gap_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Ppublic.h:7449](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L7449) · [H5Ppublic.h:7474](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L7474)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_8840ee1a0ac095c1).

- [`document\hdf5\H5Pget_virtual_spatial_tree`](../../docs/core_catalog/bindings/document.lm2#L46431)

  H5Pget_virtual_spatial_tree() retrieves the <i>use spatial tree</i> flag setting for the dataset creation property list `dcpl_id.` This setting determines whether a dataset created with the dataset creation property list `dcpl_id` will construct a spatial tree and use it in an attempt to optimize certain operations. The setting value is returned in the boolean pointer use_tree.

  **Результат:** \herr_t

  Failure: Negative value (FAIL)
  Success: Non-negative value (SUCCEED)

  -----------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pget_virtual_spatial_tree(dcpl_id := input_dcpl_id; use_tree := input_use_tree)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Pdapl.c:1559](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pdapl.c#L1559) · [H5Ppublic.h:6039](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L6039)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_4832d7e065e065f8).

- [`document\hdf5\H5Pget_virtual_srcspace`](../../docs/core_catalog/bindings/document.lm2#L48088)

  H5Pget_virtual_srcspace() takes the dataset creation property list for the virtual dataset, `dcpl_id`, and the mapping index, `index`, and returns a dataspace identifier for the selection within the source dataset used in the mapping.

  **Результат:** \hid_t{valid dataspace identifier}

  Returns a dataspace identifier if successful; otherwise
  returns a negative value.

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pget_virtual_srcspace(dcpl_id := input_dcpl_id; index := input_index)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Pdcpl.c:2402](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pdcpl.c#L2402) · [H5Ppublic.h:6338](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L6338)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_d4b4032130a1b330).

- [`document\hdf5\H5Pget_virtual_view`](../../docs/core_catalog/bindings/document.lm2#L45761)

  dapl_id

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pget_virtual_view(dapl_id := input_dapl_id; view := input_view)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Ppublic.h:7475](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L7475) · [H5Ppublic.h:7495](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L7495)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_8dd681922ce78915).

- [`document\hdf5\H5Pget_virtual_vspace`](../../docs/core_catalog/bindings/document.lm2#L48100)

  H5Pget_virtual_vspace() takes the dataset creation property list for the virtual dataset, `dcpl_id`, and the mapping index, `index`, and returns a dataspace identifier for the selection within the virtual dataset used in the mapping.

  **Результат:** \hid_t{valid dataspace identifier}

  Returns a dataspace identifier if successful; otherwise
  returns a negative value.

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pget_virtual_vspace(dcpl_id := input_dcpl_id; index := input_index)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Pdcpl.c:2349](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pdcpl.c#L2349) · [H5Ppublic.h:6363](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L6363)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_96e268233d36a46a).

- [`document\hdf5\H5Pmodify_filter`](../../docs/core_catalog/bindings/document.lm2#L39668)

  H5Pmodify_filter() modifies the specified `filter` in the filter pipeline. `plist_id` must be a dataset or group creation property list.

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pmodify_filter(plist_id := input_plist_id; filter := input_filter; flags := input_flags; cd_nelmts := input_cd_nelmts; cd_values := input_cd_values)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Ppublic.h:2254](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L2254) · [H5Ppublic.h:2281](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L2281)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_1701c90f80f656d0).

- [`document\hdf5\H5Premove_filter`](../../docs/core_catalog/bindings/document.lm2#L39597)

  H5Premove_filter() removes the specified `filter` from the filter pipeline in the dataset or group creation property list `plist_id.`

  **Результат:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Premove_filter(plist_id := input_plist_id; filter := input_filter)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Pocpl.c:986](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pocpl.c#L986) · [H5Ppublic.h:2283](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L2283)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_dfc9f9ddf8bb5cab).

- [`document\hdf5\H5Pset_alloc_time`](../../docs/core_catalog/bindings/document.lm2#L38605)

  H5Pset_alloc_time() sets up the timing for the allocation of storage space for a dataset's raw data. This property is set in the dataset creation property list `plist_id.` Timing is specified in `alloc_time` with one of the following values:

  **Результат:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pset_alloc_time(plist_id := input_plist_id; alloc_time := input_alloc_time)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Pdcpl.c:3405](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pdcpl.c#L3405) · [H5Ppublic.h:6388](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L6388)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_ccefdad4d7b8937e).

- [`document\hdf5\H5Pset_chunk`](../../docs/core_catalog/bindings/document.lm2#L45313)

  H5Pset_chunk() sets the size of the chunks used to store a chunked layout dataset. This function is only valid for dataset creation property lists.

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pset_chunk(plist_id := input_plist_id; ndims := input_ndims; dim := input_dim)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Ppublic.h:6446](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L6446) · [H5Ppublic.h:6495](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L6495)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_445236f296ebe132).

- [`document\hdf5\H5Pset_chunk_cache`](../../docs/core_catalog/bindings/document.lm2#L48537)

  H5Pset_chunk_cache() sets the number of elements, the total number of bytes, and the preemption policy value in the raw data chunk cache on a dataset access property list. After calling this function, the values set in the property list will override the values in the file's file access property list.

  **Результат:** \herr_t

  Non-negative on success/Negative on failure
  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pset_chunk_cache(dapl_id := input_dapl_id; rdcc_nslots := input_rdcc_nslots; rdcc_nbytes := input_rdcc_nbytes; rdcc_w0 := input_rdcc_w0)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Pdapl.c:746](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pdapl.c#L746) · [H5Ppublic.h:7572](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L7572)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_fc08e2e98a73a54c).

- [`document\hdf5\H5Pset_chunk_opts`](../../docs/core_catalog/bindings/document.lm2#L48908)

  #H5D_CHUNK_DONT_FILTER_PARTIAL_CHUNKS When enabled, filters are not applied to partial edge chunks. When disabled, partial edge chunks are filtered. Enabling this option will improve performance when appending to the dataset and, when compression filters are used, prevent reallocation of these chunks. Datasets created with this option enabled will be inaccessible with HDF5 library versions before Release 1.10. Default: `Disabled` 0 (zero) Disables option; partial edge chunks will be compressed.

  **Результат:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pset_chunk_opts(plist_id := input_plist_id; opts := input_opts)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Pdcpl.c:2604](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pdcpl.c#L2604) · [H5Ppublic.h:6496](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L6496)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_72049c3208f9d210).

- [`document\hdf5\H5Pset_deflate`](../../docs/core_catalog/bindings/document.lm2#L48875)

  H5Pset_deflate() sets the deflate compression method and the compression level, `level`, for a dataset or group creation property list, `plist_id.`

  **Результат:** \herr_t

  \par_compr_note

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pset_deflate(plist_id := input_plist_id; level := input_level)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Pocpl.c:1028](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pocpl.c#L1028) · [H5Ppublic.h:2437](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L2437)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_bf5fd97f5dea898c).

- [`document\hdf5\H5Pset_external`](../../docs/core_catalog/bindings/document.lm2#L43850)

  The first call to H5Pset_external() sets the external storage property in the property list, thus designating that the dataset will be stored in one or more non-HDF5 file(s) external to the HDF5 file. This call also adds the file name as the first file in the list of external files. Subsequent calls to the function add the named file as the next file in the list.

  **Результат:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pset_external(plist_id := input_plist_id; name := input_name; offset := input_offset; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Pdcpl.c:2697](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pdcpl.c#L2697) · [H5Ppublic.h:6594](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L6594)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_069fa8b347fc57c1).

- [`document\hdf5\H5Pset_fill_time`](../../docs/core_catalog/bindings/document.lm2#L38621)

  H5Pset_fill_time() sets up the timing for writing fill values to a dataset. This property is set in the dataset creation property list `plist_id.` Timing is specified in `fill_time` with one of the following values:

  **Результат:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pset_fill_time(plist_id := input_plist_id; fill_time := input_fill_time)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Pdcpl.c:3529](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pdcpl.c#L3529) · [H5Ppublic.h:6645](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L6645)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_b4e3a64e27d555c1).

- [`document\hdf5\H5Pset_fill_value`](../../docs/core_catalog/bindings/document.lm2#L40635)

  H5Pset_fill_value() sets the fill value for a dataset in the dataset creation property list. `value` is interpreted as being of datatype `type_id.` This datatype may differ from that of the dataset, but the HDF5 library must be able to convert `value` to the dataset datatype when the dataset is created.

  **Результат:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pset_fill_value(plist_id := input_plist_id; type_id := input_type_id; value := input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Pdcpl.c:3081](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pdcpl.c#L3081) · [H5Ppublic.h:6687](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L6687)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_ec0ec699f864c6a6).

- [`document\hdf5\H5Pset_filter`](../../docs/core_catalog/bindings/document.lm2#L39680)

  H5Pset_filter() adds the specified `filter` identifier and corresponding properties to the end of an output filter pipeline.

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pset_filter(plist_id := input_plist_id; filter := input_filter; flags := input_flags; cd_nelmts := input_cd_nelmts; cd_values := input_cd_values)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Ppublic.h:2495](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L2495) · [H5Ppublic.h:2761](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L2761)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_4ad62bb2b585eb8c).

- [`document\hdf5\H5Pset_filter_callback`](../../docs/core_catalog/bindings/document.lm2#L39581)

  H5Pset_filter_callback() sets the user-defined filter callback function `func` in the dataset transfer property list `plist_id.`

  **Результат:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pset_filter_callback(plist_id := input_plist_id; func := input_func; op_data := input_op_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Pdxpl.c:1307](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pdxpl.c#L1307) · [H5Ppublic.h:8228](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L8228)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_ecb2af2043b683ee).

- [`document\hdf5\H5Pset_fletcher32`](../../docs/core_catalog/bindings/document.lm2#L37330)

  1.8.5 Function extended to work with group creation property lists. 1.6.3 Error in checksum calculation on little-endian systems corrected in this release.

  **Результат:** Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pset_fletcher32(plist_id := input_plist_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Pocpl.c:1076](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pocpl.c#L1076) · [H5Ppublic.h:2763](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L2763)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_34c4cf1ba8885dbb).

- [`document\hdf5\H5Pset_layout`](../../docs/core_catalog/bindings/document.lm2#L38637)

  H5Pset_layout() sets the type of storage used to store the raw data for a dataset. This function is only valid for dataset creation property lists.

  **Результат:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pset_layout(plist_id := input_plist_id; layout := input_layout)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Pdcpl.c:1898](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pdcpl.c#L1898) · [H5Ppublic.h:6773](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L6773)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_7164b772c71a6eb9).

- [`document\hdf5\H5Pset_scaleoffset`](../../docs/core_catalog/bindings/document.lm2#L39563)

  H5Pset_scaleoffset() sets the scale-offset filter, #H5Z_FILTER_SCALEOFFSET, for a dataset.

  **Результат:** \herr_t

  \par_compr_note

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pset_scaleoffset(plist_id := input_plist_id; scale_type := input_scale_type; scale_factor := input_scale_factor)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Pdcpl.c:3010](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pdcpl.c#L3010) · [H5Ppublic.h:6902](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L6902)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_695a1cda07a3356d).

- [`document\hdf5\H5Pset_shuffle`](../../docs/core_catalog/bindings/document.lm2#L37346)

  ------------------------------------------------------------------------- Function: H5Pset_shuffle

  **Результат:** Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pset_shuffle(plist_id := input_plist_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Pdcpl.c:2932](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pdcpl.c#L2932) · [H5Ppublic.h:6737](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L6737)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_ddd97151353fae5a).

- [`document\hdf5\H5Pset_szip`](../../docs/core_catalog/bindings/document.lm2#L49360)

  ------------------------------------------------------------------------- Function: H5Pset_szip

  **Результат:** Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pset_szip(plist_id := input_plist_id; options_mask := input_options_mask; pixels_per_block := input_pixels_per_block)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Pdcpl.c:2865](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pdcpl.c#L2865) · [H5Ppublic.h:7168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L7168)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_12f7bb9990a1241d).

- [`document\hdf5\H5Pset_virtual`](../../docs/core_catalog/bindings/document.lm2#L40496)

  src_file_name. The dataset might not exist yet. The dataset name can be specified using a C-style `printf` statement as described below. H5Pset_virtual() maps elements of the virtual dataset (VDS) described by the virtual dataspace identifier `vspace_id` to the elements of the source dataset described by the source dataset dataspace identifier `src_space_id.` The source dataset is identified by the name of the file where it is located, src_file_name, and the name of the dataset, `src_dset_name.`

  **Результат:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pset_virtual(dcpl_id := input_dcpl_id; vspace_id := input_vspace_id; src_file_name := input_src_file_name; src_dset_name := input_src_dset_name; src_space_id := input_src_space_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Pdcpl.c:2093](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pdcpl.c#L2093) · [H5Ppublic.h:7170](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L7170)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_b85f80eea091d7bb).

- [`document\hdf5\H5Pset_virtual_prefix`](../../docs/core_catalog/bindings/document.lm2#L41478)

  H5Pset_virtual_prefix() sets the prefix to be applied to the path of any VDS source files traversed. The prefix is prepended to the filename stored in the VDS virtual file, set with H5Pset_virtual().

  **Результат:** \herr_t

  Non-negative on success/Negative on failure
  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pset_virtual_prefix(dapl_id := input_dapl_id; prefix := input_prefix)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Pdapl.c:1471](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pdapl.c#L1471) · [H5Ppublic.h:7760](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L7760)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_7a3f67c135f8cb93).

- [`document\hdf5\H5Pset_virtual_printf_gap`](../../docs/core_catalog/bindings/document.lm2#L40998)

  H5Pset_virtual_printf_gap() sets the access property list for the virtual dataset, `dapl_id`, to instruct the library to stop looking for the mapped data stored in the files and/or datasets with the printf-style names after not finding gap_size files and/or datasets. The found source files and datasets will determine the extent of the unlimited virtual dataset with the printf-style mappings.

  **Результат:** \herr_t

  Non-negative on success/Negative on failure
  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pset_virtual_printf_gap(dapl_id := input_dapl_id; gap_size := input_gap_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Pdapl.c:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pdapl.c#L1195) · [H5Ppublic.h:7786](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L7786)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_07974b37e92f6369).

- [`document\hdf5\H5Pset_virtual_spatial_tree`](../../docs/core_catalog/bindings/document.lm2#L39981)

  H5Pset_virtual_spatial_tree() sets the use-tree flag for the dataset creation property list `dcpl_id.` Datasets created with the dataset creation property list `dcpl_id` will construct a spatial tree and use it in an attempt to optimize intersection-check operations on mappings when `use_tree` is set to true.

  **Результат:** \herr_t

  Failure: Negative value (FAIL)
  Success: Non-negative value (SUCCEED)

  -----------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pset_virtual_spatial_tree(dcpl_id := input_dcpl_id; use_tree := input_use_tree)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Pdapl.c:1608](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pdapl.c#L1608) · [H5Ppublic.h:6563](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L6563)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_88c150cdd15b5f83).

- [`document\hdf5\H5Pset_virtual_view`](../../docs/core_catalog/bindings/document.lm2#L38669)

  H5Pset_virtual_view() takes the access property list for the virtual dataset, `dapl_id`, and the flag, `view`, and sets the VDS view according to the flag value.

  **Результат:** \herr_t

  Non-negative on success/Negative on failure
  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pset_virtual_view(dapl_id := input_dapl_id; view := input_view)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Pdapl.c:1061](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pdapl.c#L1061) · [H5Ppublic.h:7828](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L7828)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_6865cd34bcebcca2).

### Cache и буферизация

| Аргументы | Назначение и использование |
| --- | --- |
| `plist_id`, `fapl_id` | Property lists для создания, доступа и передачи данных. Передают список класса, который указан данным аргументом: например fapl — доступ к файлу, dxpl — передача dataset. |
| `size`, `rdcc_nslots`, `rdcc_nbytes`, `rdcc_w0`, `threshold`, `alignment`, `tconv`, `bkg` | Ёмкость cache/буфера, число хеш-слотов и политика вытеснения; threshold/alignment задают выравнивание, tconv/bkg — рабочую память преобразования типов. |

- [`document\hdf5\H5Pget_alignment`](../../docs/core_catalog/bindings/document.lm2#L46972)

  H5Pget_alignment() retrieves the current settings for alignment properties from a file access property list. The threshold and/or `alignment` pointers may be null pointers (NULL).

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pget_alignment(fapl_id := input_fapl_id; threshold := input_threshold; alignment := input_alignment)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Ppublic.h:3390](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L3390) · [H5Ppublic.h:3410](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L3410)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_8501c5765d22aec1).

- [`document\hdf5\H5Pget_all_coll_metadata_ops`](../../docs/core_catalog/bindings/document.lm2#L46567)

  H5Pget_all_coll_metadata_ops() retrieves the collective metadata read setting from the access property list `plist_id` into `is_collective.`

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pget_all_coll_metadata_ops(plist_id := input_plist_id; is_collective := input_is_collective)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Ppublic.h:5589](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L5589) · [H5Ppublic.h:5608](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L5608)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_5abb73e13b9bb8e2).

- [`document\hdf5\H5Pget_buffer`](../../docs/core_catalog/bindings/document.lm2#L47407)

  H5Pget_buffer() reads values previously set with H5Pset_buffer().

  **Результат:** Returns buffer size, in bytes, if successful; otherwise 0 on failure.

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pget_buffer(plist_id := input_plist_id; tconv := input_tconv; bkg := input_bkg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Ppublic.h:7888](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L7888) · [H5Ppublic.h:7910](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L7910)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_e693514357af6e12).

- [`document\hdf5\H5Pget_cache`](../../docs/core_catalog/bindings/document.lm2#L47359)

  H5Pget_cache() retrieves the maximum possible number of elements in the raw data chunk cache, the maximum possible number of bytes in the raw data chunk cache, and the preemption policy value.

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pget_cache(plist_id := input_plist_id; mdc_nelmts := input_mdc_nelmts; rdcc_nslots := input_rdcc_nslots; rdcc_nbytes := input_rdcc_nbytes; rdcc_w0 := input_rdcc_w0)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Ppublic.h:3411](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L3411) · [H5Ppublic.h:3445](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L3445)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_9e46fe4a7350f973).

- [`document\hdf5\H5Pget_coll_metadata_write`](../../docs/core_catalog/bindings/document.lm2#L46577)

  {Default mode:} Independent (\TText{0}) H5Pget_coll_metadata_write() retrieves the collective metadata write setting from the file access property into `is_collective.`

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pget_coll_metadata_write(plist_id := input_plist_id; is_collective := input_is_collective)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Ppublic.h:5638](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L5638) · [H5Ppublic.h:5656](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L5656)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_b1098cf0f63cb096).

- [`document\hdf5\H5Pget_elink_file_cache_size`](../../docs/core_catalog/bindings/document.lm2#L47901)

  H5Pget_elink_file_cache_size() retrieves the number of files that can be held open in an external link open file cache.

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pget_elink_file_cache_size(plist_id := input_plist_id; efc_size := input_efc_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Ppublic.h:3584](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L3584) · [H5Ppublic.h:3600](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L3600)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_f7a2c0659df534fa).

- [`document\hdf5\H5Pget_file_space_page_size`](../../docs/core_catalog/bindings/document.lm2#L46854)

  H5Pget_file_space_page_size() retrieves the file space page size for paged aggregation in the parameter `fsp_size.`

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pget_file_space_page_size(plist_id := input_plist_id; fsp_size := input_fsp_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Ppublic.h:2837](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L2837) · [H5Ppublic.h:2857](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L2857)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_00d293aa7993d048).

- [`document\hdf5\H5Pget_meta_block_size`](../../docs/core_catalog/bindings/document.lm2#L46804)

  Returns the current minimum size, in bytes, of new metadata block allocations. This setting is retrieved from the file access property list `fapl_id.`

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pget_meta_block_size(fapl_id := input_fapl_id; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Ppublic.h:3933](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L3933) · [H5Ppublic.h:3952](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L3952)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_f46374cc55dcbad5).

- [`document\hdf5\H5Pget_metadata_read_attempts`](../../docs/core_catalog/bindings/document.lm2#L47835)

  H5Pget_metadata_read_attempts() retrieves the number of read attempts that is set in the file access property list `plist_id.`

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pget_metadata_read_attempts(plist_id := input_plist_id; attempts := input_attempts)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Ppublic.h:3953](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L3953) · [H5Ppublic.h:4034](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L4034)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_76c0fb75168c905c).

- [`document\hdf5\H5Pget_page_buffer_size`](../../docs/core_catalog/bindings/document.lm2#L47759)

  H5Pget_page_buffer_size() retrieves `buf_size`, the maximum size in bytes of the page buffer, `min_meta_perc`, the minimum metadata percentage, and `min_raw_perc`, the minimum raw data percentage.

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pget_page_buffer_size(plist_id := input_plist_id; buf_size := input_buf_size; min_meta_perc := input_min_meta_perc; min_raw_perc := input_min_raw_perc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Ppublic.h:4098](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L4098) · [H5Ppublic.h:4123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L4123)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_382cd67fd9d28192).

- [`document\hdf5\H5Pget_sieve_buf_size`](../../docs/core_catalog/bindings/document.lm2#L47514)

  H5Pget_sieve_buf_size() retrieves, size, the current maximum size of the data sieve buffer.

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pget_sieve_buf_size(fapl_id := input_fapl_id; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Ppublic.h:4125](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L4125) · [H5Ppublic.h:4145](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L4145)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_a308f143458dd077).

- [`document\hdf5\H5Pset_alignment`](../../docs/core_catalog/bindings/document.lm2#L41154)

  H5Pset_alignment() sets the alignment properties of a file access property list so that any file object greater than or equal in size to `threshold` bytes will be aligned on an address that is a multiple of `alignment.` The addresses are relative to the end of the user block; the alignment is calculated by subtracting the user block size from the absolute file address and then adjusting the address to be a multiple of `alignment.`

  **Результат:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pset_alignment(fapl_id := input_fapl_id; threshold := input_threshold; alignment := input_alignment)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Pfapl.c:1058](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pfapl.c#L1058) · [H5Ppublic.h:4201](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L4201)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_fcd005d9a9f3ec4f).

- [`document\hdf5\H5Pset_all_coll_metadata_ops`](../../docs/core_catalog/bindings/document.lm2#L40079)

  H5Pset_all_coll_metadata_ops() sets the metadata I/O mode for read operations in the access property list `plist_id.`

  **Результат:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pset_all_coll_metadata_ops(plist_id := input_plist_id; is_collective := input_is_collective)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Pfapl.c:5144](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pfapl.c#L5144) · [H5Ppublic.h:5520](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L5520)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_0049f74eb042f499).

- [`document\hdf5\H5Pset_buffer`](../../docs/core_catalog/bindings/document.lm2#L48356)

  Given a dataset transfer property list, H5Pset_buffer() sets the maximum size for the type conversion buffer and background buffer and optionally supplies pointers to application-allocated buffers. If the buffer size is smaller than the entire amount of data being transferred between the application and the file, and a type conversion buffer or background buffer is required, then strip mining will be used.

  **Результат:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pset_buffer(plist_id := input_plist_id; size := input_size; tconv := input_tconv; bkg := input_bkg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Pdxpl.c:1080](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pdxpl.c#L1080) · [H5Ppublic.h:8104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L8104)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_7ef6e5ada1485523).

- [`document\hdf5\H5Pset_cache`](../../docs/core_catalog/bindings/document.lm2#L45384)

  H5Pset_cache() sets the number of elements, the total number of bytes, and the preemption policy value for all datasets in a file on the file's file access property list.

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pset_cache(plist_id := input_plist_id; mdc_nelmts := input_mdc_nelmts; rdcc_nslots := input_rdcc_nslots; rdcc_nbytes := input_rdcc_nbytes; rdcc_w0 := input_rdcc_w0)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Ppublic.h:4238](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L4238) · [H5Ppublic.h:4329](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L4329)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_f50acf84cfb5fa73).

- [`document\hdf5\H5Pset_coll_metadata_write`](../../docs/core_catalog/bindings/document.lm2#L40090)

  {Default mode:} Independent (\TText{0}) H5Pset_coll_metadata_write() tells the HDF5 library whether to perform metadata writes collectively (1) or independently (0).

  **Результат:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pset_coll_metadata_write(plist_id := input_plist_id; is_collective := input_is_collective)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Pfapl.c:5246](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pfapl.c#L5246) · [H5Ppublic.h:5609](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L5609)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_56270e849418b325).

- [`document\hdf5\H5Pset_elink_file_cache_size`](../../docs/core_catalog/bindings/document.lm2#L48845)

  Motivation

  **Результат:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Пример из документации:**

  ```c
  status = H5Pset_elink_file_cache_size(fapl_id, 8);
  ```

  Example included in the pinned source documentation; not executed here.

  Источник: [H5Pfapl.c:2911](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pfapl.c#L2911) · [H5Ppublic.h:4470](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L4470)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_c31a965b1df644b0).

- [`document\hdf5\H5Pset_file_space_page_size`](../../docs/core_catalog/bindings/document.lm2#L41086)

  H5Pset_file_space_page_size() sets the file space page size fsp_size used in paged aggregation and paged buffering.

  **Результат:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pset_file_space_page_size(plist_id := input_plist_id; fsp_size := input_fsp_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Pfcpl.c:1368](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pfcpl.c#L1368) · [H5Ppublic.h:3076](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L3076)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_f46081bef942e166).

- [`document\hdf5\H5Pset_meta_block_size`](../../docs/core_catalog/bindings/document.lm2#L41029)

  H5Pset_meta_block_size() sets the minimum size, in bytes, of metadata block allocations when #H5FD_FEAT_AGGREGATE_METADATA is set by a VFL driver.

  **Результат:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pset_meta_block_size(fapl_id := input_fapl_id; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Pfapl.c:2528](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pfapl.c#L2528) · [H5Ppublic.h:5227](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L5227)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_d8f4b7ecc07da8c5).

- [`document\hdf5\H5Pset_metadata_read_attempts`](../../docs/core_catalog/bindings/document.lm2#L48776)

  H5Pset_metadata_read_attempts() sets the number of reads that the library will try when reading checksummed metadata in an HDF5 file opened with SWMR access. When reading such metadata, the library will compare the checksum computed for the metadata just read with the checksum stored within the piece of checksum. When performing SWMR operations on a file, the checksum check might fail when the library reads data on a system that is not atomic. To remedy such situations, the library will repeatedly read the piece of metadata until the check passes or finally fails the read when the allowed number of attempts is reached.

  **Результат:** \herr_t

  Failure Modes:
  - When the user sets the number of read attempts to \TText{0}.
  - When the input property list is not a file access property list.
  - When the library is unable to set the number of read attempts in the file access property list.

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pset_metadata_read_attempts(plist_id := input_plist_id; attempts := input_attempts)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Pfapl.c:4462](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pfapl.c#L4462) · [H5Ppublic.h:5259](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L5259)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_2fd311d8a0c0fc72).

- [`document\hdf5\H5Pset_page_buffer_size`](../../docs/core_catalog/bindings/document.lm2#L48649)

  H5Pset_page_buffer_size() sets buf_size, the maximum size in bytes of the page buffer. The default value is zero, meaning that page buffering is disabled. When a non-zero page buffer size is set, the library will enable page buffering if that size is larger or equal than a single page size if a paged file space strategy is enabled using the functions H5Pset_file_space_strategy() and H5Pset_file_space_page_size().

  **Результат:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pset_page_buffer_size(plist_id := input_plist_id; buf_size := input_buf_size; min_meta_per := input_min_meta_per; min_raw_per := input_min_raw_per)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Pfapl.c:5755](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pfapl.c#L5755) · [H5Ppublic.h:5741](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L5741)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_d852bc3692c1f601).

- [`document\hdf5\H5Pset_sieve_buf_size`](../../docs/core_catalog/bindings/document.lm2#L48131)

  H5Pset_sieve_buf_size() sets `size`, the maximum size in bytes of the data sieve buffer, which is used by file drivers that are capable of using data sieving.

  **Результат:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pset_sieve_buf_size(fapl_id := input_fapl_id; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Pfapl.c:2599](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pfapl.c#L2599) · [H5Ppublic.h:5398](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L5398)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_52d495e1e8af5945).

### Создание объектов и разрешение имён

| Аргументы | Назначение и использование |
| --- | --- |
| `plist_id`, `lapl_id`, `dcpl_id`, `dapl_id` | Property lists для создания, доступа и передачи данных. Передают список класса, который указан данным аргументом: например fapl — доступ к файлу, dxpl — передача dataset. |
| `func`, `op_data`, `udata` | Callback обхода/преобразования и передаваемое ему пользовательское состояние. Callback получает сведения о текущем объекте по своему контракту. |
| `crt_order_flags`, `max_compact`, `min_dense`, `prefix`, `encoding`, `copy_options`, `crt_intmd`, `nlinks` | Порядок создания, переход между компактным/плотным хранением, кодировка имён и правила разрешения ссылок/копирования. |

- [`document\hdf5\H5Pget_attr_creation_order`](../../docs/core_catalog/bindings/document.lm2#L47878)

  H5Pget_attr_creation_order() retrieves the settings for tracking and indexing attribute creation order on an object.

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pget_attr_creation_order(plist_id := input_plist_id; crt_order_flags := input_crt_order_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Ppublic.h:1997](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L1997) · [H5Ppublic.h:2038](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L2038)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_cad4aabc935e783c).

- [`document\hdf5\H5Pget_attr_phase_change`](../../docs/core_catalog/bindings/document.lm2#L48020)

  H5Pget_attr_phase_change() retrieves threshold values for attribute storage on an object. These thresholds determine the point at which attribute storage changes from compact storage (i.e., storage in the object header) to dense storage (i.e., storage in a heap and indexed with a B-tree).

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pget_attr_phase_change(plist_id := input_plist_id; max_compact := input_max_compact; min_dense := input_min_dense)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Ppublic.h:2039](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L2039) · [H5Ppublic.h:2074](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L2074)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_35900957fe045240).

- [`document\hdf5\H5Pget_char_encoding`](../../docs/core_catalog/bindings/document.lm2#L46342)

  H5Pget_char_encoding() retrieves the character encoding used to encode link or attribute names that are created with the property list `plist_id.`

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pget_char_encoding(plist_id := input_plist_id; encoding := input_encoding)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Ppublic.h:9282](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L9282) · [H5Ppublic.h:9310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L9310)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_4479170c81290d30).

- [`document\hdf5\H5Pget_copy_object`](../../docs/core_catalog/bindings/document.lm2#L47849)

  H5Pget_copy_object() retrieves the properties currently specified in the object copy property list `plist_id`, which will be invoked when a new copy is made of an existing object.

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pget_copy_object(plist_id := input_plist_id; copy_options := input_copy_options)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Ppublic.h:9876](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L9876) · [H5Ppublic.h:9900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L9900)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_32680744179f8e68).

- [`document\hdf5\H5Pget_create_intermediate_group`](../../docs/core_catalog/bindings/document.lm2#L47864)

  H5Pget_create_intermediate_group() determines whether the link creation property list `plist_id` is set to allow functions that create objects in groups different from the current working group to create intermediate groups that may be missing in the path of a new or moved object.

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pget_create_intermediate_group(plist_id := input_plist_id; crt_intmd := input_crt_intmd)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Ppublic.h:8868](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L8868) · [H5Ppublic.h:8898](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L8898)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_69db0afe4261b570).

- [`document\hdf5\H5Pget_dset_no_attrs_hint`](../../docs/core_catalog/bindings/document.lm2#L46414)

  H5Pget_dset_no_attrs_hint() retrieves the <i>no dataset attributes</i> hint setting for the dataset creation property list `dcpl_id.` This setting is used to inform the library to create minimized dataset object headers when true. The setting value is returned in the boolean pointer minimize.

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pget_dset_no_attrs_hint(dcpl_id := input_dcpl_id; minimize := input_minimize)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Ppublic.h:6016](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L6016) · [H5Ppublic.h:6038](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L6038)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_17446faf8bde9e76).

- [`document\hdf5\H5Pget_efile_prefix`](../../docs/core_catalog/bindings/document.lm2#L47144)

  H5Pget_efile_prefix() retrieves the file system path prefix for locating external files associated with a dataset that uses external storage. This will be the value set with H5Pset_efile_prefix() or the HDF5 library's default.

  **Результат:** Returns the size of `prefix` and the prefix string will be
  stored in `prefix` if successful.
  Otherwise returns a negative value and the contents of `prefix`
  will be undefined.

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pget_efile_prefix(dapl_id := input_dapl_id; prefix := input_prefix; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Ppublic.h:7375](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L7375) · [H5Ppublic.h:7414](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L7414)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_e800c65401e263f7).

- [`document\hdf5\H5Pget_elink_acc_flags`](../../docs/core_catalog/bindings/document.lm2#L47821)

  H5Pget_elink_acc_flags() retrieves the file access flag used to open an external link target file from the specified link access property list.

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pget_elink_acc_flags(lapl_id := input_lapl_id; flags := input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Ppublic.h:9353](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L9353) · [H5Ppublic.h:9393](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L9393)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_eb4f449090c3b624).

- [`document\hdf5\H5Pget_elink_cb`](../../docs/core_catalog/bindings/document.lm2#L46203)

  H5Pget_elink_cb() retrieves the user-defined external link traversal callback function defined in the specified link access property list.

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pget_elink_cb(lapl_id := input_lapl_id; func := input_func; op_data := input_op_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Ppublic.h:9394](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L9394) · [H5Ppublic.h:9436](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L9436)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_fd05ed523443128c).

- [`document\hdf5\H5Pget_elink_prefix`](../../docs/core_catalog/bindings/document.lm2#L47283)

  H5Pget_elink_prefix() retrieves the prefix applied to the path of any external links traversed.

  **Результат:** If successful, returns a non-negative value specifying the size
  in bytes of the prefix without the NULL terminator; otherwise
  returns a negative value.

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pget_elink_prefix(plist_id := input_plist_id; prefix := input_prefix; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Ppublic.h:9460](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L9460) · [H5Ppublic.h:9490](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L9490)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_e0c6fa1856b0eeab).

- [`document\hdf5\H5Pget_est_link_info`](../../docs/core_catalog/bindings/document.lm2#L47986)

  H5Pget_est_link_info() retrieves two settings from the group creation property list `plist_id`: the estimated number of links that are expected to be inserted into a group created with the property list and the estimated average length of those link names.

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pget_est_link_info(plist_id := input_plist_id; est_num_entries := input_est_num_entries; est_name_len := input_est_name_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Ppublic.h:8920](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L8920) · [H5Ppublic.h:8949](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L8949)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_ca03412fda38390a).

- [`document\hdf5\H5Pget_link_creation_order`](../../docs/core_catalog/bindings/document.lm2#L47887)

  H5Pget_link_creation_order() queries the group or file creation property list, `plist_id`, and returns a flag indicating whether link creation order is tracked and/or indexed in a group.

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pget_link_creation_order(plist_id := input_plist_id; crt_order_flags := input_crt_order_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Ppublic.h:8951](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L8951) · [H5Ppublic.h:8974](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L8974)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_29c07613c78c3194).

- [`document\hdf5\H5Pget_link_phase_change`](../../docs/core_catalog/bindings/document.lm2#L48030)

  H5Pget_link_phase_change() queries the maximum number of entries for a compact group and the minimum number of links to require before converting a group to a dense form.

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pget_link_phase_change(plist_id := input_plist_id; max_compact := input_max_compact; min_dense := input_min_dense)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Ppublic.h:8975](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L8975) · [H5Ppublic.h:9016](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L9016)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_f7f5d92168856da3).

- [`document\hdf5\H5Pget_nlinks`](../../docs/core_catalog/bindings/document.lm2#L47542)

  H5Pget_nlinks() retrieves the maximum number of soft or user-defined link traversals allowed, `nlinks`, before the library assumes it has found a cycle and aborts the traversal. This value is retrieved from the link access property list plist_id.

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pget_nlinks(plist_id := input_plist_id; nlinks := input_nlinks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Ppublic.h:9491](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L9491) · [H5Ppublic.h:9517](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L9517)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_56cead3c54be6533).

- [`document\hdf5\H5Pget_object_flush_cb`](../../docs/core_catalog/bindings/document.lm2#L46089)

  H5Pget_object_flush_cb() gets the user-defined callback function that is set in the file access property list fapl_id and stored in the parameter `func.` The callback is invoked whenever an object flush occurs in the file. This routine also obtains the user-defined input data that is passed along to the callback function in the parameter udata.

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pget_object_flush_cb(plist_id := input_plist_id; func := input_func; udata := input_udata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Ppublic.h:4068](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L4068) · [H5Ppublic.h:4097](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L4097)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_9aebb393ab673dec).

- [`document\hdf5\H5Pset_attr_creation_order`](../../docs/core_catalog/bindings/document.lm2#L48821)

  H5Pset_attr_creation_order() sets flags for tracking and indexing attribute creation order on an object.

  **Результат:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pset_attr_creation_order(plist_id := input_plist_id; crt_order_flags := input_crt_order_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Pocpl.c:265](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pocpl.c#L265) · [H5Ppublic.h:2349](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L2349)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_826f98536e523e06).

- [`document\hdf5\H5Pset_attr_phase_change`](../../docs/core_catalog/bindings/document.lm2#L49313)

  H5Pset_attr_phase_change() sets threshold values for attribute storage on an object. These thresholds determine the point at which attribute storage changes from compact storage (i.e., storage in the object header) to dense storage (i.e., storage in a heap and indexed with a B-tree).

  **Результат:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pset_attr_phase_change(plist_id := input_plist_id; max_compact := input_max_compact; min_dense := input_min_dense)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Pocpl.c:181](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pocpl.c#L181) · [H5Ppublic.h:2399](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L2399)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_c757ac765130168b).

- [`document\hdf5\H5Pset_char_encoding`](../../docs/core_catalog/bindings/document.lm2#L39387)

  H5Pset_char_encoding() sets the character encoding used for the names of links (which provide the names by which objects are referenced) or attributes created with the property list plist_id.

  **Результат:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pset_char_encoding(plist_id := input_plist_id; encoding := input_encoding)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Pstrcpl.c:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pstrcpl.c#L127) · [H5Ppublic.h:9311](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L9311)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_1e9cca01ad5b3eba).

- [`document\hdf5\H5Pset_copy_object`](../../docs/core_catalog/bindings/document.lm2#L48791)

  H5Pset_copy_object() sets properties in the object copy property list `plist_id.` When an existing object is copied, that property list will determine how the new copy is created.

  **Результат:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pset_copy_object(plist_id := input_plist_id; copy_options := input_copy_options)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Pocpypl.c:587](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pocpypl.c#L587) · [H5Ppublic.h:9939](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L9939)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_24936e715718d598).

- [`document\hdf5\H5Pset_create_intermediate_group`](../../docs/core_catalog/bindings/document.lm2#L48806)

  H5Pset_create_intermediate_group()

  **Результат:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pset_create_intermediate_group(plist_id := input_plist_id; crt_intmd := input_crt_intmd)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Plcpl.c:123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Plcpl.c#L123) · [H5Ppublic.h:8899](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L8899)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_c6ed654b45ae8bd2).

- [`document\hdf5\H5Pset_dset_no_attrs_hint`](../../docs/core_catalog/bindings/document.lm2#L39965)

  H5Pset_dset_no_attrs_hint() sets the no dataset attributes hint setting for the dataset creation property list `dcpl_id.` Datasets created with the dataset creation property list dcpl_id will have their object headers minimized if the boolean flag `minimize` is set to true. By setting `minimize` to true, the library expects that no attributes will be added to the dataset. Attributes can be added, but they are appended with a continuation message, which can reduce performance.

  **Результат:** \herr_t

  Failure: Negative value (FAIL)
  Success: Non-negative value (SUCCEED)

  -----------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pset_dset_no_attrs_hint(dcpl_id := input_dcpl_id; minimize := input_minimize)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Pdcpl.c:3649](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pdcpl.c#L3649) · [H5Ppublic.h:6535](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L6535)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_0375ce4d97f2c832).

- [`document\hdf5\H5Pset_efile_prefix`](../../docs/core_catalog/bindings/document.lm2#L41468)

  H5Pset_efile_prefix() sets the prefix used to locate raw data files for a dataset that uses external storage. This prefix can provide either an absolute path or a relative path to the external files.

  **Результат:** \herr_t

  Non-negative on success/Negative on failure
  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pset_efile_prefix(dapl_id := input_dapl_id; prefix := input_prefix)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Pdapl.c:1386](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pdapl.c#L1386) · [H5Ppublic.h:7692](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L7692)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_70f7dedc6ba6e676).

- [`document\hdf5\H5Pset_elink_acc_flags`](../../docs/core_catalog/bindings/document.lm2#L48742)

  H5Pset_elink_acc_flags() specifies the file access flag to use to open the target file of an external link. This allows read-only access of files reached through an external link in a file opened with write access, or vice-versa.

  **Результат:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pset_elink_acc_flags(lapl_id := input_lapl_id; flags := input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Plapl.c:1051](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Plapl.c#L1051) · [H5Ppublic.h:9518](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L9518)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_c6fb2b132569d5c2).

- [`document\hdf5\H5Pset_elink_cb`](../../docs/core_catalog/bindings/document.lm2#L39060)

  H5Pset_elink_cb() sets a user-defined external link traversal callback function in the link access property list `lapl_id.` The callback function `func` must conform to the prototype specified in #H5L_elink_traverse_t.

  **Результат:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pset_elink_cb(lapl_id := input_lapl_id; func := input_func; op_data := input_op_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Plapl.c:1119](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Plapl.c#L1119) · [H5Ppublic.h:9567](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L9567)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_1c992818349b2d73).

- [`document\hdf5\H5Pset_elink_prefix`](../../docs/core_catalog/bindings/document.lm2#L41790)

  H5Pset_elink_prefix() sets the prefix to be applied to the path of any external links traversed. The prefix is prepended to the filename stored in the external link.

  **Результат:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pset_elink_prefix(plist_id := input_plist_id; prefix := input_prefix)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Plapl.c:911](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Plapl.c#L911) · [H5Ppublic.h:9660](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L9660)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_dbf4256a70f0ab19).

- [`document\hdf5\H5Pset_est_link_info`](../../docs/core_catalog/bindings/document.lm2#L49278)

  H5Pset_est_link_info() inserts two settings into the group creation property list plist_id: the estimated number of links that are expected to be inserted into a group created with the property list and the estimated average length of those link names.

  **Результат:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pset_est_link_info(plist_id := input_plist_id; est_num_entries := input_est_num_entries; est_name_len := input_est_name_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Pgcpl.c:305](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pgcpl.c#L305) · [H5Ppublic.h:9038](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L9038)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_86f657801139e82b).

- [`document\hdf5\H5Pset_link_creation_order`](../../docs/core_catalog/bindings/document.lm2#L48831)

  H5Pset_link_creation_order() sets flags for tracking and indexing links on creation order in groups created with the group (or file) creation property list `plist_id.`

  **Результат:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pset_link_creation_order(plist_id := input_plist_id; crt_order_flags := input_crt_order_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Pgcpl.c:401](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pgcpl.c#L401) · [H5Ppublic.h:9077](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L9077)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_f41265b744e3efd5).

- [`document\hdf5\H5Pset_link_phase_change`](../../docs/core_catalog/bindings/document.lm2#L49324)

  H5Pset_link_phase_change() sets the maximum number of entries for a compact group and the minimum number of links to allow before converting a dense group back to the compact format.

  **Результат:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pset_link_phase_change(plist_id := input_plist_id; max_compact := input_max_compact; min_dense := input_min_dense)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Pgcpl.c:209](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pgcpl.c#L209) · [H5Ppublic.h:9136](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L9136)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_e51fdea0ffb51acd).

- [`document\hdf5\H5Pset_nlinks`](../../docs/core_catalog/bindings/document.lm2#L48147)

  H5Pset_nlinks() sets the maximum number of soft or user-defined link traversals allowed, `nlinks`, before the library assumes it has found a cycle and aborts the traversal. This value is set in the link access property list `plist_id.`

  **Результат:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pset_nlinks(plist_id := input_plist_id; nlinks := input_nlinks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Plapl.c:834](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Plapl.c#L834) · [H5Ppublic.h:9682](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L9682)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_213ddcf2100a0f5c).

- [`document\hdf5\H5Pset_object_flush_cb`](../../docs/core_catalog/bindings/document.lm2#L38900)

  {func} \op_data_in{udata}

  **Результат:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Пример из документации:**

  ```c
           typedef herr_t (*H5F_flush_cb_t)(hid_t object_id, void *user_data)
  ```

  Example included in the pinned source documentation; not executed here.

  Источник: [H5Pfapl.c:4539](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pfapl.c#L4539) · [H5Ppublic.h:5365](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L5365)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_e34c9baf36bf234b).

### Параметры файла и его служебных структур

| Аргументы | Назначение и использование |
| --- | --- |
| `plist_id`, `fapl_id` | Property lists для создания, доступа и передачи данных. Передают список класса, который указан данным аргументом: например fapl — доступ к файлу, dxpl — передача dataset. |
| `strategy`, `threshold`, `page_size`, `persist`, `offset`, `degree`, `low`, `high` | Стратегия свободного места, размеры страниц/адресов и границы версий формата; флаги file locking задают поведение блокировок файла. |

- [`document\hdf5\H5Pget_btree_ratios`](../../docs/core_catalog/bindings/document.lm2#L47318)

  H5Pget_btree_ratios() returns the B-tree split ratios for a dataset transfer property list.

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pget_btree_ratios(plist_id := input_plist_id; left := input_left; middle := input_middle; right := input_right)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Ppublic.h:7864](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L7864) · [H5Ppublic.h:7886](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L7886)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_f58c7231eb35978c).

- [`document\hdf5\H5Pget_core_write_tracking`](../../docs/core_catalog/bindings/document.lm2#L46697)

  H5Pget_core_write_tracking() retrieves information about the write tracking feature used by the core VFD.

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pget_core_write_tracking(fapl_id := input_fapl_id; is_enabled := input_is_enabled; page_size := input_page_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Ppublic.h:3447](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L3447) · [H5Ppublic.h:3485](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L3485)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_75b343dd9f8a63bc).

- [`document\hdf5\H5Pget_family_offset`](../../docs/core_catalog/bindings/document.lm2#L46790)

  H5Pget_family_offset() retrieves the value of offset from the file access property list `fapl_id` so that the user application can retrieve a file handle for low-level access to a particular member of a family of files. The file handle is retrieved with a separate call to H5Fget_vfd_handle() (or, in special circumstances, to H5FDget_vfd_handle(), see `VFLTN`).

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pget_family_offset(fapl_id := input_fapl_id; offset := input_offset)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Ppublic.h:3628](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L3628) · [H5Ppublic.h:3648](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L3648)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_9f3ab950d649881c).

- [`document\hdf5\H5Pget_fclose_degree`](../../docs/core_catalog/bindings/document.lm2#L46055)

  H5Pget_fclose_degree() returns the current setting of the file close degree property `degree` in the file access property list `fapl_id.` The value of `degree` determines how aggressively H5Fclose() deals with objects within a file that remain open when H5Fclose() is called to close that file.

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pget_fclose_degree(fapl_id := input_fapl_id; degree := input_degree)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Ppublic.h:3649](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L3649) · [H5Ppublic.h:3669](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L3669)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_89e9680aa4e9ff11).

- [`document\hdf5\H5Pget_file_image`](../../docs/core_catalog/bindings/document.lm2#L47431)

  NULL, \TText{*buf_ptr_ptr} will contain a pointer to a copy of the initial image provided in the last call to H5Pset_file_image() for the supplied `fapl_id.` If no initial image has been set, \TText{*buf_ptr_ptr} will be `NULL.` H5Pget_file_image() allows an application to retrieve a copy of the file image designated for a VFD to use as the initial contents of a file.

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pget_file_image(fapl_id := input_fapl_id; buf_ptr_ptr := input_buf_ptr_ptr; buf_len_ptr := input_buf_len_ptr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Ppublic.h:3670](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L3670) · [H5Ppublic.h:3720](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L3720)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_a074e753b3cbbc0c).

- [`document\hdf5\H5Pget_file_image_callbacks`](../../docs/core_catalog/bindings/document.lm2#L45818)

  H5Pget_file_image_callbacks() retrieves the callback routines set for working with file images opened with the file access property list fapl_id.

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pget_file_image_callbacks(fapl_id := input_fapl_id; callbacks_ptr := input_callbacks_ptr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Ppublic.h:3721](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L3721) · [H5Ppublic.h:3758](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L3758)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_287c58657d9d6b37).

- [`document\hdf5\H5Pget_file_locking`](../../docs/core_catalog/bindings/document.lm2#L46640)

  H5Pget_file_locking() retrieves the file locking property values for the file access property list specified by `fapl_id.`

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pget_file_locking(fapl_id := input_fapl_id; use_file_locking := input_use_file_locking; ignore_when_disabled := input_ignore_when_disabled)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Ppublic.h:3759](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L3759) · [H5Ppublic.h:3775](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L3775)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_21210195f97935ac).

- [`document\hdf5\H5Pget_file_space`](../../docs/core_catalog/bindings/document.lm2#L46071)

  Maps to the function H5Pget_file_space_strategy()

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pget_file_space(plist_id := input_plist_id; strategy := input_strategy; threshold := input_threshold)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Ppublic.h:10586](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L10586) · [H5Ppublic.h:10605](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L10605)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_5ffe53412dcb6b21).

- [`document\hdf5\H5Pget_file_space_strategy`](../../docs/core_catalog/bindings/document.lm2#L46108)

  H5Pget_file_space_strategy() retrieves the file space handling strategy, the persisting free-space condition and the threshold value in the parameters `strategy`, `persist` and threshold respectively.

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pget_file_space_strategy(plist_id := input_plist_id; strategy := input_strategy; persist := input_persist; threshold := input_threshold)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Ppublic.h:2858](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L2858) · [H5Ppublic.h:2887](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L2887)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_4f8e1758e068e562).

- [`document\hdf5\H5Pget_istore_k`](../../docs/core_catalog/bindings/document.lm2#L47915)

  H5Pget_istore_k() queries the 1/2 rank of an indexed storage B-tree.

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pget_istore_k(plist_id := input_plist_id; ik := input_ik)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Ppublic.h:2889](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L2889) · [H5Ppublic.h:2912](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L2912)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_f4685b696cb648e6).

- [`document\hdf5\H5Pget_libver_bounds`](../../docs/core_catalog/bindings/document.lm2#L46155)

  H5Pget_libver_bounds() retrieves the lower and upper bounds on the HDF5 library release versions that indirectly determine the object format versions used when creating objects in the file.

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pget_libver_bounds(plist_id := input_plist_id; low := input_low; high := input_high)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Ppublic.h:3798](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L3798) · [H5Ppublic.h:3828](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L3828)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_c39c53deb33aea2e).

- [`document\hdf5\H5Pget_local_heap_size_hint`](../../docs/core_catalog/bindings/document.lm2#L47557)

  H5Pget_local_heap_size_hint() queries the group creation property list, `plist_id`, for the anticipated size of the local heap, \p size_hint, for original-style groups, i.e., for groups of the style used prior to HDF5 Release 1.8.0. See H5Pset_local_heap_size_hint() for further discussion.

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pget_local_heap_size_hint(plist_id := input_plist_id; size_hint := input_size_hint)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Ppublic.h:9018](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L9018) · [H5Ppublic.h:9037](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L9037)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_2af0cfec745332a0).

- [`document\hdf5\H5Pget_multi_type`](../../docs/core_catalog/bindings/document.lm2#L45905)

  H5Pget_multi_type() retrieves the type of data setting from the file access or data transfer property list `fapl_id.` This enables a user application to specify the type of data the application wishes to access so that the application can retrieve a file handle for low-level access to the particular member of a set of MULTI files in which that type of data is stored. The file handle is retrieved with a separate call to H5Fget_vfd_handle() (or, in special circumstances, to H5FDget_vfd_handle(); see the Virtual File Layer documentation for more information.

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pget_multi_type(fapl_id := input_fapl_id; type := input_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Ppublic.h:4035](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L4035) · [H5Ppublic.h:4067](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L4067)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_f647fa0f13637ef7).

- [`document\hdf5\H5Pget_relax_file_integrity_checks`](../../docs/core_catalog/bindings/document.lm2#L47082)

  H5Pget_relax_file_integrity_checks() retrieves the relaxed file integrity check value into `flags` for the file access property list specified in `plist_id.`

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pget_relax_file_integrity_checks(plist_id := input_plist_id; flags := input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Ppublic.h:5867](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L5867) · [H5Ppublic.h:5884](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L5884)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_bac587d46e3a6406).

- [`document\hdf5\H5Pget_shared_mesg_index`](../../docs/core_catalog/bindings/document.lm2#L49214)

  H5Pget_shared_mesg_index() retrieves the message type and minimum message size settings from the file creation property list `plist_id` for the shared object header message index specified by `index_num.`

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pget_shared_mesg_index(plist_id := input_plist_id; index_num := input_index_num; mesg_type_flags := input_mesg_type_flags; min_mesg_size := input_min_mesg_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Ppublic.h:2913](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L2913) · [H5Ppublic.h:2944](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L2944)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_17c49682dc2541da).

- [`document\hdf5\H5Pget_shared_mesg_nindexes`](../../docs/core_catalog/bindings/document.lm2#L47930)

  H5Pget_shared_mesg_nindexes() retrieves the number of shared object header message indexes in the specified file creation property list `plist_id.`

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pget_shared_mesg_nindexes(plist_id := input_plist_id; nindexes := input_nindexes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Ppublic.h:2946](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L2946) · [H5Ppublic.h:2968](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L2968)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_53a49e4d3cebb185).

- [`document\hdf5\H5Pget_shared_mesg_phase_change`](../../docs/core_catalog/bindings/document.lm2#L48049)

  H5Pget_shared_mesg_phase_change() retrieves the threshold values for storage of shared object header message indexes in a file. These phase change thresholds determine the point at which the index storage mechanism changes from a more compact list format to a more performance-oriented B-tree format, and vice-versa.

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pget_shared_mesg_phase_change(plist_id := input_plist_id; max_list := input_max_list; min_btree := input_min_btree)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Ppublic.h:2969](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L2969) · [H5Ppublic.h:3003](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L3003)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_5b56f7c4d26632f7).

- [`document\hdf5\H5Pget_sizes`](../../docs/core_catalog/bindings/document.lm2#L47623)

  H5Pget_sizes() retrieves the size of the offsets and lengths used in an HDF5 file. This function is only valid for file creation property lists.

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pget_sizes(plist_id := input_plist_id; sizeof_addr := input_sizeof_addr; sizeof_size := input_sizeof_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Ppublic.h:3004](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L3004) · [H5Ppublic.h:3025](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L3025)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_438dacedbc17f2b9).

- [`document\hdf5\H5Pget_small_data_block_size`](../../docs/core_catalog/bindings/document.lm2#L46812)

  H5Pget_small_data_block_size() retrieves the current setting for the size of the small data block.

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pget_small_data_block_size(fapl_id := input_fapl_id; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Ppublic.h:4146](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L4146) · [H5Ppublic.h:4164](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L4164)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_7fe56921787dc521).

- [`document\hdf5\H5Pget_sym_k`](../../docs/core_catalog/bindings/document.lm2#L48003)

  H5Pget_sym_k() retrieves the size of the symbol table B-tree 1/2 rank and the symbol table leaf node 1/2 size.

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pget_sym_k(plist_id := input_plist_id; ik := input_ik; lk := input_lk)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Ppublic.h:3026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L3026) · [H5Ppublic.h:3058](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L3058)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_e0ea80df1f444e1f).

- [`document\hdf5\H5Pget_userblock`](../../docs/core_catalog/bindings/document.lm2#L46867)

  H5Pget_userblock() retrieves the size of a user block in a file creation property list.

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pget_userblock(plist_id := input_plist_id; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Ppublic.h:3059](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L3059) · [H5Ppublic.h:3075](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L3075)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_416ded0b4a87d470).

- [`document\hdf5\H5Pset_btree_ratios`](../../docs/core_catalog/bindings/document.lm2#L45279)

  H5Pset_btree_ratios() sets the B-tree split ratios for a dataset transfer property list. The split ratios determine what percent of children go in the first node when a node splits.

  **Результат:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pset_btree_ratios(plist_id := input_plist_id; left := input_left; middle := input_middle; right := input_right)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Pdxpl.c:1454](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pdxpl.c#L1454) · [H5Ppublic.h:8070](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L8070)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_bb41d8c968fb3d57).

- [`document\hdf5\H5Pset_core_write_tracking`](../../docs/core_catalog/bindings/document.lm2#L40194)

  When a file is created or opened for writing using the core virtual file driver (VFD) with the backing store option turned on, the core driver can be configured to track changes to the file and write out only the modified bytes.

  **Результат:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pset_core_write_tracking(fapl_id := input_fapl_id; is_enabled := input_is_enabled; page_size := input_page_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5FDcore.c:487](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDcore.c#L487) · [H5Ppublic.h:4331](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L4331)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_1b9405339125ec92).

- [`document\hdf5\H5Pset_family_offset`](../../docs/core_catalog/bindings/document.lm2#L41014)

  H5Pset_family_offset() sets the offset property in the file access property list `fapl_id` so that the user application can retrieve a file handle for low-level access to a particular member of a family of files. The file handle is retrieved with a separate call to H5Fget_vfd_handle() (or, in special circumstances, to H5FDget_vfd_handle(); see `VFLTN`).

  **Результат:** \herr_t

  Success:        Non-negative value.
  Failure:        Negative value.

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pset_family_offset(fapl_id := input_fapl_id; offset := input_offset)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Pfapl.c:1996](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pfapl.c#L1996) · [H5Ppublic.h:4574](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L4574)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_ad24e63be792eae9).

- [`document\hdf5\H5Pset_fclose_degree`](../../docs/core_catalog/bindings/document.lm2#L38865)

  H5Pset_fclose_degree() sets the file close degree property degree in the file access property list `fapl_id.`

  **Результат:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pset_fclose_degree(fapl_id := input_fapl_id; degree := input_degree)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Pfapl.c:2471](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pfapl.c#L2471) · [H5Ppublic.h:4606](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L4606)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_59fc5087e6e0437a).

- [`document\hdf5\H5Pset_file_image`](../../docs/core_catalog/bindings/document.lm2#L45506)

  H5Pset_file_image() allows an application to provide a file image to be used as the initial contents of a file. Calling H5Pset_file_image()makes a copy of the buffer specified in buf_ptr of size `buf_len.`

  **Результат:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pset_file_image(fapl_id := input_fapl_id; buf_ptr := input_buf_ptr; buf_len := input_buf_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Pfapl.c:2978](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pfapl.c#L2978) · [H5Ppublic.h:4667](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L4667)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_f70b8dabc76cf890).

- [`document\hdf5\H5Pset_file_image_callbacks`](../../docs/core_catalog/bindings/document.lm2#L45830)

  H5Pset_file_image_callbacks() sets callback functions for working with file images in memory.

  **Результат:** \herr_t \n
  **Failure Modes**: Due to interactions between this function and
  H5Pset_file_image() and H5Pget_file_image(),
  H5Pset_file_image_callbacks() will fail if a file image has
  already been set in the target file access property list, `fapl_id.`

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pset_file_image_callbacks(fapl_id := input_fapl_id; callbacks_ptr := input_callbacks_ptr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Pfapl.c:3172](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pfapl.c#L3172) · [H5Ppublic.h:4715](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L4715)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_863d23647d694f79).

- [`document\hdf5\H5Pset_file_locking`](../../docs/core_catalog/bindings/document.lm2#L40152)

  H5Pset_file_locking() overrides the default file locking flag setting that was set when the library was configured.

  **Результат:** \herr_t

  SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pset_file_locking(fapl_id := input_fapl_id; use_file_locking := input_use_file_locking; ignore_when_disabled := input_ignore_when_disabled)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Pfapl.c:4990](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pfapl.c#L4990) · [H5Ppublic.h:4883](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L4883)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_3f26c1f44d2726f5).

- [`document\hdf5\H5Pset_file_space`](../../docs/core_catalog/bindings/document.lm2#L38883)

  Maps to the function H5Pset_file_space_strategy().

  **Результат:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pset_file_space(plist_id := input_plist_id; strategy := input_strategy; threshold := input_threshold)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Pdeprec.c:515](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pdeprec.c#L515) · [H5Ppublic.h:10564](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L10564)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_90c4169272d8a2f4).

- [`document\hdf5\H5Pset_file_space_strategy`](../../docs/core_catalog/bindings/document.lm2#L38921)

  H5Pset_file_space_strategy() sets the file space handling strategy, specifies persisting free-space or not (`persist`), and sets the free-space section size `threshold` in the file creation property list `plist_id.`

  **Результат:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pset_file_space_strategy(plist_id := input_plist_id; strategy := input_strategy; persist := input_persist; threshold := input_threshold)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Pfcpl.c:1201](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pfcpl.c#L1201) · [H5Ppublic.h:3100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L3100)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_353a0bfb61fec799).

- [`document\hdf5\H5Pset_istore_k`](../../docs/core_catalog/bindings/document.lm2#L48860)

  H5Pset_istore_k() sets the size of the parameter used to control the B-trees for indexing chunked datasets. This function is valid only for file creation property lists.

  **Результат:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pset_istore_k(plist_id := input_plist_id; ik := input_ik)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Pfcpl.c:565](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pfcpl.c#L565) · [H5Ppublic.h:3137](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L3137)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_e2d04ba52557a77c).

- [`document\hdf5\H5Pset_libver_bounds`](../../docs/core_catalog/bindings/document.lm2#L38956)

  H5Pset_libver_bounds() controls the range of library release versions that will be used when creating objects in a file. The object format versions are determined indirectly from the library release versions specified in the call.

  **Результат:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pset_libver_bounds(plist_id := input_plist_id; low := input_low; high := input_high)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Pfapl.c:2740](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pfapl.c#L2740) · [H5Ppublic.h:4936](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L4936)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_ffc647897216f222).

- [`document\hdf5\H5Pset_local_heap_size_hint`](../../docs/core_catalog/bindings/document.lm2#L48164)

  H5Pset_local_heap_size_hint() is used with original-style HDF5 groups (see “Motivation” below) to specify the anticipated maximum local heap size, size_hint, for groups created with the group creation property list `plist_id.` The HDF5 library then uses \p size_hint to allocate contiguous local heap space in the file for each group created with `plist_id.`

  **Результат:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Пример из документации:**

  ```c
           size_hint = max_number_of_group_members  *
                       (average_length_of_group_member_link_names + 2)
  ```

  Example included in the pinned source documentation; not executed here.

  Источник: [H5Pgcpl.c:135](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pgcpl.c#L135) · [H5Ppublic.h:9169](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L9169)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_5c32dd2eb6d02c2e).

- [`document\hdf5\H5Pset_multi_type`](../../docs/core_catalog/bindings/document.lm2#L38799)

  H5Pset_multi_type() sets the \Emph{type of data} property in the file access property list `fapl_id.` This setting enables a user application to specify the type of data the application wishes to access so that the application can retrieve a file handle for low-level access to the particular member of a set of \TText{MULTI} files in which that type of data is stored. The file handle is retrieved with a separate call to H5Fget_vfd_handle() (or, in special circumstances, to H5FDget_vfd_handle(); see `VFLTN`.

  **Результат:** \herr_t

  Success:        Non-negative value.
  Failure:        Negative value.

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pset_multi_type(fapl_id := input_fapl_id; type := input_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Pfapl.c:2066](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pfapl.c#L2066) · [H5Ppublic.h:5316](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L5316)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_d41e8fc8a8f3cbf0).

- [`document\hdf5\H5Pset_relax_file_integrity_checks`](../../docs/core_catalog/bindings/document.lm2#L45241)

  #H5F_RFIC_UNUSUAL_NUM_UNUSED_NUMERIC_BITS suppresses integrity checks for detecting unusually high values for the number of unused bits in numeric datatype classes (H5T_INTEGER, H5T_FLOAT, and H5T_BITFIELD). Integrity checks are triggered when the precision for a datatype (i.e. the number of bits containing actual data) is less than half of the datatype's size and the datatype is greater than 1 byte in size. For example, a datatype with a precision of 15 bits and a size of 4 bytes (i.e. 32 bits) will issue an error, but a datatype with 17 bits of precision and a size of 4 bytes will not issue an error, nor will a datatype with a precision of 1, 2, or 3 bits and a size of 1 byte issue an error. #H5F_RFIC_ALL relaxes all integrity checks above.

  **Результат:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pset_relax_file_integrity_checks(plist_id := input_plist_id; flags := input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Pfapl.c:6434](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pfapl.c#L6434) · [H5Ppublic.h:5813](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L5813)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_c3960ce5564e2300).

- [`document\hdf5\H5Pset_shared_mesg_index`](../../docs/core_catalog/bindings/document.lm2#L49380)

  H5Pset_shared_mesg_index() is used to configure the specified shared object header message index, setting the types of messages that may be stored in the index and the minimum size of each message.

  **Результат:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pset_shared_mesg_index(plist_id := input_plist_id; index_num := input_index_num; mesg_type_flags := input_mesg_type_flags; min_mesg_size := input_min_mesg_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Pfcpl.c:796](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pfcpl.c#L796) · [H5Ppublic.h:3167](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L3167)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_c03c7cf64b7224cd).

- [`document\hdf5\H5Pset_shared_mesg_nindexes`](../../docs/core_catalog/bindings/document.lm2#L48891)

  H5Pset_shared_mesg_nindexes() sets the number of shared object header message indexes in the specified file creation property list.

  **Результат:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pset_shared_mesg_nindexes(plist_id := input_plist_id; nindexes := input_nindexes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Pfcpl.c:727](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pfcpl.c#L727) · [H5Ppublic.h:3236](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L3236)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_3d33fad551214512).

- [`document\hdf5\H5Pset_shared_mesg_phase_change`](../../docs/core_catalog/bindings/document.lm2#L49344)

  H5Pset_shared_mesg_phase_change() sets threshold values for storage of shared object header message indexes in a file. These phase change thresholds determine the point at which the index storage mechanism changes from a more compact list format to a more performance-oriented B-tree format, and vice-versa.

  **Результат:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pset_shared_mesg_phase_change(plist_id := input_plist_id; max_list := input_max_list; min_btree := input_min_btree)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Pfcpl.c:1078](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pfcpl.c#L1078) · [H5Ppublic.h:3268](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L3268)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_66dad18b22368059).

- [`document\hdf5\H5Pset_sizes`](../../docs/core_catalog/bindings/document.lm2#L48476)

  H5Pset_sizes() sets the byte size of the offsets and lengths used to address objects in an HDF5 file. This function is only valid for file creation property lists. Passing in a value of 0 for one of the parameters retains the current value. The default value for both values is the same as sizeof(hsize_t) in the library (normally 8 bytes). Valid values currently are 2, 4, 8 and 16.

  **Результат:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pset_sizes(plist_id := input_plist_id; sizeof_addr := input_sizeof_addr; sizeof_size := input_sizeof_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Pfcpl.c:377](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pfcpl.c#L377) · [H5Ppublic.h:3304](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L3304)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_ef022c151ac168c1).

- [`document\hdf5\H5Pset_small_data_block_size`](../../docs/core_catalog/bindings/document.lm2#L41040)

  H5Pset_small_data_block_size() reserves blocks of `size` bytes for the contiguous storage of the raw data portion of \Emph{small} datasets. The HDF5 library then writes the raw data from small datasets to this reserved space, thus reducing unnecessary discontinuities within blocks of meta data and improving I/O performance.

  **Результат:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pset_small_data_block_size(fapl_id := input_fapl_id; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Pfapl.c:2669](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pfapl.c#L2669) · [H5Ppublic.h:5433](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L5433)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_f650708bdb647574).

- [`document\hdf5\H5Pset_sym_k`](../../docs/core_catalog/bindings/document.lm2#L49294)

  H5Pset_sym_k() sets the size of parameters used to control the symbol table nodes.

  **Результат:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pset_sym_k(plist_id := input_plist_id; ik := input_ik; lk := input_lk)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Pfcpl.c:472](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pfcpl.c#L472) · [H5Ppublic.h:3328](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L3328)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_aecf46cf342dba29).

- [`document\hdf5\H5Pset_userblock`](../../docs/core_catalog/bindings/document.lm2#L41101)

  H5Pset_userblock() sets the user block size of a file creation property list. The default user block size is 0; it may be set to any power of 2 equal to 512 or greater (512, 1024, 2048, etc.).

  **Результат:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pset_userblock(plist_id := input_plist_id; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Pfcpl.c:303](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pfcpl.c#L303) · [H5Ppublic.h:3370](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L3370)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_e207fb04d5a4fd1a).

### Преобразование и передача данных

| Аргументы | Назначение и использование |
| --- | --- |
| `dims` | Dataspace и выборка: rank/dims задают форму, start/stride/count/block — hyperslab. Mem_space_id и file_space_id сопоставляют выбранные элементы памяти и файла. |
| `plist_id`, `dxpl_id`, `dapl_id`, `fapl_id` | Property lists для создания, доступа и передачи данных. Передают список класса, который указан данным аргументом: например fapl — доступ к файлу, dxpl — передача dataset. |
| `func`, `udata` | Callback обхода/преобразования и передаваемое ему пользовательское состояние. Callback получает сведения о текущем объекте по своему контракту. |
| `expression`, `boundary`, `alloc_func`, `alloc_info`, `free_func`, `free_info`, `selection_io_mode`, `dims` | Выражение преобразования данных, граница вызова append-callback и аллокаторы variable-length данных с их состоянием; selection_io_mode выбирает способ I/O выборки. |

- [`document\hdf5\H5Pget_actual_selection_io_mode`](../../docs/core_catalog/bindings/document.lm2#L46989)

  Motivation: A user can request selection I/O to be performed via a data transfer property list (DXPL). This can be used to enable collective I/O with type conversion, or with custom VFDs that support vector or selection I/O. However, there are conditions that can cause HDF5 to forgo selection or vector I/O and perform legacy (scalar) I/O instead. This function allows the user to determine which type or types of I/O were actually performed.

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pget_actual_selection_io_mode(plist_id := input_plist_id; actual_selection_io_mode := input_actual_selection_io_mode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Ppublic.h:8706](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L8706) · [H5Ppublic.h:8759](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L8759)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_30d87e7967f1f1a7).

- [`document\hdf5\H5Pget_append_flush`](../../docs/core_catalog/bindings/document.lm2#L49020)

  H5Pget_append_flush() obtains the following information from the dataset access property list, `dapl_id.`

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pget_append_flush(dapl_id := input_dapl_id; dims := input_dims; boundary := input_boundary; func := input_func; udata := input_udata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Ppublic.h:7310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L7310) · [H5Ppublic.h:7341](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L7341)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_78bc168b870d169e).

- [`document\hdf5\H5Pget_data_transform`](../../docs/core_catalog/bindings/document.lm2#L47267)

  H5Pget_data_transform() retrieves the data transform expression previously set in the dataset transfer property list `plist_id` by H5Pset_data_transform().

  **Результат:** Success: the size of the transform expression. Failure: a negative
  value.

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pget_data_transform(plist_id := input_plist_id; expression := input_expression; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Ppublic.h:7911](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L7911) · [H5Ppublic.h:7948](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L7948)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_208e6134bdfdc7bf).

- [`document\hdf5\H5Pget_edc_check`](../../docs/core_catalog/bindings/document.lm2#L37292)

  H5Pget_edc_check() queries the dataset transfer property list `plist` to determine whether error detection is enabled for data read operations.

  **Результат:** Returns `H5Z_ENABLE_EDC` or `H5Z_DISABLE_EDC` if successful;
  otherwise returns a negative value.

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pget_edc_check(plist_id := input_plist_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Pdxpl.c:1275](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pdxpl.c#L1275) · [H5Ppublic.h:7949](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L7949)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_56adafcf48f1dc97).

- [`document\hdf5\H5Pget_hyper_vector_size`](../../docs/core_catalog/bindings/document.lm2#L47506)

  H5Pget_hyper_vector_size() retrieves the number of I/O vectors to be accumulated in memory before being issued to the lower levels of the HDF5 library for reading or writing the actual data.

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pget_hyper_vector_size(fapl_id := input_fapl_id; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Ppublic.h:7968](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L7968) · [H5Ppublic.h:7990](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L7990)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_da7a3a271905f1d1).

- [`document\hdf5\H5Pget_io_threads`](../../docs/core_catalog/bindings/document.lm2#L46552)

  H5Pget_io_threads() gets the "I/O threads enabled" property from the dataset transfer property list `plist_id.` This property determines whether the library is allowed to use internal multithreading to accelerate I/O. The default value for io_threads_enabled is true. However, internal threading must be enabled using H5TSset_internal_threads() before the library can use threads to accelerate I/O.

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pget_io_threads(plist_id := input_plist_id; io_threads_enabled := input_io_threads_enabled)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Ppublic.h:8840](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L8840) · [H5Ppublic.h:8865](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L8865)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_c0b4370b58ca3421).

- [`document\hdf5\H5Pget_modify_write_buf`](../../docs/core_catalog/bindings/document.lm2#L46592)

  H5Pget_modify_write_buf() gets the "modify write buffer" property from the dataset transfer property list `plist_id.` This property determines whether the library is allowed to modify the contents of write buffers passed to HDF5 API routines that are passed plist_id. The default value for modify_write_buf is false.

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pget_modify_write_buf(plist_id := input_plist_id; modify_write_buf := input_modify_write_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Ppublic.h:8790](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L8790) · [H5Ppublic.h:8810](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L8810)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_d6fb1133debf9b2a).

- [`document\hdf5\H5Pget_no_selection_io_cause`](../../docs/core_catalog/bindings/document.lm2#L47006)

  Motivation: A user can request selection I/O to be performed via a data transfer property list (DXPL). This can be used to enable collective I/O with type conversion, or with custom VFDs that support vector or selection I/O. However, there are conditions that can cause HDF5 to forgo selection or vector I/O and perform legacy (scalar) I/O instead.

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pget_no_selection_io_cause(plist_id := input_plist_id; no_selection_io_cause := input_no_selection_io_cause)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Ppublic.h:8644](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L8644) · [H5Ppublic.h:8704](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L8704)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_d6b151632f7ce192).

- [`document\hdf5\H5Pget_preserve`](../../docs/core_catalog/bindings/document.lm2#L37402)

  H5Pget_preserve() checks the status of the dataset transfer property list.

  **Результат:** Returns 1 or 0 if successful; otherwise returns a negative value.

  Success:	true or false

  Failure:	Negative

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pget_preserve(plist_id := input_plist_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Pdxpl.c:1204](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pdxpl.c#L1204) · [H5Ppublic.h:7991](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L7991)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_aef44ab37d6c0e60).

- [`document\hdf5\H5Pget_selection_io`](../../docs/core_catalog/bindings/document.lm2#L45732)

  H5Pget_selection_io() queries the selection I/O mode set in in the dataset transfer property list `plist_id.`

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pget_selection_io(plist_id := input_plist_id; selection_io_mode := input_selection_io_mode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Ppublic.h:8617](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L8617) · [H5Ppublic.h:8642](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L8642)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_9562cfdc570161f3).

- [`document\hdf5\H5Pget_type_conv_cb`](../../docs/core_catalog/bindings/document.lm2#L46327)

  H5Pget_type_conv_cb() gets the user-defined datatype conversion callback function `op` in the dataset transfer property list dxpl_id.

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pget_type_conv_cb(dxpl_id := input_dxpl_id; op := input_op; operate_data := input_operate_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Ppublic.h:8016](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L8016) · [H5Ppublic.h:8043](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L8043)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_b5bc4c8f1acfa77b).

- [`document\hdf5\H5Pget_vlen_mem_manager`](../../docs/core_catalog/bindings/document.lm2#L46226)

  H5Pget_vlen_mem_manager() is the companion function to H5Pset_vlen_mem_manager(), returning the parameters set by that function.

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pget_vlen_mem_manager(plist_id := input_plist_id; alloc_func := input_alloc_func; alloc_info := input_alloc_info; free_func := input_free_func; free_info := input_free_info)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Ppublic.h:8044](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L8044) · [H5Ppublic.h:8068](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L8068)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_f4dd76efb5a2cfdc).

- [`document\hdf5\H5Pset_append_flush`](../../docs/core_catalog/bindings/document.lm2#L49059)

  H5Pset_append_flush() sets the following two actions to perform for a dataset associated with the dataset access property list `dapl_id`:

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pset_append_flush(dapl_id := input_dapl_id; ndims := input_ndims; boundary := input_boundary; func := input_func; udata := input_udata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Ppublic.h:7496](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L7496) · [H5Ppublic.h:7570](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L7570)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_ec50b40c654f475b).

- [`document\hdf5\H5Pset_data_transform`](../../docs/core_catalog/bindings/document.lm2#L41729)

  H5Pset_data_transform() sets the data transform to be used for reading and writing data. This function operates on the dataset transfer property list `plist_id.`

  **Результат:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pset_data_transform(plist_id := input_plist_id; expression := input_expression)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Pdxpl.c:972](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pdxpl.c#L972) · [H5Ppublic.h:8147](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L8147)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_3b03adc77640e8b1).

- [`document\hdf5\H5Pset_edc_check`](../../docs/core_catalog/bindings/document.lm2#L39546)

  H5Pset_edc_check() sets the dataset transfer property list `plist` to enable or disable error detection when reading data.

  **Результат:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pset_edc_check(plist_id := input_plist_id; check := input_check)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Pdxpl.c:1239](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pdxpl.c#L1239) · [H5Ppublic.h:8181](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L8181)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_b00e2c73e3459964).

- [`document\hdf5\H5Pset_hyper_vector_size`](../../docs/core_catalog/bindings/document.lm2#L48180)

  H5Pset_hyper_vector_size() sets the number of I/O vectors to be accumulated in memory before being issued to the lower levels of the HDF5 library for reading or writing the actual data.

  **Результат:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pset_hyper_vector_size(plist_id := input_plist_id; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Pdxpl.c:1617](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pdxpl.c#L1617) · [H5Ppublic.h:8259](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L8259)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_cef8a020540d0c95).

- [`document\hdf5\H5Pset_io_threads`](../../docs/core_catalog/bindings/document.lm2#L40063)

  H5Pset_io_threads() sets whether the library is allowed to use internal multithreading to accelerate I/O. By default this is set to true. However, internal threading must be enabled using H5TSset_internal_threads() before the library can use threads to accelerate I/O. H5Pset_io_threads() can be used to disable this acceleration for a specific operation even if internal threading is enabled globally.

  **Результат:** \herr_t

  Success:    Non-negative
  Failure:    Negative

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pset_io_threads(plist_id := input_plist_id; io_threads_enabled := input_io_threads_enabled)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Pdxpl.c:2625](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pdxpl.c#L2625) · [H5Ppublic.h:8813](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L8813)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_64e71f9f59f500e4).

- [`document\hdf5\H5Pset_modify_write_buf`](../../docs/core_catalog/bindings/document.lm2#L40106)

  H5Pset_modify_write_buf() sets whether the library is allowed to modify the contents of write buffers passed to HDF5 API routines that are passed the dataset transfer property list `plist_id.` The default value for modify_write_buf is false.

  **Результат:** \herr_t

  Success:    Non-negative
  Failure:    Negative

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pset_modify_write_buf(plist_id := input_plist_id; modify_write_buf := input_modify_write_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Pdxpl.c:2559](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pdxpl.c#L2559) · [H5Ppublic.h:8761](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L8761)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_64a0928f498b7909).

- [`document\hdf5\H5Pset_preserve`](../../docs/core_catalog/bindings/document.lm2#L40120)

  H5Pset_preserve() sets the dataset transfer property list status to 1 or `0.`

  **Результат:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pset_preserve(plist_id := input_plist_id; status := input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Pdxpl.c:1169](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pdxpl.c#L1169) · [H5Ppublic.h:8292](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L8292)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_3e9a48fb1c37fc6b).

- [`document\hdf5\H5Pset_selection_io`](../../docs/core_catalog/bindings/document.lm2#L38653)

  H5Pset_selection_io() sets the selection I/O mode selection_io_mode in the dataset transfer property list `plist_id.`

  **Результат:** \herr_t

  Success:    Non-negative
  Failure:    Negative

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pset_selection_io(plist_id := input_plist_id; selection_io_mode := input_selection_io_mode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Pdxpl.c:2360](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pdxpl.c#L2360) · [H5Ppublic.h:8574](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L8574)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_f4e0ee7270c47c0d).

- [`document\hdf5\H5Pset_type_conv_cb`](../../docs/core_catalog/bindings/document.lm2#L39371)

  H5Pset_type_conv_cb() sets the user-defined datatype conversion callback function `op` in the dataset transfer property list \p dxpl_id

  **Результат:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pset_type_conv_cb(dxpl_id := input_dxpl_id; op := input_op; operate_data := input_operate_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Pdxpl.c:1342](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pdxpl.c#L1342) · [H5Ppublic.h:8321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L8321)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_4c3ca7201f92b1ca).

- [`document\hdf5\H5Pset_vlen_mem_manager`](../../docs/core_catalog/bindings/document.lm2#L39084)

  H5Pset_vlen_mem_manager() sets the memory manager for variable-length datatype allocation in H5Dread() and free in H5Dvlen_reclaim().

  **Результат:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pset_vlen_mem_manager(plist_id := input_plist_id; alloc_func := input_alloc_func; alloc_info := input_alloc_info; free_func := input_free_func; free_info := input_free_info)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Pdxpl.c:1541](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pdxpl.c#L1541) · [H5Ppublic.h:8351](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L8351)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_04499cd5f28d9be4).

### Параметры коннектора и поиска типов

| Аргументы | Назначение и использование |
| --- | --- |
| `path` | Имя объекта/атрибута или путь; src/dst и old/new различают исходное и новое имя. Имя задаётся относительно соответствующего loc_id. |
| `plist_id` | Property lists для создания, доступа и передачи данных. Передают список класса, который указан данным аргументом: например fapl — доступ к файлу, dxpl — передача dataset. |
| `op_data`, `func` | Callback обхода/преобразования и передаваемое ему пользовательское состояние. Callback получает сведения о текущем объекте по своему контракту. |
| `vol_id`, `vol_info`, `new_vol_id`, `new_vol_info`, `cap_flags`, `path` | VOL-коннектор и его настройки; path задаёт путь поиска уже именованного типа, cap_flags получает доступные возможности. |

- [`document\hdf5\H5Padd_merge_committed_dtype_path`](../../docs/core_catalog/bindings/document.lm2#L41775)

  H5Padd_merge_committed_dtype_path() adds a path, `path`, which points to a committed datatype, to the current list of suggested paths stored in the object copy property list plist_id. The search as described in the next paragraph is effective only if the #H5O_COPY_MERGE_COMMITTED_DTYPE_FLAG is enabled in the object copy property list via H5Pset_copy_object().

  **Результат:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Padd_merge_committed_dtype_path(plist_id := input_plist_id; path := input_path)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Pocpypl.c:661](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pocpypl.c#L661) · [H5Ppublic.h:9710](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L9710)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_90e7be70fc7a9cf3).

- [`document\hdf5\H5Pfree_merge_committed_dtype_paths`](../../docs/core_catalog/bindings/document.lm2#L37321)

  H5Pfree_merge_committed_dtype_paths() clears the suggested paths stored in the object copy property list `plist_id.` These are the suggested paths previously set with H5Padd_merge_committed_dtype_path().

  **Результат:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pfree_merge_committed_dtype_paths(plist_id := input_plist_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Pocpypl.c:724](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pocpypl.c#L724) · [H5Ppublic.h:9825](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L9825)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_258ab2f880f6f733).

- [`document\hdf5\H5Pget_mcdt_search_cb`](../../docs/core_catalog/bindings/document.lm2#L46293)

  H5Pget_mcdt_search_cb() retrieves the user-defined callback function and the user data that are set via H5Pset_mcdt_search_cb() in the object copy property list plist_id.

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pget_mcdt_search_cb(plist_id := input_plist_id; func := input_func; op_data := input_op_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Ppublic.h:9901](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L9901) · [H5Ppublic.h:9938](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L9938)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_564b0df34feea6b3).

- [`document\hdf5\H5Pget_vol_cap_flags`](../../docs/core_catalog/bindings/document.lm2#L47068)

  H5Pget_vol_cap_flags() queries the current VOL connector information for a FAPL to retrieve the capability flags for the VOL connector stack, as will be used by a file open or create operation that uses this FAPL.

  **Результат:** \herr_t

  Success:        Non-negative
  Failure:        Negative

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pget_vol_cap_flags(plist_id := input_plist_id; cap_flags := input_cap_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Pfapl.c:6179](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pfapl.c#L6179) · [H5Ppublic.h:5491](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L5491)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_d85fd4d326c85785).

- [`document\hdf5\H5Pget_vol_id`](../../docs/core_catalog/bindings/document.lm2#L46742)

  H5Pget_vol_id() returns the VOL connector identifier `vol_id` for the file access property list `plist_id.` This identifier should be closed with H5VLclose().

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pget_vol_id(plist_id := input_plist_id; vol_id := input_vol_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Ppublic.h:4165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L4165) · [H5Ppublic.h:4182](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L4182)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_ca5e3244b7a679da).

- [`document\hdf5\H5Pget_vol_info`](../../docs/core_catalog/bindings/document.lm2#L47374)

  H5Pget_vol_info() returns a copy of the VOL information `vol_info` for a connector specified by the file access property list plist_id.

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pget_vol_info(plist_id := input_plist_id; vol_info := input_vol_info)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Ppublic.h:4183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L4183) · [H5Ppublic.h:4200](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L4200)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_ef04b151d356ba27).

- [`document\hdf5\H5Pset_mcdt_search_cb`](../../docs/core_catalog/bindings/document.lm2#L39103)

  H5Pset_mcdt_search_cb() allows an application to set a callback function, `func`, that will be invoked before searching the destination file for a matching committed datatype. The default, global search process is described in H5Padd_merge_committed_dtype_path().

  **Результат:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pset_mcdt_search_cb(plist_id := input_plist_id; func := input_func; op_data := input_op_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Pocpypl.c:766](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pocpypl.c#L766) · [H5Ppublic.h:10032](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L10032)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_ffd6160550b5b392).

- [`document\hdf5\H5Pset_vol`](../../docs/core_catalog/bindings/document.lm2#L40617)

  H5Pset_vol() sets the VOL connector `new_vol_id` for a file access property list `plist_id` using the (optional) VOL information in new_vol_info.

  **Результат:** \herr_t

  Success:    Non-negative
  Failure:    Negative

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pset_vol(plist_id := input_plist_id; new_vol_id := input_new_vol_id; new_vol_info := input_new_vol_info)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Pfapl.c:6051](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pfapl.c#L6051) · [H5Ppublic.h:5471](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L5471)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_49df97fd8599ac14).

### Классы, списки и остальные параметры

| Аргументы | Назначение и использование |
| --- | --- |
| `name` | Имя объекта/атрибута или путь; src/dst и old/new различают исходное и новое имя. Имя задаётся относительно соответствующего loc_id. |
| `rank` | Dataspace и выборка: rank/dims задают форму, start/stride/count/block — hyperslab. Mem_space_id и file_space_id сопоставляют выбранные элементы памяти и файла. |
| `plist_id`, `fapl_id` | Property lists для создания, доступа и передачи данных. Передают список класса, который указан данным аргументом: например fapl — доступ к файлу, dxpl — передача dataset. |
| `name`, `size`, `pclass_id`, `value`, `cls_id`, `copy`, `close`, `prp_del` | Класс property list, имя/размер/значение свойства и callbacks его жизненного цикла. Default value используется при создании свойства. |

- [`document\hdf5\H5Pclose`](../../docs/core_catalog/bindings/document.lm2#L37305)

  -------------------------------------------------------------------------- NAME H5Pclose PURPOSE Routine to close a property list. USAGE herr_t H5Pclose(plist_id) hid_t plist_id; IN: Property list to close RETURNS Returns non-negative on success, negative on failure. DESCRIPTION Closes a property list. If a 'close' callback exists for the property list class, it is called before the property list is destroyed. If 'close' callbacks exist for any individual properties in the property list, they are called after the class 'close' callback.

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pclose(plist_id := input_plist_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5P.c:1435](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5P.c#L1435) · [H5Ppublic.h:625](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L625)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_648d2bc8c02e13c6).

- [`document\hdf5\H5Pclose_class`](../../docs/core_catalog/bindings/document.lm2#L37312)

  -------------------------------------------------------------------------- NAME H5Pclose_class PURPOSE Close a property list class. USAGE herr_t H5Pclose_class(cls_id) hid_t cls_id; IN: Property list class ID to class

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pclose_class(plist_id := input_plist_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5P.c:1569](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5P.c#L1569) · [H5Ppublic.h:643](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L643)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_e1113bfb39ed298b).

- [`document\hdf5\H5Pcopy`](../../docs/core_catalog/bindings/document.lm2#L37239)

  -------------------------------------------------------------------------- NAME H5Pcopy PURPOSE Routine to copy a property list or class USAGE hid_t H5Pcopy(id) hid_t id; IN: Property list or class ID to copy RETURNS Success: valid property list ID on success (non-negative) Failure: H5I_INVALID_HID (negative) DESCRIPTION Copy a property list or class and return the ID. This routine calls the class 'copy' callback after any property 'copy' callbacks are called (assuming all property 'copy' callbacks return successfully).

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pcopy(plist_id := input_plist_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5P.c:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5P.c#L66) · [H5Ppublic.h:660](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L660)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_3105c0ef8aae735b).

- [`document\hdf5\H5Pcopy_prop`](../../docs/core_catalog/bindings/document.lm2#L40444)

  H5Pcopy_prop() copies a property from one property list or class to another.

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pcopy_prop(dst_id := input_dst_id; src_id := input_src_id; name := input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5P.c:1316](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5P.c#L1316) · [H5Ppublic.h:677](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L677)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_2d826394c0d4a9ba).

- [`document\hdf5\H5Pcreate`](../../docs/core_catalog/bindings/document.lm2#L36410)

  1.12.0 The #H5P_VOL_INITIALIZE property list class was added 1.8.15 For each class, the class name returned by H5Pget_class_name() was added. The list of possible Fortran values was updated. 1.8.0 The following property list classes were added at this release: #H5P_DATASET_ACCESS, #H5P_GROUP_CREATE, #H5P_GROUP_ACCESS, #H5P_DATATYPE_CREATE, #H5P_DATATYPE_ACCESS, #H5P_ATTRIBUTE_CREATE

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pcreate(cls_id := input_cls_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5P.c:205](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5P.c#L205) · [H5Ppublic.h:713](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L713)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_c00e08f4144aae1d).

- [`document\hdf5\H5Pcreate_class`](../../docs/core_catalog/bindings/document.lm2#L42206)

  H5Pcreate_class() registers a new property list class with the library. The new property list class can inherit from an existing property list class, `parent`, or may be derived from the default “empty” class, NULL. New classes with inherited properties from existing classes may not remove those existing properties, only add or remove their own class properties. Property list classes defined and supported in the HDF5 library distribution are listed and briefly described in H5Pcreate(). The `create`, `copy`, `close` functions are called when a property list of the new class is created, copied, or closed, respectively.

  **Результат:** \hid_t{property list class}

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pcreate_class(parent := input_parent; name := input_name; create := input_create; create_data := input_create_data; copy := input_copy; copy_data := input_copy_data; close := input_close; close_data := input_close_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5P.c:129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5P.c#L129) · [H5Ppublic.h:837](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L837)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_22b3aa43a6a13bcf).

- [`document\hdf5\H5Pdecode`](../../docs/core_catalog/bindings/document.lm2#L38177)

  Given a binary property list description in a buffer, H5Pdecode() reconstructs the HDF5 property list and returns an identifier for the new property list. The binary description of the property list is encoded by H5Pencode().

  **Результат:** \hid_ti{object}

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pdecode(buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5P.c:834](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5P.c#L834) · [H5Ppublic.h:880](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L880)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_3bb03368c0905dea).

- [`document\hdf5\H5Pencode1`](../../docs/core_catalog/bindings/document.lm2#L45447)

  H5Pencode1() encodes the property list `plist_id` into the binary buffer `buf.`

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pencode1(plist_id := input_plist_id; buf := input_buf; nalloc := input_nalloc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Pdeprec.c:469](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pdeprec.c#L469) · [H5Ppublic.h:10378](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L10378)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_e7d0bbf501b7a161).

- [`document\hdf5\H5Pencode2`](../../docs/core_catalog/bindings/document.lm2#L45488)

  H5Pencode2() encodes the property list `plist_id` into the binary buffer `buf`, according to the file format setting specified by the file access property list `fapl_id.`

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pencode2(plist_id := input_plist_id; buf := input_buf; nalloc := input_nalloc; fapl_id := input_fapl_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5P.c:786](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5P.c#L786) · [H5Ppublic.h:909](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L909)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_6c848cdd7d35a39b).

- [`document\hdf5\H5Pequal`](../../docs/core_catalog/bindings/document.lm2#L36879)

  H5Pequal() compares two property lists or classes to determine whether they are equal to one another.

  **Результат:** \htri_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pequal(id1 := input_id1; id2 := input_id2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5P.c:981](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5P.c#L981) · [H5Ppublic.h:963](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L963)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_14ff1ef5a7afaecc).

- [`document\hdf5\H5Pexist`](../../docs/core_catalog/bindings/document.lm2#L41758)

  H5Pexist() determines whether a property exists within a property list or class.

  **Результат:** \htri_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pexist(plist_id := input_plist_id; name := input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5P.c:666](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5P.c#L666) · [H5Ppublic.h:983](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L983)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_4eb7059e5eba4337).

- [`document\hdf5\H5Pget`](../../docs/core_catalog/bindings/document.lm2#L44685)

  H5Pget() retrieves a copy of the value for a property in a property list. If there is a `get` callback routine registered for this property, the copy of the value of the property will first be passed to that routine and any changes to the copy of the value will be used when returning the property value from this routine.

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pget(plist_id := input_plist_id; name := input_name; value := input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Ppublic.h:1001](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L1001) · [H5Ppublic.h:1032](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L1032)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_713ed1b627359a10).

- [`document\hdf5\H5Pget_class`](../../docs/core_catalog/bindings/document.lm2#L37245)

  1.6.0 Return type changed in this release.

  **Пример из документации:**

  ```c
           plist_class_id = H5Pget_class (dsetA_plist);

           if H5Pequal (plist_class_id, H5P_OBJECT_CREATE) = true;
               [ H5P_OBJECT_CREATE is the property list class    ]
               [ returned by H5Pget_class.                        ]

           else if H5Pequal (plist_class_id, H5P_DATASET_CREATE) = true;
               [ H5P_DATASET_CREATE is the property list class.  ]

           else if H5Pequal (plist_class_id, H5P_DATASET_XFER) = true;
               [ H5P_DATASET_XFER is the property list class.    ]

           .
           .   [ Continuing the iteration until a match is found. ]
           .
  ```

  Example included in the pinned source documentation; not executed here.

  Источник: [H5P.c:872](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5P.c#L872) · [H5Ppublic.h:1033](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L1033)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_00d70399d9c5af5c).

- [`document\hdf5\H5Pget_class_name`](../../docs/core_catalog/bindings/document.lm2#L37226)

  -------------------------------------------------------------------------- NAME H5Pget_class_name PURPOSE Routine to query the name of a generic property list class USAGE char *H5Pget_class_name(pclass_id) hid_t pclass_id; IN: Property class to query RETURNS Success: Pointer to a malloc'ed string containing the class name Failure: NULL DESCRIPTION This routine retrieves the name of a generic property list class. The pointer to the name must be free'd by the user for successful calls.

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pget_class_name(pclass_id := input_pclass_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5P.c:1478](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5P.c#L1478) · [H5Ppublic.h:1096](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L1096)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_2edbbc46d1dc2f9e).

- [`document\hdf5\H5Pget_class_parent`](../../docs/core_catalog/bindings/document.lm2#L37213)

  -------------------------------------------------------------------------- NAME H5Pget_class_parent PURPOSE routine to query the parent class of a generic property class USAGE hid_t H5Pget_class_parent(pclass_id) hid_t pclass_id; IN: Property class to query RETURNS Success: ID of parent class object Failure: H5I_INVALID_HID (negative) DESCRIPTION This routine retrieves an ID for the parent class of a property class.

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pget_class_parent(pclass_id := input_pclass_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5P.c:1518](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5P.c#L1518) · [H5Ppublic.h:1240](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L1240)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_eb571e30a8640091).

- [`document\hdf5\H5Pget_evict_on_close`](../../docs/core_catalog/bindings/document.lm2#L46460)

  The library's metadata cache is fairly conservative about holding on to HDF5 object metadata (object headers, chunk index structures, etc.), which can cause the cache size to grow, resulting in memory pressure on an application or system. When enabled, the "evict on close" property will cause all metadata for an object to be immediately evicted from the cache as long as it is not referenced by any other open object.

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pget_evict_on_close(fapl_id := input_fapl_id; evict_on_close := input_evict_on_close)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Ppublic.h:3601](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L3601) · [H5Ppublic.h:3627](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L3627)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_9aa4dc8c74086344).

- [`document\hdf5\H5Pget_gc_references`](../../docs/core_catalog/bindings/document.lm2#L47793)

  H5Pget_gc_references() returns the current setting for the garbage collection references property from the specified file access property list. The garbage collection references property is set by H5Pset_gc_references().

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pget_gc_references(fapl_id := input_fapl_id; gc_ref := input_gc_ref)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Ppublic.h:3776](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L3776) · [H5Ppublic.h:3797](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L3797)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_48e741a67295ff8b).

- [`document\hdf5\H5Pget_map_iterate_hints`](../../docs/core_catalog/bindings/document.lm2#L47607)

  H5Pget_map_iterate() returns the map iterate hints, `key_prefetch_size` and `key_alloc_size`, as set by H5Pset_map_iterate_hints().

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pget_map_iterate_hints(mapl_id := input_mapl_id; key_prefetch_size := input_key_prefetch_size; key_alloc_size := input_key_alloc_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Ppublic.h:9260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L9260) · [H5Ppublic.h:9278](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L9278)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_6ebba2436f9c4161).

- [`document\hdf5\H5Pget_mdc_config`](../../docs/core_catalog/bindings/document.lm2#L45573)

  The fields of the #H5AC_cache_config_t structure are shown below: H5ACpublic.h H5AC_cache_config_t_snip \click4more

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pget_mdc_config(plist_id := input_plist_id; config_ptr := input_config_ptr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Ppublic.h:3829](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L3829) · [H5Ppublic.h:3866](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L3866)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_f67dd3749cf6ea3d).

- [`document\hdf5\H5Pget_mdc_image_config`](../../docs/core_catalog/bindings/document.lm2#L45599)

  H5Pget_mdc_image_config() retrieves the metadata cache image values into `config_ptr` for the file access property list specified in \p plist_id.

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pget_mdc_image_config(plist_id := input_plist_id; config_ptr := input_config_ptr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Ppublic.h:3867](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L3867) · [H5Ppublic.h:3887](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L3887)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_7ac5f3e548e60a28).

- [`document\hdf5\H5Pget_mdc_log_options`](../../docs/core_catalog/bindings/document.lm2#L46681)

  The metadata cache is a central part of the HDF5 library through which all file metadata reads and writes take place. File metadata is normally invisible to the user and is used by the library for purposes such as locating and indexing data. File metadata should not be confused with user metadata, which consists of attributes created by users and attached to HDF5 objects such as datasets via H5A API calls.

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pget_mdc_log_options(plist_id := input_plist_id; is_enabled := input_is_enabled; location := input_location; location_size := input_location_size; start_on_access := input_start_on_access)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Ppublic.h:3888](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L3888) · [H5Ppublic.h:3931](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L3931)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_a7a4b4909785621e).

- [`document\hdf5\H5Pget_mpi_params`](../../docs/core_catalog/bindings/document.lm2#L46397)

  H5Pget_mpi_params() gets the MPI communicator and info stored in the file access property list `fapl_id.`

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pget_mpi_params(fapl_id := input_fapl_id; comm := input_comm; info := input_info)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Ppublic.h:5658](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L5658) · [H5Ppublic.h:5673](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L5673)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_913b6d730899f946).

- [`document\hdf5\H5Pget_nprops`](../../docs/core_catalog/bindings/document.lm2#L47527)

  H5Pget_nprops() retrieves the number of properties in a property list or property list class.

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pget_nprops(id := input_id; nprops := input_nprops)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Ppublic.h:1256](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L1256) · [H5Ppublic.h:1278](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L1278)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_3ac8eaa182438d72).

- [`document\hdf5\H5Pget_obj_track_times`](../../docs/core_catalog/bindings/document.lm2#L46607)

  H5Pget_obj_track_times() queries the object creation property list, `plist_id`, to determine whether object times are being recorded.

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pget_obj_track_times(plist_id := input_plist_id; track_times := input_track_times)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Ppublic.h:2222](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L2222) · [H5Ppublic.h:2253](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L2253)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_c8e38660327e8a10).

- [`document\hdf5\H5Pget_size`](../../docs/core_catalog/bindings/document.lm2#L44906)

  H5Pget_size() retrieves the size of a property's value in bytes. This function operates on both property lists and property classes.

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pget_size(id := input_id; name := input_name; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Ppublic.h:1279](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L1279) · [H5Ppublic.h:1299](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L1299)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_5ef8c4fc68de0889).

- [`document\hdf5\H5Pget_version`](../../docs/core_catalog/bindings/document.lm2#L48070)

  H5Pget_version() retrieves the version information of various objects for a file creation property list. Any pointer parameters which are passed as NULL are not queried.

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pget_version(plist_id := input_plist_id; boot := input_boot; freelist := input_freelist; stab := input_stab; shhdr := input_shhdr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Ppublic.h:10535](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L10535) · [H5Ppublic.h:10562](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L10562)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_ec7825f4521bfa1d).

- [`document\hdf5\H5Pinsert1`](../../docs/core_catalog/bindings/document.lm2#L43457)

  H5Pinsert1() creates a new property in a property list. The property will exist only in this property list and copies made from it.

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pinsert1(plist_id := input_plist_id; name := input_name; size := input_size; value := input_value; prp_set := input_prp_set; prp_get := input_prp_get; prp_delete := input_prp_delete; prp_copy := input_prp_copy; prp_close := input_prp_close)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Pdeprec.c:255](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pdeprec.c#L255) · [H5Ppublic.h:10264](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L10264)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_a0c50e7c11ff669b).

- [`document\hdf5\H5Pinsert2`](../../docs/core_catalog/bindings/document.lm2#L44529)

  H5Pinsert2() creates a new property in a property list. The property will exist only in this property list and copies made from it.

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pinsert2(plist_id := input_plist_id; name := input_name; size := input_size; value := input_value; set := input_set; get := input_get; prp_del := input_prp_del; copy := input_copy; compare := input_compare; close := input_close)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5P.c:445](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5P.c#L445) · [H5Ppublic.h:1300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L1300)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_a55eb56463967b6d).

- [`document\hdf5\H5Pisa_class`](../../docs/core_catalog/bindings/document.lm2#L37266)

  plist_id is a member of the property list class pclass_id.

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pisa_class(plist_id := input_plist_id; pclass_id := input_pclass_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5P.c:1038](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5P.c#L1038) · [H5Ppublic.h:1550](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L1550)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_6b933bb69fb85e3e).

- [`document\hdf5\H5Piterate`](../../docs/core_catalog/bindings/document.lm2#L47338)

  H5Piterate() iterates over the properties in the property object specified in `id`, which may be either a property list or a property class, performing a specified operation on each property in turn.

  **Результат:** On success: the return value of the last call to `iter_func` if
  it was non-zero; zero if all properties have been processed.
  On Failure, a negative value

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Piterate(id := input_id; idx := input_idx; iter_func := input_iter_func; iter_data := input_iter_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5P.c:1121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5P.c#L1121) · [H5Ppublic.h:1570](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L1570)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_c2cc27f121e395c3).

- [`document\hdf5\H5Pregister1`](../../docs/core_catalog/bindings/document.lm2#L43238)

  Function prototypes

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pregister1(cls_id := input_cls_id; name := input_name; size := input_size; def_value := input_def_value; prp_create := input_prp_create; prp_set := input_prp_set; prp_get := input_prp_get; prp_del := input_prp_del; prp_copy := input_prp_copy; prp_close := input_prp_close)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Pdeprec.c:72](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pdeprec.c#L72) · [H5Ppublic.h:10259](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L10259)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_4f521d758ef12f2e).

- [`document\hdf5\H5Pregister2`](../../docs/core_catalog/bindings/document.lm2#L42803)

  H5Pregister2() registers a new property with a property list class. The `cls_id` identifier can be obtained by calling H5Pcreate_class(). The property will exist in all property list objects of `cl_id` created after this routine finishes. The name of the property must not already exist, or this routine will fail. The default property value must be provided and all new property lists created with this property will have the property value set to the default value. Any of the callback routines may be set to NULL if they are not needed.

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pregister2(cls_id := input_cls_id; name := input_name; size := input_size; def_value := input_def_value; create := input_create; set := input_set; get := input_get; prp_del := input_prp_del; copy := input_copy; compare := input_compare; close := input_close)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5P.c:247](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5P.c#L247) · [H5Ppublic.h:1616](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L1616)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_a855fb73e8b651c5).

- [`document\hdf5\H5Premove`](../../docs/core_catalog/bindings/document.lm2#L41745)

  H5Premove() removes a property from a property list. Both properties which were in existence when the property list was created (i.e. properties registered with H5Pregister()) and properties added to the list after it was created (i.e. added with H5Pinsert1() may be removed from a property list. Properties do not need to be removed from a property list before the list itself is closed; they will be released automatically when H5Pclose() is called.

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Premove(plist_id := input_plist_id; name := input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5P.c:1268](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5P.c#L1268) · [H5Ppublic.h:1897](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L1897)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_c638a7bb91872e43).

- [`document\hdf5\H5Pset`](../../docs/core_catalog/bindings/document.lm2#L43664)

  H5Pset() sets a new value for a property in a property list. If there is a `set` callback routine registered for this property, the `value` will be passed to that routine and any changes to the `value` will be used when setting the property value. The information pointed to by the `value` pointer (possibly modified by the `set` callback) is copied into the property list value and may be changed by the application making the H5Pset() call without affecting the property value.

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pset(plist_id := input_plist_id; name := input_name; value := input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5P.c:611](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5P.c#L611) · [H5Ppublic.h:1923](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L1923)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_0f4e2a8a24e54ba9).

- [`document\hdf5\H5Pset_dataset_io_hyperslab_selection`](../../docs/core_catalog/bindings/document.lm2#L49000)

  H5Pset_dataset_io_hyperslab_selection() is designed to be used in conjunction with using #H5S_PLIST for the file dataspace ID when making a call to H5Dread() or H5Dwrite(). When used with #H5S_PLIST, the selection created by one or more calls to this routine is used for determining which dataset elements to access.

  **Результат:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pset_dataset_io_hyperslab_selection(plist_id := input_plist_id; rank := input_rank; op := input_op; start := input_start; stride := input_stride; count := input_count; block := input_block)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Pdxpl.c:2235](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pdxpl.c#L2235) · [H5Ppublic.h:8535](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L8535)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_1f3c06a85b8768a1).

- [`document\hdf5\H5Pset_evict_on_close`](../../docs/core_catalog/bindings/document.lm2#L39997)

  The library's metadata cache is fairly conservative about holding on to HDF5 object metadata(object headers, chunk index structures, etc.), which can cause the cache size to grow, resulting in memory pressure on an application or system. When enabled, the "evict on close" property will cause all metadata for an object to be evicted from the cache as long as metadata is not referenced by any other open object.

  **Результат:** \herr_t

  SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pset_evict_on_close(fapl_id := input_fapl_id; evict_on_close := input_evict_on_close)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Pfapl.c:4913](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pfapl.c#L4913) · [H5Ppublic.h:4542](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L4542)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_54e2d287a91b835f).

- [`document\hdf5\H5Pset_gc_references`](../../docs/core_catalog/bindings/document.lm2#L48710)

  H5Pset_gc_references() sets the flag for garbage collecting references for the file.

  **Результат:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pset_gc_references(fapl_id := input_fapl_id; gc_ref := input_gc_ref)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Pfapl.c:2399](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pfapl.c#L2399) · [H5Ppublic.h:4907](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L4907)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_3c1a5c86437aa535).

- [`document\hdf5\H5Pset_map_iterate_hints`](../../docs/core_catalog/bindings/document.lm2#L48457)

  H5Pset_map_iterate_hints() adjusts the behavior of H5Miterate() when prefetching keys for iteration. The `key_prefetch_size` parameter specifies the number of keys to prefetch at a time during iteration. The `key_alloc_size` parameter specifies the initial size of the buffer allocated to hold these prefetched keys. If this buffer is too small it will be reallocated to a larger size, though this may result in an additional I/O.

  **Результат:** \herr_t

  Non-negative on success/Negative on failure
  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pset_map_iterate_hints(mapl_id := input_mapl_id; key_prefetch_size := input_key_prefetch_size; key_alloc_size := input_key_alloc_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Pmapl.c:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pmapl.c#L133) · [H5Ppublic.h:9236](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L9236)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_d7e9ec61045a2dda).

- [`document\hdf5\H5Pset_mdc_config`](../../docs/core_catalog/bindings/document.lm2#L45584)

  The fields of the #H5AC_cache_config_t structure are shown below: H5ACpublic.h H5AC_cache_config_t_snip \click4more

  **Результат:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pset_mdc_config(plist_id := input_plist_id; config_ptr := input_config_ptr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Pfapl.c:2315](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pfapl.c#L2315) · [H5Ppublic.h:5148](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L5148)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_e4de44b047b2c53c).

- [`document\hdf5\H5Pset_mdc_image_config`](../../docs/core_catalog/bindings/document.lm2#L45609)

  H5Pset_mdc_image_config() sets the metadata cache image option with configuration values specified by `config_ptr` for the file access property list specified in `plist_id.`

  **Результат:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pset_mdc_image_config(plist_id := input_plist_id; config_ptr := input_config_ptr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Pfapl.c:2231](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pfapl.c#L2231) · [H5Ppublic.h:5694](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L5694)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_5ec7d8faea5c1417).

- [`document\hdf5\H5Pset_mdc_log_options`](../../docs/core_catalog/bindings/document.lm2#L40174)

  The metadata cache is a central part of the HDF5 library through which all file metadata reads and writes take place. File metadata is normally invisible to the user and is used by the library for purposes such as locating and indexing data. File metadata should not be confused with user metadata, which consists of attributes created by users and attached to HDF5 objects such as datasets via H5A API calls.

  **Результат:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pset_mdc_log_options(plist_id := input_plist_id; is_enabled := input_is_enabled; location := input_location; start_on_access := input_start_on_access)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Pfapl.c:4616](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pfapl.c#L4616) · [H5Ppublic.h:5178](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L5178)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_3c40b6c7b08087df).

- [`document\hdf5\H5Pset_mpi_params`](../../docs/core_catalog/bindings/document.lm2#L39947)

  H5Pset_mpi_params() sets the MPI communicator and info stored in the file access property list `fapl_id.`

  **Результат:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pset_mpi_params(fapl_id := input_fapl_id; comm := input_comm; info := input_info)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Pfapl.c:5315](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pfapl.c#L5315) · [H5Ppublic.h:5675](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L5675)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_f25e5294fc33ae8c).

- [`document\hdf5\H5Pset_nbit`](../../docs/core_catalog/bindings/document.lm2#L37338)

  1.8.8 Fortran subroutine introduced in this release.

  **Результат:** Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pset_nbit(plist_id := input_plist_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Pdcpl.c:2972](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pdcpl.c#L2972) · [H5Ppublic.h:6810](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L6810)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_670a4e9e9dbdf158).

- [`document\hdf5\H5Pset_obj_track_times`](../../docs/core_catalog/bindings/document.lm2#L40135)

  H5Pset_obj_track_times() sets a property in the object creation property list, `plist_id`, that governs the recording of times associated with an object.

  **Результат:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Pset_obj_track_times(plist_id := input_plist_id; track_times := input_track_times)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Pocpl.c:354](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pocpl.c#L354) · [H5Ppublic.h:2805](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L2805)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_b98e2440f807418d).

- [`document\hdf5\H5Punregister`](../../docs/core_catalog/bindings/document.lm2#L41714)

  H5Punregister() removes a property from a property list class. Future property lists created of that class will not contain this property; existing property lists containing this property are not affected.

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Punregister(pclass_id := input_pclass_id; name := input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5P.c:1390](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5P.c#L1390) · [H5Ppublic.h:1955](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L1955)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_211a53ecf2b6fa72).

[Все группы операторов](../operators.ru.md) · [Иерархические научные данные](document-hdf5.ru.md)
