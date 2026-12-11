# Описание переменных

Описание переменных — библиотеки netCDF и PnetCDF.

[Все группы операторов](../operators.ru.md) · [Многомерные научные данные](document-netcdf.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\netcdf`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| netCDF | [Справка](../../docs/core_catalog/bindings/scientific_formats_netcdf.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L70192) | Чтение и запись научных массивов, размерностей, переменных и метаданных. |
| PnetCDF | [Справка](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L79789) | Параллельный NetCDF предоставляет метаданные научных массивов и ввод-вывод через файловые дескрипторы с поддержкой MPI. |

<a id="purpose-variables"></a>
## Описание переменных

Переменную объявляют именем, типом и списком измерений. Её идентификатор затем используют для чтения, записи и настройки chunk, фильтров или заполнения; поиск имени возвращает отдельный код результата.

### Объявление, поиск и описание переменной

| Аргументы | Назначение и использование |
| --- | --- |
| `ncid`, `varid`, `hid` | Идентификатор файла/группы и, при работе с данными, переменной. Суффиксы in/out различают источник и назначение копирования. |
| `name` | Имя объекта/атрибута или путь к файлу. При inq имя используется для поиска либо заполняется результатом, как указано в сигнатуре метода. |
| `xtype`, `xtypep` | Тип хранимого или передаваемого значения. Аргументы с окончанием p возвращают идентификатор типа там, где метод его создаёт/запрашивает. |
| `dimidsp`, `ndims`, `ndimsp`, `dimids` | Измерение и его длина; переменная получает массив dimids из ndims элементов. Include_parents включает измерения родительских групп в запрос. |
| `varidp`, `dimidsp`, `xtypep`, `ndimsp`, `nattsp`, `nvars`, `varids` | Результаты поиска/описания переменной: ID, тип, размерности и число атрибутов; varids/nvars возвращают перечень переменных. |

- [`document\netcdf\NC_NOTNC4_inq_varids`](../../docs/core_catalog/bindings/document.lm2#L77864)

  Не реализовано для таблицы отправки.

  **Результат:** ::NC_ENOTNC4 Не реализовано для таблицы отправки.

  **Форма вызова [`NC_NOTNC4_inq_varids`](../../docs/core_catalog/bindings/document.lm2#L77864):**

  ```lm2
  document\netcdf\netcdf\NC_NOTNC4_inq_varids(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [dnotnc4.c:670](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=ru#line-670)

  Источник: [dnotnc4.c:659](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dnotnc4.c#L659) · [netcdf_dispatch.h.in:227](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L227)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_869a5ee4046bb2bc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\NC_RO_def_var`](../../docs/core_catalog/bindings/document.lm2#L71409)

  Запрещен доступ read-only.

  **Результат:** ::NC_EPERM Не разрешено.

  **Форма вызова [`NC_RO_def_var`](../../docs/core_catalog/bindings/document.lm2#L71409):**

  ```lm2
  document\netcdf\netcdf\NC_RO_def_var(input_ncid input_name input_xtype input_ndims input_dimidsp input_varidp)
  ```

  **Реализация C:** [dreadonly.c:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdreadonly.c&lang=ru#line-114)

  Источник: [dreadonly.c:100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dreadonly.c#L100) · [netcdf_dispatch.h.in:176](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L176)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_a9ce9e32baddc26f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\NC_RO_rename_var`](../../docs/core_catalog/bindings/document.lm2#L71733)

  Запрещен доступ read-only.

  **Результат:** ::NC_EPERM Не разрешено.

  **Форма вызова [`NC_RO_rename_var`](../../docs/core_catalog/bindings/document.lm2#L71733):**

  ```lm2
  document\netcdf\netcdf\NC_RO_rename_var(input_ncid input_varid input_name)
  ```

  **Реализация C:** [dreadonly.c:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdreadonly.c&lang=ru#line-149)

  Источник: [dreadonly.c:138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dreadonly.c#L138) · [netcdf_dispatch.h.in:178](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L178)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_7eb0ebe92b787783).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\cdl_hdr_inq_var`](../../docs/core_catalog/bindings/document.lm2#L95931)

  Возвращает метаданные переменной, заданные ее ID, 'varid'. . Возвращенные метаданные включают имя переменной, внешний datatype netCDF, количество измерений и pointer на array, хранящие все идентификаторы измерений. Примечание. Пользователи не должны изменять содержимое, указанное argument 'name' и 'dimids'.

  **Форма вызова [`cdl_hdr_inq_var`](../../docs/core_catalog/bindings/document.lm2#L95931):**

  ```lm2
  document\netcdf\pnetcdf\cdl_hdr_inq_var(input_hid input_varid input_name input_xtype input_ndims input_dimids)
  ```

  **Реализация C:** [cdl_header_parser.c:961](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Fcdl_header_parser.c&lang=ru#line-961)

  Источник: [cdl_header_parser.c:955](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/cdl_header_parser.c#L955) · [pnetcdf.h.in:4596](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L4596)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_470e3e63720d5a08).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\nc_def_var`](../../docs/core_catalog/bindings/document.lm2#L71431)

  Начать _var

  **Результат:** ::NC_NOERR Нет ошибок.
  ::NC_EBADID Неверный NCID.
  ::NC_ENOTINDEFINE Не в режиме определения.
  ::NC_ESTRICTNC3 Попытка операции netcdf-4 со строгим файлом nc3 netcdf-4.
  ::NC_EMAXVARS NC_MAX_VARS exceeded [Не применяется после 4.5.0]
  ::NC_EBADTYPE Bad type.
  ::NC_EINVAL Неверный ввод.
  ::NC_ENAMEINUSE Имя уже используется.
  ::NC_EPERM Попытка создать object в файле, доступном read-only.

  **Пример из документации:**

  ```c
     #include <netcdf.h>
     ...
     int  status;
     int  ncid;
     int  lat_dim, lon_dim, time_dim;
     int  rh_id;
     int  rh_dimids[3];
     ...
     status = nc_create("foo.nc", NC_NOCLOBBER, &ncid);
     if (status != NC_NOERR) handle_error(status);
     ...

     status = nc_def_dim(ncid, "lat", 5L, &lat_dim);
     if (status != NC_NOERR) handle_error(status);
     status = nc_def_dim(ncid, "lon", 10L, &lon_dim);
     if (status != NC_NOERR) handle_error(status);
     status = nc_def_dim(ncid, "time", NC_UNLIMITED, &time_dim);
     if (status != NC_NOERR) handle_error(status);
     ...

     rh_dimids[0] = time_dim;
     rh_dimids[1] = lat_dim;
     rh_dimids[2] = lon_dim;
     status = nc_def_var (ncid, "rh", NC_DOUBLE, 3, rh_dimids, &rh_id);
     if (status != NC_NOERR) handle_error(status);
  ```

  **Форма вызова [`nc_def_var`](../../docs/core_catalog/bindings/document.lm2#L71431):**

  ```lm2
  document\netcdf\netcdf\nc_def_var(input_ncid input_name input_xtype input_ndims input_dimidsp input_varidp)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Определите новую переменную.

  Эта function добавляет новую переменную в открытый dataset или группу netCDF.
  Он возвращает (в качестве argument) переменную ID, учитывая имя переменной netCDF ID,
  , type переменной, количество измерений и список идентификаторов измерений.

  nc_def_var_example Пример

  Вот пример использования nc_def_var для создания переменной с именем rh type double с тремя измерениями, временем, широтой и долготой в новом dataset netCDF с именем foo.nc:

  </details>

  **Реализация C:** [dvar.c:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvar.c&lang=ru#line-216)

  Источник: [dvar.c:141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvar.c#L141) · [netcdf.h:1239](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1239)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_d37cf70c99e74823).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_inq_var`](../../docs/core_catalog/bindings/document.lm2#L76005)

  Пример nc_inq_var_example_id_query_2 (найти ID переменной)

  **Результат:** ::NC_NOERR Нет ошибок.
  ::NC_EBADID Неверный NCID.
  ::NC_ENOTVAR Недопустимая переменная ID.

  **Пример из документации:**

  ```c
       #include <netcdf.h>
          ...
       int  status
       int  ncid;
       int  rh_id;
       nc_type rh_type;
       int rh_ndims;
       int  rh_dimids[NC_MAX_VAR_DIMS];
       int rh_natts
          ...
       status = nc_open ("foo.nc", NC_NOWRITE, &ncid);
       if (status != NC_NOERR) handle_error(status);
          ...
       status = nc_inq_varid (ncid, "rh", &rh_id);
       if (status != NC_NOERR) handle_error(status);
       status = nc_inq_var (ncid, rh_id, 0, &rh_type, &rh_ndims, rh_dimids,
                            &rh_natts);
       if (status != NC_NOERR) handle_error(status);
  ```

  **Форма вызова [`nc_inq_var`](../../docs/core_catalog/bindings/document.lm2#L76005):**

  ```lm2
  document\netcdf\netcdf\nc_inq_var(input_ncid input_varid input_name input_xtypep input_ndimsp input_dimidsp input_nattsp)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вот пример использования nc_inq_var() для получения информации о переменной с именем rh в существующем dataset netCDF с именем foo.nc:

  </details>

  **Реализация C:** [dvarinq.c:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarinq.c&lang=ru#line-124)

  Источник: [dvarinq.c:68](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarinq.c#L68) · [netcdf.h:1246](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1246)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_a3cc35a377878e4b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_inq_varid`](../../docs/core_catalog/bindings/document.lm2#L71584)

  Пример nc_inq_varid_example_id_query (найти ID переменной)

  **Результат:** ::NC_NOERR Нет ошибок.
  ::NC_EBADID Неверный NCID.
  ::NC_ENOTVAR Недопустимая переменная ID.

  **Пример из документации:**

  ```c
       #include <netcdf.h>
          ...
       int  status, ncid, rh_id;
          ...
       status = nc_open("foo.nc", NC_NOWRITE, &ncid);
       if (status != NC_NOERR) handle_error(status);
          ...
       status = nc_inq_varid (ncid, "rh", &rh_id);
       if (status != NC_NOERR) handle_error(status);
  ```

  **Форма вызова [`nc_inq_varid`](../../docs/core_catalog/bindings/document.lm2#L71584):**

  ```lm2
  document\netcdf\netcdf\nc_inq_varid(input_ncid input_name input_varidp)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вот пример использования nc_inq_varid для определения ID переменной с именем rh в существующем dataset netCDF с именем foo.nc:

  </details>

  **Реализация C:** [dvarinq.c:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarinq.c&lang=ru#line-60)

  Источник: [dvarinq.c:22](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarinq.c#L22) · [netcdf.h:1250](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1250)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_f5aee3a7923cf9c6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_inq_varids`](../../docs/core_catalog/bindings/document.lm2#L77947)

  Получите список идентификаторов для всех переменных в группе.

  **Результат:** ::NC_NOERR Нет ошибок.
  ::NC_EBADID Неверный NCID.

  **Форма вызова [`nc_inq_varids`](../../docs/core_catalog/bindings/document.lm2#L77947):**

  ```lm2
  document\netcdf\netcdf\nc_inq_varids(input_ncid input_nvars input_varids)
  ```

  **Реализация C:** [dgroup.c:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdgroup.c&lang=ru#line-207)

  Источник: [dgroup.c:197](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dgroup.c#L197) · [netcdf.h:701](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L701)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_e6386adb2874c50f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_inq_varname`](../../docs/core_catalog/bindings/document.lm2#L75963)

  **Результат:** ::NC_NOERR Нет ошибок.
  ::NC_EBADID Неверный NCID.
  ::NC_ENOTVAR Недопустимая переменная ID.

  **Форма вызова [`nc_inq_varname`](../../docs/core_catalog/bindings/document.lm2#L75963):**

  ```lm2
  document\netcdf\netcdf\nc_inq_varname(input_ncid input_varid input_name)
  ```

  **Реализация C:** [dvarinq.c:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarinq.c&lang=ru#line-156)

  Источник: [dvarinq.c:137](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarinq.c#L137) · [netcdf.h:1253](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1253)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_5c55614b1020eda2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_inq_varnatts`](../../docs/core_catalog/bindings/document.lm2#L76182)

  Узнайте, сколько атрибутов связано с переменной.

  **Результат:** ::NC_NOERR Нет ошибок.
  ::NC_EBADID Неверный NCID.
  ::NC_ENOTVAR Недопустимая переменная ID.

  **Форма вызова [`nc_inq_varnatts`](../../docs/core_catalog/bindings/document.lm2#L76182):**

  ```lm2
  document\netcdf\netcdf\nc_inq_varnatts(input_ncid input_varid input_nattsp)
  ```

  **Реализация C:** [dvarinq.c:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarinq.c&lang=ru#line-249)

  Источник: [dvarinq.c:231](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarinq.c#L231) · [netcdf.h:1265](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1265)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_1990d8bde4ea7808).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_inq_varndims`](../../docs/core_catalog/bindings/document.lm2#L76198)

  Узнайте, сколько измерений связано с переменной.

  **Результат:** ::NC_NOERR Нет ошибок.
  ::NC_EBADID Неверный NCID.
  ::NC_ENOTVAR Недопустимая переменная ID.

  **Форма вызова [`nc_inq_varndims`](../../docs/core_catalog/bindings/document.lm2#L76198):**

  ```lm2
  document\netcdf\netcdf\nc_inq_varndims(input_ncid input_varid input_ndimsp)
  ```

  **Реализация C:** [dvarinq.c:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarinq.c&lang=ru#line-202)

  Источник: [dvarinq.c:184](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarinq.c#L184) · [netcdf.h:1259](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1259)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_04ab56fc199fc37d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_inq_vartype`](../../docs/core_catalog/bindings/document.lm2#L76427)

  Узнайте type переменной.

  **Результат:** ::NC_NOERR Нет ошибок.
  ::NC_EBADID Неверный NCID.
  ::NC_ENOTVAR Недопустимая переменная ID.

  **Форма вызова [`nc_inq_vartype`](../../docs/core_catalog/bindings/document.lm2#L76427):**

  ```lm2
  document\netcdf\netcdf\nc_inq_vartype(input_ncid input_varid input_xtypep)
  ```

  **Реализация C:** [dvarinq.c:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarinq.c&lang=ru#line-178)

  Источник: [dvarinq.c:162](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarinq.c#L162) · [netcdf.h:1256](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1256)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_0e95e65422892144).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_rename_var`](../../docs/core_catalog/bindings/document.lm2#L71757)

  Переименуйте переменную.

  **Результат:** ::NC_NOERR Нет ошибок.
  ::NC_EBADID Неверный NCID.
  ::NC_ENOTVAR Неверное имя переменной. ID.
  ::NC_EBADNAME Неверное имя.
  ::NC_EMAXNAME Имя слишком длинное.
  ::NC_ENAMEINUSE Имя используется.
  ::NC_ENOMEM Недостаточно memory.

  **Пример из документации:**

  ```c
     #include <netcdf.h>
     ...
     int  status;
     int  ncid;
     int  rh_id;
     ...
     status = nc_open("foo.nc", NC_WRITE, &ncid);
     if (status != NC_NOERR) handle_error(status);
     ...
     status = nc_redef(ncid);
     if (status != NC_NOERR) handle_error(status);
     status = nc_inq_varid (ncid, "rh", &rh_id);
     if (status != NC_NOERR) handle_error(status);
     status = nc_rename_var (ncid, rh_id, "rel_hum");
     if (status != NC_NOERR) handle_error(status);
     status = nc_enddef(ncid);
     if (status != NC_NOERR) handle_error(status);
  ```

  **Форма вызова [`nc_rename_var`](../../docs/core_catalog/bindings/document.lm2#L71757):**

  ```lm2
  document\netcdf\netcdf\nc_rename_var(input_ncid input_varid input_name)
  ```

  <a id="worked-capi_8ed84bddddd0cca2"></a>
  **Пример на LMX · `nc_rename_var`**

  Проверим, успешно ли завершился вызов `nc_rename_var`.

  ```lm2
  int: status document\netcdf\netcdf\nc_rename_var(ncid varid name)
  int: succeeded status = 0
  ```

  При успехе получим 1. При ошибке исходный код остаётся в `status`, по нему можно уточнить причину.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function изменяет имя переменной netCDF в открытом файле или группе netCDF. Вы не можете переименовать переменную, чтобы она имела имя любой существующей переменной.

  Для классического format, format битового offset 64 и netCDF-4/HDF5  с классическим режимом, если новое имя длиннее старого, dataset netCDF должен находиться в режиме определения.

  Для файлов netCDF-4/HDF5  переименование переменной изменяет порядок переменных в файле. Переименованная переменная становится последней переменной в файле.

  nc_rename_var_example Пример

  Вот пример использования nc_rename_var для переименования переменной rh в rel_hum в существующем dataset netCDF с именем foo.nc:

  </details>

  **Реализация C:** [dvar.c:948](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvar.c&lang=ru#line-948)

  Источник: [dvar.c:890](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvar.c#L890) · [netcdf.h:1268](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1268)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_8ed84bddddd0cca2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\ncmpi_def_var`](../../docs/core_catalog/bindings/document.lm2#L80104)

  **Форма вызова [`ncmpi_def_var`](../../docs/core_catalog/bindings/document.lm2#L80104):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_def_var(input_ncid input_name input_xtype input_ndims input_dimidsp input_varidp)
  ```

  **Реализация C:** [variable.c:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Fvariable.c&lang=ru#line-24)

  Источник: [pnetcdf.h.in:814](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L814) · [pnetcdf.m4:1130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1130)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_ddb1e0d510fe79c9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_inq_var`](../../docs/core_catalog/bindings/document.lm2#L83514)

  **Форма вызова [`ncmpi_inq_var`](../../docs/core_catalog/bindings/document.lm2#L83514):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_inq_var(input_ncid input_varid input_name input_xtypep input_ndimsp input_dimidsp input_nattsp)
  ```

  **Реализация C:** [variable.c:311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Fvariable.c&lang=ru#line-311)

  Источник: [pnetcdf.h.in:875](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L875) · [variable.c:308](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/variable.c#L308)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_85dd51e689f17e90).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_inq_varid`](../../docs/core_catalog/bindings/document.lm2#L80131)

  **Форма вызова [`ncmpi_inq_varid`](../../docs/core_catalog/bindings/document.lm2#L80131):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_inq_varid(input_ncid input_name input_varidp)
  ```

  **Реализация C:** [variable.c:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Fvariable.c&lang=ru#line-289)

  Источник: [pnetcdf.h.in:879](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L879) · [variable.c:286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/variable.c#L286)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_8896a1fa5c62cfff).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_inq_varname`](../../docs/core_catalog/bindings/document.lm2#L83459)

  **Форма вызова [`ncmpi_inq_varname`](../../docs/core_catalog/bindings/document.lm2#L83459):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_inq_varname(input_ncid input_varid input_name)
  ```

  **Реализация C:** [variable.c:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Fvariable.c&lang=ru#line-345)

  Источник: [pnetcdf.h.in:882](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L882) · [variable.c:342](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/variable.c#L342)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_98a0a6e0c507d8c0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_inq_varnatts`](../../docs/core_catalog/bindings/document.lm2#L90584)

  **Форма вызова [`ncmpi_inq_varnatts`](../../docs/core_catalog/bindings/document.lm2#L90584):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_inq_varnatts(input_ncid input_varid input_nattsp)
  ```

  **Реализация C:** [variable.c:463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Fvariable.c&lang=ru#line-463)

  Источник: [pnetcdf.h.in:894](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L894) · [variable.c:460](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/variable.c#L460)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_a6567e217ce48677).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_inq_varndims`](../../docs/core_catalog/bindings/document.lm2#L90597)

  **Форма вызова [`ncmpi_inq_varndims`](../../docs/core_catalog/bindings/document.lm2#L90597):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_inq_varndims(input_ncid input_varid input_ndimsp)
  ```

  **Реализация C:** [variable.c:404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Fvariable.c&lang=ru#line-404)

  Источник: [pnetcdf.h.in:888](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L888) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_0fbac260f3f9b604).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_inq_vartype`](../../docs/core_catalog/bindings/document.lm2#L95887)

  **Форма вызова [`ncmpi_inq_vartype`](../../docs/core_catalog/bindings/document.lm2#L95887):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_inq_vartype(input_ncid input_varid input_xtypep)
  ```

  **Реализация C:** [variable.c:372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Fvariable.c&lang=ru#line-372)

  Источник: [pnetcdf.h.in:885](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L885) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_12b108fcce8b74a9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_rename_var`](../../docs/core_catalog/bindings/document.lm2#L80254)

  **Форма вызова [`ncmpi_rename_var`](../../docs/core_catalog/bindings/document.lm2#L80254):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_rename_var(input_ncid input_varid input_name)
  ```

  **Реализация C:** [variable.c:603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Fvariable.c&lang=ru#line-603)

  Источник: [pnetcdf.h.in:821](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L821) · [variable.c:600](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/variable.c#L600)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_00f17b2dec580ede).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

<a id="example-capi_f5aee3a7923cf9c6"></a>
#### Пример на LMX · `nc_inq_varid`

В открытом пустом наборе NetCDF найдём переменную `missing_variable`. Передадим строку C и место под идентификатор.

```lm2
MissingVariable:
    int: dataset
    const_char_ptr: name
    @int: variableId
    return: int
    run:
        return: document\netcdf\netcdf\nc_inq_varid(dataset name variableId)
```

Код `NC_ENOTVAR` (−49) означает, что такого имени нет. Использовать идентификатор можно только при успешном поиске.

[`nc_inq_varid`](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_f5aee3a7923cf9c6) · [Исходные данные](../../docs/core_catalog/bindings/scientific_formats_netcdf.help.lm2#L60) · [Проверка вызова](../../docs/core_catalog/bindings/scientific_formats_netcdf.help.lm2#L75)

**Практические примеры**

- [Сохранить измерения в классическом netCDF](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#scenario-more_data_netcdf_values)

<a id="example-capi_8896a1fa5c62cfff"></a>
#### Пример на LMX · `ncmpi_inq_varid`

Откроем пустой набор PnetCDF из одного процесса MPI с `MPI_COMM_SELF`. Запросим переменную `missing_variable` и передадим поле для её номера.

```lm2
ParallelLookup:
    int: dataset
    const_char_ptr: name
    @int: variableId
    return: int
    run:
        return: document\netcdf\pnetcdf\ncmpi_inq_varid(dataset name variableId)
```

Код −49 соответствует `NC_ENOTVAR`. Прежде чем читать данные, нужно выбрать имя из существующих переменных.

[`ncmpi_inq_varid`](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_8896a1fa5c62cfff) · [Исходные данные](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.help.lm2#L57) · [Проверка вызова](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.help.lm2#L72)

**Практические примеры**

- [Выполнить коллективный ввод-вывод PnetCDF](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#scenario-more_data_pnetcdf_collective)

### Размещение, заполнение и фильтры

| Аргументы | Назначение и использование |
| --- | --- |
| `ncid`, `varid`, `ncid_in`, `ncid_out` | Идентификатор файла/группы и, при работе с данными, переменной. Суффиксы in/out различают источник и назначение копирования. |
| `name` | Имя объекта/атрибута или путь к файлу. При inq имя используется для поиска либо заполняется результатом, как указано в сигнатуре метода. |
| `xtype`, `typeid1` | Тип хранимого или передаваемого значения. Аргументы с окончанием p возвращают идентификатор типа там, где метод его создаёт/запрашивает. |
| `nparams`, `id`, `params`, `filterids`, `nfilters`, `size`, `nelems`, `preemption` | Ёмкость и число элементов chunk cache, политика вытеснения, выравнивание или фильтр с массивом параметров. Inq получает текущие настройки, set/def задаёт новые. |
| `no_fill`, `fill_value`, `chunksizesp`, `storage`, `shuffle`, `deflate`, `deflate_level`, `endian` | Способ размещения и размеры chunk, заполнение, фильтры, порядок байтов и квантование. Fill_value имеет тип переменной. |

- [`document\netcdf\NC_NOOP_inq_var_filter_ids`](../../docs/core_catalog/bindings/document.lm2#L76566)

  Нет операции для запроса фильтра. Сообщает об отсутствии фильтров.

  **Результат:** ::NC_NOERR Нет ошибок.

  **Форма вызова [`NC_NOOP_inq_var_filter_ids`](../../docs/core_catalog/bindings/document.lm2#L76566):**

  ```lm2
  document\netcdf\netcdf\NC_NOOP_inq_var_filter_ids(input_ncid input_varid input_nfilters input_filterids)
  ```

  **Реализация C:** [dnotnc4.c:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=ru#line-122)

  Источник: [dnotnc4.c:110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dnotnc4.c#L110) · [netcdf_dispatch.h.in:192](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L192)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_855542a0a7d4e68e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\NC_NOOP_inq_var_filter_info`](../../docs/core_catalog/bindings/document.lm2#L76745)

  Нет операций для запроса информации о фильтре. Всегда возвращает NC_ENOFILTER.

  **Результат:** ::NC_ENOFILTER Фильтр не определен.

  **Форма вызова [`NC_NOOP_inq_var_filter_info`](../../docs/core_catalog/bindings/document.lm2#L76745):**

  ```lm2
  document\netcdf\netcdf\NC_NOOP_inq_var_filter_info(input_ncid input_varid input_id input_nparams input_params)
  ```

  **Реализация C:** [dnotnc4.c:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=ru#line-141)

  Источник: [dnotnc4.c:128](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dnotnc4.c#L128) · [netcdf_dispatch.h.in:193](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L193)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_1b166bce154036a1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\NC_NOTNC4_def_var_chunking`](../../docs/core_catalog/bindings/document.lm2#L75721)

  Не реализовано для таблицы отправки.

  **Результат:** ::NC_ENOTNC4 Не реализовано для таблицы отправки.

  **Форма вызова [`NC_NOTNC4_def_var_chunking`](../../docs/core_catalog/bindings/document.lm2#L75721):**

  ```lm2
  document\netcdf\netcdf\NC_NOTNC4_def_var_chunking(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [dnotnc4.c:527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=ru#line-527)

  Источник: [dnotnc4.c:515](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dnotnc4.c#L515) · [netcdf_dispatch.h.in:216](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L216)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_f6e0e3f51e5678df).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\NC_NOTNC4_def_var_deflate`](../../docs/core_catalog/bindings/document.lm2#L70385)

  Не реализовано для таблицы отправки.

  **Результат:** ::NC_ENOTNC4 Не реализовано для таблицы отправки.

  **Форма вызова [`NC_NOTNC4_def_var_deflate`](../../docs/core_catalog/bindings/document.lm2#L70385):**

  ```lm2
  document\netcdf\netcdf\NC_NOTNC4_def_var_deflate(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
  ```

  **Реализация C:** [dnotnc4.c:493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=ru#line-493)

  Источник: [dnotnc4.c:480](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dnotnc4.c#L480) · [netcdf_dispatch.h.in:214](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L214)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_72097f93d3f1d6c9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\NC_NOTNC4_def_var_endian`](../../docs/core_catalog/bindings/document.lm2#L70331)

  Не реализовано для таблицы отправки.

  **Результат:** ::NC_ENOTNC4 Не реализовано для таблицы отправки.

  **Форма вызова [`NC_NOTNC4_def_var_endian`](../../docs/core_catalog/bindings/document.lm2#L70331):**

  ```lm2
  document\netcdf\netcdf\NC_NOTNC4_def_var_endian(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [dnotnc4.c:544](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=ru#line-544)

  Источник: [dnotnc4.c:533](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dnotnc4.c#L533) · [netcdf_dispatch.h.in:217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L217)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_53ac984006016a4b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\NC_NOTNC4_def_var_filter`](../../docs/core_catalog/bindings/document.lm2#L76790)

  Эти function предназначены для уровней диспетчеризации, которые не реализуют расширенную модель. Они возвращают NC_ENOTNC4.

  **Результат:** ::NC_ENOTNC4 Не реализовано для таблицы отправки

  **Форма вызова [`NC_NOTNC4_def_var_filter`](../../docs/core_catalog/bindings/document.lm2#L76790):**

  ```lm2
  document\netcdf\netcdf\NC_NOTNC4_def_var_filter(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Не реализовано в некоторых таблицах диспетчеризации.

  </details>

  **Реализация C:** [dnotnc4.c:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=ru#line-70)

  Источник: [dnotnc4.c:57](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dnotnc4.c#L57) · [netcdf_dispatch.h.in:186](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L186)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_b7ad7bba2cd8b6f9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\NC_NOTNC4_def_var_fletcher32`](../../docs/core_catalog/bindings/document.lm2#L70340)

  Не реализовано для таблицы отправки.

  **Результат:** ::NC_ENOTNC4 Не реализовано для таблицы отправки.

  **Форма вызова [`NC_NOTNC4_def_var_fletcher32`](../../docs/core_catalog/bindings/document.lm2#L70340):**

  ```lm2
  document\netcdf\netcdf\NC_NOTNC4_def_var_fletcher32(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [dnotnc4.c:510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=ru#line-510)

  Источник: [dnotnc4.c:499](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dnotnc4.c#L499) · [netcdf_dispatch.h.in:215](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L215)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_72b8729ee81e3a99).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\NC_NOTNC4_def_var_quantize`](../../docs/core_catalog/bindings/document.lm2#L70366)

  Не реализовано в некоторых таблицах диспетчеризации.

  **Результат:** ::NC_ENOTNC4 Не реализовано для таблицы отправки

  **Форма вызова [`NC_NOTNC4_def_var_quantize`](../../docs/core_catalog/bindings/document.lm2#L70366):**

  ```lm2
  document\netcdf\netcdf\NC_NOTNC4_def_var_quantize(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [dnotnc4.c:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=ru#line-34)

  Источник: [dnotnc4.c:22](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dnotnc4.c#L22) · [netcdf_dispatch.h.in:232](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L232)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_4c844d6239b7445c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\NC_NOTNC4_inq_var_filter_ids`](../../docs/core_catalog/bindings/document.lm2#L76576)

  Не реализовано для таблицы отправки.

  **Результат:** ::NC_ENOTNC4 Не файл netCDF-4 .

  **Форма вызова [`NC_NOTNC4_inq_var_filter_ids`](../../docs/core_catalog/bindings/document.lm2#L76576):**

  ```lm2
  document\netcdf\netcdf\NC_NOTNC4_inq_var_filter_ids(input_ncid input_varid input_nfilters input_filterids)
  ```

  **Реализация C:** [dnotnc4.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=ru#line-87)

  Источник: [dnotnc4.c:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dnotnc4.c#L75) · [netcdf_dispatch.h.in:190](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L190)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_f0a90662feade137).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\NC_NOTNC4_inq_var_filter_info`](../../docs/core_catalog/bindings/document.lm2#L76756)

  Не реализовано для таблицы отправки.

  **Результат:** ::NC_ENOTNC4 Не файл netCDF-4 .

  **Форма вызова [`NC_NOTNC4_inq_var_filter_info`](../../docs/core_catalog/bindings/document.lm2#L76756):**

  ```lm2
  document\netcdf\netcdf\NC_NOTNC4_inq_var_filter_info(input_ncid input_varid input_id input_nparams input_params)
  ```

  **Реализация C:** [dnotnc4.c:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=ru#line-105)

  Источник: [dnotnc4.c:92](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dnotnc4.c#L92) · [netcdf_dispatch.h.in:191](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L191)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_7121ac3c167f796c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\NC_NOTNC4_inq_var_quantize`](../../docs/core_catalog/bindings/document.lm2#L76236)

  Не реализовано в некоторых таблицах диспетчеризации.

  **Результат:** ::NC_ENOTNC4 Не реализовано для таблицы отправки

  **Форма вызова [`NC_NOTNC4_inq_var_quantize`](../../docs/core_catalog/bindings/document.lm2#L76236):**

  ```lm2
  document\netcdf\netcdf\NC_NOTNC4_inq_var_quantize(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [dnotnc4.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=ru#line-51)

  Источник: [dnotnc4.c:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dnotnc4.c#L39) · [netcdf_dispatch.h.in:233](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L233)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_44e006f847da6eb3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\NC_NOTNC4_set_var_chunk_cache`](../../docs/core_catalog/bindings/document.lm2#L76701)

  Не реализовано для таблицы отправки.

  **Результат:** ::NC_ENOTNC4 Не реализовано для таблицы отправки.

  **Форма вызова [`NC_NOTNC4_set_var_chunk_cache`](../../docs/core_catalog/bindings/document.lm2#L76701):**

  ```lm2
  document\netcdf\netcdf\NC_NOTNC4_set_var_chunk_cache(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
  ```

  **Реализация C:** [dnotnc4.c:455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=ru#line-455)

  Источник: [dnotnc4.c:442](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dnotnc4.c#L442) · [netcdf_dispatch.h.in:218](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L218)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_653cf386f607aa5f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\NC_NOTNC4_var_par_access`](../../docs/core_catalog/bindings/document.lm2#L70349)

  Не реализовано для таблицы отправки.

  **Результат:** ::NC_ENOTNC4 Не реализовано для таблицы отправки.

  **Форма вызова [`NC_NOTNC4_var_par_access`](../../docs/core_catalog/bindings/document.lm2#L70349):**

  ```lm2
  document\netcdf\netcdf\NC_NOTNC4_var_par_access(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [dnotnc4.c:560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=ru#line-560)

  Источник: [dnotnc4.c:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dnotnc4.c#L549) · [netcdf_dispatch.h.in:220](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L220)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_1239948be6926fa9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\NC_RO_def_var_fill`](../../docs/core_catalog/bindings/document.lm2#L75770)

  Доступ к классической модели запрещен.

  **Результат:** ::NC_EPERM Не разрешено.

  **Форма вызова [`NC_RO_def_var_fill`](../../docs/core_catalog/bindings/document.lm2#L75770):**

  ```lm2
  document\netcdf\netcdf\NC_RO_def_var_fill(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [dreadonly.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdreadonly.c&lang=ru#line-133)

  Источник: [dreadonly.c:121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dreadonly.c#L121) · [netcdf_dispatch.h.in:170](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L170)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_349173e1120e5b38).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_copy_var`](../../docs/core_catalog/bindings/document.lm2#L70521)

  Это скопирует переменную, которая представляет собой array примитивного type, и ее атрибуты из одного файла в другой, при условии, что измерения в выходном файле уже определены и имеют одинаковые dimension IDs и длину. Однако это не работает для копирования переменных netCDF-4  строкового type или пользовательского type.

  **Результат:** ::NC_NOERR Нет ошибок.

  **Форма вызова [`nc_copy_var`](../../docs/core_catalog/bindings/document.lm2#L70521):**

  ```lm2
  document\netcdf\netcdf\nc_copy_var(input_ncid_in input_varid input_ncid_out)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function работает, даже если файлы имеют разные format (например, один netcdf classic, другой netcdf-4).

  Если вы копируете в файл классической модели из файла netcdf-4, вы должны копировать переменную одного из шести type классической модели, и аналогично для атрибутов.

  Для больших файлов netCDF-3  это может быть очень неэффективным способом копирования данных из одного файла в другой, поскольку добавление новой переменной в целевой файл может потребовать больше места в заголовке и, таким образом, привести к перемещению данных для других переменных в целевом файле. Это не проблема для файлов netCDF-4 , которые поддерживают эффективное добавление переменных без перемещения данных для других переменных.

  </details>

  **Реализация C:** [dcopy.c:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdcopy.c&lang=ru#line-282)

  Источник: [dcopy.c:253](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dcopy.c#L253) · [netcdf.h:1271](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1271)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_d82a0b4864b355a5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_def_var_blosc`](../../docs/core_catalog/bindings/document.lm2#L76831)

  Включите blosc для переменной.

  **Результат:** 0 в случае успеха, в противном случае — error code.

  **Форма вызова [`nc_def_var_blosc`](../../docs/core_catalog/bindings/document.lm2#L76831):**

  ```lm2
  document\netcdf\netcdf\nc_def_var_blosc(input_ncid input_varid input_subcompressor input_level input_blocksize input_addshuffle)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  с: 4.9.0

  </details>

  **Реализация C:** [dfilter.c:390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfilter.c&lang=ru#line-390)

  Источник: [dfilter.c:374](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dfilter.c#L374) · [netcdf_filter.h:110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_filter.h#L110)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_b09f7ce46d6e96a3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_def_var_bzip2`](../../docs/core_catalog/bindings/document.lm2#L70589)

  function доступа к стандартизированным фильтрам

  **Результат:** 0 в случае успеха, в противном случае — error code.

  **Форма вызова [`nc_def_var_bzip2`](../../docs/core_catalog/bindings/document.lm2#L70589):**

  ```lm2
  document\netcdf\netcdf\nc_def_var_bzip2(input_ncid input_varid input_level)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Включите сжатие bzip2 для переменной.

  с: 4.9.0

  </details>

  **Реализация C:** [dfilter.c:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfilter.c&lang=ru#line-238)

  Источник: [dfilter.c:224](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dfilter.c#L224) · [netcdf_filter.h:101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_filter.h#L101)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_9ead0530927b2205).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_def_var_chunking`](../../docs/core_catalog/bindings/document.lm2#L75752)

  Определите фрагментацию для переменной. Это необходимо сделать после nc_def_var и до nc_enddef.

  **Результат:** ::NC_NOERR Нет ошибок.
  ::NC_EBADID Плохой ID.
  ::NC_ENOTNC4 Это не файл netCDF-4 .
  ::NC_ELATEDEF Эта переменная уже была предметом вызова nc_enddef. В файлах netCDF-4  nc_enddef будет вызываться автоматически при чтении или записи любых данных. Если nc_enddef был вызван после вызова nc_def_var для переменной, невозможно установить фрагментирование для этой переменной.
  ::NC_ENOTINDEFINE Не в режиме определения.

  Это значение возвращается для файлов netCDF classic или 64-битового offset, а также для файлов netCDF-4 , когда они были созданы с flag ::NC_CLASSIC_MODEL с помощью nc_create().
  ::NC_EPERM Attempt создать object в файле, доступном read-only.
  ::NC_EBADCHUNK Возвращает значение, если размер фрагмента, указанный для переменной, больше длины измерений, связанных с переменной.
  ::NC_EVARSIZE Попытка компактного хранения для переменной, превышающей 64 KB.
  ::NC_EINVAL Попытка установить непрерывное или компактное storage для переменной с одним или несколькими неограниченными размерами или разделение на фрагменты для скалярной переменной.

  **Пример из документации:**

  ```c
     printf("**** testing chunking...");
     {
     #define NDIMS5 1
     #define DIM5_NAME "D5"
     #define VAR_NAME5 "V5"
     #define DIM5_LEN 1000

     int dimids[NDIMS5], dimids_in[NDIMS5];
     int varid;
     int ndims, nvars, natts, unlimdimid;
     nc_type xtype_in;
     char name_in[NC_MAX_NAME + 1];
     int data[DIM5_LEN], data_in[DIM5_LEN];
     size_t chunksize[NDIMS5] = {5};
     size_t chunksize_in[NDIMS5];
     int storage_in;
     int i, d;

     for (i = 0; i < DIM5_LEN; i++)
     data[i] = i;

     if (nc_create(FILE_NAME, NC_NETCDF4, &ncid)) ERR;
     if (nc_def_dim(ncid, DIM5_NAME, DIM5_LEN, &dimids[0])) ERR;
     if (nc_def_var(ncid, VAR_NAME5, NC_INT, NDIMS5, dimids, &varid)) ERR;
     if (nc_def_var_chunking(ncid, varid, NC_CHUNKED, chunksize)) ERR;
     if (nc_put_var_int(ncid, varid, data)) ERR;

     if (nc_inq_var_chunking(ncid, varid, &storage_in, chunksize_in)) ERR;
     for (d = 0; d < NDIMS5; d++)
     if (chunksize[d] != chunksize_in[d]) ERR;
     if (storage_in != NC_CHUNKED) ERR;
  ```

  **Форма вызова [`nc_def_var_chunking`](../../docs/core_catalog/bindings/document.lm2#L75752):**

  ```lm2
  document\netcdf\netcdf\nc_def_var_chunking(input_ncid input_varid input_storage input_chunksizesp)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Определите storage и, если используется фрагментированное storage, parameter фрагментирования для переменной.

  В качестве storage можно установить NC_CONTIGUOUS, NC_COMPACT,  или NC_CHUNKED.

  Непрерывное хранение означает, что переменная хранится в виде одного блока данных в файле. Это storage по умолчанию.

  Компактное хранение означает, что переменная хранится в record заголовка файла. Это может дать большой выигрыш в производительности в системе HPC, на которой работает много процессоров. Компактное storage доступно только для переменных, данные которых имеют размер 64 KB  или меньше. Попытка включить компактное storage для слишком большой переменной приведет к ошибке ::NC_EVARSIZE.

  Фрагментированное storage означает, что данные хранятся в виде блоков настраиваемого пользователем размера. Фрагментированное storage требуется для переменных с одним или несколькими неограниченными размерами, переменных, использующих сжатие, или любого другого фильтра.

  Общий размер чанка должен быть меньше 4 GiB. То есть произведение всех размеров блоков и размера данных (или размера nc_vlen_t для type VLEN) должно быть меньше 4 GiB.

  Эту function можно вызывать только после определения переменной, но до вызова nc_enddef. После того как parameter фрагментации установлены для переменной, их нельзя изменить.

  nc_def_var_chunking_example Пример

  В этом примере из libsrc4/tst_vars2.c размеры фрагментов устанавливаются с помощью nc_var_def_chunking и проверяются с помощью nc_var_inq_chunking.

  Примечание. Скалярные переменные могут иметь storage NC_CONTIGUOUS или NC_COMPACT. Попытки установить фрагментацию скалярной переменной приведут к возврату ::NC_EINVAL. Только нескалярные переменные могут иметь фрагментирование.

  </details>

  **Реализация C:** [dvar.c:732](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvar.c&lang=ru#line-732)

  Источник: [dvar.c:620](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvar.c#L620) · [netcdf.h:987](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L987)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_00e531642dc6ec99).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_def_var_deflate`](../../docs/core_catalog/bindings/document.lm2#L70696)

  Установите параметры сжатия для переменной. Ниже – быстрее, выше – лучше. Должен вызываться после nc_def_var и перед nc_enddef.

  **Результат:** ::NC_NOERR — ошибок нет.
  ::NC_EBADID — неверный ncid.
  ::NC_ENOTVAR — недопустимый идентификатор переменной.
  ::NC_ENOTNC4 — попытка выполнить операцию netcdf-4 над файлом, который не имеет формата netCDF-4/HDF5.
  ::NC_ESTRICTNC3 — попытка выполнить операцию netcdf-4 над файлом netcdf-4 со строгим соблюдением модели nc3.
  ::NC_ELATEDEF — менять настройки этой переменной уже слишком поздно.
  ::NC_ENOTINDEFINE — режим определения не включён.
  ::NC_EPERM — файл доступен read-only.
  ::NC_ESTRICTNC3 — попытка создать переменную type netCDF-4 в файле классической модели.
  ::NC_EHDFERR — уровень HDF5 вернул ошибку.
  ::NC_EINVAL — недопустимые входные данные.

  Сжатие Deflate можно включить только при хранении переменной в формате NC_CHUNK.

  **Пример из документации:**

  ```c
     #include <netcdf.h>
     #define NDIMS 2
     #define NX 6
     #define NY 12

     int ncid, x_dimid, y_dimid, varid;
     int dimids[NDIMS];
     int shuffle, deflate, deflate_level;
     int data_out[NX][NY];
     int x, y, retval;

     shuffle = NC_SHUFFLE;
     deflate = 1;
     deflate_level = 1;
     ...
     if ((retval = nc_create(FILE_NAME, NC_NETCDF4, &ncid)))
     ERR(retval);

     if ((retval = nc_def_dim(ncid, "x", NX, &x_dimid)))
     ERR(retval);
     if ((retval = nc_def_dim(ncid, "y", NY, &y_dimid)))
     ERR(retval);

     dimids[0] = x_dimid;
     dimids[1] = y_dimid;

     if ((retval = nc_def_var(ncid, "data", NC_INT, NDIMS,
     dimids, &varid)))
     ERR(retval);

     ...

     if ((retval = nc_def_var_deflate(ncid, varid, shuffle, deflate,
     deflate_level)))
     ERR(retval);
     ...
  ```

  **Форма вызова [`nc_def_var_deflate`](../../docs/core_catalog/bindings/document.lm2#L70696):**

  ```lm2
  document\netcdf\netcdf\nc_def_var_deflate(input_ncid input_varid input_shuffle input_deflate input_deflate_level)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Установите параметры сжатия и перемешивания zlib для переменной в файле netCDF/HDF5 .

  Эту function необходимо вызывать после nc_def_var и до nc_enddef или любых function, записывающих данные в файл.

  Дефляция и перемешивание доступны только для файлов HDF5. Попытка установить их для файлов, отличных от HDF5, вернет ::NC_ENOTNC4.

  Дефляция и перемешивание требуют фрагментированных данных. Если эта function вызывается для переменной со смежными данными, тогда данные изменяются на фрагментированные данные с размерами фрагментов по умолчанию. Используйте nc_def_var_chunking() для настройки производительности с помощью определяемых пользователем размеров фрагментов.

  Если эта function вызывается для скалярной переменной, возвращается ::NC_EINVAL. Только фрагментированные переменные могут использовать фильтры.

  Сжатие Zlib нельзя использовать со сжатием szip. Если эта function вызывается для переменной, для которой уже включено сжатие szip, возвращается ::NC_EINVAL.

  nc_def_var_deflate_example Пример

  Вот пример из /examples/C/simple_xy_nc4_wr.c использования nc_def_var_deflate для создания переменной, а затем включения фильтра случайного воспроизведения и сжатия.

  Примечание. Параллельное чтение ввода-вывода работает со сжатыми данными. Параллельная запись ввода-вывода работает со сжатыми данными в netcdf-c-4.7.4  и более поздних версиях, используя hdf5-1.10.3  и более поздних версиях. Использование фильтра zlib, shuffle (или любого другого) требует коллективного доступа к переменной. Включение опустошения и/или перемешивания для переменной в файле, открытом для параллельного ввода-вывода, автоматически переключит доступ к этой переменной на коллективный доступ.

  примечание: в руководстве HDF5 о перемешивании говорится следующее:

  Фильтр перемешивания устраняет чересстрочную развертку блока данных, меняя порядок byte. Все byte из одной согласованной позиции каждого элемента данных помещаются вместе в один блок; все byte из второй согласованной позиции byte каждого элемента данных помещаются вместе во второй блок; и т. д. Например, для трех элементов данных байтового типа 4, хранящихся как 012301230123, при перетасовке данные будут переупорядочены как 000111222333. Это может быть ценным шагом в эффективном алгоритме сжатия, поскольку byte в каждой позиции byte часто тесно связаны друг с другом, и их объединение может увеличить степень сжатия.

  Как подразумевалось выше, основная ценность фильтра перемешивания заключается в его скоординированном использовании с фильтром сжатия; он не обеспечивает сжатие данных при использовании отдельно. Когда фильтр перемешивания применяется к dataset непосредственно перед использованием фильтра сжатия, достигаемая степень сжатия часто превосходит коэффициент, достигнутый при использовании фильтра сжатия без фильтра перемешивания.

  Примечание. flag перемешивания и сдувания неоднозначны.

  В большинстве случаев, если flag перемешивания или сдувания равен нулю, это интерпретируется как означающее, что перетасовку или сдувание устанавливать не следует. Однако, если для переменной уже включено перемешивание или выкачивание, то неясно, означает ли нулевое значение flag оставить состояние как есть или это означает
  что его следует отключить. Поскольку в настоящее время никакие другие фильтры невозможно отключить, здесь предполагается, что нулевое значение означает оставить состояние как есть.

  </details>

  **Реализация C:** [dvar.c:463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvar.c&lang=ru#line-463)

  Источник: [dvar.c:326](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvar.c#L326) · [netcdf.h:959](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L959)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_4c58eea15c9cc8d5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_def_var_endian`](../../docs/core_catalog/bindings/document.lm2#L70555)

  Определите byte order переменной.

  **Результат:** ::NC_NOERR Нет ошибок.
  ::NC_EBADID Плохой ID.
  ::NC_ENOTNC4 Не является файлом netCDF-4 .
  ::NC_ELATEDEF Эта переменная уже была предметом вызова nc_enddef. В файлах netCDF-4  nc_enddef будет вызываться автоматически при чтении или записи любых данных. Если nc_enddef был вызван после вызова nc_def_var для переменной, невозможно установить фрагментацию для этой переменной.
  ::NC_ENOTINDEFINE Не в режиме определения. Это возвращается для классических файлов netCDF или 64-битных файлов offset или для файлов netCDF-4 , когда они были созданы с flag ::NC_CLASSIC_MODEL с помощью nc_create().
  ::NC_EPERM Попытка создать object в файле, доступном read-only.

  **Пример из документации:**

  ```c
     #define NDIMS4 1
     #define DIM4_NAME "Joe"
     #define VAR_NAME4 "Ed"
     #define DIM4_LEN 10
     {
     int dimids[NDIMS4], dimids_in[NDIMS4];
     int varid;
     int ndims, nvars, natts, unlimdimid;
     nc_type xtype_in;
     char name_in[NC_MAX_NAME + 1];
     int data[DIM4_LEN], data_in[DIM4_LEN];
     int endian_in;
     int i;

     for (i = 0; i < DIM4_LEN; i++)
     data[i] = i;

     if (nc_create(FILE_NAME, NC_NETCDF4, &ncid)) ERR;
     if (nc_def_dim(ncid, DIM4_NAME, DIM4_LEN, &dimids[0])) ERR;
     if (dimids[0] != 0) ERR;
     if (nc_def_var(ncid, VAR_NAME4, NC_INT, NDIMS4, dimids, &varid)) ERR;
     if (nc_def_var_endian(ncid, varid, NC_ENDIAN_BIG)) ERR;
  ```

  **Форма вызова [`nc_def_var_endian`](../../docs/core_catalog/bindings/document.lm2#L70555):**

  ```lm2
  document\netcdf\netcdf\nc_def_var_endian(input_ncid input_varid input_endian)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Определите byte order переменной.

  С помощью этой function byte order (т. е. byte order в integer) можно изменить для каждой переменной. По умолчанию byte order такой же, как byte order по умолчанию для платформы. Но с помощью nc_def_var_endianness для переменной можно явно установить byte order.

  Внимание: эта function определяется только в том случае, если type переменной является atomic integer или type float.

  Эту function можно вызывать только после определения переменной, но до вызова nc_enddef.

  nc_def_var_endian_example Пример

  В этом примере из libsrc4/tst_vars2.c создается переменная, и byte order устанавливается на ::NC_ENDIAN_BIG.

  </details>

  **Реализация C:** [dvar.c:810](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvar.c&lang=ru#line-810)

  Источник: [dvar.c:741](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvar.c#L741) · [netcdf.h:1005](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1005)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_8c239c93b87a15a8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_def_var_fill`](../../docs/core_catalog/bindings/document.lm2#L75794)

  Определите поведение значения заполнения для переменной. Это необходимо сделать после nc_def_var и до nc_enddef.

  **Результат:** ::NC_NOERR Нет ошибок.
  ::NC_EBADID Ошибка ID.
  ::NC_ENOTINDEFINE Не в режиме определения.  Это возвращается для файлов данных netCDF classic, 64-bit или 64-bit данных, а также для файлов netCDF-4 , когда они были созданы с flag ::NC_CLASSIC_MODEL с помощью nc_create().
  ::NC_EPERM Attempt для создания object в файле, доступном read-only.
  ::NC_ELATEDEF (только NetCDF-4). Возвращается, когда пользователь пытается установить значение заполнения после записи данных.
  ::NC_EGLOBAL Попытка установить значение заполнения для NC_GLOBAL.

  Предупреждение. Использование type vlen в качестве значения заполнения может привести к утечке memory.

  **Пример из документации:**

  ```c
     #define DIM7_LEN 2
     #define DIM7_NAME "dim_7_from_Indiana"
     #define VAR7_NAME "var_7_from_Idaho"
     #define NDIMS 1
     int dimids[NDIMS];
     size_t index[NDIMS];
     int varid;
     int no_fill;
     unsigned short ushort_data = 42, ushort_data_in, fill_value_in;

     if (nc_create(FILE_NAME, NC_NETCDF4, &ncid)) ERR;
     if (nc_def_dim(ncid, DIM7_NAME, DIM7_LEN, &dimids[0])) ERR;
     if (nc_def_var(ncid, VAR7_NAME, NC_USHORT, NDIMS, dimids,
     &varid)) ERR;
     if (nc_def_var_fill(ncid, varid, 1, NULL)) ERR;

     if (nc_inq_var_fill(ncid, varid, &no_fill, &fill_value_in)) ERR;
     if (!no_fill) ERR;

     index[0] = 1;
     if (nc_put_var1_ushort(ncid, varid, index, &ushort_data)) ERR;

     index[0] = 0;
     if (nc_get_var1_ushort(ncid, varid, index, &ushort_data_in)) ERR;

     if (nc_close(ncid)) ERR;
  ```

  **Форма вызова [`nc_def_var_fill`](../../docs/core_catalog/bindings/document.lm2#L75794):**

  ```lm2
  document\netcdf\netcdf\nc_def_var_fill(input_ncid input_varid input_no_fill input_fill_value)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Установите значение заполнения для переменной.

  nc_def_var_fill_example Пример

  В этом примере из libsrc4/tst_vars.c определена переменная и режим заполнения отключен. Затем nc_inq_fill() используется для проверки правильности настройки. Затем в переменную записываются некоторые данные. Поскольку записанные данные не охватывают всю переменную, пропущенные значения будут случайными. Если режим заполнения значений был включен, недостающие значения получат значение заполнения.

  Примечание. Для format netCDF classic, 64-bit offset и CDF5 разрешено (но не является хорошей практикой) устанавливать значение заполнения после записи данных в переменную. В этом случае, если переменная не указана полностью (без пробелов в данных), любые существующие заполненные значения не будут распознаваться приложениями, читающими данные, как значения заполнения.

  Лучше всего устанавливать значение заполнения после определения переменной, но до того, как в эту переменную будут записаны какие-либо данные. В файлах NetCDF-4 это обеспечивается библиотекой HDF5. Для файлов netCDF-4  возвращается ошибка, если пользователь пытается установить значение заполнения после записи данных в переменную.

  </details>

  **Реализация C:** [dvar.c:311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvar.c&lang=ru#line-311)

  Источник: [dvar.c:229](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvar.c#L229) · [netcdf.h:996](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L996)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_362115b1a5bbb586).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_def_var_filter`](../../docs/core_catalog/bindings/document.lm2#L76809)

  Определить фильтр для переменной

  **Результат:** ::NC_NOERR Нет ошибок.
  ::NC_EINVAL Переменная должна быть разбита на фрагменты.
  ::NC_EBADID Плохой ID.

  **Форма вызова [`nc_def_var_filter`](../../docs/core_catalog/bindings/document.lm2#L76809):**

  ```lm2
  document\netcdf\netcdf\nc_def_var_filter(input_ncid input_varid input_id input_nparams input_parms)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Определить новый фильтр переменных. Предполагается format HDF5 с использованием unsigned целых чисел.
  Только переменные с фрагментированным storage могут использовать фильтры.

  </details>

  **Реализация C:** [dfilter.c:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfilter.c&lang=ru#line-126)

  Источник: [dfilter.c:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dfilter.c#L108) · [netcdf.h:1013](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1013)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_c1bf7a7826c9acf8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_def_var_fletcher32`](../../docs/core_catalog/bindings/document.lm2#L70573)

  Установите контрольную сумму fletcher32 для переменной. Это необходимо сделать после nc_def_var и до nc_enddef.

  **Результат:** ::NC_NOERR Нет ошибок.
  ::NC_EBADID Неверный NCID.
  ::NC_ENOTVAR Недопустимая переменная. ID.
  ::NC_ENOTNC4 Попытка операции netcdf-4 с файлом, отличным от netCDF-4/HDF5.
  ::NC_ESTRICTNC3 Попытка операции netcdf-4 со строгим файлом nc3 netcdf-4.
  ::NC_ELATEDEF Слишком поздно менять настройки этой переменной.
  ::NC_EINVAL Неверный ввод

  **Форма вызова [`nc_def_var_fletcher32`](../../docs/core_catalog/bindings/document.lm2#L70573):**

  ```lm2
  document\netcdf\netcdf\nc_def_var_fletcher32(input_ncid input_varid input_fletcher32)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Установить контрольную сумму для переменной.

  Эту function необходимо вызывать после nc_def_var и до nc_enddef или любых function, записывающих данные в файл.

  Контрольные суммы требуют фрагментированных данных. Если эта function вызывается для переменной со смежными данными, тогда данные изменяются на фрагментированные данные с размерами фрагментов по умолчанию. Используйте nc_def_var_chunking() для настройки производительности с помощью определяемых пользователем размеров фрагментов.

  Примечание. Параллельное чтение ввода-вывода работает с данными, закодированными fletcher32. Параллельная запись ввода-вывода работает с fletcher32 в netcdf-c-4.7.4
   и более поздних версиях, используя hdf5-1.10.2  и более поздних версиях. Использование фильтра fletcher32 (или любого другого) требует использования коллективного доступа к переменной. Включение fletcher32 для переменной в файле, открытом для параллельного ввода-вывода, автоматически переключит доступ к этой переменной на коллективный доступ.

  </details>

  **Реализация C:** [dvar.c:612](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvar.c&lang=ru#line-612)

  Источник: [dvar.c:574](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvar.c#L574) · [netcdf.h:978](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L978)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_e621a9a185d11660).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_def_var_quantize`](../../docs/core_catalog/bindings/document.lm2#L70668)

  Установите настройки квантования для переменной. Квантование данных улучшает последующее сжатие. Должен вызываться после nc_def_var и перед nc_enddef.

  **Результат:** ::NC_NOERR — ошибок нет.
  ::NC_EGLOBAL — ::NC_GLOBAL нельзя использовать с этой function.
  ::NC_EBADID — неверный ncid.
  ::NC_ENOTVAR — недопустимый идентификатор переменной.
  ::NC_ENOTNC4 — попытка выполнить операцию netcdf-4 над файлом, который не имеет формата netCDF-4/HDF5.
  ::NC_ESTRICTNC3 — попытка выполнить операцию netcdf-4 над файлом netcdf-4 со строгим соблюдением модели nc3.
  ::NC_ELATEDEF — менять настройки этой переменной уже слишком поздно.
  ::NC_EINVAL — недопустимые входные данные.

  **Форма вызова [`nc_def_var_quantize`](../../docs/core_catalog/bindings/document.lm2#L70668):**

  ```lm2
  document\netcdf\netcdf\nc_def_var_quantize(input_ncid input_varid input_quantize_mode input_nsd)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Включите квантование для переменной.

  Данные квантуются путем установки ненужных bit в нули или единицы, чтобы они могли хорошо сжиматься. BitGroom поочередно устанавливает bit в 1/0,
  , в то время как BitRound и Granular BitRound (GBR) округляют (больше) bit до нуля. Квантование происходит с потерями (данные безвозвратно изменяются) и улучшает степень сжатия, обеспечиваемую последующим фильтром сжатия без потерь. Одно только квантование не уменьшит размер данных.
  Также необходимо использовать сжатие без потерь, такое как zlib (см. nc_def_var_deflate()).

  Производители больших dataset могут обнаружить, что использование квантования со сжатием приведет к значительному увеличению конечного размера данных.

  Примечательной особенностью всех алгоритмов квантования является то, что данные впоследствии сохраняются в format IEEE754. Поэтому алгоритмы квантования ничего не делают при чтении данных.

  Квантование доступно только для переменных type NC_FLOAT или NC_DOUBLE. Попытки установить квантование для других type переменных возвращают ошибку (NC_EINVAL).

  К переменным, использующим квантование, будет добавлен атрибут с именем NC_QUANTIZE_[ALGORITHM_NAME]_ATT_NAME, , который будет содержать количество значащих цифр. Пользователи не должны удалять или изменять этот атрибут. Это единственная запись, к данным которой было применено квантование.

  Квантование не применяется к значениям, равным значению атрибута _FillValue, если таковой имеется. Если атрибут _FillValue не установлен, квантование не применяется к значениям, соответствующим значению заполнения по умолчанию.

  Квантование может применяться к скалярным переменным.

  Когда преобразование type происходит во время записи, оно происходит до применения квантования. Например, если nc_put_var_double() вызывается для переменной type NC_FLOAT, для которой включено квантование, то данные сначала преобразуются из double в float, затем квантование применяется к значениям float.

  Как и в случае с настройками сдувания, настройки квантования могут быть изменены только
  изменено перед первым вызовом nc_enddef(). После вызова nc_enddef() для файла настройки квантования для любой переменной в файле не могут быть изменены.

  Использование квантования полностью обратно совместимо с существующими версиями и пакетами, которые могут читать сжатые данные netCDF. Квантованная переменная доступна для чтения более старым версиям библиотек netCDF и netCDF-Java.

  Дополнительные сведения о квантовании и фильтре BitGroom см. в `quantize`.

  Примечание. Пользователям, плохо знакомым с квантованием, следует начать с Granular Bit Round, что обеспечивает наилучшее сжатие. Алгоритм Bit Groom не так эффективен при сжатии, но работает быстрее, чем Granular Bit Round. Алгоритм Bit Round принимает для обслуживания несколько bit, а не количество десятичных цифр, и предназначен для пользователей, которые уже выполняют некоторое побитовое квантование и хотят передать эту задачу библиотеке netCDF.

  с: 4.9.0

  </details>

  **Реализация C:** [dvar.c:563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvar.c&lang=ru#line-563)

  Источник: [dvar.c:471](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvar.c#L471) · [netcdf.h:949](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L949)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_161b8e5f04a4fa21).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_def_var_szip`](../../docs/core_catalog/bindings/document.lm2#L70624)

  Установите сжатие szip для переменной.

  **Результат:** ::NC_NOERR Нет ошибок.
  ::NC_EBADID Неверный NCID.
  ::NC_ENOTVAR Недопустимая переменная ID.
  ::NC_ENOTNC4 Попытка операции netcdf-4 с файлом, отличным от netCDF-4/HDF5.
  ::NC_ELATEDEF . Слишком поздно менять настройки этой переменной.
  ::NC_ENOTINDEFINE Не в режиме определения.
  ::NC_EINVAL Неверный ввод или фильтр zlib уже применен к этой переменной.

  **Форма вызова [`nc_def_var_szip`](../../docs/core_catalog/bindings/document.lm2#L70624):**

  ```lm2
  document\netcdf\netcdf\nc_def_var_szip(input_ncid input_varid input_options_mask input_pixels_per_block)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Установите параметры сжатия szip для переменной. Szip — это реализация расширенного алгоритма сжатия без потерь Райса; Сообщается, что он обеспечивает быстрое и эффективное сжатие. Szip доступен только для netCDF, если HDF5 был создан с поддержкой szip.

  Сжатие SZIP нельзя применить к переменным любого определяемого пользователем type.

  Если для переменной уже включено сжатие zlib, то эта function вернет ::NC_EINVAL.

  Чтобы узнать настройки szip для переменной, используйте nc_inq_var_szip().

  Примечание. parameter options_mask может быть либо ::NC_SZIP_EC (энтропийное кодирование), либо ::NC_SZIP_NN (ближайший сосед):
  * method энтропийного кодирования лучше всего подходит для уже обработанных данных. method EC лучше всего работает для небольших чисел.
  * method кодирования ближайшего соседа предварительно обрабатывает данные, а затем применяет method EC, как указано выше.

  Дополнительные сведения о HDF5 и szip см. в https://support.hdfgroup.org/HDF5/doc/RM/RM_H5P.html#Property-SetSzip и https://support.hdfgroup.org/doc_resource/SZIP/index.html..

  с: 4.0.0

  </details>

  **Реализация C:** [dvar.c:868](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvar.c&lang=ru#line-868)

  Источник: [dvar.c:818](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvar.c#L818) · [netcdf.h:970](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L970)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_40c8e1c80552f50c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_def_var_zstandard`](../../docs/core_catalog/bindings/document.lm2#L70601)

  Обратите внимание на использование 'zstandard' вместо 'zstd'.

  **Результат:** 0 в случае успеха, в противном случае — error code.

  **Форма вызова [`nc_def_var_zstandard`](../../docs/core_catalog/bindings/document.lm2#L70601):**

  ```lm2
  document\netcdf\netcdf\nc_def_var_zstandard(input_ncid input_varid input_level)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Включите сжатие Zstandard для переменной.

  с: 4.9.0

  </details>

  **Реализация C:** [dfilter.c:310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfilter.c&lang=ru#line-310)

  Источник: [dfilter.c:293](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dfilter.c#L293) · [netcdf_filter.h:106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_filter.h#L106)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_eb7561ffadab822d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_inq_type_equal`](../../docs/core_catalog/bindings/document.lm2#L77129)

  Два type равны?

  **Результат:** ::NC_NOERR Нет ошибок.
  ::NC_EBADID Неверный `ncid`.
  ::NC_EBADTYPE Неверный идентификатор type.
  ::NC_ENOTNC4 Не включен файл netCDF-4  или классическая модель.
  ::NC_EHDFERR Об ошибке сообщил слой HDF5. Это произойдет, если какой-либо из type не был зафиксирован в файле (с помощью nc_enddef()).

  **Форма вызова [`nc_inq_type_equal`](../../docs/core_catalog/bindings/document.lm2#L77129):**

  ```lm2
  document\netcdf\netcdf\nc_inq_type_equal(input_ncid1 input_typeid1 input_ncid2 input_typeid2 input_equal)
  ```

  **Реализация C:** [dtype.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdtype.c&lang=ru#line-69)

  Источник: [dtype.c:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dtype.c#L42) · [netcdf.h:715](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L715)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_1eb69ffc8bc03653).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_inq_var_blosc`](../../docs/core_catalog/bindings/document.lm2#L76380)

  Узнайте, включено ли сжатие Blosc для переменной, и если да, то какие настройки.

  **Результат:** 0 в случае успеха, в противном случае — error code.

  **Форма вызова [`nc_inq_var_blosc`](../../docs/core_catalog/bindings/document.lm2#L76380):**

  ```lm2
  document\netcdf\netcdf\nc_inq_var_blosc(input_ncid input_varid input_hasfilterp input_subcompressorp input_levelp input_blocksizep input_addshufflep)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  с: 4.9.0

  </details>

  **Реализация C:** [dfilter.c:442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfilter.c&lang=ru#line-442)

  Источник: [dfilter.c:419](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dfilter.c#L419) · [netcdf_filter.h:111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_filter.h#L111)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_2f6269c497998aeb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_inq_var_bzip2`](../../docs/core_catalog/bindings/document.lm2#L76254)

  Узнайте, включено ли сжатие bzip2 для переменной, и, если да, настройку уровня.

  **Результат:** 0 в случае успеха, в противном случае — error code.

  **Форма вызова [`nc_inq_var_bzip2`](../../docs/core_catalog/bindings/document.lm2#L76254):**

  ```lm2
  document\netcdf\netcdf\nc_inq_var_bzip2(input_ncid input_varid input_hasfilterp input_levelp)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  с: 4.9.0

  </details>

  **Реализация C:** [dfilter.c:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfilter.c&lang=ru#line-271)

  Источник: [dfilter.c:254](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dfilter.c#L254) · [netcdf_filter.h:104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_filter.h#L104)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_5483fdcc1e1f077c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_inq_var_chunking`](../../docs/core_catalog/bindings/document.lm2#L76354)

  Inq фрагментирование данных для var.

  **Результат:** ::NC_NOERR — ошибок нет.
  ::NC_EBADID — неверный ncid.
  ::NC_ENOTNC4 — файл не имеет формата netCDF-4.
  ::NC_ENOTVAR — недопустимый идентификатор переменной.

  **Пример из документации:**

  ```c
          printf("**** testing contiguous storage...");
          {
       #define NDIMS6 1
       #define DIM6_NAME "D5"
       #define VAR_NAME6 "V5"
       #define DIM6_LEN 100

             int dimids[NDIMS6], dimids_in[NDIMS6];
             int varid;
             int ndims, nvars, natts, unlimdimid;
             nc_type xtype_in;
             char name_in[NC_MAX_NAME + 1];
             int data[DIM6_LEN], data_in[DIM6_LEN];
             size_t chunksize_in[NDIMS6];
             int storage_in;
             int i, d;

             for (i = 0; i < DIM6_LEN; i++)
                data[i] = i;


             if (nc_create(FILE_NAME, NC_NETCDF4, &ncid)) ERR;
             if (nc_def_dim(ncid, DIM6_NAME, DIM6_LEN, &dimids[0])) ERR;
             if (dimids[0] != 0) ERR;
             if (nc_def_var(ncid, VAR_NAME6, NC_INT, NDIMS6, dimids, &varid)) ERR;
             if (nc_def_var_chunking(ncid, varid, NC_CONTIGUOUS, NULL)) ERR;
             if (nc_put_var_int(ncid, varid, data)) ERR;


             if (nc_inq_var_chunking(ncid, 0, &storage_in, chunksize_in)) ERR;
             if (storage_in != NC_CONTIGUOUS) ERR;
  ```

  **Форма вызова [`nc_inq_var_chunking`](../../docs/core_catalog/bindings/document.lm2#L76354):**

  ```lm2
  document\netcdf\netcdf\nc_inq_var_chunking(input_ncid input_varid input_storagep input_chunksizesp)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  nc_inq_var_chunking_example Пример

  </details>

  **Реализация C:** [dvarinq.c:466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarinq.c&lang=ru#line-466)

  Источник: [dvarinq.c:404](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarinq.c#L404) · [netcdf.h:992](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L992)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_7ab8a83265040399).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_inq_var_deflate`](../../docs/core_catalog/bindings/document.lm2#L76332)

  Узнайте настройки сжатия var.

  **Результат:** ::NC_NOERR Нет ошибок.
  ::NC_EBADID Неверный NCID.
  ::NC_ENOTVAR Недопустимая переменная ID.

  **Форма вызова [`nc_inq_var_deflate`](../../docs/core_catalog/bindings/document.lm2#L76332):**

  ```lm2
  document\netcdf\netcdf\nc_inq_var_deflate(input_ncid input_varid input_shufflep input_deflatep input_deflate_levelp)
  ```

  **Реализация C:** [dvarinq.c:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarinq.c&lang=ru#line-295)

  Источник: [dvarinq.c:258](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarinq.c#L258) · [netcdf.h:965](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L965)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_4962ac6426ecf82f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_inq_var_endian`](../../docs/core_catalog/bindings/document.lm2#L76134)

  Узнайте о byte order переменной.

  **Результат:** ::NC_NOERR Нет ошибок.
  ::NC_ENOTNC4 Это не файл netCDF-4 .
  ::NC_EBADID Неверный NCID.
  ::NC_ENOTVAR Недопустимая переменная ID.

  **Форма вызова [`nc_inq_var_endian`](../../docs/core_catalog/bindings/document.lm2#L76134):**

  ```lm2
  document\netcdf\netcdf\nc_inq_var_endian(input_ncid input_varid input_endianp)
  ```

  **Реализация C:** [dvarinq.c:583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarinq.c&lang=ru#line-583)

  Источник: [dvarinq.c:561](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarinq.c#L561) · [netcdf.h:1009](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1009)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_b3efe86c7cca5d43).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_inq_var_fill`](../../docs/core_catalog/bindings/document.lm2#L76218)

  Настройка значения заполнения Inq для переменной.

  **Результат:** ::NC_NOERR Нет ошибок.
  ::NC_EBADID Неверный NCID.
  ::NC_ENOTVAR Недопустимая переменная ID.

  **Форма вызова [`nc_inq_var_fill`](../../docs/core_catalog/bindings/document.lm2#L76218):**

  ```lm2
  document\netcdf\netcdf\nc_inq_var_fill(input_ncid input_varid input_no_fill input_fill_valuep)
  ```

  **Реализация C:** [dvarinq.c:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarinq.c&lang=ru#line-502)

  Источник: [dvarinq.c:478](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarinq.c#L478) · [netcdf.h:1001](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1001)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_e0465e3ca14fbd46).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_inq_var_filter`](../../docs/core_catalog/bindings/document.lm2#L76651)

  Узнайте о первом фильтре по переменной.

  **Результат:** ::NC_NOERR Нет ошибок.
  ::NC_ENOTNC4 Это не файл netCDF-4 .
  ::NC_EBADID Неверный NCID.
  ::NC_ENOTVAR Недопустимая переменная ID.

  **Форма вызова [`nc_inq_var_filter`](../../docs/core_catalog/bindings/document.lm2#L76651):**

  ```lm2
  document\netcdf\netcdf\nc_inq_var_filter(input_ncid input_varid input_idp input_nparams input_params)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Найдите первый фильтр (если есть), связанный с переменной.
  Предполагается format HDF5 с использованием unsigned int.

  </details>

  **Реализация C:** [dfilter.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfilter.c&lang=ru#line-167)

  Источник: [dfilter.c:139](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dfilter.c#L139) · [netcdf.h:1017](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1017)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_7d52961a8446bde3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_inq_var_filter_ids`](../../docs/core_catalog/bindings/document.lm2#L76589)

  Как обычно, ожидается, что это будет вызвано дважды: один раз для получения количества фильтров, а затем второй раз для чтения идентификаторов.

  **Результат:** ::NC_NOERR Нет ошибок.
  ::NC_ENOTNC4 Это не файл netCDF-4 .
  ::NC_EBADID Неверный ncid ::NC_ENOTVAR Недопустимая переменная ID.
  ::NC_EINVAL Недопустимые argument

  **Форма вызова [`nc_inq_var_filter_ids`](../../docs/core_catalog/bindings/document.lm2#L76589):**

  ```lm2
  document\netcdf\netcdf\nc_inq_var_filter_ids(input_ncid input_varid input_nfilters input_filterids)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Найдите набор фильтров (если есть), связанных с переменной.
  Предполагается format HDF5 с использованием unsigned целых чисел.

  </details>

  **Реализация C:** [dfilter.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfilter.c&lang=ru#line-59)

  Источник: [dfilter.c:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dfilter.c#L39) · [netcdf_filter.h:84](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_filter.h#L84)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_98525674d546605c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_inq_var_filter_info`](../../docs/core_catalog/bindings/document.lm2#L76770)

  Узнайте о фильтре с указанным идентификатором по переменной.

  **Результат:** ::NC_NOERR Нет ошибок.
  ::NC_ENOTNC4 Это не файл netCDF-4 .
  ::NC_EBADID Неверный NCID.
  ::NC_ENOTVAR Недопустимая переменная. ID.
  ::NC_ENOFILTER Для этой переменной не определен фильтр.

  **Форма вызова [`nc_inq_var_filter_info`](../../docs/core_catalog/bindings/document.lm2#L76770):**

  ```lm2
  document\netcdf\netcdf\nc_inq_var_filter_info(input_ncid input_varid input_id input_nparams input_params)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Найдите информацию о параметрах фильтра (если есть), связанного с переменной и с указанным идентификатором.
  Предполагается format HDF5 с использованием unsigned целых чисел.

  </details>

  **Реализация C:** [dfilter.c:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfilter.c&lang=ru#line-95)

  Источник: [dfilter.c:71](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dfilter.c#L71) · [netcdf_filter.h:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_filter.h#L88)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_e797dd2c9b42b6b6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_inq_var_fletcher32`](../../docs/core_catalog/bindings/document.lm2#L76152)

  Запросите контрольную сумму fletcher32 для переменной.

  **Результат:** ::NC_NOERR — ошибок нет.
  ::NC_EBADID — неверный ncid.
  ::NC_ENOTNC4 — файл не имеет формата netCDF-4.
  ::NC_ENOTVAR — недопустимый идентификатор переменной.

  **Форма вызова [`nc_inq_var_fletcher32`](../../docs/core_catalog/bindings/document.lm2#L76152):**

  ```lm2
  document\netcdf\netcdf\nc_inq_var_fletcher32(input_ncid input_varid input_fletcher32p)
  ```

  **Реализация C:** [dvarinq.c:378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarinq.c&lang=ru#line-378)

  Источник: [dvarinq.c:357](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarinq.c#L357) · [netcdf.h:983](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L983)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_25fcc724a31ca07e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_inq_var_quantize`](../../docs/core_catalog/bindings/document.lm2#L76307)

  Узнайте настройки квантования переменной.

  **Результат:** 0 в случае успеха, в противном случае — error code.

  **Форма вызова [`nc_inq_var_quantize`](../../docs/core_catalog/bindings/document.lm2#L76307):**

  ```lm2
  document\netcdf\netcdf\nc_inq_var_quantize(input_ncid input_varid input_quantize_modep input_nsdp)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  с: 4.9.0

  </details>

  **Реализация C:** [dvarinq.c:546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarinq.c&lang=ru#line-546)

  Источник: [dvarinq.c:530](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarinq.c#L530) · [netcdf.h:955](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L955)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_0e1e778d135fb414).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_inq_var_szip`](../../docs/core_catalog/bindings/document.lm2#L76289)

  Узнайте настройки szip var.

  **Результат:** ::NC_NOERR Нет ошибок.
  ::NC_EBADID Неверный NCID.
  ::NC_ENOTVAR Недопустимая переменная ID.
  ::NC_EFILTER Filter, ошибка.

  **Форма вызова [`nc_inq_var_szip`](../../docs/core_catalog/bindings/document.lm2#L76289):**

  ```lm2
  document\netcdf\netcdf\nc_inq_var_szip(input_ncid input_varid input_options_maskp input_pixels_per_blockp)
  ```

  **Реализация C:** [dvarinq.c:733](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarinq.c&lang=ru#line-733)

  Источник: [dvarinq.c:687](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarinq.c#L687) · [netcdf.h:974](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L974)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_4ef6730158b17e47).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_inq_var_zstandard`](../../docs/core_catalog/bindings/document.lm2#L76266)

  Узнайте, включено ли сжатие Zstandard для переменной, и, если да, настройку уровня.

  **Результат:** 0 в случае успеха, в противном случае — error code.

  **Форма вызова [`nc_inq_var_zstandard`](../../docs/core_catalog/bindings/document.lm2#L76266):**

  ```lm2
  document\netcdf\netcdf\nc_inq_var_zstandard(input_ncid input_varid input_hasfilterp input_levelp)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  с: 4.9.0

  </details>

  **Реализация C:** [dfilter.c:348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfilter.c&lang=ru#line-348)

  Источник: [dfilter.c:331](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dfilter.c#L331) · [netcdf_filter.h:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_filter.h#L108)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_33e3755842542838).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_set_var_chunk_cache`](../../docs/core_catalog/bindings/document.lm2#L76725)

  Установите размер cache для каждой переменной, нелемы и политику вытеснения.

  **Результат:** ::NC_NOERR Нет ошибок.
  ::NC_EBADID Неверный NCID.
  ::NC_ENOTVAR Недопустимая переменная ID.
  ::NC_ESTRICTNC3 Попытка операции netcdf-4 со строгим файлом nc3 netcdf-4.
  ::NC_EINVAL Неверный ввод

  **Пример из документации:**

  ```c
     printf("**** testing setting cache values for coordinate variables...");
     {
     #define RANK_1 1
     #define DIM0_NAME "d0"
     #define CACHE_SIZE 1000000
     #define CACHE_NELEMS 1009
     #define CACHE_PREEMPTION .90

     int ncid, dimid, varid;
     char name_in[NC_MAX_NAME + 1];

     if (nc_create(FILE_NAME, NC_CLASSIC_MODEL|NC_NETCDF4, &ncid)) ERR;
     if (nc_def_dim(ncid, DIM0_NAME, NC_UNLIMITED, &dimid)) ERR;
     if (nc_def_var(ncid, DIM0_NAME, NC_DOUBLE, 1, &dimid, &varid)) ERR;
     if (nc_set_var_chunk_cache(ncid, varid, CACHE_SIZE, CACHE_NELEMS, CACHE_PREEMPTION)) ERR;
     if (nc_close(ncid)) ERR;

     ...
     }
     SUMMARIZE_ERR;
  ```

  **Форма вызова [`nc_set_var_chunk_cache`](../../docs/core_catalog/bindings/document.lm2#L76725):**

  ```lm2
  document\netcdf\netcdf\nc_set_var_chunk_cache(input_ncid input_varid input_size input_nelems input_preemption)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Измените настройки cache для фрагментированной переменной. Эта function позволяет пользователям контролировать объем memory, используемой в cache фрагментов для каждой переменной на уровне HDF5. Изменение cache фрагментов действует только до тех пор, пока файл не будет закрыт. После повторного открытия cache переменных фрагментов возвращается к значению по умолчанию.

  Текущие настройки cache для каждой переменной можно получить с помощью nc_get_var_chunk_cache().

  Значения по умолчанию для этих параметров можно изменить для всего файла с помощью nc_set_chunk_cache().

  nc_def_var_chunk_cache_example Example.

  В этом примере из nc_test4/tst_coords.c определена переменная, и для этой переменной изменяются настройки cache фрагментов.

  </details>

  **Реализация C:** [dvar.c:1398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvar.c&lang=ru#line-1398)

  Источник: [dvar.c:1335](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvar.c#L1335) · [netcdf.h:1038](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1038)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_da8bfe0e26c036f7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_var_par_access`](../../docs/core_catalog/bindings/document.lm2#L70642)

  Измените переменную с независимого (по умолчанию) на коллективный доступ.

  **Результат:** ::NC_NOERR Нет ошибок.
  ::NC_EBADID Передан неверный ncid.
  ::NC_ENOTVAR Передан неверный вариант.
  ::NC_ENOPAR Файл не был открыт с помощью nc_open_par/nc_create_par.
  ::NC_EINVAL . Указан недопустимый par_access или попытка установить для фильтруемой переменной независимый доступ.

  **Пример из документации:**

  ```c
  #define NY 10
  #define NX 4

      #include <mpi.h>
      #include <netcdf.h>
      #include <netcdf_par.h>
          ...
      char filename[128];
      int err, ncid, cmode, varid, dimid, dimid[2], buf[NY][NX];
      size_t global_ny, global_nx, start[2], count[2];
          ...
      global_ny = NY;
      global_nx = NX * nprocs;
          ...
      cmode = NC_CLOBBER;
      err = nc_create_par(filename, cmode, MPI_COMM_WORLD, MPI_INFO_NULL, &ncid); FATAL_ERR
          ...
      err = nc_def_dim(ncid, "Y", global_ny, &dimid[0]); ERR
      err = nc_def_dim(ncid, "X", global_nx, &dimid[1]); ERR
      err = nc_def_var(ncid, "var", NC_INT, 2, dimid, &varid); ERR
          ...
          ... set collective I/O globally (for all variables)
      err = nc_var_par_access(ncid, NC_GLOBAL, NC_COLLECTIVE); ERR

      err = nc_enddef(ncid); ERR
          ...
      start[0] = 0;
      start[1] = NX * rank;
      count[0] = NY;
      count[1] = NX;

      err = nc_put_vara_int(ncid, varid, start, count, &buf[0][0]); ERR

  ```

  **Форма вызова [`nc_var_par_access`](../../docs/core_catalog/bindings/document.lm2#L70642):**

  ```lm2
  document\netcdf\netcdf\nc_var_par_access(input_ncid input_varid input_par_access)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  nc_var_par_access_example Пример

  Вот пример из example/C/parallel_vara.c, который меняет параллельный доступ к переменной и затем записывает в нее.

  </details>

  **Реализация C:** [dparallel.c:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdparallel.c&lang=ru#line-381)

  Источник: [dparallel.c:292](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dparallel.c#L292) · [netcdf_par.h:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_par.h#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_611929f078aaa144).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\ncmpi_def_var_fill`](../../docs/core_catalog/bindings/document.lm2#L81524)

  **Форма вызова [`ncmpi_def_var_fill`](../../docs/core_catalog/bindings/document.lm2#L81524):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_def_var_fill(input_ncid input_varid input_no_fill input_fill_value)
  ```

  **Реализация C:** [variable.c:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Fvariable.c&lang=ru#line-241)

  Источник: [pnetcdf.h.in:801](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L801) · [variable.c:238](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/variable.c#L238)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_98ad0ab0d042adb2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_fill_var_rec`](../../docs/core_catalog/bindings/document.lm2#L80219)

  этот API является коллективным и может вызываться только в режиме коллективных данных.

  **Форма вызова [`ncmpi_fill_var_rec`](../../docs/core_catalog/bindings/document.lm2#L80219):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_fill_var_rec(input_ncid input_varid input_recno)
  ```

  **Реализация C:** [variable.c:541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Fvariable.c&lang=ru#line-541)

  Источник: [variable.c:539](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/variable.c#L539) · [pnetcdf.h.in:804](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L804)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_2135a21b4726326f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_inq_num_fix_vars`](../../docs/core_catalog/bindings/document.lm2#L96383)

  Это независимая подпрограмма.

  **Форма вызова [`ncmpi_inq_num_fix_vars`](../../docs/core_catalog/bindings/document.lm2#L96383):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_inq_num_fix_vars(input_ncid input_nvarsp)
  ```

  <a id="worked-capi_9390036dd809a723"></a>
  **Пример на LMX · `ncmpi_inq_num_fix_vars`**

  Проверим, успешно ли завершился вызов `ncmpi_inq_num_fix_vars`.

  ```lm2
  int: status document\netcdf\pnetcdf\ncmpi_inq_num_fix_vars(ncid nvarsp)
  int: succeeded status = 0
  ```

  При успехе получим 1. При ошибке исходный код остаётся в `status`, по нему можно уточнить причину.

  **Реализация C:** [file.c:2309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Ffile.c&lang=ru#line-2309)

  Источник: [file.c:2307](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/file.c#L2307) · [pnetcdf.h.in:854](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L854)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_9390036dd809a723).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_inq_num_rec_vars`](../../docs/core_catalog/bindings/document.lm2#L96390)

  Это независимая подпрограмма.

  **Форма вызова [`ncmpi_inq_num_rec_vars`](../../docs/core_catalog/bindings/document.lm2#L96390):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_inq_num_rec_vars(input_ncid input_nvarsp)
  ```

  **Реализация C:** [file.c:2347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Ffile.c&lang=ru#line-2347)

  Источник: [file.c:2345](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/file.c#L2345) · [pnetcdf.h.in:851](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L851)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_4c81b34e7c4b67b2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_inq_var_fill`](../../docs/core_catalog/bindings/document.lm2#L90951)

  **Форма вызова [`ncmpi_inq_var_fill`](../../docs/core_catalog/bindings/document.lm2#L90951):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_inq_var_fill(input_ncid input_varid input_no_fill input_fill_value)
  ```

  **Реализация C:** [variable.c:513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Fvariable.c&lang=ru#line-513)

  Источник: [pnetcdf.h.in:927](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L927) · [variable.c:510](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/variable.c#L510)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_2bce5e1237e23352).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_inq_varoffset`](../../docs/core_catalog/bindings/document.lm2#L83358)

  **Форма вызова [`ncmpi_inq_varoffset`](../../docs/core_catalog/bindings/document.lm2#L83358):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_inq_varoffset(input_ncid input_varid input_offset)
  ```

  **Реализация C:** [variable.c:486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Fvariable.c&lang=ru#line-486)

  Источник: [pnetcdf.h.in:897](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L897) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_58cbecb9e00a8ee3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncvardef`](../../docs/core_catalog/bindings/document.lm2#L71387)

  **Результат:** varid или -1 в случае сбоя.

  **Форма вызова [`ncvardef`](../../docs/core_catalog/bindings/document.lm2#L71387):**

  ```lm2
  document\netcdf\netcdf\ncvardef(input_ncid input_name input_xtype input_ndims input_dimidsp)
  ```

  **Реализация C:** [dv2i.c:856](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdv2i.c&lang=ru#line-856)

  Источник: [dv2i.c:840](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dv2i.c#L840) · [netcdf.h:2104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2104)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_ecce0d206bc512e6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\ncvarid`](../../docs/core_catalog/bindings/document.lm2#L71322)

  **Результат:** varid или -1 в случае сбоя.

  **Форма вызова [`ncvarid`](../../docs/core_catalog/bindings/document.lm2#L71322):**

  ```lm2
  document\netcdf\netcdf\ncvarid(input_ncid input_name)
  ```

  **Реализация C:** [dv2i.c:887](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdv2i.c&lang=ru#line-887)

  Источник: [dv2i.c:874](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dv2i.c#L874) · [netcdf.h:2108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2108)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_a2be2aa83bb08293).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

[Все группы операторов](../operators.ru.md) · [Многомерные научные данные](document-netcdf.ru.md)
