# Чтение переменных — 1

Чтение переменных — библиотеки netCDF и PnetCDF.

[Все группы операторов](../operators.ru.md) · [Многомерные научные данные](document-netcdf.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\netcdf`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| netCDF | [Справка](../../docs/core_catalog/bindings/scientific_formats_netcdf.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L70224) | Чтение и запись научных массивов, размерностей, переменных и метаданных. |
| PnetCDF | [Справка](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L79809) | Параллельный NetCDF предоставляет метаданные научных массивов и ввод-вывод через файловые дескрипторы с поддержкой MPI. |

<a id="purpose-read"></a>
## Чтение переменных

Семейство выбирает область чтения: var — всю переменную, var1 — элемент, vara — прямоугольный блок, vars — блок с шагом, varm — блок с заданным размещением в памяти. Суффикс типа задаёт представление результата.

### Несколько переменных или областей

varn задаёт несколько прямоугольных областей, vard использует описание MPI, а mget/mput обрабатывают несколько переменных.

| Аргументы | Назначение и использование |
| --- | --- |
| `ncid`, `varid` | Идентификатор файла/группы и, при работе с данными, переменной. Суффиксы in/out различают источник и назначение копирования. |
| `ip` | Назначение чтения: буфер одной переменной или массив буферов для нескольких переменных. Типизированный суффикс выбирает представление элементов в памяти. |
| `starts`, `counts`, `num` | Indexp/start выбирает начальные координаты от 0, count — число элементов по каждой оси. Varn использует num пар starts/counts, mget/mput — num переменных из varids. |
| `bufcount`, `buftype`, `filetype` | Обобщённый PnetCDF-интерфейс описывает память количеством и MPI datatype; filetype задаёт расположение данных в файле для vard. |
| `req` | Получает идентификатор неблокирующего запроса. Его передают wait/wait_all; используемый запросом буфер сохраняют до завершения. |

- [`document\netcdf\ncmpi_get_vard`](../../docs/core_catalog/bindings/document.lm2#L80181)

  Начать {put,get}_vard

  **Форма вызова [`ncmpi_get_vard`](../../docs/core_catalog/bindings/document.lm2#L80181):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_vard(input_ncid input_varid input_filetype input_ip input_bufcount input_buftype)
  ```

  <a id="worked-capi_f2348fdc9e63b128"></a>
  **Пример на LMX · `ncmpi_get_vard`**

  Проверим, успешно ли завершился вызов `ncmpi_get_vard`.

  ```lm2
  int: status := document\netcdf\pnetcdf\ncmpi_get_vard(ncid varid filetype ip bufcount buftype)
  int: succeeded := status = 0
  ```

  При успехе получим 1. При ошибке исходный код остаётся в `status`, по нему можно уточнить причину.

  Источник: [pnetcdf.h.in:2325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2325) · [Адаптер LMX: document.lm2:80162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-80162) · [pnetcdf.h.in:2327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2327) · [Адаптер LMX: document.lm2:80162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-80162)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_f2348fdc9e63b128).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_vard_all`](../../docs/core_catalog/bindings/document.lm2#L80194)

  **Форма вызова [`ncmpi_get_vard_all`](../../docs/core_catalog/bindings/document.lm2#L80194):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_vard_all(input_ncid input_varid input_filetype input_ip input_bufcount input_buftype)
  ```

  Источник: [pnetcdf.h.in:2330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2330) · [Адаптер LMX: document.lm2:80162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-80162) · [var_getput.m4:376](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L376)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_9ae3d0e201e628dc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_varn`](../../docs/core_catalog/bindings/document.lm2#L81710)

  **Форма вызова [`ncmpi_get_varn`](../../docs/core_catalog/bindings/document.lm2#L81710):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_varn(input_ncid input_varid input_num input_starts input_counts input_ip input_bufcount input_buftype)
  ```

  Источник: [pnetcdf.h.in:2089](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2089) · [Адаптер LMX: document.lm2:81687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-81687) · [var_getput.m4:376](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L376)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_afb0539728a356a8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_varn_all`](../../docs/core_catalog/bindings/document.lm2#L81726)

  **Форма вызова [`ncmpi_get_varn_all`](../../docs/core_catalog/bindings/document.lm2#L81726):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_varn_all(input_ncid input_varid input_num input_starts input_counts input_ip input_bufcount input_buftype)
  ```

  Источник: [pnetcdf.h.in:2093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2093) · [Адаптер LMX: document.lm2:81687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-81687) · [var_getput.m4:376](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L376)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_8cd48eea3895bfb1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_varn_double`](../../docs/core_catalog/bindings/document.lm2#L82672)

  **Форма вызова [`ncmpi_get_varn_double`](../../docs/core_catalog/bindings/document.lm2#L82672):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_varn_double(input_ncid input_varid input_num input_starts input_counts input_ip)
  ```

  Источник: [pnetcdf.h.in:2256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2256) · [Адаптер LMX: document.lm2:82655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-82655) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_3da64b594d1f8ccf).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_varn_double_all`](../../docs/core_catalog/bindings/document.lm2#L82684)

  **Форма вызова [`ncmpi_get_varn_double_all`](../../docs/core_catalog/bindings/document.lm2#L82684):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_varn_double_all(input_ncid input_varid input_num input_starts input_counts input_ip)
  ```

  Источник: [pnetcdf.h.in:2260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2260) · [Адаптер LMX: document.lm2:82655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-82655) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_bdeedfb42ee677ee).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_varn_float`](../../docs/core_catalog/bindings/document.lm2#L82731)

  **Форма вызова [`ncmpi_get_varn_float`](../../docs/core_catalog/bindings/document.lm2#L82731):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_varn_float(input_ncid input_varid input_num input_starts input_counts input_ip)
  ```

  Источник: [pnetcdf.h.in:2247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2247) · [Адаптер LMX: document.lm2:82714](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-82714) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_9ec9a18fecf0ff5f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_varn_float_all`](../../docs/core_catalog/bindings/document.lm2#L82743)

  **Форма вызова [`ncmpi_get_varn_float_all`](../../docs/core_catalog/bindings/document.lm2#L82743):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_varn_float_all(input_ncid input_varid input_num input_starts input_counts input_ip)
  ```

  Источник: [pnetcdf.h.in:2251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2251) · [Адаптер LMX: document.lm2:82714](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-82714) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_5d5858ae1d8140a4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_varn_int`](../../docs/core_catalog/bindings/document.lm2#L82790)

  **Форма вызова [`ncmpi_get_varn_int`](../../docs/core_catalog/bindings/document.lm2#L82790):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_varn_int(input_ncid input_varid input_num input_starts input_counts input_ip)
  ```

  Источник: [pnetcdf.h.in:2238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2238) · [Адаптер LMX: document.lm2:82773](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-82773) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_4eea748245024060).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_varn_int_all`](../../docs/core_catalog/bindings/document.lm2#L82802)

  **Форма вызова [`ncmpi_get_varn_int_all`](../../docs/core_catalog/bindings/document.lm2#L82802):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_varn_int_all(input_ncid input_varid input_num input_starts input_counts input_ip)
  ```

  Источник: [pnetcdf.h.in:2242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2242) · [Адаптер LMX: document.lm2:82773](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-82773) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_891cfcda9eafdbd9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_varn_long`](../../docs/core_catalog/bindings/document.lm2#L82849)

  **Форма вызова [`ncmpi_get_varn_long`](../../docs/core_catalog/bindings/document.lm2#L82849):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_varn_long(input_ncid input_varid input_num input_starts input_counts input_ip)
  ```

  Источник: [pnetcdf.h.in:2304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2304) · [Адаптер LMX: document.lm2:82832](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-82832) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_26c366c73860dc62).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_varn_long_all`](../../docs/core_catalog/bindings/document.lm2#L82861)

  **Форма вызова [`ncmpi_get_varn_long_all`](../../docs/core_catalog/bindings/document.lm2#L82861):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_varn_long_all(input_ncid input_varid input_num input_starts input_counts input_ip)
  ```

  Источник: [pnetcdf.h.in:2308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2308) · [Адаптер LMX: document.lm2:82832](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-82832) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_3ae590a16f905af6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_varn_longlong`](../../docs/core_catalog/bindings/document.lm2#L82908)

  **Форма вызова [`ncmpi_get_varn_longlong`](../../docs/core_catalog/bindings/document.lm2#L82908):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_varn_longlong(input_ncid input_varid input_num input_starts input_counts input_ip)
  ```

  Источник: [pnetcdf.h.in:2265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2265) · [Адаптер LMX: document.lm2:82891](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-82891) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_a7056f378fad99a5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_varn_longlong_all`](../../docs/core_catalog/bindings/document.lm2#L82920)

  **Форма вызова [`ncmpi_get_varn_longlong_all`](../../docs/core_catalog/bindings/document.lm2#L82920):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_varn_longlong_all(input_ncid input_varid input_num input_starts input_counts input_ip)
  ```

  Источник: [pnetcdf.h.in:2269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2269) · [Адаптер LMX: document.lm2:82891](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-82891) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_480ff2d3e62d22f8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_varn_schar`](../../docs/core_catalog/bindings/document.lm2#L82967)

  **Форма вызова [`ncmpi_get_varn_schar`](../../docs/core_catalog/bindings/document.lm2#L82967):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_varn_schar(input_ncid input_varid input_num input_starts input_counts input_ip)
  ```

  Источник: [pnetcdf.h.in:2220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2220) · [Адаптер LMX: document.lm2:82950](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-82950) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_e5fda81dd7014681).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_varn_schar_all`](../../docs/core_catalog/bindings/document.lm2#L82979)

  **Форма вызова [`ncmpi_get_varn_schar_all`](../../docs/core_catalog/bindings/document.lm2#L82979):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_varn_schar_all(input_ncid input_varid input_num input_starts input_counts input_ip)
  ```

  Источник: [pnetcdf.h.in:2224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2224) · [Адаптер LMX: document.lm2:82950](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-82950) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_9ab63f9c0cf12ff9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_varn_short`](../../docs/core_catalog/bindings/document.lm2#L83026)

  **Форма вызова [`ncmpi_get_varn_short`](../../docs/core_catalog/bindings/document.lm2#L83026):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_varn_short(input_ncid input_varid input_num input_starts input_counts input_ip)
  ```

  Источник: [pnetcdf.h.in:2229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2229) · [Адаптер LMX: document.lm2:83009](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-83009) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_5877813906f62dc7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_varn_short_all`](../../docs/core_catalog/bindings/document.lm2#L83038)

  **Форма вызова [`ncmpi_get_varn_short_all`](../../docs/core_catalog/bindings/document.lm2#L83038):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_varn_short_all(input_ncid input_varid input_num input_starts input_counts input_ip)
  ```

  Источник: [pnetcdf.h.in:2233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2233) · [Адаптер LMX: document.lm2:83009](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-83009) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_b8dd73d92cefd4c2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_varn_text`](../../docs/core_catalog/bindings/document.lm2#L82612)

  Прототипы End Skip для binding Fortran

  **Форма вызова [`ncmpi_get_varn_text`](../../docs/core_catalog/bindings/document.lm2#L82612):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_varn_text(input_ncid input_varid input_num input_starts input_counts input_ip)
  ```

  Источник: [pnetcdf.h.in:2208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2208) · [Адаптер LMX: document.lm2:82594](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-82594) · [pnetcdf.h.in:2211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2211) · [Адаптер LMX: document.lm2:82594](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-82594)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_f3b2be7e0ceb2571).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_varn_text_all`](../../docs/core_catalog/bindings/document.lm2#L82624)

  **Форма вызова [`ncmpi_get_varn_text_all`](../../docs/core_catalog/bindings/document.lm2#L82624):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_varn_text_all(input_ncid input_varid input_num input_starts input_counts input_ip)
  ```

  Источник: [pnetcdf.h.in:2215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2215) · [Адаптер LMX: document.lm2:82594](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-82594) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_25f1778ec57451df).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_varn_uchar`](../../docs/core_catalog/bindings/document.lm2#L83086)

  type пропуска: uchar, ubyte, ushort, uint, long, ulonglong string.

  **Форма вызова [`ncmpi_get_varn_uchar`](../../docs/core_catalog/bindings/document.lm2#L83086):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_varn_uchar(input_ncid input_varid input_num input_starts input_counts input_ip)
  ```

  Источник: [pnetcdf.h.in:2274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2274) · [Адаптер LMX: document.lm2:83068](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-83068) · [pnetcdf.h.in:2277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2277) · [Адаптер LMX: document.lm2:83068](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-83068)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_df2864906fe64074).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_varn_uchar_all`](../../docs/core_catalog/bindings/document.lm2#L83098)

  **Форма вызова [`ncmpi_get_varn_uchar_all`](../../docs/core_catalog/bindings/document.lm2#L83098):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_varn_uchar_all(input_ncid input_varid input_num input_starts input_counts input_ip)
  ```

  Источник: [pnetcdf.h.in:2281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2281) · [Адаптер LMX: document.lm2:83068](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-83068) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_0c8895c4320e54c5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_varn_uint`](../../docs/core_catalog/bindings/document.lm2#L83146)

  **Форма вызова [`ncmpi_get_varn_uint`](../../docs/core_catalog/bindings/document.lm2#L83146):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_varn_uint(input_ncid input_varid input_num input_starts input_counts input_ip)
  ```

  Источник: [pnetcdf.h.in:2295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2295) · [Адаптер LMX: document.lm2:83129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-83129) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_c1d0fb6408822c4c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_varn_uint_all`](../../docs/core_catalog/bindings/document.lm2#L83158)

  **Форма вызова [`ncmpi_get_varn_uint_all`](../../docs/core_catalog/bindings/document.lm2#L83158):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_varn_uint_all(input_ncid input_varid input_num input_starts input_counts input_ip)
  ```

  Источник: [pnetcdf.h.in:2299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2299) · [Адаптер LMX: document.lm2:83129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-83129) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_a01fadda13600ec4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_varn_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L83205)

  **Форма вызова [`ncmpi_get_varn_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L83205):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_varn_ulonglong(input_ncid input_varid input_num input_starts input_counts input_ip)
  ```

  Источник: [pnetcdf.h.in:2313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2313) · [Адаптер LMX: document.lm2:83188](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-83188) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_16124ebab61a9e12).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_varn_ulonglong_all`](../../docs/core_catalog/bindings/document.lm2#L83217)

  **Форма вызова [`ncmpi_get_varn_ulonglong_all`](../../docs/core_catalog/bindings/document.lm2#L83217):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_varn_ulonglong_all(input_ncid input_varid input_num input_starts input_counts input_ip)
  ```

  Источник: [pnetcdf.h.in:2317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2317) · [Адаптер LMX: document.lm2:83188](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-83188) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_c6fbaa379e4b782f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_varn_ushort`](../../docs/core_catalog/bindings/document.lm2#L83239)

  **Форма вызова [`ncmpi_get_varn_ushort`](../../docs/core_catalog/bindings/document.lm2#L83239):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_varn_ushort(input_ncid input_varid input_num input_starts input_counts input_ip)
  ```

  Источник: [pnetcdf.h.in:2286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2286) · [Адаптер LMX: document.lm2:83222](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-83222) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_7fdf24fae86416fb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_varn_ushort_all`](../../docs/core_catalog/bindings/document.lm2#L83251)

  **Форма вызова [`ncmpi_get_varn_ushort_all`](../../docs/core_catalog/bindings/document.lm2#L83251):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_varn_ushort_all(input_ncid input_varid input_num input_starts input_counts input_ip)
  ```

  Источник: [pnetcdf.h.in:2290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2290) · [Адаптер LMX: document.lm2:83222](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-83222) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_1ecb3073310e64fe).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iget_varn`](../../docs/core_catalog/bindings/document.lm2#L82018)

  **Форма вызова [`ncmpi_iget_varn`](../../docs/core_catalog/bindings/document.lm2#L82018):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_varn(input_ncid input_varid input_num input_starts input_counts input_op input_bufcount input_buftype input_req)
  ```

  Источник: [pnetcdf.h.in:3263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-3263) · [Адаптер LMX: document.lm2:81992](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-81992) · [var_getput.m4:376](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L376)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_010329751e030bbb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Message Passing Interface](https://ru.wikipedia.org/wiki/Message_Passing_Interface) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iget_varn_double`](../../docs/core_catalog/bindings/document.lm2#L82709)

  **Форма вызова [`ncmpi_iget_varn_double`](../../docs/core_catalog/bindings/document.lm2#L82709):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_varn_double(input_ncid input_varid input_num input_starts input_counts input_ip input_req)
  ```

  Источник: [pnetcdf.h.in:3359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-3359) · [Адаптер LMX: document.lm2:82689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-82689) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_55695e2488f4e303).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Message Passing Interface](https://ru.wikipedia.org/wiki/Message_Passing_Interface) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iget_varn_float`](../../docs/core_catalog/bindings/document.lm2#L82768)

  **Форма вызова [`ncmpi_iget_varn_float`](../../docs/core_catalog/bindings/document.lm2#L82768):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_varn_float(input_ncid input_varid input_num input_starts input_counts input_ip input_req)
  ```

  Источник: [pnetcdf.h.in:3354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-3354) · [Адаптер LMX: document.lm2:82748](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-82748) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_4a58d6ebe4da9b90).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Message Passing Interface](https://ru.wikipedia.org/wiki/Message_Passing_Interface) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iget_varn_int`](../../docs/core_catalog/bindings/document.lm2#L82827)

  **Форма вызова [`ncmpi_iget_varn_int`](../../docs/core_catalog/bindings/document.lm2#L82827):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_varn_int(input_ncid input_varid input_num input_starts input_counts input_ip input_req)
  ```

  Источник: [pnetcdf.h.in:3349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-3349) · [Адаптер LMX: document.lm2:82807](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-82807) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_c5ed44aac06617d2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Message Passing Interface](https://ru.wikipedia.org/wiki/Message_Passing_Interface) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iget_varn_long`](../../docs/core_catalog/bindings/document.lm2#L82886)

  **Форма вызова [`ncmpi_iget_varn_long`](../../docs/core_catalog/bindings/document.lm2#L82886):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_varn_long(input_ncid input_varid input_num input_starts input_counts input_ip input_req)
  ```

  Источник: [pnetcdf.h.in:3388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-3388) · [Адаптер LMX: document.lm2:82866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-82866) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_165fdbda84fe6654).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Message Passing Interface](https://ru.wikipedia.org/wiki/Message_Passing_Interface) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iget_varn_longlong`](../../docs/core_catalog/bindings/document.lm2#L82945)

  **Форма вызова [`ncmpi_iget_varn_longlong`](../../docs/core_catalog/bindings/document.lm2#L82945):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_varn_longlong(input_ncid input_varid input_num input_starts input_counts input_ip input_req)
  ```

  Источник: [pnetcdf.h.in:3364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-3364) · [Адаптер LMX: document.lm2:82925](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-82925) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_a78d687d4ae3b8b2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Message Passing Interface](https://ru.wikipedia.org/wiki/Message_Passing_Interface) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iget_varn_schar`](../../docs/core_catalog/bindings/document.lm2#L83004)

  **Форма вызова [`ncmpi_iget_varn_schar`](../../docs/core_catalog/bindings/document.lm2#L83004):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_varn_schar(input_ncid input_varid input_num input_starts input_counts input_ip input_req)
  ```

  Источник: [pnetcdf.h.in:3339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-3339) · [Адаптер LMX: document.lm2:82984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-82984) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_ec3c7ce39b1c5ef1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Message Passing Interface](https://ru.wikipedia.org/wiki/Message_Passing_Interface) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iget_varn_short`](../../docs/core_catalog/bindings/document.lm2#L83063)

  **Форма вызова [`ncmpi_iget_varn_short`](../../docs/core_catalog/bindings/document.lm2#L83063):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_varn_short(input_ncid input_varid input_num input_starts input_counts input_ip input_req)
  ```

  Источник: [pnetcdf.h.in:3344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-3344) · [Адаптер LMX: document.lm2:83043](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-83043) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_f58970224bbba885).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Message Passing Interface](https://ru.wikipedia.org/wiki/Message_Passing_Interface) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iget_varn_text`](../../docs/core_catalog/bindings/document.lm2#L82650)

  Прототипы End Skip для binding Fortran

  **Форма вызова [`ncmpi_iget_varn_text`](../../docs/core_catalog/bindings/document.lm2#L82650):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_varn_text(input_ncid input_varid input_num input_starts input_counts input_ip input_req)
  ```

  Источник: [pnetcdf.h.in:3331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-3331) · [Адаптер LMX: document.lm2:82629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-82629) · [pnetcdf.h.in:3334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-3334) · [Адаптер LMX: document.lm2:82629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-82629)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_db8a0c73a9703a9e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Message Passing Interface](https://ru.wikipedia.org/wiki/Message_Passing_Interface) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iget_varn_uchar`](../../docs/core_catalog/bindings/document.lm2#L83124)

  type пропуска: uchar, ubyte, ushort, uint, long, ulonglong string.

  **Форма вызова [`ncmpi_iget_varn_uchar`](../../docs/core_catalog/bindings/document.lm2#L83124):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_varn_uchar(input_ncid input_varid input_num input_starts input_counts input_ip input_req)
  ```

  Источник: [pnetcdf.h.in:3370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-3370) · [Адаптер LMX: document.lm2:83103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-83103) · [pnetcdf.h.in:3373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-3373) · [Адаптер LMX: document.lm2:83103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-83103)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_faf99d4fc477041a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Message Passing Interface](https://ru.wikipedia.org/wiki/Message_Passing_Interface) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

### Один элемент

Индекс содержит по одной координате для каждого измерения переменной.

| Аргументы | Назначение и использование |
| --- | --- |
| `ncid`, `varid` | Идентификатор файла/группы и, при работе с данными, переменной. Суффиксы in/out различают источник и назначение копирования. |
| `ip` | Назначение чтения: буфер одной переменной или массив буферов для нескольких переменных. Типизированный суффикс выбирает представление элементов в памяти. |
| `start`, `indexp` | Indexp/start выбирает начальные координаты от 0, count — число элементов по каждой оси. Varn использует num пар starts/counts, mget/mput — num переменных из varids. |
| `bufcount`, `buftype` | Обобщённый PnetCDF-интерфейс описывает память количеством и MPI datatype; filetype задаёт расположение данных в файле для vard. |
| `req` | Получает идентификатор неблокирующего запроса. Его передают wait/wait_all; используемый запросом буфер сохраняют до завершения. |

- [`document\netcdf\nc_get_var1`](../../docs/core_catalog/bindings/document.lm2#L75353)

  Прочитайте одно значение.

  **Форма вызова [`nc_get_var1`](../../docs/core_catalog/bindings/document.lm2#L75353):**

  ```lm2
  document\netcdf\netcdf\nc_get_var1(input_ncid input_varid input_indexp input_ip)
  ```

  <a id="worked-capi_a471243a43cccbbb"></a>
  **Пример на LMX · `nc_get_var1`**

  Проверим, успешно ли завершился вызов `nc_get_var1`.

  ```lm2
  int: status := document\netcdf\netcdf\nc_get_var1(ncid varid indexp ip)
  int: succeeded := status = 0
  ```

  При успехе получим 1. При ошибке исходный код остаётся в `status`, по нему можно уточнить причину.

  **Реализация C:** [dvarget.c:894](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=ru#line-894)

  Источник: [netcdf.h:909](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-909) · [Адаптер LMX: document.lm2:75339](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-75339) · [netcdf.h:911](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-911) · [Адаптер LMX: document.lm2:75339](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-75339)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_a471243a43cccbbb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_var1_double`](../../docs/core_catalog/bindings/document.lm2#L75389)

  **Форма вызова [`nc_get_var1_double`](../../docs/core_catalog/bindings/document.lm2#L75389):**

  ```lm2
  document\netcdf\netcdf\nc_get_var1_double(input_ncid input_varid input_indexp input_ip)
  ```

  **Реализация C:** [dvarget.c:944](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=ru#line-944)

  Источник: [netcdf.h:1333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1333) · [Адаптер LMX: document.lm2:75376](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-75376) · [netcdf.m4:1277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1277)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_65b2ee01a98d8ba4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_var1_float`](../../docs/core_catalog/bindings/document.lm2#L75407)

  **Форма вызова [`nc_get_var1_float`](../../docs/core_catalog/bindings/document.lm2#L75407):**

  ```lm2
  document\netcdf\netcdf\nc_get_var1_float(input_ncid input_varid input_indexp input_ip)
  ```

  **Реализация C:** [dvarget.c:937](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=ru#line-937)

  Источник: [netcdf.h:1327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1327) · [Адаптер LMX: document.lm2:75394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-75394) · [netcdf.m4:1277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1277)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_154cbf128e3297a4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_var1_int`](../../docs/core_catalog/bindings/document.lm2#L75425)

  **Форма вызова [`nc_get_var1_int`](../../docs/core_catalog/bindings/document.lm2#L75425):**

  ```lm2
  document\netcdf\netcdf\nc_get_var1_int(input_ncid input_varid input_indexp input_ip)
  ```

  **Реализация C:** [dvarget.c:924](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=ru#line-924)

  Источник: [netcdf.h:1315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1315) · [Адаптер LMX: document.lm2:75412](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-75412) · [netcdf.m4:1277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1277)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_af34312d994bb2e9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_var1_long`](../../docs/core_catalog/bindings/document.lm2#L75443)

  **Форма вызова [`nc_get_var1_long`](../../docs/core_catalog/bindings/document.lm2#L75443):**

  ```lm2
  document\netcdf\netcdf\nc_get_var1_long(input_ncid input_varid input_indexp input_ip)
  ```

  **Реализация C:** [dvarget.c:930](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=ru#line-930)

  Источник: [netcdf.h:1321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1321) · [Адаптер LMX: document.lm2:75430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-75430) · [netcdf.m4:1277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1277)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_50a04881e8545ff4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_var1_longlong`](../../docs/core_catalog/bindings/document.lm2#L75461)

  **Форма вызова [`nc_get_var1_longlong`](../../docs/core_catalog/bindings/document.lm2#L75461):**

  ```lm2
  document\netcdf\netcdf\nc_get_var1_longlong(input_ncid input_varid input_indexp input_ip)
  ```

  **Реализация C:** [dvarget.c:972](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=ru#line-972)

  Источник: [netcdf.h:1356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1356) · [Адаптер LMX: document.lm2:75448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-75448) · [netcdf.m4:1277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1277)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_ccade67a83b0b08e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_var1_schar`](../../docs/core_catalog/bindings/document.lm2#L75497)

  **Форма вызова [`nc_get_var1_schar`](../../docs/core_catalog/bindings/document.lm2#L75497):**

  ```lm2
  document\netcdf\netcdf\nc_get_var1_schar(input_ncid input_varid input_indexp input_ip)
  ```

  **Реализация C:** [dvarget.c:906](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=ru#line-906)

  Источник: [netcdf.h:1300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1300) · [Адаптер LMX: document.lm2:75484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-75484) · [netcdf.m4:1277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1277)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_820e0204f8611fad).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_var1_short`](../../docs/core_catalog/bindings/document.lm2#L75515)

  **Форма вызова [`nc_get_var1_short`](../../docs/core_catalog/bindings/document.lm2#L75515):**

  ```lm2
  document\netcdf\netcdf\nc_get_var1_short(input_ncid input_varid input_indexp input_ip)
  ```

  **Реализация C:** [dvarget.c:918](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=ru#line-918)

  Источник: [netcdf.h:1308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1308) · [Адаптер LMX: document.lm2:75502](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-75502) · [netcdf.m4:1277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1277)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_c5c05cab3bff13a3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_var1_string`](../../docs/core_catalog/bindings/document.lm2#L75479)

  **Форма вызова [`nc_get_var1_string`](../../docs/core_catalog/bindings/document.lm2#L75479):**

  ```lm2
  document\netcdf\netcdf\nc_get_var1_string(input_ncid input_varid input_indexp input_ip)
  ```

  **Реализация C:** [dvarget.c:986](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=ru#line-986)

  Источник: [netcdf.h:1372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1372) · [Адаптер LMX: document.lm2:75466](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-75466) · [netcdf.m4:1277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1277)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_b76023b5b5fe675d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_var1_text`](../../docs/core_catalog/bindings/document.lm2#L75371)

  **Форма вызова [`nc_get_var1_text`](../../docs/core_catalog/bindings/document.lm2#L75371):**

  ```lm2
  document\netcdf\netcdf\nc_get_var1_text(input_ncid input_varid input_indexp input_ip)
  ```

  **Реализация C:** [dvarget.c:900](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=ru#line-900)

  Источник: [netcdf.h:1285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1285) · [Адаптер LMX: document.lm2:75358](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-75358) · [netcdf.m4:1277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1277)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_f12d93e4c42a82ba).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_var1_ubyte`](../../docs/core_catalog/bindings/document.lm2#L75533)

  **Форма вызова [`nc_get_var1_ubyte`](../../docs/core_catalog/bindings/document.lm2#L75533):**

  ```lm2
  document\netcdf\netcdf\nc_get_var1_ubyte(input_ncid input_varid input_indexp input_ip)
  ```

  **Реализация C:** [dvarget.c:951](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=ru#line-951)

  Источник: [netcdf.h:1912](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1912) · [Адаптер LMX: document.lm2:75520](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-75520) · [netcdf.m4:1277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1277)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_7d2b02b2a4361f1b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_var1_uchar`](../../docs/core_catalog/bindings/document.lm2#L75543)

  **Форма вызова [`nc_get_var1_uchar`](../../docs/core_catalog/bindings/document.lm2#L75543):**

  ```lm2
  document\netcdf\netcdf\nc_get_var1_uchar(input_ncid input_varid input_indexp input_ip)
  ```

  **Реализация C:** [dvarget.c:912](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=ru#line-912)

  Источник: [netcdf.h:1292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1292) · [Адаптер LMX: document.lm2:75520](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-75520) · [netcdf.m4:1277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1277)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_dc8751494f569cee).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_var1_uint`](../../docs/core_catalog/bindings/document.lm2#L75561)

  **Форма вызова [`nc_get_var1_uint`](../../docs/core_catalog/bindings/document.lm2#L75561):**

  ```lm2
  document\netcdf\netcdf\nc_get_var1_uint(input_ncid input_varid input_indexp input_ip)
  ```

  **Реализация C:** [dvarget.c:965](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=ru#line-965)

  Источник: [netcdf.h:1348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1348) · [Адаптер LMX: document.lm2:75548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-75548) · [netcdf.m4:1277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1277)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_e681ca87d6ae1718).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_var1_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L75579)

  **Форма вызова [`nc_get_var1_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L75579):**

  ```lm2
  document\netcdf\netcdf\nc_get_var1_ulonglong(input_ncid input_varid input_indexp input_ip)
  ```

  **Реализация C:** [dvarget.c:979](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=ru#line-979)

  Источник: [netcdf.h:1364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1364) · [Адаптер LMX: document.lm2:75566](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-75566) · [netcdf.m4:1277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1277)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_ea9a22701d4ad59a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_var1_ushort`](../../docs/core_catalog/bindings/document.lm2#L75597)

  **Форма вызова [`nc_get_var1_ushort`](../../docs/core_catalog/bindings/document.lm2#L75597):**

  ```lm2
  document\netcdf\netcdf\nc_get_var1_ushort(input_ncid input_varid input_indexp input_ip)
  ```

  **Реализация C:** [dvarget.c:958](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=ru#line-958)

  Источник: [netcdf.h:1340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1340) · [Адаптер LMX: document.lm2:75584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-75584) · [netcdf.m4:1277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1277)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_28509043defc9c5d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\ncmpi_get_var1`](../../docs/core_catalog/bindings/document.lm2#L84292)

  **Форма вызова [`ncmpi_get_var1`](../../docs/core_catalog/bindings/document.lm2#L84292):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_var1(input_ncid input_varid input_start input_ip input_bufcount input_buftype)
  ```

  Источник: [pnetcdf.h.in:1127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-1127) · [Адаптер LMX: document.lm2:84274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-84274) · [var_getput.m4:376](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L376)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_9aa616035240f632).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_var1_all`](../../docs/core_catalog/bindings/document.lm2#L84305)

  **Форма вызова [`ncmpi_get_var1_all`](../../docs/core_catalog/bindings/document.lm2#L84305):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_var1_all(input_ncid input_varid input_start input_ip input_bufcount input_buftype)
  ```

  Источник: [pnetcdf.h.in:1130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-1130) · [Адаптер LMX: document.lm2:84274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-84274) · [var_getput.m4:376](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L376)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_fdca5d4a07d12fc9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_var1_double`](../../docs/core_catalog/bindings/document.lm2#L89935)

  **Форма вызова [`ncmpi_get_var1_double`](../../docs/core_catalog/bindings/document.lm2#L89935):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_var1_double(input_ncid input_varid input_start input_ip)
  ```

  Источник: [pnetcdf.h.in:1169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-1169) · [Адаптер LMX: document.lm2:89923](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-89923) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_922cc24a1a079d36).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_var1_double_all`](../../docs/core_catalog/bindings/document.lm2#L89944)

  **Форма вызова [`ncmpi_get_var1_double_all`](../../docs/core_catalog/bindings/document.lm2#L89944):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_var1_double_all(input_ncid input_varid input_start input_ip)
  ```

  Источник: [pnetcdf.h.in:1172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-1172) · [Адаптер LMX: document.lm2:89923](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-89923) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_872ef64ca00bc9d7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_var1_float`](../../docs/core_catalog/bindings/document.lm2#L89981)

  **Форма вызова [`ncmpi_get_var1_float`](../../docs/core_catalog/bindings/document.lm2#L89981):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_var1_float(input_ncid input_varid input_start input_ip)
  ```

  Источник: [pnetcdf.h.in:1162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-1162) · [Адаптер LMX: document.lm2:89969](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-89969) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_394dae5b4f3aec41).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_var1_float_all`](../../docs/core_catalog/bindings/document.lm2#L89990)

  **Форма вызова [`ncmpi_get_var1_float_all`](../../docs/core_catalog/bindings/document.lm2#L89990):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_var1_float_all(input_ncid input_varid input_start input_ip)
  ```

  Источник: [pnetcdf.h.in:1165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-1165) · [Адаптер LMX: document.lm2:89969](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-89969) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_bd1e28ed75830c5f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_var1_int`](../../docs/core_catalog/bindings/document.lm2#L90027)

  **Форма вызова [`ncmpi_get_var1_int`](../../docs/core_catalog/bindings/document.lm2#L90027):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_var1_int(input_ncid input_varid input_start input_ip)
  ```

  Источник: [pnetcdf.h.in:1155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-1155) · [Адаптер LMX: document.lm2:90015](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-90015) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_57858b6eae7dabff).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_var1_int_all`](../../docs/core_catalog/bindings/document.lm2#L90036)

  **Форма вызова [`ncmpi_get_var1_int_all`](../../docs/core_catalog/bindings/document.lm2#L90036):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_var1_int_all(input_ncid input_varid input_start input_ip)
  ```

  Источник: [pnetcdf.h.in:1158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-1158) · [Адаптер LMX: document.lm2:90015](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-90015) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_aee8ef1bb42eac2c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_var1_long`](../../docs/core_catalog/bindings/document.lm2#L90073)

  **Форма вызова [`ncmpi_get_var1_long`](../../docs/core_catalog/bindings/document.lm2#L90073):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_var1_long(input_ncid input_varid input_start input_ip)
  ```

  Источник: [pnetcdf.h.in:1242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-1242) · [Адаптер LMX: document.lm2:90061](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-90061) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_e35fabbfddf9805c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_var1_long_all`](../../docs/core_catalog/bindings/document.lm2#L90082)

  **Форма вызова [`ncmpi_get_var1_long_all`](../../docs/core_catalog/bindings/document.lm2#L90082):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_var1_long_all(input_ncid input_varid input_start input_ip)
  ```

  Источник: [pnetcdf.h.in:1245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-1245) · [Адаптер LMX: document.lm2:90061](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-90061) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_a71d7042bd390612).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_var1_longlong`](../../docs/core_catalog/bindings/document.lm2#L90119)

  **Форма вызова [`ncmpi_get_var1_longlong`](../../docs/core_catalog/bindings/document.lm2#L90119):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_var1_longlong(input_ncid input_varid input_start input_ip)
  ```

  Источник: [pnetcdf.h.in:1176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-1176) · [Адаптер LMX: document.lm2:90107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-90107) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_204b0dc681ac0c89).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_var1_longlong_all`](../../docs/core_catalog/bindings/document.lm2#L90128)

  **Форма вызова [`ncmpi_get_var1_longlong_all`](../../docs/core_catalog/bindings/document.lm2#L90128):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_var1_longlong_all(input_ncid input_varid input_start input_ip)
  ```

  Источник: [pnetcdf.h.in:1179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-1179) · [Адаптер LMX: document.lm2:90107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-90107) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_015f0f3ea91df7b3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_var1_schar`](../../docs/core_catalog/bindings/document.lm2#L90165)

  **Форма вызова [`ncmpi_get_var1_schar`](../../docs/core_catalog/bindings/document.lm2#L90165):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_var1_schar(input_ncid input_varid input_start input_ip)
  ```

  Источник: [pnetcdf.h.in:1141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-1141) · [Адаптер LMX: document.lm2:90153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-90153) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_548c3a392f19191e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_var1_schar_all`](../../docs/core_catalog/bindings/document.lm2#L90174)

  **Форма вызова [`ncmpi_get_var1_schar_all`](../../docs/core_catalog/bindings/document.lm2#L90174):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_var1_schar_all(input_ncid input_varid input_start input_ip)
  ```

  Источник: [pnetcdf.h.in:1144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-1144) · [Адаптер LMX: document.lm2:90153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-90153) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_04e5297e6af893f4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_var1_short`](../../docs/core_catalog/bindings/document.lm2#L90211)

  **Форма вызова [`ncmpi_get_var1_short`](../../docs/core_catalog/bindings/document.lm2#L90211):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_var1_short(input_ncid input_varid input_start input_ip)
  ```

  Источник: [pnetcdf.h.in:1148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-1148) · [Адаптер LMX: document.lm2:90199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-90199) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_402eb989caaa8292).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_var1_short_all`](../../docs/core_catalog/bindings/document.lm2#L90220)

  **Форма вызова [`ncmpi_get_var1_short_all`](../../docs/core_catalog/bindings/document.lm2#L90220):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_var1_short_all(input_ncid input_varid input_start input_ip)
  ```

  Источник: [pnetcdf.h.in:1151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-1151) · [Адаптер LMX: document.lm2:90199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-90199) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_9a268fb3bd55c2cd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_var1_text`](../../docs/core_catalog/bindings/document.lm2#L84348)

  **Форма вызова [`ncmpi_get_var1_text`](../../docs/core_catalog/bindings/document.lm2#L84348):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_var1_text(input_ncid input_varid input_start input_ip)
  ```

  Источник: [pnetcdf.h.in:1134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-1134) · [Адаптер LMX: document.lm2:84336](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-84336) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_696659d870d52165).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_var1_text_all`](../../docs/core_catalog/bindings/document.lm2#L84357)

  **Форма вызова [`ncmpi_get_var1_text_all`](../../docs/core_catalog/bindings/document.lm2#L84357):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_var1_text_all(input_ncid input_varid input_start input_ip)
  ```

  Источник: [pnetcdf.h.in:1137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-1137) · [Адаптер LMX: document.lm2:84336](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-84336) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_97e1a1f8759a66b1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_var1_uchar`](../../docs/core_catalog/bindings/document.lm2#L90257)

  **Форма вызова [`ncmpi_get_var1_uchar`](../../docs/core_catalog/bindings/document.lm2#L90257):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_var1_uchar(input_ncid input_varid input_start input_ip)
  ```

  Источник: [pnetcdf.h.in:1221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-1221) · [Адаптер LMX: document.lm2:90245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-90245) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_2cf36ae57108f1a4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_var1_uchar_all`](../../docs/core_catalog/bindings/document.lm2#L90266)

  **Форма вызова [`ncmpi_get_var1_uchar_all`](../../docs/core_catalog/bindings/document.lm2#L90266):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_var1_uchar_all(input_ncid input_varid input_start input_ip)
  ```

  Источник: [pnetcdf.h.in:1224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-1224) · [Адаптер LMX: document.lm2:90245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-90245) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_b8c1b92faa39273a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_var1_uint`](../../docs/core_catalog/bindings/document.lm2#L90303)

  **Форма вызова [`ncmpi_get_var1_uint`](../../docs/core_catalog/bindings/document.lm2#L90303):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_var1_uint(input_ncid input_varid input_start input_ip)
  ```

  Источник: [pnetcdf.h.in:1235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-1235) · [Адаптер LMX: document.lm2:90291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-90291) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_56bdc3059f574e91).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_var1_uint_all`](../../docs/core_catalog/bindings/document.lm2#L90312)

  **Форма вызова [`ncmpi_get_var1_uint_all`](../../docs/core_catalog/bindings/document.lm2#L90312):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_var1_uint_all(input_ncid input_varid input_start input_ip)
  ```

  Источник: [pnetcdf.h.in:1238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-1238) · [Адаптер LMX: document.lm2:90291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-90291) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_30135a6b5bdb6411).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_var1_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L90349)

  **Форма вызова [`ncmpi_get_var1_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L90349):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_var1_ulonglong(input_ncid input_varid input_start input_ip)
  ```

  Источник: [pnetcdf.h.in:1249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-1249) · [Адаптер LMX: document.lm2:90337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-90337) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_80fbd92e8f214fbc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_var1_ulonglong_all`](../../docs/core_catalog/bindings/document.lm2#L90358)

  **Форма вызова [`ncmpi_get_var1_ulonglong_all`](../../docs/core_catalog/bindings/document.lm2#L90358):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_var1_ulonglong_all(input_ncid input_varid input_start input_ip)
  ```

  Источник: [pnetcdf.h.in:1252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-1252) · [Адаптер LMX: document.lm2:90337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-90337) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_901ed9fbebcee6cd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_var1_ushort`](../../docs/core_catalog/bindings/document.lm2#L90395)

  **Форма вызова [`ncmpi_get_var1_ushort`](../../docs/core_catalog/bindings/document.lm2#L90395):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_var1_ushort(input_ncid input_varid input_start input_ip)
  ```

  Источник: [pnetcdf.h.in:1228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-1228) · [Адаптер LMX: document.lm2:90383](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-90383) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_28c7ffa26e81ef66).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_var1_ushort_all`](../../docs/core_catalog/bindings/document.lm2#L90404)

  **Форма вызова [`ncmpi_get_var1_ushort_all`](../../docs/core_catalog/bindings/document.lm2#L90404):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_var1_ushort_all(input_ncid input_varid input_start input_ip)
  ```

  Источник: [pnetcdf.h.in:1231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-1231) · [Адаптер LMX: document.lm2:90383](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-90383) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_e34b9f6198754189).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iget_var1`](../../docs/core_catalog/bindings/document.lm2#L84331)

  **Форма вызова [`ncmpi_iget_var1`](../../docs/core_catalog/bindings/document.lm2#L84331):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_var1(input_ncid input_varid input_start input_ip input_bufcount input_buftype input_req)
  ```

  Источник: [pnetcdf.h.in:2405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2405) · [Адаптер LMX: document.lm2:84310](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-84310) · [var_getput.m4:376](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L376)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_88c5d52ea5bfa67a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Message Passing Interface](https://ru.wikipedia.org/wiki/Message_Passing_Interface) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iget_var1_double`](../../docs/core_catalog/bindings/document.lm2#L89964)

  **Форма вызова [`ncmpi_iget_var1_double`](../../docs/core_catalog/bindings/document.lm2#L89964):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_var1_double(input_ncid input_varid input_start input_ip input_req)
  ```

  Источник: [pnetcdf.h.in:2429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2429) · [Адаптер LMX: document.lm2:89949](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-89949) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_e2a580899dc09142).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Message Passing Interface](https://ru.wikipedia.org/wiki/Message_Passing_Interface) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iget_var1_float`](../../docs/core_catalog/bindings/document.lm2#L90010)

  **Форма вызова [`ncmpi_iget_var1_float`](../../docs/core_catalog/bindings/document.lm2#L90010):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_var1_float(input_ncid input_varid input_start input_ip input_req)
  ```

  Источник: [pnetcdf.h.in:2425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2425) · [Адаптер LMX: document.lm2:89995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-89995) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_814ea5586f996585).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Message Passing Interface](https://ru.wikipedia.org/wiki/Message_Passing_Interface) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iget_var1_int`](../../docs/core_catalog/bindings/document.lm2#L90056)

  **Форма вызова [`ncmpi_iget_var1_int`](../../docs/core_catalog/bindings/document.lm2#L90056):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_var1_int(input_ncid input_varid input_start input_ip input_req)
  ```

  Источник: [pnetcdf.h.in:2421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2421) · [Адаптер LMX: document.lm2:90041](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-90041) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_09342f776c2d5077).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Message Passing Interface](https://ru.wikipedia.org/wiki/Message_Passing_Interface) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iget_var1_long`](../../docs/core_catalog/bindings/document.lm2#L90102)

  **Форма вызова [`ncmpi_iget_var1_long`](../../docs/core_catalog/bindings/document.lm2#L90102):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_var1_long(input_ncid input_varid input_start input_ip input_req)
  ```

  Источник: [pnetcdf.h.in:2504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2504) · [Адаптер LMX: document.lm2:90087](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-90087) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_ef780992bb843873).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Message Passing Interface](https://ru.wikipedia.org/wiki/Message_Passing_Interface) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iget_var1_longlong`](../../docs/core_catalog/bindings/document.lm2#L90148)

  **Форма вызова [`ncmpi_iget_var1_longlong`](../../docs/core_catalog/bindings/document.lm2#L90148):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_var1_longlong(input_ncid input_varid input_start input_ip input_req)
  ```

  Источник: [pnetcdf.h.in:2433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2433) · [Адаптер LMX: document.lm2:90133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-90133) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_f0e891a59b9aceb7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Message Passing Interface](https://ru.wikipedia.org/wiki/Message_Passing_Interface) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iget_var1_schar`](../../docs/core_catalog/bindings/document.lm2#L90194)

  **Форма вызова [`ncmpi_iget_var1_schar`](../../docs/core_catalog/bindings/document.lm2#L90194):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_var1_schar(input_ncid input_varid input_start input_ip input_req)
  ```

  Источник: [pnetcdf.h.in:2409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2409) · [Адаптер LMX: document.lm2:90179](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-90179) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_5428c63aeefaef28).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Message Passing Interface](https://ru.wikipedia.org/wiki/Message_Passing_Interface) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iget_var1_short`](../../docs/core_catalog/bindings/document.lm2#L90240)

  **Форма вызова [`ncmpi_iget_var1_short`](../../docs/core_catalog/bindings/document.lm2#L90240):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_var1_short(input_ncid input_varid input_start input_ip input_req)
  ```

  Источник: [pnetcdf.h.in:2417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2417) · [Адаптер LMX: document.lm2:90225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-90225) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_02b1fc7896af1f7b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Message Passing Interface](https://ru.wikipedia.org/wiki/Message_Passing_Interface) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iget_var1_text`](../../docs/core_catalog/bindings/document.lm2#L84377)

  **Форма вызова [`ncmpi_iget_var1_text`](../../docs/core_catalog/bindings/document.lm2#L84377):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_var1_text(input_ncid input_varid input_start input_ip input_req)
  ```

  Источник: [pnetcdf.h.in:2413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2413) · [Адаптер LMX: document.lm2:84362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-84362) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_736102db7f65278b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Message Passing Interface](https://ru.wikipedia.org/wiki/Message_Passing_Interface) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iget_var1_uchar`](../../docs/core_catalog/bindings/document.lm2#L90286)

  **Форма вызова [`ncmpi_iget_var1_uchar`](../../docs/core_catalog/bindings/document.lm2#L90286):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_var1_uchar(input_ncid input_varid input_start input_ip input_req)
  ```

  Источник: [pnetcdf.h.in:2492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2492) · [Адаптер LMX: document.lm2:90271](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-90271) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_36631699e94d596f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Message Passing Interface](https://ru.wikipedia.org/wiki/Message_Passing_Interface) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iget_var1_uint`](../../docs/core_catalog/bindings/document.lm2#L90332)

  **Форма вызова [`ncmpi_iget_var1_uint`](../../docs/core_catalog/bindings/document.lm2#L90332):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_var1_uint(input_ncid input_varid input_start input_ip input_req)
  ```

  Источник: [pnetcdf.h.in:2500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2500) · [Адаптер LMX: document.lm2:90317](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-90317) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_1336da3fbbe03540).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Message Passing Interface](https://ru.wikipedia.org/wiki/Message_Passing_Interface) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iget_var1_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L90378)

  **Форма вызова [`ncmpi_iget_var1_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L90378):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_var1_ulonglong(input_ncid input_varid input_start input_ip input_req)
  ```

  Источник: [pnetcdf.h.in:2508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2508) · [Адаптер LMX: document.lm2:90363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-90363) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_4ca09308a6a05bc7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Message Passing Interface](https://ru.wikipedia.org/wiki/Message_Passing_Interface) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iget_var1_ushort`](../../docs/core_catalog/bindings/document.lm2#L90424)

  **Форма вызова [`ncmpi_iget_var1_ushort`](../../docs/core_catalog/bindings/document.lm2#L90424):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_var1_ushort(input_ncid input_varid input_start input_ip input_req)
  ```

  Источник: [pnetcdf.h.in:2496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2496) · [Адаптер LMX: document.lm2:90409](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-90409) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_5b3db5c36a6b8c7b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Message Passing Interface](https://ru.wikipedia.org/wiki/Message_Passing_Interface) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

### Прямоугольный блок

start задаёт начало, count — число элементов по каждой оси.

| Аргументы | Назначение и использование |
| --- | --- |
| `ncid`, `varid` | Идентификатор файла/группы и, при работе с данными, переменной. Суффиксы in/out различают источник и назначение копирования. |
| `ip` | Назначение чтения: буфер одной переменной или массив буферов для нескольких переменных. Типизированный суффикс выбирает представление элементов в памяти. |
| `start`, `count`, `startp`, `countp` | Indexp/start выбирает начальные координаты от 0, count — число элементов по каждой оси. Varn использует num пар starts/counts, mget/mput — num переменных из varids. |
| `bufcount`, `buftype` | Обобщённый PnetCDF-интерфейс описывает память количеством и MPI datatype; filetype задаёт расположение данных в файле для vard. |
| `req` | Получает идентификатор неблокирующего запроса. Его передают wait/wait_all; используемый запросом буфер сохраняют до завершения. |

- [`document\netcdf\nc_get_vara`](../../docs/core_catalog/bindings/document.lm2#L74949)

  Прочитайте array значений.

  **Форма вызова [`nc_get_vara`](../../docs/core_catalog/bindings/document.lm2#L74949):**

  ```lm2
  document\netcdf\netcdf\nc_get_vara(input_ncid input_varid input_startp input_countp input_ip)
  ```

  <a id="worked-capi_3331d2877bd62314"></a>
  **Пример на LMX · `nc_get_vara`**

  Проверим, успешно ли завершился вызов `nc_get_vara`.

  ```lm2
  int: status := document\netcdf\netcdf\nc_get_vara(ncid varid startp countp ip)
  int: succeeded := status = 0
  ```

  При успехе получим 1. При ошибке исходный код остаётся в `status`, по нему можно уточнить причину.

  **Реализация C:** [dvarget.c:746](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=ru#line-746)

  Источник: [netcdf.h:918](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-918) · [Адаптер LMX: document.lm2:74932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-74932) · [netcdf.h:920](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-920) · [Адаптер LMX: document.lm2:74932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-74932)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_3331d2877bd62314).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_vara_double`](../../docs/core_catalog/bindings/document.lm2#L74991)

  **Форма вызова [`nc_get_vara_double`](../../docs/core_catalog/bindings/document.lm2#L74991):**

  ```lm2
  document\netcdf\netcdf\nc_get_vara_double(input_ncid input_varid input_startp input_countp input_ip)
  ```

  **Реализация C:** [dvarget.c:808](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=ru#line-808)

  Источник: [netcdf.h:1439](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1439) · [Адаптер LMX: document.lm2:74975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-74975) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_9303683bf308d7f0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_vara_float`](../../docs/core_catalog/bindings/document.lm2#L75012)

  **Форма вызова [`nc_get_vara_float`](../../docs/core_catalog/bindings/document.lm2#L75012):**

  ```lm2
  document\netcdf\netcdf\nc_get_vara_float(input_ncid input_varid input_startp input_countp input_ip)
  ```

  **Реализация C:** [dvarget.c:801](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=ru#line-801)

  Источник: [netcdf.h:1431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1431) · [Адаптер LMX: document.lm2:74996](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-74996) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_153347aea144ab65).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_vara_int`](../../docs/core_catalog/bindings/document.lm2#L75033)

  **Форма вызова [`nc_get_vara_int`](../../docs/core_catalog/bindings/document.lm2#L75033):**

  ```lm2
  document\netcdf\netcdf\nc_get_vara_int(input_ncid input_varid input_startp input_countp input_ip)
  ```

  **Реализация C:** [dvarget.c:787](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=ru#line-787)

  Источник: [netcdf.h:1415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1415) · [Адаптер LMX: document.lm2:75017](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-75017) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_d15d238a9de600d7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_vara_long`](../../docs/core_catalog/bindings/document.lm2#L75054)

  **Форма вызова [`nc_get_vara_long`](../../docs/core_catalog/bindings/document.lm2#L75054):**

  ```lm2
  document\netcdf\netcdf\nc_get_vara_long(input_ncid input_varid input_startp input_countp input_ip)
  ```

  **Реализация C:** [dvarget.c:794](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=ru#line-794)

  Источник: [netcdf.h:1423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1423) · [Адаптер LMX: document.lm2:75038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-75038) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_29311d6659fbf454).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_vara_longlong`](../../docs/core_catalog/bindings/document.lm2#L75075)

  **Форма вызова [`nc_get_vara_longlong`](../../docs/core_catalog/bindings/document.lm2#L75075):**

  ```lm2
  document\netcdf\netcdf\nc_get_vara_longlong(input_ncid input_varid input_startp input_countp input_ip)
  ```

  **Реализация C:** [dvarget.c:836](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=ru#line-836)

  Источник: [netcdf.h:1463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1463) · [Адаптер LMX: document.lm2:75059](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-75059) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_e6edffdf4b92f6bb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_vara_schar`](../../docs/core_catalog/bindings/document.lm2#L75117)

  **Форма вызова [`nc_get_vara_schar`](../../docs/core_catalog/bindings/document.lm2#L75117):**

  ```lm2
  document\netcdf\netcdf\nc_get_vara_schar(input_ncid input_varid input_startp input_countp input_ip)
  ```

  **Реализация C:** [dvarget.c:766](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=ru#line-766)

  Источник: [netcdf.h:1399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1399) · [Адаптер LMX: document.lm2:75101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-75101) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_78a6d425402ab53d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_vara_short`](../../docs/core_catalog/bindings/document.lm2#L75138)

  **Форма вызова [`nc_get_vara_short`](../../docs/core_catalog/bindings/document.lm2#L75138):**

  ```lm2
  document\netcdf\netcdf\nc_get_vara_short(input_ncid input_varid input_startp input_countp input_ip)
  ```

  **Реализация C:** [dvarget.c:780](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=ru#line-780)

  Источник: [netcdf.h:1407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1407) · [Адаптер LMX: document.lm2:75122](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-75122) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_fb7d368498ebff92).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_vara_string`](../../docs/core_catalog/bindings/document.lm2#L75096)

  **Форма вызова [`nc_get_vara_string`](../../docs/core_catalog/bindings/document.lm2#L75096):**

  ```lm2
  document\netcdf\netcdf\nc_get_vara_string(input_ncid input_varid input_startp input_countp input_ip)
  ```

  **Реализация C:** [dvarget.c:850](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=ru#line-850)

  Источник: [netcdf.h:1479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1479) · [Адаптер LMX: document.lm2:75080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-75080) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_490f42b1f5b34333).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_vara_text`](../../docs/core_catalog/bindings/document.lm2#L74970)

  **Форма вызова [`nc_get_vara_text`](../../docs/core_catalog/bindings/document.lm2#L74970):**

  ```lm2
  document\netcdf\netcdf\nc_get_vara_text(input_ncid input_varid input_startp input_countp input_ip)
  ```

  **Реализация C:** [dvarget.c:759](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=ru#line-759)

  Источник: [netcdf.h:1383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1383) · [Адаптер LMX: document.lm2:74954](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-74954) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_14f1c0d75910d5ad).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_vara_ubyte`](../../docs/core_catalog/bindings/document.lm2#L75159)

  **Форма вызова [`nc_get_vara_ubyte`](../../docs/core_catalog/bindings/document.lm2#L75159):**

  ```lm2
  document\netcdf\netcdf\nc_get_vara_ubyte(input_ncid input_varid input_startp input_countp input_ip)
  ```

  **Реализация C:** [dvarget.c:815](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=ru#line-815)

  Источник: [netcdf.h:1918](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1918) · [Адаптер LMX: document.lm2:75143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-75143) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_97337955dddadd26).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_vara_uchar`](../../docs/core_catalog/bindings/document.lm2#L75171)

  **Форма вызова [`nc_get_vara_uchar`](../../docs/core_catalog/bindings/document.lm2#L75171):**

  ```lm2
  document\netcdf\netcdf\nc_get_vara_uchar(input_ncid input_varid input_startp input_countp input_ip)
  ```

  **Реализация C:** [dvarget.c:773](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=ru#line-773)

  Источник: [netcdf.h:1391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1391) · [Адаптер LMX: document.lm2:75143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-75143) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_d00c2940483953d1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_vara_uint`](../../docs/core_catalog/bindings/document.lm2#L75192)

  **Форма вызова [`nc_get_vara_uint`](../../docs/core_catalog/bindings/document.lm2#L75192):**

  ```lm2
  document\netcdf\netcdf\nc_get_vara_uint(input_ncid input_varid input_startp input_countp input_ip)
  ```

  **Реализация C:** [dvarget.c:829](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=ru#line-829)

  Источник: [netcdf.h:1455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1455) · [Адаптер LMX: document.lm2:75176](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-75176) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_4c0b4d8ac3b6f187).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_vara_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L75213)

  **Форма вызова [`nc_get_vara_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L75213):**

  ```lm2
  document\netcdf\netcdf\nc_get_vara_ulonglong(input_ncid input_varid input_startp input_countp input_ip)
  ```

  **Реализация C:** [dvarget.c:843](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=ru#line-843)

  Источник: [netcdf.h:1471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1471) · [Адаптер LMX: document.lm2:75197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-75197) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_006e227b973fbd89).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_vara_ushort`](../../docs/core_catalog/bindings/document.lm2#L75234)

  **Форма вызова [`nc_get_vara_ushort`](../../docs/core_catalog/bindings/document.lm2#L75234):**

  ```lm2
  document\netcdf\netcdf\nc_get_vara_ushort(input_ncid input_varid input_startp input_countp input_ip)
  ```

  **Реализация C:** [dvarget.c:822](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=ru#line-822)

  Источник: [netcdf.h:1447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1447) · [Адаптер LMX: document.lm2:75218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-75218) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_95dea61f39bff82a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\ncmpi_get_vara`](../../docs/core_catalog/bindings/document.lm2#L85327)

  **Форма вызова [`ncmpi_get_vara`](../../docs/core_catalog/bindings/document.lm2#L85327):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_vara(input_ncid input_varid input_start input_count input_ip input_bufcount input_buftype)
  ```

  Источник: [pnetcdf.h.in:1463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-1463) · [Адаптер LMX: document.lm2:85306](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-85306) · [var_getput.m4:376](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L376)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_e1e720860c97c2b4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_vara_all`](../../docs/core_catalog/bindings/document.lm2#L85342)

  **Форма вызова [`ncmpi_get_vara_all`](../../docs/core_catalog/bindings/document.lm2#L85342):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_vara_all(input_ncid input_varid input_start input_count input_ip input_bufcount input_buftype)
  ```

  Источник: [pnetcdf.h.in:1467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-1467) · [Адаптер LMX: document.lm2:85306](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-85306) · [var_getput.m4:376](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L376)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_5d856e8cc1b34d59).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_vara_double`](../../docs/core_catalog/bindings/document.lm2#L89344)

  **Форма вызова [`ncmpi_get_vara_double`](../../docs/core_catalog/bindings/document.lm2#L89344):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_vara_double(input_ncid input_varid input_start input_count input_ip)
  ```

  Источник: [pnetcdf.h.in:1507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-1507) · [Адаптер LMX: document.lm2:89329](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-89329) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_f648541785a160e7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_vara_double_all`](../../docs/core_catalog/bindings/document.lm2#L89355)

  **Форма вызова [`ncmpi_get_vara_double_all`](../../docs/core_catalog/bindings/document.lm2#L89355):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_vara_double_all(input_ncid input_varid input_start input_count input_ip)
  ```

  Источник: [pnetcdf.h.in:1510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-1510) · [Адаптер LMX: document.lm2:89329](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-89329) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_53d67dac3251ce42).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_vara_float`](../../docs/core_catalog/bindings/document.lm2#L89398)

  **Форма вызова [`ncmpi_get_vara_float`](../../docs/core_catalog/bindings/document.lm2#L89398):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_vara_float(input_ncid input_varid input_start input_count input_ip)
  ```

  Источник: [pnetcdf.h.in:1500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-1500) · [Адаптер LMX: document.lm2:89383](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-89383) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_b8a4065236f57da7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_vara_float_all`](../../docs/core_catalog/bindings/document.lm2#L89409)

  **Форма вызова [`ncmpi_get_vara_float_all`](../../docs/core_catalog/bindings/document.lm2#L89409):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_vara_float_all(input_ncid input_varid input_start input_count input_ip)
  ```

  Источник: [pnetcdf.h.in:1503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-1503) · [Адаптер LMX: document.lm2:89383](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-89383) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_905a84804c3cb3c8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_vara_int`](../../docs/core_catalog/bindings/document.lm2#L89452)

  **Форма вызова [`ncmpi_get_vara_int`](../../docs/core_catalog/bindings/document.lm2#L89452):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_vara_int(input_ncid input_varid input_start input_count input_ip)
  ```

  Источник: [pnetcdf.h.in:1493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-1493) · [Адаптер LMX: document.lm2:89437](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-89437) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_97509db9e5d4943e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_vara_int_all`](../../docs/core_catalog/bindings/document.lm2#L89463)

  **Форма вызова [`ncmpi_get_vara_int_all`](../../docs/core_catalog/bindings/document.lm2#L89463):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_vara_int_all(input_ncid input_varid input_start input_count input_ip)
  ```

  Источник: [pnetcdf.h.in:1496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-1496) · [Адаптер LMX: document.lm2:89437](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-89437) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_ea74f9950be02d27).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_vara_long`](../../docs/core_catalog/bindings/document.lm2#L89506)

  **Форма вызова [`ncmpi_get_vara_long`](../../docs/core_catalog/bindings/document.lm2#L89506):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_vara_long(input_ncid input_varid input_start input_count input_ip)
  ```

  Источник: [pnetcdf.h.in:1580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-1580) · [Адаптер LMX: document.lm2:89491](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-89491) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_c8bcd0b8084d99f2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_vara_long_all`](../../docs/core_catalog/bindings/document.lm2#L89517)

  **Форма вызова [`ncmpi_get_vara_long_all`](../../docs/core_catalog/bindings/document.lm2#L89517):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_vara_long_all(input_ncid input_varid input_start input_count input_ip)
  ```

  Источник: [pnetcdf.h.in:1583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-1583) · [Адаптер LMX: document.lm2:89491](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-89491) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_a58e697892e6b582).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_vara_longlong`](../../docs/core_catalog/bindings/document.lm2#L89560)

  **Форма вызова [`ncmpi_get_vara_longlong`](../../docs/core_catalog/bindings/document.lm2#L89560):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_vara_longlong(input_ncid input_varid input_start input_count input_ip)
  ```

  Источник: [pnetcdf.h.in:1514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-1514) · [Адаптер LMX: document.lm2:89545](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-89545) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_f8aec1f2b2e7d2eb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_vara_longlong_all`](../../docs/core_catalog/bindings/document.lm2#L89571)

  **Форма вызова [`ncmpi_get_vara_longlong_all`](../../docs/core_catalog/bindings/document.lm2#L89571):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_vara_longlong_all(input_ncid input_varid input_start input_count input_ip)
  ```

  Источник: [pnetcdf.h.in:1517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-1517) · [Адаптер LMX: document.lm2:89545](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-89545) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_bc595dc6a7f840d0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_vara_schar`](../../docs/core_catalog/bindings/document.lm2#L89614)

  **Форма вызова [`ncmpi_get_vara_schar`](../../docs/core_catalog/bindings/document.lm2#L89614):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_vara_schar(input_ncid input_varid input_start input_count input_ip)
  ```

  Источник: [pnetcdf.h.in:1479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-1479) · [Адаптер LMX: document.lm2:89599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-89599) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_d968d3be9309c0f6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_vara_schar_all`](../../docs/core_catalog/bindings/document.lm2#L89625)

  **Форма вызова [`ncmpi_get_vara_schar_all`](../../docs/core_catalog/bindings/document.lm2#L89625):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_vara_schar_all(input_ncid input_varid input_start input_count input_ip)
  ```

  Источник: [pnetcdf.h.in:1482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-1482) · [Адаптер LMX: document.lm2:89599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-89599) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_13636eeadf93770f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_vara_short`](../../docs/core_catalog/bindings/document.lm2#L89668)

  **Форма вызова [`ncmpi_get_vara_short`](../../docs/core_catalog/bindings/document.lm2#L89668):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_vara_short(input_ncid input_varid input_start input_count input_ip)
  ```

  Источник: [pnetcdf.h.in:1486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-1486) · [Адаптер LMX: document.lm2:89653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-89653) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_4ece339801443803).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_vara_short_all`](../../docs/core_catalog/bindings/document.lm2#L89679)

  **Форма вызова [`ncmpi_get_vara_short_all`](../../docs/core_catalog/bindings/document.lm2#L89679):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_vara_short_all(input_ncid input_varid input_start input_count input_ip)
  ```

  Источник: [pnetcdf.h.in:1489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-1489) · [Адаптер LMX: document.lm2:89653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-89653) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_b6925bb7ce7b12eb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_vara_text`](../../docs/core_catalog/bindings/document.lm2#L85362)

  **Форма вызова [`ncmpi_get_vara_text`](../../docs/core_catalog/bindings/document.lm2#L85362):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_vara_text(input_ncid input_varid input_start input_count input_ip)
  ```

  Источник: [pnetcdf.h.in:1472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-1472) · [Адаптер LMX: document.lm2:85347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-85347) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_514974af164bef7e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_vara_text_all`](../../docs/core_catalog/bindings/document.lm2#L85373)

  **Форма вызова [`ncmpi_get_vara_text_all`](../../docs/core_catalog/bindings/document.lm2#L85373):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_vara_text_all(input_ncid input_varid input_start input_count input_ip)
  ```

  Источник: [pnetcdf.h.in:1475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-1475) · [Адаптер LMX: document.lm2:85347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-85347) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_6a0a6bee52b4b75e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_vara_uchar`](../../docs/core_catalog/bindings/document.lm2#L89722)

  **Форма вызова [`ncmpi_get_vara_uchar`](../../docs/core_catalog/bindings/document.lm2#L89722):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_vara_uchar(input_ncid input_varid input_start input_count input_ip)
  ```

  Источник: [pnetcdf.h.in:1559](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-1559) · [Адаптер LMX: document.lm2:89707](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-89707) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_9ddfe15675b350f9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_vara_uchar_all`](../../docs/core_catalog/bindings/document.lm2#L89733)

  **Форма вызова [`ncmpi_get_vara_uchar_all`](../../docs/core_catalog/bindings/document.lm2#L89733):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_vara_uchar_all(input_ncid input_varid input_start input_count input_ip)
  ```

  Источник: [pnetcdf.h.in:1562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-1562) · [Адаптер LMX: document.lm2:89707](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-89707) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_eacf54748b257d77).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_vara_uint`](../../docs/core_catalog/bindings/document.lm2#L89776)

  **Форма вызова [`ncmpi_get_vara_uint`](../../docs/core_catalog/bindings/document.lm2#L89776):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_vara_uint(input_ncid input_varid input_start input_count input_ip)
  ```

  Источник: [pnetcdf.h.in:1573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-1573) · [Адаптер LMX: document.lm2:89761](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-89761) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_d8bfbc095dddf4ff).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_vara_uint_all`](../../docs/core_catalog/bindings/document.lm2#L89787)

  **Форма вызова [`ncmpi_get_vara_uint_all`](../../docs/core_catalog/bindings/document.lm2#L89787):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_vara_uint_all(input_ncid input_varid input_start input_count input_ip)
  ```

  Источник: [pnetcdf.h.in:1576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-1576) · [Адаптер LMX: document.lm2:89761](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-89761) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_84727e78fe6667ca).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_vara_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L89830)

  **Форма вызова [`ncmpi_get_vara_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L89830):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_vara_ulonglong(input_ncid input_varid input_start input_count input_ip)
  ```

  Источник: [pnetcdf.h.in:1587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-1587) · [Адаптер LMX: document.lm2:89815](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-89815) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_e8decd7c218fbd87).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_vara_ulonglong_all`](../../docs/core_catalog/bindings/document.lm2#L89841)

  **Форма вызова [`ncmpi_get_vara_ulonglong_all`](../../docs/core_catalog/bindings/document.lm2#L89841):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_vara_ulonglong_all(input_ncid input_varid input_start input_count input_ip)
  ```

  Источник: [pnetcdf.h.in:1590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-1590) · [Адаптер LMX: document.lm2:89815](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-89815) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_93f23c8a7ba9a489).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_vara_ushort`](../../docs/core_catalog/bindings/document.lm2#L89884)

  **Форма вызова [`ncmpi_get_vara_ushort`](../../docs/core_catalog/bindings/document.lm2#L89884):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_vara_ushort(input_ncid input_varid input_start input_count input_ip)
  ```

  Источник: [pnetcdf.h.in:1566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-1566) · [Адаптер LMX: document.lm2:89869](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-89869) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_d143d6ba33274d60).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_vara_ushort_all`](../../docs/core_catalog/bindings/document.lm2#L89895)

  **Форма вызова [`ncmpi_get_vara_ushort_all`](../../docs/core_catalog/bindings/document.lm2#L89895):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_vara_ushort_all(input_ncid input_varid input_start input_count input_ip)
  ```

  Источник: [pnetcdf.h.in:1569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-1569) · [Адаптер LMX: document.lm2:89869](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-89869) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_4eabf02c9483132b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iget_vara`](../../docs/core_catalog/bindings/document.lm2#L85301)

  **Форма вызова [`ncmpi_iget_vara`](../../docs/core_catalog/bindings/document.lm2#L85301):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_vara(input_ncid input_varid input_start input_count input_ip input_bufcount input_buftype input_req)
  ```

  Источник: [pnetcdf.h.in:2702](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2702) · [Адаптер LMX: document.lm2:85277](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-85277) · [var_getput.m4:376](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L376)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_839a6c7365955220).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Message Passing Interface](https://ru.wikipedia.org/wiki/Message_Passing_Interface) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iget_vara_double`](../../docs/core_catalog/bindings/document.lm2#L89378)

  **Форма вызова [`ncmpi_iget_vara_double`](../../docs/core_catalog/bindings/document.lm2#L89378):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_vara_double(input_ncid input_varid input_start input_count input_ip input_req)
  ```

  Источник: [pnetcdf.h.in:2727](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2727) · [Адаптер LMX: document.lm2:89360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-89360) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_9a4f78784c84e072).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Message Passing Interface](https://ru.wikipedia.org/wiki/Message_Passing_Interface) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iget_vara_float`](../../docs/core_catalog/bindings/document.lm2#L89432)

  **Форма вызова [`ncmpi_iget_vara_float`](../../docs/core_catalog/bindings/document.lm2#L89432):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_vara_float(input_ncid input_varid input_start input_count input_ip input_req)
  ```

  Источник: [pnetcdf.h.in:2723](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2723) · [Адаптер LMX: document.lm2:89414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-89414) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_9113d97fe95a49df).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Message Passing Interface](https://ru.wikipedia.org/wiki/Message_Passing_Interface) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iget_vara_int`](../../docs/core_catalog/bindings/document.lm2#L89486)

  **Форма вызова [`ncmpi_iget_vara_int`](../../docs/core_catalog/bindings/document.lm2#L89486):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_vara_int(input_ncid input_varid input_start input_count input_ip input_req)
  ```

  Источник: [pnetcdf.h.in:2719](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2719) · [Адаптер LMX: document.lm2:89468](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-89468) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_38d295e069eaa462).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Message Passing Interface](https://ru.wikipedia.org/wiki/Message_Passing_Interface) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iget_vara_long`](../../docs/core_catalog/bindings/document.lm2#L89540)

  **Форма вызова [`ncmpi_iget_vara_long`](../../docs/core_catalog/bindings/document.lm2#L89540):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_vara_long(input_ncid input_varid input_start input_count input_ip input_req)
  ```

  Источник: [pnetcdf.h.in:2804](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2804) · [Адаптер LMX: document.lm2:89522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-89522) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_952eb52e838b3243).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Message Passing Interface](https://ru.wikipedia.org/wiki/Message_Passing_Interface) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iget_vara_longlong`](../../docs/core_catalog/bindings/document.lm2#L89594)

  **Форма вызова [`ncmpi_iget_vara_longlong`](../../docs/core_catalog/bindings/document.lm2#L89594):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_vara_longlong(input_ncid input_varid input_start input_count input_ip input_req)
  ```

  Источник: [pnetcdf.h.in:2731](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2731) · [Адаптер LMX: document.lm2:89576](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-89576) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_107517a768862e07).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Message Passing Interface](https://ru.wikipedia.org/wiki/Message_Passing_Interface) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iget_vara_schar`](../../docs/core_catalog/bindings/document.lm2#L89648)

  **Форма вызова [`ncmpi_iget_vara_schar`](../../docs/core_catalog/bindings/document.lm2#L89648):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_vara_schar(input_ncid input_varid input_start input_count input_ip input_req)
  ```

  Источник: [pnetcdf.h.in:2707](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2707) · [Адаптер LMX: document.lm2:89630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-89630) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_32597bd295fafdcd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Message Passing Interface](https://ru.wikipedia.org/wiki/Message_Passing_Interface) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iget_vara_short`](../../docs/core_catalog/bindings/document.lm2#L89702)

  **Форма вызова [`ncmpi_iget_vara_short`](../../docs/core_catalog/bindings/document.lm2#L89702):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_vara_short(input_ncid input_varid input_start input_count input_ip input_req)
  ```

  Источник: [pnetcdf.h.in:2715](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2715) · [Адаптер LMX: document.lm2:89684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-89684) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_a1e33e6fa311689d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Message Passing Interface](https://ru.wikipedia.org/wiki/Message_Passing_Interface) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iget_vara_text`](../../docs/core_catalog/bindings/document.lm2#L85396)

  **Форма вызова [`ncmpi_iget_vara_text`](../../docs/core_catalog/bindings/document.lm2#L85396):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_vara_text(input_ncid input_varid input_start input_count input_ip input_req)
  ```

  Источник: [pnetcdf.h.in:2711](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2711) · [Адаптер LMX: document.lm2:85378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-85378) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_d65cf93e2e3054a3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Message Passing Interface](https://ru.wikipedia.org/wiki/Message_Passing_Interface) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iget_vara_uchar`](../../docs/core_catalog/bindings/document.lm2#L89756)

  **Форма вызова [`ncmpi_iget_vara_uchar`](../../docs/core_catalog/bindings/document.lm2#L89756):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_vara_uchar(input_ncid input_varid input_start input_count input_ip input_req)
  ```

  Источник: [pnetcdf.h.in:2792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2792) · [Адаптер LMX: document.lm2:89738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-89738) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_ea84a904bf7203b4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Message Passing Interface](https://ru.wikipedia.org/wiki/Message_Passing_Interface) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iget_vara_uint`](../../docs/core_catalog/bindings/document.lm2#L89810)

  **Форма вызова [`ncmpi_iget_vara_uint`](../../docs/core_catalog/bindings/document.lm2#L89810):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_vara_uint(input_ncid input_varid input_start input_count input_ip input_req)
  ```

  Источник: [pnetcdf.h.in:2800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2800) · [Адаптер LMX: document.lm2:89792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-89792) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_8624778209ec5750).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Message Passing Interface](https://ru.wikipedia.org/wiki/Message_Passing_Interface) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iget_vara_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L89864)

  **Форма вызова [`ncmpi_iget_vara_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L89864):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_vara_ulonglong(input_ncid input_varid input_start input_count input_ip input_req)
  ```

  Источник: [pnetcdf.h.in:2808](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2808) · [Адаптер LMX: document.lm2:89846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-89846) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_85fe0aa8a92bd10b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Message Passing Interface](https://ru.wikipedia.org/wiki/Message_Passing_Interface) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iget_vara_ushort`](../../docs/core_catalog/bindings/document.lm2#L89918)

  **Форма вызова [`ncmpi_iget_vara_ushort`](../../docs/core_catalog/bindings/document.lm2#L89918):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_vara_ushort(input_ncid input_varid input_start input_count input_ip input_req)
  ```

  Источник: [pnetcdf.h.in:2796](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2796) · [Адаптер LMX: document.lm2:89900](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-89900) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_6fa828e8a02cafa6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Message Passing Interface](https://ru.wikipedia.org/wiki/Message_Passing_Interface) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

### Блок с шагом по координатам

stride выбирает расстояние между соседними элементами по каждой оси файла.

| Аргументы | Назначение и использование |
| --- | --- |
| `ncid`, `varid` | Идентификатор файла/группы и, при работе с данными, переменной. Суффиксы in/out различают источник и назначение копирования. |
| `ip` | Назначение чтения: буфер одной переменной или массив буферов для нескольких переменных. Типизированный суффикс выбирает представление элементов в памяти. |
| `start`, `count`, `startp`, `countp` | Indexp/start выбирает начальные координаты от 0, count — число элементов по каждой оси. Varn использует num пар starts/counts, mget/mput — num переменных из varids. |
| `stride`, `stridep` | Stride задаёт шаг по координатам файла. Imap задаёт шаг между элементами по осям в памяти, в единицах элементов, а не байтов; массивы относятся к отдельным переменным. |
| `bufcount`, `buftype` | Обобщённый PnetCDF-интерфейс описывает память количеством и MPI datatype; filetype задаёт расположение данных в файле для vard. |

- [`document\netcdf\nc_get_vars`](../../docs/core_catalog/bindings/document.lm2#L74421)

  Чтение фрагментов array значений.

  **Форма вызова [`nc_get_vars`](../../docs/core_catalog/bindings/document.lm2#L74421):**

  ```lm2
  document\netcdf\netcdf\nc_get_vars(input_ncid input_varid input_startp input_countp input_stridep input_ip)
  ```

  <a id="worked-capi_e8141bdc3075ef89"></a>
  **Пример на LMX · `nc_get_vars`**

  Проверим, успешно ли завершился вызов `nc_get_vars`.

  ```lm2
  int: status := document\netcdf\netcdf\nc_get_vars(ncid varid startp countp stridep ip)
  int: succeeded := status = 0
  ```

  При успехе получим 1. При ошибке исходный код остаётся в `status`, по нему можно уточнить причину.

  **Реализация C:** [dvarget.c:1173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=ru#line-1173)

  Источник: [netcdf.h:929](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-929) · [Адаптер LMX: document.lm2:74401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-74401) · [netcdf.h:931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-931) · [Адаптер LMX: document.lm2:74401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-74401)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_e8141bdc3075ef89).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_vars_double`](../../docs/core_catalog/bindings/document.lm2#L74469)

  **Форма вызова [`nc_get_vars_double`](../../docs/core_catalog/bindings/document.lm2#L74469):**

  ```lm2
  document\netcdf\netcdf\nc_get_vars_double(input_ncid input_varid input_startp input_countp input_stridep input_ip)
  ```

  **Реализация C:** [dvarget.c:1245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=ru#line-1245)

  Источник: [netcdf.h:1561](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1561) · [Адаптер LMX: document.lm2:74450](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-74450) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_e4caa6fa01973266).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_vars_float`](../../docs/core_catalog/bindings/document.lm2#L74493)

  **Форма вызова [`nc_get_vars_float`](../../docs/core_catalog/bindings/document.lm2#L74493):**

  ```lm2
  document\netcdf\netcdf\nc_get_vars_float(input_ncid input_varid input_startp input_countp input_stridep input_ip)
  ```

  **Реализация C:** [dvarget.c:1236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=ru#line-1236)

  Источник: [netcdf.h:1551](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1551) · [Адаптер LMX: document.lm2:74474](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-74474) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_1845a114802777ea).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_vars_int`](../../docs/core_catalog/bindings/document.lm2#L74517)

  **Форма вызова [`nc_get_vars_int`](../../docs/core_catalog/bindings/document.lm2#L74517):**

  ```lm2
  document\netcdf\netcdf\nc_get_vars_int(input_ncid input_varid input_startp input_countp input_stridep input_ip)
  ```

  **Реализация C:** [dvarget.c:1218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=ru#line-1218)

  Источник: [netcdf.h:1531](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1531) · [Адаптер LMX: document.lm2:74498](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-74498) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_d19971c7e7214344).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_vars_long`](../../docs/core_catalog/bindings/document.lm2#L74541)

  **Форма вызова [`nc_get_vars_long`](../../docs/core_catalog/bindings/document.lm2#L74541):**

  ```lm2
  document\netcdf\netcdf\nc_get_vars_long(input_ncid input_varid input_startp input_countp input_stridep input_ip)
  ```

  **Реализация C:** [dvarget.c:1227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=ru#line-1227)

  Источник: [netcdf.h:1541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1541) · [Адаптер LMX: document.lm2:74522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-74522) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_c13c95162afa149c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_vars_longlong`](../../docs/core_catalog/bindings/document.lm2#L74565)

  **Форма вызова [`nc_get_vars_longlong`](../../docs/core_catalog/bindings/document.lm2#L74565):**

  ```lm2
  document\netcdf\netcdf\nc_get_vars_longlong(input_ncid input_varid input_startp input_countp input_stridep input_ip)
  ```

  **Реализация C:** [dvarget.c:1281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=ru#line-1281)

  Источник: [netcdf.h:1591](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1591) · [Адаптер LMX: document.lm2:74546](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-74546) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_36a7308548d207f3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_vars_schar`](../../docs/core_catalog/bindings/document.lm2#L74613)

  **Форма вызова [`nc_get_vars_schar`](../../docs/core_catalog/bindings/document.lm2#L74613):**

  ```lm2
  document\netcdf\netcdf\nc_get_vars_schar(input_ncid input_varid input_startp input_countp input_stridep input_ip)
  ```

  **Реализация C:** [dvarget.c:1191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=ru#line-1191)

  Источник: [netcdf.h:1511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1511) · [Адаптер LMX: document.lm2:74594](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-74594) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_58d87e7f678ae7f5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_vars_short`](../../docs/core_catalog/bindings/document.lm2#L74637)

  **Форма вызова [`nc_get_vars_short`](../../docs/core_catalog/bindings/document.lm2#L74637):**

  ```lm2
  document\netcdf\netcdf\nc_get_vars_short(input_ncid input_varid input_startp input_countp input_stridep input_ip)
  ```

  **Реализация C:** [dvarget.c:1209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=ru#line-1209)

  Источник: [netcdf.h:1521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1521) · [Адаптер LMX: document.lm2:74618](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-74618) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_347db1c0a940bbd1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_vars_string`](../../docs/core_catalog/bindings/document.lm2#L74589)

  **Форма вызова [`nc_get_vars_string`](../../docs/core_catalog/bindings/document.lm2#L74589):**

  ```lm2
  document\netcdf\netcdf\nc_get_vars_string(input_ncid input_varid input_startp input_countp input_stridep input_ip)
  ```

  **Реализация C:** [dvarget.c:1299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=ru#line-1299)

  Источник: [netcdf.h:1611](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1611) · [Адаптер LMX: document.lm2:74570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-74570) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_04dde6303bfd1f60).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_vars_text`](../../docs/core_catalog/bindings/document.lm2#L74445)

  **Форма вызова [`nc_get_vars_text`](../../docs/core_catalog/bindings/document.lm2#L74445):**

  ```lm2
  document\netcdf\netcdf\nc_get_vars_text(input_ncid input_varid input_startp input_countp input_stridep input_ip)
  ```

  **Реализация C:** [dvarget.c:1182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=ru#line-1182)

  Источник: [netcdf.h:1491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1491) · [Адаптер LMX: document.lm2:74426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-74426) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_82968208d987a89c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_vars_ubyte`](../../docs/core_catalog/bindings/document.lm2#L74661)

  **Форма вызова [`nc_get_vars_ubyte`](../../docs/core_catalog/bindings/document.lm2#L74661):**

  ```lm2
  document\netcdf\netcdf\nc_get_vars_ubyte(input_ncid input_varid input_startp input_countp input_stridep input_ip)
  ```

  **Реализация C:** [dvarget.c:1254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=ru#line-1254)

  Источник: [netcdf.h:1925](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1925) · [Адаптер LMX: document.lm2:74642](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-74642) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_c9a4fbb445eaa706).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_vars_uchar`](../../docs/core_catalog/bindings/document.lm2#L74675)

  **Форма вызова [`nc_get_vars_uchar`](../../docs/core_catalog/bindings/document.lm2#L74675):**

  ```lm2
  document\netcdf\netcdf\nc_get_vars_uchar(input_ncid input_varid input_startp input_countp input_stridep input_ip)
  ```

  **Реализация C:** [dvarget.c:1200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=ru#line-1200)

  Источник: [netcdf.h:1501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1501) · [Адаптер LMX: document.lm2:74642](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-74642) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_88360c96f22d26c3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_vars_uint`](../../docs/core_catalog/bindings/document.lm2#L74699)

  **Форма вызова [`nc_get_vars_uint`](../../docs/core_catalog/bindings/document.lm2#L74699):**

  ```lm2
  document\netcdf\netcdf\nc_get_vars_uint(input_ncid input_varid input_startp input_countp input_stridep input_ip)
  ```

  **Реализация C:** [dvarget.c:1272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=ru#line-1272)

  Источник: [netcdf.h:1581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1581) · [Адаптер LMX: document.lm2:74680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-74680) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_d7b6dd899aa1e69a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_vars_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L74723)

  **Форма вызова [`nc_get_vars_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L74723):**

  ```lm2
  document\netcdf\netcdf\nc_get_vars_ulonglong(input_ncid input_varid input_startp input_countp input_stridep input_ip)
  ```

  **Реализация C:** [dvarget.c:1290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=ru#line-1290)

  Источник: [netcdf.h:1601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1601) · [Адаптер LMX: document.lm2:74704](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-74704) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_fc05a12022fe9283).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_vars_ushort`](../../docs/core_catalog/bindings/document.lm2#L74747)

  **Форма вызова [`nc_get_vars_ushort`](../../docs/core_catalog/bindings/document.lm2#L74747):**

  ```lm2
  document\netcdf\netcdf\nc_get_vars_ushort(input_ncid input_varid input_startp input_countp input_stridep input_ip)
  ```

  **Реализация C:** [dvarget.c:1263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=ru#line-1263)

  Источник: [netcdf.h:1571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1571) · [Адаптер LMX: document.lm2:74728](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-74728) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_8d4803545d2cb362).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\ncmpi_get_vars`](../../docs/core_catalog/bindings/document.lm2#L87583)

  **Форма вызова [`ncmpi_get_vars`](../../docs/core_catalog/bindings/document.lm2#L87583):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_vars(input_ncid input_varid input_start input_count input_stride input_ip input_bufcount input_buftype)
  ```

  Источник: [pnetcdf.h.in:1672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-1672) · [Адаптер LMX: document.lm2:87559](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-87559) · [var_getput.m4:376](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L376)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_037f8a0d1d9f0aac).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_vars_all`](../../docs/core_catalog/bindings/document.lm2#L87600)

  **Форма вызова [`ncmpi_get_vars_all`](../../docs/core_catalog/bindings/document.lm2#L87600):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_vars_all(input_ncid input_varid input_start input_count input_stride input_ip input_bufcount input_buftype)
  ```

  Источник: [pnetcdf.h.in:1676](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-1676) · [Адаптер LMX: document.lm2:87559](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-87559) · [var_getput.m4:376](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L376)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_881e15e2b0ce21e9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_vars_double`](../../docs/core_catalog/bindings/document.lm2#L85455)

  **Форма вызова [`ncmpi_get_vars_double`](../../docs/core_catalog/bindings/document.lm2#L85455):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_vars_double(input_ncid input_varid input_start input_count input_stride input_ip)
  ```

  Источник: [pnetcdf.h.in:1718](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-1718) · [Адаптер LMX: document.lm2:85437](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-85437) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_fee0660f64bb0052).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_vars_double_all`](../../docs/core_catalog/bindings/document.lm2#L85468)

  **Форма вызова [`ncmpi_get_vars_double_all`](../../docs/core_catalog/bindings/document.lm2#L85468):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_vars_double_all(input_ncid input_varid input_start input_count input_stride input_ip)
  ```

  Источник: [pnetcdf.h.in:1721](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-1721) · [Адаптер LMX: document.lm2:85437](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-85437) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_b13c9a3e40186bca).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_vars_float`](../../docs/core_catalog/bindings/document.lm2#L85491)

  **Форма вызова [`ncmpi_get_vars_float`](../../docs/core_catalog/bindings/document.lm2#L85491):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_vars_float(input_ncid input_varid input_start input_count input_stride input_ip)
  ```

  Источник: [pnetcdf.h.in:1711](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-1711) · [Адаптер LMX: document.lm2:85473](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-85473) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_965ee5f2a159a299).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_vars_float_all`](../../docs/core_catalog/bindings/document.lm2#L85504)

  **Форма вызова [`ncmpi_get_vars_float_all`](../../docs/core_catalog/bindings/document.lm2#L85504):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_vars_float_all(input_ncid input_varid input_start input_count input_stride input_ip)
  ```

  Источник: [pnetcdf.h.in:1714](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-1714) · [Адаптер LMX: document.lm2:85473](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-85473) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_8c0ca5f061e378d1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_vars_int`](../../docs/core_catalog/bindings/document.lm2#L85527)

  **Форма вызова [`ncmpi_get_vars_int`](../../docs/core_catalog/bindings/document.lm2#L85527):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_vars_int(input_ncid input_varid input_start input_count input_stride input_ip)
  ```

  Источник: [pnetcdf.h.in:1704](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-1704) · [Адаптер LMX: document.lm2:85509](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-85509) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_5ecd7a15cd428605).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_vars_int_all`](../../docs/core_catalog/bindings/document.lm2#L85540)

  **Форма вызова [`ncmpi_get_vars_int_all`](../../docs/core_catalog/bindings/document.lm2#L85540):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_vars_int_all(input_ncid input_varid input_start input_count input_stride input_ip)
  ```

  Источник: [pnetcdf.h.in:1707](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-1707) · [Адаптер LMX: document.lm2:85509](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-85509) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_fb9307434fde394d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_vars_long`](../../docs/core_catalog/bindings/document.lm2#L85563)

  **Форма вызова [`ncmpi_get_vars_long`](../../docs/core_catalog/bindings/document.lm2#L85563):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_vars_long(input_ncid input_varid input_start input_count input_stride input_ip)
  ```

  Источник: [pnetcdf.h.in:1809](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-1809) · [Адаптер LMX: document.lm2:85545](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-85545) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_1b1ba5d33b09ffde).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_vars_long_all`](../../docs/core_catalog/bindings/document.lm2#L85576)

  **Форма вызова [`ncmpi_get_vars_long_all`](../../docs/core_catalog/bindings/document.lm2#L85576):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_vars_long_all(input_ncid input_varid input_start input_count input_stride input_ip)
  ```

  Источник: [pnetcdf.h.in:1813](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-1813) · [Адаптер LMX: document.lm2:85545](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-85545) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_bd88e04ba3ca5dd6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_vars_longlong`](../../docs/core_catalog/bindings/document.lm2#L87541)

  **Форма вызова [`ncmpi_get_vars_longlong`](../../docs/core_catalog/bindings/document.lm2#L87541):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_vars_longlong(input_ncid input_varid input_start input_count input_stride input_ip)
  ```

  Источник: [pnetcdf.h.in:1725](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-1725) · [Адаптер LMX: document.lm2:87523](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-87523) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_47031b4f3fd8a3cf).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_vars_longlong_all`](../../docs/core_catalog/bindings/document.lm2#L87554)

  **Форма вызова [`ncmpi_get_vars_longlong_all`](../../docs/core_catalog/bindings/document.lm2#L87554):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_vars_longlong_all(input_ncid input_varid input_start input_count input_stride input_ip)
  ```

  Источник: [pnetcdf.h.in:1729](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-1729) · [Адаптер LMX: document.lm2:87523](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-87523) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_eefc6c6172a33048).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_vars_schar`](../../docs/core_catalog/bindings/document.lm2#L85599)

  **Форма вызова [`ncmpi_get_vars_schar`](../../docs/core_catalog/bindings/document.lm2#L85599):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_vars_schar(input_ncid input_varid input_start input_count input_stride input_ip)
  ```

  Источник: [pnetcdf.h.in:1681](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-1681) · [Адаптер LMX: document.lm2:85581](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-85581) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_65842e59410aade4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_vars_schar_all`](../../docs/core_catalog/bindings/document.lm2#L85612)

  **Форма вызова [`ncmpi_get_vars_schar_all`](../../docs/core_catalog/bindings/document.lm2#L85612):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_vars_schar_all(input_ncid input_varid input_start input_count input_stride input_ip)
  ```

  Источник: [pnetcdf.h.in:1685](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-1685) · [Адаптер LMX: document.lm2:85581](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-85581) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_ea73c0363e146589).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_vars_short`](../../docs/core_catalog/bindings/document.lm2#L85635)

  **Форма вызова [`ncmpi_get_vars_short`](../../docs/core_catalog/bindings/document.lm2#L85635):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_vars_short(input_ncid input_varid input_start input_count input_stride input_ip)
  ```

  Источник: [pnetcdf.h.in:1697](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-1697) · [Адаптер LMX: document.lm2:85617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-85617) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_91ef83b1f600dd30).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_vars_short_all`](../../docs/core_catalog/bindings/document.lm2#L85648)

  **Форма вызова [`ncmpi_get_vars_short_all`](../../docs/core_catalog/bindings/document.lm2#L85648):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_vars_short_all(input_ncid input_varid input_start input_count input_stride input_ip)
  ```

  Источник: [pnetcdf.h.in:1700](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-1700) · [Адаптер LMX: document.lm2:85617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-85617) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_f5b2f0aa8d67269e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_vars_text`](../../docs/core_catalog/bindings/document.lm2#L85419)

  **Форма вызова [`ncmpi_get_vars_text`](../../docs/core_catalog/bindings/document.lm2#L85419):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_vars_text(input_ncid input_varid input_start input_count input_stride input_ip)
  ```

  Источник: [pnetcdf.h.in:1690](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-1690) · [Адаптер LMX: document.lm2:85401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-85401) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_6f4fbcaaeb81e0f0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_vars_text_all`](../../docs/core_catalog/bindings/document.lm2#L85432)

  **Форма вызова [`ncmpi_get_vars_text_all`](../../docs/core_catalog/bindings/document.lm2#L85432):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_vars_text_all(input_ncid input_varid input_start input_count input_stride input_ip)
  ```

  Источник: [pnetcdf.h.in:1693](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-1693) · [Адаптер LMX: document.lm2:85401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-85401) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_c603d2b3dedce4be).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_vars_uchar`](../../docs/core_catalog/bindings/document.lm2#L85671)

  **Форма вызова [`ncmpi_get_vars_uchar`](../../docs/core_catalog/bindings/document.lm2#L85671):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_vars_uchar(input_ncid input_varid input_start input_count input_stride input_ip)
  ```

  Источник: [pnetcdf.h.in:1782](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-1782) · [Адаптер LMX: document.lm2:85653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-85653) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_95337bf8bfac4a2d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_vars_uchar_all`](../../docs/core_catalog/bindings/document.lm2#L85684)

  **Форма вызова [`ncmpi_get_vars_uchar_all`](../../docs/core_catalog/bindings/document.lm2#L85684):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_vars_uchar_all(input_ncid input_varid input_start input_count input_stride input_ip)
  ```

  Источник: [pnetcdf.h.in:1786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-1786) · [Адаптер LMX: document.lm2:85653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-85653) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_5b646d372a9729b4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_vars_uint`](../../docs/core_catalog/bindings/document.lm2#L85707)

  **Форма вызова [`ncmpi_get_vars_uint`](../../docs/core_catalog/bindings/document.lm2#L85707):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_vars_uint(input_ncid input_varid input_start input_count input_stride input_ip)
  ```

  Источник: [pnetcdf.h.in:1800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-1800) · [Адаптер LMX: document.lm2:85689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-85689) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_9473003d3de9b053).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_vars_uint_all`](../../docs/core_catalog/bindings/document.lm2#L85720)

  **Форма вызова [`ncmpi_get_vars_uint_all`](../../docs/core_catalog/bindings/document.lm2#L85720):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_vars_uint_all(input_ncid input_varid input_start input_count input_stride input_ip)
  ```

  Источник: [pnetcdf.h.in:1804](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-1804) · [Адаптер LMX: document.lm2:85689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-85689) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_80bfee7484ae6971).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_vars_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L86041)

  **Форма вызова [`ncmpi_get_vars_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L86041):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_vars_ulonglong(input_ncid input_varid input_start input_count input_stride input_ip)
  ```

  Источник: [pnetcdf.h.in:1818](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-1818) · [Адаптер LMX: document.lm2:86023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-86023) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_015f1803f76c661e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_vars_ulonglong_all`](../../docs/core_catalog/bindings/document.lm2#L86054)

  **Форма вызова [`ncmpi_get_vars_ulonglong_all`](../../docs/core_catalog/bindings/document.lm2#L86054):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_vars_ulonglong_all(input_ncid input_varid input_start input_count input_stride input_ip)
  ```

  Источник: [pnetcdf.h.in:1822](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-1822) · [Адаптер LMX: document.lm2:86023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-86023) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_b2da4cfcd6c6adf1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_vars_ushort`](../../docs/core_catalog/bindings/document.lm2#L85743)

  **Форма вызова [`ncmpi_get_vars_ushort`](../../docs/core_catalog/bindings/document.lm2#L85743):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_vars_ushort(input_ncid input_varid input_start input_count input_stride input_ip)
  ```

  Источник: [pnetcdf.h.in:1791](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-1791) · [Адаптер LMX: document.lm2:85725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-85725) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_0fd8a79ac5d8e9a0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_vars_ushort_all`](../../docs/core_catalog/bindings/document.lm2#L85756)

  **Форма вызова [`ncmpi_get_vars_ushort_all`](../../docs/core_catalog/bindings/document.lm2#L85756):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_vars_ushort_all(input_ncid input_varid input_start input_count input_stride input_ip)
  ```

  Источник: [pnetcdf.h.in:1795](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-1795) · [Адаптер LMX: document.lm2:85725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-85725) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_20af33bff8f98ac3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

### Размещение блока в памяти

imap задаёт расстояния между элементами по осям в памяти, отдельно от шага в файле.

| Аргументы | Назначение и использование |
| --- | --- |
| `ncid`, `varid` | Идентификатор файла/группы и, при работе с данными, переменной. Суффиксы in/out различают источник и назначение копирования. |
| `memtype` | Тип хранимого или передаваемого значения. Аргументы с окончанием p возвращают идентификатор типа там, где метод его создаёт/запрашивает. |
| `ip`, `value0` | Назначение чтения: буфер одной переменной или массив буферов для нескольких переменных. Типизированный суффикс выбирает представление элементов в памяти. |
| `start`, `count`, `startp`, `countp` | Indexp/start выбирает начальные координаты от 0, count — число элементов по каждой оси. Varn использует num пар starts/counts, mget/mput — num переменных из varids. |
| `stride`, `imap`, `imapp`, `stridep` | Stride задаёт шаг по координатам файла. Imap задаёт шаг между элементами по осям в памяти, в единицах элементов, а не байтов; массивы относятся к отдельным переменным. |
| `bufcount`, `buftype` | Обобщённый PnetCDF-интерфейс описывает память количеством и MPI datatype; filetype задаёт расположение данных в файле для vard. |
| `req` | Получает идентификатор неблокирующего запроса. Его передают wait/wait_all; используемый запросом буфер сохраняют до завершения. |

- [`document\netcdf\NC_NOTNC3_get_varm`](../../docs/core_catalog/bindings/document.lm2#L73974)

  Эти function предназначены для уровней диспетчеризации, которые не хотят реализовывать устаревшие function varm. Они возвращают NC_ENOTNC3.

  **Результат:** ::NC_ENOTNC3 Не является файлом классического format netCDF.

  **Форма вызова [`NC_NOTNC3_get_varm`](../../docs/core_catalog/bindings/document.lm2#L73974):**

  ```lm2
  document\netcdf\netcdf\NC_NOTNC3_get_varm(input_ncid input_varid input_start input_edges input_stride input_imapp input_value0 input_memtype)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function делает что-либо только для файлов netcdf-3.

  </details>

  **Реализация C:** [dnotnc3.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc3.c&lang=ru#line-28)

  Источник: [dnotnc3.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc3.c&lang=ru#line-12) · [netcdf_dispatch.h.in:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_dispatch.h.in&lang=ru#line-240) · [Адаптер LMX: document.lm2:73952](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-73952)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_89dd6b64e108e650).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_varm`](../../docs/core_catalog/bindings/document.lm2#L73274)

  Чтение сопоставленных фрагментов array значений.

  **Форма вызова [`nc_get_varm`](../../docs/core_catalog/bindings/document.lm2#L73274):**

  ```lm2
  document\netcdf\netcdf\nc_get_varm(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_ip)
  ```

  <a id="worked-capi_4458c297146ec4d4"></a>
  **Пример на LMX · `nc_get_varm`**

  Проверим, успешно ли завершился вызов `nc_get_varm`.

  ```lm2
  int: status := document\netcdf\netcdf\nc_get_varm(ncid varid startp countp stridep imapp ip)
  int: succeeded := status = 0
  ```

  При успехе получим 1. При ошибке исходный код остаётся в `status`, по нему можно уточнить причину.

  **Реализация C:** [dvarget.c:1370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=ru#line-1370)

  Источник: [netcdf.h:941](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-941) · [Адаптер LMX: document.lm2:73251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-73251) · [netcdf.h:943](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-943) · [Адаптер LMX: document.lm2:73251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-73251)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_4458c297146ec4d4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_varm_double`](../../docs/core_catalog/bindings/document.lm2#L73301)

  **Форма вызова [`nc_get_varm_double`](../../docs/core_catalog/bindings/document.lm2#L73301):**

  ```lm2
  document\netcdf\netcdf\nc_get_varm_double(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_ip)
  ```

  **Реализация C:** [dvarget.c:1432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=ru#line-1432)

  Источник: [netcdf.h:1694](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1694) · [Адаптер LMX: document.lm2:73279](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-73279) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_65eca8f57e721b99).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_varm_float`](../../docs/core_catalog/bindings/document.lm2#L73798)

  **Форма вызова [`nc_get_varm_float`](../../docs/core_catalog/bindings/document.lm2#L73798):**

  ```lm2
  document\netcdf\netcdf\nc_get_varm_float(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_ip)
  ```

  **Реализация C:** [dvarget.c:1423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=ru#line-1423)

  Источник: [netcdf.h:1684](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1684) · [Адаптер LMX: document.lm2:73776](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-73776) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_cb3fb1868cd5bc30).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_varm_int`](../../docs/core_catalog/bindings/document.lm2#L73878)

  **Форма вызова [`nc_get_varm_int`](../../docs/core_catalog/bindings/document.lm2#L73878):**

  ```lm2
  document\netcdf\netcdf\nc_get_varm_int(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_ip)
  ```

  **Реализация C:** [dvarget.c:1405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=ru#line-1405)

  Источник: [netcdf.h:1664](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1664) · [Адаптер LMX: document.lm2:73856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-73856) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_6bd5b192cf92721f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_varm_long`](../../docs/core_catalog/bindings/document.lm2#L73463)

  **Форма вызова [`nc_get_varm_long`](../../docs/core_catalog/bindings/document.lm2#L73463):**

  ```lm2
  document\netcdf\netcdf\nc_get_varm_long(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_ip)
  ```

  **Реализация C:** [dvarget.c:1414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=ru#line-1414)

  Источник: [netcdf.h:1674](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1674) · [Адаптер LMX: document.lm2:73441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-73441) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_067c28d5a699a2f3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_varm_longlong`](../../docs/core_catalog/bindings/document.lm2#L74001)

  **Форма вызова [`nc_get_varm_longlong`](../../docs/core_catalog/bindings/document.lm2#L74001):**

  ```lm2
  document\netcdf\netcdf\nc_get_varm_longlong(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_ip)
  ```

  **Реализация C:** [dvarget.c:1471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=ru#line-1471)

  Источник: [netcdf.h:1724](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1724) · [Адаптер LMX: document.lm2:73979](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-73979) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_9378fae2c103d6ae).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_varm_schar`](../../docs/core_catalog/bindings/document.lm2#L73771)

  **Форма вызова [`nc_get_varm_schar`](../../docs/core_catalog/bindings/document.lm2#L73771):**

  ```lm2
  document\netcdf\netcdf\nc_get_varm_schar(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_ip)
  ```

  **Реализация C:** [dvarget.c:1378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=ru#line-1378)

  Источник: [netcdf.h:1644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1644) · [Адаптер LMX: document.lm2:73749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-73749) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_5ece48cf4cf9cdd5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_varm_short`](../../docs/core_catalog/bindings/document.lm2#L74396)

  **Форма вызова [`nc_get_varm_short`](../../docs/core_catalog/bindings/document.lm2#L74396):**

  ```lm2
  document\netcdf\netcdf\nc_get_varm_short(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_ip)
  ```

  **Реализация C:** [dvarget.c:1397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=ru#line-1397)

  Источник: [netcdf.h:1654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1654) · [Адаптер LMX: document.lm2:74374](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-74374) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_15a4540577edb28e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_varm_string`](../../docs/core_catalog/bindings/document.lm2#L73692)

  **Форма вызова [`nc_get_varm_string`](../../docs/core_catalog/bindings/document.lm2#L73692):**

  ```lm2
  document\netcdf\netcdf\nc_get_varm_string(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_ip)
  ```

  **Реализация C:** [dvarget.c:1499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=ru#line-1499)

  Источник: [netcdf.h:1744](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1744) · [Адаптер LMX: document.lm2:73670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-73670) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_599fe5c498abfbc8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_varm_text`](../../docs/core_catalog/bindings/document.lm2#L73328)

  **Форма вызова [`nc_get_varm_text`](../../docs/core_catalog/bindings/document.lm2#L73328):**

  ```lm2
  document\netcdf\netcdf\nc_get_varm_text(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_ip)
  ```

  **Реализация C:** [dvarget.c:1490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=ru#line-1490)

  Источник: [netcdf.h:1624](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1624) · [Адаптер LMX: document.lm2:73306](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-73306) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_107aaa0b2bced2db).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_varm_ubyte`](../../docs/core_catalog/bindings/document.lm2#L73596)

  **Форма вызова [`nc_get_varm_ubyte`](../../docs/core_catalog/bindings/document.lm2#L73596):**

  ```lm2
  document\netcdf\netcdf\nc_get_varm_ubyte(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_ip)
  ```

  **Реализация C:** [dvarget.c:1441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=ru#line-1441)

  Источник: [netcdf.h:1933](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1933) · [Адаптер LMX: document.lm2:73574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-73574) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_77df858f1fe6fa2a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_varm_uchar`](../../docs/core_catalog/bindings/document.lm2#L73612)

  **Форма вызова [`nc_get_varm_uchar`](../../docs/core_catalog/bindings/document.lm2#L73612):**

  ```lm2
  document\netcdf\netcdf\nc_get_varm_uchar(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_ip)
  ```

  **Реализация C:** [dvarget.c:1388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=ru#line-1388)

  Источник: [netcdf.h:1634](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1634) · [Адаптер LMX: document.lm2:73574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-73574) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_06d98ccb64ba8278).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_varm_uint`](../../docs/core_catalog/bindings/document.lm2#L73409)

  **Форма вызова [`nc_get_varm_uint`](../../docs/core_catalog/bindings/document.lm2#L73409):**

  ```lm2
  document\netcdf\netcdf\nc_get_varm_uint(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_ip)
  ```

  **Реализация C:** [dvarget.c:1461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=ru#line-1461)

  Источник: [netcdf.h:1714](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1714) · [Адаптер LMX: document.lm2:73387](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-73387) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_327b279bf2da909e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_varm_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L73382)

  **Форма вызова [`nc_get_varm_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L73382):**

  ```lm2
  document\netcdf\netcdf\nc_get_varm_ulonglong(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_ip)
  ```

  **Реализация C:** [dvarget.c:1480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=ru#line-1480)

  Источник: [netcdf.h:1734](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1734) · [Адаптер LMX: document.lm2:73360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-73360) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_4ff5f4fe763c0a75).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_varm_ushort`](../../docs/core_catalog/bindings/document.lm2#L73543)

  **Форма вызова [`nc_get_varm_ushort`](../../docs/core_catalog/bindings/document.lm2#L73543):**

  ```lm2
  document\netcdf\netcdf\nc_get_varm_ushort(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_ip)
  ```

  **Реализация C:** [dvarget.c:1451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=ru#line-1451)

  Источник: [netcdf.h:1704](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1704) · [Адаптер LMX: document.lm2:73521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-73521) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_b975e91eb6f251a3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\ncmpi_get_varm`](../../docs/core_catalog/bindings/document.lm2#L87364)

  **Форма вызова [`ncmpi_get_varm`](../../docs/core_catalog/bindings/document.lm2#L87364):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_varm(input_ncid input_varid input_start input_count input_stride input_imap input_ip input_bufcount input_buftype)
  ```

  Источник: [pnetcdf.h.in:1907](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-1907) · [Адаптер LMX: document.lm2:87337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-87337) · [var_getput.m4:376](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L376)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_0cde8682920ca1da).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_varm_all`](../../docs/core_catalog/bindings/document.lm2#L87383)

  **Форма вызова [`ncmpi_get_varm_all`](../../docs/core_catalog/bindings/document.lm2#L87383):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_varm_all(input_ncid input_varid input_start input_count input_stride input_imap input_ip input_bufcount input_buftype)
  ```

  Источник: [pnetcdf.h.in:1912](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-1912) · [Адаптер LMX: document.lm2:87337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-87337) · [var_getput.m4:376](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L376)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_229786e3f0b33916).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_varm_double`](../../docs/core_catalog/bindings/document.lm2#L87710)

  **Форма вызова [`ncmpi_get_varm_double`](../../docs/core_catalog/bindings/document.lm2#L87710):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_varm_double(input_ncid input_varid input_start input_count input_stride input_imap input_ip)
  ```

  Источник: [pnetcdf.h.in:1963](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-1963) · [Адаптер LMX: document.lm2:87689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-87689) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_7f8dbd418d48ec2e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_varm_double_all`](../../docs/core_catalog/bindings/document.lm2#L87725)

  **Форма вызова [`ncmpi_get_varm_double_all`](../../docs/core_catalog/bindings/document.lm2#L87725):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_varm_double_all(input_ncid input_varid input_start input_count input_stride input_imap input_ip)
  ```

  Источник: [pnetcdf.h.in:1967](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-1967) · [Адаптер LMX: document.lm2:87689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-87689) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_9ebdc7e6c9d1d746).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_varm_float`](../../docs/core_catalog/bindings/document.lm2#L87159)

  **Форма вызова [`ncmpi_get_varm_float`](../../docs/core_catalog/bindings/document.lm2#L87159):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_varm_float(input_ncid input_varid input_start input_count input_stride input_imap input_ip)
  ```

  Источник: [pnetcdf.h.in:1954](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-1954) · [Адаптер LMX: document.lm2:87138](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-87138) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_f3682410e2c32654).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_varm_float_all`](../../docs/core_catalog/bindings/document.lm2#L87174)

  **Форма вызова [`ncmpi_get_varm_float_all`](../../docs/core_catalog/bindings/document.lm2#L87174):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_varm_float_all(input_ncid input_varid input_start input_count input_stride input_imap input_ip)
  ```

  Источник: [pnetcdf.h.in:1958](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-1958) · [Адаптер LMX: document.lm2:87138](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-87138) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_8627485bb4fe2912).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_varm_int`](../../docs/core_catalog/bindings/document.lm2#L86205)

  **Форма вызова [`ncmpi_get_varm_int`](../../docs/core_catalog/bindings/document.lm2#L86205):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_varm_int(input_ncid input_varid input_start input_count input_stride input_imap input_ip)
  ```

  Источник: [pnetcdf.h.in:1945](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-1945) · [Адаптер LMX: document.lm2:86184](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-86184) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_21569cd3ff506e8e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_varm_int_all`](../../docs/core_catalog/bindings/document.lm2#L86220)

  **Форма вызова [`ncmpi_get_varm_int_all`](../../docs/core_catalog/bindings/document.lm2#L86220):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_varm_int_all(input_ncid input_varid input_start input_count input_stride input_imap input_ip)
  ```

  Источник: [pnetcdf.h.in:1949](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-1949) · [Адаптер LMX: document.lm2:86184](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-86184) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_c22c264d39230c9c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_varm_long`](../../docs/core_catalog/bindings/document.lm2#L88346)

  **Форма вызова [`ncmpi_get_varm_long`](../../docs/core_catalog/bindings/document.lm2#L88346):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_varm_long(input_ncid input_varid input_start input_count input_stride input_imap input_ip)
  ```

  Источник: [pnetcdf.h.in:2056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2056) · [Адаптер LMX: document.lm2:88325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-88325) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_a9f826adc656f609).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_varm_long_all`](../../docs/core_catalog/bindings/document.lm2#L88361)

  **Форма вызова [`ncmpi_get_varm_long_all`](../../docs/core_catalog/bindings/document.lm2#L88361):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_varm_long_all(input_ncid input_varid input_start input_count input_stride input_imap input_ip)
  ```

  Источник: [pnetcdf.h.in:2060](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2060) · [Адаптер LMX: document.lm2:88325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-88325) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_4f15d5a21f041c99).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_varm_longlong`](../../docs/core_catalog/bindings/document.lm2#L88742)

  **Форма вызова [`ncmpi_get_varm_longlong`](../../docs/core_catalog/bindings/document.lm2#L88742):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_varm_longlong(input_ncid input_varid input_start input_count input_stride input_imap input_ip)
  ```

  Источник: [pnetcdf.h.in:1972](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-1972) · [Адаптер LMX: document.lm2:88721](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-88721) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_7f449cbe917dd419).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_varm_longlong_all`](../../docs/core_catalog/bindings/document.lm2#L88757)

  **Форма вызова [`ncmpi_get_varm_longlong_all`](../../docs/core_catalog/bindings/document.lm2#L88757):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_varm_longlong_all(input_ncid input_varid input_start input_count input_stride input_imap input_ip)
  ```

  Источник: [pnetcdf.h.in:1976](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-1976) · [Адаптер LMX: document.lm2:88721](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-88721) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_3dec4efe11f8c513).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_varm_schar`](../../docs/core_catalog/bindings/document.lm2#L89031)

  **Форма вызова [`ncmpi_get_varm_schar`](../../docs/core_catalog/bindings/document.lm2#L89031):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_varm_schar(input_ncid input_varid input_start input_count input_stride input_imap input_ip)
  ```

  Источник: [pnetcdf.h.in:1918](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-1918) · [Адаптер LMX: document.lm2:89010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-89010) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_afe4a04890a1268d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_varm_schar_all`](../../docs/core_catalog/bindings/document.lm2#L89046)

  **Форма вызова [`ncmpi_get_varm_schar_all`](../../docs/core_catalog/bindings/document.lm2#L89046):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_varm_schar_all(input_ncid input_varid input_start input_count input_stride input_imap input_ip)
  ```

  Источник: [pnetcdf.h.in:1922](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-1922) · [Адаптер LMX: document.lm2:89010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-89010) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_c1bd9f8f7a242143).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_varm_short`](../../docs/core_catalog/bindings/document.lm2#L86569)

  **Форма вызова [`ncmpi_get_varm_short`](../../docs/core_catalog/bindings/document.lm2#L86569):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_varm_short(input_ncid input_varid input_start input_count input_stride input_imap input_ip)
  ```

  Источник: [pnetcdf.h.in:1936](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-1936) · [Адаптер LMX: document.lm2:86548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-86548) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_c6a888f0b39545e4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_varm_short_all`](../../docs/core_catalog/bindings/document.lm2#L86584)

  **Форма вызова [`ncmpi_get_varm_short_all`](../../docs/core_catalog/bindings/document.lm2#L86584):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_varm_short_all(input_ncid input_varid input_start input_count input_stride input_imap input_ip)
  ```

  Источник: [pnetcdf.h.in:1940](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-1940) · [Адаптер LMX: document.lm2:86548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-86548) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_ed42121a5081819e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_varm_text`](../../docs/core_catalog/bindings/document.lm2#L88990)

  **Форма вызова [`ncmpi_get_varm_text`](../../docs/core_catalog/bindings/document.lm2#L88990):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_varm_text(input_ncid input_varid input_start input_count input_stride input_imap input_ip)
  ```

  Источник: [pnetcdf.h.in:1927](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-1927) · [Адаптер LMX: document.lm2:88969](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-88969) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_bb209dcabfd79dfa).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_varm_text_all`](../../docs/core_catalog/bindings/document.lm2#L89005)

  **Форма вызова [`ncmpi_get_varm_text_all`](../../docs/core_catalog/bindings/document.lm2#L89005):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_varm_text_all(input_ncid input_varid input_start input_count input_stride input_imap input_ip)
  ```

  Источник: [pnetcdf.h.in:1931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-1931) · [Адаптер LMX: document.lm2:88969](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-88969) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_255bbcce4a607080).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_varm_uchar`](../../docs/core_catalog/bindings/document.lm2#L88547)

  **Форма вызова [`ncmpi_get_varm_uchar`](../../docs/core_catalog/bindings/document.lm2#L88547):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_varm_uchar(input_ncid input_varid input_start input_count input_stride input_imap input_ip)
  ```

  Источник: [pnetcdf.h.in:2029](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2029) · [Адаптер LMX: document.lm2:88526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-88526) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_dcc8833bce5b585c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_varm_uchar_all`](../../docs/core_catalog/bindings/document.lm2#L88562)

  **Форма вызова [`ncmpi_get_varm_uchar_all`](../../docs/core_catalog/bindings/document.lm2#L88562):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_varm_uchar_all(input_ncid input_varid input_start input_count input_stride input_imap input_ip)
  ```

  Источник: [pnetcdf.h.in:2033](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2033) · [Адаптер LMX: document.lm2:88526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-88526) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_13d9a1a77a9f0f13).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_varm_uint`](../../docs/core_catalog/bindings/document.lm2#L88897)

  **Форма вызова [`ncmpi_get_varm_uint`](../../docs/core_catalog/bindings/document.lm2#L88897):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_varm_uint(input_ncid input_varid input_start input_count input_stride input_imap input_ip)
  ```

  Источник: [pnetcdf.h.in:2047](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2047) · [Адаптер LMX: document.lm2:88876](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-88876) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_81012e68d6eefc0f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_varm_uint_all`](../../docs/core_catalog/bindings/document.lm2#L88912)

  **Форма вызова [`ncmpi_get_varm_uint_all`](../../docs/core_catalog/bindings/document.lm2#L88912):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_varm_uint_all(input_ncid input_varid input_start input_count input_stride input_imap input_ip)
  ```

  Источник: [pnetcdf.h.in:2051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2051) · [Адаптер LMX: document.lm2:88876](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-88876) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_47878b0577c41881).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_varm_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L86359)

  **Форма вызова [`ncmpi_get_varm_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L86359):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_varm_ulonglong(input_ncid input_varid input_start input_count input_stride input_imap input_ip)
  ```

  Источник: [pnetcdf.h.in:2065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2065) · [Адаптер LMX: document.lm2:86338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-86338) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_7fcaa3d61445c127).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_varm_ulonglong_all`](../../docs/core_catalog/bindings/document.lm2#L86374)

  **Форма вызова [`ncmpi_get_varm_ulonglong_all`](../../docs/core_catalog/bindings/document.lm2#L86374):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_varm_ulonglong_all(input_ncid input_varid input_start input_count input_stride input_imap input_ip)
  ```

  Источник: [pnetcdf.h.in:2069](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2069) · [Адаптер LMX: document.lm2:86338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-86338) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_2e05f7943cfff3c9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_varm_ushort`](../../docs/core_catalog/bindings/document.lm2#L86446)

  **Форма вызова [`ncmpi_get_varm_ushort`](../../docs/core_catalog/bindings/document.lm2#L86446):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_varm_ushort(input_ncid input_varid input_start input_count input_stride input_imap input_ip)
  ```

  Источник: [pnetcdf.h.in:2038](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2038) · [Адаптер LMX: document.lm2:86425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-86425) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_c15aee46846c74b6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_varm_ushort_all`](../../docs/core_catalog/bindings/document.lm2#L86461)

  **Форма вызова [`ncmpi_get_varm_ushort_all`](../../docs/core_catalog/bindings/document.lm2#L86461):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_varm_ushort_all(input_ncid input_varid input_start input_count input_stride input_imap input_ip)
  ```

  Источник: [pnetcdf.h.in:2042](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2042) · [Адаптер LMX: document.lm2:86425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-86425) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_835e41d89a2d35f5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iget_varm`](../../docs/core_catalog/bindings/document.lm2#L87209)

  **Форма вызова [`ncmpi_iget_varm`](../../docs/core_catalog/bindings/document.lm2#L87209):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_varm(input_ncid input_varid input_start input_count input_stride input_imap input_ip input_bufcount input_buftype input_req)
  ```

  Источник: [pnetcdf.h.in:3087](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-3087) · [Адаптер LMX: document.lm2:87179](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-87179) · [var_getput.m4:376](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L376)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_e88fdc92097d865e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Message Passing Interface](https://ru.wikipedia.org/wiki/Message_Passing_Interface) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iget_varm_double`](../../docs/core_catalog/bindings/document.lm2#L87448)

  **Форма вызова [`ncmpi_iget_varm_double`](../../docs/core_catalog/bindings/document.lm2#L87448):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_varm_double(input_ncid input_varid input_start input_count input_stride input_imap input_ip input_req)
  ```

  Источник: [pnetcdf.h.in:3118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-3118) · [Адаптер LMX: document.lm2:87424](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-87424) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_cb107943dc96f2e3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Message Passing Interface](https://ru.wikipedia.org/wiki/Message_Passing_Interface) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iget_varm_float`](../../docs/core_catalog/bindings/document.lm2#L89153)

  **Форма вызова [`ncmpi_iget_varm_float`](../../docs/core_catalog/bindings/document.lm2#L89153):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_varm_float(input_ncid input_varid input_start input_count input_stride input_imap input_ip input_req)
  ```

  Источник: [pnetcdf.h.in:3113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-3113) · [Адаптер LMX: document.lm2:89129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-89129) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_ca0ae2e30040a689).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Message Passing Interface](https://ru.wikipedia.org/wiki/Message_Passing_Interface) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iget_varm_int`](../../docs/core_catalog/bindings/document.lm2#L87477)

  **Форма вызова [`ncmpi_iget_varm_int`](../../docs/core_catalog/bindings/document.lm2#L87477):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_varm_int(input_ncid input_varid input_start input_count input_stride input_imap input_ip input_req)
  ```

  Источник: [pnetcdf.h.in:3108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-3108) · [Адаптер LMX: document.lm2:87453](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-87453) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_f081d1e18134523a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Message Passing Interface](https://ru.wikipedia.org/wiki/Message_Passing_Interface) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iget_varm_long`](../../docs/core_catalog/bindings/document.lm2#L87914)

  **Форма вызова [`ncmpi_iget_varm_long`](../../docs/core_catalog/bindings/document.lm2#L87914):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_varm_long(input_ncid input_varid input_start input_count input_stride input_imap input_ip input_req)
  ```

  Источник: [pnetcdf.h.in:3213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-3213) · [Адаптер LMX: document.lm2:87890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-87890) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_b1e75104c1bb4e9e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Message Passing Interface](https://ru.wikipedia.org/wiki/Message_Passing_Interface) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iget_varm_longlong`](../../docs/core_catalog/bindings/document.lm2#L87629)

  **Форма вызова [`ncmpi_iget_varm_longlong`](../../docs/core_catalog/bindings/document.lm2#L87629):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_varm_longlong(input_ncid input_varid input_start input_count input_stride input_imap input_ip input_req)
  ```

  Источник: [pnetcdf.h.in:3123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-3123) · [Адаптер LMX: document.lm2:87605](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-87605) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_ef5ee847a2a12429).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Message Passing Interface](https://ru.wikipedia.org/wiki/Message_Passing_Interface) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iget_varm_schar`](../../docs/core_catalog/bindings/document.lm2#L89211)

  **Форма вызова [`ncmpi_iget_varm_schar`](../../docs/core_catalog/bindings/document.lm2#L89211):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_varm_schar(input_ncid input_varid input_start input_count input_stride input_imap input_ip input_req)
  ```

  Источник: [pnetcdf.h.in:3093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-3093) · [Адаптер LMX: document.lm2:89187](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-89187) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_3ed3149c40b6c7c4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Message Passing Interface](https://ru.wikipedia.org/wiki/Message_Passing_Interface) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iget_varm_short`](../../docs/core_catalog/bindings/document.lm2#L87684)

  **Форма вызова [`ncmpi_iget_varm_short`](../../docs/core_catalog/bindings/document.lm2#L87684):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_varm_short(input_ncid input_varid input_start input_count input_stride input_imap input_ip input_req)
  ```

  Источник: [pnetcdf.h.in:3103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-3103) · [Адаптер LMX: document.lm2:87660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-87660) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_7fbaff516abb32d7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Message Passing Interface](https://ru.wikipedia.org/wiki/Message_Passing_Interface) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iget_varm_text`](../../docs/core_catalog/bindings/document.lm2#L88284)

  **Форма вызова [`ncmpi_iget_varm_text`](../../docs/core_catalog/bindings/document.lm2#L88284):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_varm_text(input_ncid input_varid input_start input_count input_stride input_imap input_ip input_req)
  ```

  Источник: [pnetcdf.h.in:3098](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-3098) · [Адаптер LMX: document.lm2:88260](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-88260) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_b7bc9df631c1271b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Message Passing Interface](https://ru.wikipedia.org/wiki/Message_Passing_Interface) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iget_varm_uchar`](../../docs/core_catalog/bindings/document.lm2#L86823)

  **Форма вызова [`ncmpi_iget_varm_uchar`](../../docs/core_catalog/bindings/document.lm2#L86823):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_varm_uchar(input_ncid input_varid input_start input_count input_stride input_imap input_ip input_req)
  ```

  Источник: [pnetcdf.h.in:3198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-3198) · [Адаптер LMX: document.lm2:86799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-86799) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_0c07a77093440a04).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Message Passing Interface](https://ru.wikipedia.org/wiki/Message_Passing_Interface) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iget_varm_uint`](../../docs/core_catalog/bindings/document.lm2#L89182)

  **Форма вызова [`ncmpi_iget_varm_uint`](../../docs/core_catalog/bindings/document.lm2#L89182):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_varm_uint(input_ncid input_varid input_start input_count input_stride input_imap input_ip input_req)
  ```

  Источник: [pnetcdf.h.in:3208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-3208) · [Адаптер LMX: document.lm2:89158](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-89158) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_80840096d7302afa).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Message Passing Interface](https://ru.wikipedia.org/wiki/Message_Passing_Interface) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iget_varm_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L88255)

  **Форма вызова [`ncmpi_iget_varm_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L88255):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_varm_ulonglong(input_ncid input_varid input_start input_count input_stride input_imap input_ip input_req)
  ```

  Источник: [pnetcdf.h.in:3218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-3218) · [Адаптер LMX: document.lm2:88231](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-88231) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_b00e63d9df45c2c7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Message Passing Interface](https://ru.wikipedia.org/wiki/Message_Passing_Interface) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iget_varm_ushort`](../../docs/core_catalog/bindings/document.lm2#L87984)

  **Форма вызова [`ncmpi_iget_varm_ushort`](../../docs/core_catalog/bindings/document.lm2#L87984):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_varm_ushort(input_ncid input_varid input_start input_count input_stride input_imap input_ip input_req)
  ```

  Источник: [pnetcdf.h.in:3203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-3203) · [Адаптер LMX: document.lm2:87960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-87960) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_3149ab4e5be47dd1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Message Passing Interface](https://ru.wikipedia.org/wiki/Message_Passing_Interface) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

### Вся переменная

Варианты с _all в PnetCDF являются коллективными; iget/iput возвращают запрос для последующего завершения.

| Аргументы | Назначение и использование |
| --- | --- |
| `ncid`, `varid` | Идентификатор файла/группы и, при работе с данными, переменной. Суффиксы in/out различают источник и назначение копирования. |
| `ip` | Назначение чтения: буфер одной переменной или массив буферов для нескольких переменных. Типизированный суффикс выбирает представление элементов в памяти. |
| `bufcount`, `buftype` | Обобщённый PnetCDF-интерфейс описывает память количеством и MPI datatype; filetype задаёт расположение данных в файле для vard. |
| `req` | Получает идентификатор неблокирующего запроса. Его передают wait/wait_all; используемый запросом буфер сохраняют до завершения. |

- [`document\netcdf\NC_NOTNC4_get_var_chunk_cache`](../../docs/core_catalog/bindings/document.lm2#L76539)

  Не реализовано для таблицы отправки.

  **Результат:** ::NC_ENOTNC4 Не реализовано для таблицы отправки.

  **Форма вызова [`NC_NOTNC4_get_var_chunk_cache`](../../docs/core_catalog/bindings/document.lm2#L76539):**

  ```lm2
  document\netcdf\netcdf\NC_NOTNC4_get_var_chunk_cache(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
  ```

  **Реализация C:** [dnotnc4.c:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=ru#line-474)

  Источник: [dnotnc4.c:461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=ru#line-461) · [netcdf_dispatch.h.in:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_dispatch.h.in&lang=ru#line-219) · [Адаптер LMX: document.lm2:76524](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-76524)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_dd43b7680f3ed37a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_var`](../../docs/core_catalog/bindings/document.lm2#L75858)

  Прочитать всю переменную любого type.

  **Форма вызова [`nc_get_var`](../../docs/core_catalog/bindings/document.lm2#L75858):**

  ```lm2
  document\netcdf\netcdf\nc_get_var(input_ncid input_varid input_ip)
  ```

  <a id="worked-capi_80ad593fed319566"></a>
  **Пример на LMX · `nc_get_var`**

  Проверим, успешно ли завершился вызов `nc_get_var`.

  ```lm2
  int: status := document\netcdf\netcdf\nc_get_var(ncid varid ip)
  int: succeeded := status = 0
  ```

  При успехе получим 1. При ошибке исходный код остаётся в `status`, по нему можно уточнить причину.

  **Реализация C:** [dvarget.c:1038](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=ru#line-1038)

  Источник: [netcdf.h:900](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-900) · [Адаптер LMX: document.lm2:75847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-75847) · [netcdf.h:902](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-902) · [Адаптер LMX: document.lm2:75847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-75847)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_80ad593fed319566).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_var_chunk_cache`](../../docs/core_catalog/bindings/document.lm2#L76564)

  Получите размер cache для каждой переменной, нелемы и политику вытеснения.

  **Результат:** ::NC_NOERR Нет ошибок.
  ::NC_EBADID Неверный NCID.
  ::NC_ENOTVAR Недопустимая переменная ID.
  ::NC_ESTRICTNC3 Попытка операции netcdf-4 со строгим файлом nc3 netcdf-4.
  ::NC_EINVAL Неверный ввод

  **Форма вызова [`nc_get_var_chunk_cache`](../../docs/core_catalog/bindings/document.lm2#L76564):**

  ```lm2
  document\netcdf\netcdf\nc_get_var_chunk_cache(input_ncid input_varid input_sizep input_nelemsp input_preemptionp)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Получите настройки cache фрагментов для каждой переменной из слоя HDF5. Эти настройки можно изменить с помощью nc_set_var_chunk_cache().

  См. nc_set_chunk_cache() для полного обсуждения этих настроек.

  </details>

  **Реализация C:** [dvar.c:1439](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvar.c&lang=ru#line-1439)

  Источник: [dvar.c:1408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvar.c&lang=ru#line-1408) · [netcdf.h:1043](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1043) · [Адаптер LMX: document.lm2:76543](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-76543)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_0cfa80e658569fcf).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_var_double`](../../docs/core_catalog/bindings/document.lm2#L76071)

  **Форма вызова [`nc_get_var_double`](../../docs/core_catalog/bindings/document.lm2#L76071):**

  ```lm2
  document\netcdf\netcdf\nc_get_var_double(input_ncid input_varid input_ip)
  ```

  **Реализация C:** [dvarget.c:1086](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=ru#line-1086)

  Источник: [netcdf.h:1797](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1797) · [Адаптер LMX: document.lm2:76061](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-76061) · [dvarget.c:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=ru#line-117)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_5bfe1173aa04125f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_var_float`](../../docs/core_catalog/bindings/document.lm2#L76086)

  **Форма вызова [`nc_get_var_float`](../../docs/core_catalog/bindings/document.lm2#L76086):**

  ```lm2
  document\netcdf\netcdf\nc_get_var_float(input_ncid input_varid input_ip)
  ```

  **Реализация C:** [dvarget.c:1080](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=ru#line-1080)

  Источник: [netcdf.h:1791](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1791) · [Адаптер LMX: document.lm2:76076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-76076) · [dvarget.c:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=ru#line-117)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_e499176b4a2eccae).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_var_int`](../../docs/core_catalog/bindings/document.lm2#L76182)

  **Форма вызова [`nc_get_var_int`](../../docs/core_catalog/bindings/document.lm2#L76182):**

  ```lm2
  document\netcdf\netcdf\nc_get_var_int(input_ncid input_varid input_ip)
  ```

  **Реализация C:** [dvarget.c:1068](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=ru#line-1068)

  Источник: [netcdf.h:1779](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1779) · [Адаптер LMX: document.lm2:76172](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-76172) · [dvarget.c:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=ru#line-117)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_fc94b88ea2f4b979).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_var_long`](../../docs/core_catalog/bindings/document.lm2#L76411)

  **Форма вызова [`nc_get_var_long`](../../docs/core_catalog/bindings/document.lm2#L76411):**

  ```lm2
  document\netcdf\netcdf\nc_get_var_long(input_ncid input_varid input_ip)
  ```

  **Реализация C:** [dvarget.c:1074](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=ru#line-1074)

  Источник: [netcdf.h:1785](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1785) · [Адаптер LMX: document.lm2:76401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-76401) · [dvarget.c:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=ru#line-117)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_47bb6c12512e554c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_var_longlong`](../../docs/core_catalog/bindings/document.lm2#L76426)

  **Форма вызова [`nc_get_var_longlong`](../../docs/core_catalog/bindings/document.lm2#L76426):**

  ```lm2
  document\netcdf\netcdf\nc_get_var_longlong(input_ncid input_varid input_ip)
  ```

  **Реализация C:** [dvarget.c:1110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=ru#line-1110)

  Источник: [netcdf.h:1815](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1815) · [Адаптер LMX: document.lm2:76416](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-76416) · [dvarget.c:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=ru#line-117)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_7a1a4eb4141ecbd2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_var_schar`](../../docs/core_catalog/bindings/document.lm2#L76473)

  **Форма вызова [`nc_get_var_schar`](../../docs/core_catalog/bindings/document.lm2#L76473):**

  ```lm2
  document\netcdf\netcdf\nc_get_var_schar(input_ncid input_varid input_ip)
  ```

  **Реализация C:** [dvarget.c:1050](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=ru#line-1050)

  Источник: [netcdf.h:1767](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1767) · [Адаптер LMX: document.lm2:76463](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-76463) · [dvarget.c:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=ru#line-117)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_5358a5d57f6227b7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_var_short`](../../docs/core_catalog/bindings/document.lm2#L76488)

  **Форма вызова [`nc_get_var_short`](../../docs/core_catalog/bindings/document.lm2#L76488):**

  ```lm2
  document\netcdf\netcdf\nc_get_var_short(input_ncid input_varid input_ip)
  ```

  **Реализация C:** [dvarget.c:1062](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=ru#line-1062)

  Источник: [netcdf.h:1773](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1773) · [Адаптер LMX: document.lm2:76478](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-76478) · [dvarget.c:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=ru#line-117)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_698b1a72ff375499).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_var_string`](../../docs/core_catalog/bindings/document.lm2#L76458)

  **Форма вызова [`nc_get_var_string`](../../docs/core_catalog/bindings/document.lm2#L76458):**

  ```lm2
  document\netcdf\netcdf\nc_get_var_string(input_ncid input_varid input_ip)
  ```

  **Реализация C:** [dvarget.c:1122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=ru#line-1122)

  Источник: [netcdf.h:1827](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1827) · [Адаптер LMX: document.lm2:76448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-76448) · [dvarget.c:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=ru#line-117)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_4c13b5150ed48b72).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_var_text`](../../docs/core_catalog/bindings/document.lm2#L75963)

  **Форма вызова [`nc_get_var_text`](../../docs/core_catalog/bindings/document.lm2#L75963):**

  ```lm2
  document\netcdf\netcdf\nc_get_var_text(input_ncid input_varid input_ip)
  ```

  **Реализация C:** [dvarget.c:1044](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=ru#line-1044)

  Источник: [netcdf.h:1755](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1755) · [Адаптер LMX: document.lm2:75953](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-75953) · [dvarget.c:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=ru#line-117)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_0a8e1f39cd7602d7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_var_ubyte`](../../docs/core_catalog/bindings/document.lm2#L76620)

  **Форма вызова [`nc_get_var_ubyte`](../../docs/core_catalog/bindings/document.lm2#L76620):**

  ```lm2
  document\netcdf\netcdf\nc_get_var_ubyte(input_ncid input_varid input_ip)
  ```

  **Реализация C:** [dvarget.c:1092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=ru#line-1092)

  Источник: [netcdf.h:1940](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1940) · [Адаптер LMX: document.lm2:76610](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-76610) · [dvarget.c:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=ru#line-117)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_2f8327af9bbf754a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_var_uchar`](../../docs/core_catalog/bindings/document.lm2#L76628)

  **Форма вызова [`nc_get_var_uchar`](../../docs/core_catalog/bindings/document.lm2#L76628):**

  ```lm2
  document\netcdf\netcdf\nc_get_var_uchar(input_ncid input_varid input_ip)
  ```

  **Реализация C:** [dvarget.c:1056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=ru#line-1056)

  Источник: [netcdf.h:1761](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1761) · [Адаптер LMX: document.lm2:76610](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-76610) · [dvarget.c:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=ru#line-117)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_38f54e2d765bda83).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_var_uint`](../../docs/core_catalog/bindings/document.lm2#L76643)

  **Форма вызова [`nc_get_var_uint`](../../docs/core_catalog/bindings/document.lm2#L76643):**

  ```lm2
  document\netcdf\netcdf\nc_get_var_uint(input_ncid input_varid input_ip)
  ```

  **Реализация C:** [dvarget.c:1104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=ru#line-1104)

  Источник: [netcdf.h:1809](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1809) · [Адаптер LMX: document.lm2:76633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-76633) · [dvarget.c:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=ru#line-117)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_e1a0c46b2b335657).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_var_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L76682)

  **Форма вызова [`nc_get_var_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L76682):**

  ```lm2
  document\netcdf\netcdf\nc_get_var_ulonglong(input_ncid input_varid input_ip)
  ```

  **Реализация C:** [dvarget.c:1116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=ru#line-1116)

  Источник: [netcdf.h:1821](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1821) · [Адаптер LMX: document.lm2:76672](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-76672) · [dvarget.c:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=ru#line-117)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_fa0821a90e7e11fd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_var_ushort`](../../docs/core_catalog/bindings/document.lm2#L76697)

  **Форма вызова [`nc_get_var_ushort`](../../docs/core_catalog/bindings/document.lm2#L76697):**

  ```lm2
  document\netcdf\netcdf\nc_get_var_ushort(input_ncid input_varid input_ip)
  ```

  **Реализация C:** [dvarget.c:1098](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=ru#line-1098)

  Источник: [netcdf.h:1803](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1803) · [Адаптер LMX: document.lm2:76687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-76687) · [dvarget.c:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=ru#line-117)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_4e49869f7a046fd9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\ncmpi_get_var`](../../docs/core_catalog/bindings/document.lm2#L83368)

  **Форма вызова [`ncmpi_get_var`](../../docs/core_catalog/bindings/document.lm2#L83368):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_var(input_ncid input_varid input_ip input_bufcount input_buftype)
  ```

  Источник: [pnetcdf.h.in:1304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-1304) · [Адаптер LMX: document.lm2:83353](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-83353) · [var_getput.m4:376](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L376)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_417778e22e681813).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_var_all`](../../docs/core_catalog/bindings/document.lm2#L83379)

  **Форма вызова [`ncmpi_get_var_all`](../../docs/core_catalog/bindings/document.lm2#L83379):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_var_all(input_ncid input_varid input_ip input_bufcount input_buftype)
  ```

  Источник: [pnetcdf.h.in:1307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-1307) · [Адаптер LMX: document.lm2:83353](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-83353) · [var_getput.m4:376](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L376)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_bcacf15c72dde8a7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_var_double`](../../docs/core_catalog/bindings/document.lm2#L90438)

  **Форма вызова [`ncmpi_get_var_double`](../../docs/core_catalog/bindings/document.lm2#L90438):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_var_double(input_ncid input_varid input_ip)
  ```

  Источник: [pnetcdf.h.in:1336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-1336) · [Адаптер LMX: document.lm2:90429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-90429) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_64774a8bcf6c90c2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_var_double_all`](../../docs/core_catalog/bindings/document.lm2#L90445)

  **Форма вызова [`ncmpi_get_var_double_all`](../../docs/core_catalog/bindings/document.lm2#L90445):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_var_double_all(input_ncid input_varid input_ip)
  ```

  Источник: [pnetcdf.h.in:1338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-1338) · [Адаптер LMX: document.lm2:90429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-90429) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_421fa412cf9548ec).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_var_float`](../../docs/core_catalog/bindings/document.lm2#L90476)

  **Форма вызова [`ncmpi_get_var_float`](../../docs/core_catalog/bindings/document.lm2#L90476):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_var_float(input_ncid input_varid input_ip)
  ```

  Источник: [pnetcdf.h.in:1331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-1331) · [Адаптер LMX: document.lm2:90467](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-90467) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_deeb923396e41b5e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_var_float_all`](../../docs/core_catalog/bindings/document.lm2#L90483)

  **Форма вызова [`ncmpi_get_var_float_all`](../../docs/core_catalog/bindings/document.lm2#L90483):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_var_float_all(input_ncid input_varid input_ip)
  ```

  Источник: [pnetcdf.h.in:1333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-1333) · [Адаптер LMX: document.lm2:90467](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-90467) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_9157bdf95646650e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_var_int`](../../docs/core_catalog/bindings/document.lm2#L90554)

  **Форма вызова [`ncmpi_get_var_int`](../../docs/core_catalog/bindings/document.lm2#L90554):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_var_int(input_ncid input_varid input_ip)
  ```

  Источник: [pnetcdf.h.in:1326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-1326) · [Адаптер LMX: document.lm2:90545](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-90545) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_9a51ddcb261bbe96).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_var_int_all`](../../docs/core_catalog/bindings/document.lm2#L90561)

  **Форма вызова [`ncmpi_get_var_int_all`](../../docs/core_catalog/bindings/document.lm2#L90561):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_var_int_all(input_ncid input_varid input_ip)
  ```

  Источник: [pnetcdf.h.in:1328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-1328) · [Адаптер LMX: document.lm2:90545](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-90545) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_2f8d9e8f0bdc1410).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_var_long`](../../docs/core_catalog/bindings/document.lm2#L95801)

  **Форма вызова [`ncmpi_get_var_long`](../../docs/core_catalog/bindings/document.lm2#L95801):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_var_long(input_ncid input_varid input_ip)
  ```

  Источник: [pnetcdf.h.in:1389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-1389) · [Адаптер LMX: document.lm2:95792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-95792) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_177b786d0a79d78a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_var_long_all`](../../docs/core_catalog/bindings/document.lm2#L95808)

  **Форма вызова [`ncmpi_get_var_long_all`](../../docs/core_catalog/bindings/document.lm2#L95808):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_var_long_all(input_ncid input_varid input_ip)
  ```

  Источник: [pnetcdf.h.in:1391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-1391) · [Адаптер LMX: document.lm2:95792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-95792) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_b33212d1010984a2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_var_longlong`](../../docs/core_catalog/bindings/document.lm2#L95839)

  **Форма вызова [`ncmpi_get_var_longlong`](../../docs/core_catalog/bindings/document.lm2#L95839):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_var_longlong(input_ncid input_varid input_ip)
  ```

  Источник: [pnetcdf.h.in:1341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-1341) · [Адаптер LMX: document.lm2:95830](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-95830) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_26a45c3fdc9bb8f7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_var_longlong_all`](../../docs/core_catalog/bindings/document.lm2#L95846)

  **Форма вызова [`ncmpi_get_var_longlong_all`](../../docs/core_catalog/bindings/document.lm2#L95846):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_var_longlong_all(input_ncid input_varid input_ip)
  ```

  Источник: [pnetcdf.h.in:1343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-1343) · [Адаптер LMX: document.lm2:95830](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-95830) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_90dc7ebb03c0454c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_var_schar`](../../docs/core_catalog/bindings/document.lm2#L95935)

  **Форма вызова [`ncmpi_get_var_schar`](../../docs/core_catalog/bindings/document.lm2#L95935):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_var_schar(input_ncid input_varid input_ip)
  ```

  Источник: [pnetcdf.h.in:1316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-1316) · [Адаптер LMX: document.lm2:95926](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-95926) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_ac40a6872136e74d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_var_schar_all`](../../docs/core_catalog/bindings/document.lm2#L95942)

  **Форма вызова [`ncmpi_get_var_schar_all`](../../docs/core_catalog/bindings/document.lm2#L95942):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_var_schar_all(input_ncid input_varid input_ip)
  ```

  Источник: [pnetcdf.h.in:1318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-1318) · [Адаптер LMX: document.lm2:95926](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-95926) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_a34978dec666a423).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_var_short`](../../docs/core_catalog/bindings/document.lm2#L95973)

  **Форма вызова [`ncmpi_get_var_short`](../../docs/core_catalog/bindings/document.lm2#L95973):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_var_short(input_ncid input_varid input_ip)
  ```

  Источник: [pnetcdf.h.in:1321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-1321) · [Адаптер LMX: document.lm2:95964](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-95964) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_5af84fe96c543ae7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_var_short_all`](../../docs/core_catalog/bindings/document.lm2#L95980)

  **Форма вызова [`ncmpi_get_var_short_all`](../../docs/core_catalog/bindings/document.lm2#L95980):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_var_short_all(input_ncid input_varid input_ip)
  ```

  Источник: [pnetcdf.h.in:1323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-1323) · [Адаптер LMX: document.lm2:95964](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-95964) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_d62283652b18fbc2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_var_text`](../../docs/core_catalog/bindings/document.lm2#L83429)

  **Форма вызова [`ncmpi_get_var_text`](../../docs/core_catalog/bindings/document.lm2#L83429):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_var_text(input_ncid input_varid input_ip)
  ```

  Источник: [pnetcdf.h.in:1311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-1311) · [Адаптер LMX: document.lm2:83420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-83420) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_cf1dff04ee785108).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_var_text_all`](../../docs/core_catalog/bindings/document.lm2#L83436)

  **Форма вызова [`ncmpi_get_var_text_all`](../../docs/core_catalog/bindings/document.lm2#L83436):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_var_text_all(input_ncid input_varid input_ip)
  ```

  Источник: [pnetcdf.h.in:1313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-1313) · [Адаптер LMX: document.lm2:83420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-83420) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_63e1c96e55d86844).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_var_uchar`](../../docs/core_catalog/bindings/document.lm2#L96011)

  **Форма вызова [`ncmpi_get_var_uchar`](../../docs/core_catalog/bindings/document.lm2#L96011):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_var_uchar(input_ncid input_varid input_ip)
  ```

  Источник: [pnetcdf.h.in:1374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-1374) · [Адаптер LMX: document.lm2:96002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-96002) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_4abea0ef97a00a92).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_var_uchar_all`](../../docs/core_catalog/bindings/document.lm2#L96018)

  **Форма вызова [`ncmpi_get_var_uchar_all`](../../docs/core_catalog/bindings/document.lm2#L96018):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_var_uchar_all(input_ncid input_varid input_ip)
  ```

  Источник: [pnetcdf.h.in:1376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-1376) · [Адаптер LMX: document.lm2:96002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-96002) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_bba11f10cd2c19cc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_var_uint`](../../docs/core_catalog/bindings/document.lm2#L96049)

  **Форма вызова [`ncmpi_get_var_uint`](../../docs/core_catalog/bindings/document.lm2#L96049):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_var_uint(input_ncid input_varid input_ip)
  ```

  Источник: [pnetcdf.h.in:1384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-1384) · [Адаптер LMX: document.lm2:96040](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-96040) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_6e111c7c1ea1e465).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_var_uint_all`](../../docs/core_catalog/bindings/document.lm2#L96056)

  **Форма вызова [`ncmpi_get_var_uint_all`](../../docs/core_catalog/bindings/document.lm2#L96056):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_var_uint_all(input_ncid input_varid input_ip)
  ```

  Источник: [pnetcdf.h.in:1386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-1386) · [Адаптер LMX: document.lm2:96040](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-96040) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_9976dbd4deb86827).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_var_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L96087)

  **Форма вызова [`ncmpi_get_var_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L96087):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_var_ulonglong(input_ncid input_varid input_ip)
  ```

  Источник: [pnetcdf.h.in:1394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-1394) · [Адаптер LMX: document.lm2:96078](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-96078) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_1a3ae95b294e01a1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_var_ulonglong_all`](../../docs/core_catalog/bindings/document.lm2#L96094)

  **Форма вызова [`ncmpi_get_var_ulonglong_all`](../../docs/core_catalog/bindings/document.lm2#L96094):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_var_ulonglong_all(input_ncid input_varid input_ip)
  ```

  Источник: [pnetcdf.h.in:1396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-1396) · [Адаптер LMX: document.lm2:96078](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-96078) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_67f1dd68a449c9c8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_var_ushort`](../../docs/core_catalog/bindings/document.lm2#L96125)

  **Форма вызова [`ncmpi_get_var_ushort`](../../docs/core_catalog/bindings/document.lm2#L96125):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_var_ushort(input_ncid input_varid input_ip)
  ```

  Источник: [pnetcdf.h.in:1379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-1379) · [Адаптер LMX: document.lm2:96116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-96116) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_08e67c11833cee9e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_var_ushort_all`](../../docs/core_catalog/bindings/document.lm2#L96132)

  **Форма вызова [`ncmpi_get_var_ushort_all`](../../docs/core_catalog/bindings/document.lm2#L96132):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_var_ushort_all(input_ncid input_varid input_ip)
  ```

  Источник: [pnetcdf.h.in:1381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-1381) · [Адаптер LMX: document.lm2:96116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-96116) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_53474226b103c33b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iget_var`](../../docs/core_catalog/bindings/document.lm2#L83402)

  **Форма вызова [`ncmpi_iget_var`](../../docs/core_catalog/bindings/document.lm2#L83402):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_var(input_ncid input_varid input_ip input_bufcount input_buftype input_req)
  ```

  Источник: [pnetcdf.h.in:2563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2563) · [Адаптер LMX: document.lm2:83384](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-83384) · [var_getput.m4:376](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L376)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_ea39df38e72b3034).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Message Passing Interface](https://ru.wikipedia.org/wiki/Message_Passing_Interface) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iget_var_double`](../../docs/core_catalog/bindings/document.lm2#L90462)

  **Форма вызова [`ncmpi_iget_var_double`](../../docs/core_catalog/bindings/document.lm2#L90462):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_var_double(input_ncid input_varid input_ip input_req)
  ```

  Источник: [pnetcdf.h.in:2582](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2582) · [Адаптер LMX: document.lm2:90450](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-90450) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_92bf6a4af16d484e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Message Passing Interface](https://ru.wikipedia.org/wiki/Message_Passing_Interface) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iget_var_float`](../../docs/core_catalog/bindings/document.lm2#L90500)

  **Форма вызова [`ncmpi_iget_var_float`](../../docs/core_catalog/bindings/document.lm2#L90500):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_var_float(input_ncid input_varid input_ip input_req)
  ```

  Источник: [pnetcdf.h.in:2579](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2579) · [Адаптер LMX: document.lm2:90488](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-90488) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_3609806d99f95bb2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Message Passing Interface](https://ru.wikipedia.org/wiki/Message_Passing_Interface) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iget_var_int`](../../docs/core_catalog/bindings/document.lm2#L95354)

  **Форма вызова [`ncmpi_iget_var_int`](../../docs/core_catalog/bindings/document.lm2#L95354):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_var_int(input_ncid input_varid input_ip input_req)
  ```

  Источник: [pnetcdf.h.in:2576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2576) · [Адаптер LMX: document.lm2:95342](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-95342) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_8497842c7fc990f2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Message Passing Interface](https://ru.wikipedia.org/wiki/Message_Passing_Interface) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iget_var_long`](../../docs/core_catalog/bindings/document.lm2#L95825)

  **Форма вызова [`ncmpi_iget_var_long`](../../docs/core_catalog/bindings/document.lm2#L95825):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_var_long(input_ncid input_varid input_ip input_req)
  ```

  Источник: [pnetcdf.h.in:2641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2641) · [Адаптер LMX: document.lm2:95813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-95813) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_15f99c8cc446235e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Message Passing Interface](https://ru.wikipedia.org/wiki/Message_Passing_Interface) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iget_var_longlong`](../../docs/core_catalog/bindings/document.lm2#L95863)

  **Форма вызова [`ncmpi_iget_var_longlong`](../../docs/core_catalog/bindings/document.lm2#L95863):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_var_longlong(input_ncid input_varid input_ip input_req)
  ```

  Источник: [pnetcdf.h.in:2585](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2585) · [Адаптер LMX: document.lm2:95851](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-95851) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_7b5a55ade35c41e3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Message Passing Interface](https://ru.wikipedia.org/wiki/Message_Passing_Interface) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iget_var_schar`](../../docs/core_catalog/bindings/document.lm2#L95959)

  **Форма вызова [`ncmpi_iget_var_schar`](../../docs/core_catalog/bindings/document.lm2#L95959):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_var_schar(input_ncid input_varid input_ip input_req)
  ```

  Источник: [pnetcdf.h.in:2567](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2567) · [Адаптер LMX: document.lm2:95947](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-95947) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_471884245d7086e5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Message Passing Interface](https://ru.wikipedia.org/wiki/Message_Passing_Interface) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iget_var_short`](../../docs/core_catalog/bindings/document.lm2#L95997)

  **Форма вызова [`ncmpi_iget_var_short`](../../docs/core_catalog/bindings/document.lm2#L95997):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_var_short(input_ncid input_varid input_ip input_req)
  ```

  Источник: [pnetcdf.h.in:2573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2573) · [Адаптер LMX: document.lm2:95985](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-95985) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_221108e6ca89a12a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Message Passing Interface](https://ru.wikipedia.org/wiki/Message_Passing_Interface) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iget_var_text`](../../docs/core_catalog/bindings/document.lm2#L83482)

  **Форма вызова [`ncmpi_iget_var_text`](../../docs/core_catalog/bindings/document.lm2#L83482):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_var_text(input_ncid input_varid input_ip input_req)
  ```

  Источник: [pnetcdf.h.in:2570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2570) · [Адаптер LMX: document.lm2:83470](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-83470) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_7d347a7964cae941).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Message Passing Interface](https://ru.wikipedia.org/wiki/Message_Passing_Interface) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iget_var_uchar`](../../docs/core_catalog/bindings/document.lm2#L96035)

  **Форма вызова [`ncmpi_iget_var_uchar`](../../docs/core_catalog/bindings/document.lm2#L96035):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_var_uchar(input_ncid input_varid input_ip input_req)
  ```

  Источник: [pnetcdf.h.in:2632](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2632) · [Адаптер LMX: document.lm2:96023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-96023) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_8f4c21d38c8fc9eb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Message Passing Interface](https://ru.wikipedia.org/wiki/Message_Passing_Interface) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iget_var_uint`](../../docs/core_catalog/bindings/document.lm2#L96073)

  **Форма вызова [`ncmpi_iget_var_uint`](../../docs/core_catalog/bindings/document.lm2#L96073):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_var_uint(input_ncid input_varid input_ip input_req)
  ```

  Источник: [pnetcdf.h.in:2638](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2638) · [Адаптер LMX: document.lm2:96061](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-96061) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_60eb570226dc37db).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Message Passing Interface](https://ru.wikipedia.org/wiki/Message_Passing_Interface) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iget_var_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L96111)

  **Форма вызова [`ncmpi_iget_var_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L96111):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_var_ulonglong(input_ncid input_varid input_ip input_req)
  ```

  Источник: [pnetcdf.h.in:2644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2644) · [Адаптер LMX: document.lm2:96099](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-96099) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_7dfb07dfb7f88900).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Message Passing Interface](https://ru.wikipedia.org/wiki/Message_Passing_Interface) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iget_var_ushort`](../../docs/core_catalog/bindings/document.lm2#L96149)

  **Форма вызова [`ncmpi_iget_var_ushort`](../../docs/core_catalog/bindings/document.lm2#L96149):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_var_ushort(input_ncid input_varid input_ip input_req)
  ```

  Источник: [pnetcdf.h.in:2635](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2635) · [Адаптер LMX: document.lm2:96137](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-96137) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_cb73e696a581c63f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Message Passing Interface](https://ru.wikipedia.org/wiki/Message_Passing_Interface) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

### Переменная длина, cache и интерфейсы форматов

| Аргументы | Назначение и использование |
| --- | --- |
| `ncid` | Идентификатор файла/группы и, при работе с данными, переменной. Суффиксы in/out различают источник и назначение копирования. |
| `typeid1` | Тип хранимого или передаваемого значения. Аргументы с окончанием p возвращают идентификатор типа там, где метод его создаёт/запрашивает. |
| `vlen_element`, `len`, `data`, `typeid1` | Variable-length значение, число его элементов и данные. get_vlen_element читает содержимое, put_vlen_element формирует значение заданного типа. |
| `arg1`, `arg2`, `arg3`, `arg4`, `arg5` | В сигнатурах NC_NOTNC4_get/put_vlen_element позиции arg1–5 соответствуют ncid, typeid1, vlen_element, len и data. У get len передаётся как место результата, у put — как число элементов. |

- [`document\netcdf\NC_NOTNC4_get_vlen_element`](../../docs/core_catalog/bindings/document.lm2#L75700)

  Не реализовано для таблицы отправки.

  **Результат:** ::NC_ENOTNC4 Не реализовано для таблицы отправки.

  **Форма вызова [`NC_NOTNC4_get_vlen_element`](../../docs/core_catalog/bindings/document.lm2#L75700):**

  ```lm2
  document\netcdf\netcdf\NC_NOTNC4_get_vlen_element(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
  ```

  <a id="worked-capi_e0c5f9110dca339a"></a>
  **Пример на LMX · `NC_NOTNC4_get_vlen_element`**

  Проверим обработку попытки прочитать элемент переменной длины через таблицу операций без поддержки netCDF-4.

  ```lm2
  int: status := document\netcdf\netcdf\NC_NOTNC4_get_vlen_element(fileId typeId element lengthAddress buffer)
  int: unsupported := status = -111
  ```

  Эта функция всегда возвращает `NC_ENOTNC4` со значением −111. Данных для чтения в буфере после такого вызова нет.

  **Реализация C:** [dnotnc4.c:436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=ru#line-436)

  Источник: [dnotnc4.c:423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=ru#line-423) · [netcdf_dispatch.h.in:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_dispatch.h.in&lang=ru#line-208) · [Адаптер LMX: document.lm2:75685](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-75685)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_e0c5f9110dca339a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_vlen_element`](../../docs/core_catalog/bindings/document.lm2#L75719)

  **Результат:** ::NC_NOERR Нет ошибок.
  ::NC_EBADID Неверный `ncid`.
  ::NC_EBADTYPE Неверный идентификатор type.
  ::NC_ENOTNC4 Не включен файл netCDF-4  или классическая модель.
  ::NC_EHDFERR Об ошибке сообщил слой HDF5.

  **Форма вызова [`nc_get_vlen_element`](../../docs/core_catalog/bindings/document.lm2#L75719):**

  ```lm2
  document\netcdf\netcdf\nc_get_vlen_element(input_ncid input_typeid1 input_vlen_element input_len input_data)
  ```

  **Реализация C:** [dvlen.c:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvlen.c&lang=ru#line-178)

  Источник: [dvlen.c:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvlen.c&lang=ru#line-158) · [netcdf.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-835) · [Адаптер LMX: document.lm2:75704](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-75704)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_2cb7f0194e63ae30).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

[Все группы операторов](../operators.ru.md) · [Многомерные научные данные](document-netcdf.ru.md)
