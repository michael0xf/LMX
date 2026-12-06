# Файлы и драйверы

Файлы и драйверы — библиотека HDF5.

[Все группы операторов](../operators.ru.md) · [Иерархические научные данные](document-hdf5.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\hdf5`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| HDF5 | [Справка](../../docs/core_catalog/bindings/scientific_formats_hdf5.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L36111) | Чтение и запись иерархических наборов данных, многомерных массивов и метаданных. |

<a id="purpose-files"></a>
## Файлы и драйверы

Файл открывают или создают, выполняют операции и закрывают. VFD определяет физический доступ к данным, а VOL соединяет интерфейс объектов HDF5 с выбранным способом хранения.

### Открытые файлы и их свойства

| Аргументы | Назначение и использование |
| --- | --- |
| `file_id`, `obj_id`, `loc_id`, `object_id` | Идентификатор открытого объекта HDF5. Loc_id задаёт объект, относительно которого разрешается имя; остальные идентификаторы выбирают файл, dataset, атрибут или группу напрямую. |
| `filename`, `name` | Имя объекта/атрибута или путь; src/dst и old/new различают исходное и новое имя. Имя задаётся относительно соответствующего loc_id. |
| `fapl_id`, `fcpl_id` | Property lists для создания, доступа и передачи данных. Передают список класса, который указан данным аргументом: например fapl — доступ к файлу, dxpl — передача dataset. |
| `es_id` | Event set или запрос асинхронной операции; wait/cancel возвращают состояние и число ещё выполняемых/неотменённых операций. Timeout задаёт предел ожидания по API HDF5. |
| `flags`, `scope`, `file_info`, `config_ptr`, `intent`, `buf_ptr`, `buf_len` | Режим открытия/flush, сведения о файле и настройки cache. Буфер образа файла передают вместе с длиной. |

- [`document\hdf5\H5Fclear_elink_file_cache`](../../docs/core_catalog/bindings/document.lm2#L36749)

  ------------------------------------------------------------------------- Function: H5Fclear_elink_file_cache

  **Результат:** Success:    Non-negative
  Failure:    Negative
  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Fclear_elink_file_cache(file_id := input_file_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5F.c:2182](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5F.c#L2182) · [H5Fpublic.h:1465](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L1465)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_2b44b6325e8a2c0d).

- [`document\hdf5\H5Fclose`](../../docs/core_catalog/bindings/document.lm2#L36757)

  file_id) by flushing all data to storage.

  **Результат:** Success:    Non-negative
  Failure:    Negative
  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Fclose(file_id := input_file_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5F.c:1012](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5F.c#L1012) · [H5Fpublic.h:603](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L603)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_0179c80ef62e70c2).

- [`document\hdf5\H5Fclose_async`](../../docs/core_catalog/bindings/document.lm2#L50990)

  ------------------------------------------------------------------------- Function: H5Fclose_async

  **Результат:** SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Fclose_async(app_file := input_app_file; app_func := input_app_func; app_line := input_app_line; file_id := input_file_id; es_id := input_es_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5F.c:1047](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5F.c#L1047) · [H5Fpublic.h:658](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L658)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_5aa970d2990ba3d1).

- [`document\hdf5\H5Fcreate`](../../docs/core_catalog/bindings/document.lm2#L51371)

  H5Fcreate() is the primary function for creating HDF5 files; it creates a new HDF5 file with the specified name and property lists.

  **Результат:** \hid_t{file}

  Success:    A file ID

  Failure:    H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Fcreate(filename := input_filename; flags := input_flags; fcpl_id := input_fcpl_id; fapl_id := input_fapl_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5F.c:612](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5F.c#L612) · [H5Fpublic.h:295](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L295)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_f5e10402092aaacd).

- [`document\hdf5\H5Fcreate_async`](../../docs/core_catalog/bindings/document.lm2#L49614)

  ------------------------------------------------------------------------- Function: H5Fcreate_async

  **Результат:** Success:    A file ID
  Failure:    H5I_INVALID_HID
  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Fcreate_async(app_file := input_app_file; app_func := input_app_func; app_line := input_app_line; filename := input_filename; flags := input_flags; fcpl_id := input_fcpl_id; fapl_id := input_fapl_id; es_id := input_es_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5F.c:661](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5F.c#L661) · [H5Fpublic.h:391](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L391)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_90c3074b6fc58128).

- [`document\hdf5\H5Fflush`](../../docs/core_catalog/bindings/document.lm2#L38994)

  H5Fflush() causes all buffers associated with a file to be immediately flushed to storage without removing the data from the cache.

  **Результат:** \herr_t

  Success:    Non-negative
  Failure:    Negative
  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Fflush(object_id := input_object_id; scope := input_scope)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5F.c:945](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5F.c#L945) · [H5Fpublic.h:554](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L554)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_bf28aff92288c49d).

- [`document\hdf5\H5Fflush_async`](../../docs/core_catalog/bindings/document.lm2#L50338)

  ------------------------------------------------------------------------- Function: H5Fflush_async

  **Результат:** Success:    Non-negative
  Failure:    Negative

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Fflush_async(app_file := input_app_file; app_func := input_app_func; app_line := input_app_line; object_id := input_object_id; scope := input_scope; es_id := input_es_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5F.c:971](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5F.c#L971) · [H5Fpublic.h:598](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L598)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_095c461150917489).

- [`document\hdf5\H5Fformat_convert`](../../docs/core_catalog/bindings/document.lm2#L36707)

  Internal API routines

  **Результат:** Success:    Non-negative
  Failure:    Negative
  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Fformat_convert(fid := input_fid)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5F.c:2435](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5F.c#L2435) · [H5Fpublic.h:1875](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L1875)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_f21d069568a1b6fd).

- [`document\hdf5\H5Fget_access_plist`](../../docs/core_catalog/bindings/document.lm2#L36719)

  ------------------------------------------------------------------------- Function: H5Fget_access_plist

  **Результат:** Success:    Object ID for a copy of the file access
  property list.

  Failure:    H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Fget_access_plist(file_id := input_file_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5F.c:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5F.c#L133) · [H5Fpublic.h:726](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L726)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_54b1e1963ed19e3d).

- [`document\hdf5\H5Fget_create_plist`](../../docs/core_catalog/bindings/document.lm2#L36727)

  ------------------------------------------------------------------------- Function: H5Fget_create_plist

  **Результат:** Success:    Object ID for a copy of the file creation
  property list.

  Failure:    H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Fget_create_plist(file_id := input_file_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5F.c:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5F.c#L91) · [H5Fpublic.h:706](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L706)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_c4ac45640f56b4e6).

- [`document\hdf5\H5Fget_dset_no_attrs_hint`](../../docs/core_catalog/bindings/document.lm2#L46490)

  H5Fget_dset_no_attrs_hint() retrieves the no dataset attributes hint setting for the file specified by the file identifier \p file_id. This setting is used to inform the library to create minimized dataset object headers when `true.`

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Fget_dset_no_attrs_hint(file_id := input_file_id; minimize := input_minimize)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Fpublic.h:1728](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L1728) · [H5Fpublic.h:1750](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L1750)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_96dfa0f0d2d037a9).

- [`document\hdf5\H5Fget_eoa`](../../docs/core_catalog/bindings/document.lm2#L46711)

  H5Fget_eoa() retrieves the file's EOA and returns it in the parameter eoa.

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Fget_eoa(file_id := input_file_id; eoa := input_eoa)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Fpublic.h:999](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L999) · [H5Fpublic.h:1015](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L1015)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_a1ebf2a970d08f18).

- [`document\hdf5\H5Fget_file_image`](../../docs/core_catalog/bindings/document.lm2#L45524)

  H5Fget_file_image() retrieves a copy of the image of an existing, open file. This routine can be used with files opened using the SEC2 (or POSIX), STDIO, and Core (or Memory) virtual file drivers (VFDs).

  **Результат:** ssize_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Fget_file_image(file_id := input_file_id; buf_ptr := input_buf_ptr; buf_len := input_buf_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Fpublic.h:1035](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L1035) · [H5Fpublic.h:1084](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L1084)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_eb92882fddcbd555).

- [`document\hdf5\H5Fget_fileno`](../../docs/core_catalog/bindings/document.lm2#L45223)

  H5Fget_fileno() retrieves a file number for a file specified by the file identifier `file_id` and the pointer `fnumber` to the file number.

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Fget_fileno(file_id := input_file_id; fileno := input_fileno)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Fpublic.h:771](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L771) · [H5Fpublic.h:795](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L795)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_7b5991f02a95d264).

- [`document\hdf5\H5Fget_filesize`](../../docs/core_catalog/bindings/document.lm2#L46825)

  H5Fget_filesize() returns the size of the HDF5 file specified by file_id.

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Fget_filesize(file_id := input_file_id; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Fpublic.h:977](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L977) · [H5Fpublic.h:998](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L998)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_a1c158e948175af0).

- [`document\hdf5\H5Fget_free_sections`](../../docs/core_catalog/bindings/document.lm2#L38978)

  H5Fget_free_sections() retrieves free-space section information for the free-space manager with type that is associated with file file_id. If type is #H5FD_MEM_DEFAULT, this routine retrieves free-space section information for all the free-space managers in the file.

  **Результат:** Returns the number of free-space sections for the specified
  free-space manager in the file; otherwise returns a negative value.

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Fget_free_sections(file_id := input_file_id; type := input_type; nsects := input_nsects; sect_info := input_sect_info)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Fpublic.h:1416](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L1416) · [H5Fpublic.h:1463](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L1463)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_6d0414ea3de0a5f3).

- [`document\hdf5\H5Fget_freespace`](../../docs/core_catalog/bindings/document.lm2#L36813)

  ------------------------------------------------------------------------- Function: H5Fget_freespace

  **Результат:** Success:    Amount of free space for type
  Failure:    -1
  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Fget_freespace(file_id := input_file_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5F.c:1607](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5F.c#L1607) · [H5Fpublic.h:953](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L953)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_a7c1eedb96395364).

- [`document\hdf5\H5Fget_info1`](../../docs/core_catalog/bindings/document.lm2#L46123)

  H5Fget_info1() returns global information for the file associated with the object identifier `obj_id` in the H5F_info1_t `struct` named `file_info.`

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Fget_info1(obj_id := input_obj_id; file_info := input_file_info)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Fpublic.h:1926](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L1926) · [H5Fpublic.h:1967](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L1967)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_978780a7ee6f913d).

- [`document\hdf5\H5Fget_info2`](../../docs/core_catalog/bindings/document.lm2#L46138)

  H5Fget_info2() returns global information for the file associated with the object identifier `obj_id` in the H5F_info2_t `struct` named `file_info.`

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Fget_info2(obj_id := input_obj_id; file_info := input_file_info)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Fpublic.h:1253](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L1253) · [H5Fpublic.h:1297](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L1297)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_f31808ec218a2b06).

- [`document\hdf5\H5Fget_intent`](../../docs/core_catalog/bindings/document.lm2#L47807)

  Given the identifier of an open file, `file_id`, H5Fget_intent() retrieves the intended access mode" flag passed with H5Fopen() when the file was opened.

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Fget_intent(file_id := input_file_id; intent := input_intent)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Fpublic.h:744](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L744) · [H5Fpublic.h:770](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L770)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_293099838c7f0f79).

- [`document\hdf5\H5Fget_mdc_config`](../../docs/core_catalog/bindings/document.lm2#L45558)

  H5AC-cache-config-t "here". H5Fget_mdc_config() loads the current metadata cache configuration into the instance of H5AC_cache_config_t pointed to by the `config_ptr` parameter.\n The fields of the H5AC_cache_config_t structure are shown below: H5ACpublic.h H5AC_cache_config_t_snip \click4more

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Fget_mdc_config(file_id := input_file_id; config_ptr := input_config_ptr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Fpublic.h:1085](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L1085) · [H5Fpublic.h:1110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L1110)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_5b17ea7bb213051c).

- [`document\hdf5\H5Fget_mdc_hit_rate`](../../docs/core_catalog/bindings/document.lm2#L47300)

  hit_rate_ptr is undefined if the API call fails H5Fget_mdc_hit_rate() queries the metadata cache of the target file to obtain its hit rate {(cache hits / (cache hits + cache misses))} since the last time hit rate statistics were reset. If the cache has not been accessed since the last time the hit rate stats were reset, the hit rate is defined to be 0.0.

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Fget_mdc_hit_rate(file_id := input_file_id; hit_rate_ptr := input_hit_rate_ptr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Fpublic.h:1132](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L1132) · [H5Fpublic.h:1157](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L1157)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_0732832a0de3447a).

- [`document\hdf5\H5Fget_mdc_image_info`](../../docs/core_catalog/bindings/document.lm2#L46727)

  H5Fget_mdc_image_info() returns information about a cache image if it exists.

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Fget_mdc_image_info(file_id := input_file_id; image_addr := input_image_addr; image_size := input_image_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Fpublic.h:1697](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L1697) · [H5Fpublic.h:1727](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L1727)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_a83e1f550ec89891).

- [`document\hdf5\H5Fget_mdc_logging_status`](../../docs/core_catalog/bindings/document.lm2#L46658)

  The metadata cache is a central part of the HDF5 library through which all \Emph{file metadata} reads and writes take place. File metadata is normally invisible to the user and is used by the library for purposes such as locating and indexing data. File metadata should not be confused with user metadata, which consists of attributes created by users and attached to HDF5 objects such as datasets via H5A API calls.

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Fget_mdc_logging_status(file_id := input_file_id; is_enabled := input_is_enabled; is_currently_logging := input_is_currently_logging)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Fpublic.h:1609](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L1609) · [H5Fpublic.h:1651](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L1651)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_21a02e824fb35fe2).

- [`document\hdf5\H5Fget_mdc_size`](../../docs/core_catalog/bindings/document.lm2#L47714)

  H5Fget_mdc_size() queries the metadata cache of the target file for the desired size information, and returns this information in the locations indicated by the pointer parameters. If any pointer parameter is NULL, the associated data is not returned.

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Fget_mdc_size(file_id := input_file_id; max_size_ptr := input_max_size_ptr; min_clean_size_ptr := input_min_clean_size_ptr; cur_size_ptr := input_cur_size_ptr; cur_num_entries_ptr := input_cur_num_entries_ptr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Fpublic.h:1158](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L1158) · [H5Fpublic.h:1190](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L1190)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_b5561c4998af8dfa).

- [`document\hdf5\H5Fget_metadata_read_retry_info`](../../docs/core_catalog/bindings/document.lm2#L46171)

  \Bold{Failure Modes:} When the input identifier is not a file identifier. When the pointer to the output structure is NULL. When the memory allocation for `retries` failed.

  **Результат:** \herr_t\n

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Fget_metadata_read_retry_info(file_id := input_file_id; info := input_info)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Fpublic.h:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L1298) · [H5Fpublic.h:1382](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L1382)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_82c3c8e2c791a08d).

- [`document\hdf5\H5Fget_mpi_atomicity`](../../docs/core_catalog/bindings/document.lm2#L46474)

  1 -- MPI file access is set to atomic mode. 0 -- MPI file access is set to nonatomic mode. H5Fget_mpi_atomicity() retrieves the current consistency semantics mode for data access for the file `file_id.`

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Fget_mpi_atomicity(file_id := input_file_id; flag := input_flag)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Fpublic.h:1849](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L1849) · [H5Fpublic.h:1871](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L1871)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_d73e42eaccf71cb5).

- [`document\hdf5\H5Fget_name`](../../docs/core_catalog/bindings/document.lm2#L47251)

  H5Fget_name() retrieves the name of the file to which the object \p obj_id belongs. The object can be a file, group, dataset, attribute, or named datatype.

  **Результат:** Returns the length of the file name if successful; otherwise returns
  a negative value.

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Fget_name(obj_id := input_obj_id; name := input_name; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Fpublic.h:1222](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L1222) · [H5Fpublic.h:1252](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L1252)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_4ef7a37741466731).

- [`document\hdf5\H5Fget_obj_count`](../../docs/core_catalog/bindings/document.lm2#L48726)

  Given the identifier of an open file, file_id, and the desired object types, types, H5Fget_obj_count() returns the number of open object identifiers for the file.

  **Результат:** Returns the number of open objects if successful; otherwise returns
  a negative value.

  Success:    The number of opened object IDs

  Failure:    -1

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Fget_obj_count(file_id := input_file_id; types := input_types)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5F.c:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5F.c#L203) · [H5Fpublic.h:796](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L796)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_548dcee9e495addc).

- [`document\hdf5\H5Fget_obj_ids`](../../docs/core_catalog/bindings/document.lm2#L49234)

  ------------------------------------------------------------------------- obj_id_list Given the file identifier `file_id` and the type of objects to be identified, types, H5Fget_obj_ids() returns the list of identifiers for all open HDF5 objects fitting the specified criteria.

  **Результат:** Returns number of objects placed into `obj_id_list` if successful;
  otherwise returns a negative value.

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Fget_obj_ids(file_id := input_file_id; types := input_types; max_objs := input_max_objs; obj_id_list := input_obj_id_list)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Fpublic.h:834](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L834) · [H5Fpublic.h:872](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L872)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_7be5834c5b4abfc2).

- [`document\hdf5\H5Fget_page_buffering_stats`](../../docs/core_catalog/bindings/document.lm2#L45194)

  H5Fget_page_buffering_stats() retrieves page buffering statistics such as the number of metadata and raw data accesses (`accesses`), hits (`hits`), misses (`misses`), evictions (`evictions`), and accesses that bypass the page buffer (`bypasses`).

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Fget_page_buffering_stats(file_id := input_file_id; accesses := input_accesses; hits := input_hits; misses := input_misses; evictions := input_evictions; bypasses := input_bypasses)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Fpublic.h:1668](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L1668) · [H5Fpublic.h:1695](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L1695)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_24277aa8f56d16e5).

- [`document\hdf5\H5Fget_vfd_handle`](../../docs/core_catalog/bindings/document.lm2#L40859)

  Given the file identifier `file_id` and the file access property list `fapl_id`, H5Fget_vfd_handle() returns a pointer to the file handle from the low-level file driver currently being used by the HDF5 library for file I/O.

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Fget_vfd_handle(file_id := input_file_id; fapl := input_fapl; file_handle := input_file_handle)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Fpublic.h:873](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L873) · [H5Fpublic.h:898](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L898)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_87c9fbbf74e7ac55).

- [`document\hdf5\H5Fincrement_filesize`](../../docs/core_catalog/bindings/document.lm2#L41055)

  H5Fincrement_filesize() sets the file's EOA to the maximum of (EOA, EOF) + `increment.` The EOA is the end-of-file address stored in the file's superblock while EOF is the file's actual end-of-file.

  **Результат:** \herr_t

  Success:    Non-negative
  Failure:    Negative
  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Fincrement_filesize(file_id := input_file_id; increment := input_increment)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5F.c:2636](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5F.c#L2636) · [H5Fpublic.h:1016](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L1016)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_0edb165397e99a80).

- [`document\hdf5\H5Fis_accessible`](../../docs/core_catalog/bindings/document.lm2#L49506)

  H5Fis_accessible() checks if the file specified by \p container_name can be opened with the file access property list fapl_id.

  **Результат:** \htri_t

  Success:    true/false
  Failure:    -1 (includes file does not exist)

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Fis_accessible(container_name := input_container_name; fapl_id := input_fapl_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5F.c:453](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5F.c#L453) · [H5Fpublic.h:266](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L266)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_3a7da4f202853f2c).

- [`document\hdf5\H5Fis_hdf5`](../../docs/core_catalog/bindings/document.lm2#L38116)

  H5Fis_hdf5() determines whether a file is in the HDF5 format.

  **Результат:** \htri_t

  true/false/FAIL

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Fis_hdf5(file_name := input_file_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Fdeprec.c:130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Fdeprec.c#L130) · [H5Fpublic.h:1983](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L1983)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_b98dd3332971455f).

- [`document\hdf5\H5Fmount`](../../docs/core_catalog/bindings/document.lm2#L44060)

  H5Fmount() mounts the file specified by `child` onto the object specified by `loc` and `name` using the mount properties `plist` If the object specified by `loc` is a dataset, named datatype or attribute, then the file will be mounted at the location where the attribute, dataset, or named datatype is attached.

  **Результат:** \herr_t

  SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Fmount(loc_id := input_loc_id; name := input_name; child := input_child; plist := input_plist)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5F.c:1172](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5F.c#L1172) · [H5Fpublic.h:899](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L899)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_ef3ff4d8979966b3).

- [`document\hdf5\H5Fopen`](../../docs/core_catalog/bindings/document.lm2#L51330)

  {it is neither tested nor supported} for use in applications. \fapl_id H5Fopen() is the primary function for accessing existing HDF5 files. This function opens the named file in the specified access mode and with the specified access property list.

  **Результат:** \hid_t{file}

  Success:    A file ID

  Failure:    H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Fopen(filename := input_filename; flags := input_flags; fapl_id := input_fapl_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5F.c:792](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5F.c#L792) · [H5Fpublic.h:396](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L396)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_8e666fdf2acb650f).

- [`document\hdf5\H5Fopen_async`](../../docs/core_catalog/bindings/document.lm2#L50096)

  ------------------------------------------------------------------------- Function: H5Fopen_async

  **Результат:** Success:    A file ID
  Failure:    H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Fopen_async(app_file := input_app_file; app_func := input_app_func; app_line := input_app_line; filename := input_filename; flags := input_flags; access_plist := input_access_plist; es_id := input_es_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5F.c:835](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5F.c#L835) · [H5Fpublic.h:507](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L507)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_c2aab4eb3725b1b4).

- [`document\hdf5\H5Freopen`](../../docs/core_catalog/bindings/document.lm2#L36737)

  H5Freopen() returns a new file identifier for an already-open HDF5 file, as specified by `file_id.` Both identifiers share caches and other information. The only difference between the identifiers is that the new identifier is not mounted anywhere and no files are mounted on it.

  **Результат:** \hid_t{file}

  Success:    New file ID

  Failure:    H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Freopen(file_id := input_file_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5F.c:1424](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5F.c#L1424) · [H5Fpublic.h:512](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L512)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_e8707c2b8d3af2ce).

- [`document\hdf5\H5Freopen_async`](../../docs/core_catalog/bindings/document.lm2#L51010)

  ------------------------------------------------------------------------- Function: H5Freopen_async

  **Результат:** Success:    A file ID
  Failure:    H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Freopen_async(app_file := input_app_file; app_func := input_app_func; app_line := input_app_line; file_id := input_file_id; es_id := input_es_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5F.c:1464](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5F.c#L1464) · [H5Fpublic.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L549)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_23c8460eff981adf).

- [`document\hdf5\H5Freset_mdc_hit_rate_stats`](../../docs/core_catalog/bindings/document.lm2#L36766)

  H5Freset_mdc_hit_rate_stats() resets the hit rate statistics counters in the metadata cache associated with the specified file.

  **Результат:** Success:    Non-negative
  Failure:    Negative
  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Freset_mdc_hit_rate_stats(file_id := input_file_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5F.c:1930](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5F.c#L1930) · [H5Fpublic.h:1192](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L1192)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_32ea39a0d9208496).

- [`document\hdf5\H5Freset_page_buffering_stats`](../../docs/core_catalog/bindings/document.lm2#L36775)

  ------------------------------------------------------------------------- Function: H5Freset_page_buffering_stats

  **Результат:** Success:    Non-negative
  Failure:    Negative
  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Freset_page_buffering_stats(file_id := input_file_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5F.c:2475](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5F.c#L2475) · [H5Fpublic.h:1652](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L1652)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_9041e9f960c041f7).

- [`document\hdf5\H5Fset_dset_no_attrs_hint`](../../docs/core_catalog/bindings/document.lm2#L40046)

  H5Fset_dset_no_attrs_hint() sets the no dataset attributes hint setting for the file specified by the file identifier `file_id.` If the boolean flag `minimize` is set to `true`, then the library will create minimized dataset object headers in the file. {All} files that refer to the same file-on-disk will be affected by the most recent setting, regardless of the file identifier/handle (e.g., as returned by H5Fopen()). By setting the minimize flag to `true`, the library expects that no attributes will be added to the dataset - attributes can be added, but they are appended with a continuation message, which can reduce performance.

  **Результат:** \herr_t

  Success:    Non-negative
  Failure:    Negative
  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Fset_dset_no_attrs_hint(file_id := input_file_id; minimize := input_minimize)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5F.c:2711](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5F.c#L2711) · [H5Fpublic.h:1751](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L1751)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_cda2da06944673d4).

- [`document\hdf5\H5Fset_latest_format`](../../docs/core_catalog/bindings/document.lm2#L40028)

  ------------------------------------------------------------------------- Function: H5Fset_latest_format

  **Результат:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Fset_latest_format(file_id := input_file_id; latest_format := input_latest_format)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Fdeprec.c:173](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Fdeprec.c#L173) · [H5Fpublic.h:1968](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L1968)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_1783cf5d672cd339).

- [`document\hdf5\H5Fset_libver_bounds`](../../docs/core_catalog/bindings/document.lm2#L38938)

  H5Fset_libver_bounds() enables the switch of version bounds setting for an open file associated with `file_id.`

  **Результат:** \herr_t

  Success:    Non-negative
  Failure:    Negative
  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Fset_libver_bounds(file_id := input_file_id; low := input_low; high := input_high)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5F.c:2391](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5F.c#L2391) · [H5Fpublic.h:1488](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L1488)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_656ec2b81e9be546).

- [`document\hdf5\H5Fset_mdc_config`](../../docs/core_catalog/bindings/document.lm2#L41341)

  H5AC-cache-config-t "here". H5Fset_mdc_config() attempts to configure the file's metadata cache according configuration supplied in `config_ptr.` H5ACpublic.h H5AC_cache_config_t_snip \click4more

  **Результат:** \herr_t

  Success:    Non-negative
  Failure:    Negative
  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Fset_mdc_config(file_id := input_file_id; config_ptr := input_config_ptr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5F.c:1802](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5F.c#L1802) · [H5Fpublic.h:1111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L1111)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_a41738113054e937).

- [`document\hdf5\H5Fset_mpi_atomicity`](../../docs/core_catalog/bindings/document.lm2#L40014)

  `1` -- Sets MPI file access to atomic mode. `0` -- Sets MPI file access to nonatomic mode. Motivation H5Fset_mpi_atomicity() is applicable only in parallel environments using MPI I/O. The function is one of the tools used to ensure sequential consistency. This means that a set of operations will behave as though they were performed in a serial order consistent with the program order.

  **Результат:** \herr_t

  Success:    Non-negative
  Failure:    Negative

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Fset_mpi_atomicity(file_id := input_file_id; flag := input_flag)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Fmpi.c:239](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Fmpi.c#L239) · [H5Fpublic.h:1784](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L1784)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_6dcfc9f4334ee38d).

- [`document\hdf5\H5Fstart_mdc_logging`](../../docs/core_catalog/bindings/document.lm2#L36783)

  ------------------------------------------------------------------------- Function: H5Fstart_mdc_logging

  **Результат:** Success:    Non-negative
  Failure:    Negative
  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Fstart_mdc_logging(file_id := input_file_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5F.c:2281](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5F.c#L2281) · [H5Fpublic.h:1514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L1514)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_4391d80aec1cb003).

- [`document\hdf5\H5Fstart_swmr_write`](../../docs/core_catalog/bindings/document.lm2#L36793)

  Check that the file is opened with write access (#H5F_ACC_RDWR). Check that the file is opened with the latest library format to ensure data structures with check-summed metadata are used. Check that the file is not already marked in SWMR writing mode. Enable reading retries for check-summed metadata to remedy possible checksum failures from reading inconsistent metadata on a system that is not atomic. Turn off usage of the library's accumulator to avoid possible ordering problem on a system that is not atomic. Perform a flush of the file's data buffers and metadata to set a consistent state for starting SWMR write operations.

  **Результат:** Success:    Non-negative
  Failure:    Negative
  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Fstart_swmr_write(file_id := input_file_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5F.c:2218](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5F.c#L2218) · [H5Fpublic.h:1383](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L1383)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_3c70323210d5de4d).

- [`document\hdf5\H5Fstop_mdc_logging`](../../docs/core_catalog/bindings/document.lm2#L36801)

  ------------------------------------------------------------------------- Function: H5Fstop_mdc_logging

  **Результат:** Success:    Non-negative
  Failure:    Negative
  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Fstop_mdc_logging(file_id := input_file_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5F.c:2316](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5F.c#L2316) · [H5Fpublic.h:1564](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L1564)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_b8fb12453a6f20c7).

- [`document\hdf5\H5Funmount`](../../docs/core_catalog/bindings/document.lm2#L41638)

  Given a mount point, H5Funmount() dissociates the mount point's file from the file mounted there. This function does not close either file.

  **Результат:** \herr_t

  SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Funmount(loc_id := input_loc_id; name := input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5F.c:1284](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5F.c#L1284) · [H5Fpublic.h:929](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L929)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_ac96a1295b377f36).

- [`document\hdf5\H5free_memory`](../../docs/core_catalog/bindings/document.lm2#L53589)

  H5free_memory() frees the memory that has been allocated by the caller with H5allocate_memory() or by the HDF5 library on behalf of the caller.

  **Результат:** \herr_t

  SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5free_memory(mem := input_mem)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5.c:1220](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5.c#L1220) · [H5public.h:802](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5public.h#L802)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_056ad555201a3663).

### Файловые драйверы

| Аргументы | Назначение и использование |
| --- | --- |
| `file_id` | Идентификатор открытого объекта HDF5. Loc_id задаёт объект, относительно которого разрешается имя; остальные идентификаторы выбирают файл, dataset, атрибут или группу напрямую. |
| `name`, `filename` | Имя объекта/атрибута или путь; src/dst и old/new различают исходное и новое имя. Имя задаётся относительно соответствующего loc_id. |
| `dxpl_id`, `fapl_id` | Property lists для создания, доступа и передачи данных. Передают список класса, который указан данным аргументом: например fapl — доступ к файлу, dxpl — передача dataset. |
| `file`, `bufs`, `count`, `offsets`, `element_sizes`, `size`, `addr`, `buf` | Объект файлового драйвера и диапазоны физического I/O. Vector-варианты получают параллельные массивы адресов, размеров и буферов с общим count. |

- [`document\hdf5\H5FDalloc`](../../docs/core_catalog/bindings/document.lm2#L52857)

  ------------------------------------------------------------------------- Function: H5FDalloc

  **Результат:** Success:    The format address of the new file memory.

  Failure:    The undefined address HADDR_UNDEF

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5FDalloc(file := input_file; type := input_type; dxpl_id := input_dxpl_id; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5FD.c:1240](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FD.c#L1240) · [H5FDdevelop.h:378](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDdevelop.h#L378)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_8d72f55d46fa088f).

- [`document\hdf5\H5FDclose`](../../docs/core_catalog/bindings/document.lm2#L53630)

  ------------------------------------------------------------------------- Function: H5FDclose

  **Результат:** Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5FDclose(file := input_file)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5FD.c:1009](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FD.c#L1009) · [H5FDdevelop.h:375](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDdevelop.h#L375)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_89439e4e14e4e91a).

- [`document\hdf5\H5FDcmp`](../../docs/core_catalog/bindings/document.lm2#L38027)

  ------------------------------------------------------------------------- Function: H5FDcmp

  **Результат:** Success:    A value like strcmp()

  Failure:    Must never fail. If both file handles are
  invalid then they compare equal. If one file
  handle is invalid then it compares less than
  the other.  If both files belong to the same
  driver and the driver doesn't provide a
  comparison callback then the file pointers
  themselves are compared.

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5FDcmp(f1 := input_f1; f2 := input_f2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5FD.c:1086](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FD.c#L1086) · [H5FDdevelop.h:376](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDdevelop.h#L376)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_73579fbfae4b5cb4).

- [`document\hdf5\H5FDctl`](../../docs/core_catalog/bindings/document.lm2#L53122)

  ------------------------------------------------------------------------- Function: H5FDctl

  **Результат:** Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5FDctl(file := input_file; op_code := input_op_code; flags := input_flags; input := input_input; output := input_output)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5FD.c:2703](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FD.c#L2703) · [H5FDdevelop.h:415](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDdevelop.h#L415)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_c4480abfd5fdf4fc).

- [`document\hdf5\H5FDdelete`](../../docs/core_catalog/bindings/document.lm2#L49534)

  ------------------------------------------------------------------------- Function: H5FDdelete

  **Результат:** Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5FDdelete(name := input_name; fapl_id := input_fapl_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5FD.c:3012](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FD.c#L3012) · [H5FDdevelop.h:414](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDdevelop.h#L414)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_236b9e2e48942316).

- [`document\hdf5\H5FDdriver_query`](../../docs/core_catalog/bindings/document.lm2#L45209)

  Queries a virtual file driver (VFD) for feature flags. Takes a VFD hid_t so it can be used before the file is opened. For example, this could be used to check if a VFD supports SWMR.

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5FDdriver_query(driver_id := input_driver_id; flags := input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5FDpublic.h:424](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDpublic.h#L424) · [H5FDpublic.h:444](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDpublic.h#L444)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_22058ec1ade45192).

- [`document\hdf5\H5FDflush`](../../docs/core_catalog/bindings/document.lm2#L53033)

  ------------------------------------------------------------------------- Function: H5FDflush

  **Результат:** Non-negative on success/Negative on failureL

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5FDflush(file := input_file; dxpl_id := input_dxpl_id; closing := input_closing)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5FD.c:2423](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FD.c#L2423) · [H5FDdevelop.h:410](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDdevelop.h#L410)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_048870132a5527bd).

- [`document\hdf5\H5FDfree`](../../docs/core_catalog/bindings/document.lm2#L52795)

  ------------------------------------------------------------------------- Function: H5FDfree

  **Результат:** Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5FDfree(file := input_file; type := input_type; dxpl_id := input_dxpl_id; addr := input_addr; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5FD.c:1311](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FD.c#L1311) · [H5FDdevelop.h:379](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDdevelop.h#L379)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_f85278d81a2f60b7).

- [`document\hdf5\H5FDget_eoa`](../../docs/core_catalog/bindings/document.lm2#L52748)

  ------------------------------------------------------------------------- Function: H5FDget_eoa

  **Результат:** Success:    First byte after allocated memory.
  Failure:    HADDR_UNDEF

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5FDget_eoa(file := input_file; type := input_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5FD.c:1356](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FD.c#L1356) · [H5FDdevelop.h:380](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDdevelop.h#L380)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_ced0e1a0ed05cfe4).

- [`document\hdf5\H5FDget_eof`](../../docs/core_catalog/bindings/document.lm2#L52757)

  ------------------------------------------------------------------------- Function: H5FDget_eof

  **Результат:** Success:    The EOF address.

  Failure:    HADDR_UNDEF

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5FDget_eof(file := input_file; type := input_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5FD.c:1440](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FD.c#L1440) · [H5FDdevelop.h:382](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDdevelop.h#L382)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_c6edc12effab3793).

- [`document\hdf5\H5FDget_vfd_handle`](../../docs/core_catalog/bindings/document.lm2#L53101)

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5FDget_vfd_handle(file := input_file; fapl := input_fapl; file_handle := input_file_handle)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5FDdevelop.h:383](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDdevelop.h#L383)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_d9ae5c7b7af512ca).

- [`document\hdf5\H5FDis_driver_registered_by_name`](../../docs/core_catalog/bindings/document.lm2#L38105)

  ------------------------------------------------------------------------- Function: H5FDis_driver_registered_by_name

  **Результат:** >0 if a VFD with that name has been registered
  0 if a VFD with that name has NOT been registered
  <0 on errors

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5FDis_driver_registered_by_name(driver_name := input_driver_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5FD.c:422](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FD.c#L422) · [H5FDdevelop.h:371](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDdevelop.h#L371)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_8855a0a3fa85d7c4).

- [`document\hdf5\H5FDis_driver_registered_by_value`](../../docs/core_catalog/bindings/document.lm2#L36151)

  ------------------------------------------------------------------------- Function: H5FDis_driver_registered_by_value

  **Результат:** >0 if a VFD with that value has been registered
  0 if a VFD with that value hasn't been registered
  <0 on errors

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5FDis_driver_registered_by_value(driver_value := input_driver_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5FD.c:449](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FD.c#L449) · [H5FDdevelop.h:372](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDdevelop.h#L372)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_43746ce6bc63729f).

- [`document\hdf5\H5FDlock`](../../docs/core_catalog/bindings/document.lm2#L53016)

  ------------------------------------------------------------------------- Function: H5FDlock

  **Результат:** Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5FDlock(file := input_file; rw := input_rw)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5FD.c:2571](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FD.c#L2571) · [H5FDdevelop.h:412](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDdevelop.h#L412)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_2bba198e8043c43f).

- [`document\hdf5\H5FDonion_get_revision_count`](../../docs/core_catalog/bindings/document.lm2#L49573)

  -------------------------------------------------------------------------- H5FDonion_get_revision_count() returns the number of revisions for an onion file. It takes the file name and file access property list that is set for the onion VFD driver.

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5FDonion_get_revision_count(filename := input_filename; fapl_id := input_fapl_id; revision_count := input_revision_count)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5FDonion.h:163](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDonion.h#L163) · [H5FDonion.h:182](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDonion.h#L182)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_9c739aa2e1a64c96).

- [`document\hdf5\H5FDopen`](../../docs/core_catalog/bindings/document.lm2#L51349)

  ------------------------------------------------------------------------- Function: H5FDopen

  **Результат:** Success:    Pointer to a new file driver struct.

  Failure:    NULL

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5FDopen(name := input_name; flags := input_flags; fapl_id := input_fapl_id; maxaddr := input_maxaddr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5FD.c:797](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FD.c#L797) · [H5FDdevelop.h:374](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDdevelop.h#L374)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_46ea8d48865d8beb).

- [`document\hdf5\H5FDquery`](../../docs/core_catalog/bindings/document.lm2#L49392)

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5FDquery(f := input_f; flags := input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5FDdevelop.h:377](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDdevelop.h#L377)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_883daabd2fdc78ad).

- [`document\hdf5\H5FDread`](../../docs/core_catalog/bindings/document.lm2#L52838)

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5FDread(file := input_file; type := input_type; dxpl_id := input_dxpl_id; addr := input_addr; size := input_size; buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5FDdevelop.h:384](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDdevelop.h#L384)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_e78ecf989b7b253a).

- [`document\hdf5\H5FDread_from_selection`](../../docs/core_catalog/bindings/document.lm2#L52963)

  ------------------------------------------------------------------------- Purpose: This is similar to H5FDread_selection() with the exception noted below.

  **Результат:** Success:    SUCCEED
  All reads have completed successfully, and
  the results have been written into the supplied
  buffers.

  Failure:    FAIL
  The contents of supplied buffers are undefined.

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5FDread_from_selection(file := input_file; type := input_type; dxpl_id := input_dxpl_id; count := input_count; mem_space_ids := input_mem_space_ids; file_space_ids := input_file_space_ids; offsets := input_offsets; element_sizes := input_element_sizes; bufs := input_bufs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5FD.c:2232](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FD.c#L2232) · [H5FDdevelop.h:404](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDdevelop.h#L404)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_592c8ef2157c1ea5).

- [`document\hdf5\H5FDread_selection`](../../docs/core_catalog/bindings/document.lm2#L52988)

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5FDread_selection(file := input_file; type := input_type; dxpl_id := input_dxpl_id; count := input_count; mem_spaces := input_mem_spaces; file_spaces := input_file_spaces; offsets := input_offsets; element_sizes := input_element_sizes; bufs := input_bufs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5FDdevelop.h:392](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDdevelop.h#L392)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_9acd78d64188d345).

- [`document\hdf5\H5FDread_vector`](../../docs/core_catalog/bindings/document.lm2#L53087)

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5FDread_vector(file := input_file; dxpl_id := input_dxpl_id; count := input_count; types := input_types; addrs := input_addrs; sizes := input_sizes; bufs := input_bufs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5FDdevelop.h:388](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDdevelop.h#L388)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_910504f3e5520467).

- [`document\hdf5\H5FDread_vector_from_selection`](../../docs/core_catalog/bindings/document.lm2#L53001)

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5FDread_vector_from_selection(file := input_file; type := input_type; dxpl_id := input_dxpl_id; count := input_count; mem_spaces := input_mem_spaces; file_spaces := input_file_spaces; offsets := input_offsets; element_sizes := input_element_sizes; bufs := input_bufs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5FDdevelop.h:398](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDdevelop.h#L398)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_6ab947ea5525b738).

- [`document\hdf5\H5FDregister`](../../docs/core_catalog/bindings/document.lm2#L38010)

  ------------------------------------------------------------------------- Function: H5FDregister

  **Результат:** Success:    A file driver ID which is good until the
  library is closed or the driver is
  unregistered.

  Failure:    H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5FDregister(cls := input_cls)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5FD.c:317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FD.c#L317) · [H5FDdevelop.h:370](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDdevelop.h#L370)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_db2f14d7e345ba5f).

- [`document\hdf5\H5FDset_eoa`](../../docs/core_catalog/bindings/document.lm2#L52774)

  ------------------------------------------------------------------------- Function: H5FDset_eoa

  **Результат:** Success:	Non-negative
  Failure:	Negative, no side effect

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5FDset_eoa(file := input_file; type := input_type; eoa := input_eoa)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5FD.c:1393](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FD.c#L1393) · [H5FDdevelop.h:381](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDdevelop.h#L381)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_b72f079d62fd78ef).

- [`document\hdf5\H5FDsubfiling_get_file_mapping`](../../docs/core_catalog/bindings/document.lm2#L47451)

  H5FDsubfiling_get_file_mapping() retrieves the names of all physical subfiles that collectively make up a logical HDF5 file using the subfiling Virtual File Driver (VFD). The subfiling VFD distributes file data across multiple subfiles to improve parallel I/O performance, particularly systems where metadata operations can become a bottleneck.

  **Результат:** \herr_t

  **Пример из документации:**

  ```c
  for (size_t i = 0; i < len; i++) {
      H5free_memory(filenames[i]);
  }
  H5free_memory(filenames);
  ```

  Example included in the pinned source documentation; not executed here.

  Источник: [H5FDsubfiling.h:420](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDsubfiling/H5FDsubfiling.h#L420) · [H5FDsubfiling.h:515](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDsubfiling/H5FDsubfiling.h#L515)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_326f1b882268d986).

- [`document\hdf5\H5FDtruncate`](../../docs/core_catalog/bindings/document.lm2#L53043)

  ------------------------------------------------------------------------- Function: H5FDtruncate

  **Результат:** Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5FDtruncate(file := input_file; dxpl_id := input_dxpl_id; closing := input_closing)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5FD.c:2498](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FD.c#L2498) · [H5FDdevelop.h:411](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDdevelop.h#L411)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_057798cd6caf3c27).

- [`document\hdf5\H5FDunlock`](../../docs/core_catalog/bindings/document.lm2#L53638)

  ------------------------------------------------------------------------- Function: H5FDunlock

  **Результат:** Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5FDunlock(file := input_file)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5FD.c:2637](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FD.c#L2637) · [H5FDdevelop.h:413](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDdevelop.h#L413)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_a21d64def91eb1fc).

- [`document\hdf5\H5FDunregister`](../../docs/core_catalog/bindings/document.lm2#L36479)

  ------------------------------------------------------------------------- Function: H5FDunregister

  **Результат:** SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5FDunregister(driver_id := input_driver_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5FD.c:476](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FD.c#L476) · [H5FDdevelop.h:373](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDdevelop.h#L373)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_e6173d185b0b6991).

- [`document\hdf5\H5FDwrite`](../../docs/core_catalog/bindings/document.lm2#L52818)

  ------------------------------------------------------------------------- Function: H5FDwrite

  **Результат:** Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5FDwrite(file := input_file; type := input_type; dxpl_id := input_dxpl_id; addr := input_addr; size := input_size; buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5FD.c:1650](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FD.c#L1650) · [H5FDdevelop.h:386](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDdevelop.h#L386)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_7f520bd8a62d2c30).

- [`document\hdf5\H5FDwrite_from_selection`](../../docs/core_catalog/bindings/document.lm2#L52887)

  ------------------------------------------------------------------------- Purpose: This is similar to H5FDwrite_selection() with the exception noted below.

  **Результат:** Success:    SUCCEED
  All writes have completed successfully

  Failure:    FAIL
  One or more of the writes failed.

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5FDwrite_from_selection(file := input_file; type := input_type; dxpl_id := input_dxpl_id; count := input_count; mem_space_ids := input_mem_space_ids; file_space_ids := input_file_space_ids; offsets := input_offsets; element_sizes := input_element_sizes; bufs := input_bufs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5FD.c:2328](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FD.c#L2328) · [H5FDdevelop.h:407](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDdevelop.h#L407)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_08ef8ad352e33f12).

- [`document\hdf5\H5FDwrite_selection`](../../docs/core_catalog/bindings/document.lm2#L52915)

  ------------------------------------------------------------------------- Function: H5FDwrite_selection

  **Результат:** Success:    SUCCEED
  All writes have completed successfully

  Failure:    FAIL
  One or more of the writes failed.

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5FDwrite_selection(file := input_file; type := input_type; dxpl_id := input_dxpl_id; count := input_count; mem_spaces := input_mem_spaces; file_spaces := input_file_spaces; offsets := input_offsets; element_sizes := input_element_sizes; bufs := input_bufs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5FD.c:1942](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FD.c#L1942) · [H5FDdevelop.h:395](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDdevelop.h#L395)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_a7cad08330af53f8).

- [`document\hdf5\H5FDwrite_vector`](../../docs/core_catalog/bindings/document.lm2#L53065)

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5FDwrite_vector(file := input_file; dxpl_id := input_dxpl_id; count := input_count; types := input_types; addrs := input_addrs; sizes := input_sizes; bufs := input_bufs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5FDdevelop.h:390](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDdevelop.h#L390)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_8e999d714d25a40b).

- [`document\hdf5\H5FDwrite_vector_from_selection`](../../docs/core_catalog/bindings/document.lm2#L52932)

  ------------------------------------------------------------------------- Purpose: This is similar to H5FDwrite_selection() with the exception noted below.

  **Результат:** Success:    SUCCEED
  All writes have completed successfully

  Failure:    FAIL
  One or more of the writes failed.

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5FDwrite_vector_from_selection(file := input_file; type := input_type; dxpl_id := input_dxpl_id; count := input_count; mem_spaces := input_mem_spaces; file_spaces := input_file_spaces; offsets := input_offsets; element_sizes := input_element_sizes; bufs := input_bufs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5FD.c:2136](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FD.c#L2136) · [H5FDdevelop.h:401](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDdevelop.h#L401)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_e78c44f68bfae609).

- [`document\hdf5\H5Fdelete`](../../docs/core_catalog/bindings/document.lm2#L49520)

  H5Fdelete() deletes an HDF5 file `filename` with a file access property list `fapl_id.` The `fapl_id` should be configured with the same VOL connector or VFD that was used to open the file.

  **Результат:** \herr_t

  SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Fdelete(filename := input_filename; fapl_id := input_fapl_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5F.c:1107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5F.c#L1107) · [H5Fpublic.h:663](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L663)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_d7164615be6ca19e).

### Передача операций с данными коннектору

| Аргументы | Назначение и использование |
| --- | --- |
| `dset_id`, `attr_id` | Идентификатор открытого объекта HDF5. Loc_id задаёт объект, относительно которого разрешается имя; остальные идентификаторы выбирают файл, dataset, атрибут или группу напрямую. |
| `name`, `attr_name` | Имя объекта/атрибута или путь; src/dst и old/new различают исходное и новое имя. Имя задаётся относительно соответствующего loc_id. |
| `type_id`, `dtype_id`, `mem_type_id` | Идентификатор типа значения. Mem_type_id описывает представление в памяти, отдельно от типа хранения dataset. |
| `space_id`, `mem_space_id`, `file_space_id` | Dataspace и выборка: rank/dims задают форму, start/stride/count/block — hyperslab. Mem_space_id и file_space_id сопоставляют выбранные элементы памяти и файла. |
| `dxpl_id`, `plist_id`, `dapl_id`, `lcpl_id`, `aapl_id`, `dcpl_id` | Property lists для создания, доступа и передачи данных. Передают список класса, который указан данным аргументом: например fapl — доступ к файлу, dxpl — передача dataset. |
| `ctx` | Callback обхода/преобразования и передаваемое ему пользовательское состояние. Callback получает сведения о текущем объекте по своему контракту. |
| `req`, `es_id` | Event set или запрос асинхронной операции; wait/cancel возвращают состояние и число ещё выполняемых/неотменённых операций. Timeout задаёт предел ожидания по API HDF5. |
| `connector_id`, `req`, `obj`, `args`, `loc_params`, `dset`, `attr`, `dt` | VOL-коннектор, его объект и параметры операции. Loc_params выбирает объект по принятому коннектором способу адресации; req получает асинхронный запрос там, где он создаётся. |

- [`document\hdf5\H5VLattr_close`](../../docs/core_catalog/bindings/document.lm2#L51762)

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5VLattr_close(attr := input_attr; connector_id := input_connector_id; dxpl_id := input_dxpl_id; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5VLconnector_passthru.h:167](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L167)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_16f2938b032b2e8c).

- [`document\hdf5\H5VLattr_create`](../../docs/core_catalog/bindings/document.lm2#L52652)

  Public wrappers for attribute callbacks

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5VLattr_create(obj := input_obj; loc_params := input_loc_params; connector_id := input_connector_id; attr_name := input_attr_name; type_id := input_type_id; space_id := input_space_id; acpl_id := input_acpl_id; aapl_id := input_aapl_id; dxpl_id := input_dxpl_id; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5VLconnector_passthru.h:151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L151) · [H5VLconnector_passthru.h:152](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L152)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_80a4f9ff660220dd).

- [`document\hdf5\H5VLattr_get`](../../docs/core_catalog/bindings/document.lm2#L51980)

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5VLattr_get(obj := input_obj; connector_id := input_connector_id; args := input_args; dxpl_id := input_dxpl_id; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5VLconnector_passthru.h:161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L161)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_2028bfb99efc3f68).

- [`document\hdf5\H5VLattr_open`](../../docs/core_catalog/bindings/document.lm2#L52480)

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5VLattr_open(obj := input_obj; loc_params := input_loc_params; connector_id := input_connector_id; name := input_name; aapl_id := input_aapl_id; dxpl_id := input_dxpl_id; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5VLconnector_passthru.h:155](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L155)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_4d26d1dac746dfac).

- [`document\hdf5\H5VLattr_optional`](../../docs/core_catalog/bindings/document.lm2#L52169)

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5VLattr_optional(obj := input_obj; connector_id := input_connector_id; args := input_args; dxpl_id := input_dxpl_id; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5VLconnector_passthru.h:165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L165)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_008c4943c8cc8156).

- [`document\hdf5\H5VLattr_optional_op`](../../docs/core_catalog/bindings/document.lm2#L50451)

  ------------------------------------------------------------------------- Function: H5VLattr_optional_op

  **Результат:** Success:    Non-negative
  Failure:    Negative

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5VLattr_optional_op(app_file := input_app_file; app_func := input_app_func; app_line := input_app_line; attr_id := input_attr_id; args := input_args; dxpl_id := input_dxpl_id; es_id := input_es_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5VLcallback.c:1768](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLcallback.c#L1768) · [H5VLconnector.h:1113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector.h#L1113)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_988e3a5f46a37257).

- [`document\hdf5\H5VLattr_read`](../../docs/core_catalog/bindings/document.lm2#L51746)

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5VLattr_read(attr := input_attr; connector_id := input_connector_id; dtype_id := input_dtype_id; buf := input_buf; dxpl_id := input_dxpl_id; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5VLconnector_passthru.h:157](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L157)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_8b5250a9003afb85).

- [`document\hdf5\H5VLattr_specific`](../../docs/core_catalog/bindings/document.lm2#L52348)

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5VLattr_specific(obj := input_obj; loc_params := input_loc_params; connector_id := input_connector_id; args := input_args; dxpl_id := input_dxpl_id; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5VLconnector_passthru.h:163](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L163)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_9c89752ae5eb321d).

- [`document\hdf5\H5VLattr_write`](../../docs/core_catalog/bindings/document.lm2#L51726)

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5VLattr_write(attr := input_attr; connector_id := input_connector_id; dtype_id := input_dtype_id; buf := input_buf; dxpl_id := input_dxpl_id; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5VLconnector_passthru.h:159](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L159)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_5151426a08b28962).

- [`document\hdf5\H5VLblob_get`](../../docs/core_catalog/bindings/document.lm2#L51887)

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5VLblob_get(obj := input_obj; connector_id := input_connector_id; blob_id := input_blob_id; buf := input_buf; size := input_size; ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5VLconnector_passthru.h:277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L277)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_a80559f02fda19df).

- [`document\hdf5\H5VLblob_optional`](../../docs/core_catalog/bindings/document.lm2#L51962)

  ------------------------------------------------------------------------- Function: H5VLblob_optional

  **Результат:** SUCCEED / FAIL

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5VLblob_optional(obj := input_obj; connector_id := input_connector_id; blob_id := input_blob_id; args := input_args)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5VLcallback.c:7758](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLcallback.c#L7758) · [H5VLconnector_passthru.h:281](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L281)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_dda2e41447b4a1c3).

- [`document\hdf5\H5VLblob_put`](../../docs/core_catalog/bindings/document.lm2#L51909)

  Public wrappers for blob callbacks

  **Результат:** SUCCEED / FAIL

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5VLblob_put(obj := input_obj; connector_id := input_connector_id; buf := input_buf; size := input_size; blob_id := input_blob_id; ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5VLcallback.c:7460](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLcallback.c#L7460) · [H5VLconnector_passthru.h:274](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L274)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_703478808f3ca8eb).

- [`document\hdf5\H5VLblob_specific`](../../docs/core_catalog/bindings/document.lm2#L51944)

  ------------------------------------------------------------------------- Function: H5VLblob_specific

  **Результат:** SUCCEED / FAIL

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5VLblob_specific(obj := input_obj; connector_id := input_connector_id; blob_id := input_blob_id; args := input_args)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5VLcallback.c:7659](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLcallback.c#L7659) · [H5VLconnector_passthru.h:279](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L279)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_6beabd0d4531427a).

- [`document\hdf5\H5VLdataset_close`](../../docs/core_catalog/bindings/document.lm2#L51777)

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5VLdataset_close(dset := input_dset; connector_id := input_connector_id; dxpl_id := input_dxpl_id; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5VLconnector_passthru.h:187](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L187)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_c11a254bdf6cddf9).

- [`document\hdf5\H5VLdataset_create`](../../docs/core_catalog/bindings/document.lm2#L52418)

  Public wrappers for dataset callbacks

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5VLdataset_create(obj := input_obj; loc_params := input_loc_params; connector_id := input_connector_id; name := input_name; lcpl_id := input_lcpl_id; type_id := input_type_id; space_id := input_space_id; dcpl_id := input_dcpl_id; dapl_id := input_dapl_id; dxpl_id := input_dxpl_id; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5VLconnector_passthru.h:169](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L169) · [H5VLconnector_passthru.h:170](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L170)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_d049685aa3d907a2).

- [`document\hdf5\H5VLdataset_get`](../../docs/core_catalog/bindings/document.lm2#L51998)

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5VLdataset_get(dset := input_dset; connector_id := input_connector_id; args := input_args; dxpl_id := input_dxpl_id; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5VLconnector_passthru.h:181](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L181)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_b312ac7a2a8152ff).

- [`document\hdf5\H5VLdataset_open`](../../docs/core_catalog/bindings/document.lm2#L52501)

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5VLdataset_open(obj := input_obj; loc_params := input_loc_params; connector_id := input_connector_id; name := input_name; dapl_id := input_dapl_id; dxpl_id := input_dxpl_id; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5VLconnector_passthru.h:173](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L173)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_f4aadce73a8a414b).

- [`document\hdf5\H5VLdataset_optional`](../../docs/core_catalog/bindings/document.lm2#L52178)

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5VLdataset_optional(obj := input_obj; connector_id := input_connector_id; args := input_args; dxpl_id := input_dxpl_id; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5VLconnector_passthru.h:185](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L185)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_6ac77dfd80656afa).

- [`document\hdf5\H5VLdataset_optional_op`](../../docs/core_catalog/bindings/document.lm2#L50475)

  ------------------------------------------------------------------------- Function: H5VLdataset_optional_op

  **Результат:** Success:    Non-negative
  Failure:    Negative

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5VLdataset_optional_op(app_file := input_app_file; app_func := input_app_func; app_line := input_app_line; dset_id := input_dset_id; args := input_args; dxpl_id := input_dxpl_id; es_id := input_es_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5VLcallback.c:2709](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLcallback.c#L2709) · [H5VLconnector.h:1115](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector.h#L1115)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_a6aa9e9744c9e12f).

- [`document\hdf5\H5VLdataset_read`](../../docs/core_catalog/bindings/document.lm2#L53409)

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5VLdataset_read(count := input_count; dset := input_dset; connector_id := input_connector_id; mem_type_id := input_mem_type_id; mem_space_id := input_mem_space_id; file_space_id := input_file_space_id; plist_id := input_plist_id; buf := input_buf; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5VLconnector_passthru.h:175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L175)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_20fc279d7082dd23).

- [`document\hdf5\H5VLdataset_specific`](../../docs/core_catalog/bindings/document.lm2#L52016)

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5VLdataset_specific(obj := input_obj; connector_id := input_connector_id; args := input_args; dxpl_id := input_dxpl_id; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5VLconnector_passthru.h:183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L183)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_8d1e72dc69b3c77e).

- [`document\hdf5\H5VLdataset_write`](../../docs/core_catalog/bindings/document.lm2#L53383)

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5VLdataset_write(count := input_count; dset := input_dset; connector_id := input_connector_id; mem_type_id := input_mem_type_id; mem_space_id := input_mem_space_id; file_space_id := input_file_space_id; plist_id := input_plist_id; buf := input_buf; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5VLconnector_passthru.h:178](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L178)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_d8871261f657a035).

- [`document\hdf5\H5VLdatatype_close`](../../docs/core_catalog/bindings/document.lm2#L51792)

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5VLdatatype_close(dt := input_dt; connector_id := input_connector_id; dxpl_id := input_dxpl_id; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5VLconnector_passthru.h:201](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L201)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_56a9532cd2c2d501).

- [`document\hdf5\H5VLdatatype_commit`](../../docs/core_catalog/bindings/document.lm2#L52680)

  Public wrappers for named datatype callbacks

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5VLdatatype_commit(obj := input_obj; loc_params := input_loc_params; connector_id := input_connector_id; name := input_name; type_id := input_type_id; lcpl_id := input_lcpl_id; tcpl_id := input_tcpl_id; tapl_id := input_tapl_id; dxpl_id := input_dxpl_id; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5VLconnector_passthru.h:189](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L189) · [H5VLconnector_passthru.h:190](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L190)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_e90b8f7f0868318a).

- [`document\hdf5\H5VLdatatype_get`](../../docs/core_catalog/bindings/document.lm2#L52034)

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5VLdatatype_get(dt := input_dt; connector_id := input_connector_id; args := input_args; dxpl_id := input_dxpl_id; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5VLconnector_passthru.h:195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_b7634c69313d77f5).

- [`document\hdf5\H5VLdatatype_open`](../../docs/core_catalog/bindings/document.lm2#L52543)

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5VLdatatype_open(obj := input_obj; loc_params := input_loc_params; connector_id := input_connector_id; name := input_name; tapl_id := input_tapl_id; dxpl_id := input_dxpl_id; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5VLconnector_passthru.h:193](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L193)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_45c8981a7d2d22b3).

- [`document\hdf5\H5VLdatatype_optional`](../../docs/core_catalog/bindings/document.lm2#L52187)

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5VLdatatype_optional(obj := input_obj; connector_id := input_connector_id; args := input_args; dxpl_id := input_dxpl_id; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5VLconnector_passthru.h:199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L199)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_9ad45cb88129047a).

- [`document\hdf5\H5VLdatatype_optional_op`](../../docs/core_catalog/bindings/document.lm2#L50547)

  ------------------------------------------------------------------------- Function: H5VLdatatype_optional_op

  **Результат:** Success:    Non-negative
  Failure:    Negative

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5VLdatatype_optional_op(app_file := input_app_file; app_func := input_app_func; app_line := input_app_line; type_id := input_type_id; args := input_args; dxpl_id := input_dxpl_id; es_id := input_es_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5VLcallback.c:3437](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLcallback.c#L3437) · [H5VLconnector.h:1117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector.h#L1117)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_8a225dce1d247a98).

- [`document\hdf5\H5VLdatatype_specific`](../../docs/core_catalog/bindings/document.lm2#L52052)

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5VLdatatype_specific(obj := input_obj; connector_id := input_connector_id; args := input_args; dxpl_id := input_dxpl_id; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5VLconnector_passthru.h:197](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L197)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_0ab1d67f260ea923).

### Передача операций с файлами и деревом

| Аргументы | Назначение и использование |
| --- | --- |
| `loc_id`, `obj_id`, `file_id`, `group_id` | Идентификатор открытого объекта HDF5. Loc_id задаёт объект, относительно которого разрешается имя; остальные идентификаторы выбирают файл, dataset, атрибут или группу напрямую. |
| `name`, `src_name`, `dst_name` | Имя объекта/атрибута или путь; src/dst и old/new различают исходное и новое имя. Имя задаётся относительно соответствующего loc_id. |
| `dxpl_id`, `lapl_id`, `lcpl_id`, `fapl_id`, `gapl_id`, `fcpl_id` | Property lists для создания, доступа и передачи данных. Передают список класса, который указан данным аргументом: например fapl — доступ к файлу, dxpl — передача dataset. |
| `req`, `es_id` | Event set или запрос асинхронной операции; wait/cancel возвращают состояние и число ещё выполняемых/неотменённых операций. Timeout задаёт предел ожидания по API HDF5. |
| `req`, `connector_id`, `args`, `obj`, `loc_params`, `file`, `grp` | VOL-коннектор, его объект и параметры операции. Loc_params выбирает объект по принятому коннектором способу адресации; req получает асинхронный запрос там, где он создаётся. |

- [`document\hdf5\H5VLfile_close`](../../docs/core_catalog/bindings/document.lm2#L51807)

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5VLfile_close(file := input_file; connector_id := input_connector_id; dxpl_id := input_dxpl_id; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5VLconnector_passthru.h:213](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L213)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_c6b444feb6cd4609).

- [`document\hdf5\H5VLfile_create`](../../docs/core_catalog/bindings/document.lm2#L51281)

  Public wrappers for file callbacks

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5VLfile_create(name := input_name; flags := input_flags; fcpl_id := input_fcpl_id; fapl_id := input_fapl_id; dxpl_id := input_dxpl_id; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5VLconnector_passthru.h:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L203) · [H5VLconnector_passthru.h:204](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L204)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_bd0e7cc1d19e085e).

- [`document\hdf5\H5VLfile_get`](../../docs/core_catalog/bindings/document.lm2#L52070)

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5VLfile_get(file := input_file; connector_id := input_connector_id; args := input_args; dxpl_id := input_dxpl_id; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5VLconnector_passthru.h:207](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L207)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_6e30359949e3d5c0).

- [`document\hdf5\H5VLfile_open`](../../docs/core_catalog/bindings/document.lm2#L51260)

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5VLfile_open(name := input_name; flags := input_flags; fapl_id := input_fapl_id; dxpl_id := input_dxpl_id; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5VLconnector_passthru.h:206](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L206)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_a5c8f0516319148f).

- [`document\hdf5\H5VLfile_optional`](../../docs/core_catalog/bindings/document.lm2#L52196)

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5VLfile_optional(obj := input_obj; connector_id := input_connector_id; args := input_args; dxpl_id := input_dxpl_id; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5VLconnector_passthru.h:211](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L211)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_e5a8633e8522b655).

- [`document\hdf5\H5VLfile_optional_op`](../../docs/core_catalog/bindings/document.lm2#L50499)

  ------------------------------------------------------------------------- Function: H5VLfile_optional_op

  **Результат:** Success:    Non-negative
  Failure:    Negative

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5VLfile_optional_op(app_file := input_app_file; app_func := input_app_func; app_line := input_app_line; file_id := input_file_id; args := input_args; dxpl_id := input_dxpl_id; es_id := input_es_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5VLcallback.c:4255](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLcallback.c#L4255) · [H5VLconnector.h:1119](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector.h#L1119)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_c75d0431f650dcd6).

- [`document\hdf5\H5VLfile_specific`](../../docs/core_catalog/bindings/document.lm2#L52088)

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5VLfile_specific(obj := input_obj; connector_id := input_connector_id; args := input_args; dxpl_id := input_dxpl_id; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5VLconnector_passthru.h:209](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L209)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_f6106258e6a5d91c).

- [`document\hdf5\H5VLgroup_close`](../../docs/core_catalog/bindings/document.lm2#L51822)

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5VLgroup_close(grp := input_grp; connector_id := input_connector_id; dxpl_id := input_dxpl_id; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5VLconnector_passthru.h:227](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L227)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_d0d8a50fba89d752).

- [`document\hdf5\H5VLgroup_create`](../../docs/core_catalog/bindings/document.lm2#L52287)

  Public wrappers for group callbacks

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5VLgroup_create(obj := input_obj; loc_params := input_loc_params; connector_id := input_connector_id; name := input_name; lcpl_id := input_lcpl_id; gcpl_id := input_gcpl_id; gapl_id := input_gapl_id; dxpl_id := input_dxpl_id; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5VLconnector_passthru.h:215](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L215) · [H5VLconnector_passthru.h:216](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L216)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_00b8c9d9b071fa72).

- [`document\hdf5\H5VLgroup_get`](../../docs/core_catalog/bindings/document.lm2#L52106)

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5VLgroup_get(obj := input_obj; connector_id := input_connector_id; args := input_args; dxpl_id := input_dxpl_id; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5VLconnector_passthru.h:221](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L221)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_33d8c79328ad73b5).

- [`document\hdf5\H5VLgroup_open`](../../docs/core_catalog/bindings/document.lm2#L52522)

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5VLgroup_open(obj := input_obj; loc_params := input_loc_params; connector_id := input_connector_id; name := input_name; gapl_id := input_gapl_id; dxpl_id := input_dxpl_id; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5VLconnector_passthru.h:219](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L219)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_04acf8f6a76e2a3b).

- [`document\hdf5\H5VLgroup_optional`](../../docs/core_catalog/bindings/document.lm2#L52205)

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5VLgroup_optional(obj := input_obj; connector_id := input_connector_id; args := input_args; dxpl_id := input_dxpl_id; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5VLconnector_passthru.h:225](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L225)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_55bd20f41a78305f).

- [`document\hdf5\H5VLgroup_optional_op`](../../docs/core_catalog/bindings/document.lm2#L50523)

  ------------------------------------------------------------------------- Function: H5VLgroup_optional_op

  **Результат:** Success:    Non-negative
  Failure:    Negative

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5VLgroup_optional_op(app_file := input_app_file; app_func := input_app_func; app_line := input_app_line; group_id := input_group_id; args := input_args; dxpl_id := input_dxpl_id; es_id := input_es_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5VLcallback.c:4930](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLcallback.c#L4930) · [H5VLconnector.h:1121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector.h#L1121)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_321107113d5f9211).

- [`document\hdf5\H5VLgroup_specific`](../../docs/core_catalog/bindings/document.lm2#L52124)

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5VLgroup_specific(obj := input_obj; connector_id := input_connector_id; args := input_args; dxpl_id := input_dxpl_id; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5VLconnector_passthru.h:223](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L223)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_da6239835f488c0e).

- [`document\hdf5\H5VLlink_copy`](../../docs/core_catalog/bindings/document.lm2#L52374)

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5VLlink_copy(src_obj := input_src_obj; loc_params1 := input_loc_params1; dst_obj := input_dst_obj; loc_params2 := input_loc_params2; connector_id := input_connector_id; lcpl_id := input_lcpl_id; lapl_id := input_lapl_id; dxpl_id := input_dxpl_id; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5VLconnector_passthru.h:232](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L232)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_d53a895324236cd5).

- [`document\hdf5\H5VLlink_create`](../../docs/core_catalog/bindings/document.lm2#L53234)

  Public wrappers for link callbacks

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5VLlink_create(args := input_args; obj := input_obj; loc_params := input_loc_params; connector_id := input_connector_id; lcpl_id := input_lcpl_id; lapl_id := input_lapl_id; dxpl_id := input_dxpl_id; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5VLconnector_passthru.h:229](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L229) · [H5VLconnector_passthru.h:230](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L230)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_d871fff29ab39b01).

- [`document\hdf5\H5VLlink_get`](../../docs/core_catalog/bindings/document.lm2#L52438)

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5VLlink_get(obj := input_obj; loc_params := input_loc_params; connector_id := input_connector_id; args := input_args; dxpl_id := input_dxpl_id; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5VLconnector_passthru.h:238](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L238)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_53f909a00e432d00).

- [`document\hdf5\H5VLlink_move`](../../docs/core_catalog/bindings/document.lm2#L52387)

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5VLlink_move(src_obj := input_src_obj; loc_params1 := input_loc_params1; dst_obj := input_dst_obj; loc_params2 := input_loc_params2; connector_id := input_connector_id; lcpl_id := input_lcpl_id; lapl_id := input_lapl_id; dxpl_id := input_dxpl_id; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5VLconnector_passthru.h:235](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L235)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_cf6529924ec851a8).

- [`document\hdf5\H5VLlink_optional`](../../docs/core_catalog/bindings/document.lm2#L52583)

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5VLlink_optional(obj := input_obj; loc_params := input_loc_params; connector_id := input_connector_id; args := input_args; dxpl_id := input_dxpl_id; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5VLconnector_passthru.h:242](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L242)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_380c397aaaf9f143).

- [`document\hdf5\H5VLlink_optional_op`](../../docs/core_catalog/bindings/document.lm2#L50812)

  ------------------------------------------------------------------------- Function: H5VLlink_optional_op

  **Результат:** Success:    Non-negative
  Failure:    Negative

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5VLlink_optional_op(app_file := input_app_file; app_func := input_app_func; app_line := input_app_line; loc_id := input_loc_id; name := input_name; lapl_id := input_lapl_id; args := input_args; dxpl_id := input_dxpl_id; es_id := input_es_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5VLcallback.c:5745](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLcallback.c#L5745) · [H5VLconnector.h:1123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector.h#L1123)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_e186570c77d33711).

- [`document\hdf5\H5VLlink_specific`](../../docs/core_catalog/bindings/document.lm2#L52458)

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5VLlink_specific(obj := input_obj; loc_params := input_loc_params; connector_id := input_connector_id; args := input_args; dxpl_id := input_dxpl_id; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5VLconnector_passthru.h:240](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L240)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_950952943543010c).

- [`document\hdf5\H5VLobject`](../../docs/core_catalog/bindings/document.lm2#L37139)

  --------------------------------------------------------------------------- Function: H5VLobject

  **Результат:** Success:    Object pointer
  Failure:    NULL

  ---------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5VLobject(obj_id := input_obj_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5VL.c:604](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VL.c#L604) · [H5VLconnector.h:1100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector.h#L1100)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_d60bf58590b56047).

- [`document\hdf5\H5VLobject_copy`](../../docs/core_catalog/bindings/document.lm2#L52623)

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5VLobject_copy(src_obj := input_src_obj; loc_params1 := input_loc_params1; src_name := input_src_name; dst_obj := input_dst_obj; loc_params2 := input_loc_params2; dst_name := input_dst_name; connector_id := input_connector_id; ocpypl_id := input_ocpypl_id; lcpl_id := input_lcpl_id; dxpl_id := input_dxpl_id; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5VLconnector_passthru.h:248](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L248)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_3f4c1536116a69d4).

- [`document\hdf5\H5VLobject_get`](../../docs/core_catalog/bindings/document.lm2#L52307)

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5VLobject_get(obj := input_obj; loc_params := input_loc_params; connector_id := input_connector_id; args := input_args; dxpl_id := input_dxpl_id; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5VLconnector_passthru.h:251](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L251)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_d2189270d026e88d).

- [`document\hdf5\H5VLobject_is_native`](../../docs/core_catalog/bindings/document.lm2#L46504)

  --------------------------------------------------------------------------- Function: H5VLobject_is_native

  **Результат:** \herr_t

  Non-negative on success/Negative on failure

  ---------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5VLobject_is_native(obj_id := input_obj_id; is_native := input_is_native)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5VL.c:633](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VL.c#L633) · [H5VLpublic.h:437](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLpublic.h#L437)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_4463cb4502488f4c).

- [`document\hdf5\H5VLobject_open`](../../docs/core_catalog/bindings/document.lm2#L52328)

  Public wrappers for object callbacks

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5VLobject_open(obj := input_obj; loc_params := input_loc_params; connector_id := input_connector_id; opened_type := input_opened_type; dxpl_id := input_dxpl_id; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5VLconnector_passthru.h:245](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L245) · [H5VLconnector_passthru.h:246](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L246)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_3a433bfdf96f90b9).

- [`document\hdf5\H5VLobject_optional`](../../docs/core_catalog/bindings/document.lm2#L52593)

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5VLobject_optional(obj := input_obj; loc_params := input_loc_params; connector_id := input_connector_id; args := input_args; dxpl_id := input_dxpl_id; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5VLconnector_passthru.h:255](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L255)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_150506db8a612b6f).

- [`document\hdf5\H5VLobject_optional_op`](../../docs/core_catalog/bindings/document.lm2#L50828)

  ------------------------------------------------------------------------- Function: H5VLobject_optional_op

  **Результат:** Success:    Non-negative
  Failure:    Negative

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5VLobject_optional_op(app_file := input_app_file; app_func := input_app_func; app_line := input_app_line; loc_id := input_loc_id; name := input_name; lapl_id := input_lapl_id; args := input_args; dxpl_id := input_dxpl_id; es_id := input_es_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5VLcallback.c:6345](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLcallback.c#L6345) · [H5VLconnector.h:1126](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector.h#L1126)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_9e85cccf1939f8b0).

- [`document\hdf5\H5VLobject_specific`](../../docs/core_catalog/bindings/document.lm2#L52563)

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5VLobject_specific(obj := input_obj; loc_params := input_loc_params; connector_id := input_connector_id; args := input_args; dxpl_id := input_dxpl_id; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5VLconnector_passthru.h:253](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L253)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_e492225cb80248a0).

### Регистрация коннекторов, состояние и запросы

| Аргументы | Назначение и использование |
| --- | --- |
| `loc_id`, `obj_id` | Идентификатор открытого объекта HDF5. Loc_id задаёт объект, относительно которого разрешается имя; остальные идентификаторы выбирают файл, dataset, атрибут или группу напрямую. |
| `name` | Имя объекта/атрибута или путь; src/dst и old/new различают исходное и новое имя. Имя задаётся относительно соответствующего loc_id. |
| `dtype_id` | Идентификатор типа значения. Mem_type_id описывает представление в памяти, отдельно от типа хранения dataset. |
| `dxpl_id` | Property lists для создания, доступа и передачи данных. Передают список класса, который указан данным аргументом: например fapl — доступ к файлу, dxpl — передача dataset. |
| `ctx` | Callback обхода/преобразования и передаваемое ему пользовательское состояние. Callback получает сведения о текущем объекте по своему контракту. |
| `req`, `status`, `timeout` | Event set или запрос асинхронной операции; wait/cancel возвращают состояние и число ещё выполняемых/неотменённых операций. Timeout задаёт предел ожидания по API HDF5. |
| `connector_id`, `obj`, `req`, `args` | VOL-коннектор, его объект и параметры операции. Loc_params выбирает объект по принятому коннектором способу адресации; req получает асинхронный запрос там, где он создаётся. |
| `subcls`, `token`, `info`, `state`, `wrap_ctx`, `op_name`, `context`, `token_str` | Сведения/состояние коннектора, контекст обёртки и токен объекта. Cap_flags описывает возможности; op_name/op_val регистрируют или находят дополнительную операцию. |

- [`document\hdf5\H5VLclose`](../../docs/core_catalog/bindings/document.lm2#L36423)

  H5VLclose() closes a VOL connector identifier. This does not affect the file access property lists which have been defined to use this VOL connector or files which are already opened under this connector.

  **Результат:** \herr_t

  Success:    Non-negative
  Failure:    Negative

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5VLclose(connector_id := input_connector_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5VL.c:425](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VL.c#L425) · [H5VLpublic.h:390](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLpublic.h#L390)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_340b47b3322d3a91).

- [`document\hdf5\H5VLclose_lib_context`](../../docs/core_catalog/bindings/document.lm2#L53577)

  Closes the internal state of the HDF5 library, undoing the effects of H5VLopen_lib_context(). This function must be called as a \em pair with H5VLopen_lib_context(). It can be invoked before, after, or independently of H5VLfree_lib_state().

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5VLclose_lib_context(context := input_context)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5VLconnector_passthru.h:109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L109) · [H5VLconnector_passthru.h:128](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L128)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_170a8f1cca9eec08).

- [`document\hdf5\H5VLcmp_connector_cls`](../../docs/core_catalog/bindings/document.lm2#L53251)

  Helper routines for VOL connector authors

  **Результат:** Success:    Non-negative, *cmp set to a value like strcmp

  Failure:    Negative, *cmp unset

  ---------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5VLcmp_connector_cls(cmp := input_cmp; connector_id1 := input_connector_id1; connector_id2 := input_connector_id2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5VL.c:501](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VL.c#L501) · [H5VLconnector_passthru.h:57](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L57)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_a89a5e23fff8f692).

- [`document\hdf5\H5VLcmp_connector_info`](../../docs/core_catalog/bindings/document.lm2#L53271)

  --------------------------------------------------------------------------- Function: H5VLcmp_connector_info

  **Результат:** Success:    Non-negative, with *cmp set to positive if
  info1 is greater than info2, negative if info2
  is greater than info1 and zero if info1 and info2
  are equal.
  Failure:    Negative

  ---------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5VLcmp_connector_info(cmp := input_cmp; connector_id := input_connector_id; info1 := input_info1; info2 := input_info2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5VLcallback.c:535](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLcallback.c#L535) · [H5VLconnector_passthru.h:146](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L146)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_fc3c08e8e3b7af88).

- [`document\hdf5\H5VLconnector_info_to_str`](../../docs/core_catalog/bindings/document.lm2#L51424)

  --------------------------------------------------------------------------- Function: H5VLconnector_info_to_str

  **Результат:** Success:    Non-negative
  Failure:    Negative

  ---------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5VLconnector_info_to_str(info := input_info; connector_id := input_connector_id; str := input_str)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5VLcallback.c:642](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLcallback.c#L642) · [H5VLconnector_passthru.h:148](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L148)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_971a3283d2fb0df8).

- [`document\hdf5\H5VLconnector_str_to_info`](../../docs/core_catalog/bindings/document.lm2#L49587)

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5VLconnector_str_to_info(str := input_str; connector_id := input_connector_id; info := input_info)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5VLconnector_passthru.h:149](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L149)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_1b9094ce595d98a5).

- [`document\hdf5\H5VLcopy_connector_info`](../../docs/core_catalog/bindings/document.lm2#L47391)

  Public wrappers for info fields and callbacks

  **Результат:** Success:    Non-negative
  Failure:    Negative

  ---------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5VLcopy_connector_info(connector_id := input_connector_id; dst_vol_info := input_dst_vol_info; src_vol_info := input_src_vol_info)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5VLcallback.c:443](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLcallback.c#L443) · [H5VLconnector_passthru.h:144](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L144)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_dd7e744ab216a22a).

- [`document\hdf5\H5VLfind_opt_operation`](../../docs/core_catalog/bindings/document.lm2#L38547)

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5VLfind_opt_operation(subcls := input_subcls; op_name := input_op_name; op_val := input_op_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5VLconnector.h:1111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector.h#L1111)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_05458e8fe6b81755).

- [`document\hdf5\H5VLfree_connector_info`](../../docs/core_catalog/bindings/document.lm2#L45399)

  --------------------------------------------------------------------------- Function: H5VLfree_connector_info

  **Результат:** Success:    Non-negative
  Failure:    Negative

  ---------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5VLfree_connector_info(connector_id := input_connector_id; vol_info := input_vol_info)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5VLcallback.c:612](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLcallback.c#L612) · [H5VLconnector_passthru.h:147](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L147)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_7ffb249cc68fd3b3).

- [`document\hdf5\H5VLfree_lib_state`](../../docs/core_catalog/bindings/document.lm2#L53601)

  --------------------------------------------------------------------------- Function: H5VLfree_lib_state

  **Результат:** Success:    Non-negative
  Failure:    Negative

  ---------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5VLfree_lib_state(state := input_state)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5VL.c:844](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VL.c#L844) · [H5VLconnector_passthru.h:129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L129)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_6b19e082e7a2df48).

- [`document\hdf5\H5VLfree_wrap_ctx`](../../docs/core_catalog/bindings/document.lm2#L51610)

  --------------------------------------------------------------------------- Function: H5VLfree_wrap_ctx

  **Результат:** Success:    Non-negative
  Failure:    Negative

  ---------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5VLfree_wrap_ctx(wrap_ctx := input_wrap_ctx; connector_id := input_connector_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5VLcallback.c:989](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLcallback.c#L989) · [H5VLconnector_passthru.h:136](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L136)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_ee2331546198ffc7).

- [`document\hdf5\H5VLget_cap_flags`](../../docs/core_catalog/bindings/document.lm2#L47039)

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5VLget_cap_flags(connector_id := input_connector_id; cap_flags := input_cap_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5VLconnector_passthru.h:141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L141)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_c53b4b517fe62a1d).

- [`document\hdf5\H5VLget_connector_id`](../../docs/core_catalog/bindings/document.lm2#L37115)

  ------------------------------------------------------------------------- Function: H5VLget_connector_id

  **Результат:** A valid VOL connector ID. This ID will need to be closed
  using H5VLclose().

  H5I_INVALID_HID on error.

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5VLget_connector_id(obj_id := input_obj_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5VL.c:277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VL.c#L277) · [H5VLpublic.h:318](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLpublic.h#L318)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_b8519af9c2a2e174).

- [`document\hdf5\H5VLget_connector_id_by_name`](../../docs/core_catalog/bindings/document.lm2#L38130)

  H5VLget_connector_id_by_name() retrieves the identifier for a registered VOL connector with the name `name.` The identifier must be closed with H5VLclose() when no longer in use.

  **Результат:** \hid_t{VOL connector}

  A valid VOL connector ID if a connector by that name has
  been registered. This ID will need to be closed using
  H5VLclose().

  H5I_INVALID_HID on error or if a VOL connector of that
  name has not been registered.

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5VLget_connector_id_by_name(name := input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5VL.c:309](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VL.c#L309) · [H5VLpublic.h:333](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLpublic.h#L333)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_623068519831a2b7).

- [`document\hdf5\H5VLget_connector_id_by_value`](../../docs/core_catalog/bindings/document.lm2#L36262)

  H5VLget_connector_id_by_value() retrieves the identifier for a registered VOL connector with the value `connector_value.` The identifier will need to be closed by H5VLclose().

  **Результат:** \hid_t{VOL connector}

  A valid VOL connector ID if a connector with that value has
  been registered. This ID will need to be closed using
  H5VLclose().

  H5I_INVALID_HID on error or if a VOL connector with that
  value has not been registered.

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5VLget_connector_id_by_value(connector_value := input_connector_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5VL.c:349](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VL.c#L349) · [H5VLpublic.h:347](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLpublic.h#L347)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_904bcaf1d3e946f7).

- [`document\hdf5\H5VLget_connector_name`](../../docs/core_catalog/bindings/document.lm2#L47216)

  H5VLget_connector_name() retrieves up to `size` elements of the VOL name `name` associated with the object or file identifier \p id.

  **Результат:** Returns the length of the connector name on success, and a negative value on failure.

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5VLget_connector_name(id := input_id; name := input_name; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5VLpublic.h:370](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLpublic.h#L370) · [H5VLpublic.h:389](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLpublic.h#L389)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_21116e635348ebd3).

- [`document\hdf5\H5VLget_file_type`](../../docs/core_catalog/bindings/document.lm2#L51681)

  ------------------------------------------------------------------------- Function: H5VLget_file_type

  **Результат:** Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5VLget_file_type(file_obj := input_file_obj; connector_id := input_connector_id; dtype_id := input_dtype_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5VL.c:665](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VL.c#L665) · [H5VLconnector.h:1104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector.h#L1104)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_26c57f408071e417).

- [`document\hdf5\H5VLget_object`](../../docs/core_catalog/bindings/document.lm2#L51573)

  Pass-through callbacks

  **Результат:** Success:    Non-NULL
  Failure:    NULL

  ---------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5VLget_object(obj := input_obj; connector_id := input_connector_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5VLcallback.c:758](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLcallback.c#L758) · [H5VLconnector_passthru.h:131](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L131)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_1429d40b95d78bed).

- [`document\hdf5\H5VLget_value`](../../docs/core_catalog/bindings/document.lm2#L46371)

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5VLget_value(connector_id := input_connector_id; conn_value := input_conn_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5VLconnector_passthru.h:142](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L142)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_038e0a8074554e1a).

- [`document\hdf5\H5VLget_wrap_ctx`](../../docs/core_catalog/bindings/document.lm2#L52260)

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5VLget_wrap_ctx(obj := input_obj; connector_id := input_connector_id; wrap_ctx := input_wrap_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5VLconnector_passthru.h:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L133)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_5c53aaa4b64fc292).

- [`document\hdf5\H5VLinitialize`](../../docs/core_catalog/bindings/document.lm2#L36455)

  Public wrappers for generic callbacks

  **Результат:** Success:    Non-negative
  Failure:    Negative

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5VLinitialize(connector_id := input_connector_id; vipl_id := input_vipl_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5VLcallback.c:213](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLcallback.c#L213) · [H5VLconnector_passthru.h:138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L138)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_a4b9713f5b5f5a2d).

- [`document\hdf5\H5VLintrospect_get_cap_flags`](../../docs/core_catalog/bindings/document.lm2#L51407)

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5VLintrospect_get_cap_flags(info := input_info; connector_id := input_connector_id; cap_flags := input_cap_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5VLconnector_passthru.h:261](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L261)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_f8b20924e4a56ba8).

- [`document\hdf5\H5VLintrospect_get_conn_cls`](../../docs/core_catalog/bindings/document.lm2#L51627)

  Public wrappers for connector/container introspection callbacks

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5VLintrospect_get_conn_cls(obj := input_obj; connector_id := input_connector_id; lvl := input_lvl; conn_cls := input_conn_cls)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5VLconnector_passthru.h:258](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L258) · [H5VLconnector_passthru.h:259](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L259)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_1aaf9802687b600a).

- [`document\hdf5\H5VLintrospect_opt_query`](../../docs/core_catalog/bindings/document.lm2#L51664)

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5VLintrospect_opt_query(obj := input_obj; connector_id := input_connector_id; subcls := input_subcls; opt_type := input_opt_type; flags := input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5VLconnector_passthru.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L262)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_039ba775c3e05f39).

- [`document\hdf5\H5VLis_connector_registered_by_name`](../../docs/core_catalog/bindings/document.lm2#L38143)

  H5VLis_connector_registered_by_name() tests whether a VOL class has been registered or not, according to the supplied connector name name.

  **Результат:** \htri_t

  >0 if a VOL connector with that name has been registered
  0 if a VOL connector with that name has NOT been registered
  <0 on errors

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5VLis_connector_registered_by_name(name := input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5VL.c:223](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VL.c#L223) · [H5VLpublic.h:281](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLpublic.h#L281)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_5de20a957a495a65).

- [`document\hdf5\H5VLis_connector_registered_by_value`](../../docs/core_catalog/bindings/document.lm2#L36275)

  H5VLis_connector_registered_by_value() tests whether a VOL class has been registered, according to the supplied connector value \p connector_value.

  **Результат:** \htri_t

  >0 if a VOL connector with that value has been registered
  0 if a VOL connector with that value hasn't been registered
  <0 on errors

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5VLis_connector_registered_by_value(connector_value := input_connector_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5VL.c:250](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VL.c#L250) · [H5VLpublic.h:295](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLpublic.h#L295)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_458f19376f78f04a).

- [`document\hdf5\H5VLnative_addr_to_token`](../../docs/core_catalog/bindings/document.lm2#L40229)

  This API call maps pre-VOL haddr_t native file format addresses to the more generic H5O_token_t tokens used by the VOL.

  **Результат:** \herr_t

  SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5VLnative_addr_to_token(loc_id := input_loc_id; addr := input_addr; token := input_token)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5VLnative.c:364](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLnative.c#L364) · [H5VLnative.h:526](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLnative.h#L526)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_b55270eda753ab14).

- [`document\hdf5\H5VLnative_token_to_addr`](../../docs/core_catalog/bindings/document.lm2#L39135)

  This API call maps generic H5O_token_t tokens used by the VOL to pre-VOL haddr_t native file format addresses.

  **Результат:** \herr_t

  SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5VLnative_token_to_addr(loc_id := input_loc_id; token := input_token; addr := input_addr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5VLnative.c:457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLnative.c#L457) · [H5VLnative.h:543](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLnative.h#L543)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_dbab92bf890a4b57).

- [`document\hdf5\H5VLopen_lib_context`](../../docs/core_catalog/bindings/document.lm2#L53695)

  Opens a new internal context for the HDF5 library. The context returned (via the OUT parameter) must be passed to H5VLclose_lib_context() to conclude the library's context and release resources.

  **Результат:** Returns a non-negative value if `*context` is set; otherwise returns
  negative value if `*context` is unset.

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5VLopen_lib_context(context := input_context)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5VLconnector_passthru.h:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L87) · [H5VLconnector_passthru.h:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L107)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_3a16f740cf733839).

- [`document\hdf5\H5VLoptional`](../../docs/core_catalog/bindings/document.lm2#L52215)

  Public wrappers for generic 'optional' callback

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5VLoptional(obj := input_obj; connector_id := input_connector_id; args := input_args; dxpl_id := input_dxpl_id; req := input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5VLconnector_passthru.h:291](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L291) · [H5VLconnector_passthru.h:292](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L292)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_adff6db7a7872294).

- [`document\hdf5\H5VLquery_optional`](../../docs/core_catalog/bindings/document.lm2#L39530)

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5VLquery_optional(obj_id := input_obj_id; subcls := input_subcls; opt_type := input_opt_type; flags := input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5VLpublic.h:423](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLpublic.h#L423) · [H5VLpublic.h:436](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLpublic.h#L436)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_fd3d3a959690a51a).

- [`document\hdf5\H5VLregister_connector`](../../docs/core_catalog/bindings/document.lm2#L49454)

  H5VLregister_connector() registers a new VOL connector as a member of the virtual object layer class. This VOL connector identifier is good until the library is closed or the connector is unregistered.

  **Результат:** \hid_t{VOL connector}

  Success:    A VOL connector ID which is good until the
  library is closed or the connector is
  unregistered.

  Failure:    H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5VLregister_connector(cls := input_cls; vipl_id := input_vipl_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5VL.c:64](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VL.c#L64) · [H5VLconnector.h:1068](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector.h#L1068)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_4d0f7d179939ac33).

- [`document\hdf5\H5VLregister_connector_by_name`](../../docs/core_catalog/bindings/document.lm2#L49491)

  H5VLregister_connector_by_name() registers a new VOL connector with the name `connector_name` as a member of the virtual object layer class. This VOL connector identifier is good until the library is closed or the connector is unregistered.

  **Результат:** \hid_t{VOL connector}

  Success:    A VOL connector ID which is good until the
  library is closed or the connector is
  unregistered.

  Failure:    H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5VLregister_connector_by_name(connector_name := input_connector_name; vipl_id := input_vipl_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5VL.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VL.c#L113) · [H5VLpublic.h:214](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLpublic.h#L214)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_29659db6af07c781).

- [`document\hdf5\H5VLregister_connector_by_value`](../../docs/core_catalog/bindings/document.lm2#L38517)

  H5VLregister_connector_by_value() registers a new VOL connector with value connector_value as a member of the virtual object layer class. This VOL connector identifier is good until the library is closed or the connector is unregistered.

  **Результат:** \hid_t{VOL connector}

  Success:    A VOL connector ID which is good until the
  library is closed or the connector is
  unregistered.

  Failure:    H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5VLregister_connector_by_value(connector_value := input_connector_value; vipl_id := input_vipl_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5VL.c:169](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VL.c#L169) · [H5VLpublic.h:243](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLpublic.h#L243)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_d7c2a4585359b4d6).

- [`document\hdf5\H5VLregister_opt_operation`](../../docs/core_catalog/bindings/document.lm2#L38555)

  User-defined optional operations

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5VLregister_opt_operation(subcls := input_subcls; op_name := input_op_name; op_val := input_op_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5VLconnector.h:1109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector.h#L1109) · [H5VLconnector.h:1110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector.h#L1110)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_b727a36656908094).

- [`document\hdf5\H5VLrequest_cancel`](../../docs/core_catalog/bindings/document.lm2#L52246)

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5VLrequest_cancel(req := input_req; connector_id := input_connector_id; status := input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5VLconnector_passthru.h:269](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L269)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_970628f2909d23b6).

- [`document\hdf5\H5VLrequest_free`](../../docs/core_catalog/bindings/document.lm2#L51596)

  ------------------------------------------------------------------------- Function: H5VLrequest_free

  **Результат:** Success:    Non-negative
  Failure:    Negative

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5VLrequest_free(req := input_req; connector_id := input_connector_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5VLcallback.c:7361](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLcallback.c#L7361) · [H5VLconnector_passthru.h:272](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L272)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_1b322478f7c98fd4).

- [`document\hdf5\H5VLrequest_notify`](../../docs/core_catalog/bindings/document.lm2#L51646)

  ------------------------------------------------------------------------- Function: H5VLrequest_notify

  **Результат:** Success:    Non-negative
  Failure:    Negative

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5VLrequest_notify(req := input_req; connector_id := input_connector_id; cb := input_cb; ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5VLcallback.c:6890](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLcallback.c#L6890) · [H5VLconnector_passthru.h:268](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L268)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_3679b139f6876464).

- [`document\hdf5\H5VLrequest_optional`](../../docs/core_catalog/bindings/document.lm2#L52141)

  ------------------------------------------------------------------------- Function: H5VLrequest_optional

  **Результат:** Success:    Non-negative
  Failure:    Negative

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5VLrequest_optional(req := input_req; connector_id := input_connector_id; args := input_args)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5VLcallback.c:7217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLcallback.c#L7217) · [H5VLconnector_passthru.h:271](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L271)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_ec990e05324bf7b1).

- [`document\hdf5\H5VLrequest_optional_op`](../../docs/core_catalog/bindings/document.lm2#L52151)

  ------------------------------------------------------------------------- Function: H5VLrequest_optional_op

  **Результат:** Success:    Non-negative
  Failure:    Negative

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5VLrequest_optional_op(req := input_req; connector_id := input_connector_id; args := input_args)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5VLcallback.c:7248](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLcallback.c#L7248) · [H5VLconnector.h:1129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector.h#L1129)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_e4d2b70f5f53ae22).

- [`document\hdf5\H5VLrequest_specific`](../../docs/core_catalog/bindings/document.lm2#L52232)

  ------------------------------------------------------------------------- Function: H5VLrequest_specific

  **Результат:** Success:    Non-negative
  Failure:    Negative

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5VLrequest_specific(req := input_req; connector_id := input_connector_id; args := input_args)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5VLcallback.c:7107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLcallback.c#L7107) · [H5VLconnector_passthru.h:270](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L270)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_08e962ef855897f1).

- [`document\hdf5\H5VLrequest_wait`](../../docs/core_catalog/bindings/document.lm2#L51926)

  Public wrappers for asynchronous request callbacks

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5VLrequest_wait(req := input_req; connector_id := input_connector_id; timeout := input_timeout; status := input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5VLconnector_passthru.h:265](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L265) · [H5VLconnector_passthru.h:266](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L266)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_c54658e396da73e8).

- [`document\hdf5\H5VLrestore_lib_state`](../../docs/core_catalog/bindings/document.lm2#L38222)

  --------------------------------------------------------------------------- Function: H5VLrestore_lib_state

  **Результат:** Success:    Non-negative
  Failure:    Negative

  ---------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5VLrestore_lib_state(state := input_state)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5VL.c:791](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VL.c#L791) · [H5VLconnector_passthru.h:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L108)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_d9bdbe075cb01e88).

- [`document\hdf5\H5VLretrieve_lib_state`](../../docs/core_catalog/bindings/document.lm2#L53705)

  Library context and state routines

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5VLretrieve_lib_state(state := input_state)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5VLconnector_passthru.h:85](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L85) · [H5VLconnector_passthru.h:86](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L86)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_4044df973c9eacfb).

- [`document\hdf5\H5VLterminate`](../../docs/core_catalog/bindings/document.lm2#L36431)

  ------------------------------------------------------------------------- Function: H5VLterminate

  **Результат:** Success:    Non-negative
  Failure:    Negative

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5VLterminate(connector_id := input_connector_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5VLcallback.c:251](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLcallback.c#L251) · [H5VLconnector_passthru.h:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L140)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_5f6ee55e9c7bb960).

- [`document\hdf5\H5VLtoken_cmp`](../../docs/core_catalog/bindings/document.lm2#L51844)

  Public wrappers for token callbacks

  **Результат:** Success:    Non-negative, with *cmp_value set to positive if
  token1 is greater than token2, negative if token2
  is greater than token1 and zero if token1 and
  token2 are equal.
  Failure:    Negative

  ---------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5VLtoken_cmp(obj := input_obj; connector_id := input_connector_id; token1 := input_token1; token2 := input_token2; cmp_value := input_cmp_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5VLcallback.c:7878](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLcallback.c#L7878) · [H5VLconnector_passthru.h:283](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L283)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_31ec4095d362f7c3).

- [`document\hdf5\H5VLtoken_from_str`](../../docs/core_catalog/bindings/document.lm2#L51518)

  --------------------------------------------------------------------------- Function: H5VLtoken_from_str

  **Результат:** Success:    Non-negative
  Failure:    Negative

  ---------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5VLtoken_from_str(obj := input_obj; obj_type := input_obj_type; connector_id := input_connector_id; token_str := input_token_str; token := input_token)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5VLcallback.c:8105](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLcallback.c#L8105) · [H5VLconnector_passthru.h:288](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L288)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_a8364e4429c2c005).

- [`document\hdf5\H5VLtoken_to_str`](../../docs/core_catalog/bindings/document.lm2#L51539)

  --------------------------------------------------------------------------- Function: H5VLtoken_to_str

  **Результат:** Success:    Non-negative
  Failure:    Negative

  ---------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5VLtoken_to_str(obj := input_obj; obj_type := input_obj_type; connector_id := input_connector_id; token := input_token; token_str := input_token_str)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5VLcallback.c:7993](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLcallback.c#L7993) · [H5VLconnector_passthru.h:286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L286)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_9c63fa14770b6340).

- [`document\hdf5\H5VLunregister_connector`](../../docs/core_catalog/bindings/document.lm2#L36441)

  H5VLunregister_connector() removes a VOL connector identifier from the library. This does not affect the file access property lists which have been defined to use the VOL connector or any files which are already opened with this connector.

  **Результат:** \herr_t

  Success:    Non-negative
  Failure:    Negative

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5VLunregister_connector(connector_id := input_connector_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5VL.c:457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VL.c#L457) · [H5VLpublic.h:405](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLpublic.h#L405)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_3f096d714f712483).

- [`document\hdf5\H5VLunregister_opt_operation`](../../docs/core_catalog/bindings/document.lm2#L38533)

  --------------------------------------------------------------------------- Function: H5VLunregister_opt_operation

  **Результат:** Success:    Non-negative
  Failure:    Negative

  ---------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5VLunregister_opt_operation(subcls := input_subcls; op_name := input_op_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5VL.c:1007](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VL.c#L1007) · [H5VLconnector.h:1112](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector.h#L1112)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_1638030b9a4816a6).

- [`document\hdf5\H5VLunwrap_object`](../../docs/core_catalog/bindings/document.lm2#L51582)

  --------------------------------------------------------------------------- Function: H5VLunwrap_object

  **Результат:** Success:    Non-NULL
  Failure:    NULL

  ---------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5VLunwrap_object(obj := input_obj; connector_id := input_connector_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5VLcallback.c:957](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLcallback.c#L957) · [H5VLconnector_passthru.h:135](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L135)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_e1919e81e65ac535).

- [`document\hdf5\H5VLwrap_object`](../../docs/core_catalog/bindings/document.lm2#L51558)

  --------------------------------------------------------------------------- Function: H5VLwrap_object

  **Результат:** Success:    Non-NULL
  Failure:    NULL

  ---------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5VLwrap_object(obj := input_obj; obj_type := input_obj_type; connector_id := input_connector_id; wrap_ctx := input_wrap_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5VLcallback.c:885](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLcallback.c#L885) · [H5VLconnector_passthru.h:134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L134)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_b82158e12984eabd).

- [`document\hdf5\H5VLwrap_register`](../../docs/core_catalog/bindings/document.lm2#L51497)

  --------------------------------------------------------------------------- Function: H5VLwrap_register

  **Результат:** \hid_t{VOL connector}

  Success:    Non-negative hid_t for the object.
  Failure:    Negative (H5I_INVALID_HID)

  ---------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5VLwrap_register(obj := input_obj; type := input_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5VL.c:537](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VL.c#L537) · [H5VLconnector_passthru.h:59](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L59)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_1a6492812041f346).

[Все группы операторов](../operators.ru.md) · [Иерархические научные данные](document-hdf5.ru.md)
