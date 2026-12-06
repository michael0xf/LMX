# Группы, ссылки и объекты

Группы, ссылки и объекты — библиотека HDF5.

[Все группы операторов](../operators.ru.md) · [Иерархические научные данные](document-hdf5.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\hdf5`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| HDF5 | [Справка](../../docs/core_catalog/bindings/scientific_formats_hdf5.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L36111) | Чтение и запись иерархических наборов данных, многомерных массивов и метаданных. |

<a id="purpose-groups-links"></a>
## Группы, ссылки и объекты

Группы образуют иерархию имён. Link связывает имя с объектом или внешней целью; object-методы получают сведения об общей цели, независимо от конкретного пути к ней.

### Создание и обход групп

| Аргументы | Назначение и использование |
| --- | --- |
| `loc_id`, `group_id` | Идентификатор открытого объекта HDF5. Loc_id задаёт объект, относительно которого разрешается имя; остальные идентификаторы выбирают файл, dataset, атрибут или группу напрямую. |
| `name`, `group_name`, `src_name`, `dst_name`, `new_name` | Имя объекта/атрибута или путь; src/dst и old/new различают исходное и новое имя. Имя задаётся относительно соответствующего loc_id. |
| `gapl_id`, `lapl_id`, `lcpl_id` | Property lists для создания, доступа и передачи данных. Передают список класса, который указан данным аргументом: например fapl — доступ к файлу, dxpl — передача dataset. |
| `op_data` | Callback обхода/преобразования и передаваемое ему пользовательское состояние. Callback получает сведения о текущем объекте по своему контракту. |
| `ginfo`, `idx`, `idx_type`, `order`, `n`, `buf`, `size`, `bufsize` | Вид индекса, порядок обхода и позиция n выбирают объект. Структура info или буфер заданной ёмкости получает его метаданные/имя; fields выбирает состав сведений. |

- [`document\hdf5\H5Gclose`](../../docs/core_catalog/bindings/document.lm2#L36838)

  ------------------------------------------------------------------------- group_id cannot be used again until another H5Gcreate() or H5Gopen() is called on it.

  **Результат:** SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Gclose(group_id := input_group_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5G.c:855](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5G.c#L855) · [H5Gpublic.h:453](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L453)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_d2f9e5524f967dee).

- [`document\hdf5\H5Gclose_async`](../../docs/core_catalog/bindings/document.lm2#L51029)

  ------------------------------------------------------------------------- Function: H5Gclose_async

  **Результат:** SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Gclose_async(app_file := input_app_file; app_func := input_app_func; app_line := input_app_line; group_id := input_group_id; es_id := input_es_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5G.c:886](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5G.c#L886) · [H5Gpublic.h:488](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L488)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_3b1f9db2faaf8c19).

- [`document\hdf5\H5Gcreate1`](../../docs/core_catalog/bindings/document.lm2#L44926)

  ------------------------------------------------------------------------- H5Gcreate1() creates a new group with the specified name at the specified location, `loc_id.` `loc_id` may be a file, group, dataset, named datatype or attribute. If an attribute, dataset, or named datatype is specified for `loc_id` then the group will be created at the location where the attribute, dataset, or named datatype is attached. The name, name, must not already be taken by some other object and all parent groups must already exist.

  **Результат:** \hid_t{group}

  Success:	The object ID of a new, empty group open for
  writing.  Call H5Gclose() when finished with
  the group.

  Failure:	H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Gcreate1(loc_id := input_loc_id; name := input_name; size_hint := input_size_hint)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Gdeprec.c:130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gdeprec.c#L130) · [H5Gpublic.h:591](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L591)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_23ceeab0dbfb0cbe).

- [`document\hdf5\H5Gcreate2`](../../docs/core_catalog/bindings/document.lm2#L42337)

  ------------------------------------------------------------------------- H5Gcreate2() creates a new group in a file. After a group has been created, links to datasets and to other groups can be added.

  **Результат:** \hid_t{group}

  Success:    The object ID of a new, empty group open for
  writing.  Call H5Gclose() when finished with
  the group.

  Failure:    H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Gcreate2(loc_id := input_loc_id; name := input_name; lcpl_id := input_lcpl_id; gcpl_id := input_gcpl_id; gapl_id := input_gapl_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5G.c:198](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5G.c#L198) · [H5Gpublic.h:74](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L74)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_a202d5f52b92edb7).

- [`document\hdf5\H5Gcreate_anon`](../../docs/core_catalog/bindings/document.lm2#L36976)

  ------------------------------------------------------------------------- H5Gcreate1() does not provide for the use of custom property lists; H5Gcreate1() always uses default properties. H5Gcreate_anon() neither provides the new group's name nor links it into the HDF5 file structure; those actions must be performed separately through a call to H5Olink(), which offers greater control over linking. H5Gcreate_anon() does not directly provide a hint mechanism for the group's heap size. Comparable information can be included in the group creation property list `gcpl_id` through a H5Pset_local_heap_size_hint() call.

  **Результат:** Success:    The object ID of a new, empty group open for
  writing. Call H5Gclose() when finished with
  the group.

  Failure:    H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Gcreate_anon(loc_id := input_loc_id; gcpl_id := input_gcpl_id; gapl_id := input_gapl_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5G.c:281](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5G.c#L281) · [H5Gpublic.h:134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L134)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_c8deb8692e0644a3).

- [`document\hdf5\H5Gcreate_async`](../../docs/core_catalog/bindings/document.lm2#L50395)

  ------------------------------------------------------------------------- Function: H5Gcreate_async

  **Результат:** Success:    A group ID
  Failure:    H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Gcreate_async(app_file := input_app_file; app_func := input_app_func; app_line := input_app_line; loc_id := input_loc_id; name := input_name; lcpl_id := input_lcpl_id; gcpl_id := input_gcpl_id; gapl_id := input_gapl_id; es_id := input_es_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5G.c:236](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5G.c#L236) · [H5Gpublic.h:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_5522145850a8a69b).

- [`document\hdf5\H5Gflush`](../../docs/core_catalog/bindings/document.lm2#L36846)

  ------------------------------------------------------------------------- Function: H5Gflush

  **Результат:** Non-negative on success, negative on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Gflush(group_id := input_group_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5G.c:946](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5G.c#L946) · [H5Gpublic.h:428](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L428)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_338be3e10d833781).

- [`document\hdf5\H5Gget_comment`](../../docs/core_catalog/bindings/document.lm2#L44967)

  ------------------------------------------------------------------------- bufsize. Otherwise returns a negative value.

  **Результат:** Returns the number of characters in the comment, counting the `NULL`
  terminator, if successful; the value returned may be larger than

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Gget_comment(loc_id := input_loc_id; name := input_name; bufsize := input_bufsize; buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Gpublic.h:933](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L933) · [H5Gpublic.h:974](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L974)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_c8dee9ba7f8749c3).

- [`document\hdf5\H5Gget_create_plist`](../../docs/core_catalog/bindings/document.lm2#L36826)

  ------------------------------------------------------------------------- Function: H5Gget_create_plist

  **Результат:** Success:    ID for a copy of the group creation
  property list.  The property list ID should be
  released by calling H5Pclose().

  Failure:    H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Gget_create_plist(group_id := input_group_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5G.c:488](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5G.c#L488) · [H5Gpublic.h:247](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L247)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_4a7a2d0c585b3230).

- [`document\hdf5\H5Gget_info`](../../docs/core_catalog/bindings/document.lm2#L46186)

  ------------------------------------------------------------------------- H5Gget_info() retrieves information about the group at location specified by `loc_id.` The information is returned in the `ginfo.`

  **Результат:** \hid_t{group}

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Gget_info(loc_id := input_loc_id; ginfo := input_ginfo)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Gpublic.h:249](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L249) · [H5Gpublic.h:273](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L273)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_ea2a01d51de53f05).

- [`document\hdf5\H5Gget_info_async`](../../docs/core_catalog/bindings/document.lm2#L50911)

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Gget_info_async(app_file := input_app_file; app_func := input_app_func; app_line := input_app_line; loc_id := input_loc_id; ginfo := input_ginfo; es_id := input_es_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Gpublic.h:284](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L284)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_01e6fdfaf42ef8d7).

- [`document\hdf5\H5Gget_info_by_idx`](../../docs/core_catalog/bindings/document.lm2#L44304)

  ------------------------------------------------------------------------- The size of the object name if successful, or 0 if no name is associated with the group identifier, or negative value, if failure occurred

  **Результат:** Returns

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Gget_info_by_idx(loc_id := input_loc_id; group_name := input_group_name; idx_type := input_idx_type; order := input_order; n := input_n; ginfo := input_ginfo; lapl_id := input_lapl_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Gpublic.h:339](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L339) · [H5Gpublic.h:382](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L382)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_8caf8fb6364d513f).

- [`document\hdf5\H5Gget_info_by_idx_async`](../../docs/core_catalog/bindings/document.lm2#L50858)

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Gget_info_by_idx_async(app_file := input_app_file; app_func := input_app_func; app_line := input_app_line; loc_id := input_loc_id; group_name := input_group_name; idx_type := input_idx_type; order := input_order; n := input_n; ginfo := input_ginfo; lapl_id := input_lapl_id; es_id := input_es_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Gpublic.h:394](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L394)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_9d0a946e3b76f25e).

- [`document\hdf5\H5Gget_info_by_name`](../../docs/core_catalog/bindings/document.lm2#L42765)

  ------------------------------------------------------------------------- H5Gget_info_by_name() retrieves information about the group `name` at location specified by `loc_id.` The information is returned in the `ginfo` struct.

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Gget_info_by_name(loc_id := input_loc_id; name := input_name; ginfo := input_ginfo; lapl_id := input_lapl_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Gpublic.h:290](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L290) · [H5Gpublic.h:320](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L320)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_a6f8ac064e12f01f).

- [`document\hdf5\H5Gget_info_by_name_async`](../../docs/core_catalog/bindings/document.lm2#L50071)

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Gget_info_by_name_async(app_file := input_app_file; app_func := input_app_func; app_line := input_app_line; loc_id := input_loc_id; name := input_name; ginfo := input_ginfo; lapl_id := input_lapl_id; es_id := input_es_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Gpublic.h:331](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L331)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_22a0137a7fe8cf11).

- [`document\hdf5\H5Gget_linkval`](../../docs/core_catalog/bindings/document.lm2#L44985)

  ------------------------------------------------------------------------- H5Gget_linkval() returns up to size characters of the name of the object that the symbolic link name points to.

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Gget_linkval(loc_id := input_loc_id; name := input_name; size := input_size; buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Gpublic.h:851](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L851) · [H5Gpublic.h:890](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L890)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_ba06defebc688141).

- [`document\hdf5\H5Gget_num_objs`](../../docs/core_catalog/bindings/document.lm2#L46840)

  ------------------------------------------------------------------------- H5Gget_num_objs() returns number of objects in a group. Group is specified by its identifier `loc_id.` If a file identifier is passed in, then the number of objects in the root group is returned.

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Gget_num_objs(loc_id := input_loc_id; num_objs := input_num_objs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Gpublic.h:1044](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L1044) · [H5Gpublic.h:1066](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L1066)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_f147a8cc077a493b).

- [`document\hdf5\H5Gget_objinfo`](../../docs/core_catalog/bindings/document.lm2#L42522)

  ------------------------------------------------------------------------- H5Gget_objinfo() returns information about the specified object through the `statbuf` argument.

  **Результат:** \herr_t

  **Пример из документации:**

  ```c
           H5Gget_objinfo (loc_id name  ...)
           H5Gget_objinfo (obj_id .     ...)
  ```

  Example included in the pinned source documentation; not executed here.

  Источник: [H5Gpublic.h:1067](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L1067) · [H5Gpublic.h:1125](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L1125)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_62d60893cf89d534).

- [`document\hdf5\H5Gget_objname_by_idx`](../../docs/core_catalog/bindings/document.lm2#L41214)

  ------------------------------------------------------------------------- H5Gget_objname_by_idx() returns the name of the object specified by the index `idx` in the group `loc_id.`

  **Результат:** Returns the size of the object name if successful, or 0 if no name is
  associated with the group identifier. Otherwise returns a negative
  value.

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Gget_objname_by_idx(loc_id := input_loc_id; idx := input_idx; name := input_name; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Gpublic.h:1126](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L1126) · [H5Gpublic.h:1172](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L1172)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_254da4d712dd8857).

- [`document\hdf5\H5Gget_objtype_by_idx`](../../docs/core_catalog/bindings/document.lm2#L41071)

  ------------------------------------------------------------------------- H5Gget_objtype_by_idx() returns the type of the object specified by the index `idx` in the group `loc_id.`

  **Результат:** Returns the type of the object if successful. Otherwise returns a
  negative value.

  Success:        H5G_GROUP(1), H5G_DATASET(2), H5G_TYPE(3)
  Failure:	H5G_UNKNOWN

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Gget_objtype_by_idx(loc_id := input_loc_id; idx := input_idx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Gdeprec.c:1238](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gdeprec.c#L1238) · [H5Gpublic.h:1173](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L1173)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_d64dfa0509057260).

- [`document\hdf5\H5Giterate`](../../docs/core_catalog/bindings/document.lm2#L44667)

  ------------------------------------------------------------------------- H5Giterate() iterates over the members of name in the file or group specified with `loc_id.` For each object in the group, the \p op_data and some additional information, specified below, are passed to the operator function. The iteration begins with the `idx` object in the group and the next element to be processed by the operator is returned in `idx.` If `idx` is NULL, then the iterator starts at the first group member; since no stopping point is returned in this case, the iterator cannot be restarted if one of the calls to its operator returns non-zero. H5Giterate() does not recursively follow links into subgroups of the specified group.

  **Результат:** \herr_t

  Success:    The return value of the first operator that
  returns non-zero, or zero if all members were
  processed with no operator returning non-zero.

  Failure:    Negative if something goes wrong within the
  library, or the negative value returned by one
  of the operators.

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Giterate(loc_id := input_loc_id; name := input_name; idx := input_idx; op := input_op; op_data := input_op_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Gdeprec.c:814](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gdeprec.c#L814) · [H5Gpublic.h:975](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L975)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_0666dddd4499cee7).

- [`document\hdf5\H5Glink`](../../docs/core_catalog/bindings/document.lm2#L39013)

  ------------------------------------------------------------------------- H5Glink() creates a new name for an object that has some current name, possibly one of many names it currently has.

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Glink(cur_loc_id := input_cur_loc_id; type := input_type; cur_name := input_cur_name; new_name := input_new_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Gdeprec.c:287](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gdeprec.c#L287) · [H5Gpublic.h:669](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L669)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_d3314fbbfce62dfc).

- [`document\hdf5\H5Glink2`](../../docs/core_catalog/bindings/document.lm2#L43478)

  ------------------------------------------------------------------------- H5Glink2() creates a new name for an object that has some current name, possibly one of many names it currently has.

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Glink2(cur_loc_id := input_cur_loc_id; cur_name := input_cur_name; type := input_type; new_loc_id := input_new_loc_id; new_name := input_new_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Gdeprec.c:374](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gdeprec.c#L374) · [H5Gpublic.h:706](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L706)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_3c58649aa1468300).

- [`document\hdf5\H5Gmove`](../../docs/core_catalog/bindings/document.lm2#L42314)

  ------------------------------------------------------------------------- H5Gmove() renames an object within an HDF5 file. The original name, src_name, is unlinked from the group graph and the new name, \p dst_name, is inserted as an atomic operation. Both names are interpreted relative to `loc_id`, which is either a file or a group identifier.

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Gmove(src_loc_id := input_src_loc_id; src_name := input_src_name; dst_name := input_dst_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Gdeprec.c:469](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gdeprec.c#L469) · [H5Gpublic.h:745](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L745)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_3ff7677a556ddc9b).

- [`document\hdf5\H5Gmove2`](../../docs/core_catalog/bindings/document.lm2#L42503)

  ------------------------------------------------------------------------- H5Gmove2() renames an object within an HDF5 file. The original name, src_name, is unlinked from the group graph and the new name, \p dst_name, is inserted as an atomic operation.

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Gmove2(src_loc_id := input_src_loc_id; src_name := input_src_name; dst_loc_id := input_dst_loc_id; dst_name := input_dst_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Gdeprec.c:513](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gdeprec.c#L513) · [H5Gpublic.h:775](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L775)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_f0b156dbfbeba172).

- [`document\hdf5\H5Gopen1`](../../docs/core_catalog/bindings/document.lm2#L41613)

  ------------------------------------------------------------------------- H5Gopen1() opens an existing group, `name`, at the location specified by `loc_id.`

  **Результат:** \hid_t{group}

  Success:	Object ID of the group.

  Failure:	H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Gopen1(loc_id := input_loc_id; name := input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Gdeprec.c:233](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gdeprec.c#L233) · [H5Gpublic.h:642](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L642)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_12eb516bfe67fca8).

- [`document\hdf5\H5Gopen2`](../../docs/core_catalog/bindings/document.lm2#L43907)

  ------------------------------------------------------------------------- H5Gopen2() opens an existing group, `name`, at the location specified by `loc_id.`

  **Результат:** \hid_t{group}

  Success:    Object ID of the group

  Failure:    H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Gopen2(loc_id := input_loc_id; name := input_name; gapl_id := input_gapl_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5G.c:414](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5G.c#L414) · [H5Gpublic.h:183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L183)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_65899c92f536216c).

- [`document\hdf5\H5Gopen_async`](../../docs/core_catalog/bindings/document.lm2#L49816)

  ------------------------------------------------------------------------- Function: H5Gopen_async

  **Результат:** Success:    A group ID
  Failure:    H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Gopen_async(app_file := input_app_file; app_func := input_app_func; app_line := input_app_line; loc_id := input_loc_id; name := input_name; gapl_id := input_gapl_id; es_id := input_es_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5G.c:444](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5G.c#L444) · [H5Gpublic.h:222](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L222)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_e5cd1fe9f7a9d38c).

- [`document\hdf5\H5Grefresh`](../../docs/core_catalog/bindings/document.lm2#L36854)

  ------------------------------------------------------------------------- Function: H5Grefresh

  **Результат:** Non-negative on success, negative on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Grefresh(group_id := input_group_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5G.c:984](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5G.c#L984) · [H5Gpublic.h:451](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L451)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_fc71a9a6dad0490d).

- [`document\hdf5\H5Gset_comment`](../../docs/core_catalog/bindings/document.lm2#L42262)

  ------------------------------------------------------------------------- H5Gset_comment() sets the comment for the object specified by \p loc_id and name to comment. Any previously existing comment is overwritten.

  **Результат:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Gset_comment(loc_id := input_loc_id; name := input_name; comment := input_comment)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Gdeprec.c:686](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gdeprec.c#L686) · [H5Gpublic.h:891](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L891)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_fcec398c1fe8999e).

- [`document\hdf5\H5Gunlink`](../../docs/core_catalog/bindings/document.lm2#L41648)

  ------------------------------------------------------------------------- H5Gunlink() removes the object specified by `name` from the group graph and decrements the link count for the object to which `name` points. This action eliminates any association between name and the object to which name pointed.

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Gunlink(loc_id := input_loc_id; name := input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Gdeprec.c:590](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gdeprec.c#L590) · [H5Gpublic.h:808](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L808)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_d4d48a7b6d8d5a70).

- [`document\hdf5\H5garbage_collect`](../../docs/core_catalog/bindings/document.lm2#L53511)

  ------------------------------------------------------------------------- Function: H5garbage_collect

  **Результат:** Success:    non-negative

  Failure:    negative

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5garbage_collect()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [H5.c:543](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5.c#L543) · [H5public.h:604](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5public.h#L604)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_8e9b650a1847a6a6).

- [`document\hdf5\H5get_free_list_sizes`](../../docs/core_catalog/bindings/document.lm2#L53725)

  H5get_free_list_sizes() obtains the current size of the different kinds of free lists that the library uses to manage memory. The free list sizes can be set with H5set_free_list_limits() and garbage collected with H5garbage_collect(). These lists are global for the entire library.

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5get_free_list_sizes(reg_size := input_reg_size; arr_size := input_arr_size; blk_size := input_blk_size; fac_size := input_fac_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5public.h:681](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5public.h#L681) · [H5public.h:699](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5public.h#L699)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_dd07cd05d21507bc).

- [`document\hdf5\H5get_libversion`](../../docs/core_catalog/bindings/document.lm2#L53766)

  H5get_libversion() retrieves the major, minor, and release numbers of the version of the HDF5 library which is linked to the application.

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5get_libversion(majnum := input_majnum; minnum := input_minnum; relnum := input_relnum)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5public.h:700](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5public.h#L700) · [H5public.h:716](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5public.h#L716)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_74a0dee6520a9bcf).

### Имена и связи

| Аргументы | Назначение и использование |
| --- | --- |
| `loc_id`, `did`, `group_id` | Идентификатор открытого объекта HDF5. Loc_id задаёт объект, относительно которого разрешается имя; остальные идентификаторы выбирают файл, dataset, атрибут или группу напрямую. |
| `group_name`, `name`, `dst_name`, `src_name`, `obj_name`, `filename`, `new_name` | Имя объекта/атрибута или путь; src/dst и old/new различают исходное и новое имя. Имя задаётся относительно соответствующего loc_id. |
| `lapl_id`, `lcpl_id` | Property lists для создания, доступа и передачи данных. Передают список класса, который указан данным аргументом: например fapl — доступ к файлу, dxpl — передача dataset. |
| `op_data`, `udata` | Callback обхода/преобразования и передаваемое ему пользовательское состояние. Callback получает сведения о текущем объекте по своему контракту. |
| `idx_type`, `order`, `n`, `idx`, `linfo`, `buf`, `size`, `fields` | Вид индекса, порядок обхода и позиция n выбирают объект. Структура info или буфер заданной ёмкости получает его метаданные/имя; fields выбирает состав сведений. |

- [`document\hdf5\H5LDget_dset_dims`](../../docs/core_catalog/bindings/document.lm2#L46775)

  ------------------------------------------------------------------------- H5LDget_dset_dims() retrieves the current dimension sizes for the dataset `did` through the parameter `cur_dims.` It will return failure if `cur_dims` is NULL.

  **Результат:** \herr_t

  Success: 0
  Failure: negative value

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5LDget_dset_dims(did := input_did; cur_dims := input_cur_dims)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5LD.c:561](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LD.c#L561) · [H5LDpublic.h:20](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LDpublic.h#L20)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_f1b3455e97ff3e1b).

- [`document\hdf5\H5LDget_dset_elmts`](../../docs/core_catalog/bindings/document.lm2#L45047)

  ------------------------------------------------------------------------- H5LDget_dset_dims() retrieves selected data of the dataset did and stores the data in the parameter `buf.` The difference between the parameters `prev_dims` and cur_dims indicates the dimension sizes of the data to be selected from the dataset. Note that `cur_dims` must have at least one dimension whose size is greater than the corresponding dimension in `prev_dims.` Users can determine the size of buf by multiplying the datatype size of the dataset by the number of selected elements.

  **Результат:** \herr_t

  Success: 0
  Failure: negative value

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5LDget_dset_elmts(did := input_did; prev_dims := input_prev_dims; cur_dims := input_cur_dims; fields := input_fields; buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5LD.c:593](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LD.c#L593) · [H5LDpublic.h:86](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LDpublic.h#L86)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_ff10f95b601b2042).

- [`document\hdf5\H5LDget_dset_type_size`](../../docs/core_catalog/bindings/document.lm2#L41496)

  ------------------------------------------------------------------------- H5LDget_dset_type_size() allows the user to find out the datatype size for the dataset associated with `did.` If the parameter `fields` is NULL, this routine just returns the size of the dataset's datatype. If the dataset has a compound datatype and `fields` is non-NULL, this routine returns the size of the datatype(s) for the selected fields specified in `fields.` Note that ’,’ is the separator for the fields of a compound datatype while ’.’ (dot) is the separator for a nested field. Use a backslash ( \ ) to escape characters in field names that conflict with these two separators.

  **Результат:** If successful, returns the size in bytes of the
  dataset's datatype. Otherwise, returns 0.

  Success: size in bytes of the dataset's datatype
  Failure: 0 (valid datatypes are never zero size)

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5LDget_dset_type_size(did := input_did; fields := input_fields)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5LD.c:577](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LD.c#L577) · [H5LDpublic.h:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LDpublic.h#L49)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_9ba184745102a31f).

- [`document\hdf5\H5Lcopy`](../../docs/core_catalog/bindings/document.lm2#L42005)

  H5Lcopy() copies the link specified by `src_name` from the location specified by `src_loc_id` to the location specified by dst_loc_id. The new copy of the link is created with the name dst_name.

  **Результат:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Lcopy(src_loc := input_src_loc; src_name := input_src_name; dst_loc := input_dst_loc; dst_name := input_dst_name; lcpl_id := input_lcpl_id; lapl_id := input_lapl_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5L.c:181](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5L.c#L181) · [H5Lpublic.h:169](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L169)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_05a2c139ab695a5c).

- [`document\hdf5\H5Lcreate_external`](../../docs/core_catalog/bindings/document.lm2#L50120)

  H5Lcreate_external() creates a new external link. An external link is a soft link to an object in a different HDF5 file from the location of the link, i.e., to an external object.

  **Результат:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Lcreate_external(file_name := input_file_name; obj_name := input_obj_name; link_loc_id := input_link_loc_id; link_name := input_link_name; lcpl_id := input_lcpl_id; lapl_id := input_lapl_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5L.c:591](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5L.c#L591) · [H5Lpublic.h:1287](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L1287)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_ac6afb9bbdba60c8).

- [`document\hdf5\H5Lcreate_hard`](../../docs/core_catalog/bindings/document.lm2#L41959)

  H5Lcreate_hard() creates a new hard link to a pre-existing object in an HDF5 file.

  **Результат:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Lcreate_hard(cur_loc := input_cur_loc; cur_name := input_cur_name; dst_loc := input_dst_loc; dst_name := input_dst_name; lcpl_id := input_lcpl_id; lapl_id := input_lapl_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5L.c:513](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5L.c#L513) · [H5Lpublic.h:229](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L229)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_c20cd0e80899eac0).

- [`document\hdf5\H5Lcreate_hard_async`](../../docs/core_catalog/bindings/document.lm2#L50754)

  ------------------------------------------------------------------------- Function: H5Lcreate_hard_async

  **Результат:** Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Lcreate_hard_async(app_file := input_app_file; app_func := input_app_func; app_line := input_app_line; cur_loc_id := input_cur_loc_id; cur_name := input_cur_name; new_loc_id := input_new_loc_id; new_name := input_new_name; lcpl_id := input_lcpl_id; lapl_id := input_lapl_id; es_id := input_es_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5L.c:543](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5L.c#L543) · [H5Lpublic.h:287](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L287)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_b9922a81279980a5).

- [`document\hdf5\H5Lcreate_soft`](../../docs/core_catalog/bindings/document.lm2#L49555)

  H5Lcreate_soft() creates a new soft link to an object in an HDF5 file.

  **Результат:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Lcreate_soft(link_target := input_link_target; link_loc_id := input_link_loc_id; link_name := input_link_name; lcpl_id := input_lcpl_id; lapl_id := input_lapl_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5L.c:345](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5L.c#L345) · [H5Lpublic.h:294](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L294)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_88011dab14873498).

- [`document\hdf5\H5Lcreate_soft_async`](../../docs/core_catalog/bindings/document.lm2#L51154)

  ------------------------------------------------------------------------- Function: H5Lcreate_soft_async

  **Результат:** Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Lcreate_soft_async(app_file := input_app_file; app_func := input_app_func; app_line := input_app_line; link_target := input_link_target; link_loc_id := input_link_loc_id; link_name := input_link_name; lcpl_id := input_lcpl_id; lapl_id := input_lapl_id; es_id := input_es_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5L.c:376](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5L.c#L376) · [H5Lpublic.h:366](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L366)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_07306dd8e533ae74).

- [`document\hdf5\H5Lcreate_ud`](../../docs/core_catalog/bindings/document.lm2#L42829)

  H5Lcreate_ud() creates a link of user-defined type `link_type` named `link_name` at the location specified in `link_loc_id` with user-specified data `udata.`

  **Результат:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Lcreate_ud(link_loc_id := input_link_loc_id; link_name := input_link_name; link_type := input_link_type; udata := input_udata; udata_size := input_udata_size; lcpl_id := input_lcpl_id; lapl_id := input_lapl_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5L.c:690](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5L.c#L690) · [H5Lpublic.h:1173](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L1173)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_9a0885579b89c095).

- [`document\hdf5\H5Ldelete`](../../docs/core_catalog/bindings/document.lm2#L43940)

  H5Ldelete() removes the link specified by `name` from the location loc_id.

  **Результат:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Ldelete(loc_id := input_loc_id; name := input_name; lapl_id := input_lapl_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5L.c:806](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5L.c#L806) · [H5Lpublic.h:373](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L373)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_69ae61df8f3941d4).

- [`document\hdf5\H5Ldelete_async`](../../docs/core_catalog/bindings/document.lm2#L49840)

  ------------------------------------------------------------------------- Function: H5Ldelete_async

  **Результат:** Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Ldelete_async(app_file := input_app_file; app_func := input_app_func; app_line := input_app_line; loc_id := input_loc_id; name := input_name; lapl_id := input_lapl_id; es_id := input_es_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5L.c:835](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5L.c#L835) · [H5Lpublic.h:416](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L416)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_99a79fc249956b7f).

- [`document\hdf5\H5Ldelete_by_idx`](../../docs/core_catalog/bindings/document.lm2#L44209)

  H5Ldelete_by_idx() removes the \Emph{n}-th link in a group according to the specified order, `order`, in the specified index, index.

  **Результат:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Ldelete_by_idx(loc_id := input_loc_id; group_name := input_group_name; idx_type := input_idx_type; order := input_order; n := input_n; lapl_id := input_lapl_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5L.c:923](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5L.c#L923) · [H5Lpublic.h:421](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L421)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_253bec5f064a7e8a).

- [`document\hdf5\H5Ldelete_by_idx_async`](../../docs/core_catalog/bindings/document.lm2#L49709)

  ------------------------------------------------------------------------- Function: H5Ldelete_by_idx_async

  **Результат:** Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Ldelete_by_idx_async(app_file := input_app_file; app_func := input_app_func; app_line := input_app_line; loc_id := input_loc_id; group_name := input_group_name; idx_type := input_idx_type; order := input_order; n := input_n; lapl_id := input_lapl_id; es_id := input_es_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5L.c:955](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5L.c#L955) · [H5Lpublic.h:455](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L455)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_7e1bcd82fcdcad57).

- [`document\hdf5\H5Lexists`](../../docs/core_catalog/bindings/document.lm2#L43957)

  H5Lexists() allows an application to determine whether the link \p name exists in the location specified by `loc_id.` The link may be of any type; only the presence of a link with that name is checked.

  **Результат:** \herr_t

  Success:    true/false/FAIL

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Lexists(loc_id := input_loc_id; name := input_name; lapl_id := input_lapl_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5L.c:1163](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5L.c#L1163) · [H5Lpublic.h:574](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L574)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_1c2b9b326d383d50).

- [`document\hdf5\H5Lexists_async`](../../docs/core_catalog/bindings/document.lm2#L50573)

  -------------------------------------------------------------------------- Function: H5Lexists_async

  **Результат:** Success:    true/false/FAIL

  --------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Lexists_async(app_file := input_app_file; app_func := input_app_func; app_line := input_app_line; loc_id := input_loc_id; name := input_name; exists := input_exists; lapl_id := input_lapl_id; es_id := input_es_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5L.c:1192](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5L.c#L1192) · [H5Lpublic.h:666](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L666)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_ce345af8508bb865).

- [`document\hdf5\H5Lget_info1`](../../docs/core_catalog/bindings/document.lm2#L42121)

  H5Lget_info1() returns information about the specified link through the `linfo` argument.

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Lget_info1(loc_id := input_loc_id; name := input_name; linfo := input_linfo; lapl_id := input_lapl_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Lpublic.h:1476](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L1476) · [H5Lpublic.h:1553](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L1553)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_64fc051e3205664f).

- [`document\hdf5\H5Lget_info2`](../../docs/core_catalog/bindings/document.lm2#L43282)

  H5Lget_info2() returns information about the specified link through the `linfo` argument.

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Lget_info2(loc_id := input_loc_id; name := input_name; linfo := input_linfo; lapl_id := input_lapl_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Lpublic.h:671](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L671) · [H5Lpublic.h:739](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L739)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_d3e2bb04fe89a573).

- [`document\hdf5\H5Lget_info_by_idx1`](../../docs/core_catalog/bindings/document.lm2#L42596)

  H5Lget_info_by_idx1() returns the metadata for a link in a group according to a specified field or index and a specified order.

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Lget_info_by_idx1(loc_id := input_loc_id; group_name := input_group_name; idx_type := input_idx_type; order := input_order; n := input_n; linfo := input_linfo; lapl_id := input_lapl_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Lpublic.h:1554](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L1554) · [H5Lpublic.h:1612](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L1612)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_2e123d6e081e81cf).

- [`document\hdf5\H5Lget_info_by_idx2`](../../docs/core_catalog/bindings/document.lm2#L43045)

  H5Lget_info_by_idx2() returns the metadata for a link in a group according to a specified field or index and a specified order. The link for which information is to be returned is specified by \p idx_type, `order`, and `n` as follows:

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Lget_info_by_idx2(loc_id := input_loc_id; group_name := input_group_name; idx_type := input_idx_type; order := input_order; n := input_n; linfo := input_linfo; lapl_id := input_lapl_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Lpublic.h:740](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L740) · [H5Lpublic.h:791](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L791)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_8c748d0faaa290de).

- [`document\hdf5\H5Lget_name_by_idx`](../../docs/core_catalog/bindings/document.lm2#L43096)

  H5Lget_name_by_idx() retrieves the name of the \Emph{n}-th link in a group, according to the specified order, `order`, within a specified field or index, `idx_type.`

  **Результат:** Returns the size of the link name if successful; otherwise returns a
  negative value.

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Lget_name_by_idx(loc_id := input_loc_id; group_name := input_group_name; idx_type := input_idx_type; order := input_order; n := input_n; name := input_name; size := input_size; lapl_id := input_lapl_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Lpublic.h:793](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L793) · [H5Lpublic.h:841](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L841)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_9ce6a36ad0305f85).

- [`document\hdf5\H5Lget_val`](../../docs/core_catalog/bindings/document.lm2#L44721)

  H5Lget_val() returns the value of link `name.` For symbolic links, this is the path to which the link points, including the null terminator. For external and user-defined links, it is the link buffer.

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Lget_val(loc_id := input_loc_id; name := input_name; buf := input_buf; size := input_size; lapl_id := input_lapl_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Lpublic.h:462](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L462) · [H5Lpublic.h:515](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L515)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_10a142a85c9fcb6b).

- [`document\hdf5\H5Lget_val_by_idx`](../../docs/core_catalog/bindings/document.lm2#L43646)

  H5Lget_val_by_idx() retrieves the value of the \Emph{n}-th link in a group, according to the specified order, `order`, within an index, `index.`

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Lget_val_by_idx(loc_id := input_loc_id; group_name := input_group_name; idx_type := input_idx_type; order := input_order; n := input_n; buf := input_buf; size := input_size; lapl_id := input_lapl_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Lpublic.h:516](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L516) · [H5Lpublic.h:571](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L571)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_9bf18b32bad06ab3).

- [`document\hdf5\H5Lis_registered`](../../docs/core_catalog/bindings/document.lm2#L36234)

  H5Lis_registered() tests whether a user-defined link class is currently registered, either by the HDF5 library or by the user through the use of H5Lregister().

  **Результат:** \htri_t

  true if the link class has been registered
  false if it is unregistered
  FAIL on error (if the class is not a valid UD class ID)

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Lis_registered(id := input_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5L.c:1430](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5L.c#L1430) · [H5Lpublic.h:1220](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L1220)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_db7806935c35e4b2).

- [`document\hdf5\H5Literate1`](../../docs/core_catalog/bindings/document.lm2#L39869)

  \op_data H5Literate1() iterates through the links in a file or group, `group_id`, in the order of the specified index, `idx_type`, using a user-defined callback routine op. H5Literate1() does not recursively follow links into subgroups of the specified group.

  **Результат:** \success{The return value of the first operator that returns
  non-zero, or zero if all members were processed with no
  operator returning non-zero.}
  \failure{Negative if an error occurs in the library, or the negative
  value returned by one of the operators.}

  Success:    The return value of the first operator that
  returns non-zero, or zero if all members were
  processed with no operator returning non-zero.

  Failure:    Negative if something goes wrong within the
  library, or the negative value returned by one
  of the operators.

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Literate1(grp_id := input_grp_id; idx_type := input_idx_type; order := input_order; idx := input_idx; op := input_op; op_data := input_op_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Ldeprec.c:119](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ldeprec.c#L119) · [H5Lpublic.h:1615](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L1615)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_5399d02eef560e70).

- [`document\hdf5\H5Literate2`](../../docs/core_catalog/bindings/document.lm2#L39898)

  \op_data H5Literate2() iterates through the links in a file or group, `group_id`, in the order of the specified index, `idx_type`, using a user-defined callback routine op. H5Literate2() does not recursively follow links into subgroups of the specified group.

  **Результат:** \success{The return value of the first operator that returns
  non-zero, or zero if all members were processed with no
  operator returning non-zero.}
  \failure{Negative if an error occurs in the library, or the negative
  value returned by one of the operators.}

  Success:    The return value of the first operator that
  returns non-zero, or zero if all members were
  processed with no operator returning non-zero.

  Failure:    Negative if something goes wrong within the
  library, or the negative value returned by one
  of the operators.

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Literate2(grp_id := input_grp_id; idx_type := input_idx_type; order := input_order; idx := input_idx; op := input_op; op_data := input_op_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5L.c:1595](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5L.c#L1595) · [H5Lpublic.h:844](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L844)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_b01970fa83e27a47).

- [`document\hdf5\H5Literate_async`](../../docs/core_catalog/bindings/document.lm2#L49994)

  ------------------------------------------------------------------------- Function: H5Literate_async

  **Результат:** Success:    The return value of the first operator that
  returns non-zero, or zero if all members were
  processed with no operator returning non-zero.

  Failure:    Negative if something goes wrong within the
  library, or the negative value returned by one
  of the operators.

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Literate_async(app_file := input_app_file; app_func := input_app_func; app_line := input_app_line; group_id := input_group_id; idx_type := input_idx_type; order := input_order; idx_p := input_idx_p; op := input_op; op_data := input_op_data; es_id := input_es_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5L.c:1629](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5L.c#L1629) · [H5Lpublic.h:926](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L926)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_511a62db952c38f4).

- [`document\hdf5\H5Literate_by_name1`](../../docs/core_catalog/bindings/document.lm2#L43712)

  \op_data \lapl_id

  **Результат:** \success{The return value of the first operator that returns
  non-zero, or zero if all members were processed with no
  operator returning non-zero.}
  \failure{Negative if an error occurs in the library, or the negative
  value returned by one of the operators.}

  Success:    The return value of the first operator that
  returns non-zero, or zero if all members were
  processed with no operator returning non-zero.

  Failure:    Negative if something goes wrong within the
  library, or the negative value returned by one
  of the operators.

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Literate_by_name1(loc_id := input_loc_id; group_name := input_group_name; idx_type := input_idx_type; order := input_order; idx := input_idx; op := input_op; op_data := input_op_data; lapl_id := input_lapl_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Ldeprec.c:202](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ldeprec.c#L202) · [H5Lpublic.h:1689](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L1689)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_24e159476e92df86).

- [`document\hdf5\H5Literate_by_name2`](../../docs/core_catalog/bindings/document.lm2#L42462)

  \op_data \lapl_id H5Literate_by_name2() iterates through the links in a group specified by `loc_id` and `group_name`, in the order of the specified index, `idx_type`, using a user-defined callback routine op. H5Literate_by_name2() does not recursively follow links into subgroups of the specified group.

  **Результат:** \success{The return value of the first operator that returns
  non-zero, or zero if all members were processed with no
  operator returning non-zero.}
  \failure{Negative if an error occurs in the library, or the negative
  value returned by one of the operators.}

  Success:    The return value of the first operator that
  returns non-zero, or zero if all members were
  processed with no operator returning non-zero.

  Failure:    Negative if something goes wrong within the
  library, or the negative value returned by one
  of the operators.

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Literate_by_name2(loc_id := input_loc_id; group_name := input_group_name; idx_type := input_idx_type; order := input_order; idx := input_idx; op := input_op; op_data := input_op_data; lapl_id := input_lapl_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5L.c:1678](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5L.c#L1678) · [H5Lpublic.h:933](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L933)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_68877df5c3ebe8aa).

- [`document\hdf5\H5Lmove`](../../docs/core_catalog/bindings/document.lm2#L42019)

  H5Lmove() moves a link within an HDF5 file. The original link, src_name, is removed from `src_loc` and the new link, dst_name, is inserted at dst_loc. This change is accomplished as an atomic operation.

  **Результат:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Lmove(src_loc := input_src_loc; src_name := input_src_name; dst_loc := input_dst_loc; dst_name := input_dst_name; lcpl_id := input_lcpl_id; lapl_id := input_lapl_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5L.c:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5L.c#L75) · [H5Lpublic.h:111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L111)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_623d52c2e35f12c8).

- [`document\hdf5\H5Lregister`](../../docs/core_catalog/bindings/document.lm2#L38041)

  H5Lregister() registers a class of user-defined links, or changes the behavior of an existing class.

  **Результат:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Пример из документации:**

  ```c
           H5L_TYPE_COMPLEX_A = 73
  ```

  Example included in the pinned source documentation; not executed here.

  Источник: [H5L.c:1342](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5L.c#L1342) · [H5Ldevelop.h:118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ldevelop.h#L118)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_84071a3991ca5ddb).

- [`document\hdf5\H5Lunpack_elink_val`](../../docs/core_catalog/bindings/document.lm2#L51465)

  H5Lunpack_elink_val() decodes the external link information returned by H5Lget_val() in the `ext_linkval` buffer.

  **Результат:** \herr_t

  Non-negative on success/ Negative on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Lunpack_elink_val(ext_linkval := input_ext_linkval; link_size := input_link_size; flags := input_flags; filename := input_filename; obj_path := input_obj_path)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5L.c:1909](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5L.c#L1909) · [H5Lpublic.h:1242](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L1242)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_944358771bd84cf9).

- [`document\hdf5\H5Lunregister`](../../docs/core_catalog/bindings/document.lm2#L36221)

  H5Lunregister() unregisters a class of user-defined links, preventing them from being traversed, queried, moved, etc.

  **Результат:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Lunregister(id := input_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5L.c:1399](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5L.c#L1399) · [H5Ldevelop.h:273](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ldevelop.h#L273)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_ca89e88663c4c2fe).

- [`document\hdf5\H5Lvisit1`](../../docs/core_catalog/bindings/document.lm2#L39705)

  \op_data

  **Результат:** \success{The return value of the first operator that returns
  non-zero, or zero if all members were processed with no
  operator returning non-zero.}
  \failure{Negative if an error occurs in the library, or the negative
  value returned by one of the operators.}

  Success:    The return value of the first operator that
  returns non-zero, or zero if all members were
  processed with no operator returning non-zero.

  Failure:    Negative if something goes wrong within the
  library, or the negative value returned by one
  of the operators.

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Lvisit1(grp_id := input_grp_id; idx_type := input_idx_type; order := input_order; op := input_op; op_data := input_op_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Ldeprec.c:466](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ldeprec.c#L466) · [H5Lpublic.h:1765](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L1765)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_be13dfbe4d30ffb4).

- [`document\hdf5\H5Lvisit2`](../../docs/core_catalog/bindings/document.lm2#L39732)

  \op_data H5Lvisit2() is a recursive iteration function to visit all links in and below a group in an HDF5 file, thus providing a mechanism for an application to perform a common set of operations across all of those links or a dynamically selected subset. For non-recursive iteration across the members of a group, see H5Literate2().

  **Результат:** \success{The return value of the first operator that returns
  non-zero, or zero if all members were processed with no
  operator returning non-zero.}
  \failure{Negative if an error occurs in the library, or the negative
  value returned by one of the operators.}

  Success:    The return value of the first operator that
  returns non-zero, or zero if all members were
  processed with no operator returning non-zero.

  Failure:    Negative if something goes wrong within the
  library, or the negative value returned by one
  of the operators.

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Lvisit2(grp_id := input_grp_id; idx_type := input_idx_type; order := input_order; op := input_op; op_data := input_op_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5L.c:1753](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5L.c#L1753) · [H5Lpublic.h:1002](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L1002)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_7cefee2c8796f81e).

- [`document\hdf5\H5Lvisit_by_name1`](../../docs/core_catalog/bindings/document.lm2#L44495)

  \op_data \lapl_id

  **Результат:** \success{The return value of the first operator that returns
  non-zero, or zero if all members were processed with no
  operator returning non-zero.}
  \failure{Negative if an error occurs in the library, or the negative
  value returned by one of the operators.}

  Success:    The return value of the first operator that
  returns non-zero, or zero if all members were
  processed with no operator returning non-zero.

  Failure:    Negative if something goes wrong within the
  library, or the negative value returned by one
  of the operators.

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Lvisit_by_name1(loc_id := input_loc_id; group_name := input_group_name; idx_type := input_idx_type; order := input_order; op := input_op; op_data := input_op_data; lapl_id := input_lapl_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Ldeprec.c:555](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ldeprec.c#L555) · [H5Lpublic.h:1855](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L1855)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_5126d8ade20a5436).

- [`document\hdf5\H5Lvisit_by_name2`](../../docs/core_catalog/bindings/document.lm2#L44600)

  \op_data \lapl_id

  **Результат:** \herr_t

  Success:    The return value of the first operator that
  returns non-zero, or zero if all members were
  processed with no operator returning non-zero.

  Failure:    Negative if something goes wrong within the
  library, or the negative value returned by one
  of the operators.

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Lvisit_by_name2(loc_id := input_loc_id; group_name := input_group_name; idx_type := input_idx_type; order := input_order; op := input_op; op_data := input_op_data; lapl_id := input_lapl_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5L.c:1827](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5L.c#L1827) · [H5Lpublic.h:1087](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L1087)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_18ef63573bac9a4a).

### Сведения и операции над объектами

| Аргументы | Назначение и использование |
| --- | --- |
| `loc_id`, `obj_id`, `object_id` | Идентификатор открытого объекта HDF5. Loc_id задаёт объект, относительно которого разрешается имя; остальные идентификаторы выбирают файл, dataset, атрибут или группу напрямую. |
| `name`, `group_name`, `obj_name`, `src_name`, `dst_name`, `new_name` | Имя объекта/атрибута или путь; src/dst и old/new различают исходное и новое имя. Имя задаётся относительно соответствующего loc_id. |
| `lapl_id`, `lcpl_id` | Property lists для создания, доступа и передачи данных. Передают список класса, который указан данным аргументом: например fapl — доступ к файлу, dxpl — передача dataset. |
| `op_data` | Callback обхода/преобразования и передаваемое ему пользовательское состояние. Callback получает сведения о текущем объекте по своему контракту. |
| `fields`, `oinfo`, `idx_type`, `order`, `n`, `bufsize` | Вид индекса, порядок обхода и позиция n выбирают объект. Структура info или буфер заданной ёмкости получает его метаданные/имя; fields выбирает состав сведений. |

- [`document\hdf5\H5Oare_mdc_flushes_disabled`](../../docs/core_catalog/bindings/document.lm2#L46537)

  ------------------------------------------------------------------------- H5Oare_mdc_flushes_disabled() determines if an HDF5 object (dataset, group, committed datatype) has had flushes of metadata entries disabled.

  **Результат:** `are_disabled` will be set to `1` if an object has had flushes disabled
  and `0` if it has not had flushes disabled.
  \herr_t

  Success:    Non-negative
  Failure:    Negative

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Oare_mdc_flushes_disabled(object_id := input_object_id; are_disabled := input_are_disabled)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5O.c:2152](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5O.c#L2152) · [H5Opublic.h:1540](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L1540)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_08462fdad1a7b0ec).

- [`document\hdf5\H5Oclose`](../../docs/core_catalog/bindings/document.lm2#L37150)

  ------------------------------------------------------------------------- Function: H5Oclose

  **Результат:** SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Oclose(object_id := input_object_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5O.c:1895](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5O.c#L1895) · [H5Opublic.h:1360](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L1360)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_fbfd165df4c4c5b8).

- [`document\hdf5\H5Oclose_async`](../../docs/core_catalog/bindings/document.lm2#L51086)

  ------------------------------------------------------------------------- Function: H5Oclose_async

  **Результат:** SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Oclose_async(app_file := input_app_file; app_func := input_app_func; app_line := input_app_line; object_id := input_object_id; es_id := input_es_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5O.c:1927](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5O.c#L1927) · [H5Opublic.h:1367](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L1367)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_8fd2614a95850358).

- [`document\hdf5\H5Ocopy`](../../docs/core_catalog/bindings/document.lm2#L41982)

  ------------------------------------------------------------------------- H5Ocopy() copies the group, dataset or committed datatype specified by `src_name` from the file or group specified by src_loc_id to the destination location `dst_loc_id.`

  **Результат:** \herr_t

  SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Ocopy(src_loc_id := input_src_loc_id; src_name := input_src_name; dst_loc_id := input_dst_loc_id; dst_name := input_dst_name; ocpypl_id := input_ocpypl_id; lcpl_id := input_lcpl_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5O.c:452](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5O.c#L452) · [H5Opublic.h:853](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L853)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_ef43d33d729d0710).

- [`document\hdf5\H5Ocopy_async`](../../docs/core_catalog/bindings/document.lm2#L50783)

  ------------------------------------------------------------------------- Function: H5Ocopy_async

  **Результат:** SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Ocopy_async(app_file := input_app_file; app_func := input_app_func; app_line := input_app_line; src_loc_id := input_src_loc_id; src_name := input_src_name; dst_loc_id := input_dst_loc_id; dst_name := input_dst_name; ocpypl_id := input_ocpypl_id; lcpl_id := input_lcpl_id; es_id := input_es_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5O.c:542](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5O.c#L542) · [H5Opublic.h:950](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L950)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_1232e2e5aeb30201).

- [`document\hdf5\H5Odecr_refcount`](../../docs/core_catalog/bindings/document.lm2#L37158)

  ------------------------------------------------------------------------- Function: H5Odecr_refcount

  **Результат:** Success:	Non-negative
  Failure:	Negative

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Odecr_refcount(object_id := input_object_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5O.c:936](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5O.c#L936) · [H5Opublic.h:851](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L851)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_cac2dd5d7b073388).

- [`document\hdf5\H5Odisable_mdc_flushes`](../../docs/core_catalog/bindings/document.lm2#L37169)

  ------------------------------------------------------------------------- H5Odisable_mdc_flushes(), H5Oenable_mdc_flushes() and associated flush functions can be used to control the flushing of entries from a file's metadata cache.

  **Результат:** \herr_t

  Success:    Non-negative
  Failure:    Negative

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Odisable_mdc_flushes(object_id := input_object_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5O.c:2010](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5O.c#L2010) · [H5Opublic.h:1456](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L1456)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_7c3bfe7818211158).

- [`document\hdf5\H5Oenable_mdc_flushes`](../../docs/core_catalog/bindings/document.lm2#L37180)

  ------------------------------------------------------------------------- H5Oenable_mdc_flushes(), H5Odisable_mdc_flushes() and associated flush functions can be used to control the flushing of entries from a file's metadata cache.

  **Результат:** \herr_t

  Success:    Non-negative
  Failure:    Negative

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Oenable_mdc_flushes(object_id := input_object_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5O.c:2080](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5O.c#L2080) · [H5Opublic.h:1499](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L1499)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_edc88602ee9883b8).

- [`document\hdf5\H5Oexists_by_name`](../../docs/core_catalog/bindings/document.lm2#L43972)

  ------------------------------------------------------------------------- H5Oexists_by_name() allows an application to determine whether the link `name` in the group or file specified with `loc_id` resolves to an HDF5 object to open or if the link dangles. The link may be of any type, but hard links will always resolve to objects and do not need to be verified.

  **Результат:** Returns a positive value if the object pointed to by
  the `loc_id` and `name` combination exists.
  Returns 0 if the object pointed to by
  the `loc_id` and `name` combination does not exist.
  Returns a negative value when the function fails.

  Success:    true/false
  Failure:    FAIL

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Oexists_by_name(loc_id := input_loc_id; name := input_name; lapl_id := input_lapl_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5O.c:988](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5O.c#L988) · [H5Opublic.h:379](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L379)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_a3b340ab16c5b472).

- [`document\hdf5\H5Oflush`](../../docs/core_catalog/bindings/document.lm2#L37127)

  ------------------------------------------------------------------------- Function: H5Oflush

  **Результат:** Non-negative on success, negative on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Oflush(obj_id := input_obj_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5O.c:622](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5O.c#L622) · [H5Opublic.h:1407](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L1407)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_83f00433a10bca4a).

- [`document\hdf5\H5Oflush_async`](../../docs/core_catalog/bindings/document.lm2#L51067)

  ------------------------------------------------------------------------- Function: H5Oflush_async

  **Результат:** SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Oflush_async(app_file := input_app_file; app_func := input_app_func; app_line := input_app_line; obj_id := input_obj_id; es_id := input_es_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5O.c:646](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5O.c#L646) · [H5Opublic.h:1414](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L1414)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_9a9d2d789b418c14).

- [`document\hdf5\H5Oget_comment`](../../docs/core_catalog/bindings/document.lm2#L47234)

  ------------------------------------------------------------------------- H5Oget_comment() retrieves the comment for the specified object in the buffer `comment.`

  **Результат:** Upon success, returns the number of characters in the
  comment, not including the `NULL` terminator, or zero (`0`) if
  the object has no comment. The value returned may be larger
  than `bufsize.` Otherwise returns a negative value.

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Oget_comment(obj_id := input_obj_id; comment := input_comment; bufsize := input_bufsize)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Opublic.h:1043](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L1043) · [H5Opublic.h:1081](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L1081)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_0815762e743e7333).

- [`document\hdf5\H5Oget_comment_by_name`](../../docs/core_catalog/bindings/document.lm2#L41842)

  ------------------------------------------------------------------------- H5Oget_comment_by_name() retrieves the comment for an object in the buffer `comment.`

  **Результат:** Upon success, returns the number of characters in the comment,
  not including the `NULL` terminator, or zero (`0`) if the object
  has no comment. The value returned may be larger than `bufsize.`
  Otherwise returns a negative value.

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Oget_comment_by_name(loc_id := input_loc_id; name := input_name; comment := input_comment; bufsize := input_bufsize; lapl_id := input_lapl_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Opublic.h:1083](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L1083) · [H5Opublic.h:1133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L1133)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_12861e848a603282).

- [`document\hdf5\H5Oget_info1`](../../docs/core_catalog/bindings/document.lm2#L46241)

  ------------------------------------------------------------------------- H5Oget_info1() specifies an object by its identifier, `loc_id` , and retrieves the metadata describing that object in `oinfo.`

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Oget_info1(loc_id := input_loc_id; oinfo := input_oinfo)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Opublic.h:1825](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L1825) · [H5Opublic.h:1869](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L1869)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_c9a13f51b0d192b4).

- [`document\hdf5\H5Oget_info2`](../../docs/core_catalog/bindings/document.lm2#L46259)

  ------------------------------------------------------------------------- H5Oget_info2() specifies an object by its identifier, `loc_id` , and retrieves the metadata describing that object in `oinfo` , an H5O_info1_t `struct.` This `struct` type is described in H5Oget_info1().

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Oget_info2(loc_id := input_loc_id; oinfo := input_oinfo; fields := input_fields)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Opublic.h:1955](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L1955) · [H5Opublic.h:1995](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L1995)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_b5988cd436d6e301).

- [`document\hdf5\H5Oget_info3`](../../docs/core_catalog/bindings/document.lm2#L46276)

  ------------------------------------------------------------------------- H5Oget_info3() specifies an object by its identifier, `loc_id` , and retrieves the metadata describing that object in `oinfo.`

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Oget_info3(loc_id := input_loc_id; oinfo := input_oinfo; fields := input_fields)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Opublic.h:472](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L472) · [H5Opublic.h:513](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L513)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_3d94c463d9bbb77c).

- [`document\hdf5\H5Oget_info_by_idx1`](../../docs/core_catalog/bindings/document.lm2#L44466)

  -------------------------------------------------------------------------

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Oget_info_by_idx1(loc_id := input_loc_id; group_name := input_group_name; idx_type := input_idx_type; order := input_order; n := input_n; oinfo := input_oinfo; lapl_id := input_lapl_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Opublic.h:1910](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L1910) · [H5Opublic.h:1952](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L1952)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_9b6e86efbae1a570).

- [`document\hdf5\H5Oget_info_by_idx2`](../../docs/core_catalog/bindings/document.lm2#L44106)

  -------------------------------------------------------------------------

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Oget_info_by_idx2(loc_id := input_loc_id; group_name := input_group_name; idx_type := input_idx_type; order := input_order; n := input_n; oinfo := input_oinfo; fields := input_fields; lapl_id := input_lapl_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Opublic.h:2037](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L2037) · [H5Opublic.h:2083](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L2083)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_125c821ecda578eb).

- [`document\hdf5\H5Oget_info_by_idx3`](../../docs/core_catalog/bindings/document.lm2#L42700)

  -------------------------------------------------------------------------

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Oget_info_by_idx3(loc_id := input_loc_id; group_name := input_group_name; idx_type := input_idx_type; order := input_order; n := input_n; oinfo := input_oinfo; fields := input_fields; lapl_id := input_lapl_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Opublic.h:566](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L566) · [H5Opublic.h:609](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L609)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_cf8a053a0b36357c).

- [`document\hdf5\H5Oget_info_by_name1`](../../docs/core_catalog/bindings/document.lm2#L44620)

  ------------------------------------------------------------------------- H5Oget_info_by_name1() specifies an object's location and name, `loc_id` and `name`, respectively, and retrieves the metadata describing that object in `oinfo`, an H5O_info1_t `struct.`

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Oget_info_by_name1(loc_id := input_loc_id; name := input_name; oinfo := input_oinfo; lapl_id := input_lapl_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Opublic.h:1871](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L1871) · [H5Opublic.h:1908](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L1908)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_1847d993ceb21a99).

- [`document\hdf5\H5Oget_info_by_name2`](../../docs/core_catalog/bindings/document.lm2#L44326)

  ------------------------------------------------------------------------- H5Oget_info_by_name2() specifies an object's location and name, `loc_id` and name, respectively, and retrieves the metadata describing that object in `oinfo`, an H5O_info1_t `struct.`

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Oget_info_by_name2(loc_id := input_loc_id; name := input_name; oinfo := input_oinfo; fields := input_fields; lapl_id := input_lapl_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Opublic.h:1997](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L1997) · [H5Opublic.h:2034](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L2034)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_fe8e5af23855db88).

- [`document\hdf5\H5Oget_info_by_name3`](../../docs/core_catalog/bindings/document.lm2#L43565)

  ------------------------------------------------------------------------- H5Oget_info_by_name3() specifies an object's location and name, loc_id and `name`, respectively, and retrieves the metadata describing that object in `oinfo`, an H5O_info2_t struct.

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Oget_info_by_name3(loc_id := input_loc_id; name := input_name; oinfo := input_oinfo; fields := input_fields; lapl_id := input_lapl_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Opublic.h:515](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L515) · [H5Opublic.h:550](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L550)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_f52c6e782c20e662).

- [`document\hdf5\H5Oget_info_by_name_async`](../../docs/core_catalog/bindings/document.lm2#L49961)

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Oget_info_by_name_async(app_file := input_app_file; app_func := input_app_func; app_line := input_app_line; loc_id := input_loc_id; name := input_name; oinfo := input_oinfo; fields := input_fields; lapl_id := input_lapl_id; es_id := input_es_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Opublic.h:558](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L558)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_bacc3378e0e24800).

- [`document\hdf5\H5Oget_native_info`](../../docs/core_catalog/bindings/document.lm2#L46310)

  ------------------------------------------------------------------------- H5Oget_native_info() retrieves the native file format information for an object specified by `loc_id.`

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Oget_native_info(loc_id := input_loc_id; oinfo := input_oinfo; fields := input_fields)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Opublic.h:613](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L613) · [H5Opublic.h:641](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L641)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_457fc4ac49df69fe).

- [`document\hdf5\H5Oget_native_info_by_idx`](../../docs/core_catalog/bindings/document.lm2#L43264)

  -------------------------------------------------------------------------

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Oget_native_info_by_idx(loc_id := input_loc_id; group_name := input_group_name; idx_type := input_idx_type; order := input_order; n := input_n; oinfo := input_oinfo; fields := input_fields; lapl_id := input_lapl_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Opublic.h:676](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L676) · [H5Opublic.h:710](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L710)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_a52864e69c845ef2).

- [`document\hdf5\H5Oget_native_info_by_name`](../../docs/core_catalog/bindings/document.lm2#L43346)

  ------------------------------------------------------------------------- H5Oget_native_info_by_name() retrieves the native file format information for an object specified by `loc_id` and the name \p name.

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Oget_native_info_by_name(loc_id := input_loc_id; name := input_name; oinfo := input_oinfo; fields := input_fields; lapl_id := input_lapl_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Opublic.h:643](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L643) · [H5Opublic.h:673](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L673)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_e25029acc1a6d278).

- [`document\hdf5\H5Oincr_refcount`](../../docs/core_catalog/bindings/document.lm2#L37188)

  ------------------------------------------------------------------------- Function: H5Oincr_refcount

  **Результат:** Success:	Non-negative
  Failure:	Negative

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Oincr_refcount(object_id := input_object_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5O.c:884](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5O.c#L884) · [H5Opublic.h:816](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L816)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_5b1ce120d7ea4f8e).

- [`document\hdf5\H5Olink`](../../docs/core_catalog/bindings/document.lm2#L40468)

  ------------------------------------------------------------------------- H5Olink() creates a new hard link to an object in an HDF5 file. new_loc_id and \p `new_link_name` specify the location and name of the new link, while `object_id` identifies the object that the link points to.

  **Результат:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Пример из документации:**

  ```c

       // Creates a link creation property list (LCPL).
       hid_t lcpl_id = H5Pcreate(H5P_LINK_CREATE);

       // Sets "create missing intermediate groups" property in that LCPL.
       int status = H5Pset_create_intermediate_group(lcpl_id, true);

       // Creates a group without linking it into the file structure.
       hid_t gid  = H5Gcreate_anon(file_id, H5P_DEFAULT, H5P_DEFAULT);

       // Links group into file structure.
       status = H5Olink(gid, file_id, "/A/B01/C", lcpl_id, H5P_DEFAULT);

  ```

  Example included in the pinned source documentation; not executed here.

  Источник: [H5O.c:786](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5O.c#L786) · [H5Opublic.h:714](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L714)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_89b3bdb19e326fab).

- [`document\hdf5\H5Oopen`](../../docs/core_catalog/bindings/document.lm2#L43924)

  ------------------------------------------------------------------------- H5Oopen() opens a group, dataset, or committed (named) datatype specified by a location, `loc_id`, and a path name, `name`, in an HDF5 file.

  **Результат:** \hid_ti{object}

  Success:    An open object identifier

  Failure:    H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Oopen(loc_id := input_loc_id; name := input_name; lapl_id := input_lapl_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5O.c:129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5O.c#L129) · [H5Opublic.h:234](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L234)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_b49676ff35e602c7).

- [`document\hdf5\H5Oopen_async`](../../docs/core_catalog/bindings/document.lm2#L49864)

  ------------------------------------------------------------------------- Function: H5Oopen_async

  **Результат:** Success:    An open object identifier
  Failure:    H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Oopen_async(app_file := input_app_file; app_func := input_app_func; app_line := input_app_line; loc_id := input_loc_id; name := input_name; lapl_id := input_lapl_id; es_id := input_es_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5O.c:164](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5O.c#L164) · [H5Opublic.h:283](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L283)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_4476a9829db0f5c7).

- [`document\hdf5\H5Oopen_by_addr`](../../docs/core_catalog/bindings/document.lm2#L40212)

  ------------------------------------------------------------------------- H5Oopen_by_addr() opens a group, dataset, or committed (named) datatype using its address within an HDF5 file, `addr.` The resulting opened object is identical to an object opened with H5Oopen() and should be closed with H5Oclose() or an object-type-specific closing function (such as H5Gclose()) when no longer needed.

  **Результат:** \hid_ti{object}

  Success:	An open object identifier
  Failure:	H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Oopen_by_addr(loc_id := input_loc_id; addr := input_addr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Odeprec.c:316](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Odeprec.c#L316) · [H5Opublic.h:1774](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L1774)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_3b1bf348a5dee933).

- [`document\hdf5\H5Oopen_by_idx`](../../docs/core_catalog/bindings/document.lm2#L44186)

  -------------------------------------------------------------------------

  **Результат:** \hid_ti{object}

  Success:	An open object identifier
  Failure:	H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Oopen_by_idx(loc_id := input_loc_id; group_name := input_group_name; idx_type := input_idx_type; order := input_order; n := input_n; lapl_id := input_lapl_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5O.c:252](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5O.c#L252) · [H5Opublic.h:308](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L308)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_af2b16373e91b905).

- [`document\hdf5\H5Oopen_by_idx_async`](../../docs/core_catalog/bindings/document.lm2#L49739)

  ------------------------------------------------------------------------- Function: H5Oopen_by_idx_async

  **Результат:** Success:    An open object identifier
  Failure:    H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Oopen_by_idx_async(app_file := input_app_file; app_func := input_app_func; app_line := input_app_line; loc_id := input_loc_id; group_name := input_group_name; idx_type := input_idx_type; order := input_order; n := input_n; lapl_id := input_lapl_id; es_id := input_es_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5O.c:289](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5O.c#L289) · [H5Opublic.h:371](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L371)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_91617250828870a8).

- [`document\hdf5\H5Oopen_by_token`](../../docs/core_catalog/bindings/document.lm2#L39119)

  ------------------------------------------------------------------------- H5Oopen_by_token() opens an object specified by the object identifier, `loc_id` and object token, `token.`

  **Результат:** \hid_ti{object}

  Success:    An open object identifier
  Failure:    H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Oopen_by_token(loc_id := input_loc_id; token := input_token)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5O.c:335](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5O.c#L335) · [H5Opublic.h:289](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L289)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_88d47aa921d34aee).

- [`document\hdf5\H5Orefresh`](../../docs/core_catalog/bindings/document.lm2#L37200)

  ------------------------------------------------------------------------- Function: H5Orefresh

  **Результат:** Non-negative on success, negative on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Orefresh(oid := input_oid)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5O.c:723](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5O.c#L723) · [H5Opublic.h:1443](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L1443)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_8c7dfc68ec594289).

- [`document\hdf5\H5Orefresh_async`](../../docs/core_catalog/bindings/document.lm2#L51105)

  ------------------------------------------------------------------------- Function: H5Orefresh_async

  **Результат:** SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Orefresh_async(app_file := input_app_file; app_func := input_app_func; app_line := input_app_line; oid := input_oid; es_id := input_es_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5O.c:747](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5O.c#L747) · [H5Opublic.h:1450](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L1450)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_801f3410be3e948d).

- [`document\hdf5\H5Oset_comment`](../../docs/core_catalog/bindings/document.lm2#L41700)

  ------------------------------------------------------------------------- H5Oset_comment() sets the comment for the specified object to the contents of `comment.` Any previously existing comment is overwritten.

  **Результат:** \herr_t

  SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Oset_comment(obj_id := input_obj_id; comment := input_comment)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5O.c:1450](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5O.c#L1450) · [H5Opublic.h:958](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L958)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_1aa524728fdec25b).

- [`document\hdf5\H5Oset_comment_by_name`](../../docs/core_catalog/bindings/document.lm2#L43365)

  ------------------------------------------------------------------------- H5Oset_comment_by_name() sets the comment for the specified object to the contents of `comment.` Any previously existing comment is overwritten.

  **Результат:** \herr_t

  SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Oset_comment_by_name(loc_id := input_loc_id; name := input_name; comment := input_comment; lapl_id := input_lapl_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5O.c:1502](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5O.c#L1502) · [H5Opublic.h:994](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L994)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_b9c318b6b1739e58).

- [`document\hdf5\H5Otoken_cmp`](../../docs/core_catalog/bindings/document.lm2#L41432)

  ------------------------------------------------------------------------- H5Otoken_cmp() compares two VOL connector object tokens, `token1` and `token2` for the file or group identifier specified by `loc_id.` Both object tokens must be from the same VOL connector class.

  **Результат:** \herr_t

  Success:    Non-negative, with *cmp_value set to positive if
  token1 is greater than token2, negative if token2
  is greater than token1 and zero if token1 and
  token2 are equal.
  Failure:    Negative

  ---------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Otoken_cmp(loc_id := input_loc_id; token1 := input_token1; token2 := input_token2; cmp_value := input_cmp_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5O.c:2208](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5O.c#L2208) · [H5Opublic.h:1575](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L1575)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_aafac30717fbe8f2).

- [`document\hdf5\H5Otoken_from_str`](../../docs/core_catalog/bindings/document.lm2#L44740)

  ------------------------------------------------------------------------- H5Otoken_from_str() deserializes a string, `token_str`, into a connector object token, `token`, for the object specified by the location identifier, `loc_id.`

  **Результат:** \herr_t

  Success:    Non-negative
  Failure:    Negative

  ---------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Otoken_from_str(loc_id := input_loc_id; token_str := input_token_str; token := input_token)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5O.c:2284](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5O.c#L2284) · [H5Opublic.h:1648](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L1648)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_84f0eb3c5c55c54d).

- [`document\hdf5\H5Otoken_to_str`](../../docs/core_catalog/bindings/document.lm2#L41451)

  ------------------------------------------------------------------------- H5Otoken_to_str() serializes a connector's object token specified by token and the location identifier for the object, `loc_id`, into a string, `token_str.`

  **Результат:** \herr_t

  Success:    Non-negative
  Failure:    Negative

  ---------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Otoken_to_str(loc_id := input_loc_id; token := input_token; token_str := input_token_str)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5O.c:2245](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5O.c#L2245) · [H5Opublic.h:1627](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L1627)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_d988d4ee553955de).

- [`document\hdf5\H5Ovisit1`](../../docs/core_catalog/bindings/document.lm2#L39758)

  -------------------------------------------------------------------------

  **Результат:** On success, returns the return value of the first operator
  that returns a positive value, or zero if all members were
  processed with no operator returning non-zero.

  On failure, returns a negative value if something goes wrong
  within the library, or the first negative value returned by
  an operator.

  Success:    The return value of the first operator that
  returns non-zero, or zero if all members were
  processed with no operator returning non-zero.

  Failure:    Negative if something goes wrong within the
  library, or the negative value returned by one
  of the operators.

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Ovisit1(obj_id := input_obj_id; idx_type := input_idx_type; order := input_order; op := input_op; op_data := input_op_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Odeprec.c:764](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Odeprec.c#L764) · [H5Opublic.h:2087](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L2087)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_22f8ea0d7cf02773).

- [`document\hdf5\H5Ovisit2`](../../docs/core_catalog/bindings/document.lm2#L39786)

  -------------------------------------------------------------------------

  **Результат:** On success, returns the return value of the first operator
  that returns a positive value, or zero if all members were
  processed with no operator returning non-zero.

  On failure, returns a negative value if something goes wrong
  within the library, or the first negative value returned by
  an operator.

  Success:    The return value of the first operator that
  returns non-zero, or zero if all members were
  processed with no operator returning non-zero.

  Failure:    Negative if something goes wrong within the
  library, or the negative value returned by one
  of the operators.

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Ovisit2(obj_id := input_obj_id; idx_type := input_idx_type; order := input_order; op := input_op; op_data := input_op_data; fields := input_fields)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Odeprec.c:953](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Odeprec.c#L953) · [H5Opublic.h:2282](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L2282)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_43aa59222ebe92b2).

- [`document\hdf5\H5Ovisit3`](../../docs/core_catalog/bindings/document.lm2#L39814)

  -------------------------------------------------------------------------

  **Результат:** On success, returns the return value of the first operator
  that returns a positive value, or zero if all members were
  processed with no operator returning non-zero.

  On failure, returns a negative value if something goes wrong
  within the library, or the first negative value returned by
  an operator.

  Success:    The return value of the first operator that
  returns non-zero, or zero if all members were
  processed with no operator returning non-zero.

  Failure:    Negative if something goes wrong within the
  library, or the negative value returned by one
  of the operators.

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Ovisit3(obj_id := input_obj_id; idx_type := input_idx_type; order := input_order; op := input_op; op_data := input_op_data; fields := input_fields)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5O.c:1676](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5O.c#L1676) · [H5Opublic.h:1136](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L1136)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_655d5d3ed8e9ee48).

- [`document\hdf5\H5Ovisit_by_name1`](../../docs/core_catalog/bindings/document.lm2#L42886)

  ------------------------------------------------------------------------- loc_id, that will serve as root of the iteration \idx_type

  **Результат:** On success, returns the return value of the first operator
  that returns a positive value, or zero if all members were
  processed with no operator returning non-zero.

  On failure, returns a negative value if something goes wrong
  within the library, or the first negative value returned by
  an operator.

  Success:    The return value of the first operator that
  returns non-zero, or zero if all members were
  processed with no operator returning non-zero.

  Failure:    Negative if something goes wrong within the
  library, or the negative value returned by one
  of the operators.

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Ovisit_by_name1(loc_id := input_loc_id; obj_name := input_obj_name; idx_type := input_idx_type; order := input_order; op := input_op; op_data := input_op_data; lapl_id := input_lapl_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Odeprec.c:853](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Odeprec.c#L853) · [H5Opublic.h:2172](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L2172)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_1913ce2a42f0d512).

- [`document\hdf5\H5Ovisit_by_name2`](../../docs/core_catalog/bindings/document.lm2#L44163)

  ------------------------------------------------------------------------- loc_id, that will serve as root of the iteration \idx_type

  **Результат:** On success, returns the return value of the first operator
  that returns a positive value, or zero if all members were
  processed with no operator returning non-zero.

  On failure, returns a negative value if something goes wrong
  within the library, or the first negative value returned by
  an operator.

  Success:    The return value of the first operator that
  returns non-zero, or zero if all members were
  processed with no operator returning non-zero.

  Failure:    Negative if something goes wrong within the
  library, or the negative value returned by one
  of the operators.

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Ovisit_by_name2(loc_id := input_loc_id; obj_name := input_obj_name; idx_type := input_idx_type; order := input_order; op := input_op; op_data := input_op_data; fields := input_fields; lapl_id := input_lapl_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Odeprec.c:1047](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Odeprec.c#L1047) · [H5Opublic.h:2370](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L2370)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_7506c65d8b7907f9).

- [`document\hdf5\H5Ovisit_by_name3`](../../docs/core_catalog/bindings/document.lm2#L43598)

  ------------------------------------------------------------------------- loc_id, that will serve as root of the iteration \idx_type

  **Результат:** On success, returns the return value of the first operator
  that returns a positive value, or zero if all members were
  processed with no operator returning non-zero.

  On failure, returns a negative value if something goes wrong
  within the library, or the first negative value returned by
  an operator.

  Success:    The return value of the first operator that
  returns non-zero, or zero if all members were
  processed with no operator returning non-zero.

  Failure:    Negative if something goes wrong within the
  library, or the negative value returned by one
  of the operators.

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Ovisit_by_name3(loc_id := input_loc_id; obj_name := input_obj_name; idx_type := input_idx_type; order := input_order; op := input_op; op_data := input_op_data; fields := input_fields; lapl_id := input_lapl_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5O.c:1755](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5O.c#L1755) · [H5Opublic.h:1230](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L1230)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_b9a9549fa5cba494).

- [`document\hdf5\H5open`](../../docs/core_catalog/bindings/document.lm2#L53519)

  ------------------------------------------------------------------------- Function: H5open

  **Результат:** Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5open()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [H5.c:1047](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5.c#L1047) · [H5public.h:521](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5public.h#L521)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_0cf92d0ab7df8823).

### Короткие операции с атрибутами

| Аргументы | Назначение и использование |
| --- | --- |
| `loc_id` | Идентификатор открытого объекта HDF5. Loc_id задаёт объект, относительно которого разрешается имя; остальные идентификаторы выбирают файл, dataset, атрибут или группу напрямую. |
| `obj_name`, `attr_name`, `name` | Имя объекта/атрибута или путь; src/dst и old/new различают исходное и новое имя. Имя задаётся относительно соответствующего loc_id. |
| `mem_type_id` | Идентификатор типа значения. Mem_type_id описывает представление в памяти, отдельно от типа хранения dataset. |
| `dims`, `rank` | Dataspace и выборка: rank/dims задают форму, start/stride/count/block — hyperslab. Mem_space_id и file_space_id сопоставляют выбранные элементы памяти и файла. |
| `size` | Вид индекса, порядок обхода и позиция n выбирают объект. Структура info или буфер заданной ёмкости получает его метаданные/имя; fields выбирает состав сведений. |
| `data`, `buffer`, `attr_data`, `type_size`, `type_class` | Данные атрибута/dataset или текстовое описание типа. Буфер get/read принимает значения; set/make получает исходные значения. Type_size/type_class возвращают описание элемента. |

- [`document\hdf5\H5LTfind_attribute`](../../docs/core_catalog/bindings/document.lm2#L41663)

  ------------------------------------------------------------------------- H5LTfind_attribute() determines whether an attribute named name exists attached to the object specified by `loc_id.`

  **Результат:** \htri_t

  An htri_t value cast to herr_t
  Exists:         Positive
  Does not exist: 0
  Error:          Negative
  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5LTfind_attribute(loc_id := input_loc_id; name := input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5LT.c:1701](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L1701) · [H5LTpublic.h:1477](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L1477)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_49844accc28ae356).

- [`document\hdf5\H5LTget_attribute`](../../docs/core_catalog/bindings/document.lm2#L42745)

  ------------------------------------------------------------------------- H5LTget_attribute() reads an attribute named attr_name with the memory type `mem_type_id.`

  **Результат:** \herr_t

  Success: 0, Failure: -1

  Comments: Private function

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5LTget_attribute(loc_id := input_loc_id; obj_name := input_obj_name; attr_name := input_attr_name; mem_type_id := input_mem_type_id; data := input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5LT.c:3200](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L3200) · [H5LTpublic.h:1002](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L1002)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_a9db66a5540eb44b).

- [`document\hdf5\H5LTget_attribute_char`](../../docs/core_catalog/bindings/document.lm2#L42142)

  ------------------------------------------------------------------------- H5LTget_attribute_char() reads an attribute named attr_name that is attached to the object specified by the name `obj_name.` The datatype of the attribute is #H5T_NATIVE_CHAR.

  **Результат:** \herr_t

  Success: 0, Failure: -1

  Comments:

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5LTget_attribute_char(loc_id := input_loc_id; obj_name := input_obj_name; attr_name := input_attr_name; data := input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5LT.c:2946](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L2946) · [H5LTpublic.h:1054](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L1054)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_2d301b7ee27059bd).

- [`document\hdf5\H5LTget_attribute_double`](../../docs/core_catalog/bindings/document.lm2#L44641)

  ------------------------------------------------------------------------- H5LTget_attribute_double() reads an attribute named attr_name that is attached to the object specified by the name `obj_name.` The HDF5 datatype of the attribute is #H5T_NATIVE_DOUBLE.

  **Результат:** \herr_t

  Success: 0, Failure: -1

  Comments:

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5LTget_attribute_double(loc_id := input_loc_id; obj_name := input_obj_name; attr_name := input_attr_name; data := input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5LT.c:3178](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L3178) · [H5LTpublic.h:1312](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L1312)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_00c8ba705d509402).

- [`document\hdf5\H5LTget_attribute_float`](../../docs/core_catalog/bindings/document.lm2#L42040)

  ------------------------------------------------------------------------- H5LTget_attribute_float() reads an attribute named attr_name that is attached to the object specified by the name `obj_name.` The HDF5 datatype of the attribute is #H5T_NATIVE_FLOAT.

  **Результат:** \herr_t

  Success: 0, Failure: -1

  Comments:

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5LTget_attribute_float(loc_id := input_loc_id; obj_name := input_obj_name; attr_name := input_attr_name; data := input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5LT.c:3156](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L3156) · [H5LTpublic.h:1288](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L1288)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_d3e86e52d91d5025).

- [`document\hdf5\H5LTget_attribute_info`](../../docs/core_catalog/bindings/document.lm2#L43803)

  ------------------------------------------------------------------------- H5LTget_attribute_info() gets information about an attribute named `attr_name` attached to the object specified by the name `obj_name.`

  **Результат:** \herr_t

  Success: 0, Failure: -1

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5LTget_attribute_info(loc_id := input_loc_id; obj_name := input_obj_name; attr_name := input_attr_name; dims := input_dims; type_class := input_type_class; type_size := input_type_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5LT.c:1785](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L1785) · [H5LTpublic.h:1365](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L1365)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_30c19df4bb348ee7).

- [`document\hdf5\H5LTget_attribute_int`](../../docs/core_catalog/bindings/document.lm2#L43499)

  ------------------------------------------------------------------------- H5LTget_attribute_int() reads an attribute named attr_name that is attached to the object specified by the name `obj_name.` The HDF5 datatype of the attribute is #H5T_NATIVE_INT.

  **Результат:** \herr_t

  Success: 0, Failure: -1

  Comments:

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5LTget_attribute_int(loc_id := input_loc_id; obj_name := input_obj_name; attr_name := input_attr_name; data := input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5LT.c:3030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L3030) · [H5LTpublic.h:1149](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L1149)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_0e12a23197838e81).

- [`document\hdf5\H5LTget_attribute_long`](../../docs/core_catalog/bindings/document.lm2#L43778)

  ------------------------------------------------------------------------- H5LTget_attribute_long() reads an attribute named attr_name that is attached to the object specified by the name `obj_name.` The HDF5 datatype of the attribute is #H5T_NATIVE_LONG.

  **Результат:** \herr_t

  Success: 0, Failure: -1

  Comments:

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5LTget_attribute_long(loc_id := input_loc_id; obj_name := input_obj_name; attr_name := input_attr_name; data := input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5LT.c:3072](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L3072) · [H5LTpublic.h:1196](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L1196)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_c8652be12e5178c6).

- [`document\hdf5\H5LTget_attribute_long_long`](../../docs/core_catalog/bindings/document.lm2#L42226)

  ------------------------------------------------------------------------- H5LTget_attribute_long_long() reads the attribute specified by `loc_id` and `obj_name.`

  **Результат:** \herr_t

  Success: 0, Failure: -1

  Comments: This function was added to support INTEGER*8 Fortran types

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5LTget_attribute_long_long(loc_id := input_loc_id; obj_name := input_obj_name; attr_name := input_attr_name; data := input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5LT.c:3093](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L3093) · [H5LTpublic.h:1219](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L1219)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_2eb4769470dac858).

- [`document\hdf5\H5LTget_attribute_ndims`](../../docs/core_catalog/bindings/document.lm2#L43519)

  ------------------------------------------------------------------------- H5LTget_attribute_ndims() gets the dimensionality of an attribute named `attr_name` that is attached to the object specified by the name `obj_name.`

  **Результат:** \herr_t

  Success: 0, Failure: -1

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5LTget_attribute_ndims(loc_id := input_loc_id; obj_name := input_obj_name; attr_name := input_attr_name; rank := input_rank)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5LT.c:1724](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L1724) · [H5LTpublic.h:1343](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L1343)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_f80d89350f3ba01b).

- [`document\hdf5\H5LTget_attribute_short`](../../docs/core_catalog/bindings/document.lm2#L43423)

  ------------------------------------------------------------------------- H5LTget_attribute_short() reads an attribute named attr_name that is attached to the object specified by the name `obj_name.` The HDF5 datatype of the attribute is #H5T_NATIVE_SHORT

  **Результат:** \herr_t

  Success: 0, Failure: -1

  Comments:

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5LTget_attribute_short(loc_id := input_loc_id; obj_name := input_obj_name; attr_name := input_attr_name; data := input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5LT.c:2988](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L2988) · [H5LTpublic.h:1101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L1101)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_d5692f652873efb0).

- [`document\hdf5\H5LTget_attribute_string`](../../docs/core_catalog/bindings/document.lm2#L42155)

  ------------------------------------------------------------------------- H5LTget_attribute_string() reads an attribute named attr_name that is attached to the object specified by the name `obj_name.` The datatype is a string.

  **Результат:** \herr_t

  Success: 0, Failure: -1

  Comments:

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5LTget_attribute_string(loc_id := input_loc_id; obj_name := input_obj_name; attr_name := input_attr_name; data := input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5LT.c:2905](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L2905) · [H5LTpublic.h:1025](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L1025)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_358af2c73d634372).

- [`document\hdf5\H5LTget_attribute_uchar`](../../docs/core_catalog/bindings/document.lm2#L43619)

  ------------------------------------------------------------------------- H5LTget_attribute_uchar() reads an attribute named attr_name that is attached to the object specified by the name `obj_name.` The HDF5 datatype of the attribute is #H5T_NATIVE_UCHAR

  **Результат:** \herr_t

  Success: 0, Failure: -1

  Comments:

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5LTget_attribute_uchar(loc_id := input_loc_id; obj_name := input_obj_name; attr_name := input_attr_name; data := input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5LT.c:2967](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L2967) · [H5LTpublic.h:1077](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L1077)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_78d863ae25dcc299).

- [`document\hdf5\H5LTget_attribute_uint`](../../docs/core_catalog/bindings/document.lm2#L42617)

  ------------------------------------------------------------------------- H5LTget_attribute_uint() reads an attribute named attr_name that is attached to the object specified by the name `obj_name.` The HDF5 datatype of the attribute is #H5T_NATIVE_INT.

  **Результат:** \herr_t

  Success: 0, Failure: -1

  Comments:

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5LTget_attribute_uint(loc_id := input_loc_id; obj_name := input_obj_name; attr_name := input_attr_name; data := input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5LT.c:3051](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L3051) · [H5LTpublic.h:1172](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L1172)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_17fef9c184677078).

- [`document\hdf5\H5LTget_attribute_ullong`](../../docs/core_catalog/bindings/document.lm2#L42061)

  ------------------------------------------------------------------------- H5LTget_attribute_ullong() reads an attribute named attr_name that is attached to the object specified by the name `obj_name.` The HDF5 datatype of the attribute is #H5T_NATIVE_ULLONG.

  **Результат:** \herr_t

  Success: 0, Failure: -1

  Comments:

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5LTget_attribute_ullong(loc_id := input_loc_id; obj_name := input_obj_name; attr_name := input_attr_name; data := input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5LT.c:3135](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L3135) · [H5LTpublic.h:1264](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L1264)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_25607b0246e7b4a0).

- [`document\hdf5\H5LTget_attribute_ulong`](../../docs/core_catalog/bindings/document.lm2#L42176)

  ------------------------------------------------------------------------- H5LTget_attribute_ulong() reads an attribute named attr_name that is attached to the object specified by the name `obj_name.` The HDF5 datatype of the attribute is #H5T_NATIVE_ULONG.

  **Результат:** \herr_t

  Success: 0, Failure: -1

  Comments:

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5LTget_attribute_ulong(loc_id := input_loc_id; obj_name := input_obj_name; attr_name := input_attr_name; data := input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5LT.c:3114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L3114) · [H5LTpublic.h:1240](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L1240)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_ffd77b2375352322).

- [`document\hdf5\H5LTget_attribute_ushort`](../../docs/core_catalog/bindings/document.lm2#L43144)

  ------------------------------------------------------------------------- H5LTget_attribute_ushort() reads an attribute named attr_name that is attached to the object specified by the name `obj_name.` The HDF5 datatype of the attribute is #H5T_NATIVE_USHORT.

  **Результат:** \herr_t

  Success: 0, Failure: -1

  Comments:

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5LTget_attribute_ushort(loc_id := input_loc_id; obj_name := input_obj_name; attr_name := input_attr_name; data := input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5LT.c:3009](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L3009) · [H5LTpublic.h:1125](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L1125)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_fad2765401dc32bb).

- [`document\hdf5\H5LTset_attribute_char`](../../docs/core_catalog/bindings/document.lm2#L43827)

  ------------------------------------------------------------------------- H5LTset_attribute_char() creates and writes a numerical attribute named `attr_name` and attaches it to the object specified by the name `obj_name.` The attribute has a dimensionality of 1. The HDF5 datatype of the attribute is #H5T_NATIVE_CHAR.

  **Результат:** \herr_t

  Success: 0, Failure: -1

  Comments:

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5LTset_attribute_char(loc_id := input_loc_id; obj_name := input_obj_name; attr_name := input_attr_name; buffer := input_buffer; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5LT.c:1428](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L1428) · [H5LTpublic.h:678](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L678)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_8a4553cc69046b51).

- [`document\hdf5\H5LTset_attribute_double`](../../docs/core_catalog/bindings/document.lm2#L42910)

  ------------------------------------------------------------------------- H5LTset_attribute_double() creates and writes a numerical attribute named `attr_name` and attaches it to the object specified by the name `obj_name.` The attribute has a dimensionality of 1. The HDF5 datatype of the attribute is #H5T_NATIVE_DOUBLE.

  **Результат:** \herr_t

  Success: 0, Failure: -1

  Comments:

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5LTset_attribute_double(loc_id := input_loc_id; obj_name := input_obj_name; attr_name := input_attr_name; buffer := input_buffer; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5LT.c:1678](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L1678) · [H5LTpublic.h:968](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L968)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_43b17b62d58dec84).

- [`document\hdf5\H5LTset_attribute_float`](../../docs/core_catalog/bindings/document.lm2#L42428)

  ------------------------------------------------------------------------- H5LTset_attribute_float() creates and writes a numerical floating point attribute named `attr_name` and attaches it to the object specified by the name `obj_name.` The attribute has a dimensionality of 1. The HDF5 datatype of the attribute is #H5T_NATIVE_FLOAT.

  **Результат:** \herr_t

  Success: 0, Failure: -1

  Comments:

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5LTset_attribute_float(loc_id := input_loc_id; obj_name := input_obj_name; attr_name := input_attr_name; buffer := input_buffer; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5LT.c:1655](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L1655) · [H5LTpublic.h:941](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L941)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_c31cfcb19c140482).

- [`document\hdf5\H5LTset_attribute_int`](../../docs/core_catalog/bindings/document.lm2#L44420)

  ------------------------------------------------------------------------- H5LTset_attribute_int() creates and writes a numerical integer attribute named `attr_name` and attaches it to the object specified by the name `obj_name.` The attribute has a dimensionality of 1. The HDF5 datatype of the attribute is #H5T_NATIVE_INT.

  **Результат:** \herr_t

  Success: 0, Failure: -1

  Comments:

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5LTset_attribute_int(loc_id := input_loc_id; obj_name := input_obj_name; attr_name := input_attr_name; buffer := input_buffer; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5LT.c:1520](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L1520) · [H5LTpublic.h:782](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L782)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_04d0369a77f20e2d).

- [`document\hdf5\H5LTset_attribute_long`](../../docs/core_catalog/bindings/document.lm2#L43069)

  ------------------------------------------------------------------------- H5LTset_attribute_long() creates and writes a numerical attribute named `attr_name` and attaches it to the object specified by the name `obj_name.` The attribute has a dimensionality of 1. The HDF5 datatype of the attribute is #H5T_NATIVE_LONG.

  **Результат:** \herr_t

  Success: 0, Failure: -1

  Comments:

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5LTset_attribute_long(loc_id := input_loc_id; obj_name := input_obj_name; attr_name := input_attr_name; buffer := input_buffer; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5LT.c:1565](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L1565) · [H5LTpublic.h:835](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L835)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_385d4bc0f13193ba).

- [`document\hdf5\H5LTset_attribute_long_long`](../../docs/core_catalog/bindings/document.lm2#L43167)

  ------------------------------------------------------------------------- H5LTset_attribute_long_long() creates and writes a numerical attribute named `attr_name` and attaches it to the object specified by the name `obj_name.`

  **Результат:** \herr_t

  Success: 0, Failure: -1

  Comments: This function was added to support attributes of type long long

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5LTset_attribute_long_long(loc_id := input_loc_id; obj_name := input_obj_name; attr_name := input_attr_name; buffer := input_buffer; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5LT.c:1587](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L1587) · [H5LTpublic.h:862](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L862)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_5f21180f7bdc0339).

- [`document\hdf5\H5LTset_attribute_short`](../../docs/core_catalog/bindings/document.lm2#L43543)

  ------------------------------------------------------------------------- H5LTset_attribute_short() creates and writes a numerical attribute named `attr_name` and attaches it to the object specified by the name `obj_name.` The attribute has a dimensionality of 1. The HDF5 datatype of the attribute is #H5T_NATIVE_SHORT.

  **Результат:** \herr_t

  Success: 0, Failure: -1

  Comments:

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5LTset_attribute_short(loc_id := input_loc_id; obj_name := input_obj_name; attr_name := input_attr_name; buffer := input_buffer; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5LT.c:1474](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L1474) · [H5LTpublic.h:730](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L730)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_2e6e8f2ed5f6dd0d).

- [`document\hdf5\H5LTset_attribute_string`](../../docs/core_catalog/bindings/document.lm2#L43188)

  ------------------------------------------------------------------------- H5LTset_attribute_string() creates and writes a string attribute named `attr_name` and attaches it to the object specified by the name `obj_name.` If the attribute already exists, it is overwritten.

  **Результат:** \herr_t

  Success: 0, Failure: -1

  Comments: If the attribute already exists, it is overwritten

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5LTset_attribute_string(loc_id := input_loc_id; obj_name := input_obj_name; attr_name := input_attr_name; attr_data := input_attr_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5LT.c:1274](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L1274) · [H5LTpublic.h:655](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L655)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_d0855886ff5c1c42).

- [`document\hdf5\H5LTset_attribute_uchar`](../../docs/core_catalog/bindings/document.lm2#L41912)

  ------------------------------------------------------------------------- H5LTset_attribute_uchar() creates and writes a numerical attribute named `attr_name` and attaches it to the object specified by the name `obj_name.` The attribute has a dimensionality of 1. The HDF5 datatype of the attribute is #H5T_NATIVE_UCHAR.

  **Результат:** \herr_t

  Success: 0, Failure: -1

  Comments:

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5LTset_attribute_uchar(loc_id := input_loc_id; obj_name := input_obj_name; attr_name := input_attr_name; buffer := input_buffer; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5LT.c:1451](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L1451) · [H5LTpublic.h:704](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L704)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_1ec740e4a4a024f4).

- [`document\hdf5\H5LTset_attribute_uint`](../../docs/core_catalog/bindings/document.lm2#L41866)

  ------------------------------------------------------------------------- H5LTset_attribute_uint() creates and writes a numerical integer attribute named `attr_name` and attaches it to the object specified by the name `obj_name.` The attribute has a dimensionality of 1. The HDF5 datatype of the attribute is #H5T_NATIVE_UINT.

  **Результат:** \herr_t

  Success: 0, Failure: -1

  Comments:

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5LTset_attribute_uint(loc_id := input_loc_id; obj_name := input_obj_name; attr_name := input_attr_name; buffer := input_buffer; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5LT.c:1542](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L1542) · [H5LTpublic.h:809](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L809)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_08440ccf5aea15ba).

- [`document\hdf5\H5LTset_attribute_ullong`](../../docs/core_catalog/bindings/document.lm2#L44442)

  ------------------------------------------------------------------------- H5LTset_attribute_ullong() creates and writes a numerical attribute named `attr_name` and attaches it to the object specified by the name `obj_name.`

  **Результат:** \herr_t

  Success: 0, Failure: -1

  Comments:

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5LTset_attribute_ullong(loc_id := input_loc_id; obj_name := input_obj_name; attr_name := input_attr_name; buffer := input_buffer; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5LT.c:1633](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L1633) · [H5LTpublic.h:915](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L915)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_8e26f285dddd21ee).

- [`document\hdf5\H5LTset_attribute_ulong`](../../docs/core_catalog/bindings/document.lm2#L44372)

  ------------------------------------------------------------------------- H5LTset_attribute_ulong() creates and writes a numerical attribute named `attr_name` and attaches it to the object specified by the name `obj_name.` The attribute has a dimensionality of 1. The HDF5 datatype of the attribute is #H5T_NATIVE_ULONG.

  **Результат:** \herr_t

  Success: 0, Failure: -1

  Comments:

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5LTset_attribute_ulong(loc_id := input_loc_id; obj_name := input_obj_name; attr_name := input_attr_name; buffer := input_buffer; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5LT.c:1610](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L1610) · [H5LTpublic.h:888](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L888)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_5c873a38ad47bf80).

- [`document\hdf5\H5LTset_attribute_ushort`](../../docs/core_catalog/bindings/document.lm2#L44396)

  ------------------------------------------------------------------------- H5LTset_attribute_ushort() creates and writes a numerical attribute named `attr_name` and attaches it to the object specified by the name `obj_name.` The attribute has a dimensionality of 1. The HDF5 datatype of the attribute is #H5T_NATIVE_USHORT.

  **Результат:** \herr_t

  Success: 0, Failure: -1

  Comments:

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5LTset_attribute_ushort(loc_id := input_loc_id; obj_name := input_obj_name; attr_name := input_attr_name; buffer := input_buffer; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5LT.c:1497](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L1497) · [H5LTpublic.h:756](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L756)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_e7710ac339adc921).

### Ссылки на объекты и области

| Аргументы | Назначение и использование |
| --- | --- |
| `loc_id`, `obj_id` | Идентификатор открытого объекта HDF5. Loc_id задаёт объект, относительно которого разрешается имя; остальные идентификаторы выбирают файл, dataset, атрибут или группу напрямую. |
| `name`, `attr_name` | Имя объекта/атрибута или путь; src/dst и old/new различают исходное и новое имя. Имя задаётся относительно соответствующего loc_id. |
| `space_id` | Dataspace и выборка: rank/dims задают форму, start/stride/count/block — hyperslab. Mem_space_id и file_space_id сопоставляют выбранные элементы памяти и файла. |
| `aapl_id` | Property lists для создания, доступа и передачи данных. Передают список класса, который указан данным аргументом: например fapl — доступ к файлу, dxpl — передача dataset. |
| `size` | Вид индекса, порядок обхода и позиция n выбирают объект. Структура info или буфер заданной ёмкости получает его метаданные/имя; fields выбирает состав сведений. |
| `ref_ptr`, `oapl_id`, `rapl_id`, `ref`, `ref_type`, `src_ref_ptr`, `dst_ref_ptr`, `ref1_ptr` | HDF5 reference на объект, атрибут или область. Ref_type задаёт вид ссылки; src/dst используются при копировании, две ref — при сравнении, access lists — при открытии цели. |

- [`document\hdf5\H5Rcopy`](../../docs/core_catalog/bindings/document.lm2#L49409)

  -------------------------------------------------------------------------- H5Rcopy() creates a copy of an existing reference. src_ref_ptr points to the reference to copy, and `dst_ref_ptr` is the pointer to the destination reference.

  **Результат:** \herr_t

  Non-negative on success / Negative on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Rcopy(src_ref_ptr := input_src_ref_ptr; dst_ref_ptr := input_dst_ref_ptr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5R.c:449](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5R.c#L449) · [H5Rpublic.h:308](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Rpublic.h#L308)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_6412a7822293f74f).

- [`document\hdf5\H5Rcreate`](../../docs/core_catalog/bindings/document.lm2#L51867)

  -------------------------------------------------------------------------- H5Rcreate() creates the reference, `ref`, of the type specified in ref_type, pointing to the object `name` located at `loc_id.`

  **Результат:** \herr_t

  Non-negative on success / negative on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Rcreate(ref := input_ref; loc_id := input_loc_id; name := input_name; ref_type := input_ref_type; space_id := input_space_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Rdeprec.c:380](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Rdeprec.c#L380) · [H5Rpublic.h:738](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Rpublic.h#L738)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_bc854e55f93d7a87).

- [`document\hdf5\H5Rcreate_attr`](../../docs/core_catalog/bindings/document.lm2#L43757)

  -------------------------------------------------------------------------- H5Rcreate_attr() creates the reference, `ref_ptr`, pointing to the attribute named `attr_name` and attached to the object named `name` located at `loc_id.`

  **Результат:** \herr_t

  Non-negative on success / Negative on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Rcreate_attr(loc_id := input_loc_id; name := input_name; attr_name := input_attr_name; oapl_id := input_oapl_id; ref_ptr := input_ref_ptr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5R.c:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5R.c#L262) · [H5Rpublic.h:192](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Rpublic.h#L192)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_4bfd163260c03c5a).

- [`document\hdf5\H5Rcreate_object`](../../docs/core_catalog/bindings/document.lm2#L43325)

  -------------------------------------------------------------------------- H5Rcreate_object() creates a reference pointing to the object named `name` located at `loc_id.` The parameters \p loc_id and `name` are used to locate the object.

  **Результат:** \herr_t

  Non-negative on success / Negative on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Rcreate_object(loc_id := input_loc_id; name := input_name; oapl_id := input_oapl_id; ref_ptr := input_ref_ptr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5R.c:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5R.c#L67) · [H5Rpublic.h:118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Rpublic.h#L118)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_a7566a7d5c6d5edb).

- [`document\hdf5\H5Rcreate_region`](../../docs/core_catalog/bindings/document.lm2#L42933)

  -------------------------------------------------------------------------- H5Rcreate_region() creates the reference, `ref_ptr`, pointing to the region represented by `space_id` within the object named name located at `loc_id.`

  **Результат:** \herr_t

  Non-negative on success / Negative on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Rcreate_region(loc_id := input_loc_id; name := input_name; space_id := input_space_id; oapl_id := input_oapl_id; ref_ptr := input_ref_ptr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5R.c:161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5R.c#L161) · [H5Rpublic.h:152](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Rpublic.h#L152)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_8291f651bb445c63).

- [`document\hdf5\H5Rdereference1`](../../docs/core_catalog/bindings/document.lm2#L39234)

  -------------------------------------------------------------------------- Given a reference, `ref`, to an object or a region in an object, H5Rdereference1() opens that object and returns an identifier.

  **Результат:** Returns identifier of referenced object if successful; otherwise
  returns a negative value.

  Success:    Valid ID
  Failure:    H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Rdereference1(obj_id := input_obj_id; ref_type := input_ref_type; ref := input_ref)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Rdeprec.c:306](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Rdeprec.c#L306) · [H5Rpublic.h:694](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Rpublic.h#L694)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_bfcb930f0f3a3811).

- [`document\hdf5\H5Rdereference2`](../../docs/core_catalog/bindings/document.lm2#L40270)

  -------------------------------------------------------------------------- Given a reference, `ref`, to an object or a region in an object, H5Rdereference2() opens that object and returns an identifier.

  **Результат:** Returns identifier of referenced object if successful; otherwise
  returns a negative value.

  Success:    Valid ID
  Failure:    H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Rdereference2(obj_id := input_obj_id; oapl_id := input_oapl_id; ref_type := input_ref_type; ref := input_ref)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Rdeprec.c:573](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Rdeprec.c#L573) · [H5Rpublic.h:832](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Rpublic.h#L832)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_b081152554744744).

- [`document\hdf5\H5Rdestroy`](../../docs/core_catalog/bindings/document.lm2#L53653)

  -------------------------------------------------------------------------- Given a reference, `ref_ptr`, to an object, region or attribute attached to an object, H5Rdestroy() releases allocated resources from a previous create call.

  **Результат:** \herr_t

  Non-negative on success / Negative on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Rdestroy(ref_ptr := input_ref_ptr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5R.c:359](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5R.c#L359) · [H5Rpublic.h:232](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Rpublic.h#L232)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_0fd38889d2bf4573).

- [`document\hdf5\H5Requal`](../../docs/core_catalog/bindings/document.lm2#L38058)

  -------------------------------------------------------------------------- H5Requal() determines whether two references point to the same object, region or attribute.

  **Результат:** Returns a positive value if the references are equal. Returns
  0 if the references are not equal. Returns a negative value when the
  function fails.

  true if equal, false if unequal, FAIL if error

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Requal(ref1_ptr := input_ref1_ptr; ref2_ptr := input_ref2_ptr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5R.c:421](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5R.c#L421) · [H5Rpublic.h:284](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Rpublic.h#L284)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_1d20f3ce33258087).

- [`document\hdf5\H5Rget_attr_name`](../../docs/core_catalog/bindings/document.lm2#L49426)

  -------------------------------------------------------------------------- H5Rget_attr_name() retrieves the attribute name for the attribute reference pointed to by `ref_ptr.`

  **Результат:** Returns the length of the name if successful, otherwise, a negative value.

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Rget_attr_name(ref_ptr := input_ref_ptr; name := input_name; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Rpublic.h:577](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Rpublic.h#L577) · [H5Rpublic.h:597](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Rpublic.h#L597)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_1ae3cd88f7b0bf04).

- [`document\hdf5\H5Rget_file_name`](../../docs/core_catalog/bindings/document.lm2#L49437)

  -------------------------------------------------------------------------- H5Rget_file_name() retrieves the file name for the object, region or attribute reference pointed to by `ref_ptr.`

  **Результат:** Returns the length of the name if successful, otherwise, a negative value.

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Rget_file_name(ref_ptr := input_ref_ptr; name := input_name; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Rpublic.h:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Rpublic.h#L514) · [H5Rpublic.h:535](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Rpublic.h#L535)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_bdb2731ef5017844).

- [`document\hdf5\H5Rget_name`](../../docs/core_catalog/bindings/document.lm2#L39160)

  -------------------------------------------------------------------------- H5Rget_name() retrieves a name for the object identified by `ref.`\n loc_id is used to identify the file containing the reference. It can be the file identifier for the file containing the reference or an identifier for any object in that file.

  **Результат:** Returns the length of the name if successful, returning 0 (zero) if
  no name is associated with the identifier. Otherwise returns a
  negative value.

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Rget_name(loc_id := input_loc_id; ref_type := input_ref_type; ref := input_ref; name := input_name; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Rpublic.h:911](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Rpublic.h#L911) · [H5Rpublic.h:958](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Rpublic.h#L958)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_dc5f83ecef2bd77b).

- [`document\hdf5\H5Rget_obj_name`](../../docs/core_catalog/bindings/document.lm2#L53209)

  -------------------------------------------------------------------------- H5Rget_obj_name() retrieves the object name for the object, region or attribute reference pointed to by `ref_ptr.`

  **Результат:** Returns the length of the name if successful, returning
  0 (zero) if no name is associated with the identifier. Otherwise
  returns a negative value.

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Rget_obj_name(ref_ptr := input_ref_ptr; rapl_id := input_rapl_id; name := input_name; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Rpublic.h:537](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Rpublic.h#L537) · [H5Rpublic.h:575](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Rpublic.h#L575)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_5294e94946740633).

- [`document\hdf5\H5Rget_obj_type1`](../../docs/core_catalog/bindings/document.lm2#L39217)

  -------------------------------------------------------------------------- Given an object reference, `ref`, H5Rget_obj_type1() returns the type of the referenced object.

  **Результат:** Returns a valid object type if successful; otherwise returns a
  negative value (`H5G_UNKNOWN`).

  Success:    Object type (as defined in H5Gpublic.h)
  Failure:    H5G_UNKNOWN

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Rget_obj_type1(id := input_id; ref_type := input_ref_type; ref := input_ref)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Rdeprec.c:233](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Rdeprec.c#L233) · [H5Rpublic.h:630](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Rpublic.h#L630)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_f839787971986d15).

- [`document\hdf5\H5Rget_obj_type2`](../../docs/core_catalog/bindings/document.lm2#L39179)

  -------------------------------------------------------------------------- Given an object reference, `ref`, H5Rget_obj_type2() returns the type of the referenced object in `obj_type.`

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Rget_obj_type2(id := input_id; ref_type := input_ref_type; ref := input_ref; obj_type := input_obj_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Rpublic.h:775](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Rpublic.h#L775) · [H5Rpublic.h:830](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Rpublic.h#L830)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_201a048f199d1443).

- [`document\hdf5\H5Rget_obj_type3`](../../docs/core_catalog/bindings/document.lm2#L53188)

  -------------------------------------------------------------------------- Given a reference, `ref_ptr`, H5Rget_obj_type3() retrieves the type of the referenced object in `obj_type.`

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Rget_obj_type3(ref_ptr := input_ref_ptr; rapl_id := input_rapl_id; obj_type := input_obj_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Rpublic.h:482](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Rpublic.h#L482) · [H5Rpublic.h:510](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Rpublic.h#L510)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_2b3c2f66cc3db421).

- [`document\hdf5\H5Rget_region`](../../docs/core_catalog/bindings/document.lm2#L39199)

  -------------------------------------------------------------------------- H5Rget_region() creates a copy of the dataspace of the dataset pointed to by a region reference, `ref`, and defines a selection matching the selection pointed to by ref within the dataspace copy.

  **Результат:** Returns a valid dataspace identifier if successful; otherwise returns
  a negative value.

  Success:    Valid ID
  Failure:    H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Rget_region(dataset := input_dataset; ref_type := input_ref_type; ref := input_ref)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Rdeprec.c:651](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Rdeprec.c#L651) · [H5Rpublic.h:878](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Rpublic.h#L878)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_8137866d34dcd668).

- [`document\hdf5\H5Rget_type`](../../docs/core_catalog/bindings/document.lm2#L38071)

  -------------------------------------------------------------------------- Given a reference, `ref_ptr`, H5Rget_type() returns the type of the reference.

  **Результат:** Returns a valid reference type if successful; otherwise returns #H5R_BADTYPE .

  Reference type / H5R_BADTYPE on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Rget_type(ref_ptr := input_ref_ptr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5R.c:391](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5R.c#L391) · [H5Rpublic.h:256](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Rpublic.h#L256)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_65f24dde11a8fc54).

- [`document\hdf5\H5Ropen_attr`](../../docs/core_catalog/bindings/document.lm2#L53141)

  -------------------------------------------------------------------------- Given a reference, `ref_ptr`, to an attribute attached to an object, H5Ropen_attr() opens the attribute attached to that object and returns an identifier.

  **Результат:** \hid_t{attribute}

  Valid ID on success / H5I_INVALID_HID on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Ropen_attr(ref_ptr := input_ref_ptr; rapl_id := input_rapl_id; aapl_id := input_aapl_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5R.c:880](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5R.c#L880) · [H5Rpublic.h:434](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Rpublic.h#L434)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_39f9bce49d23b9ea).

- [`document\hdf5\H5Ropen_attr_async`](../../docs/core_catalog/bindings/document.lm2#L51204)

  -------------------------------------------------------------------------- Function: H5Ropen_attr_async

  **Результат:** An attribute ID on success / H5I_INVALID_HID on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Ropen_attr_async(app_file := input_app_file; app_func := input_app_func; app_line := input_app_line; ref_ptr := input_ref_ptr; rapl_id := input_rapl_id; aapl_id := input_aapl_id; es_id := input_es_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5R.c:905](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5R.c#L905) · [H5Rpublic.h:474](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Rpublic.h#L474)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_d4cf496cbe6a4e76).

- [`document\hdf5\H5Ropen_object`](../../docs/core_catalog/bindings/document.lm2#L53159)

  -------------------------------------------------------------------------- Given a reference, `ref_ptr`, to an object, a region in an object, or an attribute attached to an object, H5Ropen_object() opens that object and returns an identifier.

  **Результат:** \hid_t{object}

  Valid ID on success / H5I_INVALID_HID on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Ropen_object(ref_ptr := input_ref_ptr; rapl_id := input_rapl_id; oapl_id := input_oapl_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5R.c:545](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5R.c#L545) · [H5Rpublic.h:334](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Rpublic.h#L334)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_47749eeedef0073e).

- [`document\hdf5\H5Ropen_object_async`](../../docs/core_catalog/bindings/document.lm2#L51228)

  ------------------------------------------------------------------------- Function: H5Ropen_object_async

  **Результат:** Valid ID on success / H5I_INVALID_HID on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Ropen_object_async(app_file := input_app_file; app_func := input_app_func; app_line := input_app_line; ref_ptr := input_ref_ptr; rapl_id := input_rapl_id; oapl_id := input_oapl_id; es_id := input_es_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5R.c:570](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5R.c#L570) · [H5Rpublic.h:377](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Rpublic.h#L377)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_070c439cde390186).

- [`document\hdf5\H5Ropen_region`](../../docs/core_catalog/bindings/document.lm2#L53171)

  -------------------------------------------------------------------------- H5Ropen_region() creates a copy of the dataspace of the dataset pointed to by a region reference, `ref_ptr`, and defines a selection matching the selection pointed to by `ref_ptr` within the dataspace copy.

  **Результат:** \hid_t{dataspace}

  Valid ID on success / H5I_INVALID_HID on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Ropen_region(ref_ptr := input_ref_ptr; rapl_id := input_rapl_id; oapl_id := input_oapl_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5R.c:710](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5R.c#L710) · [H5Rpublic.h:384](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Rpublic.h#L384)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_8bcb422f308af5f1).

- [`document\hdf5\H5Ropen_region_async`](../../docs/core_catalog/bindings/document.lm2#L51242)

  ------------------------------------------------------------------------- Function: H5Ropen_region_async

  **Результат:** Valid ID on success / H5I_INVALID_HID on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Ropen_region_async(app_file := input_app_file; app_func := input_app_func; app_line := input_app_line; ref_ptr := input_ref_ptr; rapl_id := input_rapl_id; oapl_id := input_oapl_id; es_id := input_es_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5R.c:736](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5R.c#L736) · [H5Rpublic.h:428](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Rpublic.h#L428)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_60c00ea7607d48b2).

- [`document\hdf5\H5resize_memory`](../../docs/core_catalog/bindings/document.lm2#L52697)

  H5resize_memory() takes a pointer to an existing buffer and resizes the buffer to match the value in `size.` If necessary, the buffer is reallocated. If `size` is 0, the buffer is released.

  **Результат:** On success, returns pointer to resized or reallocated buffer
  or returns NULL if size is 0 (zero).\n
  Returns NULL on failure.

  Success:    A pointer to the resized buffer.

  Failure:    NULL (the input buffer will be unchanged)

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5resize_memory(mem := input_mem; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5.c:1181](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5.c#L1181) · [H5public.h:901](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5public.h#L901)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_c6bb82898f4ec092).

### Короткие операции с данными и типами

| Аргументы | Назначение и использование |
| --- | --- |
| `loc_id` | Идентификатор открытого объекта HDF5. Loc_id задаёт объект, относительно которого разрешается имя; остальные идентификаторы выбирают файл, dataset, атрибут или группу напрямую. |
| `dset_name`, `name`, `path` | Имя объекта/атрибута или путь; src/dst и old/new различают исходное и новое имя. Имя задаётся относительно соответствующего loc_id. |
| `type_id` | Идентификатор типа значения. Mem_type_id описывает представление в памяти, отдельно от типа хранения dataset. |
| `dims`, `rank` | Dataspace и выборка: rank/dims задают форму, start/stride/count/block — hyperslab. Mem_space_id и file_space_id сопоставляют выбранные элементы памяти и файла. |
| `buf` | Вид индекса, порядок обхода и позиция n выбирают объект. Структура info или буфер заданной ёмкости получает его метаданные/имя; fields выбирает состав сведений. |
| `buffer`, `buf`, `lang_type`, `type_size`, `type_class`, `str`, `len`, `text` | Данные атрибута/dataset или текстовое описание типа. Буфер get/read принимает значения; set/make получает исходные значения. Type_size/type_class возвращают описание элемента. |

- [`document\hdf5\H5LTdtype_to_text`](../../docs/core_catalog/bindings/document.lm2#L47105)

  ------------------------------------------------------------------------- Given an HDF5 datatype identifier, this function creates a description of this datatype in `lang_type` language format. A preliminary H5LTdtype_to_text() call can be made to determine the size of the buffer needed with a NULL passed in for `str.` This value is returned as `len.` That value can then be assigned to len for a second H5Ttype_to_text() call, which will retrieve the actual text description for the datatype.

  **Результат:** \herr_t

  Success: 0, Failure: -1

  Comments:

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5LTdtype_to_text(dtype := input_dtype; str := input_str; lang_type := input_lang_type; len := input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5LT.c:2158](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L2158) · [H5LTpublic.h:1433](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L1433)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_76e76a58f8573b0f).

- [`document\hdf5\H5LTfind_dataset`](../../docs/core_catalog/bindings/document.lm2#L41672)

  ------------------------------------------------------------------------- H5LTfind_dataset() determines whether a dataset named name exists in the group specified by `loc_id.`

  **Результат:** \htri_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5LTfind_dataset(loc_id := input_loc_id; name := input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5LT.c:1254](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L1254) · [H5LTpublic.h:628](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L628)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_ced92ca3a309c0dc).

- [`document\hdf5\H5LTget_dataset_info`](../../docs/core_catalog/bindings/document.lm2#L42723)

  ------------------------------------------------------------------------- H5LTget_dataset_info() retrieves information about a dataset named `dset_name` attached to the object `loc_id.`

  **Результат:** \herr_t

  Success: 0, Failure: -1
  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5LTget_dataset_info(loc_id := input_loc_id; dset_name := input_dset_name; dims := input_dims; type_class := input_type_class; type_size := input_type_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5LT.c:1129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L1129) · [H5LTpublic.h:604](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L604)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_05ab50527db9faa1).

- [`document\hdf5\H5LTget_dataset_ndims`](../../docs/core_catalog/bindings/document.lm2#L44889)

  ------------------------------------------------------------------------- H5LTget_dataset_ndims() gets the dimensionality of a dataset named `dset_name` exists attached to the object `loc_id.`

  **Результат:** \herr_t

  Success: 0, Failure: -1

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5LTget_dataset_ndims(loc_id := input_loc_id; dset_name := input_dset_name; rank := input_rank)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5LT.c:1077](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L1077) · [H5LTpublic.h:585](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L585)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_80dc1dcb031e24da).

- [`document\hdf5\H5LTmake_dataset`](../../docs/core_catalog/bindings/document.lm2#L44130)

  ------------------------------------------------------------------------- H5LTmake_dataset() creates and writes a dataset named dset_name attached to the object specified by the identifier `loc_id.`

  **Результат:** \herr_t

  Success: 0, Failure: -1

  Comments:

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5LTmake_dataset(loc_id := input_loc_id; dset_name := input_dset_name; rank := input_rank; dims := input_dims; type_id := input_type_id; buffer := input_buffer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5LT.c:555](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L555) · [H5LTpublic.h:196](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L196)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_6eda2c5be4da28c2).

- [`document\hdf5\H5LTmake_dataset_char`](../../docs/core_catalog/bindings/document.lm2#L44252)

  ------------------------------------------------------------------------- H5LTmake_dataset_char() creates and writes a dataset named `dset_name` attached to the object specified by the identifier `loc_id.`

  **Результат:** \herr_t

  Success: 0, Failure: -1

  Comments:

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5LTmake_dataset_char(loc_id := input_loc_id; dset_name := input_dset_name; rank := input_rank; dims := input_dims; buffer := input_buffer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5LT.c:574](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L574) · [H5LTpublic.h:227](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L227)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_fa8d161b7159f7fc).

- [`document\hdf5\H5LTmake_dataset_double`](../../docs/core_catalog/bindings/document.lm2#L41888)

  ------------------------------------------------------------------------- H5LTmake_dataset_double() creates and writes a dataset named `dset_name` attached to the object specified by the identifier `loc_id.`

  **Результат:** \herr_t

  Success: 0, Failure: -1

  Comments:

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5LTmake_dataset_double(loc_id := input_loc_id; dset_name := input_dset_name; rank := input_rank; dims := input_dims; buffer := input_buffer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5LT.c:664](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L664) · [H5LTpublic.h:357](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L357)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_848dfc13a3d020fa).

- [`document\hdf5\H5LTmake_dataset_float`](../../docs/core_catalog/bindings/document.lm2#L44348)

  ------------------------------------------------------------------------- H5LTmake_dataset_float() creates and writes a dataset named `dset_name` attached to the object specified by the identifier `loc_id.`

  **Результат:** \herr_t

  Success: 0, Failure: -1

  Comments:

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5LTmake_dataset_float(loc_id := input_loc_id; dset_name := input_dset_name; rank := input_rank; dims := input_dims; buffer := input_buffer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5LT.c:646](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L646) · [H5LTpublic.h:329](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L329)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_5fa14e7bd95198f3).

- [`document\hdf5\H5LTmake_dataset_int`](../../docs/core_catalog/bindings/document.lm2#L42103)

  ------------------------------------------------------------------------- H5LTmake_dataset_int() creates and writes a dataset named `dset_name` attached to the object specified by the identifier `loc_id.`

  **Результат:** \herr_t

  Success: 0, Failure: -1

  Comments:

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5LTmake_dataset_int(loc_id := input_loc_id; dset_name := input_dset_name; rank := input_rank; dims := input_dims; buffer := input_buffer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5LT.c:610](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L610) · [H5LTpublic.h:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L276)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_f1527de2a930f5f4).

- [`document\hdf5\H5LTmake_dataset_long`](../../docs/core_catalog/bindings/document.lm2#L44551)

  ------------------------------------------------------------------------- H5LTmake_dataset_long() creates and writes a dataset named `dset_name` attached to the object specified by the identifier `loc_id.`

  **Результат:** \herr_t

  Success: 0, Failure: -1

  Comments:

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5LTmake_dataset_long(loc_id := input_loc_id; dset_name := input_dset_name; rank := input_rank; dims := input_dims; buffer := input_buffer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5LT.c:628](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L628) · [H5LTpublic.h:304](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L304)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_68943f2e03b7ca89).

- [`document\hdf5\H5LTmake_dataset_short`](../../docs/core_catalog/bindings/document.lm2#L43734)

  ------------------------------------------------------------------------- H5LTmake_dataset_short() creates and writes a dataset named `dset_name` attached to the object specified by the identifier `loc_id.`

  **Результат:** \herr_t

  Success: 0, Failure: -1

  Comments:

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5LTmake_dataset_short(loc_id := input_loc_id; dset_name := input_dset_name; rank := input_rank; dims := input_dims; buffer := input_buffer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5LT.c:592](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L592) · [H5LTpublic.h:251](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L251)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_1b49e2cd8bef478f).

- [`document\hdf5\H5LTmake_dataset_string`](../../docs/core_catalog/bindings/document.lm2#L42244)

  ------------------------------------------------------------------------- H5LTmake_dataset_string() creates and writes a dataset named `dset_name` attached to the object specified by the identifier `loc_id.`

  **Результат:** \herr_t

  Success: 0, Failure: -1

  Comments:

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5LTmake_dataset_string(loc_id := input_loc_id; dset_name := input_dset_name; buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5LT.c:683](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L683) · [H5LTpublic.h:385](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L385)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_d3c935d2809ba84e).

- [`document\hdf5\H5LTopen_file_image`](../../docs/core_catalog/bindings/document.lm2#L52717)

  ------------------------------------------------------------------------- H5LTopen_file_image() opens the HDF5 file image that is located in system memory at the address indicated by buf_ptr of size `buf_size.` H5LTopen_file_image() opens a file image with the Core driver, #H5FD_CORE.

  **Результат:** Returns a file identifier if successful;
  otherwise returns a negative value.

  File identifier, Failure: -1

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5LTopen_file_image(buf_ptr := input_buf_ptr; buf_size := input_buf_size; flags := input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5LT.c:753](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L753) · [H5LTpublic.h:1595](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L1595)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_a5cef3082d4434b9).

- [`document\hdf5\H5LTpath_valid`](../../docs/core_catalog/bindings/document.lm2#L43872)

  ------------------------------------------------------------------------- H5LTpath_valid() checks the validity of `path` relative to the identifier of an object, `loc_id.` Optionally, check_object_valid can be set to determine whether the final component of `path` resolves to an HDF5 object; if not, the final component is a dangling link.

  **Результат:** Upon success:
  If `check_object_valid` is set to `FALSE`:
  Returns `TRUE` if the path is valid;
  otherwise returns `FALSE.`
  If `check_object_valid` is set to `TRUE`:
  Returns `TRUE` if the path is valid and
  resolves to an HDF5 object;
  otherwise returns `FALSE.`

  Upon error, returns a negative value.

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5LTpath_valid(loc_id := input_loc_id; path := input_path; check_object_valid := input_check_object_valid)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5LTpublic.h:1500](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L1500) · [H5LTpublic.h:1586](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L1586)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_bc10a94b9eb508c7).

- [`document\hdf5\H5LTread_dataset`](../../docs/core_catalog/bindings/document.lm2#L44080)

  ------------------------------------------------------------------------- H5LTread_dataset() reads a dataset named `dset_name` attached to the object specified by the identifier `loc_id.`

  **Результат:** \herr_t

  Success: 0, Failure: -1

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5LTread_dataset(loc_id := input_loc_id; dset_name := input_dset_name; type_id := input_type_id; buffer := input_buffer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5LT.c:916](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L916) · [H5LTpublic.h:413](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L413)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_d57659bc48ceda35).

- [`document\hdf5\H5LTread_dataset_char`](../../docs/core_catalog/bindings/document.lm2#L44815)

  ------------------------------------------------------------------------- H5LTread_dataset_char() reads a dataset named `dset_name` attached to the object specified by the identifier `loc_id.` The HDF5 datatype is #H5T_NATIVE_CHAR.

  **Результат:** \herr_t

  Success: 0, Failure: -1

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5LTread_dataset_char(loc_id := input_loc_id; dset_name := input_dset_name; buffer := input_buffer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5LT.c:932](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L932) · [H5LTpublic.h:438](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L438)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_bba673e5a4e2b9ad).

- [`document\hdf5\H5LTread_dataset_double`](../../docs/core_catalog/bindings/document.lm2#L44834)

  ------------------------------------------------------------------------- H5LTread_dataset_double() reads a dataset named `dset_name` attached to the object specified by the identifier `loc_id.` The HDF5 datatype is #H5T_NATIVE_DOUBLE.

  **Результат:** \herr_t

  Success: 0, Failure: -1

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5LTread_dataset_double(loc_id := input_loc_id; dset_name := input_dset_name; buffer := input_buffer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5LT.c:1012](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L1012) · [H5LTpublic.h:538](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L538)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_abff021d2f55fd41).

- [`document\hdf5\H5LTread_dataset_float`](../../docs/core_catalog/bindings/document.lm2#L44853)

  ------------------------------------------------------------------------- H5LTread_dataset_float() reads a dataset named `dset_name` attached to the object specified by the identifier `loc_id.` The HDF5 datatype is #H5T_NATIVE_FLOAT.

  **Результат:** \herr_t

  Success: 0, Failure: -1

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5LTread_dataset_float(loc_id := input_loc_id; dset_name := input_dset_name; buffer := input_buffer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5LT.c:996](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L996) · [H5LTpublic.h:517](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L517)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_592ac9f53696884a).

- [`document\hdf5\H5LTread_dataset_int`](../../docs/core_catalog/bindings/document.lm2#L44872)

  ------------------------------------------------------------------------- H5LTread_dataset_int() reads a dataset named `dset_name` attached to the object specified by the identifier `loc_id.` The HDF5 datatype is #H5T_NATIVE_INT.

  **Результат:** \herr_t

  Success: 0, Failure: -1

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5LTread_dataset_int(loc_id := input_loc_id; dset_name := input_dset_name; buffer := input_buffer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5LT.c:964](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L964) · [H5LTpublic.h:476](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L476)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_3b9981bbd1536d56).

- [`document\hdf5\H5LTread_dataset_long`](../../docs/core_catalog/bindings/document.lm2#L44759)

  ------------------------------------------------------------------------- H5LTread_dataset_long() reads a dataset named `dset_name` attached to the object specified by the identifier `loc_id.` The HDF5 datatype is #H5T_NATIVE_LONG.

  **Результат:** \herr_t

  Success: 0, Failure: -1

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5LTread_dataset_long(loc_id := input_loc_id; dset_name := input_dset_name; buffer := input_buffer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5LT.c:980](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L980) · [H5LTpublic.h:498](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L498)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_ee4c7fd88887449e).

- [`document\hdf5\H5LTread_dataset_short`](../../docs/core_catalog/bindings/document.lm2#L44778)

  ------------------------------------------------------------------------- H5LTread_dataset_short() reads a dataset named `dset_name` attached to the object specified by the identifier `loc_id.` The HDF5 datatype is #H5T_NATIVE_SHORT.

  **Результат:** \herr_t

  Success: 0, Failure: -1

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5LTread_dataset_short(loc_id := input_loc_id; dset_name := input_dset_name; buffer := input_buffer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5LT.c:948](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L948) · [H5LTpublic.h:457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L457)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_f3d16f9eb41757bd).

- [`document\hdf5\H5LTread_dataset_string`](../../docs/core_catalog/bindings/document.lm2#L44797)

  ------------------------------------------------------------------------- H5LTread_dataset_string() reads a dataset named `dset_name` attached to the object specified by the identifier `loc_id.` The HDF5 datatype is #H5T_C_S1.

  **Результат:** \herr_t

  Success: 0, Failure: -1

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5LTread_dataset_string(loc_id := input_loc_id; dset_name := input_dset_name; buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5LT.c:1028](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L1028) · [H5LTpublic.h:559](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L559)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_4c45d6cd9120afc6).

- [`document\hdf5\H5LTtext_to_dtype`](../../docs/core_catalog/bindings/document.lm2#L49473)

  ------------------------------------------------------------------------- Given a text description of a datatype, this function creates an HDF5 datatype and returns the datatype identifier. The text description of the datatype has to comply with the lang_type definition of HDF5 datatypes. Currently, only the DDL(#H5LT_DDL) is supported. The complete DDL definition of HDF5 datatypes can be found in the `SPEC` chapter of the HDF5 User's Guide</a>.

  **Результат:** Returns the datatype identifier(non-negative) if successful;
  otherwise returns a negative value.

  Success: 0, Failure: -1

  Comments:

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5LTtext_to_dtype(text := input_text; lang_type := input_lang_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5LT.c:1862](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L1862) · [H5LTpublic.h:1402](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L1402)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_8ef6f99b43fffd97).

[Все группы операторов](../operators.ru.md) · [Иерархические научные данные](document-hdf5.ru.md)
