# Запись переменных — 1

Запись переменных — библиотеки netCDF и PnetCDF.

[Все группы операторов](../operators.ru.md) · [Многомерные научные данные](document-netcdf.ru.md)

**Adapter** — метод LMX, который передаёт аргументы функции внешней библиотеки. Таблицы используют имена её параметров. [Имена полей LMX, вызов и результат adapter](../operators.ru.md#adapter-use).

Группа: `document.netcdf`.

| Библиотека | Справка | Adapters | Что делает |
| --- | --- | --- | --- |
| netCDF | [Справка](../../docs/core_catalog/bindings/scientific_formats_netcdf.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L69551) | Чтение и запись научных массивов, размерностей, переменных и метаданных. |
| PnetCDF | [Справка](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L78686) | Параллельный NetCDF предоставляет метаданные научных массивов и ввод-вывод через файловые дескрипторы с поддержкой MPI. |

<a id="purpose-write"></a>
## Запись переменных

Семейство выбирает область записи: var — вся переменная, var1 — элемент, vara — прямоугольный блок, vars — блок с шагом, varm — блок с заданным размещением в памяти. Тип источника задаётся выбранным вариантом.

### Несколько переменных или областей

varn задаёт несколько прямоугольных областей, vard использует описание MPI, а mget/mput обрабатывают несколько переменных.

| Аргументы | Назначение и использование |
| --- | --- |
| `ncid`, `varid` | Идентификатор файла/группы и, при работе с данными, переменной. Суффиксы in/out различают источник и назначение копирования. |
| `buf`, `op` | Источник записи: буфер значений или массив буферов. Типизированный вариант задаёт представление исходных элементов в памяти. |
| `num`, `starts`, `varids`, `counts` | Indexp/start выбирает начальные координаты от 0, count — число элементов по каждой оси. Varn использует num пар starts/counts, mget/mput — num переменных из varids. |
| `bufcounts`, `datatypes`, `bufcount`, `buftype` | Обобщённый PnetCDF-интерфейс описывает память количеством и MPI datatype; filetype задаёт расположение данных в файле для vard. |
| `req` | Получает идентификатор неблокирующего запроса. Его передают wait/wait_all; используемый запросом буфер сохраняют до завершения. |

- [`document.netcdf\ncmpi_bput_varn`](../../docs/core_catalog/bindings/document.lm2#L80457)

  Начало неблокируемого bput_varn{вид}

  **Форма вызова [`ncmpi_bput_varn`](../../docs/core_catalog/bindings/document.lm2#L80457):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_bput_varn(input_ncid input_varid input_num input_starts input_counts input_op input_bufcount input_buftype input_req)
  ```

  Источник: [pnetcdf.h.in:3401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-3401) · [LMX adapter: document.lm2:80433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-80433) · [pnetcdf.h.in:3404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-3404) · [LMX adapter: document.lm2:80433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-80433)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_d489a3f3f8bb477c).

  <a id="reading-method-capi_d489a3f3f8bb477c"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_bput_varn_double`](../../docs/core_catalog/bindings/document.lm2#L80378)

  **Форма вызова [`ncmpi_bput_varn_double`](../../docs/core_catalog/bindings/document.lm2#L80378):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_bput_varn_double(input_ncid input_varid input_num input_starts input_counts input_op input_req)
  ```

  Источник: [pnetcdf.h.in:3434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-3434) · [LMX adapter: document.lm2:80361](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-80361) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_9c086d2c4d853405).

  <a id="reading-method-capi_9c086d2c4d853405"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_bput_varn_float`](../../docs/core_catalog/bindings/document.lm2#L80843)

  **Форма вызова [`ncmpi_bput_varn_float`](../../docs/core_catalog/bindings/document.lm2#L80843):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_bput_varn_float(input_ncid input_varid input_num input_starts input_counts input_op input_req)
  ```

  Источник: [pnetcdf.h.in:3429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-3429) · [LMX adapter: document.lm2:80826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-80826) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_c014020c2c7620ec).

  <a id="reading-method-capi_c014020c2c7620ec"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_bput_varn_int`](../../docs/core_catalog/bindings/document.lm2#L80575)

  **Форма вызова [`ncmpi_bput_varn_int`](../../docs/core_catalog/bindings/document.lm2#L80575):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_bput_varn_int(input_ncid input_varid input_num input_starts input_counts input_op input_req)
  ```

  Источник: [pnetcdf.h.in:3424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-3424) · [LMX adapter: document.lm2:80558](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-80558) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_d905af63014756ee).

  <a id="reading-method-capi_d905af63014756ee"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_bput_varn_long`](../../docs/core_catalog/bindings/document.lm2#L80685)

  **Форма вызова [`ncmpi_bput_varn_long`](../../docs/core_catalog/bindings/document.lm2#L80685):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_bput_varn_long(input_ncid input_varid input_num input_starts input_counts input_op input_req)
  ```

  Источник: [pnetcdf.h.in:3463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-3463) · [LMX adapter: document.lm2:80668](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-80668) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_7fe2a42d4c487279).

  <a id="reading-method-capi_7fe2a42d4c487279"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_bput_varn_longlong`](../../docs/core_catalog/bindings/document.lm2#L80807)

  **Форма вызова [`ncmpi_bput_varn_longlong`](../../docs/core_catalog/bindings/document.lm2#L80807):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_bput_varn_longlong(input_ncid input_varid input_num input_starts input_counts input_op input_req)
  ```

  Источник: [pnetcdf.h.in:3439](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-3439) · [LMX adapter: document.lm2:80790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-80790) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_64f453586dacbf43).

  <a id="reading-method-capi_64f453586dacbf43"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_bput_varn_schar`](../../docs/core_catalog/bindings/document.lm2#L80649)

  **Форма вызова [`ncmpi_bput_varn_schar`](../../docs/core_catalog/bindings/document.lm2#L80649):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_bput_varn_schar(input_ncid input_varid input_num input_starts input_counts input_op input_req)
  ```

  Источник: [pnetcdf.h.in:3414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-3414) · [LMX adapter: document.lm2:80632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-80632) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_7ae2e392406aeed1).

  <a id="reading-method-capi_7ae2e392406aeed1"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_bput_varn_short`](../../docs/core_catalog/bindings/document.lm2#L80342)

  **Форма вызова [`ncmpi_bput_varn_short`](../../docs/core_catalog/bindings/document.lm2#L80342):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_bput_varn_short(input_ncid input_varid input_num input_starts input_counts input_op input_req)
  ```

  Источник: [pnetcdf.h.in:3419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-3419) · [LMX adapter: document.lm2:80325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-80325) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_5a54203c205d7000).

  <a id="reading-method-capi_5a54203c205d7000"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_bput_varn_text`](../../docs/core_catalog/bindings/document.lm2#L80414)

  **Форма вызова [`ncmpi_bput_varn_text`](../../docs/core_catalog/bindings/document.lm2#L80414):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_bput_varn_text(input_ncid input_varid input_num input_starts input_counts input_op input_req)
  ```

  Источник: [pnetcdf.h.in:3409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-3409) · [LMX adapter: document.lm2:80397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-80397) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_c4ae8332206fcd2d).

  <a id="reading-method-capi_c4ae8332206fcd2d"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_bput_varn_uchar`](../../docs/core_catalog/bindings/document.lm2#L80612)

  type пропуска: uchar, ubyte, ushort, uint, long, ulonglong string.

  **Форма вызова [`ncmpi_bput_varn_uchar`](../../docs/core_catalog/bindings/document.lm2#L80612):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_bput_varn_uchar(input_ncid input_varid input_num input_starts input_counts input_op input_req)
  ```

  Источник: [pnetcdf.h.in:3445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-3445) · [LMX adapter: document.lm2:80594](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-80594) · [pnetcdf.h.in:3448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-3448) · [LMX adapter: document.lm2:80594](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-80594)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_81893032d9402dcc).

  <a id="reading-method-capi_81893032d9402dcc"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_bput_varn_uint`](../../docs/core_catalog/bindings/document.lm2#L80743)

  **Форма вызова [`ncmpi_bput_varn_uint`](../../docs/core_catalog/bindings/document.lm2#L80743):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_bput_varn_uint(input_ncid input_varid input_num input_starts input_counts input_op input_req)
  ```

  Источник: [pnetcdf.h.in:3458](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-3458) · [LMX adapter: document.lm2:80726](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-80726) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_783ce3aa1892fa46).

  <a id="reading-method-capi_783ce3aa1892fa46"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_bput_varn_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L81294)

  **Форма вызова [`ncmpi_bput_varn_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L81294):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_bput_varn_ulonglong(input_ncid input_varid input_num input_starts input_counts input_op input_req)
  ```

  Источник: [pnetcdf.h.in:3468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-3468) · [LMX adapter: document.lm2:81277](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-81277) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_aac5faca08c156a5).

  <a id="reading-method-capi_aac5faca08c156a5"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_bput_varn_ushort`](../../docs/core_catalog/bindings/document.lm2#L80539)

  **Форма вызова [`ncmpi_bput_varn_ushort`](../../docs/core_catalog/bindings/document.lm2#L80539):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_bput_varn_ushort(input_ncid input_varid input_num input_starts input_counts input_op input_req)
  ```

  Источник: [pnetcdf.h.in:3453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-3453) · [LMX adapter: document.lm2:80522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-80522) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_aa88babd117fec23).

  <a id="reading-method-capi_aa88babd117fec23"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_iput_varn`](../../docs/core_catalog/bindings/document.lm2#L80476)

  Начало неблокирующего {iput,iget}_varn{kind}

  **Форма вызова [`ncmpi_iput_varn`](../../docs/core_catalog/bindings/document.lm2#L80476):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_iput_varn(input_ncid input_varid input_num input_starts input_counts input_op input_bufcount input_buftype input_req)
  ```

  Источник: [pnetcdf.h.in:3255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-3255) · [LMX adapter: document.lm2:80433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-80433) · [pnetcdf.h.in:3258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-3258) · [LMX adapter: document.lm2:80433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-80433)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_ca23d5acce988e8c).

  <a id="reading-method-capi_ca23d5acce988e8c"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_iput_varn_double`](../../docs/core_catalog/bindings/document.lm2#L80392)

  **Форма вызова [`ncmpi_iput_varn_double`](../../docs/core_catalog/bindings/document.lm2#L80392):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_iput_varn_double(input_ncid input_varid input_num input_starts input_counts input_op input_req)
  ```

  Источник: [pnetcdf.h.in:3293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-3293) · [LMX adapter: document.lm2:80361](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-80361) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_c5ff7eac7031f2ba).

  <a id="reading-method-capi_c5ff7eac7031f2ba"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_iput_varn_float`](../../docs/core_catalog/bindings/document.lm2#L80857)

  **Форма вызова [`ncmpi_iput_varn_float`](../../docs/core_catalog/bindings/document.lm2#L80857):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_iput_varn_float(input_ncid input_varid input_num input_starts input_counts input_op input_req)
  ```

  Источник: [pnetcdf.h.in:3288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-3288) · [LMX adapter: document.lm2:80826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-80826) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_d8d9a6a710a8cc91).

  <a id="reading-method-capi_d8d9a6a710a8cc91"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_iput_varn_int`](../../docs/core_catalog/bindings/document.lm2#L80589)

  **Форма вызова [`ncmpi_iput_varn_int`](../../docs/core_catalog/bindings/document.lm2#L80589):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_iput_varn_int(input_ncid input_varid input_num input_starts input_counts input_op input_req)
  ```

  Источник: [pnetcdf.h.in:3283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-3283) · [LMX adapter: document.lm2:80558](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-80558) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_1c150a1c02d3125e).

  <a id="reading-method-capi_1c150a1c02d3125e"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_iput_varn_long`](../../docs/core_catalog/bindings/document.lm2#L80699)

  **Форма вызова [`ncmpi_iput_varn_long`](../../docs/core_catalog/bindings/document.lm2#L80699):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_iput_varn_long(input_ncid input_varid input_num input_starts input_counts input_op input_req)
  ```

  Источник: [pnetcdf.h.in:3322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-3322) · [LMX adapter: document.lm2:80668](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-80668) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_0771494c9081926b).

  <a id="reading-method-capi_0771494c9081926b"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_iput_varn_longlong`](../../docs/core_catalog/bindings/document.lm2#L80821)

  **Форма вызова [`ncmpi_iput_varn_longlong`](../../docs/core_catalog/bindings/document.lm2#L80821):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_iput_varn_longlong(input_ncid input_varid input_num input_starts input_counts input_op input_req)
  ```

  Источник: [pnetcdf.h.in:3298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-3298) · [LMX adapter: document.lm2:80790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-80790) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_6b4c198ed06fb82d).

  <a id="reading-method-capi_6b4c198ed06fb82d"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_iput_varn_schar`](../../docs/core_catalog/bindings/document.lm2#L80663)

  **Форма вызова [`ncmpi_iput_varn_schar`](../../docs/core_catalog/bindings/document.lm2#L80663):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_iput_varn_schar(input_ncid input_varid input_num input_starts input_counts input_op input_req)
  ```

  Источник: [pnetcdf.h.in:3273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-3273) · [LMX adapter: document.lm2:80632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-80632) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_db1d7acf14896c7d).

  <a id="reading-method-capi_db1d7acf14896c7d"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_iput_varn_short`](../../docs/core_catalog/bindings/document.lm2#L80356)

  **Форма вызова [`ncmpi_iput_varn_short`](../../docs/core_catalog/bindings/document.lm2#L80356):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_iput_varn_short(input_ncid input_varid input_num input_starts input_counts input_op input_req)
  ```

  Источник: [pnetcdf.h.in:3278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-3278) · [LMX adapter: document.lm2:80325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-80325) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_261a3a42a1b6b0d4).

  <a id="reading-method-capi_261a3a42a1b6b0d4"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_iput_varn_text`](../../docs/core_catalog/bindings/document.lm2#L80428)

  **Форма вызова [`ncmpi_iput_varn_text`](../../docs/core_catalog/bindings/document.lm2#L80428):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_iput_varn_text(input_ncid input_varid input_num input_starts input_counts input_op input_req)
  ```

  Источник: [pnetcdf.h.in:3268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-3268) · [LMX adapter: document.lm2:80397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-80397) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_44d0820f30926459).

  <a id="reading-method-capi_44d0820f30926459"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_iput_varn_uchar`](../../docs/core_catalog/bindings/document.lm2#L80627)

  type пропуска: uchar, ubyte, ushort, uint, long, ulonglong string.

  **Форма вызова [`ncmpi_iput_varn_uchar`](../../docs/core_catalog/bindings/document.lm2#L80627):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_iput_varn_uchar(input_ncid input_varid input_num input_starts input_counts input_op input_req)
  ```

  Источник: [pnetcdf.h.in:3304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-3304) · [LMX adapter: document.lm2:80594](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-80594) · [pnetcdf.h.in:3307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-3307) · [LMX adapter: document.lm2:80594](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-80594)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_58b33d86e362f18c).

  <a id="reading-method-capi_58b33d86e362f18c"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_iput_varn_uint`](../../docs/core_catalog/bindings/document.lm2#L80757)

  **Форма вызова [`ncmpi_iput_varn_uint`](../../docs/core_catalog/bindings/document.lm2#L80757):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_iput_varn_uint(input_ncid input_varid input_num input_starts input_counts input_op input_req)
  ```

  Источник: [pnetcdf.h.in:3317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-3317) · [LMX adapter: document.lm2:80726](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-80726) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_47818c2057219698).

  <a id="reading-method-capi_47818c2057219698"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_iput_varn_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L81308)

  **Форма вызова [`ncmpi_iput_varn_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L81308):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_iput_varn_ulonglong(input_ncid input_varid input_num input_starts input_counts input_op input_req)
  ```

  Источник: [pnetcdf.h.in:3327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-3327) · [LMX adapter: document.lm2:81277](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-81277) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_b8991e283b28fad1).

  <a id="reading-method-capi_b8991e283b28fad1"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_iput_varn_ushort`](../../docs/core_catalog/bindings/document.lm2#L80553)

  **Форма вызова [`ncmpi_iput_varn_ushort`](../../docs/core_catalog/bindings/document.lm2#L80553):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_iput_varn_ushort(input_ncid input_varid input_num input_starts input_counts input_op input_req)
  ```

  Источник: [pnetcdf.h.in:3312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-3312) · [LMX adapter: document.lm2:80522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-80522) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_620b7342745f272d).

  <a id="reading-method-capi_620b7342745f272d"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mput_var`](../../docs/core_catalog/bindings/document.lm2#L93581)

  пропустить все API mput/mget, поскольку Фортран не может обрабатывать array buffer

  **Форма вызова [`ncmpi_mput_var`](../../docs/core_catalog/bindings/document.lm2#L93581):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mput_var(input_ncid input_num input_varids input_buf input_bufcounts input_datatypes)
  ```

  Источник: [pnetcdf.h.in:3479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-3479) · [LMX adapter: document.lm2:93562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-93562) · [pnetcdf.h.in:3482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-3482) · [LMX adapter: document.lm2:93562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-93562)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_5bd5328a709ce3f8).

  <a id="reading-method-capi_5bd5328a709ce3f8"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mput_var1`](../../docs/core_catalog/bindings/document.lm2#L93131)

  **Форма вызова [`ncmpi_mput_var1`](../../docs/core_catalog/bindings/document.lm2#L93131):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mput_var1(input_ncid input_num input_varids input_starts input_buf input_bufcounts input_datatypes)
  ```

  Источник: [pnetcdf.h.in:3553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-3553) · [LMX adapter: document.lm2:93110](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-93110) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_b1ec5bb6578e2102).

  <a id="reading-method-capi_b1ec5bb6578e2102"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mput_var1_all`](../../docs/core_catalog/bindings/document.lm2#L93147)

  **Форма вызова [`ncmpi_mput_var1_all`](../../docs/core_catalog/bindings/document.lm2#L93147):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mput_var1_all(input_ncid input_num input_varids input_starts input_buf input_bufcounts input_datatypes)
  ```

  Источник: [pnetcdf.h.in:3557](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-3557) · [LMX adapter: document.lm2:93110](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-93110) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_29039778508dcdce).

  <a id="reading-method-capi_29039778508dcdce"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mput_var1_double`](../../docs/core_catalog/bindings/document.lm2#L89143)

  **Форма вызова [`ncmpi_mput_var1_double`](../../docs/core_catalog/bindings/document.lm2#L89143):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mput_var1_double(input_ncid input_num input_varids input_starts input_buf)
  ```

  Источник: [pnetcdf.h.in:3625](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-3625) · [LMX adapter: document.lm2:89128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-89128) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_6ccc3eac32ec02a1).

  <a id="reading-method-capi_6ccc3eac32ec02a1"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mput_var1_double_all`](../../docs/core_catalog/bindings/document.lm2#L89155)

  **Форма вызова [`ncmpi_mput_var1_double_all`](../../docs/core_catalog/bindings/document.lm2#L89155):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mput_var1_double_all(input_ncid input_num input_varids input_starts input_buf)
  ```

  Источник: [pnetcdf.h.in:3628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-3628) · [LMX adapter: document.lm2:89128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-89128) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_e29ecdca9278d953).

  <a id="reading-method-capi_e29ecdca9278d953"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mput_var1_float`](../../docs/core_catalog/bindings/document.lm2#L89207)

  **Форма вызова [`ncmpi_mput_var1_float`](../../docs/core_catalog/bindings/document.lm2#L89207):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mput_var1_float(input_ncid input_num input_varids input_starts input_buf)
  ```

  Источник: [pnetcdf.h.in:3618](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-3618) · [LMX adapter: document.lm2:89192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-89192) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_047179a3394e4fa3).

  <a id="reading-method-capi_047179a3394e4fa3"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mput_var1_float_all`](../../docs/core_catalog/bindings/document.lm2#L89219)

  **Форма вызова [`ncmpi_mput_var1_float_all`](../../docs/core_catalog/bindings/document.lm2#L89219):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mput_var1_float_all(input_ncid input_num input_varids input_starts input_buf)
  ```

  Источник: [pnetcdf.h.in:3621](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-3621) · [LMX adapter: document.lm2:89192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-89192) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_d8b474916c3d9e47).

  <a id="reading-method-capi_d8b474916c3d9e47"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mput_var1_int`](../../docs/core_catalog/bindings/document.lm2#L89271)

  **Форма вызова [`ncmpi_mput_var1_int`](../../docs/core_catalog/bindings/document.lm2#L89271):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mput_var1_int(input_ncid input_num input_varids input_starts input_buf)
  ```

  Источник: [pnetcdf.h.in:3597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-3597) · [LMX adapter: document.lm2:89256](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-89256) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_d7812b94c1fe4c7d).

  <a id="reading-method-capi_d7812b94c1fe4c7d"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mput_var1_int_all`](../../docs/core_catalog/bindings/document.lm2#L89283)

  **Форма вызова [`ncmpi_mput_var1_int_all`](../../docs/core_catalog/bindings/document.lm2#L89283):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mput_var1_int_all(input_ncid input_num input_varids input_starts input_buf)
  ```

  Источник: [pnetcdf.h.in:3600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-3600) · [LMX adapter: document.lm2:89256](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-89256) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_5c78998e3a32efef).

  <a id="reading-method-capi_5c78998e3a32efef"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mput_var1_long`](../../docs/core_catalog/bindings/document.lm2#L89335)

  **Форма вызова [`ncmpi_mput_var1_long`](../../docs/core_catalog/bindings/document.lm2#L89335):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mput_var1_long(input_ncid input_num input_varids input_starts input_buf)
  ```

  Источник: [pnetcdf.h.in:3611](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-3611) · [LMX adapter: document.lm2:89320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-89320) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_2dca88be62e59e28).

  <a id="reading-method-capi_2dca88be62e59e28"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mput_var1_long_all`](../../docs/core_catalog/bindings/document.lm2#L89347)

  **Форма вызова [`ncmpi_mput_var1_long_all`](../../docs/core_catalog/bindings/document.lm2#L89347):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mput_var1_long_all(input_ncid input_num input_varids input_starts input_buf)
  ```

  Источник: [pnetcdf.h.in:3614](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-3614) · [LMX adapter: document.lm2:89320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-89320) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_3d214542fac561ae).

  <a id="reading-method-capi_3d214542fac561ae"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mput_var1_longlong`](../../docs/core_catalog/bindings/document.lm2#L89400)

  **Форма вызова [`ncmpi_mput_var1_longlong`](../../docs/core_catalog/bindings/document.lm2#L89400):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mput_var1_longlong(input_ncid input_num input_varids input_starts input_buf)
  ```

  Источник: [pnetcdf.h.in:3632](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-3632) · [LMX adapter: document.lm2:89384](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-89384) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_5fb26715c98c84ad).

  <a id="reading-method-capi_5fb26715c98c84ad"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mput_var1_longlong_all`](../../docs/core_catalog/bindings/document.lm2#L89413)

  **Форма вызова [`ncmpi_mput_var1_longlong_all`](../../docs/core_catalog/bindings/document.lm2#L89413):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mput_var1_longlong_all(input_ncid input_num input_varids input_starts input_buf)
  ```

  Источник: [pnetcdf.h.in:3635](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-3635) · [LMX adapter: document.lm2:89384](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-89384) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_b954087e6cec09b7).

  <a id="reading-method-capi_b954087e6cec09b7"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mput_var1_schar`](../../docs/core_catalog/bindings/document.lm2#L92714)

  **Форма вызова [`ncmpi_mput_var1_schar`](../../docs/core_catalog/bindings/document.lm2#L92714):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mput_var1_schar(input_ncid input_num input_varids input_starts input_buf)
  ```

  Источник: [pnetcdf.h.in:3569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-3569) · [LMX adapter: document.lm2:92698](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-92698) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_c49a2ae9e11f5988).

  <a id="reading-method-capi_c49a2ae9e11f5988"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mput_var1_schar_all`](../../docs/core_catalog/bindings/document.lm2#L92727)

  **Форма вызова [`ncmpi_mput_var1_schar_all`](../../docs/core_catalog/bindings/document.lm2#L92727):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mput_var1_schar_all(input_ncid input_num input_varids input_starts input_buf)
  ```

  Источник: [pnetcdf.h.in:3572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-3572) · [LMX adapter: document.lm2:92698](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-92698) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_d3cc024f1d24a0ba).

  <a id="reading-method-capi_d3cc024f1d24a0ba"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mput_var1_short`](../../docs/core_catalog/bindings/document.lm2#L92779)

  **Форма вызова [`ncmpi_mput_var1_short`](../../docs/core_catalog/bindings/document.lm2#L92779):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mput_var1_short(input_ncid input_num input_varids input_starts input_buf)
  ```

  Источник: [pnetcdf.h.in:3583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-3583) · [LMX adapter: document.lm2:92764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-92764) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_f4675bd1cae52378).

  <a id="reading-method-capi_f4675bd1cae52378"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mput_var1_short_all`](../../docs/core_catalog/bindings/document.lm2#L92791)

  **Форма вызова [`ncmpi_mput_var1_short_all`](../../docs/core_catalog/bindings/document.lm2#L92791):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mput_var1_short_all(input_ncid input_num input_varids input_starts input_buf)
  ```

  Источник: [pnetcdf.h.in:3586](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-3586) · [LMX adapter: document.lm2:92764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-92764) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_4ee7b4edc2cccbee).

  <a id="reading-method-capi_4ee7b4edc2cccbee"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mput_var1_text`](../../docs/core_catalog/bindings/document.lm2#L89079)

  **Форма вызова [`ncmpi_mput_var1_text`](../../docs/core_catalog/bindings/document.lm2#L89079):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mput_var1_text(input_ncid input_num input_varids input_starts input_buf)
  ```

  Источник: [pnetcdf.h.in:3562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-3562) · [LMX adapter: document.lm2:89064](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-89064) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_6121ce1624ebd00d).

  <a id="reading-method-capi_6121ce1624ebd00d"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mput_var1_text_all`](../../docs/core_catalog/bindings/document.lm2#L89091)

  **Форма вызова [`ncmpi_mput_var1_text_all`](../../docs/core_catalog/bindings/document.lm2#L89091):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mput_var1_text_all(input_ncid input_num input_varids input_starts input_buf)
  ```

  Источник: [pnetcdf.h.in:3565](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-3565) · [LMX adapter: document.lm2:89064](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-89064) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_4e87946d5949e3cb).

  <a id="reading-method-capi_4e87946d5949e3cb"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mput_var1_uchar`](../../docs/core_catalog/bindings/document.lm2#L92846)

  **Форма вызова [`ncmpi_mput_var1_uchar`](../../docs/core_catalog/bindings/document.lm2#L92846):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mput_var1_uchar(input_ncid input_num input_varids input_starts input_buf)
  ```

  Источник: [pnetcdf.h.in:3576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-3576) · [LMX adapter: document.lm2:92830](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-92830) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_5591b6a446a12a04).

  <a id="reading-method-capi_5591b6a446a12a04"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mput_var1_uchar_all`](../../docs/core_catalog/bindings/document.lm2#L92859)

  **Форма вызова [`ncmpi_mput_var1_uchar_all`](../../docs/core_catalog/bindings/document.lm2#L92859):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mput_var1_uchar_all(input_ncid input_num input_varids input_starts input_buf)
  ```

  Источник: [pnetcdf.h.in:3579](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-3579) · [LMX adapter: document.lm2:92830](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-92830) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_f5c63ff4258e41a8).

  <a id="reading-method-capi_f5c63ff4258e41a8"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mput_var1_uint`](../../docs/core_catalog/bindings/document.lm2#L92914)

  **Форма вызова [`ncmpi_mput_var1_uint`](../../docs/core_catalog/bindings/document.lm2#L92914):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mput_var1_uint(input_ncid input_num input_varids input_starts input_buf)
  ```

  Источник: [pnetcdf.h.in:3604](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-3604) · [LMX adapter: document.lm2:92898](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-92898) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_40c29cafc6ff46f1).

  <a id="reading-method-capi_40c29cafc6ff46f1"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mput_var1_uint_all`](../../docs/core_catalog/bindings/document.lm2#L92927)

  **Форма вызова [`ncmpi_mput_var1_uint_all`](../../docs/core_catalog/bindings/document.lm2#L92927):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mput_var1_uint_all(input_ncid input_num input_varids input_starts input_buf)
  ```

  Источник: [pnetcdf.h.in:3607](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-3607) · [LMX adapter: document.lm2:92898](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-92898) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_e97c9eb0a22e609b).

  <a id="reading-method-capi_e97c9eb0a22e609b"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mput_var1_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L92982)

  **Форма вызова [`ncmpi_mput_var1_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L92982):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mput_var1_ulonglong(input_ncid input_num input_varids input_starts input_buf)
  ```

  Источник: [pnetcdf.h.in:3639](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-3639) · [LMX adapter: document.lm2:92966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-92966) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_bb608f75ecf136f6).

  <a id="reading-method-capi_bb608f75ecf136f6"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mput_var1_ulonglong_all`](../../docs/core_catalog/bindings/document.lm2#L92995)

  **Форма вызова [`ncmpi_mput_var1_ulonglong_all`](../../docs/core_catalog/bindings/document.lm2#L92995):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mput_var1_ulonglong_all(input_ncid input_num input_varids input_starts input_buf)
  ```

  Источник: [pnetcdf.h.in:3642](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-3642) · [LMX adapter: document.lm2:92966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-92966) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_87e5622189b3f798).

  <a id="reading-method-capi_87e5622189b3f798"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mput_var1_ushort`](../../docs/core_catalog/bindings/document.lm2#L93050)

  **Форма вызова [`ncmpi_mput_var1_ushort`](../../docs/core_catalog/bindings/document.lm2#L93050):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mput_var1_ushort(input_ncid input_num input_varids input_starts input_buf)
  ```

  Источник: [pnetcdf.h.in:3590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-3590) · [LMX adapter: document.lm2:93034](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-93034) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_806b2f9e577744e6).

  <a id="reading-method-capi_806b2f9e577744e6"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mput_var1_ushort_all`](../../docs/core_catalog/bindings/document.lm2#L93063)

  **Форма вызова [`ncmpi_mput_var1_ushort_all`](../../docs/core_catalog/bindings/document.lm2#L93063):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mput_var1_ushort_all(input_ncid input_num input_varids input_starts input_buf)
  ```

  Источник: [pnetcdf.h.in:3593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-3593) · [LMX adapter: document.lm2:93034](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-93034) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_86f7aaf380ae2f42).

  <a id="reading-method-capi_86f7aaf380ae2f42"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mput_var_all`](../../docs/core_catalog/bindings/document.lm2#L93595)

  **Форма вызова [`ncmpi_mput_var_all`](../../docs/core_catalog/bindings/document.lm2#L93595):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mput_var_all(input_ncid input_num input_varids input_buf input_bufcounts input_datatypes)
  ```

  Источник: [pnetcdf.h.in:3486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-3486) · [LMX adapter: document.lm2:93562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-93562) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_be85d52947ce11f4).

  <a id="reading-method-capi_be85d52947ce11f4"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mput_var_double`](../../docs/core_catalog/bindings/document.lm2#L88784)

  **Форма вызова [`ncmpi_mput_var_double`](../../docs/core_catalog/bindings/document.lm2#L88784):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mput_var_double(input_ncid input_num input_varids input_buf)
  ```

  Источник: [pnetcdf.h.in:3536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-3536) · [LMX adapter: document.lm2:88772](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-88772) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_27a3fd26a13c4471).

  <a id="reading-method-capi_27a3fd26a13c4471"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mput_var_double_all`](../../docs/core_catalog/bindings/document.lm2#L88794)

  **Форма вызова [`ncmpi_mput_var_double_all`](../../docs/core_catalog/bindings/document.lm2#L88794):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mput_var_double_all(input_ncid input_num input_varids input_buf)
  ```

  Источник: [pnetcdf.h.in:3538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-3538) · [LMX adapter: document.lm2:88772](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-88772) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_56325266dff6a566).

  <a id="reading-method-capi_56325266dff6a566"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mput_var_float`](../../docs/core_catalog/bindings/document.lm2#L88838)

  **Форма вызова [`ncmpi_mput_var_float`](../../docs/core_catalog/bindings/document.lm2#L88838):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mput_var_float(input_ncid input_num input_varids input_buf)
  ```

  Источник: [pnetcdf.h.in:3531](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-3531) · [LMX adapter: document.lm2:88826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-88826) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_b427e7f9c9a6acf5).

  <a id="reading-method-capi_b427e7f9c9a6acf5"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mput_var_float_all`](../../docs/core_catalog/bindings/document.lm2#L88848)

  **Форма вызова [`ncmpi_mput_var_float_all`](../../docs/core_catalog/bindings/document.lm2#L88848):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mput_var_float_all(input_ncid input_num input_varids input_buf)
  ```

  Источник: [pnetcdf.h.in:3533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-3533) · [LMX adapter: document.lm2:88826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-88826) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_7d6de66e1037f8ca).

  <a id="reading-method-capi_7d6de66e1037f8ca"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mput_var_int`](../../docs/core_catalog/bindings/document.lm2#L88892)

  **Форма вызова [`ncmpi_mput_var_int`](../../docs/core_catalog/bindings/document.lm2#L88892):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mput_var_int(input_ncid input_num input_varids input_buf)
  ```

  <a id="worked-capi_a9191ae210bf2798"></a>
  **Пример на LMX · `ncmpi_mput_var_int`**

  Проверим, успешно ли завершился вызов `ncmpi_mput_var_int`.

  ```lm2
  int:
      status := document.netcdf\pnetcdf\ncmpi_mput_var_int(ncid num varids buf)
      succeeded := status = 0
  ```

  При успехе получим 1. При ошибке исходный код остаётся в `status`, по нему можно уточнить причину.

  Источник: [pnetcdf.h.in:3516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-3516) · [LMX adapter: document.lm2:88880](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-88880) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_a9191ae210bf2798).

  <a id="reading-method-capi_a9191ae210bf2798"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mput_var_int_all`](../../docs/core_catalog/bindings/document.lm2#L88902)

  **Форма вызова [`ncmpi_mput_var_int_all`](../../docs/core_catalog/bindings/document.lm2#L88902):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mput_var_int_all(input_ncid input_num input_varids input_buf)
  ```

  Источник: [pnetcdf.h.in:3518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-3518) · [LMX adapter: document.lm2:88880](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-88880) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_3881825fe64f4b7f).

  <a id="reading-method-capi_3881825fe64f4b7f"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mput_var_long`](../../docs/core_catalog/bindings/document.lm2#L88946)

  **Форма вызова [`ncmpi_mput_var_long`](../../docs/core_catalog/bindings/document.lm2#L88946):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mput_var_long(input_ncid input_num input_varids input_buf)
  ```

  Источник: [pnetcdf.h.in:3526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-3526) · [LMX adapter: document.lm2:88934](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-88934) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_ee9708e2c7aa0faf).

  <a id="reading-method-capi_ee9708e2c7aa0faf"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mput_var_long_all`](../../docs/core_catalog/bindings/document.lm2#L88956)

  **Форма вызова [`ncmpi_mput_var_long_all`](../../docs/core_catalog/bindings/document.lm2#L88956):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mput_var_long_all(input_ncid input_num input_varids input_buf)
  ```

  Источник: [pnetcdf.h.in:3528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-3528) · [LMX adapter: document.lm2:88934](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-88934) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_ab378e11f8fa7604).

  <a id="reading-method-capi_ab378e11f8fa7604"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mput_var_longlong`](../../docs/core_catalog/bindings/document.lm2#L89001)

  **Форма вызова [`ncmpi_mput_var_longlong`](../../docs/core_catalog/bindings/document.lm2#L89001):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mput_var_longlong(input_ncid input_num input_varids input_buf)
  ```

  Источник: [pnetcdf.h.in:3541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-3541) · [LMX adapter: document.lm2:88988](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-88988) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_0e1302ba884922d2).

  <a id="reading-method-capi_0e1302ba884922d2"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mput_var_longlong_all`](../../docs/core_catalog/bindings/document.lm2#L89012)

  **Форма вызова [`ncmpi_mput_var_longlong_all`](../../docs/core_catalog/bindings/document.lm2#L89012):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mput_var_longlong_all(input_ncid input_num input_varids input_buf)
  ```

  Источник: [pnetcdf.h.in:3543](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-3543) · [LMX adapter: document.lm2:88988](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-88988) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_0f99a1b1b54bb835).

  <a id="reading-method-capi_0f99a1b1b54bb835"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mput_var_schar`](../../docs/core_catalog/bindings/document.lm2#L93223)

  **Форма вызова [`ncmpi_mput_var_schar`](../../docs/core_catalog/bindings/document.lm2#L93223):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mput_var_schar(input_ncid input_num input_varids input_buf)
  ```

  Источник: [pnetcdf.h.in:3495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-3495) · [LMX adapter: document.lm2:93210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-93210) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_120135ff0240f097).

  <a id="reading-method-capi_120135ff0240f097"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mput_var_schar_all`](../../docs/core_catalog/bindings/document.lm2#L93234)

  **Форма вызова [`ncmpi_mput_var_schar_all`](../../docs/core_catalog/bindings/document.lm2#L93234):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mput_var_schar_all(input_ncid input_num input_varids input_buf)
  ```

  Источник: [pnetcdf.h.in:3497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-3497) · [LMX adapter: document.lm2:93210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-93210) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_5eca4c1663e70361).

  <a id="reading-method-capi_5eca4c1663e70361"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mput_var_short`](../../docs/core_catalog/bindings/document.lm2#L93278)

  **Форма вызова [`ncmpi_mput_var_short`](../../docs/core_catalog/bindings/document.lm2#L93278):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mput_var_short(input_ncid input_num input_varids input_buf)
  ```

  Источник: [pnetcdf.h.in:3505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-3505) · [LMX adapter: document.lm2:93266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-93266) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_cd5f09e65b682db5).

  <a id="reading-method-capi_cd5f09e65b682db5"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mput_var_short_all`](../../docs/core_catalog/bindings/document.lm2#L93288)

  **Форма вызова [`ncmpi_mput_var_short_all`](../../docs/core_catalog/bindings/document.lm2#L93288):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mput_var_short_all(input_ncid input_num input_varids input_buf)
  ```

  Источник: [pnetcdf.h.in:3507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-3507) · [LMX adapter: document.lm2:93266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-93266) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_ffafb57306d9ccbd).

  <a id="reading-method-capi_ffafb57306d9ccbd"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mput_var_text`](../../docs/core_catalog/bindings/document.lm2#L88730)

  **Форма вызова [`ncmpi_mput_var_text`](../../docs/core_catalog/bindings/document.lm2#L88730):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mput_var_text(input_ncid input_num input_varids input_buf)
  ```

  Источник: [pnetcdf.h.in:3490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-3490) · [LMX adapter: document.lm2:88718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-88718) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_ed513f3a1a9ddfc6).

  <a id="reading-method-capi_ed513f3a1a9ddfc6"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mput_var_text_all`](../../docs/core_catalog/bindings/document.lm2#L88740)

  **Форма вызова [`ncmpi_mput_var_text_all`](../../docs/core_catalog/bindings/document.lm2#L88740):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mput_var_text_all(input_ncid input_num input_varids input_buf)
  ```

  Источник: [pnetcdf.h.in:3492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-3492) · [LMX adapter: document.lm2:88718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-88718) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_a5df81223e49c69d).

  <a id="reading-method-capi_a5df81223e49c69d"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mput_var_uchar`](../../docs/core_catalog/bindings/document.lm2#L93335)

  **Форма вызова [`ncmpi_mput_var_uchar`](../../docs/core_catalog/bindings/document.lm2#L93335):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mput_var_uchar(input_ncid input_num input_varids input_buf)
  ```

  Источник: [pnetcdf.h.in:3500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-3500) · [LMX adapter: document.lm2:93322](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-93322) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_caefc7ebec2d866b).

  <a id="reading-method-capi_caefc7ebec2d866b"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mput_var_uchar_all`](../../docs/core_catalog/bindings/document.lm2#L93346)

  **Форма вызова [`ncmpi_mput_var_uchar_all`](../../docs/core_catalog/bindings/document.lm2#L93346):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mput_var_uchar_all(input_ncid input_num input_varids input_buf)
  ```

  Источник: [pnetcdf.h.in:3502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-3502) · [LMX adapter: document.lm2:93322](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-93322) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_67d3959dfe33c4f0).

  <a id="reading-method-capi_67d3959dfe33c4f0"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mput_var_uint`](../../docs/core_catalog/bindings/document.lm2#L93393)

  **Форма вызова [`ncmpi_mput_var_uint`](../../docs/core_catalog/bindings/document.lm2#L93393):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mput_var_uint(input_ncid input_num input_varids input_buf)
  ```

  Источник: [pnetcdf.h.in:3521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-3521) · [LMX adapter: document.lm2:93380](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-93380) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_dbe40954e08404f9).

  <a id="reading-method-capi_dbe40954e08404f9"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mput_var_uint_all`](../../docs/core_catalog/bindings/document.lm2#L93404)

  **Форма вызова [`ncmpi_mput_var_uint_all`](../../docs/core_catalog/bindings/document.lm2#L93404):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mput_var_uint_all(input_ncid input_num input_varids input_buf)
  ```

  Источник: [pnetcdf.h.in:3523](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-3523) · [LMX adapter: document.lm2:93380](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-93380) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_f4f9bf8f37cba5dd).

  <a id="reading-method-capi_f4f9bf8f37cba5dd"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mput_var_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L93451)

  **Форма вызова [`ncmpi_mput_var_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L93451):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mput_var_ulonglong(input_ncid input_num input_varids input_buf)
  ```

  Источник: [pnetcdf.h.in:3546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-3546) · [LMX adapter: document.lm2:93438](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-93438) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_3b194bb6756ac14e).

  <a id="reading-method-capi_3b194bb6756ac14e"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mput_var_ulonglong_all`](../../docs/core_catalog/bindings/document.lm2#L93462)

  **Форма вызова [`ncmpi_mput_var_ulonglong_all`](../../docs/core_catalog/bindings/document.lm2#L93462):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mput_var_ulonglong_all(input_ncid input_num input_varids input_buf)
  ```

  Источник: [pnetcdf.h.in:3549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-3549) · [LMX adapter: document.lm2:93438](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-93438) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_a71314a91d1af58e).

  <a id="reading-method-capi_a71314a91d1af58e"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mput_var_ushort`](../../docs/core_catalog/bindings/document.lm2#L93509)

  **Форма вызова [`ncmpi_mput_var_ushort`](../../docs/core_catalog/bindings/document.lm2#L93509):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mput_var_ushort(input_ncid input_num input_varids input_buf)
  ```

  Источник: [pnetcdf.h.in:3510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-3510) · [LMX adapter: document.lm2:93496](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-93496) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_c21d5057ee8891c5).

  <a id="reading-method-capi_c21d5057ee8891c5"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mput_var_ushort_all`](../../docs/core_catalog/bindings/document.lm2#L93520)

  **Форма вызова [`ncmpi_mput_var_ushort_all`](../../docs/core_catalog/bindings/document.lm2#L93520):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mput_var_ushort_all(input_ncid input_num input_varids input_buf)
  ```

  Источник: [pnetcdf.h.in:3512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-3512) · [LMX adapter: document.lm2:93496](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-93496) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_e2924ceb34ed2495).

  <a id="reading-method-capi_e2924ceb34ed2495"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mput_vara`](../../docs/core_catalog/bindings/document.lm2#L92061)

  **Форма вызова [`ncmpi_mput_vara`](../../docs/core_catalog/bindings/document.lm2#L92061):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mput_vara(input_ncid input_num input_varids input_starts input_counts input_buf input_bufcounts input_datatypes)
  ```

  Источник: [pnetcdf.h.in:3647](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-3647) · [LMX adapter: document.lm2:92038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-92038) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_7b5734aaf96e4c8b).

  <a id="reading-method-capi_7b5734aaf96e4c8b"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mput_vara_all`](../../docs/core_catalog/bindings/document.lm2#L92079)

  **Форма вызова [`ncmpi_mput_vara_all`](../../docs/core_catalog/bindings/document.lm2#L92079):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mput_vara_all(input_ncid input_num input_varids input_starts input_counts input_buf input_bufcounts input_datatypes)
  ```

  Источник: [pnetcdf.h.in:3651](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-3651) · [LMX adapter: document.lm2:92038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-92038) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_be8571905251b77b).

  <a id="reading-method-capi_be8571905251b77b"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mput_vara_double`](../../docs/core_catalog/bindings/document.lm2#L90647)

  **Форма вызова [`ncmpi_mput_vara_double`](../../docs/core_catalog/bindings/document.lm2#L90647):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mput_vara_double(input_ncid input_num input_varids input_starts input_counts input_buf)
  ```

  Источник: [pnetcdf.h.in:3737](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-3737) · [LMX adapter: document.lm2:90630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-90630) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_5ed373b6f62bd2d4).

  <a id="reading-method-capi_5ed373b6f62bd2d4"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mput_vara_double_all`](../../docs/core_catalog/bindings/document.lm2#L90661)

  **Форма вызова [`ncmpi_mput_vara_double_all`](../../docs/core_catalog/bindings/document.lm2#L90661):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mput_vara_double_all(input_ncid input_num input_varids input_starts input_counts input_buf)
  ```

  Источник: [pnetcdf.h.in:3741](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-3741) · [LMX adapter: document.lm2:90630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-90630) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_cc6f85240548d50e).

  <a id="reading-method-capi_cc6f85240548d50e"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mput_vara_float`](../../docs/core_catalog/bindings/document.lm2#L89665)

  **Форма вызова [`ncmpi_mput_vara_float`](../../docs/core_catalog/bindings/document.lm2#L89665):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mput_vara_float(input_ncid input_num input_varids input_starts input_counts input_buf)
  ```

  Источник: [pnetcdf.h.in:3728](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-3728) · [LMX adapter: document.lm2:89648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-89648) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_425357da1b815113).

  <a id="reading-method-capi_425357da1b815113"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mput_vara_float_all`](../../docs/core_catalog/bindings/document.lm2#L89679)

  **Форма вызова [`ncmpi_mput_vara_float_all`](../../docs/core_catalog/bindings/document.lm2#L89679):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mput_vara_float_all(input_ncid input_num input_varids input_starts input_counts input_buf)
  ```

  Источник: [pnetcdf.h.in:3732](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-3732) · [LMX adapter: document.lm2:89648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-89648) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_c97288c53a592b37).

  <a id="reading-method-capi_c97288c53a592b37"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mput_vara_int`](../../docs/core_catalog/bindings/document.lm2#L90683)

  **Форма вызова [`ncmpi_mput_vara_int`](../../docs/core_catalog/bindings/document.lm2#L90683):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mput_vara_int(input_ncid input_num input_varids input_starts input_counts input_buf)
  ```

  Источник: [pnetcdf.h.in:3701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-3701) · [LMX adapter: document.lm2:90666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-90666) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_022e27cad8f3e3a6).

  <a id="reading-method-capi_022e27cad8f3e3a6"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mput_vara_int_all`](../../docs/core_catalog/bindings/document.lm2#L90697)

  **Форма вызова [`ncmpi_mput_vara_int_all`](../../docs/core_catalog/bindings/document.lm2#L90697):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mput_vara_int_all(input_ncid input_num input_varids input_starts input_counts input_buf)
  ```

  Источник: [pnetcdf.h.in:3705](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-3705) · [LMX adapter: document.lm2:90666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-90666) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_2922e1089722c0e2).

  <a id="reading-method-capi_2922e1089722c0e2"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mput_vara_long`](../../docs/core_catalog/bindings/document.lm2#L91925)

  **Форма вызова [`ncmpi_mput_vara_long`](../../docs/core_catalog/bindings/document.lm2#L91925):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mput_vara_long(input_ncid input_num input_varids input_starts input_counts input_buf)
  ```

  Источник: [pnetcdf.h.in:3719](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-3719) · [LMX adapter: document.lm2:91908](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-91908) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_a96c78737da3d21c).

  <a id="reading-method-capi_a96c78737da3d21c"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mput_vara_long_all`](../../docs/core_catalog/bindings/document.lm2#L91939)

  **Форма вызова [`ncmpi_mput_vara_long_all`](../../docs/core_catalog/bindings/document.lm2#L91939):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mput_vara_long_all(input_ncid input_num input_varids input_starts input_counts input_buf)
  ```

  Источник: [pnetcdf.h.in:3723](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-3723) · [LMX adapter: document.lm2:91908](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-91908) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_56a2e72f2fdf3519).

  <a id="reading-method-capi_56a2e72f2fdf3519"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mput_vara_longlong`](../../docs/core_catalog/bindings/document.lm2#L89880)

  **Форма вызова [`ncmpi_mput_vara_longlong`](../../docs/core_catalog/bindings/document.lm2#L89880):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mput_vara_longlong(input_ncid input_num input_varids input_starts input_counts input_buf)
  ```

  Источник: [pnetcdf.h.in:3746](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-3746) · [LMX adapter: document.lm2:89862](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-89862) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_0a264825965e6993).

  <a id="reading-method-capi_0a264825965e6993"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mput_vara_longlong_all`](../../docs/core_catalog/bindings/document.lm2#L89895)

  **Форма вызова [`ncmpi_mput_vara_longlong_all`](../../docs/core_catalog/bindings/document.lm2#L89895):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mput_vara_longlong_all(input_ncid input_num input_varids input_starts input_counts input_buf)
  ```

  Источник: [pnetcdf.h.in:3750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-3750) · [LMX adapter: document.lm2:89862](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-89862) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_8237a09ce5972cf5).

  <a id="reading-method-capi_8237a09ce5972cf5"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_mput_vara_schar`](../../docs/core_catalog/bindings/document.lm2#L90042)

  **Форма вызова [`ncmpi_mput_vara_schar`](../../docs/core_catalog/bindings/document.lm2#L90042):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_mput_vara_schar(input_ncid input_num input_varids input_starts input_counts input_buf)
  ```

  Источник: [pnetcdf.h.in:3665](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-3665) · [LMX adapter: document.lm2:90024](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-90024) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_a7fd8a90bd957d88).

  <a id="reading-method-capi_a7fd8a90bd957d88"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

### Один элемент

Индекс содержит по одной координате для каждого измерения переменной.

| Аргументы | Назначение и использование |
| --- | --- |
| `ncid`, `varid` | Идентификатор файла/группы и, при работе с данными, переменной. Суффиксы in/out различают источник и назначение копирования. |
| `op` | Источник записи: буфер значений или массив буферов. Типизированный вариант задаёт представление исходных элементов в памяти. |
| `start`, `indexp` | Indexp/start выбирает начальные координаты от 0, count — число элементов по каждой оси. Varn использует num пар starts/counts, mget/mput — num переменных из varids. |
| `bufcount`, `buftype` | Обобщённый PnetCDF-интерфейс описывает память количеством и MPI datatype; filetype задаёт расположение данных в файле для vard. |
| `req` | Получает идентификатор неблокирующего запроса. Его передают wait/wait_all; используемый запросом буфер сохраняют до завершения. |

- [`document.netcdf\nc_put_var1`](../../docs/core_catalog/bindings/document.lm2#L74335)

  Напишите одно значение.

  **Форма вызова [`nc_put_var1`](../../docs/core_catalog/bindings/document.lm2#L74335):**

  ```lm2
  document.netcdf\netcdf\nc_put_var1(input_ncid input_varid input_indexp input_op)
  ```

  <a id="worked-capi_0e65af8e3e8bb5d8"></a>
  **Пример на LMX · `nc_put_var1`**

  Проверим, успешно ли завершился вызов `nc_put_var1`.

  ```lm2
  int:
      status := document.netcdf\netcdf\nc_put_var1(ncid varid indexp op)
      succeeded := status = 0
  ```

  При успехе получим 1. При ошибке исходный код остаётся в `status`, по нему можно уточнить причину.

  **Реализация C:** [dvarput.c:783](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=ru#line-783)

  Источник: [netcdf.h:904](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-904) · [LMX adapter: document.lm2:74323](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-74323) · [netcdf.h:906](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-906) · [LMX adapter: document.lm2:74323](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-74323)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_0e65af8e3e8bb5d8).

  <a id="reading-method-capi_0e65af8e3e8bb5d8"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_put_var1_double`](../../docs/core_catalog/bindings/document.lm2#L72193)

  **Форма вызова [`nc_put_var1_double`](../../docs/core_catalog/bindings/document.lm2#L72193):**

  ```lm2
  document.netcdf\netcdf\nc_put_var1_double(input_ncid input_varid input_indexp input_op)
  ```

  **Реализация C:** [dvarput.c:831](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=ru#line-831)

  Источник: [netcdf.h:1330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1330) · [LMX adapter: document.lm2:72182](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-72182) · [netcdf.m4:1277](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1277)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_26c7b209d53cd3a6).

  <a id="reading-method-capi_26c7b209d53cd3a6"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_put_var1_float`](../../docs/core_catalog/bindings/document.lm2#L72209)

  **Форма вызова [`nc_put_var1_float`](../../docs/core_catalog/bindings/document.lm2#L72209):**

  ```lm2
  document.netcdf\netcdf\nc_put_var1_float(input_ncid input_varid input_indexp input_op)
  ```

  **Реализация C:** [dvarput.c:825](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=ru#line-825)

  Источник: [netcdf.h:1324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1324) · [LMX adapter: document.lm2:72198](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-72198) · [netcdf.m4:1277](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1277)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_0f3fb3be19ae7fba).

  <a id="reading-method-capi_0f3fb3be19ae7fba"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_put_var1_int`](../../docs/core_catalog/bindings/document.lm2#L72225)

  **Форма вызова [`nc_put_var1_int`](../../docs/core_catalog/bindings/document.lm2#L72225):**

  ```lm2
  document.netcdf\netcdf\nc_put_var1_int(input_ncid input_varid input_indexp input_op)
  ```

  **Реализация C:** [dvarput.c:813](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=ru#line-813)

  Источник: [netcdf.h:1312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1312) · [LMX adapter: document.lm2:72214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-72214) · [netcdf.m4:1277](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1277)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_7a60a4a0c99ebb1a).

  <a id="reading-method-capi_7a60a4a0c99ebb1a"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_put_var1_long`](../../docs/core_catalog/bindings/document.lm2#L72241)

  **Форма вызова [`nc_put_var1_long`](../../docs/core_catalog/bindings/document.lm2#L72241):**

  ```lm2
  document.netcdf\netcdf\nc_put_var1_long(input_ncid input_varid input_indexp input_op)
  ```

  **Реализация C:** [dvarput.c:819](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=ru#line-819)

  Источник: [netcdf.h:1318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1318) · [LMX adapter: document.lm2:72230](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-72230) · [netcdf.m4:1277](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1277)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_79325b498fb649ac).

  <a id="reading-method-capi_79325b498fb649ac"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_put_var1_longlong`](../../docs/core_catalog/bindings/document.lm2#L72257)

  **Форма вызова [`nc_put_var1_longlong`](../../docs/core_catalog/bindings/document.lm2#L72257):**

  ```lm2
  document.netcdf\netcdf\nc_put_var1_longlong(input_ncid input_varid input_indexp input_op)
  ```

  **Реализация C:** [dvarput.c:855](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=ru#line-855)

  Источник: [netcdf.h:1352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1352) · [LMX adapter: document.lm2:72246](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-72246) · [netcdf.m4:1277](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1277)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_f36296f0dde88893).

  <a id="reading-method-capi_f36296f0dde88893"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_put_var1_schar`](../../docs/core_catalog/bindings/document.lm2#L72273)

  **Форма вызова [`nc_put_var1_schar`](../../docs/core_catalog/bindings/document.lm2#L72273):**

  ```lm2
  document.netcdf\netcdf\nc_put_var1_schar(input_ncid input_varid input_indexp input_op)
  ```

  **Реализация C:** [dvarput.c:795](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=ru#line-795)

  Источник: [netcdf.h:1296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1296) · [LMX adapter: document.lm2:72262](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-72262) · [netcdf.m4:1277](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1277)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_72469a1f8411edef).

  <a id="reading-method-capi_72469a1f8411edef"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_put_var1_short`](../../docs/core_catalog/bindings/document.lm2#L72289)

  **Форма вызова [`nc_put_var1_short`](../../docs/core_catalog/bindings/document.lm2#L72289):**

  ```lm2
  document.netcdf\netcdf\nc_put_var1_short(input_ncid input_varid input_indexp input_op)
  ```

  **Реализация C:** [dvarput.c:807](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=ru#line-807)

  Источник: [netcdf.h:1304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1304) · [LMX adapter: document.lm2:72278](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-72278) · [netcdf.m4:1277](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1277)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_9d02c41003ebfc26).

  <a id="reading-method-capi_9d02c41003ebfc26"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_put_var1_string`](../../docs/core_catalog/bindings/document.lm2#L72177)

  **Форма вызова [`nc_put_var1_string`](../../docs/core_catalog/bindings/document.lm2#L72177):**

  ```lm2
  document.netcdf\netcdf\nc_put_var1_string(input_ncid input_varid input_indexp input_op)
  ```

  **Реализация C:** [dvarput.c:867](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=ru#line-867)

  Источник: [netcdf.h:1368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1368) · [LMX adapter: document.lm2:72166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-72166) · [netcdf.m4:1277](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1277)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_e498384723b9fabe).

  <a id="reading-method-capi_e498384723b9fabe"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_put_var1_text`](../../docs/core_catalog/bindings/document.lm2#L72161)

  Начать {put,get}_var1

  **Форма вызова [`nc_put_var1_text`](../../docs/core_catalog/bindings/document.lm2#L72161):**

  ```lm2
  document.netcdf\netcdf\nc_put_var1_text(input_ncid input_varid input_indexp input_op)
  ```

  **Реализация C:** [dvarput.c:789](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=ru#line-789)

  Источник: [netcdf.h:1279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1279) · [LMX adapter: document.lm2:72149](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-72149) · [netcdf.h:1282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1282) · [LMX adapter: document.lm2:72149](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-72149)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_7ef2193a767e418f).

  <a id="reading-method-capi_7ef2193a767e418f"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_put_var1_ubyte`](../../docs/core_catalog/bindings/document.lm2#L74257)

  **Форма вызова [`nc_put_var1_ubyte`](../../docs/core_catalog/bindings/document.lm2#L74257):**

  ```lm2
  document.netcdf\netcdf\nc_put_var1_ubyte(input_ncid input_varid input_indexp input_op)
  ```

  **Реализация C:** [dvarput.c:837](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=ru#line-837)

  Источник: [netcdf.h:1909](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1909) · [LMX adapter: document.lm2:74245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-74245) · [netcdf.m4:1277](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1277)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_ad25bf415c38d35c).

  <a id="reading-method-capi_ad25bf415c38d35c"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_put_var1_uchar`](../../docs/core_catalog/bindings/document.lm2#L74267)

  **Форма вызова [`nc_put_var1_uchar`](../../docs/core_catalog/bindings/document.lm2#L74267):**

  ```lm2
  document.netcdf\netcdf\nc_put_var1_uchar(input_ncid input_varid input_indexp input_op)
  ```

  **Реализация C:** [dvarput.c:801](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=ru#line-801)

  Источник: [netcdf.h:1288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1288) · [LMX adapter: document.lm2:74245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-74245) · [netcdf.m4:1277](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1277)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_c44ce604ae02b3f0).

  <a id="reading-method-capi_c44ce604ae02b3f0"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_put_var1_uint`](../../docs/core_catalog/bindings/document.lm2#L74284)

  **Форма вызова [`nc_put_var1_uint`](../../docs/core_catalog/bindings/document.lm2#L74284):**

  ```lm2
  document.netcdf\netcdf\nc_put_var1_uint(input_ncid input_varid input_indexp input_op)
  ```

  **Реализация C:** [dvarput.c:849](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=ru#line-849)

  Источник: [netcdf.h:1344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1344) · [LMX adapter: document.lm2:74272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-74272) · [netcdf.m4:1277](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1277)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_fd5505d3f5ae778d).

  <a id="reading-method-capi_fd5505d3f5ae778d"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_put_var1_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L74301)

  **Форма вызова [`nc_put_var1_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L74301):**

  ```lm2
  document.netcdf\netcdf\nc_put_var1_ulonglong(input_ncid input_varid input_indexp input_op)
  ```

  **Реализация C:** [dvarput.c:861](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=ru#line-861)

  Источник: [netcdf.h:1360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1360) · [LMX adapter: document.lm2:74289](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-74289) · [netcdf.m4:1277](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1277)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_167dbf546830a2aa).

  <a id="reading-method-capi_167dbf546830a2aa"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_put_var1_ushort`](../../docs/core_catalog/bindings/document.lm2#L74318)

  **Форма вызова [`nc_put_var1_ushort`](../../docs/core_catalog/bindings/document.lm2#L74318):**

  ```lm2
  document.netcdf\netcdf\nc_put_var1_ushort(input_ncid input_varid input_indexp input_op)
  ```

  **Реализация C:** [dvarput.c:843](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=ru#line-843)

  Источник: [netcdf.h:1336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1336) · [LMX adapter: document.lm2:74306](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-74306) · [netcdf.m4:1277](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1277)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_1be12ab7e20fbbab).

  <a id="reading-method-capi_1be12ab7e20fbbab"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_bput_var1`](../../docs/core_catalog/bindings/document.lm2#L82860)

  **Форма вызова [`ncmpi_bput_var1`](../../docs/core_catalog/bindings/document.lm2#L82860):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_bput_var1(input_ncid input_varid input_start input_op input_bufcount input_buftype input_req)
  ```

  Источник: [pnetcdf.h.in:2437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2437) · [LMX adapter: document.lm2:82840](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-82840) · [var_getput.m4:376](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L376)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_51a115799f68939a).

  <a id="reading-method-capi_51a115799f68939a"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_bput_var1_double`](../../docs/core_catalog/bindings/document.lm2#L82236)

  **Форма вызова [`ncmpi_bput_var1_double`](../../docs/core_catalog/bindings/document.lm2#L82236):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_bput_var1_double(input_ncid input_varid input_start input_op input_req)
  ```

  Источник: [pnetcdf.h.in:2461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2461) · [LMX adapter: document.lm2:82222](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-82222) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_021cb39af5fb1ccb).

  <a id="reading-method-capi_021cb39af5fb1ccb"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_bput_var1_float`](../../docs/core_catalog/bindings/document.lm2#L82291)

  **Форма вызова [`ncmpi_bput_var1_float`](../../docs/core_catalog/bindings/document.lm2#L82291):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_bput_var1_float(input_ncid input_varid input_start input_op input_req)
  ```

  Источник: [pnetcdf.h.in:2457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2457) · [LMX adapter: document.lm2:82277](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-82277) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_fb684facb21d822c).

  <a id="reading-method-capi_fb684facb21d822c"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_bput_var1_int`](../../docs/core_catalog/bindings/document.lm2#L82346)

  **Форма вызова [`ncmpi_bput_var1_int`](../../docs/core_catalog/bindings/document.lm2#L82346):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_bput_var1_int(input_ncid input_varid input_start input_op input_req)
  ```

  Источник: [pnetcdf.h.in:2453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2453) · [LMX adapter: document.lm2:82332](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-82332) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_d56dd4ed6e651ce1).

  <a id="reading-method-capi_d56dd4ed6e651ce1"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_bput_var1_long`](../../docs/core_catalog/bindings/document.lm2#L82401)

  **Форма вызова [`ncmpi_bput_var1_long`](../../docs/core_catalog/bindings/document.lm2#L82401):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_bput_var1_long(input_ncid input_varid input_start input_ip input_req)
  ```

  Источник: [pnetcdf.h.in:2524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2524) · [LMX adapter: document.lm2:82387](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-82387) · [pnetcdf.m4:891](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L891)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_8b225f0e9ba32de2).

  <a id="reading-method-capi_8b225f0e9ba32de2"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_bput_var1_longlong`](../../docs/core_catalog/bindings/document.lm2#L82456)

  **Форма вызова [`ncmpi_bput_var1_longlong`](../../docs/core_catalog/bindings/document.lm2#L82456):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_bput_var1_longlong(input_ncid input_varid input_start input_op input_req)
  ```

  Источник: [pnetcdf.h.in:2465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2465) · [LMX adapter: document.lm2:82442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-82442) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_3ae284f816cd1391).

  <a id="reading-method-capi_3ae284f816cd1391"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_bput_var1_schar`](../../docs/core_catalog/bindings/document.lm2#L82511)

  **Форма вызова [`ncmpi_bput_var1_schar`](../../docs/core_catalog/bindings/document.lm2#L82511):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_bput_var1_schar(input_ncid input_varid input_start input_op input_req)
  ```

  Источник: [pnetcdf.h.in:2445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2445) · [LMX adapter: document.lm2:82497](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-82497) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_1f1959a41ff1778c).

  <a id="reading-method-capi_1f1959a41ff1778c"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_bput_var1_short`](../../docs/core_catalog/bindings/document.lm2#L82566)

  **Форма вызова [`ncmpi_bput_var1_short`](../../docs/core_catalog/bindings/document.lm2#L82566):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_bput_var1_short(input_ncid input_varid input_start input_op input_req)
  ```

  Источник: [pnetcdf.h.in:2449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2449) · [LMX adapter: document.lm2:82552](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-82552) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_d6a295b4e936b586).

  <a id="reading-method-capi_d6a295b4e936b586"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_bput_var1_text`](../../docs/core_catalog/bindings/document.lm2#L82181)

  **Форма вызова [`ncmpi_bput_var1_text`](../../docs/core_catalog/bindings/document.lm2#L82181):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_bput_var1_text(input_ncid input_varid input_start input_op input_req)
  ```

  Источник: [pnetcdf.h.in:2441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2441) · [LMX adapter: document.lm2:82167](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-82167) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_4cbfe2c7b99d06fc).

  <a id="reading-method-capi_4cbfe2c7b99d06fc"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_bput_var1_uchar`](../../docs/core_catalog/bindings/document.lm2#L82622)

  **Форма вызова [`ncmpi_bput_var1_uchar`](../../docs/core_catalog/bindings/document.lm2#L82622):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_bput_var1_uchar(input_ncid input_varid input_start input_op input_req)
  ```

  Источник: [pnetcdf.h.in:2512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2512) · [LMX adapter: document.lm2:82608](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-82608) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_ad74cf63ecd011c8).

  <a id="reading-method-capi_ad74cf63ecd011c8"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_bput_var1_uint`](../../docs/core_catalog/bindings/document.lm2#L82678)

  **Форма вызова [`ncmpi_bput_var1_uint`](../../docs/core_catalog/bindings/document.lm2#L82678):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_bput_var1_uint(input_ncid input_varid input_start input_op input_req)
  ```

  Источник: [pnetcdf.h.in:2520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2520) · [LMX adapter: document.lm2:82664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-82664) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_ab256124765df0a3).

  <a id="reading-method-capi_ab256124765df0a3"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_bput_var1_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L82733)

  **Форма вызова [`ncmpi_bput_var1_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L82733):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_bput_var1_ulonglong(input_ncid input_varid input_start input_op input_req)
  ```

  Источник: [pnetcdf.h.in:2528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2528) · [LMX adapter: document.lm2:82719](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-82719) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_68b8994c75aad0b1).

  <a id="reading-method-capi_68b8994c75aad0b1"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_bput_var1_ushort`](../../docs/core_catalog/bindings/document.lm2#L82788)

  **Форма вызова [`ncmpi_bput_var1_ushort`](../../docs/core_catalog/bindings/document.lm2#L82788):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_bput_var1_ushort(input_ncid input_varid input_start input_op input_req)
  ```

  Источник: [pnetcdf.h.in:2516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2516) · [LMX adapter: document.lm2:82774](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-82774) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_d84ab7267d226bb6).

  <a id="reading-method-capi_d84ab7267d226bb6"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_iput_var1`](../../docs/core_catalog/bindings/document.lm2#L82876)

  Начать {iput,iget,bput}_var1

  **Форма вызова [`ncmpi_iput_var1`](../../docs/core_catalog/bindings/document.lm2#L82876):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_iput_var1(input_ncid input_varid input_start input_op input_bufcount input_buftype input_req)
  ```

  Источник: [pnetcdf.h.in:2369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2369) · [LMX adapter: document.lm2:82840](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-82840) · [pnetcdf.h.in:2372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2372) · [LMX adapter: document.lm2:82840](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-82840)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_4dbe572680b2dcd9).

  <a id="reading-method-capi_4dbe572680b2dcd9"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_iput_var1_double`](../../docs/core_catalog/bindings/document.lm2#L82247)

  **Форма вызова [`ncmpi_iput_var1_double`](../../docs/core_catalog/bindings/document.lm2#L82247):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_iput_var1_double(input_ncid input_varid input_start input_op input_req)
  ```

  Источник: [pnetcdf.h.in:2397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2397) · [LMX adapter: document.lm2:82222](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-82222) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_46de9dc137341655).

  <a id="reading-method-capi_46de9dc137341655"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_iput_var1_float`](../../docs/core_catalog/bindings/document.lm2#L82302)

  **Форма вызова [`ncmpi_iput_var1_float`](../../docs/core_catalog/bindings/document.lm2#L82302):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_iput_var1_float(input_ncid input_varid input_start input_op input_req)
  ```

  Источник: [pnetcdf.h.in:2393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2393) · [LMX adapter: document.lm2:82277](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-82277) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_049fc9ac1a690695).

  <a id="reading-method-capi_049fc9ac1a690695"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_iput_var1_int`](../../docs/core_catalog/bindings/document.lm2#L82357)

  **Форма вызова [`ncmpi_iput_var1_int`](../../docs/core_catalog/bindings/document.lm2#L82357):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_iput_var1_int(input_ncid input_varid input_start input_op input_req)
  ```

  Источник: [pnetcdf.h.in:2389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2389) · [LMX adapter: document.lm2:82332](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-82332) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_9db224411a5cc374).

  <a id="reading-method-capi_9db224411a5cc374"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_iput_var1_long`](../../docs/core_catalog/bindings/document.lm2#L82412)

  **Форма вызова [`ncmpi_iput_var1_long`](../../docs/core_catalog/bindings/document.lm2#L82412):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_iput_var1_long(input_ncid input_varid input_start input_ip input_req)
  ```

  Источник: [pnetcdf.h.in:2484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2484) · [LMX adapter: document.lm2:82387](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-82387) · [pnetcdf.m4:891](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L891)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_ff1779ab906bf0e2).

  <a id="reading-method-capi_ff1779ab906bf0e2"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_iput_var1_longlong`](../../docs/core_catalog/bindings/document.lm2#L82467)

  **Форма вызова [`ncmpi_iput_var1_longlong`](../../docs/core_catalog/bindings/document.lm2#L82467):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_iput_var1_longlong(input_ncid input_varid input_start input_op input_req)
  ```

  Источник: [pnetcdf.h.in:2401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2401) · [LMX adapter: document.lm2:82442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-82442) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_437285a9aca35ebe).

  <a id="reading-method-capi_437285a9aca35ebe"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_iput_var1_schar`](../../docs/core_catalog/bindings/document.lm2#L82522)

  **Форма вызова [`ncmpi_iput_var1_schar`](../../docs/core_catalog/bindings/document.lm2#L82522):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_iput_var1_schar(input_ncid input_varid input_start input_op input_req)
  ```

  Источник: [pnetcdf.h.in:2381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2381) · [LMX adapter: document.lm2:82497](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-82497) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_c4f5f57d04c778f3).

  <a id="reading-method-capi_c4f5f57d04c778f3"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_iput_var1_short`](../../docs/core_catalog/bindings/document.lm2#L82577)

  **Форма вызова [`ncmpi_iput_var1_short`](../../docs/core_catalog/bindings/document.lm2#L82577):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_iput_var1_short(input_ncid input_varid input_start input_op input_req)
  ```

  Источник: [pnetcdf.h.in:2385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2385) · [LMX adapter: document.lm2:82552](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-82552) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_deaa57d098ca5c51).

  <a id="reading-method-capi_deaa57d098ca5c51"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_iput_var1_text`](../../docs/core_catalog/bindings/document.lm2#L82192)

  **Форма вызова [`ncmpi_iput_var1_text`](../../docs/core_catalog/bindings/document.lm2#L82192):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_iput_var1_text(input_ncid input_varid input_start input_op input_req)
  ```

  Источник: [pnetcdf.h.in:2377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2377) · [LMX adapter: document.lm2:82167](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-82167) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_f8870a47df253e8b).

  <a id="reading-method-capi_f8870a47df253e8b"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_iput_var1_uchar`](../../docs/core_catalog/bindings/document.lm2#L82634)

  type пропуска: uchar, ubyte, ushort, uint, long, ulonglong string.

  **Форма вызова [`ncmpi_iput_var1_uchar`](../../docs/core_catalog/bindings/document.lm2#L82634):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_iput_var1_uchar(input_ncid input_varid input_start input_op input_req)
  ```

  Источник: [pnetcdf.h.in:2469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2469) · [LMX adapter: document.lm2:82608](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-82608) · [pnetcdf.h.in:2472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2472) · [LMX adapter: document.lm2:82608](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-82608)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_e055cbd3e81e8f16).

  <a id="reading-method-capi_e055cbd3e81e8f16"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_iput_var1_uint`](../../docs/core_catalog/bindings/document.lm2#L82689)

  **Форма вызова [`ncmpi_iput_var1_uint`](../../docs/core_catalog/bindings/document.lm2#L82689):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_iput_var1_uint(input_ncid input_varid input_start input_op input_req)
  ```

  Источник: [pnetcdf.h.in:2480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2480) · [LMX adapter: document.lm2:82664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-82664) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_d1c69b60249d319f).

  <a id="reading-method-capi_d1c69b60249d319f"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_iput_var1_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L82744)

  **Форма вызова [`ncmpi_iput_var1_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L82744):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_iput_var1_ulonglong(input_ncid input_varid input_start input_op input_req)
  ```

  Источник: [pnetcdf.h.in:2488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2488) · [LMX adapter: document.lm2:82719](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-82719) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_3e214239e5956670).

  <a id="reading-method-capi_3e214239e5956670"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_iput_var1_ushort`](../../docs/core_catalog/bindings/document.lm2#L82799)

  **Форма вызова [`ncmpi_iput_var1_ushort`](../../docs/core_catalog/bindings/document.lm2#L82799):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_iput_var1_ushort(input_ncid input_varid input_start input_op input_req)
  ```

  Источник: [pnetcdf.h.in:2476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2476) · [LMX adapter: document.lm2:82774](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-82774) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_d191781d86c422e2).

  <a id="reading-method-capi_d191781d86c422e2"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

### Прямоугольный блок

start задаёт начало, count — число элементов по каждой оси.

| Аргументы | Назначение и использование |
| --- | --- |
| `ncid`, `varid` | Идентификатор файла/группы и, при работе с данными, переменной. Суффиксы in/out различают источник и назначение копирования. |
| `op`, `value` | Источник записи: буфер значений или массив буферов. Типизированный вариант задаёт представление исходных элементов в памяти. |
| `start`, `count`, `startp`, `countp` | Indexp/start выбирает начальные координаты от 0, count — число элементов по каждой оси. Varn использует num пар starts/counts, mget/mput — num переменных из varids. |
| `bufcount`, `buftype` | Обобщённый PnetCDF-интерфейс описывает память количеством и MPI datatype; filetype задаёт расположение данных в файле для vard. |
| `req` | Получает идентификатор неблокирующего запроса. Его передают wait/wait_all; используемый запросом буфер сохраняют до завершения. |

- [`document.netcdf\NC_RO_put_vara`](../../docs/core_catalog/bindings/document.lm2#L73961)

  **Форма вызова [`NC_RO_put_vara`](../../docs/core_catalog/bindings/document.lm2#L73961):**

  ```lm2
  document.netcdf\netcdf\NC_RO_put_vara(input_ncid input_varid input_start input_count input_value input_arg6)
  ```

  **Реализация C:** [dreadonly.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdreadonly.c&lang=ru#line-168)

  Источник: [netcdf_dispatch.h.in:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_dispatch.h.in&lang=ru#line-179) · [LMX adapter: document.lm2:73945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-73945) · [dreadonly.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdreadonly.c&lang=ru#line-168)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_2a9b435e0f2014c0).

  <a id="reading-method-capi_2a9b435e0f2014c0"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_put_vara`](../../docs/core_catalog/bindings/document.lm2#L73940)

  Напишите array значений.

  **Форма вызова [`nc_put_vara`](../../docs/core_catalog/bindings/document.lm2#L73940):**

  ```lm2
  document.netcdf\netcdf\nc_put_vara(input_ncid input_varid input_startp input_countp input_op)
  ```

  <a id="worked-capi_c839cd27849faf59"></a>
  **Пример на LMX · `nc_put_vara`**

  Проверим, успешно ли завершился вызов `nc_put_vara`.

  ```lm2
  int:
      status := document.netcdf\netcdf\nc_put_vara(ncid varid startp countp op)
      succeeded := status = 0
  ```

  При успехе получим 1. При ошибке исходный код остаётся в `status`, по нему можно уточнить причину.

  **Реализация C:** [dvarput.c:633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=ru#line-633)

  Источник: [netcdf.h:913](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-913) · [LMX adapter: document.lm2:73926](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-73926) · [netcdf.h:915](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-915) · [LMX adapter: document.lm2:73926](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-73926)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_c839cd27849faf59).

  <a id="reading-method-capi_c839cd27849faf59"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_put_vara_double`](../../docs/core_catalog/bindings/document.lm2#L72344)

  **Форма вызова [`nc_put_vara_double`](../../docs/core_catalog/bindings/document.lm2#L72344):**

  ```lm2
  document.netcdf\netcdf\nc_put_vara_double(input_ncid input_varid input_startp input_countp input_op)
  ```

  **Реализация C:** [dvarput.c:702](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=ru#line-702)

  Источник: [netcdf.h:1435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1435) · [LMX adapter: document.lm2:72331](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-72331) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_db39e07f68c68dfa).

  <a id="reading-method-capi_db39e07f68c68dfa"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_put_vara_float`](../../docs/core_catalog/bindings/document.lm2#L72362)

  **Форма вызова [`nc_put_vara_float`](../../docs/core_catalog/bindings/document.lm2#L72362):**

  ```lm2
  document.netcdf\netcdf\nc_put_vara_float(input_ncid input_varid input_startp input_countp input_op)
  ```

  **Реализация C:** [dvarput.c:694](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=ru#line-694)

  Источник: [netcdf.h:1427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1427) · [LMX adapter: document.lm2:72349](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-72349) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_2879f84372d9381a).

  <a id="reading-method-capi_2879f84372d9381a"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_put_vara_int`](../../docs/core_catalog/bindings/document.lm2#L72380)

  **Форма вызова [`nc_put_vara_int`](../../docs/core_catalog/bindings/document.lm2#L72380):**

  ```lm2
  document.netcdf\netcdf\nc_put_vara_int(input_ncid input_varid input_startp input_countp input_op)
  ```

  **Реализация C:** [dvarput.c:678](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=ru#line-678)

  Источник: [netcdf.h:1411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1411) · [LMX adapter: document.lm2:72367](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-72367) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_41e96f4e4d6a1f0c).

  <a id="reading-method-capi_41e96f4e4d6a1f0c"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_put_vara_long`](../../docs/core_catalog/bindings/document.lm2#L72398)

  **Форма вызова [`nc_put_vara_long`](../../docs/core_catalog/bindings/document.lm2#L72398):**

  ```lm2
  document.netcdf\netcdf\nc_put_vara_long(input_ncid input_varid input_startp input_countp input_op)
  ```

  **Реализация C:** [dvarput.c:686](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=ru#line-686)

  Источник: [netcdf.h:1419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1419) · [LMX adapter: document.lm2:72385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-72385) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_37698ac5061b2777).

  <a id="reading-method-capi_37698ac5061b2777"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_put_vara_longlong`](../../docs/core_catalog/bindings/document.lm2#L72416)

  **Форма вызова [`nc_put_vara_longlong`](../../docs/core_catalog/bindings/document.lm2#L72416):**

  ```lm2
  document.netcdf\netcdf\nc_put_vara_longlong(input_ncid input_varid input_startp input_countp input_op)
  ```

  **Реализация C:** [dvarput.c:734](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=ru#line-734)

  Источник: [netcdf.h:1459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1459) · [LMX adapter: document.lm2:72403](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-72403) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_bdcb7fab8a1299e1).

  <a id="reading-method-capi_bdcb7fab8a1299e1"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_put_vara_schar`](../../docs/core_catalog/bindings/document.lm2#L73815)

  **Форма вызова [`nc_put_vara_schar`](../../docs/core_catalog/bindings/document.lm2#L73815):**

  ```lm2
  document.netcdf\netcdf\nc_put_vara_schar(input_ncid input_varid input_startp input_countp input_op)
  ```

  **Реализация C:** [dvarput.c:654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=ru#line-654)

  Источник: [netcdf.h:1395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1395) · [LMX adapter: document.lm2:73802](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-73802) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_580e5594aefd24d9).

  <a id="reading-method-capi_580e5594aefd24d9"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_put_vara_short`](../../docs/core_catalog/bindings/document.lm2#L73833)

  **Форма вызова [`nc_put_vara_short`](../../docs/core_catalog/bindings/document.lm2#L73833):**

  ```lm2
  document.netcdf\netcdf\nc_put_vara_short(input_ncid input_varid input_startp input_countp input_op)
  ```

  **Реализация C:** [dvarput.c:670](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=ru#line-670)

  Источник: [netcdf.h:1403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1403) · [LMX adapter: document.lm2:73820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-73820) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_04cf3ef355159d95).

  <a id="reading-method-capi_04cf3ef355159d95"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_put_vara_string`](../../docs/core_catalog/bindings/document.lm2#L72326)

  **Форма вызова [`nc_put_vara_string`](../../docs/core_catalog/bindings/document.lm2#L72326):**

  ```lm2
  document.netcdf\netcdf\nc_put_vara_string(input_ncid input_varid input_startp input_countp input_op)
  ```

  **Реализация C:** [dvarput.c:750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=ru#line-750)

  Источник: [netcdf.h:1475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1475) · [LMX adapter: document.lm2:72313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-72313) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_07f58ba0a17c0142).

  <a id="reading-method-capi_07f58ba0a17c0142"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_put_vara_text`](../../docs/core_catalog/bindings/document.lm2#L72308)

  Начать {put,get}_vara

  **Форма вызова [`nc_put_vara_text`](../../docs/core_catalog/bindings/document.lm2#L72308):**

  ```lm2
  document.netcdf\netcdf\nc_put_vara_text(input_ncid input_varid input_startp input_countp input_op)
  ```

  **Реализация C:** [dvarput.c:646](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=ru#line-646)

  Источник: [netcdf.h:1376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1376) · [LMX adapter: document.lm2:72294](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-72294) · [netcdf.h:1379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1379) · [LMX adapter: document.lm2:72294](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-72294)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_e759c4be5d2e7508).

  <a id="reading-method-capi_e759c4be5d2e7508"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_put_vara_ubyte`](../../docs/core_catalog/bindings/document.lm2#L73852)

  **Форма вызова [`nc_put_vara_ubyte`](../../docs/core_catalog/bindings/document.lm2#L73852):**

  ```lm2
  document.netcdf\netcdf\nc_put_vara_ubyte(input_ncid input_varid input_startp input_countp input_op)
  ```

  **Реализация C:** [dvarput.c:710](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=ru#line-710)

  Источник: [netcdf.h:1915](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1915) · [LMX adapter: document.lm2:73838](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-73838) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_63fc7bedf91e7e6d).

  <a id="reading-method-capi_63fc7bedf91e7e6d"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_put_vara_uchar`](../../docs/core_catalog/bindings/document.lm2#L73864)

  **Форма вызова [`nc_put_vara_uchar`](../../docs/core_catalog/bindings/document.lm2#L73864):**

  ```lm2
  document.netcdf\netcdf\nc_put_vara_uchar(input_ncid input_varid input_startp input_countp input_op)
  ```

  **Реализация C:** [dvarput.c:662](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=ru#line-662)

  Источник: [netcdf.h:1387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1387) · [LMX adapter: document.lm2:73838](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-73838) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_7456a781804fc3fe).

  <a id="reading-method-capi_7456a781804fc3fe"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_put_vara_uint`](../../docs/core_catalog/bindings/document.lm2#L73883)

  **Форма вызова [`nc_put_vara_uint`](../../docs/core_catalog/bindings/document.lm2#L73883):**

  ```lm2
  document.netcdf\netcdf\nc_put_vara_uint(input_ncid input_varid input_startp input_countp input_op)
  ```

  **Реализация C:** [dvarput.c:726](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=ru#line-726)

  Источник: [netcdf.h:1451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1451) · [LMX adapter: document.lm2:73869](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-73869) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_e79a39c52e3c98a4).

  <a id="reading-method-capi_e79a39c52e3c98a4"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_put_vara_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L73902)

  **Форма вызова [`nc_put_vara_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L73902):**

  ```lm2
  document.netcdf\netcdf\nc_put_vara_ulonglong(input_ncid input_varid input_startp input_countp input_op)
  ```

  **Реализация C:** [dvarput.c:742](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=ru#line-742)

  Источник: [netcdf.h:1467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1467) · [LMX adapter: document.lm2:73888](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-73888) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_16f535464358e122).

  <a id="reading-method-capi_16f535464358e122"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_put_vara_ushort`](../../docs/core_catalog/bindings/document.lm2#L73921)

  **Форма вызова [`nc_put_vara_ushort`](../../docs/core_catalog/bindings/document.lm2#L73921):**

  ```lm2
  document.netcdf\netcdf\nc_put_vara_ushort(input_ncid input_varid input_startp input_countp input_op)
  ```

  **Реализация C:** [dvarput.c:718](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=ru#line-718)

  Источник: [netcdf.h:1443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1443) · [LMX adapter: document.lm2:73907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-73907) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_3c567c40cf6750d0).

  <a id="reading-method-capi_3c567c40cf6750d0"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_bput_vara`](../../docs/core_catalog/bindings/document.lm2#L83765)

  **Форма вызова [`ncmpi_bput_vara`](../../docs/core_catalog/bindings/document.lm2#L83765):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_bput_vara(input_ncid input_varid input_start input_count input_op input_bufcount input_buftype input_req)
  ```

  Источник: [pnetcdf.h.in:2735](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2735) · [LMX adapter: document.lm2:83743](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-83743) · [var_getput.m4:376](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L376)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_9ca7a8b9c1f8f829).

  <a id="reading-method-capi_9ca7a8b9c1f8f829"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_bput_vara_double`](../../docs/core_catalog/bindings/document.lm2#L83093)

  **Форма вызова [`ncmpi_bput_vara_double`](../../docs/core_catalog/bindings/document.lm2#L83093):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_bput_vara_double(input_ncid input_varid input_start input_count input_op input_req)
  ```

  Источник: [pnetcdf.h.in:2760](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2760) · [LMX adapter: document.lm2:83077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-83077) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_fe6178f3366f5f94).

  <a id="reading-method-capi_fe6178f3366f5f94"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_bput_vara_float`](../../docs/core_catalog/bindings/document.lm2#L83156)

  **Форма вызова [`ncmpi_bput_vara_float`](../../docs/core_catalog/bindings/document.lm2#L83156):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_bput_vara_float(input_ncid input_varid input_start input_count input_op input_req)
  ```

  Источник: [pnetcdf.h.in:2756](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2756) · [LMX adapter: document.lm2:83140](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-83140) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_f8e02ec5f3a07220).

  <a id="reading-method-capi_f8e02ec5f3a07220"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_bput_vara_int`](../../docs/core_catalog/bindings/document.lm2#L83219)

  **Форма вызова [`ncmpi_bput_vara_int`](../../docs/core_catalog/bindings/document.lm2#L83219):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_bput_vara_int(input_ncid input_varid input_start input_count input_op input_req)
  ```

  Источник: [pnetcdf.h.in:2752](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2752) · [LMX adapter: document.lm2:83203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-83203) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_f976fe3ceda9f68e).

  <a id="reading-method-capi_f976fe3ceda9f68e"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_bput_vara_long`](../../docs/core_catalog/bindings/document.lm2#L83282)

  **Форма вызова [`ncmpi_bput_vara_long`](../../docs/core_catalog/bindings/document.lm2#L83282):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_bput_vara_long(input_ncid input_varid input_start input_count input_op input_req)
  ```

  Источник: [pnetcdf.h.in:2824](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2824) · [LMX adapter: document.lm2:83266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-83266) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_dccddb57c7b3892e).

  <a id="reading-method-capi_dccddb57c7b3892e"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_bput_vara_longlong`](../../docs/core_catalog/bindings/document.lm2#L83345)

  **Форма вызова [`ncmpi_bput_vara_longlong`](../../docs/core_catalog/bindings/document.lm2#L83345):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_bput_vara_longlong(input_ncid input_varid input_start input_count input_op input_req)
  ```

  Источник: [pnetcdf.h.in:2764](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2764) · [LMX adapter: document.lm2:83329](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-83329) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_6c5340f1a4ecd6e4).

  <a id="reading-method-capi_6c5340f1a4ecd6e4"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_bput_vara_schar`](../../docs/core_catalog/bindings/document.lm2#L83408)

  **Форма вызова [`ncmpi_bput_vara_schar`](../../docs/core_catalog/bindings/document.lm2#L83408):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_bput_vara_schar(input_ncid input_varid input_start input_count input_op input_req)
  ```

  Источник: [pnetcdf.h.in:2740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2740) · [LMX adapter: document.lm2:83392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-83392) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_df6cffa322f78176).

  <a id="reading-method-capi_df6cffa322f78176"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_bput_vara_short`](../../docs/core_catalog/bindings/document.lm2#L83471)

  **Форма вызова [`ncmpi_bput_vara_short`](../../docs/core_catalog/bindings/document.lm2#L83471):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_bput_vara_short(input_ncid input_varid input_start input_count input_op input_req)
  ```

  Источник: [pnetcdf.h.in:2748](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2748) · [LMX adapter: document.lm2:83455](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-83455) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_a491cc9affebf042).

  <a id="reading-method-capi_a491cc9affebf042"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_bput_vara_text`](../../docs/core_catalog/bindings/document.lm2#L83030)

  **Форма вызова [`ncmpi_bput_vara_text`](../../docs/core_catalog/bindings/document.lm2#L83030):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_bput_vara_text(input_ncid input_varid input_start input_count input_op input_req)
  ```

  Источник: [pnetcdf.h.in:2744](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2744) · [LMX adapter: document.lm2:83014](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-83014) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_17ec7d33e3de1475).

  <a id="reading-method-capi_17ec7d33e3de1475"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_bput_vara_uchar`](../../docs/core_catalog/bindings/document.lm2#L83535)

  **Форма вызова [`ncmpi_bput_vara_uchar`](../../docs/core_catalog/bindings/document.lm2#L83535):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_bput_vara_uchar(input_ncid input_varid input_start input_count input_op input_req)
  ```

  Источник: [pnetcdf.h.in:2812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2812) · [LMX adapter: document.lm2:83519](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-83519) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_37df0793dba63f20).

  <a id="reading-method-capi_37df0793dba63f20"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_bput_vara_uint`](../../docs/core_catalog/bindings/document.lm2#L83599)

  **Форма вызова [`ncmpi_bput_vara_uint`](../../docs/core_catalog/bindings/document.lm2#L83599):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_bput_vara_uint(input_ncid input_varid input_start input_count input_op input_req)
  ```

  Источник: [pnetcdf.h.in:2820](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2820) · [LMX adapter: document.lm2:83583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-83583) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_01b4f6891d726aef).

  <a id="reading-method-capi_01b4f6891d726aef"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_bput_vara_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L83662)

  **Форма вызова [`ncmpi_bput_vara_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L83662):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_bput_vara_ulonglong(input_ncid input_varid input_start input_count input_op input_req)
  ```

  Источник: [pnetcdf.h.in:2828](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2828) · [LMX adapter: document.lm2:83646](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-83646) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_0e849d8fad15bba3).

  <a id="reading-method-capi_0e849d8fad15bba3"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_bput_vara_ushort`](../../docs/core_catalog/bindings/document.lm2#L83725)

  **Форма вызова [`ncmpi_bput_vara_ushort`](../../docs/core_catalog/bindings/document.lm2#L83725):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_bput_vara_ushort(input_ncid input_varid input_start input_count input_op input_req)
  ```

  Источник: [pnetcdf.h.in:2816](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2816) · [LMX adapter: document.lm2:83709](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-83709) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_ca0c10b91cbb7220).

  <a id="reading-method-capi_ca0c10b91cbb7220"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_iput_vara`](../../docs/core_catalog/bindings/document.lm2#L83783)

  Начать {iput,iget,bput}_vara

  **Форма вызова [`ncmpi_iput_vara`](../../docs/core_catalog/bindings/document.lm2#L83783):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_iput_vara(input_ncid input_varid input_start input_count input_op input_bufcount input_buftype input_req)
  ```

  Источник: [pnetcdf.h.in:2666](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2666) · [LMX adapter: document.lm2:83743](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-83743) · [pnetcdf.h.in:2669](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2669) · [LMX adapter: document.lm2:83743](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-83743)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_3bc5df134be2ac0f).

  <a id="reading-method-capi_3bc5df134be2ac0f"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_iput_vara_double`](../../docs/core_catalog/bindings/document.lm2#L83106)

  **Форма вызова [`ncmpi_iput_vara_double`](../../docs/core_catalog/bindings/document.lm2#L83106):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_iput_vara_double(input_ncid input_varid input_start input_count input_op input_req)
  ```

  Источник: [pnetcdf.h.in:2694](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2694) · [LMX adapter: document.lm2:83077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-83077) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_b520fc7cec1ecf09).

  <a id="reading-method-capi_b520fc7cec1ecf09"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_iput_vara_float`](../../docs/core_catalog/bindings/document.lm2#L83169)

  **Форма вызова [`ncmpi_iput_vara_float`](../../docs/core_catalog/bindings/document.lm2#L83169):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_iput_vara_float(input_ncid input_varid input_start input_count input_op input_req)
  ```

  Источник: [pnetcdf.h.in:2690](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2690) · [LMX adapter: document.lm2:83140](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-83140) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_5132b6c508d7674e).

  <a id="reading-method-capi_5132b6c508d7674e"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_iput_vara_int`](../../docs/core_catalog/bindings/document.lm2#L83232)

  **Форма вызова [`ncmpi_iput_vara_int`](../../docs/core_catalog/bindings/document.lm2#L83232):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_iput_vara_int(input_ncid input_varid input_start input_count input_op input_req)
  ```

  Источник: [pnetcdf.h.in:2686](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2686) · [LMX adapter: document.lm2:83203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-83203) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_73a38b82e2d74157).

  <a id="reading-method-capi_73a38b82e2d74157"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_iput_vara_long`](../../docs/core_catalog/bindings/document.lm2#L83295)

  **Форма вызова [`ncmpi_iput_vara_long`](../../docs/core_catalog/bindings/document.lm2#L83295):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_iput_vara_long(input_ncid input_varid input_start input_count input_op input_req)
  ```

  Источник: [pnetcdf.h.in:2783](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2783) · [LMX adapter: document.lm2:83266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-83266) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_0bab6108cb44c3cf).

  <a id="reading-method-capi_0bab6108cb44c3cf"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_iput_vara_longlong`](../../docs/core_catalog/bindings/document.lm2#L83358)

  **Форма вызова [`ncmpi_iput_vara_longlong`](../../docs/core_catalog/bindings/document.lm2#L83358):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_iput_vara_longlong(input_ncid input_varid input_start input_count input_op input_req)
  ```

  Источник: [pnetcdf.h.in:2698](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2698) · [LMX adapter: document.lm2:83329](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-83329) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_fa47e0762a88dee0).

  <a id="reading-method-capi_fa47e0762a88dee0"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_iput_vara_schar`](../../docs/core_catalog/bindings/document.lm2#L83421)

  **Форма вызова [`ncmpi_iput_vara_schar`](../../docs/core_catalog/bindings/document.lm2#L83421):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_iput_vara_schar(input_ncid input_varid input_start input_count input_op input_req)
  ```

  Источник: [pnetcdf.h.in:2674](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2674) · [LMX adapter: document.lm2:83392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-83392) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_b4c773066ac9b997).

  <a id="reading-method-capi_b4c773066ac9b997"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_iput_vara_short`](../../docs/core_catalog/bindings/document.lm2#L83484)

  **Форма вызова [`ncmpi_iput_vara_short`](../../docs/core_catalog/bindings/document.lm2#L83484):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_iput_vara_short(input_ncid input_varid input_start input_count input_op input_req)
  ```

  Источник: [pnetcdf.h.in:2682](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2682) · [LMX adapter: document.lm2:83455](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-83455) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_f5b5950f917fb5b3).

  <a id="reading-method-capi_f5b5950f917fb5b3"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_iput_vara_text`](../../docs/core_catalog/bindings/document.lm2#L83043)

  **Форма вызова [`ncmpi_iput_vara_text`](../../docs/core_catalog/bindings/document.lm2#L83043):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_iput_vara_text(input_ncid input_varid input_start input_count input_op input_req)
  ```

  Источник: [pnetcdf.h.in:2678](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2678) · [LMX adapter: document.lm2:83014](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-83014) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_397b04466ed8e9b2).

  <a id="reading-method-capi_397b04466ed8e9b2"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_iput_vara_uchar`](../../docs/core_catalog/bindings/document.lm2#L83549)

  type пропуска: uchar, ubyte, ushort, uint, long, ulonglong string.

  **Форма вызова [`ncmpi_iput_vara_uchar`](../../docs/core_catalog/bindings/document.lm2#L83549):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_iput_vara_uchar(input_ncid input_varid input_start input_count input_op input_req)
  ```

  Источник: [pnetcdf.h.in:2768](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2768) · [LMX adapter: document.lm2:83519](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-83519) · [pnetcdf.h.in:2771](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2771) · [LMX adapter: document.lm2:83519](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-83519)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_a7fef58c33f7351b).

  <a id="reading-method-capi_a7fef58c33f7351b"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_iput_vara_uint`](../../docs/core_catalog/bindings/document.lm2#L83612)

  **Форма вызова [`ncmpi_iput_vara_uint`](../../docs/core_catalog/bindings/document.lm2#L83612):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_iput_vara_uint(input_ncid input_varid input_start input_count input_op input_req)
  ```

  Источник: [pnetcdf.h.in:2779](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2779) · [LMX adapter: document.lm2:83583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-83583) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_00919b6beadb550c).

  <a id="reading-method-capi_00919b6beadb550c"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_iput_vara_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L83675)

  **Форма вызова [`ncmpi_iput_vara_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L83675):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_iput_vara_ulonglong(input_ncid input_varid input_start input_count input_op input_req)
  ```

  Источник: [pnetcdf.h.in:2787](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2787) · [LMX adapter: document.lm2:83646](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-83646) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_4024064b9c7c710f).

  <a id="reading-method-capi_4024064b9c7c710f"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_iput_vara_ushort`](../../docs/core_catalog/bindings/document.lm2#L83738)

  **Форма вызова [`ncmpi_iput_vara_ushort`](../../docs/core_catalog/bindings/document.lm2#L83738):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_iput_vara_ushort(input_ncid input_varid input_start input_count input_op input_req)
  ```

  Источник: [pnetcdf.h.in:2775](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2775) · [LMX adapter: document.lm2:83709](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-83709) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_533b3c55e88076bb).

  <a id="reading-method-capi_533b3c55e88076bb"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

### Блок с шагом по координатам

stride выбирает расстояние между соседними элементами по каждой оси файла.

| Аргументы | Назначение и использование |
| --- | --- |
| `ncid`, `varid` | Идентификатор файла/группы и, при работе с данными, переменной. Суффиксы in/out различают источник и назначение копирования. |
| `op` | Источник записи: буфер значений или массив буферов. Типизированный вариант задаёт представление исходных элементов в памяти. |
| `start`, `count`, `startp`, `countp` | Indexp/start выбирает начальные координаты от 0, count — число элементов по каждой оси. Varn использует num пар starts/counts, mget/mput — num переменных из varids. |
| `stride`, `stridep` | Stride задаёт шаг по координатам файла. Imap задаёт шаг между элементами по осям в памяти, в единицах элементов, а не байтов; массивы относятся к отдельным переменным. |
| `bufcount`, `buftype` | Обобщённый PnetCDF-интерфейс описывает память количеством и MPI datatype; filetype задаёт расположение данных в файле для vard. |
| `req` | Получает идентификатор неблокирующего запроса. Его передают wait/wait_all; используемый запросом буфер сохраняют до завершения. |

- [`document.netcdf\nc_put_vars`](../../docs/core_catalog/bindings/document.lm2#L73427)

  Запишите фрагменты array значений.

  **Форма вызова [`nc_put_vars`](../../docs/core_catalog/bindings/document.lm2#L73427):**

  ```lm2
  document.netcdf\netcdf\nc_put_vars(input_ncid input_varid input_startp input_countp input_stridep input_op)
  ```

  <a id="worked-capi_cbe044c35f1a5049"></a>
  **Пример на LMX · `nc_put_vars`**

  Проверим, успешно ли завершился вызов `nc_put_vars`.

  ```lm2
  int:
      status := document.netcdf\netcdf\nc_put_vars(ncid varid startp countp stridep op)
      succeeded := status = 0
  ```

  При успехе получим 1. При ошибке исходный код остаётся в `status`, по нему можно уточнить причину.

  **Реализация C:** [dvarput.c:1048](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=ru#line-1048)

  Источник: [netcdf.h:923](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-923) · [LMX adapter: document.lm2:73410](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-73410) · [netcdf.h:925](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-925) · [LMX adapter: document.lm2:73410](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-73410)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_cbe044c35f1a5049).

  <a id="reading-method-capi_cbe044c35f1a5049"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_put_vars_double`](../../docs/core_catalog/bindings/document.lm2#L73177)

  **Форма вызова [`nc_put_vars_double`](../../docs/core_catalog/bindings/document.lm2#L73177):**

  ```lm2
  document.netcdf\netcdf\nc_put_vars_double(input_ncid input_varid input_startp input_countp input_stridep input_op)
  ```

  **Реализация C:** [dvarput.c:1124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=ru#line-1124)

  Источник: [netcdf.h:1556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1556) · [LMX adapter: document.lm2:73161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-73161) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_5d4cd1806a999c41).

  <a id="reading-method-capi_5d4cd1806a999c41"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_put_vars_float`](../../docs/core_catalog/bindings/document.lm2#L73198)

  **Форма вызова [`nc_put_vars_float`](../../docs/core_catalog/bindings/document.lm2#L73198):**

  ```lm2
  document.netcdf\netcdf\nc_put_vars_float(input_ncid input_varid input_startp input_countp input_stridep input_op)
  ```

  **Реализация C:** [dvarput.c:1114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=ru#line-1114)

  Источник: [netcdf.h:1546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1546) · [LMX adapter: document.lm2:73182](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-73182) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_1679ba527cf90511).

  <a id="reading-method-capi_1679ba527cf90511"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_put_vars_int`](../../docs/core_catalog/bindings/document.lm2#L73219)

  **Форма вызова [`nc_put_vars_int`](../../docs/core_catalog/bindings/document.lm2#L73219):**

  ```lm2
  document.netcdf\netcdf\nc_put_vars_int(input_ncid input_varid input_startp input_countp input_stridep input_op)
  ```

  **Реализация C:** [dvarput.c:1094](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=ru#line-1094)

  Источник: [netcdf.h:1526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1526) · [LMX adapter: document.lm2:73203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-73203) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_5eed9b0e07b8eebc).

  <a id="reading-method-capi_5eed9b0e07b8eebc"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_put_vars_long`](../../docs/core_catalog/bindings/document.lm2#L73240)

  **Форма вызова [`nc_put_vars_long`](../../docs/core_catalog/bindings/document.lm2#L73240):**

  ```lm2
  document.netcdf\netcdf\nc_put_vars_long(input_ncid input_varid input_startp input_countp input_stridep input_op)
  ```

  **Реализация C:** [dvarput.c:1104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=ru#line-1104)

  Источник: [netcdf.h:1536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1536) · [LMX adapter: document.lm2:73224](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-73224) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_785bd341612e8110).

  <a id="reading-method-capi_785bd341612e8110"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_put_vars_longlong`](../../docs/core_catalog/bindings/document.lm2#L73261)

  **Форма вызова [`nc_put_vars_longlong`](../../docs/core_catalog/bindings/document.lm2#L73261):**

  ```lm2
  document.netcdf\netcdf\nc_put_vars_longlong(input_ncid input_varid input_startp input_countp input_stridep input_op)
  ```

  **Реализация C:** [dvarput.c:1164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=ru#line-1164)

  Источник: [netcdf.h:1586](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1586) · [LMX adapter: document.lm2:73245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-73245) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_4a27ddb5070b4ab1).

  <a id="reading-method-capi_4a27ddb5070b4ab1"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_put_vars_schar`](../../docs/core_catalog/bindings/document.lm2#L73282)

  **Форма вызова [`nc_put_vars_schar`](../../docs/core_catalog/bindings/document.lm2#L73282):**

  ```lm2
  document.netcdf\netcdf\nc_put_vars_schar(input_ncid input_varid input_startp input_countp input_stridep input_op)
  ```

  **Реализация C:** [dvarput.c:1065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=ru#line-1065)

  Источник: [netcdf.h:1506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1506) · [LMX adapter: document.lm2:73266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-73266) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_55a7138402b39aed).

  <a id="reading-method-capi_55a7138402b39aed"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_put_vars_short`](../../docs/core_catalog/bindings/document.lm2#L73303)

  **Форма вызова [`nc_put_vars_short`](../../docs/core_catalog/bindings/document.lm2#L73303):**

  ```lm2
  document.netcdf\netcdf\nc_put_vars_short(input_ncid input_varid input_startp input_countp input_stridep input_op)
  ```

  **Реализация C:** [dvarput.c:1084](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=ru#line-1084)

  Источник: [netcdf.h:1516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1516) · [LMX adapter: document.lm2:73287](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-73287) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_37079110469ab295).

  <a id="reading-method-capi_37079110469ab295"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_put_vars_string`](../../docs/core_catalog/bindings/document.lm2#L73156)

  **Форма вызова [`nc_put_vars_string`](../../docs/core_catalog/bindings/document.lm2#L73156):**

  ```lm2
  document.netcdf\netcdf\nc_put_vars_string(input_ncid input_varid input_startp input_countp input_stridep input_op)
  ```

  **Реализация C:** [dvarput.c:1184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=ru#line-1184)

  Источник: [netcdf.h:1606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1606) · [LMX adapter: document.lm2:73140](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-73140) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_ab2d03b39bb6276f).

  <a id="reading-method-capi_ab2d03b39bb6276f"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_put_vars_text`](../../docs/core_catalog/bindings/document.lm2#L73135)

  Начать {put,get}_vars

  **Форма вызова [`nc_put_vars_text`](../../docs/core_catalog/bindings/document.lm2#L73135):**

  ```lm2
  document.netcdf\netcdf\nc_put_vars_text(input_ncid input_varid input_startp input_countp input_stridep input_op)
  ```

  **Реализация C:** [dvarput.c:1056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=ru#line-1056)

  Источник: [netcdf.h:1483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1483) · [LMX adapter: document.lm2:73118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-73118) · [netcdf.h:1486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1486) · [LMX adapter: document.lm2:73118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-73118)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_e7f60fbf9747d967).

  <a id="reading-method-capi_e7f60fbf9747d967"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_put_vars_ubyte`](../../docs/core_catalog/bindings/document.lm2#L73325)

  **Форма вызова [`nc_put_vars_ubyte`](../../docs/core_catalog/bindings/document.lm2#L73325):**

  ```lm2
  document.netcdf\netcdf\nc_put_vars_ubyte(input_ncid input_varid input_startp input_countp input_stridep input_op)
  ```

  **Реализация C:** [dvarput.c:1134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=ru#line-1134)

  Источник: [netcdf.h:1921](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1921) · [LMX adapter: document.lm2:73308](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-73308) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_b4e6abba1cea451b).

  <a id="reading-method-capi_b4e6abba1cea451b"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_put_vars_uchar`](../../docs/core_catalog/bindings/document.lm2#L73339)

  **Форма вызова [`nc_put_vars_uchar`](../../docs/core_catalog/bindings/document.lm2#L73339):**

  ```lm2
  document.netcdf\netcdf\nc_put_vars_uchar(input_ncid input_varid input_startp input_countp input_stridep input_op)
  ```

  **Реализация C:** [dvarput.c:1074](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=ru#line-1074)

  Источник: [netcdf.h:1496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1496) · [LMX adapter: document.lm2:73308](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-73308) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_ab18b33c1b4f2f53).

  <a id="reading-method-capi_ab18b33c1b4f2f53"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_put_vars_uint`](../../docs/core_catalog/bindings/document.lm2#L73361)

  **Форма вызова [`nc_put_vars_uint`](../../docs/core_catalog/bindings/document.lm2#L73361):**

  ```lm2
  document.netcdf\netcdf\nc_put_vars_uint(input_ncid input_varid input_startp input_countp input_stridep input_op)
  ```

  **Реализация C:** [dvarput.c:1154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=ru#line-1154)

  Источник: [netcdf.h:1576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1576) · [LMX adapter: document.lm2:73344](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-73344) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_18b6ad228f421465).

  <a id="reading-method-capi_18b6ad228f421465"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_put_vars_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L73383)

  **Форма вызова [`nc_put_vars_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L73383):**

  ```lm2
  document.netcdf\netcdf\nc_put_vars_ulonglong(input_ncid input_varid input_startp input_countp input_stridep input_op)
  ```

  **Реализация C:** [dvarput.c:1174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=ru#line-1174)

  Источник: [netcdf.h:1596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1596) · [LMX adapter: document.lm2:73366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-73366) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_7ade7ed717bf1a98).

  <a id="reading-method-capi_7ade7ed717bf1a98"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_put_vars_ushort`](../../docs/core_catalog/bindings/document.lm2#L73405)

  **Форма вызова [`nc_put_vars_ushort`](../../docs/core_catalog/bindings/document.lm2#L73405):**

  ```lm2
  document.netcdf\netcdf\nc_put_vars_ushort(input_ncid input_varid input_startp input_countp input_stridep input_op)
  ```

  **Реализация C:** [dvarput.c:1144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=ru#line-1144)

  Источник: [netcdf.h:1566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1566) · [LMX adapter: document.lm2:73388](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-73388) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_5a559ab4e30553f6).

  <a id="reading-method-capi_5a559ab4e30553f6"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_bput_vars`](../../docs/core_catalog/bindings/document.lm2#L84298)

  **Форма вызова [`ncmpi_bput_vars`](../../docs/core_catalog/bindings/document.lm2#L84298):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_bput_vars(input_ncid input_varid input_start input_count input_stride input_op input_bufcount input_buftype input_req)
  ```

  Источник: [pnetcdf.h.in:2920](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2920) · [LMX adapter: document.lm2:84274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-84274) · [var_getput.m4:376](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L376)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_81f4d009e1335d4d).

  <a id="reading-method-capi_81f4d009e1335d4d"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_bput_vars_double`](../../docs/core_catalog/bindings/document.lm2#L84416)

  **Форма вызова [`ncmpi_bput_vars_double`](../../docs/core_catalog/bindings/document.lm2#L84416):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_bput_vars_double(input_ncid input_varid input_start input_count input_stride input_op input_req)
  ```

  Источник: [pnetcdf.h.in:2951](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2951) · [LMX adapter: document.lm2:84398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-84398) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_e0a6b3b81f3cf158).

  <a id="reading-method-capi_e0a6b3b81f3cf158"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_bput_vars_float`](../../docs/core_catalog/bindings/document.lm2#L84749)

  **Форма вызова [`ncmpi_bput_vars_float`](../../docs/core_catalog/bindings/document.lm2#L84749):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_bput_vars_float(input_ncid input_varid input_start input_count input_stride input_op input_req)
  ```

  Источник: [pnetcdf.h.in:2946](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2946) · [LMX adapter: document.lm2:84731](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-84731) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_451e0d80a75544e6).

  <a id="reading-method-capi_451e0d80a75544e6"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_bput_vars_int`](../../docs/core_catalog/bindings/document.lm2#L86897)

  **Форма вызова [`ncmpi_bput_vars_int`](../../docs/core_catalog/bindings/document.lm2#L86897):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_bput_vars_int(input_ncid input_varid input_start input_count input_stride input_op input_req)
  ```

  Источник: [pnetcdf.h.in:2941](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2941) · [LMX adapter: document.lm2:86879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-86879) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_16d128fa8fe051f0).

  <a id="reading-method-capi_16d128fa8fe051f0"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_bput_vars_long`](../../docs/core_catalog/bindings/document.lm2#L85165)

  **Форма вызова [`ncmpi_bput_vars_long`](../../docs/core_catalog/bindings/document.lm2#L85165):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_bput_vars_long(input_ncid input_varid input_start input_count input_stride input_op input_req)
  ```

  Источник: [pnetcdf.h.in:3029](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-3029) · [LMX adapter: document.lm2:85147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-85147) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_4cef4d903833badf).

  <a id="reading-method-capi_4cef4d903833badf"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_bput_vars_longlong`](../../docs/core_catalog/bindings/document.lm2#L84341)

  **Форма вызова [`ncmpi_bput_vars_longlong`](../../docs/core_catalog/bindings/document.lm2#L84341):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_bput_vars_longlong(input_ncid input_varid input_start input_count input_stride input_op input_req)
  ```

  Источник: [pnetcdf.h.in:2956](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2956) · [LMX adapter: document.lm2:84323](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-84323) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_476677ef96c78eae).

  <a id="reading-method-capi_476677ef96c78eae"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_bput_vars_schar`](../../docs/core_catalog/bindings/document.lm2#L85265)

  **Форма вызова [`ncmpi_bput_vars_schar`](../../docs/core_catalog/bindings/document.lm2#L85265):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_bput_vars_schar(input_ncid input_varid input_start input_count input_stride input_op input_req)
  ```

  Источник: [pnetcdf.h.in:2926](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2926) · [LMX adapter: document.lm2:85247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-85247) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_b8122db79851d2a6).

  <a id="reading-method-capi_b8122db79851d2a6"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_bput_vars_short`](../../docs/core_catalog/bindings/document.lm2#L87080)

  **Форма вызова [`ncmpi_bput_vars_short`](../../docs/core_catalog/bindings/document.lm2#L87080):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_bput_vars_short(input_ncid input_varid input_start input_count input_stride input_op input_req)
  ```

  Источник: [pnetcdf.h.in:2936](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2936) · [LMX adapter: document.lm2:87062](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-87062) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_fc61fc9766523df0).

  <a id="reading-method-capi_fc61fc9766523df0"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_bput_vars_text`](../../docs/core_catalog/bindings/document.lm2#L86118)

  **Форма вызова [`ncmpi_bput_vars_text`](../../docs/core_catalog/bindings/document.lm2#L86118):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_bput_vars_text(input_ncid input_varid input_start input_count input_stride input_op input_req)
  ```

  Источник: [pnetcdf.h.in:2931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2931) · [LMX adapter: document.lm2:86100](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-86100) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_a98b1033c286c4b5).

  <a id="reading-method-capi_a98b1033c286c4b5"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_bput_vars_uchar`](../../docs/core_catalog/bindings/document.lm2#L87308)

  **Форма вызова [`ncmpi_bput_vars_uchar`](../../docs/core_catalog/bindings/document.lm2#L87308):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_bput_vars_uchar(input_ncid input_varid input_start input_count input_stride input_op input_req)
  ```

  Источник: [pnetcdf.h.in:3014](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-3014) · [LMX adapter: document.lm2:87290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-87290) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_b387de7ec3ba1427).

  <a id="reading-method-capi_b387de7ec3ba1427"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_bput_vars_uint`](../../docs/core_catalog/bindings/document.lm2#L85857)

  **Форма вызова [`ncmpi_bput_vars_uint`](../../docs/core_catalog/bindings/document.lm2#L85857):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_bput_vars_uint(input_ncid input_varid input_start input_count input_stride input_op input_req)
  ```

  Источник: [pnetcdf.h.in:3024](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-3024) · [LMX adapter: document.lm2:85839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-85839) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_7f181af7901640b0).

  <a id="reading-method-capi_7f181af7901640b0"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_bput_vars_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L87444)

  **Форма вызова [`ncmpi_bput_vars_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L87444):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_bput_vars_ulonglong(input_ncid input_varid input_start input_count input_stride input_op input_req)
  ```

  Источник: [pnetcdf.h.in:3034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-3034) · [LMX adapter: document.lm2:87426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-87426) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_683175096c5a5189).

  <a id="reading-method-capi_683175096c5a5189"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_bput_vars_ushort`](../../docs/core_catalog/bindings/document.lm2#L86718)

  **Форма вызова [`ncmpi_bput_vars_ushort`](../../docs/core_catalog/bindings/document.lm2#L86718):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_bput_vars_ushort(input_ncid input_varid input_start input_count input_stride input_op input_req)
  ```

  Источник: [pnetcdf.h.in:3019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-3019) · [LMX adapter: document.lm2:86700](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-86700) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_65baa80daaa3ce76).

  <a id="reading-method-capi_65baa80daaa3ce76"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_iput_vars`](../../docs/core_catalog/bindings/document.lm2#L84318)

  Начать {iput,iget,bput}_vars

  **Форма вызова [`ncmpi_iput_vars`](../../docs/core_catalog/bindings/document.lm2#L84318):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_iput_vars(input_ncid input_varid input_start input_count input_stride input_op input_bufcount input_buftype input_req)
  ```

  Источник: [pnetcdf.h.in:2836](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2836) · [LMX adapter: document.lm2:84274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-84274) · [pnetcdf.h.in:2839](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2839) · [LMX adapter: document.lm2:84274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-84274)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_a89aa74bf22da588).

  <a id="reading-method-capi_a89aa74bf22da588"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_iput_vars_double`](../../docs/core_catalog/bindings/document.lm2#L84431)

  **Форма вызова [`ncmpi_iput_vars_double`](../../docs/core_catalog/bindings/document.lm2#L84431):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_iput_vars_double(input_ncid input_varid input_start input_count input_stride input_op input_req)
  ```

  Источник: [pnetcdf.h.in:2870](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2870) · [LMX adapter: document.lm2:84398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-84398) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_e4ad294d55bc9885).

  <a id="reading-method-capi_e4ad294d55bc9885"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_iput_vars_float`](../../docs/core_catalog/bindings/document.lm2#L84764)

  **Форма вызова [`ncmpi_iput_vars_float`](../../docs/core_catalog/bindings/document.lm2#L84764):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_iput_vars_float(input_ncid input_varid input_start input_count input_stride input_op input_req)
  ```

  Источник: [pnetcdf.h.in:2865](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2865) · [LMX adapter: document.lm2:84731](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-84731) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_3af78c316b400c0c).

  <a id="reading-method-capi_3af78c316b400c0c"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_iput_vars_int`](../../docs/core_catalog/bindings/document.lm2#L86912)

  **Форма вызова [`ncmpi_iput_vars_int`](../../docs/core_catalog/bindings/document.lm2#L86912):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_iput_vars_int(input_ncid input_varid input_start input_count input_stride input_op input_req)
  ```

  Источник: [pnetcdf.h.in:2860](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2860) · [LMX adapter: document.lm2:86879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-86879) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_3eb507d744c61b66).

  <a id="reading-method-capi_3eb507d744c61b66"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_iput_vars_long`](../../docs/core_catalog/bindings/document.lm2#L85180)

  **Форма вызова [`ncmpi_iput_vars_long`](../../docs/core_catalog/bindings/document.lm2#L85180):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_iput_vars_long(input_ncid input_varid input_start input_count input_stride input_op input_req)
  ```

  Источник: [pnetcdf.h.in:2979](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2979) · [LMX adapter: document.lm2:85147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-85147) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_9ec8219ce40f6e1e).

  <a id="reading-method-capi_9ec8219ce40f6e1e"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_iput_vars_longlong`](../../docs/core_catalog/bindings/document.lm2#L84356)

  **Форма вызова [`ncmpi_iput_vars_longlong`](../../docs/core_catalog/bindings/document.lm2#L84356):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_iput_vars_longlong(input_ncid input_varid input_start input_count input_stride input_op input_req)
  ```

  Источник: [pnetcdf.h.in:2875](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2875) · [LMX adapter: document.lm2:84323](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-84323) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_3c411446a6252c2a).

  <a id="reading-method-capi_3c411446a6252c2a"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_iput_vars_schar`](../../docs/core_catalog/bindings/document.lm2#L85280)

  **Форма вызова [`ncmpi_iput_vars_schar`](../../docs/core_catalog/bindings/document.lm2#L85280):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_iput_vars_schar(input_ncid input_varid input_start input_count input_stride input_op input_req)
  ```

  Источник: [pnetcdf.h.in:2845](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2845) · [LMX adapter: document.lm2:85247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-85247) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_c6bf903e4530f505).

  <a id="reading-method-capi_c6bf903e4530f505"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_iput_vars_short`](../../docs/core_catalog/bindings/document.lm2#L87095)

  **Форма вызова [`ncmpi_iput_vars_short`](../../docs/core_catalog/bindings/document.lm2#L87095):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_iput_vars_short(input_ncid input_varid input_start input_count input_stride input_op input_req)
  ```

  Источник: [pnetcdf.h.in:2855](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2855) · [LMX adapter: document.lm2:87062](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-87062) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_6ac3e7c0dd5b8f00).

  <a id="reading-method-capi_6ac3e7c0dd5b8f00"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_iput_vars_text`](../../docs/core_catalog/bindings/document.lm2#L86133)

  **Форма вызова [`ncmpi_iput_vars_text`](../../docs/core_catalog/bindings/document.lm2#L86133):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_iput_vars_text(input_ncid input_varid input_start input_count input_stride input_op input_req)
  ```

  Источник: [pnetcdf.h.in:2850](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2850) · [LMX adapter: document.lm2:86100](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-86100) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_18f6036896c9a662).

  <a id="reading-method-capi_18f6036896c9a662"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_iput_vars_uchar`](../../docs/core_catalog/bindings/document.lm2#L87324)

  type пропуска: uchar, ubyte, ushort, uint, long, ulonglong string.

  **Форма вызова [`ncmpi_iput_vars_uchar`](../../docs/core_catalog/bindings/document.lm2#L87324):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_iput_vars_uchar(input_ncid input_varid input_start input_count input_stride input_op input_req)
  ```

  Источник: [pnetcdf.h.in:2961](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2961) · [LMX adapter: document.lm2:87290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-87290) · [pnetcdf.h.in:2964](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2964) · [LMX adapter: document.lm2:87290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-87290)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_a18293b6f2a0599c).

  <a id="reading-method-capi_a18293b6f2a0599c"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_iput_vars_uint`](../../docs/core_catalog/bindings/document.lm2#L85872)

  **Форма вызова [`ncmpi_iput_vars_uint`](../../docs/core_catalog/bindings/document.lm2#L85872):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_iput_vars_uint(input_ncid input_varid input_start input_count input_stride input_op input_req)
  ```

  Источник: [pnetcdf.h.in:2974](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2974) · [LMX adapter: document.lm2:85839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-85839) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_f596b76f3fcf2ca0).

  <a id="reading-method-capi_f596b76f3fcf2ca0"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_iput_vars_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L87459)

  **Форма вызова [`ncmpi_iput_vars_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L87459):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_iput_vars_ulonglong(input_ncid input_varid input_start input_count input_stride input_op input_req)
  ```

  Источник: [pnetcdf.h.in:2984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2984) · [LMX adapter: document.lm2:87426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-87426) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_4973bd3e57d0d5ea).

  <a id="reading-method-capi_4973bd3e57d0d5ea"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_iput_vars_ushort`](../../docs/core_catalog/bindings/document.lm2#L86733)

  **Форма вызова [`ncmpi_iput_vars_ushort`](../../docs/core_catalog/bindings/document.lm2#L86733):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_iput_vars_ushort(input_ncid input_varid input_start input_count input_stride input_op input_req)
  ```

  Источник: [pnetcdf.h.in:2969](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2969) · [LMX adapter: document.lm2:86700](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-86700) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_f314eb337f4d9cde).

  <a id="reading-method-capi_f314eb337f4d9cde"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

### Размещение блока в памяти

imap задаёт расстояния между элементами по осям в памяти, отдельно от шага в файле.

| Аргументы | Назначение и использование |
| --- | --- |
| `ncid`, `varid` | Идентификатор файла/группы и, при работе с данными, переменной. Суффиксы in/out различают источник и назначение копирования. |
| `memtype` | Тип хранимого или передаваемого значения. Аргументы с окончанием p возвращают идентификатор типа там, где метод его создаёт/запрашивает. |
| `op`, `value0` | Источник записи: буфер значений или массив буферов. Типизированный вариант задаёт представление исходных элементов в памяти. |
| `start`, `count`, `startp`, `countp` | Indexp/start выбирает начальные координаты от 0, count — число элементов по каждой оси. Varn использует num пар starts/counts, mget/mput — num переменных из varids. |
| `stride`, `imap`, `imapp`, `stridep` | Stride задаёт шаг по координатам файла. Imap задаёт шаг между элементами по осям в памяти, в единицах элементов, а не байтов; массивы относятся к отдельным переменным. |
| `bufcount`, `buftype` | Обобщённый PnetCDF-интерфейс описывает память количеством и MPI datatype; filetype задаёт расположение данных в файле для vard. |
| `req` | Получает идентификатор неблокирующего запроса. Его передают wait/wait_all; используемый запросом буфер сохраняют до завершения. |

- [`document.netcdf\NC_NOTNC3_put_varm`](../../docs/core_catalog/bindings/document.lm2#L72883)

  Эта function делает что-либо только для файлов netcdf-3.

  **Результат:** ::NC_ENOTNC3 Не является файлом классического format netCDF.

  **Форма вызова [`NC_NOTNC3_put_varm`](../../docs/core_catalog/bindings/document.lm2#L72883):**

  ```lm2
  document.netcdf\netcdf\NC_NOTNC3_put_varm(input_ncid input_varid input_start input_edges input_stride input_imapp input_value0 input_memtype)
  ```

  <a id="worked-capi_e4bdd0f8ad60c9ba"></a>
  **Пример на LMX · `NC_NOTNC3_put_varm`**

  Сверим ответ `NC_NOTNC3_put_varm` с контрольным значением `expected` того же типа.

  ```lm2
  int:
      observed := document.netcdf\netcdf\NC_NOTNC3_put_varm(ncid varid start edges stride imapp value0 memtype)
      matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  **Реализация C:** [dnotnc3.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc3.c&lang=ru#line-51)

  Источник: [dnotnc3.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc3.c&lang=ru#line-35) · [netcdf_dispatch.h.in:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_dispatch.h.in&lang=ru#line-246) · [LMX adapter: document.lm2:72865](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-72865)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_e4bdd0f8ad60c9ba).

  <a id="reading-method-capi_e4bdd0f8ad60c9ba"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_put_varm`](../../docs/core_catalog/bindings/document.lm2#L72536)

  Запишите сопоставленные фрагменты array значений.

  **Форма вызова [`nc_put_varm`](../../docs/core_catalog/bindings/document.lm2#L72536):**

  ```lm2
  document.netcdf\netcdf\nc_put_varm(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_op)
  ```

  **Реализация C:** [dvarput.c:1243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=ru#line-1243)

  Источник: [netcdf.h:935](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-935) · [LMX adapter: document.lm2:72517](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-72517) · [netcdf.h:937](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-937) · [LMX adapter: document.lm2:72517](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-72517)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_6d48329350e69b9e).

  <a id="reading-method-capi_6d48329350e69b9e"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_put_varm_double`](../../docs/core_catalog/bindings/document.lm2#L72789)

  **Форма вызова [`nc_put_varm_double`](../../docs/core_catalog/bindings/document.lm2#L72789):**

  ```lm2
  document.netcdf\netcdf\nc_put_varm_double(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_op)
  ```

  **Реализация C:** [dvarput.c:1320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=ru#line-1320)

  Источник: [netcdf.h:1689](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1689) · [LMX adapter: document.lm2:72771](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-72771) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_1427550fef33cabf).

  <a id="reading-method-capi_1427550fef33cabf"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_put_varm_float`](../../docs/core_catalog/bindings/document.lm2#L72655)

  **Форма вызова [`nc_put_varm_float`](../../docs/core_catalog/bindings/document.lm2#L72655):**

  ```lm2
  document.netcdf\netcdf\nc_put_varm_float(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_op)
  ```

  **Реализация C:** [dvarput.c:1310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=ru#line-1310)

  Источник: [netcdf.h:1679](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1679) · [LMX adapter: document.lm2:72637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-72637) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_524bf85180a8e6d4).

  <a id="reading-method-capi_524bf85180a8e6d4"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_put_varm_int`](../../docs/core_catalog/bindings/document.lm2#L72726)

  **Форма вызова [`nc_put_varm_int`](../../docs/core_catalog/bindings/document.lm2#L72726):**

  ```lm2
  document.netcdf\netcdf\nc_put_varm_int(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_op)
  ```

  **Реализация C:** [dvarput.c:1290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=ru#line-1290)

  Источник: [netcdf.h:1659](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1659) · [LMX adapter: document.lm2:72708](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-72708) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_60016076b4bbc8a6).

  <a id="reading-method-capi_60016076b4bbc8a6"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_put_varm_long`](../../docs/core_catalog/bindings/document.lm2#L72954)

  **Форма вызова [`nc_put_varm_long`](../../docs/core_catalog/bindings/document.lm2#L72954):**

  ```lm2
  document.netcdf\netcdf\nc_put_varm_long(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_op)
  ```

  **Реализация C:** [dvarput.c:1300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=ru#line-1300)

  Источник: [netcdf.h:1669](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1669) · [LMX adapter: document.lm2:72936](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-72936) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_ffb52f692b54d4e0).

  <a id="reading-method-capi_ffb52f692b54d4e0"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_put_varm_longlong`](../../docs/core_catalog/bindings/document.lm2#L72860)

  **Форма вызова [`nc_put_varm_longlong`](../../docs/core_catalog/bindings/document.lm2#L72860):**

  ```lm2
  document.netcdf\netcdf\nc_put_varm_longlong(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_op)
  ```

  **Реализация C:** [dvarput.c:1360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=ru#line-1360)

  Источник: [netcdf.h:1719](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1719) · [LMX adapter: document.lm2:72842](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-72842) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_58d8832afaedb96f).

  <a id="reading-method-capi_58d8832afaedb96f"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_put_varm_schar`](../../docs/core_catalog/bindings/document.lm2#L73025)

  **Форма вызова [`nc_put_varm_schar`](../../docs/core_catalog/bindings/document.lm2#L73025):**

  ```lm2
  document.netcdf\netcdf\nc_put_varm_schar(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_op)
  ```

  **Реализация C:** [dvarput.c:1260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=ru#line-1260)

  Источник: [netcdf.h:1639](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1639) · [LMX adapter: document.lm2:73007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-73007) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_175f4b593dea77ad).

  <a id="reading-method-capi_175f4b593dea77ad"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_put_varm_short`](../../docs/core_catalog/bindings/document.lm2#L73450)

  **Форма вызова [`nc_put_varm_short`](../../docs/core_catalog/bindings/document.lm2#L73450):**

  ```lm2
  document.netcdf\netcdf\nc_put_varm_short(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_op)
  ```

  **Реализация C:** [dvarput.c:1280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=ru#line-1280)

  Источник: [netcdf.h:1649](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1649) · [LMX adapter: document.lm2:73432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-73432) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_31ae203d94245f99).

  <a id="reading-method-capi_31ae203d94245f99"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_put_varm_string`](../../docs/core_catalog/bindings/document.lm2#L72439)

  **Форма вызова [`nc_put_varm_string`](../../docs/core_catalog/bindings/document.lm2#L72439):**

  ```lm2
  document.netcdf\netcdf\nc_put_varm_string(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_op)
  ```

  **Реализация C:** [dvarput.c:1380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=ru#line-1380)

  Источник: [netcdf.h:1739](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1739) · [LMX adapter: document.lm2:72421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-72421) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_e6e62221957414c9).

  <a id="reading-method-capi_e6e62221957414c9"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_put_varm_text`](../../docs/core_catalog/bindings/document.lm2#L72978)

  Начать {put,get}_varm

  **Форма вызова [`nc_put_varm_text`](../../docs/core_catalog/bindings/document.lm2#L72978):**

  ```lm2
  document.netcdf\netcdf\nc_put_varm_text(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_op)
  ```

  **Реализация C:** [dvarput.c:1251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=ru#line-1251)

  Источник: [netcdf.h:1616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1616) · [LMX adapter: document.lm2:72959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-72959) · [netcdf.h:1619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1619) · [LMX adapter: document.lm2:72959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-72959)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_54c7354e2366437e).

  <a id="reading-method-capi_54c7354e2366437e"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_put_varm_ubyte`](../../docs/core_catalog/bindings/document.lm2#L73049)

  **Форма вызова [`nc_put_varm_ubyte`](../../docs/core_catalog/bindings/document.lm2#L73049):**

  ```lm2
  document.netcdf\netcdf\nc_put_varm_ubyte(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_op)
  ```

  **Реализация C:** [dvarput.c:1330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=ru#line-1330)

  Источник: [netcdf.h:1929](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1929) · [LMX adapter: document.lm2:73030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-73030) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_85a7c08085c194a3).

  <a id="reading-method-capi_85a7c08085c194a3"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_put_varm_uchar`](../../docs/core_catalog/bindings/document.lm2#L73065)

  **Форма вызова [`nc_put_varm_uchar`](../../docs/core_catalog/bindings/document.lm2#L73065):**

  ```lm2
  document.netcdf\netcdf\nc_put_varm_uchar(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_op)
  ```

  **Реализация C:** [dvarput.c:1270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=ru#line-1270)

  Источник: [netcdf.h:1629](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1629) · [LMX adapter: document.lm2:73030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-73030) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_f84c178b3dcc7273).

  <a id="reading-method-capi_f84c178b3dcc7273"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_put_varm_uint`](../../docs/core_catalog/bindings/document.lm2#L72608)

  **Форма вызова [`nc_put_varm_uint`](../../docs/core_catalog/bindings/document.lm2#L72608):**

  ```lm2
  document.netcdf\netcdf\nc_put_varm_uint(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_op)
  ```

  **Реализация C:** [dvarput.c:1350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=ru#line-1350)

  Источник: [netcdf.h:1709](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1709) · [LMX adapter: document.lm2:72589](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-72589) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_4561601d1b3a8a95).

  <a id="reading-method-capi_4561601d1b3a8a95"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_put_varm_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L72813)

  **Форма вызова [`nc_put_varm_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L72813):**

  ```lm2
  document.netcdf\netcdf\nc_put_varm_ulonglong(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_op)
  ```

  **Реализация C:** [dvarput.c:1370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=ru#line-1370)

  Источник: [netcdf.h:1729](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1729) · [LMX adapter: document.lm2:72794](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-72794) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_260a51b0ca474002).

  <a id="reading-method-capi_260a51b0ca474002"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_put_varm_ushort`](../../docs/core_catalog/bindings/document.lm2#L72679)

  **Форма вызова [`nc_put_varm_ushort`](../../docs/core_catalog/bindings/document.lm2#L72679):**

  ```lm2
  document.netcdf\netcdf\nc_put_varm_ushort(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_op)
  ```

  **Реализация C:** [dvarput.c:1340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=ru#line-1340)

  Источник: [netcdf.h:1699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1699) · [LMX adapter: document.lm2:72660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-72660) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_9e1dcccbf8c75443).

  <a id="reading-method-capi_9e1dcccbf8c75443"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_bput_varm`](../../docs/core_catalog/bindings/document.lm2#L85433)

  **Форма вызова [`ncmpi_bput_varm`](../../docs/core_catalog/bindings/document.lm2#L85433):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_bput_varm(input_ncid input_varid input_start input_count input_stride input_imap input_op input_bufcount input_buftype input_req)
  ```

  Источник: [pnetcdf.h.in:3128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-3128) · [LMX adapter: document.lm2:85407](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-85407) · [var_getput.m4:376](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L376)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_72120e885fe2f110).

  <a id="reading-method-capi_72120e885fe2f110"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_bput_varm_double`](../../docs/core_catalog/bindings/document.lm2#L85050)

  **Форма вызова [`ncmpi_bput_varm_double`](../../docs/core_catalog/bindings/document.lm2#L85050):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_bput_varm_double(input_ncid input_varid input_start input_count input_stride input_imap input_op input_req)
  ```

  Источник: [pnetcdf.h.in:3159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-3159) · [LMX adapter: document.lm2:85030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-85030) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_e74429780c8db077).

  <a id="reading-method-capi_e74429780c8db077"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_bput_varm_float`](../../docs/core_catalog/bindings/document.lm2#L85092)

  **Форма вызова [`ncmpi_bput_varm_float`](../../docs/core_catalog/bindings/document.lm2#L85092):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_bput_varm_float(input_ncid input_varid input_start input_count input_stride input_imap input_op input_req)
  ```

  Источник: [pnetcdf.h.in:3154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-3154) · [LMX adapter: document.lm2:85072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-85072) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_88e121230bbf6071).

  <a id="reading-method-capi_88e121230bbf6071"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_bput_varm_int`](../../docs/core_catalog/bindings/document.lm2#L84938)

  **Форма вызова [`ncmpi_bput_varm_int`](../../docs/core_catalog/bindings/document.lm2#L84938):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_bput_varm_int(input_ncid input_varid input_start input_count input_stride input_imap input_op input_req)
  ```

  Источник: [pnetcdf.h.in:3149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-3149) · [LMX adapter: document.lm2:84918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-84918) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_0e5b706cecaad9e1).

  <a id="reading-method-capi_0e5b706cecaad9e1"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_bput_varm_long`](../../docs/core_catalog/bindings/document.lm2#L86655)

  **Форма вызова [`ncmpi_bput_varm_long`](../../docs/core_catalog/bindings/document.lm2#L86655):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_bput_varm_long(input_ncid input_varid input_start input_count input_stride input_imap input_op input_req)
  ```

  Источник: [pnetcdf.h.in:3241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-3241) · [LMX adapter: document.lm2:86635](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-86635) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_173d0afbc482baf6).

  <a id="reading-method-capi_173d0afbc482baf6"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_bput_varm_longlong`](../../docs/core_catalog/bindings/document.lm2#L84456)

  **Форма вызова [`ncmpi_bput_varm_longlong`](../../docs/core_catalog/bindings/document.lm2#L84456):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_bput_varm_longlong(input_ncid input_varid input_start input_count input_stride input_imap input_op input_req)
  ```

  Источник: [pnetcdf.h.in:3164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-3164) · [LMX adapter: document.lm2:84436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-84436) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_59bbd7fb05a342c6).

  <a id="reading-method-capi_59bbd7fb05a342c6"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_bput_varm_schar`](../../docs/core_catalog/bindings/document.lm2#L86158)

  **Форма вызова [`ncmpi_bput_varm_schar`](../../docs/core_catalog/bindings/document.lm2#L86158):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_bput_varm_schar(input_ncid input_varid input_start input_count input_stride input_imap input_op input_req)
  ```

  Источник: [pnetcdf.h.in:3134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-3134) · [LMX adapter: document.lm2:86138](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-86138) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_3eee8af9099d1860).

  <a id="reading-method-capi_3eee8af9099d1860"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_bput_varm_short`](../../docs/core_catalog/bindings/document.lm2#L84859)

  **Форма вызова [`ncmpi_bput_varm_short`](../../docs/core_catalog/bindings/document.lm2#L84859):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_bput_varm_short(input_ncid input_varid input_start input_count input_stride input_imap input_op input_req)
  ```

  Источник: [pnetcdf.h.in:3144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-3144) · [LMX adapter: document.lm2:84839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-84839) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_dd50f35baa9e1186).

  <a id="reading-method-capi_dd50f35baa9e1186"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_bput_varm_text`](../../docs/core_catalog/bindings/document.lm2#L86937)

  **Форма вызова [`ncmpi_bput_varm_text`](../../docs/core_catalog/bindings/document.lm2#L86937):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_bput_varm_text(input_ncid input_varid input_start input_count input_stride input_imap input_op input_req)
  ```

  Источник: [pnetcdf.h.in:3139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-3139) · [LMX adapter: document.lm2:86917](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-86917) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_7851fe71417a62a2).

  <a id="reading-method-capi_7851fe71417a62a2"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_bput_varm_uchar`](../../docs/core_catalog/bindings/document.lm2#L87039)

  **Форма вызова [`ncmpi_bput_varm_uchar`](../../docs/core_catalog/bindings/document.lm2#L87039):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_bput_varm_uchar(input_ncid input_varid input_start input_count input_stride input_imap input_op input_req)
  ```

  Источник: [pnetcdf.h.in:3223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-3223) · [LMX adapter: document.lm2:87019](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-87019) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_b8b42c7e6b0b1067).

  <a id="reading-method-capi_b8b42c7e6b0b1067"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_bput_varm_uint`](../../docs/core_catalog/bindings/document.lm2#L86316)

  **Форма вызова [`ncmpi_bput_varm_uint`](../../docs/core_catalog/bindings/document.lm2#L86316):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_bput_varm_uint(input_ncid input_varid input_start input_count input_stride input_imap input_op input_req)
  ```

  Источник: [pnetcdf.h.in:3235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-3235) · [LMX adapter: document.lm2:86296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-86296) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_75779c0b5b87360c).

  <a id="reading-method-capi_75779c0b5b87360c"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_bput_varm_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L87484)

  **Форма вызова [`ncmpi_bput_varm_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L87484):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_bput_varm_ulonglong(input_ncid input_varid input_start input_count input_stride input_imap input_op input_req)
  ```

  Источник: [pnetcdf.h.in:3246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-3246) · [LMX adapter: document.lm2:87464](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-87464) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_7e392ba4b673010f).

  <a id="reading-method-capi_7e392ba4b673010f"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_bput_varm_ushort`](../../docs/core_catalog/bindings/document.lm2#L86414)

  **Форма вызова [`ncmpi_bput_varm_ushort`](../../docs/core_catalog/bindings/document.lm2#L86414):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_bput_varm_ushort(input_ncid input_varid input_start input_count input_stride input_imap input_op input_req)
  ```

  Источник: [pnetcdf.h.in:3229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-3229) · [LMX adapter: document.lm2:86394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-86394) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_6592220b351ccedc).

  <a id="reading-method-capi_6592220b351ccedc"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_iput_varm`](../../docs/core_catalog/bindings/document.lm2#L85455)

  Начать {iput,iget,bput}_varm

  **Форма вызова [`ncmpi_iput_varm`](../../docs/core_catalog/bindings/document.lm2#L85455):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_iput_varm(input_ncid input_varid input_start input_count input_stride input_imap input_op input_bufcount input_buftype input_req)
  ```

  Источник: [pnetcdf.h.in:3042](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-3042) · [LMX adapter: document.lm2:85407](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-85407) · [pnetcdf.h.in:3045](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-3045) · [LMX adapter: document.lm2:85407](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-85407)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_f14d13823e960fcb).

  <a id="reading-method-capi_f14d13823e960fcb"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_iput_varm_double`](../../docs/core_catalog/bindings/document.lm2#L85067)

  **Форма вызова [`ncmpi_iput_varm_double`](../../docs/core_catalog/bindings/document.lm2#L85067):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_iput_varm_double(input_ncid input_varid input_start input_count input_stride input_imap input_op input_req)
  ```

  Источник: [pnetcdf.h.in:3077](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-3077) · [LMX adapter: document.lm2:85030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-85030) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_9062faf86811986e).

  <a id="reading-method-capi_9062faf86811986e"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_iput_varm_float`](../../docs/core_catalog/bindings/document.lm2#L85109)

  **Форма вызова [`ncmpi_iput_varm_float`](../../docs/core_catalog/bindings/document.lm2#L85109):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_iput_varm_float(input_ncid input_varid input_start input_count input_stride input_imap input_op input_req)
  ```

  Источник: [pnetcdf.h.in:3072](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-3072) · [LMX adapter: document.lm2:85072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-85072) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_9972d62d98659cef).

  <a id="reading-method-capi_9972d62d98659cef"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_iput_varm_int`](../../docs/core_catalog/bindings/document.lm2#L84955)

  **Форма вызова [`ncmpi_iput_varm_int`](../../docs/core_catalog/bindings/document.lm2#L84955):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_iput_varm_int(input_ncid input_varid input_start input_count input_stride input_imap input_op input_req)
  ```

  Источник: [pnetcdf.h.in:3067](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-3067) · [LMX adapter: document.lm2:84918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-84918) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_c173c77e4fa37f3d).

  <a id="reading-method-capi_c173c77e4fa37f3d"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_iput_varm_long`](../../docs/core_catalog/bindings/document.lm2#L86672)

  **Форма вызова [`ncmpi_iput_varm_long`](../../docs/core_catalog/bindings/document.lm2#L86672):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_iput_varm_long(input_ncid input_varid input_start input_count input_stride input_imap input_op input_req)
  ```

  Источник: [pnetcdf.h.in:3187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-3187) · [LMX adapter: document.lm2:86635](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-86635) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_99df27f8d3f2b2fa).

  <a id="reading-method-capi_99df27f8d3f2b2fa"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_iput_varm_longlong`](../../docs/core_catalog/bindings/document.lm2#L84473)

  **Форма вызова [`ncmpi_iput_varm_longlong`](../../docs/core_catalog/bindings/document.lm2#L84473):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_iput_varm_longlong(input_ncid input_varid input_start input_count input_stride input_imap input_op input_req)
  ```

  Источник: [pnetcdf.h.in:3082](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-3082) · [LMX adapter: document.lm2:84436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-84436) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_8765d449d0a3e12f).

  <a id="reading-method-capi_8765d449d0a3e12f"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_iput_varm_schar`](../../docs/core_catalog/bindings/document.lm2#L86175)

  **Форма вызова [`ncmpi_iput_varm_schar`](../../docs/core_catalog/bindings/document.lm2#L86175):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_iput_varm_schar(input_ncid input_varid input_start input_count input_stride input_imap input_op input_req)
  ```

  Источник: [pnetcdf.h.in:3051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-3051) · [LMX adapter: document.lm2:86138](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-86138) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_399ef0ea3e97df79).

  <a id="reading-method-capi_399ef0ea3e97df79"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_iput_varm_short`](../../docs/core_catalog/bindings/document.lm2#L84876)

  **Форма вызова [`ncmpi_iput_varm_short`](../../docs/core_catalog/bindings/document.lm2#L84876):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_iput_varm_short(input_ncid input_varid input_start input_count input_stride input_imap input_op input_req)
  ```

  Источник: [pnetcdf.h.in:3062](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-3062) · [LMX adapter: document.lm2:84839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-84839) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_a18d414551dfa268).

  <a id="reading-method-capi_a18d414551dfa268"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_iput_varm_text`](../../docs/core_catalog/bindings/document.lm2#L86954)

  **Форма вызова [`ncmpi_iput_varm_text`](../../docs/core_catalog/bindings/document.lm2#L86954):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_iput_varm_text(input_ncid input_varid input_start input_count input_stride input_imap input_op input_req)
  ```

  Источник: [pnetcdf.h.in:3057](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-3057) · [LMX adapter: document.lm2:86917](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-86917) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_c205a40b29f96c2a).

  <a id="reading-method-capi_c205a40b29f96c2a"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_iput_varm_uchar`](../../docs/core_catalog/bindings/document.lm2#L87057)

  type пропуска: uchar, ubyte, ushort, uint, long, ulonglong string.

  **Форма вызова [`ncmpi_iput_varm_uchar`](../../docs/core_catalog/bindings/document.lm2#L87057):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_iput_varm_uchar(input_ncid input_varid input_start input_count input_stride input_imap input_op input_req)
  ```

  Источник: [pnetcdf.h.in:3169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-3169) · [LMX adapter: document.lm2:87019](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-87019) · [pnetcdf.h.in:3172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-3172) · [LMX adapter: document.lm2:87019](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-87019)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_39a0f3a42032abbe).

  <a id="reading-method-capi_39a0f3a42032abbe"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_iput_varm_uint`](../../docs/core_catalog/bindings/document.lm2#L86333)

  **Форма вызова [`ncmpi_iput_varm_uint`](../../docs/core_catalog/bindings/document.lm2#L86333):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_iput_varm_uint(input_ncid input_varid input_start input_count input_stride input_imap input_op input_req)
  ```

  Источник: [pnetcdf.h.in:3182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-3182) · [LMX adapter: document.lm2:86296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-86296) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_835ecadd2c6d0555).

  <a id="reading-method-capi_835ecadd2c6d0555"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_iput_varm_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L87501)

  **Форма вызова [`ncmpi_iput_varm_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L87501):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_iput_varm_ulonglong(input_ncid input_varid input_start input_count input_stride input_imap input_op input_req)
  ```

  Источник: [pnetcdf.h.in:3192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-3192) · [LMX adapter: document.lm2:87464](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-87464) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_01f5f9975ae81e52).

  <a id="reading-method-capi_01f5f9975ae81e52"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_iput_varm_ushort`](../../docs/core_catalog/bindings/document.lm2#L86431)

  **Форма вызова [`ncmpi_iput_varm_ushort`](../../docs/core_catalog/bindings/document.lm2#L86431):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_iput_varm_ushort(input_ncid input_varid input_start input_count input_stride input_imap input_op input_req)
  ```

  Источник: [pnetcdf.h.in:3177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-3177) · [LMX adapter: document.lm2:86394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-86394) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_2a8691f3d2d09c94).

  <a id="reading-method-capi_2a8691f3d2d09c94"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

### Вся переменная

Варианты с _all в PnetCDF являются коллективными; iget/iput возвращают запрос для последующего завершения.

| Аргументы | Назначение и использование |
| --- | --- |
| `ncid`, `varid` | Идентификатор файла/группы и, при работе с данными, переменной. Суффиксы in/out различают источник и назначение копирования. |
| `op` | Источник записи: буфер значений или массив буферов. Типизированный вариант задаёт представление исходных элементов в памяти. |
| `bufcount`, `buftype` | Обобщённый PnetCDF-интерфейс описывает память количеством и MPI datatype; filetype задаёт расположение данных в файле для vard. |
| `req` | Получает идентификатор неблокирующего запроса. Его передают wait/wait_all; используемый запросом буфер сохраняют до завершения. |

- [`document.netcdf\nc_put_var`](../../docs/core_catalog/bindings/document.lm2#L74662)

  Напишите целую переменную любого type.

  **Форма вызова [`nc_put_var`](../../docs/core_catalog/bindings/document.lm2#L74662):**

  ```lm2
  document.netcdf\netcdf\nc_put_var(input_ncid input_varid input_op)
  ```

  <a id="worked-capi_fbb74916c051a8c7"></a>
  **Пример на LMX · `nc_put_var`**

  Проверим, успешно ли завершился вызов `nc_put_var`.

  ```lm2
  int:
      status := document.netcdf\netcdf\nc_put_var(ncid varid op), succeeded := status = 0
  ```

  При успехе получим 1. При ошибке исходный код остаётся в `status`, по нему можно уточнить причину.

  **Реализация C:** [dvarput.c:922](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=ru#line-922)

  Источник: [netcdf.h:896](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-896) · [LMX adapter: document.lm2:74653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-74653) · [netcdf.h:898](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-898) · [LMX adapter: document.lm2:74653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-74653)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_fbb74916c051a8c7).

  <a id="reading-method-capi_fbb74916c051a8c7"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_put_var_double`](../../docs/core_catalog/bindings/document.lm2#L71926)

  **Форма вызова [`nc_put_var_double`](../../docs/core_catalog/bindings/document.lm2#L71926):**

  ```lm2
  document.netcdf\netcdf\nc_put_var_double(input_ncid input_varid input_op)
  ```

  **Реализация C:** [dvarput.c:970](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=ru#line-970)

  Источник: [netcdf.h:1794](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1794) · [LMX adapter: document.lm2:71918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-71918) · [dvarget.c:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=ru#line-113)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_1242e5a89d5a12ff).

  <a id="reading-method-capi_1242e5a89d5a12ff"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_put_var_float`](../../docs/core_catalog/bindings/document.lm2#L71939)

  **Форма вызова [`nc_put_var_float`](../../docs/core_catalog/bindings/document.lm2#L71939):**

  ```lm2
  document.netcdf\netcdf\nc_put_var_float(input_ncid input_varid input_op)
  ```

  **Реализация C:** [dvarput.c:964](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=ru#line-964)

  Источник: [netcdf.h:1788](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1788) · [LMX adapter: document.lm2:71931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-71931) · [dvarget.c:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=ru#line-113)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_c0b6619bd583fc5b).

  <a id="reading-method-capi_c0b6619bd583fc5b"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_put_var_int`](../../docs/core_catalog/bindings/document.lm2#L71952)

  **Форма вызова [`nc_put_var_int`](../../docs/core_catalog/bindings/document.lm2#L71952):**

  ```lm2
  document.netcdf\netcdf\nc_put_var_int(input_ncid input_varid input_op)
  ```

  **Реализация C:** [dvarput.c:952](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=ru#line-952)

  Источник: [netcdf.h:1776](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1776) · [LMX adapter: document.lm2:71944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-71944) · [dvarget.c:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=ru#line-113)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_2efa108038890ad2).

  <a id="reading-method-capi_2efa108038890ad2"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

  <a id="scenario-more_data_netcdf_values"></a>
  **Сохранить измерения в классическом netCDF**

  Опишем размерность sample длиной три и целочисленную переменную readings. После nc_enddef файл переходит от описания структуры к записи значений.

  ```lm3
  include: "../bindings/document.lm2"
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/scientific_formats_netcdf.lm2"

  NetcdfValues:
      return: int
      run:
          int: file dimension variable
          [3]int:
              input := [5, 10, 15]
              output
          standard.assert(document.netcdf\nc_create("readings.nc", scientific_formats_netcdf.NC_CLOBBER(), @file) = scientific_formats_netcdf.NC_NOERR())
          standard.assert(document.netcdf\nc_def_dim(file, "sample", 3, @dimension) = scientific_formats_netcdf.NC_NOERR())
          standard.assert(document.netcdf\nc_def_var(file, "readings", scientific_formats_netcdf.NC_INT(), 1, @dimension, @variable) = scientific_formats_netcdf.NC_NOERR())
          standard.assert(document.netcdf\nc_enddef(file) = scientific_formats_netcdf.NC_NOERR())
          standard.assert(document.netcdf\nc_put_var_int(file, variable, @input[0]) = scientific_formats_netcdf.NC_NOERR())
          standard.assert(document.netcdf\nc_close(file) = scientific_formats_netcdf.NC_NOERR())
          standard.assert(document.netcdf\nc_open("readings.nc", scientific_formats_netcdf.NC_NOWRITE(), @file) = scientific_formats_netcdf.NC_NOERR())
          standard.assert(document.netcdf\nc_inq_varid(file, "readings", @variable) = scientific_formats_netcdf.NC_NOERR())
          standard.assert(document.netcdf\nc_get_var_int(file, variable, @output[0]) = scientific_formats_netcdf.NC_NOERR())
          standard.assert(standard.memcmp(@input[0], @output[0], 3 * sizeof(input[0])) = 0)
          standard.assert(document.netcdf\nc_close(file) = scientific_formats_netcdf.NC_NOERR() && standard.remove("readings.nc") = 0)
          standard.puts("netCDF readings: 5, 10, 15")
          return: 0
  ```

  Повторное открытие находит переменную по имени и восстанавливает 5, 10, 15. После сравнения массивов закроем и удалим файл.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_netcdf_values.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_netcdf_values.lm3&lang=ru&ref=main#line-1)

- [`document.netcdf\nc_put_var_long`](../../docs/core_catalog/bindings/document.lm2#L71965)

  **Форма вызова [`nc_put_var_long`](../../docs/core_catalog/bindings/document.lm2#L71965):**

  ```lm2
  document.netcdf\netcdf\nc_put_var_long(input_ncid input_varid input_op)
  ```

  **Реализация C:** [dvarput.c:958](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=ru#line-958)

  Источник: [netcdf.h:1782](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1782) · [LMX adapter: document.lm2:71957](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-71957) · [dvarget.c:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=ru#line-113)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_ecc50dd14c949114).

  <a id="reading-method-capi_ecc50dd14c949114"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_put_var_longlong`](../../docs/core_catalog/bindings/document.lm2#L72118)

  **Форма вызова [`nc_put_var_longlong`](../../docs/core_catalog/bindings/document.lm2#L72118):**

  ```lm2
  document.netcdf\netcdf\nc_put_var_longlong(input_ncid input_varid input_op)
  ```

  **Реализация C:** [dvarput.c:994](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=ru#line-994)

  Источник: [netcdf.h:1812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1812) · [LMX adapter: document.lm2:72110](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-72110) · [dvarget.c:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=ru#line-113)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_7006effbc3cf1be1).

  <a id="reading-method-capi_7006effbc3cf1be1"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_put_var_schar`](../../docs/core_catalog/bindings/document.lm2#L72131)

  **Форма вызова [`nc_put_var_schar`](../../docs/core_catalog/bindings/document.lm2#L72131):**

  ```lm2
  document.netcdf\netcdf\nc_put_var_schar(input_ncid input_varid input_op)
  ```

  **Реализация C:** [dvarput.c:934](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=ru#line-934)

  Источник: [netcdf.h:1764](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1764) · [LMX adapter: document.lm2:72123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-72123) · [dvarget.c:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=ru#line-113)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_475a97cb4a6fdeaa).

  <a id="reading-method-capi_475a97cb4a6fdeaa"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_put_var_short`](../../docs/core_catalog/bindings/document.lm2#L72144)

  **Форма вызова [`nc_put_var_short`](../../docs/core_catalog/bindings/document.lm2#L72144):**

  ```lm2
  document.netcdf\netcdf\nc_put_var_short(input_ncid input_varid input_op)
  ```

  **Реализация C:** [dvarput.c:946](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=ru#line-946)

  Источник: [netcdf.h:1770](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1770) · [LMX adapter: document.lm2:72136](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-72136) · [dvarget.c:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=ru#line-113)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_ac76c64d3b9296dd).

  <a id="reading-method-capi_ac76c64d3b9296dd"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_put_var_string`](../../docs/core_catalog/bindings/document.lm2#L71490)

  **Форма вызова [`nc_put_var_string`](../../docs/core_catalog/bindings/document.lm2#L71490):**

  ```lm2
  document.netcdf\netcdf\nc_put_var_string(input_ncid input_varid input_op)
  ```

  **Реализация C:** [dvarput.c:1006](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=ru#line-1006)

  Источник: [netcdf.h:1824](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1824) · [LMX adapter: document.lm2:71482](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-71482) · [dvarget.c:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=ru#line-113)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_f740ee1176140d21).

  <a id="reading-method-capi_f740ee1176140d21"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_put_var_text`](../../docs/core_catalog/bindings/document.lm2#L71085)

  Начать {put,get}_var

  **Форма вызова [`nc_put_var_text`](../../docs/core_catalog/bindings/document.lm2#L71085):**

  ```lm2
  document.netcdf\netcdf\nc_put_var_text(input_ncid input_varid input_op)
  ```

  **Реализация C:** [dvarput.c:928](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=ru#line-928)

  Источник: [netcdf.h:1749](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1749) · [LMX adapter: document.lm2:71076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-71076) · [netcdf.h:1752](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1752) · [LMX adapter: document.lm2:71076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-71076)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_5890863367ed3b36).

  <a id="reading-method-capi_5890863367ed3b36"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_put_var_ubyte`](../../docs/core_catalog/bindings/document.lm2#L74598)

  **Форма вызова [`nc_put_var_ubyte`](../../docs/core_catalog/bindings/document.lm2#L74598):**

  ```lm2
  document.netcdf\netcdf\nc_put_var_ubyte(input_ncid input_varid input_op)
  ```

  **Реализация C:** [dvarput.c:976](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=ru#line-976)

  Источник: [netcdf.h:1937](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1937) · [LMX adapter: document.lm2:74589](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-74589) · [dvarget.c:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=ru#line-113)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_c8b8bccd2667545f).

  <a id="reading-method-capi_c8b8bccd2667545f"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_put_var_uchar`](../../docs/core_catalog/bindings/document.lm2#L74606)

  **Форма вызова [`nc_put_var_uchar`](../../docs/core_catalog/bindings/document.lm2#L74606):**

  ```lm2
  document.netcdf\netcdf\nc_put_var_uchar(input_ncid input_varid input_op)
  ```

  **Реализация C:** [dvarput.c:940](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=ru#line-940)

  Источник: [netcdf.h:1758](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1758) · [LMX adapter: document.lm2:74589](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-74589) · [dvarget.c:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=ru#line-113)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_35f6559489961d68).

  <a id="reading-method-capi_35f6559489961d68"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_put_var_uint`](../../docs/core_catalog/bindings/document.lm2#L74620)

  **Форма вызова [`nc_put_var_uint`](../../docs/core_catalog/bindings/document.lm2#L74620):**

  ```lm2
  document.netcdf\netcdf\nc_put_var_uint(input_ncid input_varid input_op)
  ```

  **Реализация C:** [dvarput.c:988](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=ru#line-988)

  Источник: [netcdf.h:1806](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1806) · [LMX adapter: document.lm2:74611](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-74611) · [dvarget.c:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=ru#line-113)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_090f058fefb61fd2).

  <a id="reading-method-capi_090f058fefb61fd2"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_put_var_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L74634)

  **Форма вызова [`nc_put_var_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L74634):**

  ```lm2
  document.netcdf\netcdf\nc_put_var_ulonglong(input_ncid input_varid input_op)
  ```

  **Реализация C:** [dvarput.c:1000](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=ru#line-1000)

  Источник: [netcdf.h:1818](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1818) · [LMX adapter: document.lm2:74625](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-74625) · [dvarget.c:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=ru#line-113)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_ec372efccb0ca21b).

  <a id="reading-method-capi_ec372efccb0ca21b"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_put_var_ushort`](../../docs/core_catalog/bindings/document.lm2#L74648)

  **Форма вызова [`nc_put_var_ushort`](../../docs/core_catalog/bindings/document.lm2#L74648):**

  ```lm2
  document.netcdf\netcdf\nc_put_var_ushort(input_ncid input_varid input_op)
  ```

  **Реализация C:** [dvarput.c:982](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=ru#line-982)

  Источник: [netcdf.h:1800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1800) · [LMX adapter: document.lm2:74639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-74639) · [dvarget.c:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=ru#line-113)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_b4c06a52b498625a).

  <a id="reading-method-capi_b4c06a52b498625a"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_bput_var`](../../docs/core_catalog/bindings/document.lm2#L80264)

  **Форма вызова [`ncmpi_bput_var`](../../docs/core_catalog/bindings/document.lm2#L80264):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_bput_var(input_ncid input_varid input_op input_bufcount input_buftype input_req)
  ```

  Источник: [pnetcdf.h.in:2588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2588) · [LMX adapter: document.lm2:80247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-80247) · [var_getput.m4:376](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L376)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_119393e41b132389).

  <a id="reading-method-capi_119393e41b132389"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_bput_var_double`](../../docs/core_catalog/bindings/document.lm2#L79750)

  **Форма вызова [`ncmpi_bput_var_double`](../../docs/core_catalog/bindings/document.lm2#L79750):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_bput_var_double(input_ncid input_varid input_op input_req)
  ```

  Источник: [pnetcdf.h.in:2607](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2607) · [LMX adapter: document.lm2:79739](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-79739) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_91cea71f013a7f1e).

  <a id="reading-method-capi_91cea71f013a7f1e"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_bput_var_float`](../../docs/core_catalog/bindings/document.lm2#L79795)

  **Форма вызова [`ncmpi_bput_var_float`](../../docs/core_catalog/bindings/document.lm2#L79795):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_bput_var_float(input_ncid input_varid input_op input_req)
  ```

  Источник: [pnetcdf.h.in:2604](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2604) · [LMX adapter: document.lm2:79784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-79784) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_03b2b3e1f3a652df).

  <a id="reading-method-capi_03b2b3e1f3a652df"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_bput_var_int`](../../docs/core_catalog/bindings/document.lm2#L79840)

  **Форма вызова [`ncmpi_bput_var_int`](../../docs/core_catalog/bindings/document.lm2#L79840):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_bput_var_int(input_ncid input_varid input_op input_req)
  ```

  Источник: [pnetcdf.h.in:2601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2601) · [LMX adapter: document.lm2:79829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-79829) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_486d7629e115fda4).

  <a id="reading-method-capi_486d7629e115fda4"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_bput_var_long`](../../docs/core_catalog/bindings/document.lm2#L79885)

  **Форма вызова [`ncmpi_bput_var_long`](../../docs/core_catalog/bindings/document.lm2#L79885):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_bput_var_long(input_ncid input_varid input_op input_req)
  ```

  Источник: [pnetcdf.h.in:2656](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2656) · [LMX adapter: document.lm2:79874](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-79874) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_8b494e186d074360).

  <a id="reading-method-capi_8b494e186d074360"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_bput_var_longlong`](../../docs/core_catalog/bindings/document.lm2#L79930)

  **Форма вызова [`ncmpi_bput_var_longlong`](../../docs/core_catalog/bindings/document.lm2#L79930):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_bput_var_longlong(input_ncid input_varid input_op input_req)
  ```

  Источник: [pnetcdf.h.in:2610](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2610) · [LMX adapter: document.lm2:79919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-79919) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_ee1d71415845e46f).

  <a id="reading-method-capi_ee1d71415845e46f"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_bput_var_schar`](../../docs/core_catalog/bindings/document.lm2#L79975)

  **Форма вызова [`ncmpi_bput_var_schar`](../../docs/core_catalog/bindings/document.lm2#L79975):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_bput_var_schar(input_ncid input_varid input_op input_req)
  ```

  Источник: [pnetcdf.h.in:2592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2592) · [LMX adapter: document.lm2:79964](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-79964) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_1b2d85e0ddadba8b).

  <a id="reading-method-capi_1b2d85e0ddadba8b"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_bput_var_short`](../../docs/core_catalog/bindings/document.lm2#L80020)

  **Форма вызова [`ncmpi_bput_var_short`](../../docs/core_catalog/bindings/document.lm2#L80020):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_bput_var_short(input_ncid input_varid input_op input_req)
  ```

  Источник: [pnetcdf.h.in:2598](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2598) · [LMX adapter: document.lm2:80009](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-80009) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_e2c480355caab966).

  <a id="reading-method-capi_e2c480355caab966"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_bput_var_text`](../../docs/core_catalog/bindings/document.lm2#L79544)

  **Форма вызова [`ncmpi_bput_var_text`](../../docs/core_catalog/bindings/document.lm2#L79544):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_bput_var_text(input_ncid input_varid input_op input_req)
  ```

  Источник: [pnetcdf.h.in:2595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2595) · [LMX adapter: document.lm2:79533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-79533) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_c91eb8128f270e18).

  <a id="reading-method-capi_c91eb8128f270e18"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_bput_var_uchar`](../../docs/core_catalog/bindings/document.lm2#L80066)

  **Форма вызова [`ncmpi_bput_var_uchar`](../../docs/core_catalog/bindings/document.lm2#L80066):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_bput_var_uchar(input_ncid input_varid input_op input_req)
  ```

  Источник: [pnetcdf.h.in:2647](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2647) · [LMX adapter: document.lm2:80055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-80055) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_8bc6dd4599f6d08f).

  <a id="reading-method-capi_8bc6dd4599f6d08f"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_bput_var_uint`](../../docs/core_catalog/bindings/document.lm2#L80112)

  **Форма вызова [`ncmpi_bput_var_uint`](../../docs/core_catalog/bindings/document.lm2#L80112):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_bput_var_uint(input_ncid input_varid input_op input_req)
  ```

  Источник: [pnetcdf.h.in:2653](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2653) · [LMX adapter: document.lm2:80101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-80101) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_156ce377c7ef96b5).

  <a id="reading-method-capi_156ce377c7ef96b5"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_bput_var_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L80157)

  **Форма вызова [`ncmpi_bput_var_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L80157):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_bput_var_ulonglong(input_ncid input_varid input_op input_req)
  ```

  Источник: [pnetcdf.h.in:2659](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2659) · [LMX adapter: document.lm2:80146](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-80146) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_068e1f47e78e88d7).

  <a id="reading-method-capi_068e1f47e78e88d7"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_bput_var_ushort`](../../docs/core_catalog/bindings/document.lm2#L80202)

  **Форма вызова [`ncmpi_bput_var_ushort`](../../docs/core_catalog/bindings/document.lm2#L80202):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_bput_var_ushort(input_ncid input_varid input_op input_req)
  ```

  Источник: [pnetcdf.h.in:2650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2650) · [LMX adapter: document.lm2:80191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-80191) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_f9b6efe21676cbb8).

  <a id="reading-method-capi_f9b6efe21676cbb8"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_iput_var`](../../docs/core_catalog/bindings/document.lm2#L80278)

  Начать {iput,iget,bput}_var

  **Форма вызова [`ncmpi_iput_var`](../../docs/core_catalog/bindings/document.lm2#L80278):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_iput_var(input_ncid input_varid input_op input_bufcount input_buftype input_req)
  ```

  Источник: [pnetcdf.h.in:2535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2535) · [LMX adapter: document.lm2:80247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-80247) · [pnetcdf.h.in:2538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2538) · [LMX adapter: document.lm2:80247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-80247)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_671ea1884b223e23).

  <a id="reading-method-capi_671ea1884b223e23"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_iput_var_double`](../../docs/core_catalog/bindings/document.lm2#L79759)

  **Форма вызова [`ncmpi_iput_var_double`](../../docs/core_catalog/bindings/document.lm2#L79759):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_iput_var_double(input_ncid input_varid input_op input_req)
  ```

  Источник: [pnetcdf.h.in:2557](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2557) · [LMX adapter: document.lm2:79739](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-79739) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_f369ffe235fede07).

  <a id="reading-method-capi_f369ffe235fede07"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_iput_var_float`](../../docs/core_catalog/bindings/document.lm2#L79804)

  **Форма вызова [`ncmpi_iput_var_float`](../../docs/core_catalog/bindings/document.lm2#L79804):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_iput_var_float(input_ncid input_varid input_op input_req)
  ```

  Источник: [pnetcdf.h.in:2554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2554) · [LMX adapter: document.lm2:79784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-79784) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_823241a51487afa0).

  <a id="reading-method-capi_823241a51487afa0"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_iput_var_int`](../../docs/core_catalog/bindings/document.lm2#L79849)

  **Форма вызова [`ncmpi_iput_var_int`](../../docs/core_catalog/bindings/document.lm2#L79849):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_iput_var_int(input_ncid input_varid input_op input_req)
  ```

  Источник: [pnetcdf.h.in:2551](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2551) · [LMX adapter: document.lm2:79829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-79829) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_7c4ec33667aa187c).

  <a id="reading-method-capi_7c4ec33667aa187c"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_iput_var_long`](../../docs/core_catalog/bindings/document.lm2#L79894)

  **Форма вызова [`ncmpi_iput_var_long`](../../docs/core_catalog/bindings/document.lm2#L79894):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_iput_var_long(input_ncid input_varid input_op input_req)
  ```

  Источник: [pnetcdf.h.in:2625](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2625) · [LMX adapter: document.lm2:79874](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-79874) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_c7955a768e811bdd).

  <a id="reading-method-capi_c7955a768e811bdd"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_iput_var_longlong`](../../docs/core_catalog/bindings/document.lm2#L79939)

  **Форма вызова [`ncmpi_iput_var_longlong`](../../docs/core_catalog/bindings/document.lm2#L79939):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_iput_var_longlong(input_ncid input_varid input_op input_req)
  ```

  Источник: [pnetcdf.h.in:2560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2560) · [LMX adapter: document.lm2:79919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-79919) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_a8a8f18297a3e663).

  <a id="reading-method-capi_a8a8f18297a3e663"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_iput_var_schar`](../../docs/core_catalog/bindings/document.lm2#L79984)

  **Форма вызова [`ncmpi_iput_var_schar`](../../docs/core_catalog/bindings/document.lm2#L79984):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_iput_var_schar(input_ncid input_varid input_op input_req)
  ```

  Источник: [pnetcdf.h.in:2542](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2542) · [LMX adapter: document.lm2:79964](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-79964) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_062f1b9166e9cbe8).

  <a id="reading-method-capi_062f1b9166e9cbe8"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_iput_var_short`](../../docs/core_catalog/bindings/document.lm2#L80029)

  **Форма вызова [`ncmpi_iput_var_short`](../../docs/core_catalog/bindings/document.lm2#L80029):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_iput_var_short(input_ncid input_varid input_op input_req)
  ```

  Источник: [pnetcdf.h.in:2548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2548) · [LMX adapter: document.lm2:80009](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-80009) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_44d787fad23388c7).

  <a id="reading-method-capi_44d787fad23388c7"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_iput_var_text`](../../docs/core_catalog/bindings/document.lm2#L79553)

  **Форма вызова [`ncmpi_iput_var_text`](../../docs/core_catalog/bindings/document.lm2#L79553):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_iput_var_text(input_ncid input_varid input_op input_req)
  ```

  Источник: [pnetcdf.h.in:2545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2545) · [LMX adapter: document.lm2:79533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-79533) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_e6c4c4bd3f75de9e).

  <a id="reading-method-capi_e6c4c4bd3f75de9e"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_iput_var_uchar`](../../docs/core_catalog/bindings/document.lm2#L80076)

  type пропуска: uchar, ubyte, ushort, uint, long, ulonglong string.

  **Форма вызова [`ncmpi_iput_var_uchar`](../../docs/core_catalog/bindings/document.lm2#L80076):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_iput_var_uchar(input_ncid input_varid input_op input_req)
  ```

  Источник: [pnetcdf.h.in:2613](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2613) · [LMX adapter: document.lm2:80055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-80055) · [pnetcdf.h.in:2616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2616) · [LMX adapter: document.lm2:80055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-80055)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_b7eb930cd1242750).

  <a id="reading-method-capi_b7eb930cd1242750"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_iput_var_uint`](../../docs/core_catalog/bindings/document.lm2#L80121)

  **Форма вызова [`ncmpi_iput_var_uint`](../../docs/core_catalog/bindings/document.lm2#L80121):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_iput_var_uint(input_ncid input_varid input_op input_req)
  ```

  Источник: [pnetcdf.h.in:2622](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2622) · [LMX adapter: document.lm2:80101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-80101) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_58a94560a5967373).

  <a id="reading-method-capi_58a94560a5967373"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_iput_var_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L80166)

  **Форма вызова [`ncmpi_iput_var_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L80166):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_iput_var_ulonglong(input_ncid input_varid input_op input_req)
  ```

  Источник: [pnetcdf.h.in:2628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2628) · [LMX adapter: document.lm2:80146](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-80146) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_2cd2ded52ea533ba).

  <a id="reading-method-capi_2cd2ded52ea533ba"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_iput_var_ushort`](../../docs/core_catalog/bindings/document.lm2#L80211)

  **Форма вызова [`ncmpi_iput_var_ushort`](../../docs/core_catalog/bindings/document.lm2#L80211):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_iput_var_ushort(input_ncid input_varid input_op input_req)
  ```

  Источник: [pnetcdf.h.in:2619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2619) · [LMX adapter: document.lm2:80191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-80191) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_b0e8425cb102d0ed).

  <a id="reading-method-capi_b0e8425cb102d0ed"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

### Переменная длина, cache и интерфейсы форматов

| Аргументы | Назначение и использование |
| --- | --- |
| `ncid` | Идентификатор файла/группы и, при работе с данными, переменной. Суффиксы in/out различают источник и назначение копирования. |
| `typeid1` | Тип хранимого или передаваемого значения. Аргументы с окончанием p возвращают идентификатор типа там, где метод его создаёт/запрашивает. |
| `vlen_element`, `len`, `data`, `typeid1` | Variable-length значение, число его элементов и данные. get_vlen_element читает содержимое, put_vlen_element формирует значение заданного типа. |
| `arg1`, `arg2`, `arg3`, `arg4`, `arg5` | В сигнатурах NC_NOTNC4_get/put_vlen_element позиции arg1–5 соответствуют ncid, typeid1, vlen_element, len и data. У get len передаётся как место результата, у put — как число элементов. |

- [`document.netcdf\NC_NOTNC4_put_vlen_element`](../../docs/core_catalog/bindings/document.lm2#L74875)

  Не реализовано для таблицы отправки.

  **Результат:** ::NC_ENOTNC4 Не файл netCDF-4 .

  **Форма вызова [`NC_NOTNC4_put_vlen_element`](../../docs/core_catalog/bindings/document.lm2#L74875):**

  ```lm2
  document.netcdf\netcdf\NC_NOTNC4_put_vlen_element(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
  ```

  **Реализация C:** [dnotnc4.c:417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=ru#line-417)

  Источник: [dnotnc4.c:404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=ru#line-404) · [netcdf_dispatch.h.in:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_dispatch.h.in&lang=ru#line-207) · [LMX adapter: document.lm2:74861](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-74861)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_75c2c788e1ed3430).

  <a id="reading-method-capi_75c2c788e1ed3430"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_put_vlen_element`](../../docs/core_catalog/bindings/document.lm2#L74895)

  Поместите или получите один элемент в array vlen.

  **Результат:** ::NC_NOERR Нет ошибок.
  ::NC_EBADID Неверный `ncid`.
  ::NC_EBADTYPE Неверный идентификатор type.
  ::NC_ENOTNC4 Не включен файл netCDF-4  или классическая модель.
  ::NC_EHDFERR Об ошибке сообщил слой HDF5.
  ::NC_EPERM Попытка записи в файл, доступный read-only.

  **Форма вызова [`nc_put_vlen_element`](../../docs/core_catalog/bindings/document.lm2#L74895):**

  ```lm2
  document.netcdf\netcdf\nc_put_vlen_element(input_ncid input_typeid1 input_vlen_element input_len input_data)
  ```

  <a id="worked-capi_d846a8435725ec33"></a>
  **Пример на LMX · `nc_put_vlen_element`**

  Проверим, успешно ли завершился вызов `nc_put_vlen_element`.

  ```lm2
  int:
      status := document.netcdf\netcdf\nc_put_vlen_element(ncid typeid1 vlen_element len data)
      succeeded := status = 0
  ```

  При успехе получим 1. При ошибке исходный код остаётся в `status`, по нему можно уточнить причину.

  **Реализация C:** [dvlen.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvlen.c&lang=ru#line-150)

  Источник: [dvlen.c:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvlen.c&lang=ru#line-130) · [netcdf.h:829](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-829) · [LMX adapter: document.lm2:74879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-74879)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_d846a8435725ec33).

  <a id="reading-method-capi_d846a8435725ec33"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

[Все группы операторов](../operators.ru.md) · [Многомерные научные данные](document-netcdf.ru.md)
