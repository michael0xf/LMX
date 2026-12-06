# Наборы данных

Наборы данных — библиотека HDF5.

[Все группы операторов](../operators.ru.md) · [Иерархические научные данные](document-hdf5.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\hdf5`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| HDF5 | [Справка](../../docs/core_catalog/bindings/scientific_formats_hdf5.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L36111) | Чтение и запись иерархических наборов данных, многомерных массивов и метаданных. |

<a id="purpose-datasets"></a>
## Наборы данных

Dataset связывает значения с типом элемента и dataspace. Чтение и запись сопоставляют выборку в файле с областью памяти; chunk-операции работают с отдельными блоками хранения.

### Шкалы измерений

| Аргументы | Назначение и использование |
| --- | --- |
| `did`, `dsid`, `dset_id`, `obj_id` | Идентификатор открытого объекта HDF5. Loc_id задаёт объект, относительно которого разрешается имя; остальные идентификаторы выбирают файл, dataset, атрибут или группу напрямую. |
| `name` | Имя объекта/атрибута или путь; src/dst и old/new различают исходное и новое имя. Имя задаётся относительно соответствующего loc_id. |
| `type_id` | Идентификатор типа значения. Mem_type_id описывает представление в памяти, отдельно от типа хранения dataset. |
| `op_data`, `visitor`, `visitor_data` | Callback обхода/преобразования и передаваемое ему пользовательское состояние. Callback получает сведения о текущем объекте по своему контракту. |
| `size`, `dst_buf` | Данные чтения/записи или значение заполнения с отдельными типами. Read заполняет назначение, write получает источник; размеры буфера и объём элемента учитываются отдельно. |
| `idx`, `dsid`, `label`, `dim`, `dimname`, `with_new_ref` | Номер измерения, его метка и dataset шкалы. Эти аргументы связывают размерность набора с описывающей её шкалой. |

- [`document\hdf5\H5DSattach_scale`](../../docs/core_catalog/bindings/document.lm2#L40922)

  -------------------------------------------------------------------------- Define Dimension Scale `dsid` to be associated with dimension `idx` of dataset `did.`

  **Результат:** \herr_t

  Success: SUCCEED
  Failure: FAIL

  Fails if: Bad arguments
  If DSID is not a Dimension Scale
  If DID is a Dimension Scale (A Dimension Scale cannot have scales)

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5DSattach_scale(did := input_did; dsid := input_dsid; idx := input_idx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5DS.c:115](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5DS.c#L115) · [H5DSpublic.h:811](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5DSpublic.h#L811)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_1c28e43967f3e2c0).

- [`document\hdf5\H5DSdetach_scale`](../../docs/core_catalog/bindings/document.lm2#L40936)

  -------------------------------------------------------------------------- If possible, deletes association of Dimension Scale `dsid` with dimension `idx` of dataset `did.` This deletes the entries in the #DIMENSION_LIST and #REFERENCE_LIST attributes, as defined in `subsec_dim_scales_spec_store` section of the `H5DS_UG`.

  **Результат:** \herr_t

  Success: SUCCEED
  Failure: FAIL

  Fails if: Bad arguments
  The dataset DID or DSID do not exist.
  The DSID is not a Dimension Scale
  DSID is not attached to DID.
  Note that a scale may be associated with more than dimension of the same dataset.
  If so, the detach operation only deletes one of the associations, for DID.

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5DSdetach_scale(did := input_did; dsid := input_dsid; idx := input_idx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5DS.c:726](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5DS.c#L726) · [H5DSpublic.h:842](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5DSpublic.h#L842)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_9a1814225ac4680f).

- [`document\hdf5\H5DSget_label`](../../docs/core_catalog/bindings/document.lm2#L49172)

  -------------------------------------------------------------------------- Returns the value of the #DIMENSION_LABELS for dimension `idx` of dataset `did`, if set. Up to `size` characters of the name are copied into the buffer `label.` If the label is longer than size, it will be truncated to fit. The parameter size is set to the size of the returned `label.`

  **Результат:** Upon success, size of label or zero if no label found.
  Negative if fail.

  0 if no label found, size of label if found, Failure: FAIL

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5DSget_label(did := input_did; idx := input_idx; label := input_label; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5DS.c:1978](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5DS.c#L1978) · [H5DSpublic.h:952](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5DSpublic.h#L952)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_c6a40b2c8be2b300).

- [`document\hdf5\H5DSget_num_scales`](../../docs/core_catalog/bindings/document.lm2#L48666)

  -------------------------------------------------------------------------- H5DSget_num_scales() determines how many Dimension Scales are attached to dimension `idx` of dataset `did.`

  **Результат:** Returns the number of Dimension Scales associated
  with `did`, if successful, otherwise returns a
  negative value.

  Success: number of scales
  Failure: FAIL

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5DSget_num_scales(did := input_did; idx := input_idx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5DS.c:2363](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5DS.c#L2363) · [H5DSpublic.h:908](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5DSpublic.h#L908)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_7c70ae63a6457ee4).

- [`document\hdf5\H5DSget_scale_name`](../../docs/core_catalog/bindings/document.lm2#L47172)

  -------------------------------------------------------------------------- H5DSget_scale_name() retrieves the name attribute for scale `did.`

  **Результат:** Upon success, the length of the scale name or zero if no name found.
  Negative if fail.

  size of name if found, zero if not found,  Failure: FAIL

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5DSget_scale_name(did := input_did; name := input_name; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5DS.c:2122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5DS.c#L2122) · [H5DSpublic.h:982](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5DSpublic.h#L982)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_0fd128f704c2599a).

- [`document\hdf5\H5DSis_attached`](../../docs/core_catalog/bindings/document.lm2#L40954)

  -------------------------------------------------------------------------- Report if dimension scale `dsid` is currently attached to dimension `idx` of dataset `did.`

  **Результат:** \htri_t

  1: both the DS and the dataset pointers match
  0: one of them or both do not match
  FAIL (-1): error

  Fails if: Bad arguments
  If DSID is not a Dimension Scale
  If DID is a Dimension Scale (A Dimension Scale cannot have scales)

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5DSis_attached(did := input_did; dsid := input_dsid; idx := input_idx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5DS.c:1223](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5DS.c#L1223) · [H5DSpublic.h:1089](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5DSpublic.h#L1089)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_7d411276bdc6ba6c).

- [`document\hdf5\H5DSis_scale`](../../docs/core_catalog/bindings/document.lm2#L36468)

  -------------------------------------------------------------------------- H5DSis_scale() determines if `did` is a Dimension Scale, i.e., has class="DIMENSION_SCALE").

  **Результат:** \htri_t

  1, is, 0, not, FAIL, error

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5DSis_scale(did := input_did)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5DS.c:2238](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5DS.c#L2238) · [H5DSpublic.h:1016](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5DSpublic.h#L1016)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_83b26a7b8da7a3c7).

- [`document\hdf5\H5DSiterate_scales`](../../docs/core_catalog/bindings/document.lm2#L49195)

  -------------------------------------------------------------------------- H5DSiterate_scales() iterates over the scales attached to dimension `dim` of dataset `did.` For each scale in the list, the `visitor_data` and some additional information, specified below, are passed to the `visitor` function. The iteration begins with the `idx` object in the group and the next element to be processed by the operator is returned in `idx.` If `idx` is NULL, then the iterator starts at the first group member; since no stopping point is returned in this case, the iterator cannot be restarted if one of the calls to its operator returns non-zero.

  **Результат:** Returns the return value of the last operator if it was
  non-zero, or zero if all scales were processed.

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5DSiterate_scales(did := input_did; dim := input_dim; idx := input_idx; visitor := input_visitor; visitor_data := input_visitor_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5DS.c:1572](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5DS.c#L1572) · [H5DSpublic.h:1032](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5DSpublic.h#L1032)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_4a600f0464de1016).

- [`document\hdf5\H5DSset_label`](../../docs/core_catalog/bindings/document.lm2#L49038)

  -------------------------------------------------------------------------- Sets the #DIMENSION_LABELS for dimension `idx` of dataset `did.` If the dimension had a label, the new value replaces the old.

  **Результат:** \herr_t

  Success: SUCCEED, Failure: FAIL

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5DSset_label(did := input_did; idx := input_idx; label := input_label)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5DS.c:1783](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5DS.c#L1783) · [H5DSpublic.h:929](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5DSpublic.h#L929)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_69d38e326bd7d584).

- [`document\hdf5\H5DSset_scale`](../../docs/core_catalog/bindings/document.lm2#L41512)

  -------------------------------------------------------------------------- The dataset `dsid` is converted to a Dimension Scale dataset, as defined above. Creates the CLASS attribute, set to the value "DIMENSION_SCALE" and an empty #REFERENCE_LIST attribute, as described in `subsec_dim_scales_spec_store` section of the `H5DS_UG`.

  **Результат:** \herr_t

  Success: SUCCEED, Failure: FAIL

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5DSset_scale(dsid := input_dsid; dimname := input_dimname)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5DS.c:58](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5DS.c#L58) · [H5DSpublic.h:873](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5DSpublic.h#L873)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_2c1c0d2767e2189c).

- [`document\hdf5\H5DSwith_new_ref`](../../docs/core_catalog/bindings/document.lm2#L46520)

  -------------------------------------------------------------------------- H5DSwith_new_ref() takes any object identifier and checks if new references are used for dimension scales. Currently, new references are used when the object's terminal VOL connector is not the native one -- a pass-through connector stacked over the native connector still has a native terminal connector, and so does not count -- or when H5_DIMENSION_SCALES_WITH_NEW_REF is set up via configure option.

  **Результат:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5DSwith_new_ref(obj_id := input_obj_id; with_new_ref := input_with_new_ref)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5DS.c:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5DS.c#L21) · [H5DSpublic.h:789](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5DSpublic.h#L789)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_9f6ea9808700f8a0).

- [`document\hdf5\H5Dscatter`](../../docs/core_catalog/bindings/document.lm2#L38303)

  -------------------------------------------------------------------------- H5Dscatter() retrieves data from the supplied callback op and scatters it to the supplied buffer `dst_buf` in a manner similar to data being written to a dataset.

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Dscatter(op := input_op; op_data := input_op_data; type_id := input_type_id; dst_space_id := input_dst_space_id; dst_buf := input_dst_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Dpublic.h:1620](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L1620) · [H5Dpublic.h:1656](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L1656)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_9489667bf54c8b81).

- [`document\hdf5\H5Dset_extent`](../../docs/core_catalog/bindings/document.lm2#L45092)

  -------------------------------------------------------------------------- H5Dset_extent() sets the current dimensions of the chunked dataset `dset_id` to the sizes specified in size.

  **Результат:** \herr_t

  Non-negative on success, negative on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Dset_extent(dset_id := input_dset_id; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5D.c:1980](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5D.c#L1980) · [H5Dpublic.h:1496](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L1496)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_137ce6b1ee518e4b).

- [`document\hdf5\H5Dset_extent_async`](../../docs/core_catalog/bindings/document.lm2#L50047)

  ------------------------------------------------------------------------- Function: H5Dset_extent_async

  **Результат:** Non-negative on success, negative on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Dset_extent_async(app_file := input_app_file; app_func := input_app_func; app_line := input_app_line; dset_id := input_dset_id; size := input_size; es_id := input_es_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5D.c:2005](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5D.c#L2005) · [H5Dpublic.h:1565](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L1565)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_ef0d1862ff93ce6d).

### Доступ к блокам хранения

| Аргументы | Назначение и использование |
| --- | --- |
| `dset_id`, `loc_id`, `did` | Идентификатор открытого объекта HDF5. Loc_id задаёт объект, относительно которого разрешается имя; остальные идентификаторы выбирают файл, dataset, атрибут или группу напрямую. |
| `name` | Имя объекта/атрибута или путь; src/dst и old/new различают исходное и новое имя. Имя задаётся относительно соответствующего loc_id. |
| `fspace_id` | Dataspace и выборка: rank/dims задают форму, start/stride/count/block — hyperslab. Mem_space_id и file_space_id сопоставляют выбранные элементы памяти и файла. |
| `dxpl_id`, `dapl_id` | Property lists для создания, доступа и передачи данных. Передают список класса, который указан данным аргументом: например fapl — доступ к файлу, dxpl — передача dataset. |
| `op_data` | Callback обхода/преобразования и передаваемое ему пользовательское состояние. Callback получает сведения о текущем объекте по своему контракту. |
| `buf`, `size`, `data_size`, `buf_size` | Данные чтения/записи или значение заполнения с отдельными типами. Read заполняет назначение, write получает источник; размеры буфера и объём элемента учитываются отдельно. |
| `offset`, `filters`, `filter_mask`, `addr`, `size`, `chk_idx`, `chunk_bytes`, `nchunks` | Координаты или индекс chunk, маска применённых фильтров и его байтовый размер. Axis/extension выбирают ось и величину увеличения набора. |

- [`document\hdf5\H5DOappend`](../../docs/core_catalog/bindings/document.lm2#L40979)

  -------------------------------------------------------------------------- The H5DOappend() routine extends a dataset by `extension` number of elements along a dimension specified by a dimension `axis` and writes `buf` of elements to the dataset. Dimension `axis` is 0-based. Elements’ type is described by `memtype.`

  **Результат:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5DOappend(dset_id := input_dset_id; dxpl_id := input_dxpl_id; axis := input_axis; extension := input_extension; memtype := input_memtype; buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5DO.c:71](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5DO.c#L71) · [H5DOpublic.h:283](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5DOpublic.h#L283)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_cd74acb08dbccf5b).

- [`document\hdf5\H5DOread_chunk`](../../docs/core_catalog/bindings/document.lm2#L40541)

  -------------------------------------------------------------------------- The H5DOread_chunk() reads a raw data chunk as specified by its logical `offset` in a chunked dataset `dset_id` from the dataset in the file into the application memory buffer `buf.` The data in `buf` is read directly from the file bypassing the library's internal data transfer pipeline, including filters.

  **Результат:** \herr_t

  Non-negative on success/Negative on failure

  ---------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5DOread_chunk(dset_id := input_dset_id; dxpl_id := input_dxpl_id; offset := input_offset; filters := input_filters; buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5DO.c:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5DO.c#L46) · [H5DOpublic.h:413](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5DOpublic.h#L413)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_b0dacd73f1207d05).

- [`document\hdf5\H5DOwrite_chunk`](../../docs/core_catalog/bindings/document.lm2#L40773)

  -------------------------------------------------------------------------- The H5DOwrite_chunk() writes a raw data chunk as specified by its logical `offset` in a chunked dataset `dset_id` from the application memory buffer `buf` to the dataset in the file. Typically, the data in `buf` is preprocessed in memory by a custom transformation, such as compression. The chunk will bypass the library's internal data transfer pipeline, including filters, and will be written directly to the file.

  **Результат:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5DOwrite_chunk(dset_id := input_dset_id; dxpl_id := input_dxpl_id; filters := input_filters; offset := input_offset; data_size := input_data_size; buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5DO.c:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5DO.c#L21) · [H5DOpublic.h:336](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5DOpublic.h#L336)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_c9990ad43b017f51).

- [`document\hdf5\H5Dchunk_iter`](../../docs/core_catalog/bindings/document.lm2#L40250)

  -------------------------------------------------------------------------- H5Dchunk_iter iterates over all chunks in the dataset, calling the user supplied callback with the details of the chunk and the supplied context `op_data.`

  **Результат:** \herr_t

  Non-negative on success, negative on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Dchunk_iter(dset_id := input_dset_id; dxpl_id := input_dxpl_id; cb := input_cb; op_data := input_op_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5D.c:2421](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5D.c#L2421) · [H5Dpublic.h:726](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L726)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_66864263f89ba23f).

- [`document\hdf5\H5Dget_chunk_index_type`](../../docs/core_catalog/bindings/document.lm2#L45652)

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Dget_chunk_index_type(did := input_did; idx_type := input_idx_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Dpublic.h:1759](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L1759)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_e888192cef6e8d64).

- [`document\hdf5\H5Dget_chunk_info`](../../docs/core_catalog/bindings/document.lm2#L40428)

  -------------------------------------------------------------------------- H5Dget_chunk_info() retrieves the offset coordinates, offset, filter mask, `filter_mask`, size, `size`, and address addr for the dataset specified by the identifier `dset_id` and the chunk specified by the index `index.` The chunk belongs to a set of chunks in the selection specified by `fspace_id.` If the queried chunk does not exist in the file, the size will be set to 0 and address to #HADDR_UNDEF. The value pointed to by filter_mask will not be modified. `NULL` can be passed in for any `out` parameters.

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Dget_chunk_info(dset_id := input_dset_id; fspace_id := input_fspace_id; chk_idx := input_chk_idx; offset := input_offset; filter_mask := input_filter_mask; addr := input_addr; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Dpublic.h:759](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L759) · [H5Dpublic.h:808](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L808)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_f69e274a69adfa74).

- [`document\hdf5\H5Dget_chunk_info_by_coord`](../../docs/core_catalog/bindings/document.lm2#L45024)

  -------------------------------------------------------------------------- H5Dget_chunk_info_by_coord() retrieves the `filter_mask`, `size`, and `addr` for a chunk in the dataset specified by `dset_id`, using the coordinates specified by `offset.`

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Dget_chunk_info_by_coord(dset_id := input_dset_id; offset := input_offset; filter_mask := input_filter_mask; addr := input_addr; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Dpublic.h:691](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L691) · [H5Dpublic.h:723](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L723)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_56ea129504df02b1).

- [`document\hdf5\H5Dget_chunk_storage_size`](../../docs/core_catalog/bindings/document.lm2#L45065)

  -------------------------------------------------------------------------- H5Dget_chunk_storage_size() returns the size in bytes allocated in the file for a raw data chunk as specified by its logical `offset` in the dataset `dset_id.` The size is returned in `chunk_nbytes.` It is the size of the compressed data if the chunk is filtered and the size may be zero if no storage is allocated yet for the dataset.

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Dget_chunk_storage_size(dset_id := input_dset_id; offset := input_offset; chunk_bytes := input_chunk_bytes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Dpublic.h:632](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L632) · [H5Dpublic.h:655](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L655)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_f91c20a53d63a804).

- [`document\hdf5\H5Dget_num_chunks`](../../docs/core_catalog/bindings/document.lm2#L40842)

  -------------------------------------------------------------------------- H5Dget_num_chunks() retrieves the number of chunks nchunks in a set of selected elements specified by `fspace_id` for a dataset specified by the identifier `dset_id.` If \p fspace_id is #H5S_ALL, the function will retrieve the total number of chunks stored for the dataset.

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Dget_num_chunks(dset_id := input_dset_id; fspace_id := input_fspace_id; nchunks := input_nchunks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Dpublic.h:657](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L657) · [H5Dpublic.h:689](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L689)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_b4f86ceac6ec246b).

- [`document\hdf5\H5Dopen1`](../../docs/core_catalog/bindings/document.lm2#L41603)

  -------------------------------------------------------------------------- H5Dopen1() opens an existing dataset for access at the location specified by `loc_id.` `loc_id` may be a file, group, dataset, named datatype or attribute. If an attribute, dataset, or named datatype is specified for loc_id then the dataset will be opened at the location where the attribute, dataset, or named datatype is attached. name is a dataset name and is used to identify the dataset in the file.

  **Результат:** \hid_t{dataset}

  \deprecation_note{H5Dopen2() or the macro H5Dopen()}

  Success:    A new dataset ID
  Failure:    H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Dopen1(loc_id := input_loc_id; name := input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Ddeprec.c:152](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ddeprec.c#L152) · [H5Dpublic.h:1891](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L1891)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_f5b154323dc826cd).

- [`document\hdf5\H5Dopen2`](../../docs/core_catalog/bindings/document.lm2#L43890)

  -------------------------------------------------------------------------- H5Dopen2() opens the existing dataset specified by a location identifier and name, `loc_id` and `name`, respectively.

  **Результат:** \hid_t{dataset}

  Success:    Object ID of the dataset

  Failure:    H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Dopen2(loc_id := input_loc_id; name := input_name; dapl_id := input_dapl_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5D.c:377](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5D.c#L377) · [H5Dpublic.h:397](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L397)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_ab8b0176e0528d47).

- [`document\hdf5\H5Dopen_async`](../../docs/core_catalog/bindings/document.lm2#L49792)

  ------------------------------------------------------------------------- Function: H5Dopen_async

  **Результат:** Success:    A group ID
  Failure:    H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Dopen_async(app_file := input_app_file; app_func := input_app_func; app_line := input_app_line; loc_id := input_loc_id; name := input_name; dapl_id := input_dapl_id; es_id := input_es_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5D.c:407](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5D.c#L407) · [H5Dpublic.h:431](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L431)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_da7fba976bad53f7).

- [`document\hdf5\H5Dread_chunk1`](../../docs/core_catalog/bindings/document.lm2#L40519)

  -------------------------------------------------------------------------- H5Dread_chunk1() reads a raw data chunk as specified by its logical offset `offset` in a chunked dataset `dset_id` from the dataset in the file into the application memory buffer `buf.` The data in `buf` is read directly from the file bypassing the library's internal data transfer pipeline, including filters.

  **Результат:** \herr_t

  \deprecation_note{H5Dread_chunk2() or the macro H5Dread_chunk()}

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Dread_chunk1(dset_id := input_dset_id; dxpl_id := input_dxpl_id; offset := input_offset; filters := input_filters; buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Dpublic.h:1998](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L1998) · [H5Dpublic.h:2065](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L2065)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_8ac616c4cfeaa621).

- [`document\hdf5\H5Dread_chunk2`](../../docs/core_catalog/bindings/document.lm2#L40566)

  -------------------------------------------------------------------------- H5Dread_chunk2() reads a raw data chunk as specified by its logical offset `offset` in a chunked dataset `dset_id` from the dataset in the file into the application memory buffer `buf.` The data in `buf` is read directly from the file bypassing the library's internal data transfer pipeline, including filters.

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Dread_chunk2(dset_id := input_dset_id; dxpl_id := input_dxpl_id; offset := input_offset; filters := input_filters; buf := input_buf; buf_size := input_buf_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Dpublic.h:1328](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L1328) · [H5Dpublic.h:1391](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L1391)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_ee93ff2a44ad44d6).

- [`document\hdf5\H5Dwrite_chunk`](../../docs/core_catalog/bindings/document.lm2#L40749)

  -------------------------------------------------------------------------- H5Dwrite_chunk() writes a raw data chunk as specified by its logical offset `offset` in a chunked dataset `dset_id` from the application memory buffer `buf` to the dataset in the file. Typically, the data in `buf` is preprocessed in memory by a custom transformation, such as compression. The chunk will bypass the library's internal data transfer pipeline, including filters, and will be written directly to the file. Only one chunk can be written with this function.

  **Результат:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Dwrite_chunk(dset_id := input_dset_id; dxpl_id := input_dxpl_id; filters := input_filters; offset := input_offset; data_size := input_data_size; buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5D.c:1481](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5D.c#L1481) · [H5Dpublic.h:1251](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L1251)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_99a557f42e75a702).

- [`document\hdf5\H5dont_atexit`](../../docs/core_catalog/bindings/document.lm2#L53503)

  ------------------------------------------------------------------------- Function: H5dont_atexit

  **Результат:** Success:    non-negative

  Failure:    negative if this function is called more than
  once or if it is called too late.

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5dont_atexit()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [H5.c:508](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5.c#L508) · [H5public.h:582](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5public.h#L582)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_b7ee4e2341aa02b3).

### Чтение и запись значений

| Аргументы | Назначение и использование |
| --- | --- |
| `dset_id` | Идентификатор открытого объекта HDF5. Loc_id задаёт объект, относительно которого разрешается имя; остальные идентификаторы выбирают файл, dataset, атрибут или группу напрямую. |
| `mem_type_id`, `type_id` | Идентификатор типа значения. Mem_type_id описывает представление в памяти, отдельно от типа хранения dataset. |
| `mem_space_id`, `file_space_id`, `space_id` | Dataspace и выборка: rank/dims задают форму, start/stride/count/block — hyperslab. Mem_space_id и file_space_id сопоставляют выбранные элементы памяти и файла. |
| `dxpl_id` | Property lists для создания, доступа и передачи данных. Передают список класса, который указан данным аргументом: например fapl — доступ к файлу, dxpl — передача dataset. |
| `operator_data` | Callback обхода/преобразования и передаваемое ему пользовательское состояние. Callback получает сведения о текущем объекте по своему контракту. |
| `buf`, `fill`, `fill_type_id`, `buf_type_id`, `size` | Данные чтения/записи или значение заполнения с отдельными типами. Read заполняет назначение, write получает источник; размеры буфера и объём элемента учитываются отдельно. |

- [`document\hdf5\H5Dfill`](../../docs/core_catalog/bindings/document.lm2#L51393)

  -------------------------------------------------------------------------- H5Dfill() fills the dataspace selection, `space_id`, in memory with the fill value specified in `fill.` If `fill` is NULL, a fill value of 0 (zero) is used.

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Dfill(fill := input_fill; fill_type_id := input_fill_type_id; buf := input_buf; buf_type_id := input_buf_type_id; space_id := input_space_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5D.c:1734](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5D.c#L1734) · [H5Dpublic.h:1457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L1457)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_103bd66a352cb855).

- [`document\hdf5\H5Diterate`](../../docs/core_catalog/bindings/document.lm2#L51706)

  -------------------------------------------------------------------------- H5Diterate() iterates over all the data elements in the memory buffer `buf`, executing the callback function op once for each such data element.

  **Результат:** \success{The return value of the first operator that returns
  non-zero, or zero if all members were processed with no
  operator returning non-zero.}
  \failure{Negative if an error occurs in the library, or the negative
  value returned by one of the operators.}

  Returns the return value of the last operator if it was non-zero,
  or zero if all elements were processed. Otherwise returns a
  negative value.

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Diterate(buf := input_buf; type_id := input_type_id; space_id := input_space_id; op := input_op; operator_data := input_operator_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5D.c:1785](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5D.c#L1785) · [H5Dpublic.h:1394](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L1394)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_0bc5f03784190de8).

- [`document\hdf5\H5Dread`](../../docs/core_catalog/bindings/document.lm2#L40340)

  -------------------------------------------------------------------------- H5Dread() reads a dataset, specified by its identifier dset_id, from the file into an application memory buffer \p buf. Data transfer properties are defined by the argument \p dxpl_id. The memory datatype of the (partial) dataset is identified by the identifier `mem_type_id.` The part of the dataset to read is defined by `mem_space_id` and \p file_space_id.

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Dread(dset_id := input_dset_id; mem_type_id := input_mem_type_id; mem_space_id := input_mem_space_id; file_space_id := input_file_space_id; dxpl_id := input_dxpl_id; buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Dpublic.h:831](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L831) · [H5Dpublic.h:948](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L948)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_c8fc3c00ee71a347).

- [`document\hdf5\H5Dread_async`](../../docs/core_catalog/bindings/document.lm2#L50366)

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Dread_async(app_file := input_app_file; app_func := input_app_func; app_line := input_app_line; dset_id := input_dset_id; mem_type_id := input_mem_type_id; mem_space_id := input_mem_space_id; file_space_id := input_file_space_id; dxpl_id := input_dxpl_id; buf := input_buf; es_id := input_es_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Dpublic.h:1003](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L1003)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_1a9a8602fac331af).

- [`document\hdf5\H5Dread_multi`](../../docs/core_catalog/bindings/document.lm2#L53329)

  -------------------------------------------------------------------------- H5Dread_multi() reads data from `count` datasets, whose identifiers are listed in the `dset_id` array, from the file into multiple application memory buffers listed in the `buf` array. Data transfer properties are defined by the argument `dxpl_id.` The memory datatypes of each dataset are listed by identifier in the \p mem_type_id array. The parts of each dataset to read are listed by identifier in the `file_space_id` array, and the parts of each application memory buffer to read to are listed by identifier in the mem_space_id array. All array parameters have length `count.`

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Dread_multi(count := input_count; dset_id := input_dset_id; mem_type_id := input_mem_type_id; mem_space_id := input_mem_space_id; file_space_id := input_file_space_id; dxpl_id := input_dxpl_id; buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Dpublic.h:951](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L951) · [H5Dpublic.h:994](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L994)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_57f0eec12f5f8042).

- [`document\hdf5\H5Dread_multi_async`](../../docs/core_catalog/bindings/document.lm2#L50603)

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Dread_multi_async(app_file := input_app_file; app_func := input_app_func; app_line := input_app_line; count := input_count; dset_id := input_dset_id; mem_type_id := input_mem_type_id; mem_space_id := input_mem_space_id; file_space_id := input_file_space_id; dxpl_id := input_dxpl_id; buf := input_buf; es_id := input_es_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Dpublic.h:1017](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L1017)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_c4ed27cdac5ff92b).

- [`document\hdf5\H5Dvlen_get_buf_size`](../../docs/core_catalog/bindings/document.lm2#L40401)

  -------------------------------------------------------------------------- H5Dvlen_get_buf_size() determines the number of bytes required to store the VL data from the dataset, using \p space_id for the selection in the dataset on disk and the \p type_id for the memory representation of the VL data in memory. size is returned with the number of bytes required to store the VL data in memory.

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Dvlen_get_buf_size(dset_id := input_dset_id; type_id := input_type_id; space_id := input_space_id; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Dpublic.h:1430](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L1430) · [H5Dpublic.h:1455](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L1455)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_29bbc2ca4004d2cb).

- [`document\hdf5\H5Dvlen_reclaim`](../../docs/core_catalog/bindings/document.lm2#L40360)

  -------------------------------------------------------------------------- H5Dvlen_reclaim() reclaims memory buffers created to store VL datatypes.

  **Результат:** \herr_t

  \deprecation_note{H5Treclaim()}

  Non-negative on success, negative on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Dvlen_reclaim(type_id := input_type_id; space_id := input_space_id; dxpl_id := input_dxpl_id; buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Ddeprec.c:293](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ddeprec.c#L293) · [H5Dpublic.h:1961](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L1961)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_311b16c29a2c052b).

- [`document\hdf5\H5Dwrite`](../../docs/core_catalog/bindings/document.lm2#L40315)

  -------------------------------------------------------------------------- H5Dwrite() writes a (partial) dataset, specified by its identifier `dset_id`, from the application memory buffer \p buf into the file. Data transfer properties are defined by the argument `dxpl_id.` The memory datatype of the (partial) dataset is identified by the identifier `mem_type_id.` The part of the dataset to write is defined by `mem_space_id` and `file_space_id.`

  **Результат:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Dwrite(dset_id := input_dset_id; mem_type_id := input_mem_type_id; mem_space_id := input_mem_space_id; file_space_id := input_file_space_id; dxpl_id := input_dxpl_id; buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5D.c:1317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5D.c#L1317) · [H5Dpublic.h:1025](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L1025)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_90def09158f4d107).

- [`document\hdf5\H5Dwrite_async`](../../docs/core_catalog/bindings/document.lm2#L50426)

  ------------------------------------------------------------------------- Function: H5Dwrite_async

  **Результат:** Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Dwrite_async(app_file := input_app_file; app_func := input_app_func; app_line := input_app_line; dset_id := input_dset_id; mem_type_id := input_mem_type_id; mem_space_id := input_mem_space_id; file_space_id := input_file_space_id; dxpl_id := input_dxpl_id; buf := input_buf; es_id := input_es_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5D.c:1366](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5D.c#L1366) · [H5Dpublic.h:1229](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L1229)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_a3e9487251c6ce12).

- [`document\hdf5\H5Dwrite_multi`](../../docs/core_catalog/bindings/document.lm2#L53357)

  -------------------------------------------------------------------------- H5Dwrite_multi() writes data to `count` datasets, whose identifiers are listed in the `dset_id` array, from multiple application memory buffers listed in the `buf` array. Data transfer properties are defined by the argument `dxpl_id.` The memory datatypes of each dataset are listed by identifier in the `mem_type_id` array. The parts of each dataset to write are listed by identifier in the \p file_space_id array, and the parts of each application memory buffer to write from are listed by identifier in the `mem_space_id` array. All array parameters have length `count.`

  **Результат:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Dwrite_multi(count := input_count; dset_id := input_dset_id; mem_type_id := input_mem_type_id; mem_space_id := input_mem_space_id; file_space_id := input_file_space_id; dxpl_id := input_dxpl_id; buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5D.c:1408](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5D.c#L1408) · [H5Dpublic.h:1176](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L1176)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_966b54bc358fdcf2).

- [`document\hdf5\H5Dwrite_multi_async`](../../docs/core_catalog/bindings/document.lm2#L50891)

  ------------------------------------------------------------------------- Function: H5Dwrite_multi_async

  **Результат:** Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Dwrite_multi_async(app_file := input_app_file; app_func := input_app_func; app_line := input_app_line; count := input_count; dset_id := input_dset_id; mem_type_id := input_mem_type_id; mem_space_id := input_mem_space_id; file_space_id := input_file_space_id; dxpl_id := input_dxpl_id; buf := input_buf; es_id := input_es_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5D.c:1438](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5D.c#L1438) · [H5Dpublic.h:1243](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L1243)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_658c26e7403a8afb).

### Создание, размерности и сведения о наборе

| Аргументы | Назначение и использование |
| --- | --- |
| `dset_id`, `loc_id` | Идентификатор открытого объекта HDF5. Loc_id задаёт объект, относительно которого разрешается имя; остальные идентификаторы выбирают файл, dataset, атрибут или группу напрямую. |
| `name` | Имя объекта/атрибута или путь; src/dst и old/new различают исходное и новое имя. Имя задаётся относительно соответствующего loc_id. |
| `type_id` | Идентификатор типа значения. Mem_type_id описывает представление в памяти, отдельно от типа хранения dataset. |
| `space_id` | Dataspace и выборка: rank/dims задают форму, start/stride/count/block — hyperslab. Mem_space_id и file_space_id сопоставляют выбранные элементы памяти и файла. |
| `dcpl_id`, `dapl_id`, `lcpl_id` | Property lists для создания, доступа и передачи данных. Передают список класса, который указан данным аргументом: например fapl — доступ к файлу, dxpl — передача dataset. |
| `op_data` | Callback обхода/преобразования и передаваемое ему пользовательское состояние. Callback получает сведения о текущем объекте по своему контракту. |
| `src_buf`, `dst_buf`, `size`, `dst_buf_size` | Данные чтения/записи или значение заполнения с отдельными типами. Read заполняет назначение, write получает источник; размеры буфера и объём элемента учитываются отдельно. |

- [`document\hdf5\H5Dclose`](../../docs/core_catalog/bindings/document.lm2#L36539)

  ------------------------------------------------------------------------- Function: H5Dclose

  **Результат:** Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Dclose(dset_id := input_dset_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5D.c:451](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5D.c#L451) · [H5Dpublic.h:1742](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L1742)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_6febc02ca9f8a542).

- [`document\hdf5\H5Dclose_async`](../../docs/core_catalog/bindings/document.lm2#L50951)

  ------------------------------------------------------------------------- Function: H5Dclose_async

  **Результат:** Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Dclose_async(app_file := input_app_file; app_func := input_app_func; app_line := input_app_line; dset_id := input_dset_id; es_id := input_es_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5D.c:483](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5D.c#L483) · [H5Dpublic.h:1750](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L1750)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_fc1bcb2841a922a5).

- [`document\hdf5\H5Dcreate1`](../../docs/core_catalog/bindings/document.lm2#L42381)

  -------------------------------------------------------------------------- H5Dcreate1() creates a data set with a name, `name`, in the location specified by the identifier `loc_id.` `loc_id` may be a file, group, dataset, named datatype or attribute. If an attribute, dataset, or named datatype is specified for `loc_id` then the dataset will be created at the location where the attribute, dataset, or named datatype is attached.

  **Результат:** \hid_t{dataset}

  \deprecation_note{H5Dcreate2() or the macro H5Dcreate()}

  Success:    The object ID of the new dataset. At this
  point, the dataset is ready to receive its
  raw data. Attempting to read raw data from
  the dataset will probably return the fill
  value. The dataset should be closed when
  the caller is no longer interested in it.

  Failure:    H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Dcreate1(loc_id := input_loc_id; name := input_name; type_id := input_type_id; space_id := input_space_id; dcpl_id := input_dcpl_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Ddeprec.c:71](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ddeprec.c#L71) · [H5Dpublic.h:1822](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L1822)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_a91500c86416c558).

- [`document\hdf5\H5Dcreate2`](../../docs/core_catalog/bindings/document.lm2#L42674)

  -------------------------------------------------------------------------- H5Dcreate2() creates a new dataset named `name` at the location specified by `loc_id`, and associates constant and initial persistent properties with that dataset, including the datatype `dtype_id`, the dataspace `space_id`, and other properties as specified by the dataset creation property list `dcpl_id` and the access property list `dapl_id`, respectively. Once created, the dataset is opened for access.

  **Результат:** \hid_t{dataset}

  Success:    The object ID of the new dataset. At this
  point, the dataset is ready to receive its
  raw data. Attempting to read raw data from
  the dataset will probably return the fill
  value. The dataset should be closed when the
  caller is no longer interested in it.

  Failure:    H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Dcreate2(loc_id := input_loc_id; name := input_name; type_id := input_type_id; space_id := input_space_id; lcpl_id := input_lcpl_id; dcpl_id := input_dcpl_id; dapl_id := input_dapl_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5D.c:152](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5D.c#L152) · [H5Dpublic.h:281](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L281)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_aa81feb52d639e90).

- [`document\hdf5\H5Dcreate_anon`](../../docs/core_catalog/bindings/document.lm2#L37035)

  -------------------------------------------------------------------------- loc_id may specify a file, group, dataset, named datatype, or attribute. If an attribute, dataset, or named datatype is specified, then the dataset will be created at the location where the attribute, dataset, or named datatype is attached.

  **Результат:** Success:    The object ID of the new dataset. At this
  point, the dataset is ready to receive its
  raw data. Attempting to read raw data from
  the dataset will probably return the fill
  value. The dataset should be linked into
  the group hierarchy before being closed or
  it will be deleted. The dataset should be
  closed when the caller is no longer interested
  in it.

  Failure:    H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Dcreate_anon(loc_id := input_loc_id; type_id := input_type_id; space_id := input_space_id; dcpl_id := input_dcpl_id; dapl_id := input_dapl_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5D.c:240](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5D.c#L240) · [H5Dpublic.h:356](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L356)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_01dcc2738ca9c1cb).

- [`document\hdf5\H5Dcreate_async`](../../docs/core_catalog/bindings/document.lm2#L50315)

  ------------------------------------------------------------------------- Function: H5Dcreate_async

  **Результат:** Success:    A dataset ID
  Failure:    H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Dcreate_async(app_file := input_app_file; app_func := input_app_func; app_line := input_app_line; loc_id := input_loc_id; name := input_name; type_id := input_type_id; space_id := input_space_id; lcpl_id := input_lcpl_id; dcpl_id := input_dcpl_id; dapl_id := input_dapl_id; es_id := input_es_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5D.c:195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5D.c#L195) · [H5Dpublic.h:348](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L348)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_92fb554fc0933dda).

- [`document\hdf5\H5Ddebug`](../../docs/core_catalog/bindings/document.lm2#L36546)

  Internal API routines

  **Результат:** SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Ddebug(dset_id := input_dset_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Ddbg.c:52](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ddbg.c#L52) · [H5Dpublic.h:1756](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L1756)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_e61a33257dbe5454).

- [`document\hdf5\H5Dextend`](../../docs/core_catalog/bindings/document.lm2#L45082)

  -------------------------------------------------------------------------- H5Dextend() verifies that the dataset is at least of size `size`, extending it if necessary. The length of `size` is the same as that of the dataspace of the dataset being changed.

  **Результат:** \herr_t

  \deprecation_note{H5Dset_extent()}

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Dextend(dset_id := input_dset_id; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Ddeprec.c:208](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ddeprec.c#L208) · [H5Dpublic.h:1921](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L1921)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_08f60e28328ff5f7).

- [`document\hdf5\H5Dflush`](../../docs/core_catalog/bindings/document.lm2#L36554)

  ------------------------------------------------------------------------- Function: H5Dflush

  **Результат:** Non-negative on success, negative on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Dflush(dset_id := input_dset_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5D.c:2045](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5D.c#L2045) · [H5Dpublic.h:1594](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L1594)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_fceb3cc9d2c7b373).

- [`document\hdf5\H5Dformat_convert`](../../docs/core_catalog/bindings/document.lm2#L36562)

  ------------------------------------------------------------------------- Function: H5Dformat_convert (Internal)

  **Результат:** Non-negative on success, negative on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Dformat_convert(dset_id := input_dset_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5D.c:2124](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5D.c#L2124) · [H5Dpublic.h:1758](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L1758)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_6871b91b1aa51b75).

- [`document\hdf5\H5Dgather`](../../docs/core_catalog/bindings/document.lm2#L45147)

  -------------------------------------------------------------------------- H5Dgather() retrieves data from a selection within the supplied buffer src_buf and passes it to the supplied callback function op in a contiguous form.

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Dgather(src_space_id := input_src_space_id; src_buf := input_src_buf; type_id := input_type_id; dst_buf_size := input_dst_buf_size; dst_buf := input_dst_buf; op := input_op; op_data := input_op_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Dpublic.h:1659](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L1659) · [H5Dpublic.h:1718](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L1718)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_446f4fc0e25fb30e).

- [`document\hdf5\H5Dget_access_plist`](../../docs/core_catalog/bindings/document.lm2#L36491)

  ------------------------------------------------------------------------- Function: H5Dget_access_plist

  **Результат:** Success:    ID for a copy of the dataset access
  property list.  The template should be
  released by calling H5Pclose().

  Failure:    H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Dget_access_plist(dset_id := input_dset_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5D.c:774](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5D.c#L774) · [H5Dpublic.h:588](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L588)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_daab6f9dd632aff6).

- [`document\hdf5\H5Dget_create_plist`](../../docs/core_catalog/bindings/document.lm2#L36499)

  ------------------------------------------------------------------------- Function: H5Dget_create_plist

  **Результат:** Success:    ID for a copy of the dataset creation
  property list.  The template should be
  released by calling H5P_close().

  Failure:    H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Dget_create_plist(dset_id := input_dset_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5D.c:733](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5D.c#L733) · [H5Dpublic.h:553](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L553)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_ab20eed975c4a66d).

- [`document\hdf5\H5Dget_offset`](../../docs/core_catalog/bindings/document.lm2#L36527)

  ------------------------------------------------------------------------- Function: H5Dget_offset

  **Результат:** Success:    The address of dataset

  Failure:    HADDR_UNDEF (can also be a valid return value!)

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Dget_offset(dset_id := input_dset_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5D.c:876](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5D.c#L876) · [H5Dpublic.h:829](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L829)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_409fe26fb32392ad).

- [`document\hdf5\H5Dget_space`](../../docs/core_catalog/bindings/document.lm2#L36507)

  ------------------------------------------------------------------------- Function: H5Dget_space

  **Результат:** Success:    ID for a copy of the dataspace.  The data
  space should be released by calling
  H5Sclose().

  Failure:    H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Dget_space(dset_id := input_dset_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5D.c:583](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5D.c#L583) · [H5Dpublic.h:463](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L463)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_70fa8944cb0cd9da).

- [`document\hdf5\H5Dget_space_async`](../../docs/core_catalog/bindings/document.lm2#L50971)

  ------------------------------------------------------------------------- Function: H5Dget_space_async

  **Результат:** Success:    ID for a copy of the dataspace.  The data
  space should be released by calling
  H5Sclose().

  Failure:    H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Dget_space_async(app_file := input_app_file; app_func := input_app_func; app_line := input_app_line; dset_id := input_dset_id; es_id := input_es_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5D.c:611](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5D.c#L611) · [H5Dpublic.h:471](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L471)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_95d39270edf32678).

- [`document\hdf5\H5Dget_space_status`](../../docs/core_catalog/bindings/document.lm2#L45747)

  -------------------------------------------------------------------------- H5Dget_space_status() determines whether space has been allocated for the dataset `dset_id.`

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Dget_space_status(dset_id := input_dset_id; allocation := input_allocation)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Dpublic.h:477](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L477) · [H5Dpublic.h:508](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L508)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_c9dd2def1f4998fc).

- [`document\hdf5\H5Dget_storage_size`](../../docs/core_catalog/bindings/document.lm2#L36585)

  -------------------------------------------------------------------------- For contiguous datasets, the returned size equals the current allocated size of the raw data. For unfiltered chunked datasets, the returned size is the number of allocated chunks times the chunk size. For filtered chunked datasets, the returned size is the space required to store the filtered data. For example, if a compression filter is in use, H5Dget_storage_size() will return the total space required to store the compressed chunks.

  **Результат:** Success:    The amount of storage space allocated for the
  dataset, not counting meta data. The return
  value may be zero if no data has been stored.

  Failure:    Zero

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Dget_storage_size(dset_id := input_dset_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5D.c:832](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5D.c#L832) · [H5Dpublic.h:590](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L590)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_08a1add6458fb598).

- [`document\hdf5\H5Dget_type`](../../docs/core_catalog/bindings/document.lm2#L36515)

  ------------------------------------------------------------------------- Function: H5Dget_type

  **Результат:** Success:    ID for a copy of the datatype. The data
  type should be released by calling
  H5Tclose().

  Failure:    H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Dget_type(dset_id := input_dset_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5D.c:692](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5D.c#L692) · [H5Dpublic.h:530](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L530)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_172feab45dbe0796).

- [`document\hdf5\H5Drefresh`](../../docs/core_catalog/bindings/document.lm2#L36570)

  ------------------------------------------------------------------------- Function: H5Drefresh

  **Результат:** Non-negative on success, negative on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Drefresh(dset_id := input_dset_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5D.c:2086](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5D.c#L2086) · [H5Dpublic.h:1618](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L1618)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_4e926ea0b54ecc35).

[Все группы операторов](../operators.ru.md) · [Иерархические научные данные](document-hdf5.ru.md)
