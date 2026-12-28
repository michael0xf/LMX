# Чтение переменных — 2

Чтение переменных — библиотеки netCDF и PnetCDF.

[Все группы операторов](../operators.ru.md) · [Многомерные научные данные](document-netcdf.ru.md)

**Adapter** — метод LMX, который передаёт аргументы функции внешней библиотеки. Таблицы используют имена её параметров. [Имена полей LMX, вызов и результат adapter](../operators.ru.md#adapter-use).

Группа: `document.netcdf`.

| Библиотека | Справка | Adapters | Что делает |
| --- | --- | --- | --- |
| netCDF | [Справка](../../docs/core_catalog/bindings/scientific_formats_netcdf.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L69551) | Чтение и запись научных массивов, размерностей, переменных и метаданных. |
| PnetCDF | [Справка](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L78686) | Параллельный NetCDF предоставляет метаданные научных массивов и ввод-вывод через файловые дескрипторы с поддержкой MPI. |

<a id="purpose-read"></a>
## Чтение переменных

Семейство выбирает область чтения: var — всю переменную, var1 — элемент, vara — прямоугольный блок, vars — блок с шагом, varm — блок с заданным размещением в памяти. Суффикс типа задаёт представление результата.

### Несколько переменных или областей

varn задаёт несколько прямоугольных областей, vard использует описание MPI, а mget/mput обрабатывают несколько переменных.

| Аргументы | Назначение и использование |
| --- | --- |
| `ncid`, `varid` | Идентификатор файла/группы и, при работе с данными, переменной. Суффиксы in/out различают источник и назначение копирования. |
| `bufs`, `ip` | Назначение чтения: буфер одной переменной или массив буферов для нескольких переменных. Типизированный суффикс выбирает представление элементов в памяти. |
| `num`, `varids`, `starts`, `counts` | Indexp/start выбирает начальные координаты от 0, count — число элементов по каждой оси. Varn использует num пар starts/counts, mget/mput — num переменных из varids. |
| `strides`, `imaps` | Stride задаёт шаг по координатам файла. Imap задаёт шаг между элементами по осям в памяти, в единицах элементов, а не байтов; массивы относятся к отдельным переменным. |
| `bufcounts`, `datatypes` | Обобщённый PnetCDF-интерфейс описывает память количеством и MPI datatype; filetype задаёт расположение данных в файле для vard. |
| `req` | Получает идентификатор неблокирующего запроса. Его передают wait/wait_all; используемый запросом буфер сохраняют до завершения. |

- [`document.netcdf\ncmpi_iget_varn_uint`](../../docs/core_catalog/bindings/document.lm2#L81841)

  **Форма вызова [`ncmpi_iget_varn_uint`](../../docs/core_catalog/bindings/document.lm2#L81841):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_iget_varn_uint(input_ncid input_varid input_num input_starts input_counts input_ip input_req)
  ```

  Источник: [pnetcdf.h.in:3383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-3383) · [LMX adapter: document.lm2:81824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-81824) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_115891feb691cdc6).

  <a id="reading-method-capi_115891feb691cdc6"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_iget_varn_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L80721)

  **Форма вызова [`ncmpi_iget_varn_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L80721):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_iget_varn_ulonglong(input_ncid input_varid input_num input_starts input_counts input_ip input_req)
  ```

  Источник: [pnetcdf.h.in:3393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-3393) · [LMX adapter: document.lm2:80704](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-80704) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_c234e79c8b261cc8).

  <a id="reading-method-capi_c234e79c8b261cc8"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_iget_varn_ushort`](../../docs/core_catalog/bindings/document.lm2#L81925)

  **Форма вызова [`ncmpi_iget_varn_ushort`](../../docs/core_catalog/bindings/document.lm2#L81925):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_iget_varn_ushort(input_ncid input_varid input_num input_starts input_counts input_ip input_req)
  ```

  Источник: [pnetcdf.h.in:3378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-3378) · [LMX adapter: document.lm2:81908](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-81908) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_f8edefcfca34e401).

  <a id="reading-method-capi_f8edefcfca34e401"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mget_var`](../../docs/core_catalog/bindings/document.lm2#L93543)

  **Форма вызова [`ncmpi_mget_var`](../../docs/core_catalog/bindings/document.lm2#L93543):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mget_var(input_ncid input_num input_varids input_bufs input_bufcounts input_datatypes)
  ```

  Источник: [pnetcdf.h.in:4028](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-4028) · [LMX adapter: document.lm2:93525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-93525) · [var_getput.m4:615](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L615)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_e49aed3ec82d5a2c).

  <a id="reading-method-capi_e49aed3ec82d5a2c"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mget_var1`](../../docs/core_catalog/bindings/document.lm2#L93089)

  **Форма вызова [`ncmpi_mget_var1`](../../docs/core_catalog/bindings/document.lm2#L93089):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mget_var1(input_ncid input_num input_varids input_starts input_bufs input_bufcounts input_datatypes)
  ```

  Источник: [pnetcdf.h.in:4099](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-4099) · [LMX adapter: document.lm2:93068](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-93068) · [var_getput.m4:615](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L615)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_098be5a0e6113474).

  <a id="reading-method-capi_098be5a0e6113474"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mget_var1_all`](../../docs/core_catalog/bindings/document.lm2#L93105)

  **Форма вызова [`ncmpi_mget_var1_all`](../../docs/core_catalog/bindings/document.lm2#L93105):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mget_var1_all(input_ncid input_num input_varids input_starts input_bufs input_bufcounts input_datatypes)
  ```

  Источник: [pnetcdf.h.in:4103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-4103) · [LMX adapter: document.lm2:93068](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-93068) · [var_getput.m4:615](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L615)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_e36f0590a70a007e).

  <a id="reading-method-capi_e36f0590a70a007e"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mget_var1_double`](../../docs/core_catalog/bindings/document.lm2#L89111)

  **Форма вызова [`ncmpi_mget_var1_double`](../../docs/core_catalog/bindings/document.lm2#L89111):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mget_var1_double(input_ncid input_num input_varids input_starts input_bufs)
  ```

  Источник: [pnetcdf.h.in:4171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-4171) · [LMX adapter: document.lm2:89096](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-89096) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_8df47a8b6168452d).

  <a id="reading-method-capi_8df47a8b6168452d"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mget_var1_double_all`](../../docs/core_catalog/bindings/document.lm2#L89123)

  **Форма вызова [`ncmpi_mget_var1_double_all`](../../docs/core_catalog/bindings/document.lm2#L89123):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mget_var1_double_all(input_ncid input_num input_varids input_starts input_bufs)
  ```

  Источник: [pnetcdf.h.in:4174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-4174) · [LMX adapter: document.lm2:89096](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-89096) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_3e15cbb033e7ff55).

  <a id="reading-method-capi_3e15cbb033e7ff55"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mget_var1_float`](../../docs/core_catalog/bindings/document.lm2#L89175)

  **Форма вызова [`ncmpi_mget_var1_float`](../../docs/core_catalog/bindings/document.lm2#L89175):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mget_var1_float(input_ncid input_num input_varids input_starts input_bufs)
  ```

  Источник: [pnetcdf.h.in:4164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-4164) · [LMX adapter: document.lm2:89160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-89160) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_d3fa8aed680e64c1).

  <a id="reading-method-capi_d3fa8aed680e64c1"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mget_var1_float_all`](../../docs/core_catalog/bindings/document.lm2#L89187)

  **Форма вызова [`ncmpi_mget_var1_float_all`](../../docs/core_catalog/bindings/document.lm2#L89187):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mget_var1_float_all(input_ncid input_num input_varids input_starts input_bufs)
  ```

  Источник: [pnetcdf.h.in:4167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-4167) · [LMX adapter: document.lm2:89160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-89160) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_75dd55a1286136b0).

  <a id="reading-method-capi_75dd55a1286136b0"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mget_var1_int`](../../docs/core_catalog/bindings/document.lm2#L89239)

  **Форма вызова [`ncmpi_mget_var1_int`](../../docs/core_catalog/bindings/document.lm2#L89239):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mget_var1_int(input_ncid input_num input_varids input_starts input_bufs)
  ```

  Источник: [pnetcdf.h.in:4143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-4143) · [LMX adapter: document.lm2:89224](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-89224) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_eb577a8761f284f2).

  <a id="reading-method-capi_eb577a8761f284f2"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mget_var1_int_all`](../../docs/core_catalog/bindings/document.lm2#L89251)

  **Форма вызова [`ncmpi_mget_var1_int_all`](../../docs/core_catalog/bindings/document.lm2#L89251):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mget_var1_int_all(input_ncid input_num input_varids input_starts input_bufs)
  ```

  Источник: [pnetcdf.h.in:4146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-4146) · [LMX adapter: document.lm2:89224](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-89224) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_3a95e3c965c92e7b).

  <a id="reading-method-capi_3a95e3c965c92e7b"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mget_var1_long`](../../docs/core_catalog/bindings/document.lm2#L89303)

  **Форма вызова [`ncmpi_mget_var1_long`](../../docs/core_catalog/bindings/document.lm2#L89303):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mget_var1_long(input_ncid input_num input_varids input_starts input_bufs)
  ```

  Источник: [pnetcdf.h.in:4157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-4157) · [LMX adapter: document.lm2:89288](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-89288) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_9f0e89a0253e26a5).

  <a id="reading-method-capi_9f0e89a0253e26a5"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mget_var1_long_all`](../../docs/core_catalog/bindings/document.lm2#L89315)

  **Форма вызова [`ncmpi_mget_var1_long_all`](../../docs/core_catalog/bindings/document.lm2#L89315):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mget_var1_long_all(input_ncid input_num input_varids input_starts input_bufs)
  ```

  Источник: [pnetcdf.h.in:4160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-4160) · [LMX adapter: document.lm2:89288](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-89288) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_c657f3b0aaa98e18).

  <a id="reading-method-capi_c657f3b0aaa98e18"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mget_var1_longlong`](../../docs/core_catalog/bindings/document.lm2#L89367)

  **Форма вызова [`ncmpi_mget_var1_longlong`](../../docs/core_catalog/bindings/document.lm2#L89367):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mget_var1_longlong(input_ncid input_num input_varids input_starts input_bufs)
  ```

  Источник: [pnetcdf.h.in:4178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-4178) · [LMX adapter: document.lm2:89352](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-89352) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_ef7679ec2d3b3b97).

  <a id="reading-method-capi_ef7679ec2d3b3b97"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mget_var1_longlong_all`](../../docs/core_catalog/bindings/document.lm2#L89379)

  **Форма вызова [`ncmpi_mget_var1_longlong_all`](../../docs/core_catalog/bindings/document.lm2#L89379):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mget_var1_longlong_all(input_ncid input_num input_varids input_starts input_bufs)
  ```

  Источник: [pnetcdf.h.in:4181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-4181) · [LMX adapter: document.lm2:89352](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-89352) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_182639c5bf59651f).

  <a id="reading-method-capi_182639c5bf59651f"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mget_var1_schar`](../../docs/core_catalog/bindings/document.lm2#L92680)

  **Форма вызова [`ncmpi_mget_var1_schar`](../../docs/core_catalog/bindings/document.lm2#L92680):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mget_var1_schar(input_ncid input_num input_varids input_starts input_bufs)
  ```

  Источник: [pnetcdf.h.in:4115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-4115) · [LMX adapter: document.lm2:92664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-92664) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_6ce4da0faf06f5a4).

  <a id="reading-method-capi_6ce4da0faf06f5a4"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mget_var1_schar_all`](../../docs/core_catalog/bindings/document.lm2#L92693)

  **Форма вызова [`ncmpi_mget_var1_schar_all`](../../docs/core_catalog/bindings/document.lm2#L92693):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mget_var1_schar_all(input_ncid input_num input_varids input_starts input_bufs)
  ```

  Источник: [pnetcdf.h.in:4118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-4118) · [LMX adapter: document.lm2:92664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-92664) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_909f00e075fef051).

  <a id="reading-method-capi_909f00e075fef051"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mget_var1_short`](../../docs/core_catalog/bindings/document.lm2#L92747)

  **Форма вызова [`ncmpi_mget_var1_short`](../../docs/core_catalog/bindings/document.lm2#L92747):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mget_var1_short(input_ncid input_num input_varids input_starts input_bufs)
  ```

  Источник: [pnetcdf.h.in:4129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-4129) · [LMX adapter: document.lm2:92732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-92732) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_13dc20ac85eec055).

  <a id="reading-method-capi_13dc20ac85eec055"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mget_var1_short_all`](../../docs/core_catalog/bindings/document.lm2#L92759)

  **Форма вызова [`ncmpi_mget_var1_short_all`](../../docs/core_catalog/bindings/document.lm2#L92759):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mget_var1_short_all(input_ncid input_num input_varids input_starts input_bufs)
  ```

  Источник: [pnetcdf.h.in:4132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-4132) · [LMX adapter: document.lm2:92732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-92732) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_b9cae002c4ed02cd).

  <a id="reading-method-capi_b9cae002c4ed02cd"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mget_var1_text`](../../docs/core_catalog/bindings/document.lm2#L89047)

  **Форма вызова [`ncmpi_mget_var1_text`](../../docs/core_catalog/bindings/document.lm2#L89047):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mget_var1_text(input_ncid input_num input_varids input_starts input_bufs)
  ```

  Источник: [pnetcdf.h.in:4108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-4108) · [LMX adapter: document.lm2:89032](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-89032) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_ae748c6bc7a53c47).

  <a id="reading-method-capi_ae748c6bc7a53c47"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mget_var1_text_all`](../../docs/core_catalog/bindings/document.lm2#L89059)

  **Форма вызова [`ncmpi_mget_var1_text_all`](../../docs/core_catalog/bindings/document.lm2#L89059):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mget_var1_text_all(input_ncid input_num input_varids input_starts input_bufs)
  ```

  Источник: [pnetcdf.h.in:4111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-4111) · [LMX adapter: document.lm2:89032](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-89032) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_5cb446fcf36bd3b0).

  <a id="reading-method-capi_5cb446fcf36bd3b0"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mget_var1_uchar`](../../docs/core_catalog/bindings/document.lm2#L92812)

  **Форма вызова [`ncmpi_mget_var1_uchar`](../../docs/core_catalog/bindings/document.lm2#L92812):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mget_var1_uchar(input_ncid input_num input_varids input_starts input_bufs)
  ```

  Источник: [pnetcdf.h.in:4122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-4122) · [LMX adapter: document.lm2:92796](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-92796) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_378b9fb493555190).

  <a id="reading-method-capi_378b9fb493555190"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mget_var1_uchar_all`](../../docs/core_catalog/bindings/document.lm2#L92825)

  **Форма вызова [`ncmpi_mget_var1_uchar_all`](../../docs/core_catalog/bindings/document.lm2#L92825):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mget_var1_uchar_all(input_ncid input_num input_varids input_starts input_bufs)
  ```

  Источник: [pnetcdf.h.in:4125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-4125) · [LMX adapter: document.lm2:92796](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-92796) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_86444400305422c0).

  <a id="reading-method-capi_86444400305422c0"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mget_var1_uint`](../../docs/core_catalog/bindings/document.lm2#L92880)

  **Форма вызова [`ncmpi_mget_var1_uint`](../../docs/core_catalog/bindings/document.lm2#L92880):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mget_var1_uint(input_ncid input_num input_varids input_starts input_bufs)
  ```

  Источник: [pnetcdf.h.in:4150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-4150) · [LMX adapter: document.lm2:92864](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-92864) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_ef75fcbbb36fb1e1).

  <a id="reading-method-capi_ef75fcbbb36fb1e1"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mget_var1_uint_all`](../../docs/core_catalog/bindings/document.lm2#L92893)

  **Форма вызова [`ncmpi_mget_var1_uint_all`](../../docs/core_catalog/bindings/document.lm2#L92893):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mget_var1_uint_all(input_ncid input_num input_varids input_starts input_bufs)
  ```

  Источник: [pnetcdf.h.in:4153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-4153) · [LMX adapter: document.lm2:92864](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-92864) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_470e6d43c8d5eae0).

  <a id="reading-method-capi_470e6d43c8d5eae0"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mget_var1_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L92948)

  **Форма вызова [`ncmpi_mget_var1_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L92948):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mget_var1_ulonglong(input_ncid input_num input_varids input_starts input_bufs)
  ```

  Источник: [pnetcdf.h.in:4185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-4185) · [LMX adapter: document.lm2:92932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-92932) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_81fca5083efb3732).

  <a id="reading-method-capi_81fca5083efb3732"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mget_var1_ulonglong_all`](../../docs/core_catalog/bindings/document.lm2#L92961)

  **Форма вызова [`ncmpi_mget_var1_ulonglong_all`](../../docs/core_catalog/bindings/document.lm2#L92961):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mget_var1_ulonglong_all(input_ncid input_num input_varids input_starts input_bufs)
  ```

  Источник: [pnetcdf.h.in:4188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-4188) · [LMX adapter: document.lm2:92932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-92932) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_de6079021c320007).

  <a id="reading-method-capi_de6079021c320007"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mget_var1_ushort`](../../docs/core_catalog/bindings/document.lm2#L93016)

  **Форма вызова [`ncmpi_mget_var1_ushort`](../../docs/core_catalog/bindings/document.lm2#L93016):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mget_var1_ushort(input_ncid input_num input_varids input_starts input_bufs)
  ```

  Источник: [pnetcdf.h.in:4136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-4136) · [LMX adapter: document.lm2:93000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-93000) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_42f4b203b177668a).

  <a id="reading-method-capi_42f4b203b177668a"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mget_var1_ushort_all`](../../docs/core_catalog/bindings/document.lm2#L93029)

  **Форма вызова [`ncmpi_mget_var1_ushort_all`](../../docs/core_catalog/bindings/document.lm2#L93029):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mget_var1_ushort_all(input_ncid input_num input_varids input_starts input_bufs)
  ```

  Источник: [pnetcdf.h.in:4139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-4139) · [LMX adapter: document.lm2:93000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-93000) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_cd679dcbf7fb2bcf).

  <a id="reading-method-capi_cd679dcbf7fb2bcf"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mget_var_all`](../../docs/core_catalog/bindings/document.lm2#L93557)

  **Форма вызова [`ncmpi_mget_var_all`](../../docs/core_catalog/bindings/document.lm2#L93557):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mget_var_all(input_ncid input_num input_varids input_bufs input_bufcounts input_datatypes)
  ```

  Источник: [pnetcdf.h.in:4032](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-4032) · [LMX adapter: document.lm2:93525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-93525) · [var_getput.m4:615](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L615)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_bc2fa0c4e2b37f75).

  <a id="reading-method-capi_bc2fa0c4e2b37f75"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mget_var_double`](../../docs/core_catalog/bindings/document.lm2#L88757)

  **Форма вызова [`ncmpi_mget_var_double`](../../docs/core_catalog/bindings/document.lm2#L88757):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mget_var_double(input_ncid input_num input_varids input_bufs)
  ```

  Источник: [pnetcdf.h.in:4082](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-4082) · [LMX adapter: document.lm2:88745](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-88745) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_f0d504d6e1f798bb).

  <a id="reading-method-capi_f0d504d6e1f798bb"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mget_var_double_all`](../../docs/core_catalog/bindings/document.lm2#L88767)

  **Форма вызова [`ncmpi_mget_var_double_all`](../../docs/core_catalog/bindings/document.lm2#L88767):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mget_var_double_all(input_ncid input_num input_varids input_bufs)
  ```

  Источник: [pnetcdf.h.in:4084](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-4084) · [LMX adapter: document.lm2:88745](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-88745) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_dfbe349a1517ef0a).

  <a id="reading-method-capi_dfbe349a1517ef0a"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mget_var_float`](../../docs/core_catalog/bindings/document.lm2#L88811)

  **Форма вызова [`ncmpi_mget_var_float`](../../docs/core_catalog/bindings/document.lm2#L88811):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mget_var_float(input_ncid input_num input_varids input_bufs)
  ```

  Источник: [pnetcdf.h.in:4077](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-4077) · [LMX adapter: document.lm2:88799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-88799) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_408d5a536a619c79).

  <a id="reading-method-capi_408d5a536a619c79"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mget_var_float_all`](../../docs/core_catalog/bindings/document.lm2#L88821)

  **Форма вызова [`ncmpi_mget_var_float_all`](../../docs/core_catalog/bindings/document.lm2#L88821):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mget_var_float_all(input_ncid input_num input_varids input_bufs)
  ```

  Источник: [pnetcdf.h.in:4079](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-4079) · [LMX adapter: document.lm2:88799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-88799) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_aed1963885c05e43).

  <a id="reading-method-capi_aed1963885c05e43"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mget_var_int`](../../docs/core_catalog/bindings/document.lm2#L88865)

  **Форма вызова [`ncmpi_mget_var_int`](../../docs/core_catalog/bindings/document.lm2#L88865):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mget_var_int(input_ncid input_num input_varids input_bufs)
  ```

  <a id="worked-capi_a493c1d53f923841"></a>
  **Пример на LMX · `ncmpi_mget_var_int`**

  Проверим, успешно ли завершился вызов `ncmpi_mget_var_int`.

  ```lm2
  int:
      status := document.netcdf\pnetcdf\ncmpi_mget_var_int(ncid num varids bufs)
      succeeded := status = 0
  ```

  При успехе получим 1. При ошибке исходный код остаётся в `status`, по нему можно уточнить причину.

  Источник: [pnetcdf.h.in:4062](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-4062) · [LMX adapter: document.lm2:88853](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-88853) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_a493c1d53f923841).

  <a id="reading-method-capi_a493c1d53f923841"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mget_var_int_all`](../../docs/core_catalog/bindings/document.lm2#L88875)

  **Форма вызова [`ncmpi_mget_var_int_all`](../../docs/core_catalog/bindings/document.lm2#L88875):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mget_var_int_all(input_ncid input_num input_varids input_bufs)
  ```

  Источник: [pnetcdf.h.in:4064](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-4064) · [LMX adapter: document.lm2:88853](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-88853) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_13ec8be7c75e3a54).

  <a id="reading-method-capi_13ec8be7c75e3a54"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mget_var_long`](../../docs/core_catalog/bindings/document.lm2#L88919)

  **Форма вызова [`ncmpi_mget_var_long`](../../docs/core_catalog/bindings/document.lm2#L88919):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mget_var_long(input_ncid input_num input_varids input_bufs)
  ```

  Источник: [pnetcdf.h.in:4072](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-4072) · [LMX adapter: document.lm2:88907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-88907) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_e63b0cac0097d1c6).

  <a id="reading-method-capi_e63b0cac0097d1c6"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mget_var_long_all`](../../docs/core_catalog/bindings/document.lm2#L88929)

  **Форма вызова [`ncmpi_mget_var_long_all`](../../docs/core_catalog/bindings/document.lm2#L88929):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mget_var_long_all(input_ncid input_num input_varids input_bufs)
  ```

  Источник: [pnetcdf.h.in:4074](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-4074) · [LMX adapter: document.lm2:88907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-88907) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_f5192fc03ca64e93).

  <a id="reading-method-capi_f5192fc03ca64e93"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mget_var_longlong`](../../docs/core_catalog/bindings/document.lm2#L88973)

  **Форма вызова [`ncmpi_mget_var_longlong`](../../docs/core_catalog/bindings/document.lm2#L88973):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mget_var_longlong(input_ncid input_num input_varids input_bufs)
  ```

  Источник: [pnetcdf.h.in:4087](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-4087) · [LMX adapter: document.lm2:88961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-88961) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_b615729e3257a68a).

  <a id="reading-method-capi_b615729e3257a68a"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mget_var_longlong_all`](../../docs/core_catalog/bindings/document.lm2#L88983)

  **Форма вызова [`ncmpi_mget_var_longlong_all`](../../docs/core_catalog/bindings/document.lm2#L88983):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mget_var_longlong_all(input_ncid input_num input_varids input_bufs)
  ```

  Источник: [pnetcdf.h.in:4089](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-4089) · [LMX adapter: document.lm2:88961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-88961) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_17a8d2f3540e414d).

  <a id="reading-method-capi_17a8d2f3540e414d"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mget_var_schar`](../../docs/core_catalog/bindings/document.lm2#L93194)

  **Форма вызова [`ncmpi_mget_var_schar`](../../docs/core_catalog/bindings/document.lm2#L93194):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mget_var_schar(input_ncid input_num input_varids input_bufs)
  ```

  Источник: [pnetcdf.h.in:4041](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-4041) · [LMX adapter: document.lm2:93181](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-93181) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_3b4d054ba3ab200d).

  <a id="reading-method-capi_3b4d054ba3ab200d"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mget_var_schar_all`](../../docs/core_catalog/bindings/document.lm2#L93205)

  **Форма вызова [`ncmpi_mget_var_schar_all`](../../docs/core_catalog/bindings/document.lm2#L93205):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mget_var_schar_all(input_ncid input_num input_varids input_bufs)
  ```

  Источник: [pnetcdf.h.in:4043](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-4043) · [LMX adapter: document.lm2:93181](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-93181) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_3f0f2477189c5754).

  <a id="reading-method-capi_3f0f2477189c5754"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mget_var_short`](../../docs/core_catalog/bindings/document.lm2#L93251)

  **Форма вызова [`ncmpi_mget_var_short`](../../docs/core_catalog/bindings/document.lm2#L93251):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mget_var_short(input_ncid input_num input_varids input_bufs)
  ```

  Источник: [pnetcdf.h.in:4051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-4051) · [LMX adapter: document.lm2:93239](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-93239) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_5206dfd00f3986df).

  <a id="reading-method-capi_5206dfd00f3986df"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mget_var_short_all`](../../docs/core_catalog/bindings/document.lm2#L93261)

  **Форма вызова [`ncmpi_mget_var_short_all`](../../docs/core_catalog/bindings/document.lm2#L93261):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mget_var_short_all(input_ncid input_num input_varids input_bufs)
  ```

  Источник: [pnetcdf.h.in:4053](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-4053) · [LMX adapter: document.lm2:93239](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-93239) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_ae364cd05eabe598).

  <a id="reading-method-capi_ae364cd05eabe598"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mget_var_text`](../../docs/core_catalog/bindings/document.lm2#L88703)

  **Форма вызова [`ncmpi_mget_var_text`](../../docs/core_catalog/bindings/document.lm2#L88703):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mget_var_text(input_ncid input_num input_varids input_bufs)
  ```

  Источник: [pnetcdf.h.in:4036](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-4036) · [LMX adapter: document.lm2:88691](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-88691) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_3bc32602882629ce).

  <a id="reading-method-capi_3bc32602882629ce"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mget_var_text_all`](../../docs/core_catalog/bindings/document.lm2#L88713)

  **Форма вызова [`ncmpi_mget_var_text_all`](../../docs/core_catalog/bindings/document.lm2#L88713):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mget_var_text_all(input_ncid input_num input_varids input_bufs)
  ```

  Источник: [pnetcdf.h.in:4038](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-4038) · [LMX adapter: document.lm2:88691](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-88691) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_fa2e859f6aba6c22).

  <a id="reading-method-capi_fa2e859f6aba6c22"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mget_var_uchar`](../../docs/core_catalog/bindings/document.lm2#L93306)

  **Форма вызова [`ncmpi_mget_var_uchar`](../../docs/core_catalog/bindings/document.lm2#L93306):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mget_var_uchar(input_ncid input_num input_varids input_bufs)
  ```

  Источник: [pnetcdf.h.in:4046](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-4046) · [LMX adapter: document.lm2:93293](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-93293) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_23c3562513f47745).

  <a id="reading-method-capi_23c3562513f47745"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mget_var_uchar_all`](../../docs/core_catalog/bindings/document.lm2#L93317)

  **Форма вызова [`ncmpi_mget_var_uchar_all`](../../docs/core_catalog/bindings/document.lm2#L93317):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mget_var_uchar_all(input_ncid input_num input_varids input_bufs)
  ```

  Источник: [pnetcdf.h.in:4048](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-4048) · [LMX adapter: document.lm2:93293](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-93293) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_cadb943596fee6b8).

  <a id="reading-method-capi_cadb943596fee6b8"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mget_var_uint`](../../docs/core_catalog/bindings/document.lm2#L93364)

  **Форма вызова [`ncmpi_mget_var_uint`](../../docs/core_catalog/bindings/document.lm2#L93364):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mget_var_uint(input_ncid input_num input_varids input_bufs)
  ```

  Источник: [pnetcdf.h.in:4067](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-4067) · [LMX adapter: document.lm2:93351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-93351) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_609f6e556181fe3c).

  <a id="reading-method-capi_609f6e556181fe3c"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mget_var_uint_all`](../../docs/core_catalog/bindings/document.lm2#L93375)

  **Форма вызова [`ncmpi_mget_var_uint_all`](../../docs/core_catalog/bindings/document.lm2#L93375):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mget_var_uint_all(input_ncid input_num input_varids input_bufs)
  ```

  Источник: [pnetcdf.h.in:4069](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-4069) · [LMX adapter: document.lm2:93351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-93351) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_bc0be4362d50cc4e).

  <a id="reading-method-capi_bc0be4362d50cc4e"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mget_var_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L93422)

  **Форма вызова [`ncmpi_mget_var_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L93422):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mget_var_ulonglong(input_ncid input_num input_varids input_bufs)
  ```

  Источник: [pnetcdf.h.in:4092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-4092) · [LMX adapter: document.lm2:93409](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-93409) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_9e3615d771adc6da).

  <a id="reading-method-capi_9e3615d771adc6da"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mget_var_ulonglong_all`](../../docs/core_catalog/bindings/document.lm2#L93433)

  **Форма вызова [`ncmpi_mget_var_ulonglong_all`](../../docs/core_catalog/bindings/document.lm2#L93433):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mget_var_ulonglong_all(input_ncid input_num input_varids input_bufs)
  ```

  Источник: [pnetcdf.h.in:4095](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-4095) · [LMX adapter: document.lm2:93409](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-93409) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_47836c919ca17a6b).

  <a id="reading-method-capi_47836c919ca17a6b"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mget_var_ushort`](../../docs/core_catalog/bindings/document.lm2#L93480)

  **Форма вызова [`ncmpi_mget_var_ushort`](../../docs/core_catalog/bindings/document.lm2#L93480):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mget_var_ushort(input_ncid input_num input_varids input_bufs)
  ```

  Источник: [pnetcdf.h.in:4056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-4056) · [LMX adapter: document.lm2:93467](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-93467) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_125720ea623fa623).

  <a id="reading-method-capi_125720ea623fa623"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mget_var_ushort_all`](../../docs/core_catalog/bindings/document.lm2#L93491)

  **Форма вызова [`ncmpi_mget_var_ushort_all`](../../docs/core_catalog/bindings/document.lm2#L93491):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mget_var_ushort_all(input_ncid input_num input_varids input_bufs)
  ```

  Источник: [pnetcdf.h.in:4058](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-4058) · [LMX adapter: document.lm2:93467](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-93467) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_fdfec6b9729cfae1).

  <a id="reading-method-capi_fdfec6b9729cfae1"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mget_vara`](../../docs/core_catalog/bindings/document.lm2#L92641)

  **Форма вызова [`ncmpi_mget_vara`](../../docs/core_catalog/bindings/document.lm2#L92641):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mget_vara(input_ncid input_num input_varids input_starts input_counts input_bufs input_bufcounts input_datatypes)
  ```

  Источник: [pnetcdf.h.in:4193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-4193) · [LMX adapter: document.lm2:92618](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-92618) · [var_getput.m4:615](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L615)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_64d89278d3fa7d93).

  <a id="reading-method-capi_64d89278d3fa7d93"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mget_vara_all`](../../docs/core_catalog/bindings/document.lm2#L92659)

  **Форма вызова [`ncmpi_mget_vara_all`](../../docs/core_catalog/bindings/document.lm2#L92659):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mget_vara_all(input_ncid input_num input_varids input_starts input_counts input_bufs input_bufcounts input_datatypes)
  ```

  Источник: [pnetcdf.h.in:4197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-4197) · [LMX adapter: document.lm2:92618](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-92618) · [var_getput.m4:615](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L615)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_b7b6128c54a35531).

  <a id="reading-method-capi_b7b6128c54a35531"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mget_vara_double`](../../docs/core_catalog/bindings/document.lm2#L91631)

  **Форма вызова [`ncmpi_mget_vara_double`](../../docs/core_catalog/bindings/document.lm2#L91631):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mget_vara_double(input_ncid input_num input_varids input_starts input_counts input_bufs)
  ```

  Источник: [pnetcdf.h.in:4283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-4283) · [LMX adapter: document.lm2:91614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-91614) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_acadc66675c7fb53).

  <a id="reading-method-capi_acadc66675c7fb53"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mget_vara_double_all`](../../docs/core_catalog/bindings/document.lm2#L91645)

  **Форма вызова [`ncmpi_mget_vara_double_all`](../../docs/core_catalog/bindings/document.lm2#L91645):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mget_vara_double_all(input_ncid input_num input_varids input_starts input_counts input_bufs)
  ```

  Источник: [pnetcdf.h.in:4287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-4287) · [LMX adapter: document.lm2:91614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-91614) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_156f72c54154a872).

  <a id="reading-method-capi_156f72c54154a872"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mget_vara_float`](../../docs/core_catalog/bindings/document.lm2#L90883)

  **Форма вызова [`ncmpi_mget_vara_float`](../../docs/core_catalog/bindings/document.lm2#L90883):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mget_vara_float(input_ncid input_num input_varids input_starts input_counts input_bufs)
  ```

  Источник: [pnetcdf.h.in:4274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-4274) · [LMX adapter: document.lm2:90866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-90866) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_648826af1aa32c2b).

  <a id="reading-method-capi_648826af1aa32c2b"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mget_vara_float_all`](../../docs/core_catalog/bindings/document.lm2#L90897)

  **Форма вызова [`ncmpi_mget_vara_float_all`](../../docs/core_catalog/bindings/document.lm2#L90897):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mget_vara_float_all(input_ncid input_num input_varids input_starts input_counts input_bufs)
  ```

  Источник: [pnetcdf.h.in:4278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-4278) · [LMX adapter: document.lm2:90866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-90866) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_30dc01c968d831e1).

  <a id="reading-method-capi_30dc01c968d831e1"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mget_vara_int`](../../docs/core_catalog/bindings/document.lm2#L90165)

  **Форма вызова [`ncmpi_mget_vara_int`](../../docs/core_catalog/bindings/document.lm2#L90165):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mget_vara_int(input_ncid input_num input_varids input_starts input_counts input_bufs)
  ```

  Источник: [pnetcdf.h.in:4247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-4247) · [LMX adapter: document.lm2:90148](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-90148) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_bcae9a91dcca996b).

  <a id="reading-method-capi_bcae9a91dcca996b"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mget_vara_int_all`](../../docs/core_catalog/bindings/document.lm2#L90179)

  **Форма вызова [`ncmpi_mget_vara_int_all`](../../docs/core_catalog/bindings/document.lm2#L90179):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mget_vara_int_all(input_ncid input_num input_varids input_starts input_counts input_bufs)
  ```

  Источник: [pnetcdf.h.in:4251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-4251) · [LMX adapter: document.lm2:90148](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-90148) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_232aeacf2fb0a946).

  <a id="reading-method-capi_232aeacf2fb0a946"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mget_vara_long`](../../docs/core_catalog/bindings/document.lm2#L90321)

  **Форма вызова [`ncmpi_mget_vara_long`](../../docs/core_catalog/bindings/document.lm2#L90321):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mget_vara_long(input_ncid input_num input_varids input_starts input_counts input_bufs)
  ```

  Источник: [pnetcdf.h.in:4265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-4265) · [LMX adapter: document.lm2:90304](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-90304) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_20b7f2dd2bba4c12).

  <a id="reading-method-capi_20b7f2dd2bba4c12"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mget_vara_long_all`](../../docs/core_catalog/bindings/document.lm2#L90335)

  **Форма вызова [`ncmpi_mget_vara_long_all`](../../docs/core_catalog/bindings/document.lm2#L90335):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mget_vara_long_all(input_ncid input_num input_varids input_starts input_counts input_bufs)
  ```

  Источник: [pnetcdf.h.in:4269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-4269) · [LMX adapter: document.lm2:90304](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-90304) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_2819b519be8afe9b).

  <a id="reading-method-capi_2819b519be8afe9b"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mget_vara_longlong`](../../docs/core_catalog/bindings/document.lm2#L89917)

  **Форма вызова [`ncmpi_mget_vara_longlong`](../../docs/core_catalog/bindings/document.lm2#L89917):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mget_vara_longlong(input_ncid input_num input_varids input_starts input_counts input_bufs)
  ```

  Источник: [pnetcdf.h.in:4292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-4292) · [LMX adapter: document.lm2:89900](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-89900) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_4c2395e994acc945).

  <a id="reading-method-capi_4c2395e994acc945"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mget_vara_longlong_all`](../../docs/core_catalog/bindings/document.lm2#L89931)

  **Форма вызова [`ncmpi_mget_vara_longlong_all`](../../docs/core_catalog/bindings/document.lm2#L89931):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mget_vara_longlong_all(input_ncid input_num input_varids input_starts input_counts input_bufs)
  ```

  Источник: [pnetcdf.h.in:4296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-4296) · [LMX adapter: document.lm2:89900](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-89900) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_4543817488c0831e).

  <a id="reading-method-capi_4543817488c0831e"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mget_vara_schar`](../../docs/core_catalog/bindings/document.lm2#L90284)

  **Форма вызова [`ncmpi_mget_vara_schar`](../../docs/core_catalog/bindings/document.lm2#L90284):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mget_vara_schar(input_ncid input_num input_varids input_starts input_counts input_bufs)
  ```

  Источник: [pnetcdf.h.in:4211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-4211) · [LMX adapter: document.lm2:90266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-90266) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_178fd8952b19fbab).

  <a id="reading-method-capi_178fd8952b19fbab"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mget_vara_schar_all`](../../docs/core_catalog/bindings/document.lm2#L90299)

  **Форма вызова [`ncmpi_mget_vara_schar_all`](../../docs/core_catalog/bindings/document.lm2#L90299):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mget_vara_schar_all(input_ncid input_num input_varids input_starts input_counts input_bufs)
  ```

  Источник: [pnetcdf.h.in:4215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-4215) · [LMX adapter: document.lm2:90266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-90266) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_77dcdb2fe59bd94c).

  <a id="reading-method-capi_77dcdb2fe59bd94c"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mget_vara_short`](../../docs/core_catalog/bindings/document.lm2#L91383)

  **Форма вызова [`ncmpi_mget_vara_short`](../../docs/core_catalog/bindings/document.lm2#L91383):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mget_vara_short(input_ncid input_num input_varids input_starts input_counts input_bufs)
  ```

  Источник: [pnetcdf.h.in:4229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-4229) · [LMX adapter: document.lm2:91366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-91366) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_5bd777ad871da857).

  <a id="reading-method-capi_5bd777ad871da857"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mget_vara_short_all`](../../docs/core_catalog/bindings/document.lm2#L91397)

  **Форма вызова [`ncmpi_mget_vara_short_all`](../../docs/core_catalog/bindings/document.lm2#L91397):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mget_vara_short_all(input_ncid input_num input_varids input_starts input_counts input_bufs)
  ```

  Источник: [pnetcdf.h.in:4233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-4233) · [LMX adapter: document.lm2:91366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-91366) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_cd7057a9ca0e48da).

  <a id="reading-method-capi_cd7057a9ca0e48da"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mget_vara_text`](../../docs/core_catalog/bindings/document.lm2#L91465)

  **Форма вызова [`ncmpi_mget_vara_text`](../../docs/core_catalog/bindings/document.lm2#L91465):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mget_vara_text(input_ncid input_num input_varids input_starts input_counts input_bufs)
  ```

  Источник: [pnetcdf.h.in:4202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-4202) · [LMX adapter: document.lm2:91448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-91448) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_3fc0a711adccc3ae).

  <a id="reading-method-capi_3fc0a711adccc3ae"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mget_vara_text_all`](../../docs/core_catalog/bindings/document.lm2#L91479)

  **Форма вызова [`ncmpi_mget_vara_text_all`](../../docs/core_catalog/bindings/document.lm2#L91479):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mget_vara_text_all(input_ncid input_num input_varids input_starts input_counts input_bufs)
  ```

  Источник: [pnetcdf.h.in:4206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-4206) · [LMX adapter: document.lm2:91448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-91448) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_ea4aca0f439fdbe3).

  <a id="reading-method-capi_ea4aca0f439fdbe3"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mget_vara_uchar`](../../docs/core_catalog/bindings/document.lm2#L92436)

  **Форма вызова [`ncmpi_mget_vara_uchar`](../../docs/core_catalog/bindings/document.lm2#L92436):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mget_vara_uchar(input_ncid input_num input_varids input_starts input_counts input_bufs)
  ```

  Источник: [pnetcdf.h.in:4220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-4220) · [LMX adapter: document.lm2:92418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-92418) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_a40efca855aeb51e).

  <a id="reading-method-capi_a40efca855aeb51e"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mget_vara_uchar_all`](../../docs/core_catalog/bindings/document.lm2#L92451)

  **Форма вызова [`ncmpi_mget_vara_uchar_all`](../../docs/core_catalog/bindings/document.lm2#L92451):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mget_vara_uchar_all(input_ncid input_num input_varids input_starts input_counts input_bufs)
  ```

  Источник: [pnetcdf.h.in:4224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-4224) · [LMX adapter: document.lm2:92418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-92418) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_22fd61c845a1e29e).

  <a id="reading-method-capi_22fd61c845a1e29e"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mget_vara_uint`](../../docs/core_catalog/bindings/document.lm2#L89702)

  **Форма вызова [`ncmpi_mget_vara_uint`](../../docs/core_catalog/bindings/document.lm2#L89702):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mget_vara_uint(input_ncid input_num input_varids input_starts input_counts input_bufs)
  ```

  Источник: [pnetcdf.h.in:4256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-4256) · [LMX adapter: document.lm2:89684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-89684) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_97a70087cedd4025).

  <a id="reading-method-capi_97a70087cedd4025"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mget_vara_uint_all`](../../docs/core_catalog/bindings/document.lm2#L89717)

  **Форма вызова [`ncmpi_mget_vara_uint_all`](../../docs/core_catalog/bindings/document.lm2#L89717):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mget_vara_uint_all(input_ncid input_num input_varids input_starts input_counts input_bufs)
  ```

  Источник: [pnetcdf.h.in:4260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-4260) · [LMX adapter: document.lm2:89684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-89684) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_7b39b14c5045cec3).

  <a id="reading-method-capi_7b39b14c5045cec3"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mget_vara_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L90358)

  **Форма вызова [`ncmpi_mget_vara_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L90358):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mget_vara_ulonglong(input_ncid input_num input_varids input_starts input_counts input_bufs)
  ```

  Источник: [pnetcdf.h.in:4301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-4301) · [LMX adapter: document.lm2:90340](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-90340) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_935bfa2dcb80e82f).

  <a id="reading-method-capi_935bfa2dcb80e82f"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mget_vara_ulonglong_all`](../../docs/core_catalog/bindings/document.lm2#L90373)

  **Форма вызова [`ncmpi_mget_vara_ulonglong_all`](../../docs/core_catalog/bindings/document.lm2#L90373):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mget_vara_ulonglong_all(input_ncid input_num input_varids input_starts input_counts input_bufs)
  ```

  Источник: [pnetcdf.h.in:4305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-4305) · [LMX adapter: document.lm2:90340](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-90340) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_5441e5800b0f34c5).

  <a id="reading-method-capi_5441e5800b0f34c5"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mget_vara_ushort`](../../docs/core_catalog/bindings/document.lm2#L92474)

  **Форма вызова [`ncmpi_mget_vara_ushort`](../../docs/core_catalog/bindings/document.lm2#L92474):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mget_vara_ushort(input_ncid input_num input_varids input_starts input_counts input_bufs)
  ```

  Источник: [pnetcdf.h.in:4238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-4238) · [LMX adapter: document.lm2:92456](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-92456) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_f574c0ea04c7d7f1).

  <a id="reading-method-capi_f574c0ea04c7d7f1"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mget_vara_ushort_all`](../../docs/core_catalog/bindings/document.lm2#L92489)

  **Форма вызова [`ncmpi_mget_vara_ushort_all`](../../docs/core_catalog/bindings/document.lm2#L92489):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mget_vara_ushort_all(input_ncid input_num input_varids input_starts input_counts input_bufs)
  ```

  Источник: [pnetcdf.h.in:4242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-4242) · [LMX adapter: document.lm2:92456](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-92456) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_17ba9dd1cc3ec84f).

  <a id="reading-method-capi_17ba9dd1cc3ec84f"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mget_varm`](../../docs/core_catalog/bindings/document.lm2#L89535)

  **Форма вызова [`ncmpi_mget_varm`](../../docs/core_catalog/bindings/document.lm2#L89535):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mget_varm(input_ncid input_num input_varids input_starts input_counts input_strides input_imaps input_bufs input_bufcounts input_datatypes)
  ```

  Источник: [pnetcdf.h.in:4429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-4429) · [LMX adapter: document.lm2:89508](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-89508) · [var_getput.m4:615](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L615)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_c3ea09509454244d).

  <a id="reading-method-capi_c3ea09509454244d"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mget_varm_all`](../../docs/core_catalog/bindings/document.lm2#L89557)

  **Форма вызова [`ncmpi_mget_varm_all`](../../docs/core_catalog/bindings/document.lm2#L89557):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mget_varm_all(input_ncid input_num input_varids input_starts input_counts input_strides input_imaps input_bufs input_bufcounts input_datatypes)
  ```

  Источник: [pnetcdf.h.in:4435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-4435) · [LMX adapter: document.lm2:89508](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-89508) · [var_getput.m4:615](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L615)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_0ee89cb60b635749).

  <a id="reading-method-capi_0ee89cb60b635749"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mget_varm_double`](../../docs/core_catalog/bindings/document.lm2#L91219)

  **Форма вызова [`ncmpi_mget_varm_double`](../../docs/core_catalog/bindings/document.lm2#L91219):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mget_varm_double(input_ncid input_num input_varids input_starts input_counts input_strides input_imaps input_bufs)
  ```

  Источник: [pnetcdf.h.in:4540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-4540) · [LMX adapter: document.lm2:91198](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-91198) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_efbfed10dbd79999).

  <a id="reading-method-capi_efbfed10dbd79999"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mget_varm_double_all`](../../docs/core_catalog/bindings/document.lm2#L91237)

  **Форма вызова [`ncmpi_mget_varm_double_all`](../../docs/core_catalog/bindings/document.lm2#L91237):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mget_varm_double_all(input_ncid input_num input_varids input_starts input_counts input_strides input_imaps input_bufs)
  ```

  Источник: [pnetcdf.h.in:4545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-4545) · [LMX adapter: document.lm2:91198](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-91198) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_a66965c497210a96).

  <a id="reading-method-capi_a66965c497210a96"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mget_varm_float`](../../docs/core_catalog/bindings/document.lm2#L90607)

  **Форма вызова [`ncmpi_mget_varm_float`](../../docs/core_catalog/bindings/document.lm2#L90607):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mget_varm_float(input_ncid input_num input_varids input_starts input_counts input_strides input_imaps input_bufs)
  ```

  Источник: [pnetcdf.h.in:4529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-4529) · [LMX adapter: document.lm2:90586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-90586) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_a12ae7b3493cfdc4).

  <a id="reading-method-capi_a12ae7b3493cfdc4"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mget_varm_float_all`](../../docs/core_catalog/bindings/document.lm2#L90625)

  **Форма вызова [`ncmpi_mget_varm_float_all`](../../docs/core_catalog/bindings/document.lm2#L90625):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mget_varm_float_all(input_ncid input_num input_varids input_starts input_counts input_strides input_imaps input_bufs)
  ```

  Источник: [pnetcdf.h.in:4534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-4534) · [LMX adapter: document.lm2:90586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-90586) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_699b97a8089d5ed9).

  <a id="reading-method-capi_699b97a8089d5ed9"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mget_varm_int`](../../docs/core_catalog/bindings/document.lm2#L89625)

  **Форма вызова [`ncmpi_mget_varm_int`](../../docs/core_catalog/bindings/document.lm2#L89625):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mget_varm_int(input_ncid input_num input_varids input_starts input_counts input_strides input_imaps input_bufs)
  ```

  Источник: [pnetcdf.h.in:4496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-4496) · [LMX adapter: document.lm2:89604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-89604) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_1ed10a6afd7b1ed0).

  <a id="reading-method-capi_1ed10a6afd7b1ed0"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mget_varm_int_all`](../../docs/core_catalog/bindings/document.lm2#L89643)

  **Форма вызова [`ncmpi_mget_varm_int_all`](../../docs/core_catalog/bindings/document.lm2#L89643):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mget_varm_int_all(input_ncid input_num input_varids input_starts input_counts input_strides input_imaps input_bufs)
  ```

  Источник: [pnetcdf.h.in:4501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-4501) · [LMX adapter: document.lm2:89604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-89604) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_7c3729bc5a4c0737).

  <a id="reading-method-capi_7c3729bc5a4c0737"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mget_varm_long`](../../docs/core_catalog/bindings/document.lm2#L91965)

  **Форма вызова [`ncmpi_mget_varm_long`](../../docs/core_catalog/bindings/document.lm2#L91965):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mget_varm_long(input_ncid input_num input_varids input_starts input_counts input_strides input_imaps input_bufs)
  ```

  Источник: [pnetcdf.h.in:4518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-4518) · [LMX adapter: document.lm2:91944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-91944) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_e605d3ea5aa8f15c).

  <a id="reading-method-capi_e605d3ea5aa8f15c"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mget_varm_long_all`](../../docs/core_catalog/bindings/document.lm2#L91983)

  **Форма вызова [`ncmpi_mget_varm_long_all`](../../docs/core_catalog/bindings/document.lm2#L91983):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mget_varm_long_all(input_ncid input_num input_varids input_starts input_counts input_strides input_imaps input_bufs)
  ```

  Источник: [pnetcdf.h.in:4523](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-4523) · [LMX adapter: document.lm2:91944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-91944) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_b8c3cf037c967ec6).

  <a id="reading-method-capi_b8c3cf037c967ec6"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mget_varm_longlong`](../../docs/core_catalog/bindings/document.lm2#L89439)

  **Форма вызова [`ncmpi_mget_varm_longlong`](../../docs/core_catalog/bindings/document.lm2#L89439):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mget_varm_longlong(input_ncid input_num input_varids input_starts input_counts input_strides input_imaps input_bufs)
  ```

  Источник: [pnetcdf.h.in:4551](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-4551) · [LMX adapter: document.lm2:89418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-89418) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_6826e89f6d68ae6b).

  <a id="reading-method-capi_6826e89f6d68ae6b"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mget_varm_longlong_all`](../../docs/core_catalog/bindings/document.lm2#L89457)

  **Форма вызова [`ncmpi_mget_varm_longlong_all`](../../docs/core_catalog/bindings/document.lm2#L89457):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mget_varm_longlong_all(input_ncid input_num input_varids input_starts input_counts input_strides input_imaps input_bufs)
  ```

  Источник: [pnetcdf.h.in:4556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-4556) · [LMX adapter: document.lm2:89418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-89418) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_75292164c9b8c4b0).

  <a id="reading-method-capi_75292164c9b8c4b0"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mget_varm_schar`](../../docs/core_catalog/bindings/document.lm2#L92310)

  **Форма вызова [`ncmpi_mget_varm_schar`](../../docs/core_catalog/bindings/document.lm2#L92310):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mget_varm_schar(input_ncid input_num input_varids input_starts input_counts input_strides input_imaps input_bufs)
  ```

  Источник: [pnetcdf.h.in:4452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-4452) · [LMX adapter: document.lm2:92288](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-92288) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_8f37af81cd231d0c).

  <a id="reading-method-capi_8f37af81cd231d0c"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mget_varm_schar_all`](../../docs/core_catalog/bindings/document.lm2#L92329)

  **Форма вызова [`ncmpi_mget_varm_schar_all`](../../docs/core_catalog/bindings/document.lm2#L92329):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mget_varm_schar_all(input_ncid input_num input_varids input_starts input_counts input_strides input_imaps input_bufs)
  ```

  Источник: [pnetcdf.h.in:4457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-4457) · [LMX adapter: document.lm2:92288](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-92288) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_373994c05f5fe844).

  <a id="reading-method-capi_373994c05f5fe844"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mget_varm_short`](../../docs/core_catalog/bindings/document.lm2#L90801)

  **Форма вызова [`ncmpi_mget_varm_short`](../../docs/core_catalog/bindings/document.lm2#L90801):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mget_varm_short(input_ncid input_num input_varids input_starts input_counts input_strides input_imaps input_bufs)
  ```

  Источник: [pnetcdf.h.in:4474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-4474) · [LMX adapter: document.lm2:90780](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-90780) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_67f34423994edae5).

  <a id="reading-method-capi_67f34423994edae5"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mget_varm_short_all`](../../docs/core_catalog/bindings/document.lm2#L90819)

  **Форма вызова [`ncmpi_mget_varm_short_all`](../../docs/core_catalog/bindings/document.lm2#L90819):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mget_varm_short_all(input_ncid input_num input_varids input_starts input_counts input_strides input_imaps input_bufs)
  ```

  Источник: [pnetcdf.h.in:4479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-4479) · [LMX adapter: document.lm2:90780](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-90780) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_3b54b1f611532195).

  <a id="reading-method-capi_3b54b1f611532195"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mget_varm_text`](../../docs/core_catalog/bindings/document.lm2#L91759)

  **Форма вызова [`ncmpi_mget_varm_text`](../../docs/core_catalog/bindings/document.lm2#L91759):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mget_varm_text(input_ncid input_num input_varids input_starts input_counts input_strides input_imaps input_bufs)
  ```

  Источник: [pnetcdf.h.in:4441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-4441) · [LMX adapter: document.lm2:91738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-91738) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_c846c4144904edc7).

  <a id="reading-method-capi_c846c4144904edc7"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mget_varm_text_all`](../../docs/core_catalog/bindings/document.lm2#L91777)

  **Форма вызова [`ncmpi_mget_varm_text_all`](../../docs/core_catalog/bindings/document.lm2#L91777):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mget_varm_text_all(input_ncid input_num input_varids input_starts input_counts input_strides input_imaps input_bufs)
  ```

  Источник: [pnetcdf.h.in:4446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-4446) · [LMX adapter: document.lm2:91738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-91738) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_a610e19c3060ba35).

  <a id="reading-method-capi_a610e19c3060ba35"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mget_varm_uchar`](../../docs/core_catalog/bindings/document.lm2#L91846)

  **Форма вызова [`ncmpi_mget_varm_uchar`](../../docs/core_catalog/bindings/document.lm2#L91846):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mget_varm_uchar(input_ncid input_num input_varids input_starts input_counts input_strides input_imaps input_bufs)
  ```

  Источник: [pnetcdf.h.in:4463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-4463) · [LMX adapter: document.lm2:91824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-91824) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_d8defc551e6ef64b).

  <a id="reading-method-capi_d8defc551e6ef64b"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mget_varm_uchar_all`](../../docs/core_catalog/bindings/document.lm2#L91865)

  **Форма вызова [`ncmpi_mget_varm_uchar_all`](../../docs/core_catalog/bindings/document.lm2#L91865):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mget_varm_uchar_all(input_ncid input_num input_varids input_starts input_counts input_strides input_imaps input_bufs)
  ```

  Источник: [pnetcdf.h.in:4468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-4468) · [LMX adapter: document.lm2:91824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-91824) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_88efedb0d178c232).

  <a id="reading-method-capi_88efedb0d178c232"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mget_varm_uint`](../../docs/core_catalog/bindings/document.lm2#L90442)

  **Форма вызова [`ncmpi_mget_varm_uint`](../../docs/core_catalog/bindings/document.lm2#L90442):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mget_varm_uint(input_ncid input_num input_varids input_starts input_counts input_strides input_imaps input_bufs)
  ```

  Источник: [pnetcdf.h.in:4507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-4507) · [LMX adapter: document.lm2:90420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-90420) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_5e44019d61320113).

  <a id="reading-method-capi_5e44019d61320113"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mget_varm_uint_all`](../../docs/core_catalog/bindings/document.lm2#L90461)

  **Форма вызова [`ncmpi_mget_varm_uint_all`](../../docs/core_catalog/bindings/document.lm2#L90461):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mget_varm_uint_all(input_ncid input_num input_varids input_starts input_counts input_strides input_imaps input_bufs)
  ```

  Источник: [pnetcdf.h.in:4512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-4512) · [LMX adapter: document.lm2:90420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-90420) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_053eef216e765421).

  <a id="reading-method-capi_053eef216e765421"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mget_varm_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L91506)

  **Форма вызова [`ncmpi_mget_varm_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L91506):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mget_varm_ulonglong(input_ncid input_num input_varids input_starts input_counts input_strides input_imaps input_bufs)
  ```

  Источник: [pnetcdf.h.in:4562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-4562) · [LMX adapter: document.lm2:91484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-91484) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_5fdfb78fe3ea40c7).

  <a id="reading-method-capi_5fdfb78fe3ea40c7"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mget_varm_ulonglong_all`](../../docs/core_catalog/bindings/document.lm2#L91525)

  **Форма вызова [`ncmpi_mget_varm_ulonglong_all`](../../docs/core_catalog/bindings/document.lm2#L91525):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mget_varm_ulonglong_all(input_ncid input_num input_varids input_starts input_counts input_strides input_imaps input_bufs)
  ```

  Источник: [pnetcdf.h.in:4567](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-4567) · [LMX adapter: document.lm2:91484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-91484) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_1ddb8055c78595f8).

  <a id="reading-method-capi_1ddb8055c78595f8"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mget_varm_ushort`](../../docs/core_catalog/bindings/document.lm2#L91672)

  **Форма вызова [`ncmpi_mget_varm_ushort`](../../docs/core_catalog/bindings/document.lm2#L91672):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mget_varm_ushort(input_ncid input_num input_varids input_starts input_counts input_strides input_imaps input_bufs)
  ```

  Источник: [pnetcdf.h.in:4485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-4485) · [LMX adapter: document.lm2:91650](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-91650) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_b2b7c2c11da6079c).

  <a id="reading-method-capi_b2b7c2c11da6079c"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mget_varm_ushort_all`](../../docs/core_catalog/bindings/document.lm2#L91691)

  **Форма вызова [`ncmpi_mget_varm_ushort_all`](../../docs/core_catalog/bindings/document.lm2#L91691):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mget_varm_ushort_all(input_ncid input_num input_varids input_starts input_counts input_strides input_imaps input_bufs)
  ```

  Источник: [pnetcdf.h.in:4490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-4490) · [LMX adapter: document.lm2:91650](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-91650) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_267cd02ee9c87e69).

  <a id="reading-method-capi_267cd02ee9c87e69"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mget_vars`](../../docs/core_catalog/bindings/document.lm2#L90967)

  **Форма вызова [`ncmpi_mget_vars`](../../docs/core_catalog/bindings/document.lm2#L90967):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mget_vars(input_ncid input_num input_varids input_starts input_counts input_strides input_bufs input_bufcounts input_datatypes)
  ```

  Источник: [pnetcdf.h.in:4310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-4310) · [LMX adapter: document.lm2:90942](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-90942) · [var_getput.m4:615](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L615)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_944afeafdae59c9c).

  <a id="reading-method-capi_944afeafdae59c9c"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mget_vars_all`](../../docs/core_catalog/bindings/document.lm2#L90987)

  **Форма вызова [`ncmpi_mget_vars_all`](../../docs/core_catalog/bindings/document.lm2#L90987):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mget_vars_all(input_ncid input_num input_varids input_starts input_counts input_strides input_bufs input_bufcounts input_datatypes)
  ```

  Источник: [pnetcdf.h.in:4315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-4315) · [LMX adapter: document.lm2:90942](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-90942) · [var_getput.m4:615](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L615)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_306dab8d9b0123f2).

  <a id="reading-method-capi_306dab8d9b0123f2"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mget_vars_double`](../../docs/core_catalog/bindings/document.lm2#L91345)

  **Форма вызова [`ncmpi_mget_vars_double`](../../docs/core_catalog/bindings/document.lm2#L91345):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mget_vars_double(input_ncid input_num input_varids input_starts input_counts input_strides input_bufs)
  ```

  Источник: [pnetcdf.h.in:4402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-4402) · [LMX adapter: document.lm2:91326](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-91326) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_545c7d6a36a48b7d).

  <a id="reading-method-capi_545c7d6a36a48b7d"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mget_vars_double_all`](../../docs/core_catalog/bindings/document.lm2#L91361)

  **Форма вызова [`ncmpi_mget_vars_double_all`](../../docs/core_catalog/bindings/document.lm2#L91361):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mget_vars_double_all(input_ncid input_num input_varids input_starts input_counts input_strides input_bufs)
  ```

  Источник: [pnetcdf.h.in:4406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-4406) · [LMX adapter: document.lm2:91326](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-91326) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_c2c7806bfcbd54aa).

  <a id="reading-method-capi_c2c7806bfcbd54aa"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mget_vars_float`](../../docs/core_catalog/bindings/document.lm2#L90485)

  **Форма вызова [`ncmpi_mget_vars_float`](../../docs/core_catalog/bindings/document.lm2#L90485):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mget_vars_float(input_ncid input_num input_varids input_starts input_counts input_strides input_bufs)
  ```

  Источник: [pnetcdf.h.in:4393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-4393) · [LMX adapter: document.lm2:90466](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-90466) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_bcee465ea230fc2d).

  <a id="reading-method-capi_bcee465ea230fc2d"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mget_vars_float_all`](../../docs/core_catalog/bindings/document.lm2#L90501)

  **Форма вызова [`ncmpi_mget_vars_float_all`](../../docs/core_catalog/bindings/document.lm2#L90501):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mget_vars_float_all(input_ncid input_num input_varids input_starts input_counts input_strides input_bufs)
  ```

  Источник: [pnetcdf.h.in:4397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-4397) · [LMX adapter: document.lm2:90466](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-90466) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_29db225d60468164).

  <a id="reading-method-capi_29db225d60468164"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mget_vars_int`](../../docs/core_catalog/bindings/document.lm2#L90525)

  **Форма вызова [`ncmpi_mget_vars_int`](../../docs/core_catalog/bindings/document.lm2#L90525):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mget_vars_int(input_ncid input_num input_varids input_starts input_counts input_strides input_bufs)
  ```

  Источник: [pnetcdf.h.in:4366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-4366) · [LMX adapter: document.lm2:90506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-90506) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_d7a28e7be8506d31).

  <a id="reading-method-capi_d7a28e7be8506d31"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mget_vars_int_all`](../../docs/core_catalog/bindings/document.lm2#L90541)

  **Форма вызова [`ncmpi_mget_vars_int_all`](../../docs/core_catalog/bindings/document.lm2#L90541):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mget_vars_int_all(input_ncid input_num input_varids input_starts input_counts input_strides input_bufs)
  ```

  Источник: [pnetcdf.h.in:4370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-4370) · [LMX adapter: document.lm2:90506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-90506) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_414f901af622015e).

  <a id="reading-method-capi_414f901af622015e"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mget_vars_long`](../../docs/core_catalog/bindings/document.lm2#L90921)

  **Форма вызова [`ncmpi_mget_vars_long`](../../docs/core_catalog/bindings/document.lm2#L90921):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mget_vars_long(input_ncid input_num input_varids input_starts input_counts input_strides input_bufs)
  ```

  Источник: [pnetcdf.h.in:4384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-4384) · [LMX adapter: document.lm2:90902](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-90902) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_6fbbb43aa01f55c6).

  <a id="reading-method-capi_6fbbb43aa01f55c6"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mget_vars_long_all`](../../docs/core_catalog/bindings/document.lm2#L90937)

  **Форма вызова [`ncmpi_mget_vars_long_all`](../../docs/core_catalog/bindings/document.lm2#L90937):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mget_vars_long_all(input_ncid input_num input_varids input_starts input_counts input_strides input_bufs)
  ```

  Источник: [pnetcdf.h.in:4388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-4388) · [LMX adapter: document.lm2:90902](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-90902) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_948a6164163b0422).

  <a id="reading-method-capi_948a6164163b0422"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mget_vars_longlong`](../../docs/core_catalog/bindings/document.lm2#L92267)

  **Форма вызова [`ncmpi_mget_vars_longlong`](../../docs/core_catalog/bindings/document.lm2#L92267):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mget_vars_longlong(input_ncid input_num input_varids input_starts input_counts input_strides input_bufs)
  ```

  Источник: [pnetcdf.h.in:4411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-4411) · [LMX adapter: document.lm2:92248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-92248) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_e41a3f6dd21f3e4c).

  <a id="reading-method-capi_e41a3f6dd21f3e4c"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mget_vars_longlong_all`](../../docs/core_catalog/bindings/document.lm2#L92283)

  **Форма вызова [`ncmpi_mget_vars_longlong_all`](../../docs/core_catalog/bindings/document.lm2#L92283):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mget_vars_longlong_all(input_ncid input_num input_varids input_starts input_counts input_strides input_bufs)
  ```

  Источник: [pnetcdf.h.in:4415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-4415) · [LMX adapter: document.lm2:92248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-92248) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_a64232fa66ebd4f2).

  <a id="reading-method-capi_a64232fa66ebd4f2"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mget_vars_schar`](../../docs/core_catalog/bindings/document.lm2#L90002)

  **Форма вызова [`ncmpi_mget_vars_schar`](../../docs/core_catalog/bindings/document.lm2#L90002):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mget_vars_schar(input_ncid input_num input_varids input_starts input_counts input_strides input_bufs)
  ```

  Источник: [pnetcdf.h.in:4330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-4330) · [LMX adapter: document.lm2:89982](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-89982) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_3a6a373f1920612b).

  <a id="reading-method-capi_3a6a373f1920612b"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mget_vars_schar_all`](../../docs/core_catalog/bindings/document.lm2#L90019)

  **Форма вызова [`ncmpi_mget_vars_schar_all`](../../docs/core_catalog/bindings/document.lm2#L90019):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mget_vars_schar_all(input_ncid input_num input_varids input_starts input_counts input_strides input_bufs)
  ```

  Источник: [pnetcdf.h.in:4334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-4334) · [LMX adapter: document.lm2:89982](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-89982) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_9f64f71f568d10ce).

  <a id="reading-method-capi_9f64f71f568d10ce"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mget_vars_short`](../../docs/core_catalog/bindings/document.lm2#L92513)

  **Форма вызова [`ncmpi_mget_vars_short`](../../docs/core_catalog/bindings/document.lm2#L92513):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mget_vars_short(input_ncid input_num input_varids input_starts input_counts input_strides input_bufs)
  ```

  Источник: [pnetcdf.h.in:4348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-4348) · [LMX adapter: document.lm2:92494](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-92494) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_e5dc4c9e90d13582).

  <a id="reading-method-capi_e5dc4c9e90d13582"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mget_vars_short_all`](../../docs/core_catalog/bindings/document.lm2#L92529)

  **Форма вызова [`ncmpi_mget_vars_short_all`](../../docs/core_catalog/bindings/document.lm2#L92529):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mget_vars_short_all(input_ncid input_num input_varids input_starts input_counts input_strides input_bufs)
  ```

  Источник: [pnetcdf.h.in:4352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-4352) · [LMX adapter: document.lm2:92494](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-92494) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_921b6f246b3b97ee).

  <a id="reading-method-capi_921b6f246b3b97ee"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mget_vars_text`](../../docs/core_catalog/bindings/document.lm2#L91177)

  **Форма вызова [`ncmpi_mget_vars_text`](../../docs/core_catalog/bindings/document.lm2#L91177):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mget_vars_text(input_ncid input_num input_varids input_starts input_counts input_strides input_bufs)
  ```

  Источник: [pnetcdf.h.in:4321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-4321) · [LMX adapter: document.lm2:91158](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-91158) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_738de9567645de5b).

  <a id="reading-method-capi_738de9567645de5b"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mget_vars_text_all`](../../docs/core_catalog/bindings/document.lm2#L91193)

  **Форма вызова [`ncmpi_mget_vars_text_all`](../../docs/core_catalog/bindings/document.lm2#L91193):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mget_vars_text_all(input_ncid input_num input_varids input_starts input_counts input_strides input_bufs)
  ```

  Источник: [pnetcdf.h.in:4325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-4325) · [LMX adapter: document.lm2:91158](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-91158) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_c835c11486e90ce3).

  <a id="reading-method-capi_c835c11486e90ce3"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mget_vars_uchar`](../../docs/core_catalog/bindings/document.lm2#L90844)

  **Форма вызова [`ncmpi_mget_vars_uchar`](../../docs/core_catalog/bindings/document.lm2#L90844):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mget_vars_uchar(input_ncid input_num input_varids input_starts input_counts input_strides input_bufs)
  ```

  Источник: [pnetcdf.h.in:4339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-4339) · [LMX adapter: document.lm2:90824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-90824) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_136bc6713cdd6ad5).

  <a id="reading-method-capi_136bc6713cdd6ad5"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mget_vars_uchar_all`](../../docs/core_catalog/bindings/document.lm2#L90861)

  **Форма вызова [`ncmpi_mget_vars_uchar_all`](../../docs/core_catalog/bindings/document.lm2#L90861):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mget_vars_uchar_all(input_ncid input_num input_varids input_starts input_counts input_strides input_bufs)
  ```

  Источник: [pnetcdf.h.in:4343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-4343) · [LMX adapter: document.lm2:90824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-90824) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_640a2d414aa9b37f).

  <a id="reading-method-capi_640a2d414aa9b37f"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mget_vars_uint`](../../docs/core_catalog/bindings/document.lm2#L90758)

  **Форма вызова [`ncmpi_mget_vars_uint`](../../docs/core_catalog/bindings/document.lm2#L90758):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mget_vars_uint(input_ncid input_num input_varids input_starts input_counts input_strides input_bufs)
  ```

  Источник: [pnetcdf.h.in:4375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-4375) · [LMX adapter: document.lm2:90738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-90738) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_efc0da105dfed368).

  <a id="reading-method-capi_efc0da105dfed368"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mget_vars_uint_all`](../../docs/core_catalog/bindings/document.lm2#L90775)

  **Форма вызова [`ncmpi_mget_vars_uint_all`](../../docs/core_catalog/bindings/document.lm2#L90775):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mget_vars_uint_all(input_ncid input_num input_varids input_starts input_counts input_strides input_bufs)
  ```

  Источник: [pnetcdf.h.in:4379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-4379) · [LMX adapter: document.lm2:90738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-90738) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_9d3fa485acacfb33).

  <a id="reading-method-capi_9d3fa485acacfb33"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mget_vars_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L89582)

  **Форма вызова [`ncmpi_mget_vars_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L89582):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mget_vars_ulonglong(input_ncid input_num input_varids input_starts input_counts input_strides input_bufs)
  ```

  Источник: [pnetcdf.h.in:4420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-4420) · [LMX adapter: document.lm2:89562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-89562) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_b16e9edfe9bce51a).

  <a id="reading-method-capi_b16e9edfe9bce51a"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mget_vars_ulonglong_all`](../../docs/core_catalog/bindings/document.lm2#L89599)

  **Форма вызова [`ncmpi_mget_vars_ulonglong_all`](../../docs/core_catalog/bindings/document.lm2#L89599):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mget_vars_ulonglong_all(input_ncid input_num input_varids input_starts input_counts input_strides input_bufs)
  ```

  Источник: [pnetcdf.h.in:4424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-4424) · [LMX adapter: document.lm2:89562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-89562) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_c48f76fb1ed5be66).

  <a id="reading-method-capi_c48f76fb1ed5be66"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mget_vars_ushort`](../../docs/core_catalog/bindings/document.lm2#L91550)

  **Форма вызова [`ncmpi_mget_vars_ushort`](../../docs/core_catalog/bindings/document.lm2#L91550):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mget_vars_ushort(input_ncid input_num input_varids input_starts input_counts input_strides input_bufs)
  ```

  Источник: [pnetcdf.h.in:4357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-4357) · [LMX adapter: document.lm2:91530](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-91530) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_ebb0e1c2982d0d5e).

  <a id="reading-method-capi_ebb0e1c2982d0d5e"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mget_vars_ushort_all`](../../docs/core_catalog/bindings/document.lm2#L91567)

  **Форма вызова [`ncmpi_mget_vars_ushort_all`](../../docs/core_catalog/bindings/document.lm2#L91567):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mget_vars_ushort_all(input_ncid input_num input_varids input_starts input_counts input_strides input_bufs)
  ```

  Источник: [pnetcdf.h.in:4361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-4361) · [LMX adapter: document.lm2:91530](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-91530) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_3ce950494e08adf5).

  <a id="reading-method-capi_3ce950494e08adf5"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

### Блок с шагом по координатам

stride выбирает расстояние между соседними элементами по каждой оси файла.

| Аргументы | Назначение и использование |
| --- | --- |
| `ncid`, `varid` | Идентификатор файла/группы и, при работе с данными, переменной. Суффиксы in/out различают источник и назначение копирования. |
| `ip` | Назначение чтения: буфер одной переменной или массив буферов для нескольких переменных. Типизированный суффикс выбирает представление элементов в памяти. |
| `start`, `count` | Indexp/start выбирает начальные координаты от 0, count — число элементов по каждой оси. Varn использует num пар starts/counts, mget/mput — num переменных из varids. |
| `stride` | Stride задаёт шаг по координатам файла. Imap задаёт шаг между элементами по осям в памяти, в единицах элементов, а не байтов; массивы относятся к отдельным переменным. |
| `bufcount`, `buftype` | Обобщённый PnetCDF-интерфейс описывает память количеством и MPI datatype; filetype задаёт расположение данных в файле для vard. |
| `req` | Получает идентификатор неблокирующего запроса. Его передают wait/wait_all; используемый запросом буфер сохраняют до завершения. |

- [`document.netcdf\ncmpi_iget_vars`](../../docs/core_catalog/bindings/document.lm2#L86204)

  **Форма вызова [`ncmpi_iget_vars`](../../docs/core_catalog/bindings/document.lm2#L86204):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_iget_vars(input_ncid input_varid input_start input_count input_stride input_ip input_bufcount input_buftype input_req)
  ```

  Источник: [pnetcdf.h.in:2880](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2880) · [LMX adapter: document.lm2:86180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-86180) · [var_getput.m4:376](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L376)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_c37d02cf559dc440).

  <a id="reading-method-capi_c37d02cf559dc440"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_iget_vars_double`](../../docs/core_catalog/bindings/document.lm2#L86454)

  **Форма вызова [`ncmpi_iget_vars_double`](../../docs/core_catalog/bindings/document.lm2#L86454):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_iget_vars_double(input_ncid input_varid input_start input_count input_stride input_ip input_req)
  ```

  Источник: [pnetcdf.h.in:2910](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2910) · [LMX adapter: document.lm2:86436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-86436) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_ab341a0345c1a4ed).

  <a id="reading-method-capi_ab341a0345c1a4ed"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_iget_vars_float`](../../docs/core_catalog/bindings/document.lm2#L84566)

  **Форма вызова [`ncmpi_iget_vars_float`](../../docs/core_catalog/bindings/document.lm2#L84566):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_iget_vars_float(input_ncid input_varid input_start input_count input_stride input_ip input_req)
  ```

  Источник: [pnetcdf.h.in:2905](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2905) · [LMX adapter: document.lm2:84548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-84548) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_9a8c59c146dc779d).

  <a id="reading-method-capi_9a8c59c146dc779d"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_iget_vars_int`](../../docs/core_catalog/bindings/document.lm2#L87421)

  **Форма вызова [`ncmpi_iget_vars_int`](../../docs/core_catalog/bindings/document.lm2#L87421):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_iget_vars_int(input_ncid input_varid input_start input_count input_stride input_ip input_req)
  ```

  <a id="worked-capi_c2c26d62b9aad4e5"></a>
  **Пример на LMX · `ncmpi_iget_vars_int`**

  Проверим, успешно ли завершился вызов `ncmpi_iget_vars_int`.

  ```lm2
  int:
      status := document.netcdf\pnetcdf\ncmpi_iget_vars_int(ncid varid start count stride ip req)
      succeeded := status = 0
  ```

  При успехе получим 1. При ошибке исходный код остаётся в `status`, по нему можно уточнить причину.

  Источник: [pnetcdf.h.in:2900](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2900) · [LMX adapter: document.lm2:87404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-87404) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_c2c26d62b9aad4e5).

  <a id="reading-method-capi_c2c26d62b9aad4e5"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_iget_vars_long`](../../docs/core_catalog/bindings/document.lm2#L87014)

  **Форма вызова [`ncmpi_iget_vars_long`](../../docs/core_catalog/bindings/document.lm2#L87014):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_iget_vars_long(input_ncid input_varid input_start input_count input_stride input_ip input_req)
  ```

  Источник: [pnetcdf.h.in:3004](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-3004) · [LMX adapter: document.lm2:86996](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-86996) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_237f552d6a278b2f).

  <a id="reading-method-capi_237f552d6a278b2f"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_iget_vars_longlong`](../../docs/core_catalog/bindings/document.lm2#L86695)

  **Форма вызова [`ncmpi_iget_vars_longlong`](../../docs/core_catalog/bindings/document.lm2#L86695):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_iget_vars_longlong(input_ncid input_varid input_start input_count input_stride input_ip input_req)
  ```

  Источник: [pnetcdf.h.in:2915](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2915) · [LMX adapter: document.lm2:86677](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-86677) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_c8bf677cb9b6da8e).

  <a id="reading-method-capi_c8bf677cb9b6da8e"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_iget_vars_schar`](../../docs/core_catalog/bindings/document.lm2#L84656)

  **Форма вызова [`ncmpi_iget_vars_schar`](../../docs/core_catalog/bindings/document.lm2#L84656):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_iget_vars_schar(input_ncid input_varid input_start input_count input_stride input_ip input_req)
  ```

  Источник: [pnetcdf.h.in:2885](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2885) · [LMX adapter: document.lm2:84638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-84638) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_e198299646ef1298).

  <a id="reading-method-capi_e198299646ef1298"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_iget_vars_short`](../../docs/core_catalog/bindings/document.lm2#L85996)

  **Форма вызова [`ncmpi_iget_vars_short`](../../docs/core_catalog/bindings/document.lm2#L85996):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_iget_vars_short(input_ncid input_varid input_start input_count input_stride input_ip input_req)
  ```

  Источник: [pnetcdf.h.in:2895](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2895) · [LMX adapter: document.lm2:85978](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-85978) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_ff912790c8b1332c).

  <a id="reading-method-capi_ff912790c8b1332c"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_iget_vars_text`](../../docs/core_catalog/bindings/document.lm2#L86510)

  **Форма вызова [`ncmpi_iget_vars_text`](../../docs/core_catalog/bindings/document.lm2#L86510):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_iget_vars_text(input_ncid input_varid input_start input_count input_stride input_ip input_req)
  ```

  Источник: [pnetcdf.h.in:2890](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2890) · [LMX adapter: document.lm2:86492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-86492) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_c609df145901b24f).

  <a id="reading-method-capi_c609df145901b24f"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_iget_vars_uchar`](../../docs/core_catalog/bindings/document.lm2#L86389)

  **Форма вызова [`ncmpi_iget_vars_uchar`](../../docs/core_catalog/bindings/document.lm2#L86389):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_iget_vars_uchar(input_ncid input_varid input_start input_count input_stride input_ip input_req)
  ```

  Источник: [pnetcdf.h.in:2989](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2989) · [LMX adapter: document.lm2:86371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-86371) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_c21bdcc3a1993262).

  <a id="reading-method-capi_c21bdcc3a1993262"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_iget_vars_uint`](../../docs/core_catalog/bindings/document.lm2#L87178)

  **Форма вызова [`ncmpi_iget_vars_uint`](../../docs/core_catalog/bindings/document.lm2#L87178):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_iget_vars_uint(input_ncid input_varid input_start input_count input_stride input_ip input_req)
  ```

  Источник: [pnetcdf.h.in:2999](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2999) · [LMX adapter: document.lm2:87160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-87160) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_dffc16af6090ff58).

  <a id="reading-method-capi_dffc16af6090ff58"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_iget_vars_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L86874)

  **Форма вызова [`ncmpi_iget_vars_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L86874):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_iget_vars_ulonglong(input_ncid input_varid input_start input_count input_stride input_ip input_req)
  ```

  Источник: [pnetcdf.h.in:3009](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-3009) · [LMX adapter: document.lm2:86856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-86856) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_42139ed7a637a461).

  <a id="reading-method-capi_42139ed7a637a461"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_iget_vars_ushort`](../../docs/core_catalog/bindings/document.lm2#L87155)

  **Форма вызова [`ncmpi_iget_vars_ushort`](../../docs/core_catalog/bindings/document.lm2#L87155):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_iget_vars_ushort(input_ncid input_varid input_start input_count input_stride input_ip input_req)
  ```

  Источник: [pnetcdf.h.in:2994](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2994) · [LMX adapter: document.lm2:87137](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-87137) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_9fe172f6bae2fdf1).

  <a id="reading-method-capi_9fe172f6bae2fdf1"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

### Переменная длина, cache и интерфейсы форматов

| Аргументы | Назначение и использование |
| --- | --- |
| `ncid`, `varid` | Идентификатор файла/группы и, при работе с данными, переменной. Суффиксы in/out различают источник и назначение копирования. |
| `ip`, `datap` | Назначение чтения: буфер одной переменной или массив буферов для нескольких переменных. Типизированный суффикс выбирает представление элементов в памяти. |
| `startp`, `countp`, `indexp` | Indexp/start выбирает начальные координаты от 0, count — число элементов по каждой оси. Varn использует num пар starts/counts, mget/mput — num переменных из varids. |
| `stridep`, `imapp` | Stride задаёт шаг по координатам файла. Imap задаёт шаг между элементами по осям в памяти, в единицах элементов, а не байтов; массивы относятся к отдельным переменным. |

- [`document.netcdf\ncrecget`](../../docs/core_catalog/bindings/document.lm2#L75765)

  **Результат:** 0 — успех, -1 — ошибка.

  **Форма вызова [`ncrecget`](../../docs/core_catalog/bindings/document.lm2#L75765):**

  ```lm2
  document.netcdf\netcdf\ncrecget(input_ncid input_recnum input_datap)
  ```

  <a id="worked-capi_8c40be87d49f1d65"></a>
  **Пример на LMX · `ncrecget`**

  Проверим, успешно ли завершился вызов `ncrecget`.

  ```lm2
  int:
      status := document.netcdf\netcdf\ncrecget(ncid recnum datap), succeeded := status = 0
  ```

  При успехе получим 1. При ошибке исходный код остаётся в `status`, по нему можно уточнить причину.

  **Реализация C:** [dv2i.c:1723](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdv2i.c&lang=ru#line-1723)

  Источник: [dv2i.c:1706](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdv2i.c&lang=ru#line-1706) · [netcdf.h:2151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-2151) · [LMX adapter: document.lm2:75755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-75755)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_8c40be87d49f1d65).

  <a id="reading-method-capi_8c40be87d49f1d65"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncvarget`](../../docs/core_catalog/bindings/document.lm2#L72073)

  **Результат:** 0 для успеха или -1 для неудачи.

  **Форма вызова [`ncvarget`](../../docs/core_catalog/bindings/document.lm2#L72073):**

  ```lm2
  document.netcdf\netcdf\ncvarget(input_ncid input_varid input_startp input_countp input_ip)
  ```

  **Реализация C:** [dv2i.c:1082](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdv2i.c&lang=ru#line-1082)

  Источник: [dv2i.c:1066](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdv2i.c&lang=ru#line-1066) · [netcdf.h:2125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-2125) · [LMX adapter: document.lm2:72061](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-72061)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_105cb237ef9768d9).

  <a id="reading-method-capi_105cb237ef9768d9"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncvarget1`](../../docs/core_catalog/bindings/document.lm2#L72105)

  **Результат:** 0 для успеха или -1 для неудачи.

  **Форма вызова [`ncvarget1`](../../docs/core_catalog/bindings/document.lm2#L72105):**

  ```lm2
  document.netcdf\netcdf\ncvarget1(input_ncid input_varid input_indexp input_ip)
  ```

  **Реализация C:** [dv2i.c:1002](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdv2i.c&lang=ru#line-1002)

  Источник: [dv2i.c:987](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdv2i.c&lang=ru#line-987) · [netcdf.h:2118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-2118) · [LMX adapter: document.lm2:72094](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-72094)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_0c865f69cbc75cca).

  <a id="reading-method-capi_0c865f69cbc75cca"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncvargetg`](../../docs/core_catalog/bindings/document.lm2#L72003)

  **Результат:** 0 для успеха или -1 для неудачи.

  **Форма вызова [`ncvargetg`](../../docs/core_catalog/bindings/document.lm2#L72003):**

  ```lm2
  document.netcdf\netcdf\ncvargetg(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_ip)
  ```

  **Реализация C:** [dv2i.c:1304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdv2i.c&lang=ru#line-1304)

  Источник: [dv2i.c:1286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdv2i.c&lang=ru#line-1286) · [netcdf.h:2141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-2141) · [LMX adapter: document.lm2:71989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-71989)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_42ecfed0dd66b69f).

  <a id="reading-method-capi_42ecfed0dd66b69f"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncvargets`](../../docs/core_catalog/bindings/document.lm2#L72039)

  **Результат:** 0 для успеха или -1 для неудачи.

  **Форма вызова [`ncvargets`](../../docs/core_catalog/bindings/document.lm2#L72039):**

  ```lm2
  document.netcdf\netcdf\ncvargets(input_ncid input_varid input_startp input_countp input_stridep input_ip)
  ```

  **Реализация C:** [dv2i.c:1178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdv2i.c&lang=ru#line-1178)

  Источник: [dv2i.c:1161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdv2i.c&lang=ru#line-1161) · [netcdf.h:2133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-2133) · [LMX adapter: document.lm2:72026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-72026)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_8a87ec1117a76e56).

  <a id="reading-method-capi_8a87ec1117a76e56"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

[Все группы операторов](../operators.ru.md) · [Многомерные научные данные](document-netcdf.ru.md)
