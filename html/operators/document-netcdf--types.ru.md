# Типы и составные значения

Типы и составные значения — библиотека netCDF.

[Все группы операторов](../operators.ru.md) · [Многомерные научные данные](document-netcdf.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\netcdf`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| netCDF | [Справка](../../docs/core_catalog/bindings/scientific_formats_netcdf.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L63547) | Чтение и запись научных массивов, размерностей, переменных и метаданных. |

<a id="purpose-types"></a>
## Типы и составные значения

Пользовательские типы описывают compound, enum, opaque и значения переменной длины. Тип задают до объявления использующих его переменных; запросы возвращают размер и состав описания.

### Составные типы и поля

| Аргументы | Назначение и использование |
| --- | --- |
| `ncid` | Идентификатор файла/группы и, при работе с данными, переменной. Суффиксы in/out различают источник и назначение копирования. |
| `name` | Имя объекта/атрибута или путь к файлу. При inq имя используется для поиска либо заполняется результатом, как указано в сигнатуре метода. |
| `xtype`, `xtypeid`, `typeidp` | Тип хранимого или передаваемого значения. Аргументы с окончанием p возвращают идентификатор типа там, где метод его создаёт/запрашивает. |
| `fieldid`, `sizep`, `nfieldsp`, `field_typeid`, `field_typeidp`, `offset`, `offsetp`, `dim_sizes` | Размер compound, номер/тип поля, его байтовое смещение и форма array-поля. Def/insert получает описание, inq возвращает его через соответствующие места. |

- [`document\netcdf\NC_NOTNC4_def_compound`](../../docs/core_catalog/bindings/document.lm2#L71119)

  Not implemented for a dispatch table.

  **Результат:** ::NC_ENOTNC4 Not implemented for a dispatch table.

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\NC_NOTNC4_def_compound(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dnotnc4.c:195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dnotnc4.c#L195) · [netcdf_dispatch.h.in:198](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L198)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_c0529f17f8dc8680).

- [`document\netcdf\NC_NOTNC4_inq_compound_field`](../../docs/core_catalog/bindings/document.lm2#L65471)

  Not implemented for a dispatch table.

  **Результат:** ::NC_ENOTNC4 Not implemented for a dispatch table.

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\NC_NOTNC4_inq_compound_field(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4; arg5 := input_arg5; arg6 := input_arg6; arg7 := input_arg7; arg8 := input_arg8)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dnotnc4.c:253](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dnotnc4.c#L253) · [netcdf_dispatch.h.in:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L203)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_3ec35f1c12418fed).

- [`document\netcdf\NC_NOTNC4_inq_compound_fieldindex`](../../docs/core_catalog/bindings/document.lm2#L65286)

  Not implemented for a dispatch table.

  **Результат:** ::NC_ENOTNC4 Not implemented for a dispatch table.

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\NC_NOTNC4_inq_compound_fieldindex(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dnotnc4.c:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dnotnc4.c#L276) · [netcdf_dispatch.h.in:205](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L205)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_ea5393407a92a016).

- [`document\netcdf\NC_NOTNC4_insert_array_compound`](../../docs/core_catalog/bindings/document.lm2#L65241)

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\NC_NOTNC4_insert_array_compound(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4; arg5 := input_arg5; arg6 := input_arg6; arg7 := input_arg7)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [netcdf_dispatch.h.in:200](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L200)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_09aedf363e5a516b).

- [`document\netcdf\NC_NOTNC4_insert_compound`](../../docs/core_catalog/bindings/document.lm2#L65158)

  Not implemented for a dispatch table.

  **Результат:** ::NC_ENOTNC4 Not implemented for a dispatch table.

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\NC_NOTNC4_insert_compound(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4; arg5 := input_arg5)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dnotnc4.c:212](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dnotnc4.c#L212) · [netcdf_dispatch.h.in:199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L199)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_1f5fa5bd082cc381).

- [`document\netcdf\nc_def_compound`](../../docs/core_catalog/bindings/document.lm2#L71151)

  Create a compound type.

  **Результат:** ::NC_NOERR No error.
  ::NC_EBADID Bad `ncid`.
  ::NC_EBADTYPE Bad type id.
  ::NC_ENAMEINUSE That name is in use.
  ::NC_EMAXNAME Name exceeds max length NC_MAX_NAME.
  ::NC_EBADNAME Name contains illegal characters.
  ::NC_ESTRICTNC3 Attempting a netCDF-4 operation on a netCDF-3 file.
  ::NC_ENOTNC4 This file was created with the strict netcdf-3 flag, therefore netcdf-4 operations are not allowed. (see nc_open).
  ::NC_EHDFERR An error was reported by the HDF5 layer.
  ::NC_EPERM Attempt to write to a read-only file.
  ::NC_ENOTINDEFINE Not in define mode.

  **Пример из документации:**

  ```c
  struct s1
  {
  int i1;
  int i2;
  };
  struct s1 data[DIM_LEN], data_in[DIM_LEN];

  if (nc_create(FILE_NAME, NC_NETCDF4, &ncid)) ERR;
  if (nc_def_compound(ncid, sizeof(struct s1), SVC_REC, &typeid)) ERR;
  if (nc_insert_compound(ncid, typeid, BATTLES_WITH_KLINGONS,
  HOFFSET(struct s1, i1), NC_INT)) ERR;
  if (nc_insert_compound(ncid, typeid, DATES_WITH_ALIENS,
  HOFFSET(struct s1, i2), NC_INT)) ERR;
  if (nc_def_dim(ncid, STARDATE, DIM_LEN, &dimid)) ERR;
  if (nc_def_var(ncid, SERVICE_RECORD, typeid, 1, dimids, &varid)) ERR;
  if (nc_put_var(ncid, varid, data)) ERR;
  if (nc_close(ncid)) ERR;
  ```

  Example included in the pinned source documentation; not executed here.

  Источник: [dcompound.c:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dcompound.c#L14) · [netcdf.h:730](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L730)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_fb1b34b00856f485).

- [`document\netcdf\nc_inq_compound`](../../docs/core_catalog/bindings/document.lm2#L65801)

  Get the name, size, and number of fields in a compound type.

  **Результат:** ::NC_NOERR No error.
  ::NC_EBADID Bad `ncid`.
  ::NC_EBADTYPE Bad type id.
  ::NC_ENOTNC4 Not a netCDF-4 file, or classic model enabled.
  ::NC_EHDFERR An error was reported by the HDF5 layer.

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\nc_inq_compound(ncid := input_ncid; xtype := input_xtype; name := input_name; sizep := input_sizep; nfieldsp := input_nfieldsp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dcompound.c:151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dcompound.c#L151) · [netcdf.h:753](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L753)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_02bd18884575dc28).

- [`document\netcdf\nc_inq_compound_field`](../../docs/core_catalog/bindings/document.lm2#L65497)

  Given the xtype and the fieldid, get all info about it.

  **Результат:** ::NC_NOERR No error.
  ::NC_EBADID Bad `ncid`.
  ::NC_EBADTYPE Bad type id.
  ::NC_ENOTNC4 Not a netCDF-4 file, or classic model enabled.
  ::NC_EHDFERR An error was reported by the HDF5 layer.

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\nc_inq_compound_field(ncid := input_ncid; xtype := input_xtype; fieldid := input_fieldid; name := input_name; offsetp := input_offsetp; field_typeidp := input_field_typeidp; ndimsp := input_ndimsp; dim_sizesp := input_dim_sizesp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dcompound.c:254](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dcompound.c#L254) · [netcdf.h:770](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L770)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_2c0a321b6a32f2cb).

- [`document\netcdf\nc_inq_compound_fielddim_sizes`](../../docs/core_catalog/bindings/document.lm2#L65517)

  Given the xtype and the fieldid, get the sizes of dimensions for that field. User must have allocated storage for the dim_sizes.

  **Результат:** ::NC_NOERR No error.
  ::NC_EBADID Bad `ncid`.
  ::NC_EBADTYPE Bad type id.
  ::NC_ENOTNC4 Not a netCDF-4 file, or classic model enabled.
  ::NC_EHDFERR An error was reported by the HDF5 layer.

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\nc_inq_compound_fielddim_sizes(ncid := input_ncid; xtype := input_xtype; fieldid := input_fieldid; dim_sizes := input_dim_sizes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dcompound.c:422](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dcompound.c#L422) · [netcdf.h:802](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L802)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_dbb5c725bbf61d55).

- [`document\netcdf\nc_inq_compound_fieldindex`](../../docs/core_catalog/bindings/document.lm2#L65304)

  Given the xtype and the name, get the fieldid.

  **Результат:** ::NC_NOERR No error.
  ::NC_EBADID Bad `ncid`.
  ::NC_EBADTYPE Bad type id.
  ::NC_ENOTNC4 Not a netCDF-4 file, or classic model enabled.
  ::NC_EHDFERR An error was reported by the HDF5 layer.

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\nc_inq_compound_fieldindex(ncid := input_ncid; xtype := input_xtype; name := input_name; fieldidp := input_fieldidp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dcompound.c:454](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dcompound.c#L454) · [netcdf.h:781](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L781)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_1932aab50827f7b0).

- [`document\netcdf\nc_inq_compound_fieldname`](../../docs/core_catalog/bindings/document.lm2#L65405)

  Given the typeid and the fieldid, get the name.

  **Результат:** ::NC_NOERR No error.
  ::NC_EBADID Bad `ncid`.
  ::NC_EBADTYPE Bad type id.
  ::NC_ENOTNC4 Not a netCDF-4 file, or classic model enabled.
  ::NC_EHDFERR An error was reported by the HDF5 layer.

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\nc_inq_compound_fieldname(ncid := input_ncid; xtype := input_xtype; fieldid := input_fieldid; name := input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dcompound.c:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dcompound.c#L300) · [netcdf.h:776](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L776)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_284a4a419836baf3).

- [`document\netcdf\nc_inq_compound_fieldndims`](../../docs/core_catalog/bindings/document.lm2#L65535)

  Given the xtype and the fieldid, get the number of dimensions for that field (scalars are 0).

  **Результат:** ::NC_NOERR No error.
  ::NC_EBADID Bad `ncid`.
  ::NC_EBADTYPE Bad type id.
  ::NC_ENOTNC4 Not a netCDF-4 file, or classic model enabled.
  ::NC_EHDFERR An error was reported by the HDF5 layer.

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\nc_inq_compound_fieldndims(ncid := input_ncid; xtype := input_xtype; fieldid := input_fieldid; ndimsp := input_ndimsp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dcompound.c:392](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dcompound.c#L392) · [netcdf.h:796](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L796)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_5dd4fa198932f6e2).

- [`document\netcdf\nc_inq_compound_fieldoffset`](../../docs/core_catalog/bindings/document.lm2#L65554)

  Given the xtype and fieldid, get the offset.

  **Результат:** ::NC_NOERR No error.
  ::NC_EBADID Bad `ncid`.
  ::NC_EBADTYPE Bad type id.
  ::NC_ENOTNC4 Not a netCDF-4 file, or classic model enabled.
  ::NC_EHDFERR An error was reported by the HDF5 layer.

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\nc_inq_compound_fieldoffset(ncid := input_ncid; xtype := input_xtype; fieldid := input_fieldid; offsetp := input_offsetp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dcompound.c:332](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dcompound.c#L332) · [netcdf.h:786](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L786)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_84f872b9aab055e9).

- [`document\netcdf\nc_inq_compound_fieldtype`](../../docs/core_catalog/bindings/document.lm2#L65386)

  Given the xtype and the fieldid, get the type of that field.

  **Результат:** ::NC_NOERR No error.
  ::NC_EBADID Bad `ncid`.
  ::NC_EBADTYPE Bad type id.
  ::NC_ENOTNC4 Not a netCDF-4 file, or classic model enabled.
  ::NC_EHDFERR An error was reported by the HDF5 layer.

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\nc_inq_compound_fieldtype(ncid := input_ncid; xtype := input_xtype; fieldid := input_fieldid; field_typeidp := input_field_typeidp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dcompound.c:362](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dcompound.c#L362) · [netcdf.h:791](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L791)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_93b2711016c43f97).

- [`document\netcdf\nc_inq_compound_name`](../../docs/core_catalog/bindings/document.lm2#L65618)

  Get the name of a compound type.

  **Результат:** ::NC_NOERR No error.
  ::NC_EBADID Bad `ncid`.
  ::NC_EBADTYPE Bad type id.
  ::NC_ENOTNC4 Not a netCDF-4 file, or classic model enabled.
  ::NC_EHDFERR An error was reported by the HDF5 layer.

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\nc_inq_compound_name(ncid := input_ncid; xtype := input_xtype; name := input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dcompound.c:185](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dcompound.c#L185) · [netcdf.h:758](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L758)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_8d039cb798dfd153).

- [`document\netcdf\nc_inq_compound_nfields`](../../docs/core_catalog/bindings/document.lm2#L65818)

  Get the number of fields in this compound type.

  **Результат:** ::NC_NOERR No error.
  ::NC_EBADID Bad `ncid`.
  ::NC_EBADTYPE Bad type id.
  ::NC_ENOTNC4 Not a netCDF-4 file, or classic model enabled.
  ::NC_EHDFERR An error was reported by the HDF5 layer.

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\nc_inq_compound_nfields(ncid := input_ncid; xtype := input_xtype; nfieldsp := input_nfieldsp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dcompound.c:231](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dcompound.c#L231) · [netcdf.h:766](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L766)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_450c277f1ebd0c3f).

- [`document\netcdf\nc_inq_compound_size`](../../docs/core_catalog/bindings/document.lm2#L65834)

  Get the size of a compound type.

  **Результат:** ::NC_NOERR No error.
  ::NC_EBADID Bad `ncid`.
  ::NC_EBADTYPE Bad type id.
  ::NC_ENOTNC4 Not a netCDF-4 file, or classic model enabled.
  ::NC_EHDFERR An error was reported by the HDF5 layer.

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\nc_inq_compound_size(ncid := input_ncid; xtype := input_xtype; sizep := input_sizep)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dcompound.c:208](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dcompound.c#L208) · [netcdf.h:762](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L762)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_0ca9c5eb5fd63b37).

- [`document\netcdf\nc_insert_array_compound`](../../docs/core_catalog/bindings/document.lm2#L65268)

  Insert a named array into a compound type.

  **Результат:** ::NC_NOERR No error.
  ::NC_EBADID Bad `ncid`.
  ::NC_EBADTYPE Bad type id.
  ::NC_ENAMEINUSE That name is in use.
  ::NC_EMAXNAME Name exceeds max length NC_MAX_NAME.
  ::NC_EBADNAME Name contains illegal characters.
  ::NC_ESTRICTNC3 Attempting a netCDF-4 operation on a netCDF-3 file.
  ::NC_ENOTNC4 Not a netCDF-4 file, or classic model enabled.
  ::NC_EHDFERR An error was reported by the HDF5 layer.
  ::NC_EPERM Attempt to write to a read-only file.
  ::NC_ENOTINDEFINE Not in define mode.

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\nc_insert_array_compound(ncid := input_ncid; xtype := input_xtype; name := input_name; offset := input_offset; field_typeid := input_field_typeid; ndims := input_ndims; dim_sizes := input_dim_sizes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dcompound.c:109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dcompound.c#L109) · [netcdf.h:739](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L739)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_ddb5678aa282b3be).

- [`document\netcdf\nc_insert_compound`](../../docs/core_catalog/bindings/document.lm2#L65180)

  Insert a named field into a compound type.

  **Результат:** ::NC_NOERR No error.
  ::NC_EBADID Bad `ncid`.
  ::NC_EBADTYPE Bad type id.
  ::NC_ENAMEINUSE That name is in use.
  ::NC_EMAXNAME Name exceeds max length NC_MAX_NAME.
  ::NC_EBADNAME Name contains illegal characters.
  ::NC_ENOTNC4 Not a netCDF-4 file, or classic model enabled.
  ::NC_EHDFERR An error was reported by the HDF5 layer.
  ::NC_EPERM Attempt to write to a read-only file.
  ::NC_ENOTINDEFINE Not in define mode.

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\nc_insert_compound(ncid := input_ncid; xtype := input_xtype; name := input_name; offset := input_offset; field_typeid := input_field_typeid)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dcompound.c:72](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dcompound.c#L72) · [netcdf.h:734](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L734)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_b55ba291b249d9c0).

- [`document\netcdf\ncaux_abort_compound`](../../docs/core_catalog/bindings/document.lm2#L71566)

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\ncaux_abort_compound(tag := input_tag)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [netcdf_aux.h:95](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_aux.h#L95)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_3f018a55c4a7a61b).

- [`document\netcdf\ncaux_begin_compound`](../../docs/core_catalog/bindings/document.lm2#L64837)

  This code is a variant of the H5detect.c code from HDF5. Author: D. Heimbigner 10/7/2008

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\ncaux_begin_compound(ncid := input_ncid; name := input_name; alignmode := input_alignmode; tag := input_tag)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [daux.c:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/daux.c#L66) · [netcdf_aux.h:93](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_aux.h#L93)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_6f1f0a9d2b089e33).

- [`document\netcdf\ncaux_end_compound`](../../docs/core_catalog/bindings/document.lm2#L71256)

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\ncaux_end_compound(tag := input_tag; xtypeid := input_xtypeid)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [netcdf_aux.h:94](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_aux.h#L94)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_eb68850278fc5773).

### Перечисления

| Аргументы | Назначение и использование |
| --- | --- |
| `ncid` | Идентификатор файла/группы и, при работе с данными, переменной. Суффиксы in/out различают источник и назначение копирования. |
| `name` | Имя объекта/атрибута или путь к файлу. При inq имя используется для поиска либо заполняется результатом, как указано в сигнатуре метода. |
| `xtype`, `typeidp`, `base_typeid`, `base_nc_typep` | Тип хранимого или передаваемого значения. Аргументы с окончанием p возвращают идентификатор типа там, где метод его создаёт/запрашивает. |
| `value`, `base_typeid`, `base_nc_typep`, `base_sizep`, `num_membersp`, `identifier`, `idx` | Базовый целочисленный тип enum, имя и значение элемента либо его индекс. Запросы отдельно возвращают размер базового типа и число элементов. |

- [`document\netcdf\NC_NOTNC4_def_enum`](../../docs/core_catalog/bindings/document.lm2#L65117)

  Not implemented for a dispatch table.

  **Результат:** ::NC_ENOTNC4 Not implemented for a dispatch table.

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\NC_NOTNC4_def_enum(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dnotnc4.c:331](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dnotnc4.c#L331) · [netcdf_dispatch.h.in:209](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L209)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_e38cdd833fbfd494).

- [`document\netcdf\NC_NOTNC4_inq_enum_ident`](../../docs/core_catalog/bindings/document.lm2#L65081)

  Not implemented for a dispatch table.

  **Результат:** ::NC_ENOTNC4 Not implemented for a dispatch table.

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\NC_NOTNC4_inq_enum_ident(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dnotnc4.c:350](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dnotnc4.c#L350) · [netcdf_dispatch.h.in:212](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L212)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_297595b3a5ff39cf).

- [`document\netcdf\NC_NOTNC4_inq_enum_member`](../../docs/core_catalog/bindings/document.lm2#L65425)

  Not implemented for a dispatch table.

  **Результат:** ::NC_ENOTNC4 Not implemented for a dispatch table.

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\NC_NOTNC4_inq_enum_member(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4; arg5 := input_arg5)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dnotnc4.c:367](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dnotnc4.c#L367) · [netcdf_dispatch.h.in:211](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L211)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_b856df72b2e345ec).

- [`document\netcdf\NC_NOTNC4_insert_enum`](../../docs/core_catalog/bindings/document.lm2#L65198)

  Not implemented for a dispatch table.

  **Результат:** ::NC_ENOTNC4 Not implemented for a dispatch table.

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\NC_NOTNC4_insert_enum(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dnotnc4.c:386](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dnotnc4.c#L386) · [netcdf_dispatch.h.in:210](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L210)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_904759afdb0b14f5).

- [`document\netcdf\nc_def_enum`](../../docs/core_catalog/bindings/document.lm2#L65138)

  Create an enum type. Provide a base type and a name. At the moment only ints are accepted as base types.

  **Результат:** ::NC_NOERR No error.
  ::NC_EBADID Bad `ncid`.
  ::NC_EBADTYPE Bad type id.
  ::NC_ENOTNC4 Not a netCDF-4 file, or classic model enabled.
  ::NC_EHDFERR An error was reported by the HDF5 layer.
  ::NC_ENAMEINUSE That name is in use.
  ::NC_EMAXNAME Name exceeds max length NC_MAX_NAME.
  ::NC_EBADNAME Name contains illegal characters.
  ::NC_EPERM Attempt to write to a read-only file.
  ::NC_ENOTINDEFINE Not in define mode.

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\nc_def_enum(ncid := input_ncid; base_typeid := input_base_typeid; name := input_name; typeidp := input_typeidp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [denum.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/denum.c#L13) · [netcdf.h:854](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L854)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_7fb5e3d705f4c8e8).

- [`document\netcdf\nc_inq_enum`](../../docs/core_catalog/bindings/document.lm2#L65642)

  Get information about an enum type: its name, base type and the number of members defined.

  **Результат:** ::NC_NOERR No error.
  ::NC_EBADID Bad `ncid`.
  ::NC_EBADTYPE Bad type id.
  ::NC_ENOTNC4 Not a netCDF-4 file, or classic model enabled.
  ::NC_EHDFERR An error was reported by the HDF5 layer.

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\nc_inq_enum(ncid := input_ncid; xtype := input_xtype; name := input_name; base_nc_typep := input_base_nc_typep; base_sizep := input_base_sizep; num_membersp := input_num_membersp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [denum.c:81](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/denum.c#L81) · [netcdf.h:866](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L866)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_a7eb2eaed65a7fdd).

- [`document\netcdf\nc_inq_enum_ident`](../../docs/core_catalog/bindings/document.lm2#L65099)

  If value is zero and there is no matching ident, then return _UNDEFINED

  **Результат:** ::NC_NOERR No error.
  ::NC_EBADID Bad `ncid`.
  ::NC_EBADTYPE Bad type id.
  ::NC_ENOTNC4 Not a netCDF-4 file, or classic model enabled.
  ::NC_EHDFERR An error was reported by the HDF5 layer.

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\nc_inq_enum_ident(ncid := input_ncid; xtype := input_xtype; value := input_value; identifier := input_identifier)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [denum.c:149](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/denum.c#L149) · [netcdf.h:880](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L880)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_cfa299fabc452bd3).

- [`document\netcdf\nc_inq_enum_member`](../../docs/core_catalog/bindings/document.lm2#L65445)

  Get information about an enum member: a name and value. Name size will be <= NC_MAX_NAME.

  **Результат:** ::NC_NOERR No error.
  ::NC_EBADID Bad `ncid`.
  ::NC_EBADTYPE Bad type id.
  ::NC_ENOTNC4 Not a netCDF-4 file, or classic model enabled.
  ::NC_EHDFERR An error was reported by the HDF5 layer.

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\nc_inq_enum_member(ncid := input_ncid; xtype := input_xtype; idx := input_idx; name := input_name; value := input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [denum.c:118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/denum.c#L118) · [netcdf.h:872](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L872)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_49a95f21947059f5).

- [`document\netcdf\nc_insert_enum`](../../docs/core_catalog/bindings/document.lm2#L65219)

  Insert a named value into an enum type. The value must fit within the size of the enum type, the name size must be <= NC_MAX_NAME.

  **Результат:** ::NC_NOERR No error.
  ::NC_EBADID Bad `ncid`.
  ::NC_EBADTYPE Bad type id.
  ::NC_ENOTNC4 Not a netCDF-4 file, or classic model enabled.
  ::NC_EHDFERR An error was reported by the HDF5 layer.
  ::NC_ENAMEINUSE That name is in use.
  ::NC_EMAXNAME Name exceeds max length NC_MAX_NAME.
  ::NC_EBADNAME Name contains illegal characters.
  ::NC_EPERM Attempt to write to a read-only file.
  ::NC_ENOTINDEFINE Not in define mode.

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\nc_insert_enum(ncid := input_ncid; xtype := input_xtype; name := input_name; value := input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [denum.c:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/denum.c#L51) · [netcdf.h:860](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L860)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_a4d3e31cc08e79af).

### Переменная длина и opaque-значения

| Аргументы | Назначение и использование |
| --- | --- |
| `ncid` | Идентификатор файла/группы и, при работе с данными, переменной. Суффиксы in/out различают источник и назначение копирования. |
| `name` | Имя объекта/атрибута или путь к файлу. При inq имя используется для поиска либо заполняется результатом, как указано в сигнатуре метода. |
| `xtype`, `xtypep`, `base_typeid`, `base_nc_typep` | Тип хранимого или передаваемого значения. Аргументы с окончанием p возвращают идентификатор типа там, где метод его создаёт/запрашивает. |
| `size`, `sizep`, `vl`, `vlens`, `nelems`, `datum_sizep` | Размер opaque-типа или значения переменной длины. Vl/vlens задаёт одно значение или массив таких значений; nelems — число элементов массива. |

- [`document\netcdf\NC_NOTNC4_def_opaque`](../../docs/core_catalog/bindings/document.lm2#L71129)

  Not implemented for a dispatch table.

  **Результат:** ::NC_ENOTNC4 Not implemented for a dispatch table.

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\NC_NOTNC4_def_opaque(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dnotnc4.c:295](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dnotnc4.c#L295) · [netcdf_dispatch.h.in:213](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L213)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_cbdfc65f3d5e527c).

- [`document\netcdf\NC_NOTNC4_def_vlen`](../../docs/core_catalog/bindings/document.lm2#L64784)

  Not implemented for a dispatch table.

  **Результат:** ::NC_ENOTNC4 Not implemented for a dispatch table.

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\NC_NOTNC4_def_vlen(arg1 := input_arg1; arg2 := input_arg2; base_typeid := input_base_typeid; arg4 := input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dnotnc4.c:313](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dnotnc4.c#L313) · [netcdf_dispatch.h.in:206](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L206)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_52277822afabf028).

- [`document\netcdf\nc_def_opaque`](../../docs/core_catalog/bindings/document.lm2#L71171)

  Create an opaque type. Provide a size and a name.

  **Результат:** ::NC_NOERR No error.
  ::NC_EBADID Bad `ncid`.
  ::NC_EBADTYPE Bad type id.
  ::NC_ENOTNC4 Not a netCDF-4 file, or classic model enabled.
  ::NC_EHDFERR An error was reported by the HDF5 layer.
  ::NC_ENAMEINUSE That name is in use.
  ::NC_EMAXNAME Name exceeds max length NC_MAX_NAME.
  ::NC_EBADNAME Name contains illegal characters.
  ::NC_EPERM Attempt to write to a read-only file.
  ::NC_ENOTINDEFINE Not in define mode.

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\nc_def_opaque(ncid := input_ncid; size := input_size; name := input_name; xtypep := input_xtypep)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dopaque.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dopaque.c#L13) · [netcdf.h:888](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L888)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_69e2a39e28bf605e).

- [`document\netcdf\nc_def_vlen`](../../docs/core_catalog/bindings/document.lm2#L64805)

  Create a variable length type.

  **Результат:** ::NC_NOERR No error.
  ::NC_EBADID Bad `ncid`.
  ::NC_EBADTYPE Bad type id.
  ::NC_ENOTNC4 Not a netCDF-4 file, or classic model enabled.
  ::NC_EHDFERR An error was reported by the HDF5 layer.
  ::NC_ENAMEINUSE That name is in use.
  ::NC_EMAXNAME Name exceeds max length NC_MAX_NAME.
  ::NC_EBADNAME Name contains illegal characters.
  ::NC_EPERM Attempt to write to a read-only file.
  ::NC_ENOTINDEFINE Not in define mode.

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\nc_def_vlen(ncid := input_ncid; name := input_name; base_typeid := input_base_typeid; xtypep := input_xtypep)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dvlen.c:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvlen.c#L66) · [netcdf.h:820](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L820)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_ed142449a1d2aa02).

- [`document\netcdf\nc_free_vlen`](../../docs/core_catalog/bindings/document.lm2#L71658)

  This function is a special case of "nc_free_vlens" where nelem == 1

  **Результат:** ::NC_NOERR No error.

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\nc_free_vlen(vl := input_vl)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dvlen.c:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvlen.c#L51) · [netcdf.h:1858](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1858)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_74a7071b00924fa1).

- [`document\netcdf\nc_free_vlens`](../../docs/core_catalog/bindings/document.lm2#L71433)

  When you read an array of VLEN typed instances, the library will allocate the storage space for the data in each VLEN in the array (but not the array itself). That VLEN data must be freed eventually, so pass the pointer to the array plus the number of elements in the array to this function when you're done with the data, and it will free the all the VLEN instances. The caller is still responsible for free'ing the array itself, if it was dynamically allocated.

  **Результат:** ::NC_NOERR No error.

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\nc_free_vlens(nelems := input_nelems; vlens := input_vlens)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dvlen.c:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvlen.c#L14) · [netcdf.h:1842](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1842)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_8a7bd71771cf02ac).

- [`document\netcdf\nc_inq_opaque`](../../docs/core_catalog/bindings/document.lm2#L65686)

  Get information about an opaque type.

  **Результат:** ::NC_NOERR No error.
  ::NC_EBADID Bad `ncid`.
  ::NC_EBADTYPE Bad type id.
  ::NC_ENOTNC4 Not a netCDF-4 file, or classic model enabled.
  ::NC_EHDFERR An error was reported by the HDF5 layer.

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\nc_inq_opaque(ncid := input_ncid; xtype := input_xtype; name := input_name; sizep := input_sizep)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dopaque.c:41](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dopaque.c#L41) · [netcdf.h:892](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L892)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_523bfb96cafe9a3d).

- [`document\netcdf\nc_inq_vlen`](../../docs/core_catalog/bindings/document.lm2#L65708)

  Find out about a vlen.

  **Результат:** ::NC_NOERR No error.
  ::NC_EBADID Bad `ncid`.
  ::NC_EBADTYPE Bad type id.
  ::NC_ENOTNC4 Not a netCDF-4 file, or classic model enabled.
  ::NC_EHDFERR An error was reported by the HDF5 layer.

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\nc_inq_vlen(ncid := input_ncid; xtype := input_xtype; name := input_name; datum_sizep := input_datum_sizep; base_nc_typep := input_base_nc_typep)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dvlen.c:100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvlen.c#L100) · [netcdf.h:824](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L824)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_5960b084bdc24380).

### Копирование и освобождение значений

| Аргументы | Назначение и использование |
| --- | --- |
| `ncid` | Идентификатор файла/группы и, при работе с данными, переменной. Суффиксы in/out различают источник и назначение копирования. |
| `xtype`, `xtypeid` | Тип хранимого или передаваемого значения. Аргументы с окончанием p возвращают идентификатор типа там, где метод его создаёт/запрашивает. |
| `memory`, `count`, `nelems`, `copy`, `copyp`, `data` | Массив значений с числом элементов для глубокого копирования/освобождения. Copyp получает новый буфер; тип позволяет обработать вложенные строки и variable-length значения. |

- [`document\netcdf\nc_copy_data`](../../docs/core_catalog/bindings/document.lm2#L65325)

  Copy vector of arbitrary type instances. This recursively walks the top-level instances to copy any nested data such as vlen or strings or such.

  **Результат:** error code

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\nc_copy_data(ncid := input_ncid; xtypeid := input_xtypeid; memory := input_memory; count := input_count; copy := input_copy)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dinstance.c:157](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dinstance.c#L157) · [netcdf.h:1883](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1883)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_478c57de784adbac).

- [`document\netcdf\nc_copy_data_all`](../../docs/core_catalog/bindings/document.lm2#L65344)

  **Результат:** error code

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\nc_copy_data_all(ncid := input_ncid; xtypeid := input_xtypeid; memory := input_memory; count := input_count; copyp := input_copyp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dinstance.c:211](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dinstance.c#L211) · [netcdf.h:1897](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1897)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_80febe0712c8e96a).

- [`document\netcdf\nc_free_string`](../../docs/core_catalog/bindings/document.lm2#L71471)

  When you read an array of string typed instances, the library will allocate the storage space for the strings in the array (but not the array itself). The strings must be freed eventually, so pass the pointer to the array plus the number of elements in the array to this function when you're done with the data, and it will free the all the string instances. The caller is still responsible for free'ing the array itself, if it was dynamically allocated.

  **Результат:** ::NC_NOERR No error.

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\nc_free_string(nelems := input_nelems; data := input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dvar.c:1302](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvar.c#L1302) · [netcdf.h:1831](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1831)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_955e3e5d165f1f62).

- [`document\netcdf\nc_reclaim_data`](../../docs/core_catalog/bindings/document.lm2#L65574)

  Reclaim an array of instances of an arbitrary type. This function is intended for use with e.g. nc_get_vara or the input to e.g. nc_put_vara. This function recursively walks the top-level instances to reclaim any nested data such as vlen or strings or such.

  **Результат:** error code

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\nc_reclaim_data(ncid := input_ncid; xtypeid := input_xtypeid; memory := input_memory; nelems := input_nelems)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dinstance.c:63](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dinstance.c#L63) · [netcdf.h:1862](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1862)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_bfa47070e49547bd).

- [`document\netcdf\nc_reclaim_data_all`](../../docs/core_catalog/bindings/document.lm2#L65583)

  **Результат:** error code

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\nc_reclaim_data_all(ncid := input_ncid; xtypeid := input_xtypeid; memory := input_memory; nelems := input_nelems)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dinstance.c:129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dinstance.c#L129) · [netcdf.h:1881](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1881)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_91b18bd7ff0dbd57).

- [`document\netcdf\ncaux_copy_data`](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_ecfbcbfadedf9650)

  **Форма вызова:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

  Источник: [netcdf_aux.h:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_aux.h#L51)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_ecfbcbfadedf9650).

- [`document\netcdf\ncaux_copy_data_all`](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_fddf07b7e34051e8)

  **Форма вызова:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

  Источник: [netcdf_aux.h:52](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_aux.h#L52)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_fddf07b7e34051e8).

- [`document\netcdf\ncaux_reclaim_data`](../../docs/core_catalog/bindings/document.lm2#L69759)

  Reclaim a vector of instances of arbitrary type. Intended for use with e.g. nc_get_vara or the input to e.g. nc_put_vara. This recursively walks the top-level instances to reclaim any nested data such as vlen or strings or such.

  **Результат:** error code

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\ncaux_reclaim_data(ncid := input_ncid; xtype := input_xtype; memory := input_memory; count := input_count)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [daux.c:886](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/daux.c#L886) · [netcdf_aux.h:26](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_aux.h#L26)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_a0bd1a559e17595b).

- [`document\netcdf\ncaux_reclaim_data_all`](../../docs/core_catalog/bindings/document.lm2#L69769)

  This function is just a wrapper around nc_reclaim_data_all.

  **Результат:** error code

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\ncaux_reclaim_data_all(ncid := input_ncid; xtype := input_xtype; memory := input_memory; count := input_count)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [daux.c:908](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/daux.c#L908) · [netcdf_aux.h:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_aux.h#L50)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_124bb3b7c0b7ec98).

### Поиск, размеры и выравнивание типа

| Аргументы | Назначение и использование |
| --- | --- |
| `ncid` | Идентификатор файла/группы и, при работе с данными, переменной. Суффиксы in/out различают источник и назначение копирования. |
| `name` | Имя объекта/атрибута или путь к файлу. При inq имя используется для поиска либо заполняется результатом, как указано в сигнатуре метода. |
| `xtype`, `typeidp`, `base_nc_typep`, `datatype` | Тип хранимого или передаваемого значения. Аргументы с окончанием p возвращают идентификатор типа там, где метод его создаёт/запрашивает. |
| `size`, `nfieldsp`, `classp`, `ntypes`, `typeids`, `basetypep`, `alignp`, `datatype` | Места для размера, класса, базового типа и выравнивания; typeids/ntypes возвращают перечень пользовательских типов. |

- [`document\netcdf\NC_NOTNC4_inq_typeid`](../../docs/core_catalog/bindings/document.lm2#L64853)

  Get the id of a type from the name.

  **Результат:** ::NC_ENOTNC4 Not implemented for a dispatch table.

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\NC_NOTNC4_inq_typeid(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dnotnc4.c:729](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dnotnc4.c#L729) · [netcdf_dispatch.h.in:202](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L202)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_5c41036cbd5a3589).

- [`document\netcdf\NC_NOTNC4_inq_typeids`](../../docs/core_catalog/bindings/document.lm2#L70822)

  Not implemented for a dispatch table.

  **Результат:** ::NC_ENOTNC4 Not implemented for a dispatch table.

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\NC_NOTNC4_inq_typeids(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dnotnc4.c:692](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dnotnc4.c#L692) · [netcdf_dispatch.h.in:229](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L229)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_70f063beb029a845).

- [`document\netcdf\NC_NOTNC4_inq_user_type`](../../docs/core_catalog/bindings/document.lm2#L65732)

  Not implemented for a dispatch table.

  **Результат:** ::NC_ENOTNC4 Not implemented for a dispatch table.

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\NC_NOTNC4_inq_user_type(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4; arg5 := input_arg5; arg6 := input_arg6; arg7 := input_arg7)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dnotnc4.c:708](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dnotnc4.c#L708) · [netcdf_dispatch.h.in:230](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L230)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_014567aa24d74df8).

- [`document\netcdf\nc_inq_type`](../../docs/core_catalog/bindings/document.lm2#L65668)

  Get the name and size of a type.

  **Результат:** ::NC_NOERR No error.

  ::NC_EBADTYPE Bad typeid.

  ::NC_ENOTNC4 Seeking a user-defined type in a netCDF-3 file.

  ::NC_ESTRICTNC3 Seeking a user-defined type in a netCDF-4 file
  for which classic model has been turned on.

  ::NC_EBADGRPID Bad group ID in ncid.

  ::NC_EBADID Type ID not found.

  ::NC_EHDFERR An error was reported by the HDF5 layer.

  <h1>Example</h1>

  This example is from the test program tst_enums.c, and it uses all the
  possible inquiry functions on an enum type.

  **Пример из документации:**

  ```c
     if (nc_inq_user_type(ncid, typeids[0], name_in, &base_size_in, &base_nc_type_in,
     &nfields_in, &class_in)) ERR;
     if (strcmp(name_in, TYPE_NAME) || base_size_in != sizeof(int) ||
     base_nc_type_in != NC_INT || nfields_in != NUM_MEMBERS || class_in != NC_ENUM) ERR;
     if (nc_inq_type(ncid, typeids[0], name_in, &base_size_in)) ERR;
     if (strcmp(name_in, TYPE_NAME) || base_size_in != sizeof(int)) ERR;
     if (nc_inq_enum(ncid, typeids[0], name_in, &base_nc_type, &base_size_in, &num_members)) ERR;
     if (strcmp(name_in, TYPE_NAME) || base_nc_type != NC_INT || num_members != NUM_MEMBERS) ERR;
     for (i = 0; i < NUM_MEMBERS; i++)
     {
     if (nc_inq_enum_member(ncid, typeid, i, name_in, &value_in)) ERR;
     if (strcmp(name_in, member_name[i]) || value_in != member_value[i]) ERR;
     if (nc_inq_enum_ident(ncid, typeid, member_value[i], name_in)) ERR;
     if (strcmp(name_in, member_name[i])) ERR;
     }

     if (nc_close(ncid)) ERR;
  ```

  Example included in the pinned source documentation; not executed here.

  Источник: [dfile.c:1692](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dfile.c#L1692) · [netcdf.h:745](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L745)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_6c2680747e67b709).

- [`document\netcdf\nc_inq_typeid`](../../docs/core_catalog/bindings/document.lm2#L64869)

  Get the id of a type from the name, which might be a fully qualified name

  **Результат:** ::NC_NOERR No error.
  ::NC_EBADID Bad `ncid`.
  ::NC_EBADTYPE Bad type id.
  ::NC_ENOTNC4 Not a netCDF-4 file, or classic model enabled.
  ::NC_EHDFERR An error was reported by the HDF5 layer.

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\nc_inq_typeid(ncid := input_ncid; name := input_name; typeidp := input_typeidp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dtype.c:83](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dtype.c#L83) · [netcdf.h:749](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L749)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_e24ec1da8e63afe6).

- [`document\netcdf\nc_inq_typeids`](../../docs/core_catalog/bindings/document.lm2#L70862)

  Find all user-defined types for a location. This finds all user-defined types in a group.

  **Результат:** ::NC_NOERR No error.
  ::NC_EBADID Bad ncid.

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\nc_inq_typeids(ncid := input_ncid; ntypes := input_ntypes; typeids := input_typeids)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dgroup.c:234](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dgroup.c#L234) · [netcdf.h:710](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L710)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_fa6751c816e4ec04).

- [`document\netcdf\nc_inq_user_type`](../../docs/core_catalog/bindings/document.lm2#L65780)

  Find out about a user defined type.

  **Результат:** ::NC_NOERR No error.
  ::NC_EBADID Bad `ncid`.
  ::NC_EBADTYPE Bad type id.
  ::NC_ENOTNC4 Not a netCDF-4 file, or classic model enabled.
  ::NC_EHDFERR An error was reported by the HDF5 layer.

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\nc_inq_user_type(ncid := input_ncid; xtype := input_xtype; name := input_name; size := input_size; base_nc_typep := input_base_nc_typep; nfieldsp := input_nfieldsp; classp := input_classp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dtype.c:110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dtype.c#L110) · [netcdf.h:838](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L838)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_14dea96e40318c1c).

- [`document\netcdf\ncaux_inq_any_type`](../../docs/core_catalog/bindings/document.lm2#L65753)

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\ncaux_inq_any_type(ncid := input_ncid; typeid := input_typeid; name := input_name; size := input_size; basetypep := input_basetypep; nfieldsp := input_nfieldsp; classp := input_classp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [netcdf_aux.h:57](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_aux.h#L57)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_9c44967fa4688704).

- [`document\netcdf\ncaux_type_alignment`](../../docs/core_catalog/bindings/document.lm2#L70363)

  Takes any type

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\ncaux_type_alignment(xtype := input_xtype; ncid := input_ncid; alignp := input_alignp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [daux.c:933](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/daux.c#L933) · [netcdf_aux.h:83](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_aux.h#L83)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_fc506059e074e545).

- [`document\netcdf\nctypelen`](../../docs/core_catalog/bindings/document.lm2#L63623)

  This v2 function is used in the nc_test program.

  **Результат:** Length of the type in bytes, or -1 if type not found.

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\nctypelen(datatype := input_datatype)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dvar.c:1080](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvar.c#L1080) · [netcdf.h:1989](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1989)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_4df8717902fc9622).

[Все группы операторов](../operators.ru.md) · [Многомерные научные данные](document-netcdf.ru.md)
