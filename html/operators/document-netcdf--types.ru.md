# Типы и составные значения

Типы и составные значения — библиотека netCDF.

[Все группы операторов](../operators.ru.md) · [Многомерные научные данные](document-netcdf.ru.md)

**Adapter** — метод LMX, который передаёт аргументы функции внешней библиотеки. Таблицы используют имена её параметров. [Имена полей LMX, вызов и результат adapter](../operators.ru.md#adapter-use).

Группа: `document.netcdf`.

| Библиотека | Справка | Adapters | Что делает |
| --- | --- | --- | --- |
| netCDF | [Справка](../../docs/core_catalog/bindings/scientific_formats_netcdf.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L69551) | Чтение и запись научных массивов, размерностей, переменных и метаданных. |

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

- [`document.netcdf\NC_NOTNC4_def_compound`](../../docs/core_catalog/bindings/document.lm2#L77063)

  Не реализовано для таблицы отправки.

  **Результат:** ::NC_ENOTNC4 Не реализовано для таблицы отправки.

  **Форма вызова [`NC_NOTNC4_def_compound`](../../docs/core_catalog/bindings/document.lm2#L77063):**

  ```lm2
  document.netcdf\netcdf\NC_NOTNC4_def_compound(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [dnotnc4.c:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=ru#line-207)

  Источник: [dnotnc4.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=ru#line-195) · [netcdf_dispatch.h.in:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_dispatch.h.in&lang=ru#line-198) · [LMX adapter: document.lm2:77050](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-77050)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_c0529f17f8dc8680).

  <a id="reading-method-capi_c0529f17f8dc8680"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\NC_NOTNC4_inq_compound_field`](../../docs/core_catalog/bindings/document.lm2#L76142)

  Не реализовано для таблицы отправки.

  **Результат:** ::NC_ENOTNC4 Не реализовано для таблицы отправки.

  **Форма вызова [`NC_NOTNC4_inq_compound_field`](../../docs/core_catalog/bindings/document.lm2#L76142):**

  ```lm2
  document.netcdf\netcdf\NC_NOTNC4_inq_compound_field(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6 input_arg7 input_arg8)
  ```

  **Реализация C:** [dnotnc4.c:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=ru#line-269)

  Источник: [dnotnc4.c:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=ru#line-253) · [netcdf_dispatch.h.in:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_dispatch.h.in&lang=ru#line-203) · [LMX adapter: document.lm2:76120](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-76120)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_3ec35f1c12418fed).

  <a id="reading-method-capi_3ec35f1c12418fed"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\NC_NOTNC4_inq_compound_fieldindex`](../../docs/core_catalog/bindings/document.lm2#L75837)

  Не реализовано для таблицы отправки.

  **Результат:** ::NC_ENOTNC4 Не реализовано для таблицы отправки.

  **Форма вызова [`NC_NOTNC4_inq_compound_fieldindex`](../../docs/core_catalog/bindings/document.lm2#L75837):**

  ```lm2
  document.netcdf\netcdf\NC_NOTNC4_inq_compound_fieldindex(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [dnotnc4.c:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=ru#line-288)

  Источник: [dnotnc4.c:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=ru#line-276) · [netcdf_dispatch.h.in:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_dispatch.h.in&lang=ru#line-205) · [LMX adapter: document.lm2:75824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-75824)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_ea5393407a92a016).

  <a id="reading-method-capi_ea5393407a92a016"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\NC_NOTNC4_insert_array_compound`](../../docs/core_catalog/bindings/document.lm2#L75966)

  **Форма вызова [`NC_NOTNC4_insert_array_compound`](../../docs/core_catalog/bindings/document.lm2#L75966):**

  ```lm2
  document.netcdf\netcdf\NC_NOTNC4_insert_array_compound(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6 input_arg7)
  ```

  **Реализация C:** [dnotnc4.c:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=ru#line-246)

  Источник: [netcdf_dispatch.h.in:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_dispatch.h.in&lang=ru#line-200) · [LMX adapter: document.lm2:75942](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-75942) · [dnotnc4.c:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=ru#line-246)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_09aedf363e5a516b).

  <a id="reading-method-capi_09aedf363e5a516b"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\NC_NOTNC4_insert_compound`](../../docs/core_catalog/bindings/document.lm2#L75915)

  Не реализовано для таблицы отправки.

  **Результат:** ::NC_ENOTNC4 Не реализовано для таблицы отправки.

  **Форма вызова [`NC_NOTNC4_insert_compound`](../../docs/core_catalog/bindings/document.lm2#L75915):**

  ```lm2
  document.netcdf\netcdf\NC_NOTNC4_insert_compound(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
  ```

  **Реализация C:** [dnotnc4.c:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=ru#line-225)

  Источник: [dnotnc4.c:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=ru#line-212) · [netcdf_dispatch.h.in:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_dispatch.h.in&lang=ru#line-199) · [LMX adapter: document.lm2:75899](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-75899)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_1f5fa5bd082cc381).

  <a id="reading-method-capi_1f5fa5bd082cc381"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_def_compound`](../../docs/core_catalog/bindings/document.lm2#L77096)

  Создайте составной type.

  **Результат:** ::NC_NOERR Нет ошибок.
  ::NC_EBADID Неверный `ncid`.
  ::NC_EBADTYPE Неверный идентификатор type.
  ::NC_ENAMEINUSE Это имя используется.
  ::NC_EMAXNAME Имя превышает максимальную длину. NC_MAX_NAME.
  ::NC_EBADNAME Name содержит недопустимые символы.
  ::NC_ESTRICTNC3 Попытка операции netCDF-4  с файлом netCDF-3 .
  ::NC_ENOTNC4 Этот файл был создан со строгим flag netcdf-3, поэтому операции netcdf-4 не разрешены. (см. nc_open).
  ::NC_EHDFERR . Уровень HDF5 сообщил об ошибке.
  ::NC_EPERM Попытка записи в файл, доступный read-only.
  ::NC_ENOTINDEFINE Не в режиме определения.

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

  **Форма вызова [`nc_def_compound`](../../docs/core_catalog/bindings/document.lm2#L77096):**

  ```lm2
  document.netcdf\netcdf\nc_def_compound(input_ncid input_size input_name input_typeidp)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  nc_def_compound_example Пример

  </details>

  **Реализация C:** [dcompound.c:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdcompound.c&lang=ru#line-63)

  Источник: [dcompound.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdcompound.c&lang=ru#line-14) · [netcdf.h:730](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-730) · [LMX adapter: document.lm2:77078](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-77078)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_fb1b34b00856f485).

  <a id="reading-method-capi_fb1b34b00856f485"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_inq_compound`](../../docs/core_catalog/bindings/document.lm2#L76525)

  Получите имя, размер и количество field в составном type.

  **Результат:** ::NC_NOERR Нет ошибок.
  ::NC_EBADID Неверный `ncid`.
  ::NC_EBADTYPE Неверный идентификатор type.
  ::NC_ENOTNC4 Не включен файл netCDF-4  или классическая модель.
  ::NC_EHDFERR Об ошибке сообщил слой HDF5.

  **Форма вызова [`nc_inq_compound`](../../docs/core_catalog/bindings/document.lm2#L76525):**

  ```lm2
  document.netcdf\netcdf\nc_inq_compound(input_ncid input_xtype input_name input_sizep input_nfieldsp)
  ```

  **Реализация C:** [dcompound.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdcompound.c&lang=ru#line-175)

  Источник: [dcompound.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdcompound.c&lang=ru#line-151) · [netcdf.h:753](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-753) · [LMX adapter: document.lm2:76510](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-76510)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_02bd18884575dc28).

  <a id="reading-method-capi_02bd18884575dc28"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_inq_compound_field`](../../docs/core_catalog/bindings/document.lm2#L76167)

  Учитывая xtype и fieldid, получите всю информацию об этом.

  **Результат:** ::NC_NOERR Нет ошибок.
  ::NC_EBADID Неверный `ncid`.
  ::NC_EBADTYPE Неверный идентификатор type.
  ::NC_ENOTNC4 Не включен файл netCDF-4  или классическая модель.
  ::NC_EHDFERR Об ошибке сообщил слой HDF5.

  **Форма вызова [`nc_inq_compound_field`](../../docs/core_catalog/bindings/document.lm2#L76167):**

  ```lm2
  document.netcdf\netcdf\nc_inq_compound_field(input_ncid input_xtype input_fieldid input_name input_offsetp input_field_typeidp input_ndimsp input_dim_sizesp)
  ```

  **Реализация C:** [dcompound.c:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdcompound.c&lang=ru#line-287)

  Источник: [dcompound.c:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdcompound.c&lang=ru#line-254) · [netcdf.h:770](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-770) · [LMX adapter: document.lm2:76146](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-76146)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_2c0a321b6a32f2cb).

  <a id="reading-method-capi_2c0a321b6a32f2cb"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_inq_compound_fielddim_sizes`](../../docs/core_catalog/bindings/document.lm2#L76187)

  Учитывая xtype и fieldid, получите размеры измерений для этого field. Пользователь должен выделить storage для dim_sizes.

  **Результат:** ::NC_NOERR Нет ошибок.
  ::NC_EBADID Неверный `ncid`.
  ::NC_EBADTYPE Неверный идентификатор type.
  ::NC_ENOTNC4 Не включен файл netCDF-4  или классическая модель.
  ::NC_EHDFERR Об ошибке сообщил слой HDF5.

  **Форма вызова [`nc_inq_compound_fielddim_sizes`](../../docs/core_catalog/bindings/document.lm2#L76187):**

  ```lm2
  document.netcdf\netcdf\nc_inq_compound_fielddim_sizes(input_ncid input_xtype input_fieldid input_dim_sizes)
  ```

  **Реализация C:** [dcompound.c:443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdcompound.c&lang=ru#line-443)

  Источник: [dcompound.c:422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdcompound.c&lang=ru#line-422) · [netcdf.h:802](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-802) · [LMX adapter: document.lm2:76172](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-76172)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_dbb5c725bbf61d55).

  <a id="reading-method-capi_dbb5c725bbf61d55"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_inq_compound_fieldindex`](../../docs/core_catalog/bindings/document.lm2#L75855)

  Учитывая xtype и имя, получите fieldid.

  **Результат:** ::NC_NOERR Нет ошибок.
  ::NC_EBADID Неверный `ncid`.
  ::NC_EBADTYPE Неверный идентификатор type.
  ::NC_ENOTNC4 Не включен файл netCDF-4  или классическая модель.
  ::NC_EHDFERR Об ошибке сообщил слой HDF5.

  **Форма вызова [`nc_inq_compound_fieldindex`](../../docs/core_catalog/bindings/document.lm2#L75855):**

  ```lm2
  document.netcdf\netcdf\nc_inq_compound_fieldindex(input_ncid input_xtype input_name input_fieldidp)
  ```

  **Реализация C:** [dcompound.c:475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdcompound.c&lang=ru#line-475)

  Источник: [dcompound.c:454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdcompound.c&lang=ru#line-454) · [netcdf.h:781](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-781) · [LMX adapter: document.lm2:75841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-75841)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_1932aab50827f7b0).

  <a id="reading-method-capi_1932aab50827f7b0"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_inq_compound_fieldname`](../../docs/core_catalog/bindings/document.lm2#L76075)

  Учитывая typeid и fieldid, получите имя.

  **Результат:** ::NC_NOERR Нет ошибок.
  ::NC_EBADID Неверный `ncid`.
  ::NC_EBADTYPE Неверный идентификатор type.
  ::NC_ENOTNC4 Не включен файл netCDF-4  или классическая модель.
  ::NC_EHDFERR Об ошибке сообщил слой HDF5.

  **Форма вызова [`nc_inq_compound_fieldname`](../../docs/core_catalog/bindings/document.lm2#L76075):**

  ```lm2
  document.netcdf\netcdf\nc_inq_compound_fieldname(input_ncid input_xtype input_fieldid input_name)
  ```

  **Реализация C:** [dcompound.c:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdcompound.c&lang=ru#line-321)

  Источник: [dcompound.c:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdcompound.c&lang=ru#line-300) · [netcdf.h:776](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-776) · [LMX adapter: document.lm2:76061](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-76061)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_284a4a419836baf3).

  <a id="reading-method-capi_284a4a419836baf3"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_inq_compound_fieldndims`](../../docs/core_catalog/bindings/document.lm2#L76205)

  Учитывая xtype и fieldid, получите количество измерений для этого field (скаляры — 0).

  **Результат:** ::NC_NOERR Нет ошибок.
  ::NC_EBADID Неверный `ncid`.
  ::NC_EBADTYPE Неверный идентификатор type.
  ::NC_ENOTNC4 Не включен файл netCDF-4  или классическая модель.
  ::NC_EHDFERR Об ошибке сообщил слой HDF5.

  **Форма вызова [`nc_inq_compound_fieldndims`](../../docs/core_catalog/bindings/document.lm2#L76205):**

  ```lm2
  document.netcdf\netcdf\nc_inq_compound_fieldndims(input_ncid input_xtype input_fieldid input_ndimsp)
  ```

  **Реализация C:** [dcompound.c:413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdcompound.c&lang=ru#line-413)

  Источник: [dcompound.c:392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdcompound.c&lang=ru#line-392) · [netcdf.h:796](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-796) · [LMX adapter: document.lm2:76191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-76191)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_5dd4fa198932f6e2).

  <a id="reading-method-capi_5dd4fa198932f6e2"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_inq_compound_fieldoffset`](../../docs/core_catalog/bindings/document.lm2#L76243)

  Учитывая xtype и fieldid, получите offset.

  **Результат:** ::NC_NOERR Нет ошибок.
  ::NC_EBADID Неверный `ncid`.
  ::NC_EBADTYPE Неверный идентификатор type.
  ::NC_ENOTNC4 Не включен файл netCDF-4  или классическая модель.
  ::NC_EHDFERR Об ошибке сообщил слой HDF5.

  **Форма вызова [`nc_inq_compound_fieldoffset`](../../docs/core_catalog/bindings/document.lm2#L76243):**

  ```lm2
  document.netcdf\netcdf\nc_inq_compound_fieldoffset(input_ncid input_xtype input_fieldid input_offsetp)
  ```

  **Реализация C:** [dcompound.c:353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdcompound.c&lang=ru#line-353)

  Источник: [dcompound.c:332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdcompound.c&lang=ru#line-332) · [netcdf.h:786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-786) · [LMX adapter: document.lm2:76229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-76229)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_84f872b9aab055e9).

  <a id="reading-method-capi_84f872b9aab055e9"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_inq_compound_fieldtype`](../../docs/core_catalog/bindings/document.lm2#L76224)

  Учитывая xtype и fieldid, получите type этого field.

  **Результат:** ::NC_NOERR Нет ошибок.
  ::NC_EBADID Неверный `ncid`.
  ::NC_EBADTYPE Неверный идентификатор type.
  ::NC_ENOTNC4 Не включен файл netCDF-4  или классическая модель.
  ::NC_EHDFERR Об ошибке сообщил слой HDF5.

  **Форма вызова [`nc_inq_compound_fieldtype`](../../docs/core_catalog/bindings/document.lm2#L76224):**

  ```lm2
  document.netcdf\netcdf\nc_inq_compound_fieldtype(input_ncid input_xtype input_fieldid input_field_typeidp)
  ```

  **Реализация C:** [dcompound.c:383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdcompound.c&lang=ru#line-383)

  Источник: [dcompound.c:362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdcompound.c&lang=ru#line-362) · [netcdf.h:791](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-791) · [LMX adapter: document.lm2:76210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-76210)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_93b2711016c43f97).

  <a id="reading-method-capi_93b2711016c43f97"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_inq_compound_name`](../../docs/core_catalog/bindings/document.lm2#L76344)

  Получить имя составного type.

  **Результат:** ::NC_NOERR Нет ошибок.
  ::NC_EBADID Неверный `ncid`.
  ::NC_EBADTYPE Неверный идентификатор type.
  ::NC_ENOTNC4 Не включен файл netCDF-4  или классическая модель.
  ::NC_EHDFERR Об ошибке сообщил слой HDF5.

  **Форма вызова [`nc_inq_compound_name`](../../docs/core_catalog/bindings/document.lm2#L76344):**

  ```lm2
  document.netcdf\netcdf\nc_inq_compound_name(input_ncid input_xtype input_name)
  ```

  **Реализация C:** [dcompound.c:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdcompound.c&lang=ru#line-203)

  Источник: [dcompound.c:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdcompound.c&lang=ru#line-185) · [netcdf.h:758](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-758) · [LMX adapter: document.lm2:76332](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-76332)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_8d039cb798dfd153).

  <a id="reading-method-capi_8d039cb798dfd153"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_inq_compound_nfields`](../../docs/core_catalog/bindings/document.lm2#L76542)

  Получите количество field в этом составном type.

  **Результат:** ::NC_NOERR Нет ошибок.
  ::NC_EBADID Неверный `ncid`.
  ::NC_EBADTYPE Неверный идентификатор type.
  ::NC_ENOTNC4 Не включен файл netCDF-4  или классическая модель.
  ::NC_EHDFERR Об ошибке сообщил слой HDF5.

  **Форма вызова [`nc_inq_compound_nfields`](../../docs/core_catalog/bindings/document.lm2#L76542):**

  ```lm2
  document.netcdf\netcdf\nc_inq_compound_nfields(input_ncid input_xtype input_nfieldsp)
  ```

  **Реализация C:** [dcompound.c:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdcompound.c&lang=ru#line-249)

  Источник: [dcompound.c:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdcompound.c&lang=ru#line-231) · [netcdf.h:766](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-766) · [LMX adapter: document.lm2:76530](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-76530)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_450c277f1ebd0c3f).

  <a id="reading-method-capi_450c277f1ebd0c3f"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_inq_compound_size`](../../docs/core_catalog/bindings/document.lm2#L76558)

  Получите размер составного type.

  **Результат:** ::NC_NOERR Нет ошибок.
  ::NC_EBADID Неверный `ncid`.
  ::NC_EBADTYPE Неверный идентификатор type.
  ::NC_ENOTNC4 Не включен файл netCDF-4  или классическая модель.
  ::NC_EHDFERR Об ошибке сообщил слой HDF5.

  **Форма вызова [`nc_inq_compound_size`](../../docs/core_catalog/bindings/document.lm2#L76558):**

  ```lm2
  document.netcdf\netcdf\nc_inq_compound_size(input_ncid input_xtype input_sizep)
  ```

  <a id="worked-capi_0ca9c5eb5fd63b37"></a>
  **Пример на LMX · `nc_inq_compound_size`**

  Проверим, успешно ли завершился вызов `nc_inq_compound_size`.

  ```lm2
  int:
      status := document.netcdf\netcdf\nc_inq_compound_size(ncid xtype sizep)
      succeeded := status = 0
  ```

  При успехе получим 1. При ошибке исходный код остаётся в `status`, по нему можно уточнить причину.

  **Реализация C:** [dcompound.c:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdcompound.c&lang=ru#line-226)

  Источник: [dcompound.c:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdcompound.c&lang=ru#line-208) · [netcdf.h:762](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-762) · [LMX adapter: document.lm2:76546](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-76546)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_0ca9c5eb5fd63b37).

  <a id="reading-method-capi_0ca9c5eb5fd63b37"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_insert_array_compound`](../../docs/core_catalog/bindings/document.lm2#L75993)

  Вставьте именованный array в составной type.

  **Результат:** ::NC_NOERR Нет ошибок.
  ::NC_EBADID Неверный `ncid`.
  ::NC_EBADTYPE Неверный идентификатор type.
  ::NC_ENAMEINUSE Это имя используется.
  ::NC_EMAXNAME Имя превышает максимальную длину. NC_MAX_NAME.
  ::NC_EBADNAME Name содержит недопустимые символы.
  ::NC_ESTRICTNC3 Попытка операции netCDF-4  над файлом netCDF-3 .
  ::NC_ENOTNC4 Не включен файл netCDF-4  или классическая модель.
  ::NC_EHDFERR Уровень HDF5 сообщил об ошибке.
  ::NC_EPERM Попытка записи в файл, доступный read-only.
  ::NC_ENOTINDEFINE Не в режиме определения.

  **Форма вызова [`nc_insert_array_compound`](../../docs/core_catalog/bindings/document.lm2#L75993):**

  ```lm2
  document.netcdf\netcdf\nc_insert_array_compound(input_ncid input_xtype input_name input_offset input_field_typeid input_ndims input_dim_sizes)
  ```

  **Реализация C:** [dcompound.c:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdcompound.c&lang=ru#line-141)

  Источник: [dcompound.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdcompound.c&lang=ru#line-109) · [netcdf.h:739](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-739) · [LMX adapter: document.lm2:75970](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-75970)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_ddb5678aa282b3be).

  <a id="reading-method-capi_ddb5678aa282b3be"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_insert_compound`](../../docs/core_catalog/bindings/document.lm2#L75937)

  Вставьте именованное field в составной type.

  **Результат:** ::NC_NOERR Нет ошибок.
  ::NC_EBADID Неверный `ncid`.
  ::NC_EBADTYPE Неверный идентификатор type.
  ::NC_ENAMEINUSE Это имя используется.
  ::NC_EMAXNAME Имя превышает максимальную длину. NC_MAX_NAME.
  ::NC_EBADNAME Name содержит недопустимые символы.
  ::NC_ENOTNC4 Не включен файл netCDF-4  или классическая модель.
  ::NC_EHDFERR Уровень HDF5 сообщил об ошибке.
  ::NC_EPERM Попытка записи в файл, доступный read-only.
  ::NC_ENOTINDEFINE Не в режиме определения.

  **Форма вызова [`nc_insert_compound`](../../docs/core_catalog/bindings/document.lm2#L75937):**

  ```lm2
  document.netcdf\netcdf\nc_insert_compound(input_ncid input_xtype input_name input_offset input_field_typeid)
  ```

  **Реализация C:** [dcompound.c:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdcompound.c&lang=ru#line-99)

  Источник: [dcompound.c:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdcompound.c&lang=ru#line-72) · [netcdf.h:734](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-734) · [LMX adapter: document.lm2:75919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-75919)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_b55ba291b249d9c0).

  <a id="reading-method-capi_b55ba291b249d9c0"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncaux_abort_compound`](../../docs/core_catalog/bindings/document.lm2#L77577)

  **Форма вызова [`ncaux_abort_compound`](../../docs/core_catalog/bindings/document.lm2#L77577):**

  ```lm2
  document.netcdf\netcdf\ncaux_abort_compound(input_tag)
  ```

  **Реализация C:** [daux.c:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdaux.c&lang=ru#line-104)

  Источник: [netcdf_aux.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_aux.h&lang=ru#line-95) · [LMX adapter: document.lm2:77572](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-77572)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_3f018a55c4a7a61b).

  <a id="reading-method-capi_3f018a55c4a7a61b"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncaux_begin_compound`](../../docs/core_catalog/bindings/document.lm2#L70655)

  Этот код является вариантом кода H5detect.c из HDF5. Автор: Д. Хаймбигнер 10/7/2008

  **Форма вызова [`ncaux_begin_compound`](../../docs/core_catalog/bindings/document.lm2#L70655):**

  ```lm2
  document.netcdf\netcdf\ncaux_begin_compound(input_ncid input_name input_alignmode input_tag)
  ```

  **Реализация C:** [daux.c:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdaux.c&lang=ru#line-72)

  Источник: [daux.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdaux.c&lang=ru#line-66) · [netcdf_aux.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_aux.h&lang=ru#line-93) · [LMX adapter: document.lm2:70643](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-70643)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_6f1f0a9d2b089e33).

  <a id="reading-method-capi_6f1f0a9d2b089e33"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncaux_end_compound`](../../docs/core_catalog/bindings/document.lm2#L77341)

  **Форма вызова [`ncaux_end_compound`](../../docs/core_catalog/bindings/document.lm2#L77341):**

  ```lm2
  document.netcdf\netcdf\ncaux_end_compound(input_tag input_xtypeid)
  ```

  **Реализация C:** [daux.c:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdaux.c&lang=ru#line-166)

  Источник: [netcdf_aux.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_aux.h&lang=ru#line-94) · [LMX adapter: document.lm2:77334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-77334)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_eb68850278fc5773).

  <a id="reading-method-capi_eb68850278fc5773"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

### Перечисления

| Аргументы | Назначение и использование |
| --- | --- |
| `ncid` | Идентификатор файла/группы и, при работе с данными, переменной. Суффиксы in/out различают источник и назначение копирования. |
| `name` | Имя объекта/атрибута или путь к файлу. При inq имя используется для поиска либо заполняется результатом, как указано в сигнатуре метода. |
| `xtype`, `typeidp`, `base_typeid`, `base_nc_typep` | Тип хранимого или передаваемого значения. Аргументы с окончанием p возвращают идентификатор типа там, где метод его создаёт/запрашивает. |
| `value`, `base_typeid`, `base_nc_typep`, `base_sizep`, `num_membersp`, `identifier`, `idx` | Базовый целочисленный тип enum, имя и значение элемента либо его индекс. Запросы отдельно возвращают размер базового типа и число элементов. |

- [`document.netcdf\NC_NOTNC4_def_enum`](../../docs/core_catalog/bindings/document.lm2#L75873)

  Не реализовано для таблицы отправки.

  **Результат:** ::NC_ENOTNC4 Не реализовано для таблицы отправки.

  **Форма вызова [`NC_NOTNC4_def_enum`](../../docs/core_catalog/bindings/document.lm2#L75873):**

  ```lm2
  document.netcdf\netcdf\NC_NOTNC4_def_enum(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [dnotnc4.c:343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=ru#line-343)

  Источник: [dnotnc4.c:331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=ru#line-331) · [netcdf_dispatch.h.in:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_dispatch.h.in&lang=ru#line-209) · [LMX adapter: document.lm2:75860](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-75860)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_e38cdd833fbfd494).

  <a id="reading-method-capi_e38cdd833fbfd494"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\NC_NOTNC4_inq_enum_ident`](../../docs/core_catalog/bindings/document.lm2#L76261)

  Не реализовано для таблицы отправки.

  **Результат:** ::NC_ENOTNC4 Не реализовано для таблицы отправки.

  **Форма вызова [`NC_NOTNC4_inq_enum_ident`](../../docs/core_catalog/bindings/document.lm2#L76261):**

  ```lm2
  document.netcdf\netcdf\NC_NOTNC4_inq_enum_ident(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [dnotnc4.c:362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=ru#line-362)

  Источник: [dnotnc4.c:350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=ru#line-350) · [netcdf_dispatch.h.in:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_dispatch.h.in&lang=ru#line-212) · [LMX adapter: document.lm2:76248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-76248)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_297595b3a5ff39cf).

  <a id="reading-method-capi_297595b3a5ff39cf"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\NC_NOTNC4_inq_enum_member`](../../docs/core_catalog/bindings/document.lm2#L76095)

  Не реализовано для таблицы отправки.

  **Результат:** ::NC_ENOTNC4 Не реализовано для таблицы отправки.

  **Форма вызова [`NC_NOTNC4_inq_enum_member`](../../docs/core_catalog/bindings/document.lm2#L76095):**

  ```lm2
  document.netcdf\netcdf\NC_NOTNC4_inq_enum_member(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
  ```

  **Реализация C:** [dnotnc4.c:380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=ru#line-380)

  Источник: [dnotnc4.c:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=ru#line-367) · [netcdf_dispatch.h.in:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_dispatch.h.in&lang=ru#line-211) · [LMX adapter: document.lm2:76080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-76080)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_b856df72b2e345ec).

  <a id="reading-method-capi_b856df72b2e345ec"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\NC_NOTNC4_insert_enum`](../../docs/core_catalog/bindings/document.lm2#L75798)

  Не реализовано для таблицы отправки.

  **Результат:** ::NC_ENOTNC4 Не реализовано для таблицы отправки.

  **Форма вызова [`NC_NOTNC4_insert_enum`](../../docs/core_catalog/bindings/document.lm2#L75798):**

  ```lm2
  document.netcdf\netcdf\NC_NOTNC4_insert_enum(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [dnotnc4.c:398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=ru#line-398)

  Источник: [dnotnc4.c:386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=ru#line-386) · [netcdf_dispatch.h.in:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_dispatch.h.in&lang=ru#line-210) · [LMX adapter: document.lm2:75785](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-75785)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_904759afdb0b14f5).

  <a id="reading-method-capi_904759afdb0b14f5"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_def_enum`](../../docs/core_catalog/bindings/document.lm2#L75894)

  Создайте type перечисления. Укажите базовый type и имя. На данный момент в качестве базовых type принимаются только целые числа.

  **Результат:** ::NC_NOERR Нет ошибок.
  ::NC_EBADID Неверный `ncid`.
  ::NC_EBADTYPE Неверный идентификатор type.
  ::NC_ENOTNC4 Не включен файл netCDF-4  или классическая модель.
  ::NC_EHDFERR Об ошибке сообщил слой HDF5.
  ::NC_ENAMEINUSE Это имя используется.
  ::NC_EMAXNAME Имя превышает максимальную длину. NC_MAX_NAME.
  ::NC_EBADNAME Name содержит недопустимые символы.
  ::NC_EPERM Попытка записи в файл, доступный read-only.
  ::NC_ENOTINDEFINE Не в режиме определения.

  **Форма вызова [`nc_def_enum`](../../docs/core_catalog/bindings/document.lm2#L75894):**

  ```lm2
  document.netcdf\netcdf\nc_def_enum(input_ncid input_base_typeid input_name input_typeidp)
  ```

  **Реализация C:** [denum.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdenum.c&lang=ru#line-43)

  Источник: [denum.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdenum.c&lang=ru#line-13) · [netcdf.h:854](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-854) · [LMX adapter: document.lm2:75877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-75877)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_7fb5e3d705f4c8e8).

  <a id="reading-method-capi_7fb5e3d705f4c8e8"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_inq_enum`](../../docs/core_catalog/bindings/document.lm2#L76367)

  Получите информацию о type перечисления: его имя, базовый type и количество определенных member.

  **Результат:** ::NC_NOERR Нет ошибок.
  ::NC_EBADID Неверный `ncid`.
  ::NC_EBADTYPE Неверный идентификатор type.
  ::NC_ENOTNC4 Не включен файл netCDF-4  или классическая модель.
  ::NC_EHDFERR Об ошибке сообщил слой HDF5.

  **Форма вызова [`nc_inq_enum`](../../docs/core_catalog/bindings/document.lm2#L76367):**

  ```lm2
  document.netcdf\netcdf\nc_inq_enum(input_ncid input_xtype input_name input_base_nc_typep input_base_sizep input_num_membersp)
  ```

  **Реализация C:** [denum.c:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdenum.c&lang=ru#line-107)

  Источник: [denum.c:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdenum.c&lang=ru#line-81) · [netcdf.h:866](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-866) · [LMX adapter: document.lm2:76349](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-76349)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_a7eb2eaed65a7fdd).

  <a id="reading-method-capi_a7eb2eaed65a7fdd"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_inq_enum_ident`](../../docs/core_catalog/bindings/document.lm2#L76279)

  Если значение равно нулю и соответствующий идентификатор отсутствует, верните _UNDEFINED.

  **Результат:** ::NC_NOERR Нет ошибок.
  ::NC_EBADID Неверный `ncid`.
  ::NC_EBADTYPE Неверный идентификатор type.
  ::NC_ENOTNC4 Не включен файл netCDF-4  или классическая модель.
  ::NC_EHDFERR Об ошибке сообщил слой HDF5.

  **Форма вызова [`nc_inq_enum_ident`](../../docs/core_catalog/bindings/document.lm2#L76279):**

  ```lm2
  document.netcdf\netcdf\nc_inq_enum_ident(input_ncid input_xtype input_value input_identifier)
  ```

  **Реализация C:** [denum.c:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdenum.c&lang=ru#line-164)

  Источник: [denum.c:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdenum.c&lang=ru#line-149) · [netcdf.h:880](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-880) · [LMX adapter: document.lm2:76265](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-76265)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_cfa299fabc452bd3).

  <a id="reading-method-capi_cfa299fabc452bd3"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_inq_enum_member`](../../docs/core_catalog/bindings/document.lm2#L76115)

  Получите информацию об member перечисления: имя и значение. Размер имени будет <= NC_MAX_NAME.

  **Результат:** ::NC_NOERR Нет ошибок.
  ::NC_EBADID Неверный `ncid`.
  ::NC_EBADTYPE Неверный идентификатор type.
  ::NC_ENOTNC4 Не включен файл netCDF-4  или классическая модель.
  ::NC_EHDFERR Об ошибке сообщил слой HDF5.

  **Форма вызова [`nc_inq_enum_member`](../../docs/core_catalog/bindings/document.lm2#L76115):**

  ```lm2
  document.netcdf\netcdf\nc_inq_enum_member(input_ncid input_xtype input_idx input_name input_value)
  ```

  **Реализация C:** [denum.c:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdenum.c&lang=ru#line-140)

  Источник: [denum.c:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdenum.c&lang=ru#line-118) · [netcdf.h:872](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-872) · [LMX adapter: document.lm2:76099](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-76099)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_49a95f21947059f5).

  <a id="reading-method-capi_49a95f21947059f5"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_insert_enum`](../../docs/core_catalog/bindings/document.lm2#L75819)

  Вставьте именованное значение в type перечисления. Значение должно соответствовать размеру type перечисления, размер имени должен быть <= NC_MAX_NAME.

  **Результат:** ::NC_NOERR Нет ошибок.
  ::NC_EBADID Неверный `ncid`.
  ::NC_EBADTYPE Неверный идентификатор type.
  ::NC_ENOTNC4 Не включен файл netCDF-4  или классическая модель.
  ::NC_EHDFERR Об ошибке сообщил слой HDF5.
  ::NC_ENAMEINUSE Это имя используется.
  ::NC_EMAXNAME Имя превышает максимальную длину. NC_MAX_NAME.
  ::NC_EBADNAME Name содержит недопустимые символы.
  ::NC_EPERM Попытка записи в файл, доступный read-only.
  ::NC_ENOTINDEFINE Не в режиме определения.

  **Форма вызова [`nc_insert_enum`](../../docs/core_catalog/bindings/document.lm2#L75819):**

  ```lm2
  document.netcdf\netcdf\nc_insert_enum(input_ncid input_xtype input_name input_value)
  ```

  <a id="worked-capi_a4d3e31cc08e79af"></a>
  **Пример на LMX · `nc_insert_enum`**

  Проверим, успешно ли завершился вызов `nc_insert_enum`.

  ```lm2
  int:
      status := document.netcdf\netcdf\nc_insert_enum(ncid xtype name givenValue)
      succeeded := status = 0
  ```

  При успехе получим 1. При ошибке исходный код остаётся в `status`, по нему можно уточнить причину.

  **Реализация C:** [denum.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdenum.c&lang=ru#line-71)

  Источник: [denum.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdenum.c&lang=ru#line-51) · [netcdf.h:860](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-860) · [LMX adapter: document.lm2:75802](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-75802)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_a4d3e31cc08e79af).

  <a id="reading-method-capi_a4d3e31cc08e79af"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

### Переменная длина и opaque-значения

| Аргументы | Назначение и использование |
| --- | --- |
| `ncid` | Идентификатор файла/группы и, при работе с данными, переменной. Суффиксы in/out различают источник и назначение копирования. |
| `name` | Имя объекта/атрибута или путь к файлу. При inq имя используется для поиска либо заполняется результатом, как указано в сигнатуре метода. |
| `xtype`, `xtypep`, `base_typeid`, `base_nc_typep` | Тип хранимого или передаваемого значения. Аргументы с окончанием p возвращают идентификатор типа там, где метод его создаёт/запрашивает. |
| `size`, `sizep`, `vl`, `vlens`, `nelems`, `datum_sizep` | Размер opaque-типа или значения переменной длины. Vl/vlens задаёт одно значение или массив таких значений; nelems — число элементов массива. |

- [`document.netcdf\NC_NOTNC4_def_opaque`](../../docs/core_catalog/bindings/document.lm2#L77074)

  Не реализовано для таблицы отправки.

  **Результат:** ::NC_ENOTNC4 Не реализовано для таблицы отправки.

  **Форма вызова [`NC_NOTNC4_def_opaque`](../../docs/core_catalog/bindings/document.lm2#L77074):**

  ```lm2
  document.netcdf\netcdf\NC_NOTNC4_def_opaque(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [dnotnc4.c:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=ru#line-307)

  Источник: [dnotnc4.c:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=ru#line-295) · [netcdf_dispatch.h.in:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_dispatch.h.in&lang=ru#line-213) · [LMX adapter: document.lm2:77050](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-77050)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_cbdfc65f3d5e527c).

  <a id="reading-method-capi_cbdfc65f3d5e527c"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\NC_NOTNC4_def_vlen`](../../docs/core_catalog/bindings/document.lm2#L70751)

  Не реализовано для таблицы отправки.

  **Результат:** ::NC_ENOTNC4 Не реализовано для таблицы отправки.

  **Форма вызова [`NC_NOTNC4_def_vlen`](../../docs/core_catalog/bindings/document.lm2#L70751):**

  ```lm2
  document.netcdf\netcdf\NC_NOTNC4_def_vlen(input_arg1 input_arg2 input_base_typeid input_arg4)
  ```

  **Реализация C:** [dnotnc4.c:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=ru#line-325)

  Источник: [dnotnc4.c:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=ru#line-313) · [netcdf_dispatch.h.in:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_dispatch.h.in&lang=ru#line-206) · [LMX adapter: document.lm2:70738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-70738)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_52277822afabf028).

  <a id="reading-method-capi_52277822afabf028"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_def_opaque`](../../docs/core_catalog/bindings/document.lm2#L77116)

  Создайте непрозрачный type. Укажите размер и имя.

  **Результат:** ::NC_NOERR Нет ошибок.
  ::NC_EBADID Неверный `ncid`.
  ::NC_EBADTYPE Неверный идентификатор type.
  ::NC_ENOTNC4 Не включен файл netCDF-4  или классическая модель.
  ::NC_EHDFERR Об ошибке сообщил слой HDF5.
  ::NC_ENAMEINUSE Это имя используется.
  ::NC_EMAXNAME Имя превышает максимальную длину. NC_MAX_NAME.
  ::NC_EBADNAME Name содержит недопустимые символы.
  ::NC_EPERM Попытка записи в файл, доступный read-only.
  ::NC_ENOTINDEFINE Не в режиме определения.

  **Форма вызова [`nc_def_opaque`](../../docs/core_catalog/bindings/document.lm2#L77116):**

  ```lm2
  document.netcdf\netcdf\nc_def_opaque(input_ncid input_size input_name input_xtypep)
  ```

  **Реализация C:** [dopaque.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdopaque.c&lang=ru#line-33)

  Источник: [dopaque.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdopaque.c&lang=ru#line-13) · [netcdf.h:888](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-888) · [LMX adapter: document.lm2:77100](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-77100)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_69e2a39e28bf605e).

  <a id="reading-method-capi_69e2a39e28bf605e"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_def_vlen`](../../docs/core_catalog/bindings/document.lm2#L70772)

  Создайте type переменной длины.

  **Результат:** ::NC_NOERR Нет ошибок.
  ::NC_EBADID Неверный `ncid`.
  ::NC_EBADTYPE Неверный идентификатор type.
  ::NC_ENOTNC4 Не включен файл netCDF-4  или классическая модель.
  ::NC_EHDFERR Об ошибке сообщил слой HDF5.
  ::NC_ENAMEINUSE Это имя используется.
  ::NC_EMAXNAME Имя превышает максимальную длину. NC_MAX_NAME.
  ::NC_EBADNAME Name содержит недопустимые символы.
  ::NC_EPERM Попытка записи в файл, доступный read-only.
  ::NC_ENOTINDEFINE Не в режиме определения.

  **Форма вызова [`nc_def_vlen`](../../docs/core_catalog/bindings/document.lm2#L70772):**

  ```lm2
  document.netcdf\netcdf\nc_def_vlen(input_ncid input_name input_base_typeid input_xtypep)
  ```

  **Реализация C:** [dvlen.c:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvlen.c&lang=ru#line-92)

  Источник: [dvlen.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvlen.c&lang=ru#line-66) · [netcdf.h:820](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-820) · [LMX adapter: document.lm2:70755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-70755)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_ed142449a1d2aa02).

  <a id="reading-method-capi_ed142449a1d2aa02"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_free_vlen`](../../docs/core_catalog/bindings/document.lm2#L77682)

  Эта function является частным случаем "nc_free_vlens", где nelem == 1.

  **Результат:** ::NC_NOERR Нет ошибок.

  **Форма вызова [`nc_free_vlen`](../../docs/core_catalog/bindings/document.lm2#L77682):**

  ```lm2
  document.netcdf\netcdf\nc_free_vlen(input_vl)
  ```

  <a id="worked-capi_74a7071b00924fa1"></a>
  **Пример на LMX · `nc_free_vlen`**

  Проверим, успешно ли завершился вызов `nc_free_vlen`.

  ```lm2
  int:
      status := document.netcdf\netcdf\nc_free_vlen(vl), succeeded := status = 0
  ```

  При успехе получим 1. При ошибке исходный код остаётся в `status`, по нему можно уточнить причину.

  **Реализация C:** [dvlen.c:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvlen.c&lang=ru#line-60)

  Источник: [dvlen.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvlen.c&lang=ru#line-51) · [netcdf.h:1858](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1858) · [LMX adapter: document.lm2:77675](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-77675)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_74a7071b00924fa1).

  <a id="reading-method-capi_74a7071b00924fa1"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_free_vlens`](../../docs/core_catalog/bindings/document.lm2#L77454)

  Когда вы читаете array instance типа VLEN, библиотека выделяет место для хранения данных в каждом VLEN в array (но не в самом array). Эти данные VLEN в конечном итоге должны быть освобождены, поэтому передайте pointer на array плюс количество элементов в array в эту function, когда вы закончите с данными, и она освободит все instance VLEN. Вызывающий объект по-прежнему несет ответственность за освобождение самого array, если он был выделен динамически.

  **Результат:** ::NC_NOERR Нет ошибок.

  **Форма вызова [`nc_free_vlens`](../../docs/core_catalog/bindings/document.lm2#L77454):**

  ```lm2
  document.netcdf\netcdf\nc_free_vlens(input_nelems input_vlens)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  предупреждение: эта function работает только в том случае, если базовый type type vlen имеет фиксированный размер. Это означает, что это atomic type, за исключением NC_STRING, или NC_ENUM, или NC_OPAQUE, или NC_COMPOUND, где все field составного type сами имеют фиксированный размер.

  </details>

  **Реализация C:** [dvlen.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvlen.c&lang=ru#line-39)

  Источник: [dvlen.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvlen.c&lang=ru#line-14) · [netcdf.h:1842](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1842) · [LMX adapter: document.lm2:77442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-77442)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_8a7bd71771cf02ac).

  <a id="reading-method-capi_8a7bd71771cf02ac"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_inq_opaque`](../../docs/core_catalog/bindings/document.lm2#L76411)

  Получите информацию о непрозрачном type.

  **Результат:** ::NC_NOERR Нет ошибок.
  ::NC_EBADID Неверный `ncid`.
  ::NC_EBADTYPE Неверный идентификатор type.
  ::NC_ENOTNC4 Не включен файл netCDF-4  или классическая модель.
  ::NC_EHDFERR Об ошибке сообщил слой HDF5.

  **Форма вызова [`nc_inq_opaque`](../../docs/core_catalog/bindings/document.lm2#L76411):**

  ```lm2
  document.netcdf\netcdf\nc_inq_opaque(input_ncid input_xtype input_name input_sizep)
  ```

  **Реализация C:** [dopaque.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdopaque.c&lang=ru#line-61)

  Источник: [dopaque.c:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdopaque.c&lang=ru#line-41) · [netcdf.h:892](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-892) · [LMX adapter: document.lm2:76397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-76397)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_523bfb96cafe9a3d).

  <a id="reading-method-capi_523bfb96cafe9a3d"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_inq_vlen`](../../docs/core_catalog/bindings/document.lm2#L76433)

  Узнайте о влене.

  **Результат:** ::NC_NOERR Нет ошибок.
  ::NC_EBADID Неверный `ncid`.
  ::NC_EBADTYPE Неверный идентификатор type.
  ::NC_ENOTNC4 Не включен файл netCDF-4  или классическая модель.
  ::NC_EHDFERR Об ошибке сообщил слой HDF5.

  **Форма вызова [`nc_inq_vlen`](../../docs/core_catalog/bindings/document.lm2#L76433):**

  ```lm2
  document.netcdf\netcdf\nc_inq_vlen(input_ncid input_xtype input_name input_datum_sizep input_base_nc_typep)
  ```

  **Реализация C:** [dvlen.c:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvlen.c&lang=ru#line-120)

  Источник: [dvlen.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvlen.c&lang=ru#line-100) · [netcdf.h:824](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-824) · [LMX adapter: document.lm2:76416](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-76416)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_5960b084bdc24380).

  <a id="reading-method-capi_5960b084bdc24380"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

### Копирование и освобождение значений

| Аргументы | Назначение и использование |
| --- | --- |
| `ncid` | Идентификатор файла/группы и, при работе с данными, переменной. Суффиксы in/out различают источник и назначение копирования. |
| `xtype`, `xtypeid` | Тип хранимого или передаваемого значения. Аргументы с окончанием p возвращают идентификатор типа там, где метод его создаёт/запрашивает. |
| `memory`, `count`, `nelems`, `copy`, `copyp`, `data` | Массив значений с числом элементов для глубокого копирования/освобождения. Copyp получает новый буфер; тип позволяет обработать вложенные строки и variable-length значения. |

- [`document.netcdf\nc_copy_data`](../../docs/core_catalog/bindings/document.lm2#L76014)

  Копировать вектор instance произвольного type. Это рекурсивно обходит instance верхнего уровня для копирования любых вложенных данных, таких как vlen, string и т. д.

  **Результат:** error code

  **Форма вызова [`nc_copy_data`](../../docs/core_catalog/bindings/document.lm2#L76014):**

  ```lm2
  document.netcdf\netcdf\nc_copy_data(input_ncid input_xtypeid input_memory input_count input_copy)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Предполагается, что ему передан pointer для подсчета instance xtype.
  предупреждение: nc_copy_data не копирует memory верхнего уровня, но предполагает, что был передан блок подходящего размера. Однако nc_copy_data_all выделяет копию memory верхнего уровня.

  Должно работать для любого format netcdf.

  </details>

  **Реализация C:** [dinstance.c:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdinstance.c&lang=ru#line-184)

  Источник: [dinstance.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdinstance.c&lang=ru#line-157) · [netcdf.h:1883](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1883) · [LMX adapter: document.lm2:75998](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-75998)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_478c57de784adbac).

  <a id="reading-method-capi_478c57de784adbac"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_copy_data_all`](../../docs/core_catalog/bindings/document.lm2#L76033)

  **Результат:** error code

  **Форма вызова [`nc_copy_data_all`](../../docs/core_catalog/bindings/document.lm2#L76033):**

  ```lm2
  document.netcdf\netcdf\nc_copy_data_all(input_ncid input_xtypeid input_memory input_count input_copyp)
  ```

  **Реализация C:** [dinstance.c:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdinstance.c&lang=ru#line-229)

  Источник: [dinstance.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdinstance.c&lang=ru#line-211) · [netcdf.h:1897](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1897) · [LMX adapter: document.lm2:76019](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-76019)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_80febe0712c8e96a).

  <a id="reading-method-capi_80febe0712c8e96a"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_free_string`](../../docs/core_catalog/bindings/document.lm2#L77471)

  Когда вы читаете array instance строкового типа, библиотека выделяет место для хранения string в array (но не для самого array). В конечном итоге string должны быть освобождены, поэтому передайте pointer на array плюс количество элементов в array в эту function, когда вы закончите с данными, и она освободит все instance string. Вызывающий объект по-прежнему несет ответственность за освобождение самого array, если он был выделен динамически.

  **Результат:** ::NC_NOERR Нет ошибок.

  **Форма вызова [`nc_free_string`](../../docs/core_catalog/bindings/document.lm2#L77471):**

  ```lm2
  document.netcdf\netcdf\nc_free_string(input_nelems input_data)
  ```

  <a id="worked-capi_955e3e5d165f1f62"></a>
  **Пример на LMX · `nc_free_string`**

  Проверим, успешно ли завершился вызов `nc_free_string`.

  ```lm2
  int:
      status := document.netcdf\netcdf\nc_free_string(nelems data), succeeded := status = 0
  ```

  При успехе получим 1. При ошибке исходный код остаётся в `status`, по нему можно уточнить причину.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Свободное строковое пространство, выделенное библиотекой.

  Когда вы читаете данные типа string array, библиотека выделяет место для хранения данных. Выделенные string должны быть освобождены, поэтому передайте в эту function pointer на array плюс количество элементов в array, когда вы закончите с данными, и она освободит выделенную строковую memory.

  предупреждение: это не освобождает сам array верхнего уровня, а только string, на которые он указывает.

  </details>

  **Реализация C:** [dvar.c:1320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvar.c&lang=ru#line-1320)

  Источник: [dvar.c:1302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvar.c&lang=ru#line-1302) · [netcdf.h:1831](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1831) · [LMX adapter: document.lm2:77459](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-77459)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_955e3e5d165f1f62).

  <a id="reading-method-capi_955e3e5d165f1f62"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_reclaim_data`](../../docs/core_catalog/bindings/document.lm2#L76299)

  Восстановить array instance произвольного type. Эта function предназначена для использования, например. nc_get_vara или вход, например. nc_put_vara. Эта function рекурсивно обходит instance верхнего уровня, чтобы восстановить любые вложенные данные, такие как vlen, string и т. д.

  **Результат:** error code

  **Форма вызова [`nc_reclaim_data`](../../docs/core_catalog/bindings/document.lm2#L76299):**

  ```lm2
  document.netcdf\netcdf\nc_reclaim_data(input_ncid input_xtypeid input_memory input_nelems)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  предупреждение: nc_reclaim_data не освобождает memory верхнего уровня, поскольку мы не знаем, как она была выделена.  Однако nc_reclaim_data_all пытается вернуть memory верхнего уровня.

  предупреждение: все блоки данных ниже верхнего уровня (например, instance string) будут восстановлены, поэтому не вызывайте, если в instance есть какие-либо статические данные.

  Должно работать для любого format netcdf.

  </details>

  **Реализация C:** [dinstance.c:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdinstance.c&lang=ru#line-95)

  Источник: [dinstance.c:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdinstance.c&lang=ru#line-63) · [netcdf.h:1862](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1862) · [LMX adapter: document.lm2:76284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-76284)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_bfa47070e49547bd).

  <a id="reading-method-capi_bfa47070e49547bd"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_reclaim_data_all`](../../docs/core_catalog/bindings/document.lm2#L76308)

  **Результат:** error code

  **Форма вызова [`nc_reclaim_data_all`](../../docs/core_catalog/bindings/document.lm2#L76308):**

  ```lm2
  document.netcdf\netcdf\nc_reclaim_data_all(input_ncid input_xtypeid input_memory input_nelems)
  ```

  **Реализация C:** [dinstance.c:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdinstance.c&lang=ru#line-146)

  Источник: [dinstance.c:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdinstance.c&lang=ru#line-129) · [netcdf.h:1881](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1881) · [LMX adapter: document.lm2:76284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-76284)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_91b18bd7ff0dbd57).

  <a id="reading-method-capi_91b18bd7ff0dbd57"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncaux_copy_data`](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_ecfbcbfadedf9650)

  **Форма вызова `ncaux_copy_data`:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

  Источник: [netcdf_aux.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_aux.h&lang=ru#line-51) · [Описание LMX: scientific_formats_netcdf.lmx:603](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fscientific_formats_netcdf.lmx&lang=ru#line-603)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_ecfbcbfadedf9650).

  <a id="reading-method-capi_ecfbcbfadedf9650"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncaux_copy_data_all`](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_fddf07b7e34051e8)

  **Форма вызова `ncaux_copy_data_all`:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

  Источник: [netcdf_aux.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_aux.h&lang=ru#line-52) · [Описание LMX: scientific_formats_netcdf.lmx:604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fscientific_formats_netcdf.lmx&lang=ru#line-604)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_fddf07b7e34051e8).

  <a id="reading-method-capi_fddf07b7e34051e8"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncaux_reclaim_data`](../../docs/core_catalog/bindings/document.lm2#L74846)

  Восстановить вектор instance произвольного type. Предназначен для использования, напр. nc_get_vara или вход, например. nc_put_vara. Это рекурсивно обходит instance верхнего уровня, чтобы вернуть любые вложенные данные, такие как vlen, string и т. д.

  **Результат:** error code

  **Форма вызова [`ncaux_reclaim_data`](../../docs/core_catalog/bindings/document.lm2#L74846):**

  ```lm2
  document.netcdf\netcdf\ncaux_reclaim_data(input_ncid input_xtype input_memory input_count)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Предполагается, что ему передан pointer для подсчета instance xtype.
  Восстанавливает любые вложенные данные.
  предупреждение: ncaux_reclaim_data не освобождает memory верхнего уровня, поскольку мы не знаем, как она была выделена.
  Однако ncaux_reclaim_data_all освобождает memory верхнего уровня.

  предупреждение: все блоки данных ниже верхнего уровня (например, instance string) будут восстановлены, поэтому не вызывайте, если в instance есть какие-либо статические данные.

  Должно работать для любого format netcdf.

  предупреждение: устарело в пользу соответствующей function в netcdf.h.
  Это всего лишь оболочки для nc_reclaim_data, nc_reclaim_data_all, nc_copy_data и nc_copy_data_all и они здесь для обратной совместимости.

  Восстановите выходное дерево данных из вызова, например. nc_get_vara или вход, например. nc_put_vara.
  Это рекурсивно обходит instance верхнего уровня, чтобы вернуть любые вложенные данные, такие как vlen, string и т. д.

  Эта function является просто оберткой nc_reclaim_data.

  </details>

  **Реализация C:** [daux.c:902](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdaux.c&lang=ru#line-902)

  Источник: [daux.c:886](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdaux.c&lang=ru#line-886) · [netcdf_aux.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_aux.h&lang=ru#line-26) · [LMX adapter: document.lm2:74832](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-74832)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_a0bd1a559e17595b).

  <a id="reading-method-capi_a0bd1a559e17595b"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncaux_reclaim_data_all`](../../docs/core_catalog/bindings/document.lm2#L74856)

  Эта function является просто оберткой nc_reclaim_data_all.

  **Результат:** error code

  **Форма вызова [`ncaux_reclaim_data_all`](../../docs/core_catalog/bindings/document.lm2#L74856):**

  ```lm2
  document.netcdf\netcdf\ncaux_reclaim_data_all(input_ncid input_xtype input_memory input_count)
  ```

  **Реализация C:** [daux.c:918](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdaux.c&lang=ru#line-918)

  Источник: [daux.c:908](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdaux.c&lang=ru#line-908) · [netcdf_aux.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_aux.h&lang=ru#line-50) · [LMX adapter: document.lm2:74832](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-74832)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_124bb3b7c0b7ec98).

  <a id="reading-method-capi_124bb3b7c0b7ec98"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

### Поиск, размеры и выравнивание типа

| Аргументы | Назначение и использование |
| --- | --- |
| `ncid` | Идентификатор файла/группы и, при работе с данными, переменной. Суффиксы in/out различают источник и назначение копирования. |
| `name` | Имя объекта/атрибута или путь к файлу. При inq имя используется для поиска либо заполняется результатом, как указано в сигнатуре метода. |
| `xtype`, `typeidp`, `base_nc_typep`, `datatype` | Тип хранимого или передаваемого значения. Аргументы с окончанием p возвращают идентификатор типа там, где метод его создаёт/запрашивает. |
| `size`, `nfieldsp`, `classp`, `ntypes`, `typeids`, `basetypep`, `alignp`, `datatype` | Места для размера, класса, базового типа и выравнивания; typeids/ntypes возвращают перечень пользовательских типов. |

- [`document.netcdf\NC_NOTNC4_inq_typeid`](../../docs/core_catalog/bindings/document.lm2#L70919)

  Получите идентификатор type из имени.

  **Результат:** ::NC_ENOTNC4 Не реализовано для таблицы отправки.

  **Форма вызова [`NC_NOTNC4_inq_typeid`](../../docs/core_catalog/bindings/document.lm2#L70919):**

  ```lm2
  document.netcdf\netcdf\NC_NOTNC4_inq_typeid(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [dnotnc4.c:740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=ru#line-740)

  Источник: [dnotnc4.c:729](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=ru#line-729) · [netcdf_dispatch.h.in:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_dispatch.h.in&lang=ru#line-202) · [LMX adapter: document.lm2:70908](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-70908)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_5c41036cbd5a3589).

  <a id="reading-method-capi_5c41036cbd5a3589"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\NC_NOTNC4_inq_typeids`](../../docs/core_catalog/bindings/document.lm2#L76780)

  Не реализовано для таблицы отправки.

  **Результат:** ::NC_ENOTNC4 Не реализовано для таблицы отправки.

  **Форма вызова [`NC_NOTNC4_inq_typeids`](../../docs/core_catalog/bindings/document.lm2#L76780):**

  ```lm2
  document.netcdf\netcdf\NC_NOTNC4_inq_typeids(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [dnotnc4.c:703](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=ru#line-703)

  Источник: [dnotnc4.c:692](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=ru#line-692) · [netcdf_dispatch.h.in:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_dispatch.h.in&lang=ru#line-229) · [LMX adapter: document.lm2:76761](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-76761)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_70f063beb029a845).

  <a id="reading-method-capi_70f063beb029a845"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\NC_NOTNC4_inq_user_type`](../../docs/core_catalog/bindings/document.lm2#L76457)

  Не реализовано для таблицы отправки.

  **Результат:** ::NC_ENOTNC4 Не реализовано для таблицы отправки.

  **Форма вызова [`NC_NOTNC4_inq_user_type`](../../docs/core_catalog/bindings/document.lm2#L76457):**

  ```lm2
  document.netcdf\netcdf\NC_NOTNC4_inq_user_type(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6 input_arg7)
  ```

  **Реализация C:** [dnotnc4.c:723](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=ru#line-723)

  Источник: [dnotnc4.c:708](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=ru#line-708) · [netcdf_dispatch.h.in:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_dispatch.h.in&lang=ru#line-230) · [LMX adapter: document.lm2:76438](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-76438)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_014567aa24d74df8).

  <a id="reading-method-capi_014567aa24d74df8"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_inq_type`](../../docs/core_catalog/bindings/document.lm2#L76393)

  Получите имя и размер type.

  **Результат:** ::NC_NOERR Нет ошибок.

  ::NC_EBADTYPE Неверный type.

  ::NC_ENOTNC4 Поиск определяемого пользователем type в файле netCDF-3 .

  ::NC_ESTRICTNC3 Поиск определяемого пользователем type в файле netCDF-4 , для которого включена классическая модель.

  ::NC_EBADGRPID Плохая группа ID в ncid.

  ::NC_EBADID type ID не найден.

  ::NC_EHDFERR Уровень HDF5 сообщил об ошибке.

  <h1>Пример</h1>

  Этот пример взят из тестовой программы tst_enums.c и использует все возможные function запроса для type перечисления.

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

  **Форма вызова [`nc_inq_type`](../../docs/core_catalog/bindings/document.lm2#L76393):**

  ```lm2
  document.netcdf\netcdf\nc_inq_type(input_ncid input_xtype input_name input_size)
  ```

  **Реализация C:** [dfile.c:1758](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfile.c&lang=ru#line-1758)

  Источник: [dfile.c:1692](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfile.c&lang=ru#line-1692) · [netcdf.h:745](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-745) · [LMX adapter: document.lm2:76372](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-76372)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_6c2680747e67b709).

  <a id="reading-method-capi_6c2680747e67b709"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_inq_typeid`](../../docs/core_catalog/bindings/document.lm2#L70935)

  Получите идентификатор type по имени, которое может быть полным именем.

  **Результат:** ::NC_NOERR Нет ошибок.
  ::NC_EBADID Неверный `ncid`.
  ::NC_EBADTYPE Неверный идентификатор type.
  ::NC_ENOTNC4 Не включен файл netCDF-4  или классическая модель.
  ::NC_EHDFERR Об ошибке сообщил слой HDF5.

  **Форма вызова [`nc_inq_typeid`](../../docs/core_catalog/bindings/document.lm2#L70935):**

  ```lm2
  document.netcdf\netcdf\nc_inq_typeid(input_ncid input_name input_typeidp)
  ```

  **Реализация C:** [dtype.c:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdtype.c&lang=ru#line-102)

  Источник: [dtype.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdtype.c&lang=ru#line-83) · [netcdf.h:749](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-749) · [LMX adapter: document.lm2:70923](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-70923)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_e24ec1da8e63afe6).

  <a id="reading-method-capi_e24ec1da8e63afe6"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_inq_typeids`](../../docs/core_catalog/bindings/document.lm2#L76818)

  Найдите все определяемые пользователем type для местоположения. При этом будут найдены все определяемые пользователем type в группе.

  **Результат:** ::NC_NOERR Нет ошибок.
  ::NC_EBADID Неверный NCID.

  **Форма вызова [`nc_inq_typeids`](../../docs/core_catalog/bindings/document.lm2#L76818):**

  ```lm2
  document.netcdf\netcdf\nc_inq_typeids(input_ncid input_ntypes input_typeids)
  ```

  **Реализация C:** [dgroup.c:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdgroup.c&lang=ru#line-245)

  Источник: [dgroup.c:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdgroup.c&lang=ru#line-234) · [netcdf.h:710](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-710) · [LMX adapter: document.lm2:76808](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-76808)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_fa6751c816e4ec04).

  <a id="reading-method-capi_fa6751c816e4ec04"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_inq_user_type`](../../docs/core_catalog/bindings/document.lm2#L76505)

  Узнайте о type, определяемом пользователем.

  **Результат:** ::NC_NOERR Нет ошибок.
  ::NC_EBADID Неверный `ncid`.
  ::NC_EBADTYPE Неверный идентификатор type.
  ::NC_ENOTNC4 Не включен файл netCDF-4  или классическая модель.
  ::NC_EHDFERR Об ошибке сообщил слой HDF5.

  **Форма вызова [`nc_inq_user_type`](../../docs/core_catalog/bindings/document.lm2#L76505):**

  ```lm2
  document.netcdf\netcdf\nc_inq_user_type(input_ncid input_xtype input_name input_size input_base_nc_typep input_nfieldsp input_classp)
  ```

  **Реализация C:** [dtype.c:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdtype.c&lang=ru#line-146)

  Источник: [dtype.c:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdtype.c&lang=ru#line-110) · [netcdf.h:838](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-838) · [LMX adapter: document.lm2:76482](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-76482)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_14dea96e40318c1c).

  <a id="reading-method-capi_14dea96e40318c1c"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncaux_inq_any_type`](../../docs/core_catalog/bindings/document.lm2#L76478)

  **Форма вызова [`ncaux_inq_any_type`](../../docs/core_catalog/bindings/document.lm2#L76478):**

  ```lm2
  document.netcdf\netcdf\ncaux_inq_any_type(input_ncid input_typeid input_name input_size input_basetypep input_nfieldsp input_classp)
  ```

  **Реализация C:** [daux.c:927](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdaux.c&lang=ru#line-927)

  Источник: [netcdf_aux.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_aux.h&lang=ru#line-57) · [LMX adapter: document.lm2:76461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-76461)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_9c44967fa4688704).

  <a id="reading-method-capi_9c44967fa4688704"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncaux_type_alignment`](../../docs/core_catalog/bindings/document.lm2#L75443)

  Берет любой type

  **Форма вызова [`ncaux_type_alignment`](../../docs/core_catalog/bindings/document.lm2#L75443):**

  ```lm2
  document.netcdf\netcdf\ncaux_type_alignment(input_xtype input_ncid input_alignp)
  ```

  **Реализация C:** [daux.c:938](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdaux.c&lang=ru#line-938)

  Источник: [daux.c:933](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdaux.c&lang=ru#line-933) · [netcdf_aux.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_aux.h&lang=ru#line-83) · [LMX adapter: document.lm2:75434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-75434)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_fc506059e074e545).

  <a id="reading-method-capi_fc506059e074e545"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nctypelen`](../../docs/core_catalog/bindings/document.lm2#L77508)

  Эта function v2 используется в программе nc_test.

  **Результат:** Длина type в byte или -1, если type не найден.

  **Форма вызова [`nctypelen`](../../docs/core_catalog/bindings/document.lm2#L77508):**

  ```lm2
  document.netcdf\netcdf\nctypelen(input_datatype)
  ```

  <a id="worked-capi_4df8717902fc9622"></a>
  **Пример на LMX · `nctypelen`**

  Сверим ответ `nctypelen` с контрольным значением `expected` того же типа.

  ```lm2
  int:
      observed := document.netcdf\netcdf\nctypelen(datatype)
      matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Найдите длину type. Это то, сколько места требуется в memory для хранения одного элемента этого type.

  </details>

  **Реализация C:** [dvar.c:1091](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvar.c&lang=ru#line-1091)

  Источник: [dvar.c:1080](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvar.c&lang=ru#line-1080) · [netcdf.h:1989](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1989) · [LMX adapter: document.lm2:77501](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-77501)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_4df8717902fc9622).

  <a id="reading-method-capi_4df8717902fc9622"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

[Все группы операторов](../operators.ru.md) · [Многомерные научные данные](document-netcdf.ru.md)
