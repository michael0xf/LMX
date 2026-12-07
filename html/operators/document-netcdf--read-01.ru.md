# Чтение переменных — 1

Чтение переменных — библиотеки netCDF и PnetCDF.

[Все группы операторов](../operators.ru.md) · [Многомерные научные данные](document-netcdf.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\netcdf`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| netCDF | [Справка](../../docs/core_catalog/bindings/scientific_formats_netcdf.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L63551) | Чтение и запись научных массивов, размерностей, переменных и метаданных. |
| PnetCDF | [Справка](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L72608) | Параллельный NetCDF предоставляет метаданные научных массивов и ввод-вывод через файловые дескрипторы с поддержкой MPI. |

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

- [`document\netcdf\ncmpi_get_vard`](../../docs/core_catalog/bindings/document.lm2#L72918)

  Начать {put,get}_vard

  **Форма вызова [`ncmpi_get_vard`](../../docs/core_catalog/bindings/document.lm2#L72918):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_vard(input_ncid input_varid input_filetype input_ip input_bufcount input_buftype)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2325](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2325) · [pnetcdf.h.in:2327](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2327)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_f2348fdc9e63b128).

- [`document\netcdf\ncmpi_get_vard_all`](../../docs/core_catalog/bindings/document.lm2#L72928)

  **Форма вызова [`ncmpi_get_vard_all`](../../docs/core_catalog/bindings/document.lm2#L72928):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_vard_all(input_ncid input_varid input_filetype input_ip input_bufcount input_buftype)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2330](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2330) · [var_getput.m4:376](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L376)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_9ae3d0e201e628dc).

- [`document\netcdf\ncmpi_get_varn`](../../docs/core_catalog/bindings/document.lm2#L81004)

  **Форма вызова [`ncmpi_get_varn`](../../docs/core_catalog/bindings/document.lm2#L81004):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_varn(input_ncid input_varid input_num input_starts input_counts input_ip input_bufcount input_buftype)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2089](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2089) · [var_getput.m4:376](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L376)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_afb0539728a356a8).

- [`document\netcdf\ncmpi_get_varn_all`](../../docs/core_catalog/bindings/document.lm2#L81016)

  **Форма вызова [`ncmpi_get_varn_all`](../../docs/core_catalog/bindings/document.lm2#L81016):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_varn_all(input_ncid input_varid input_num input_starts input_counts input_ip input_bufcount input_buftype)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2093](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2093) · [var_getput.m4:376](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L376)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_8cd48eea3895bfb1).

- [`document\netcdf\ncmpi_get_varn_double`](../../docs/core_catalog/bindings/document.lm2#L80488)

  **Форма вызова [`ncmpi_get_varn_double`](../../docs/core_catalog/bindings/document.lm2#L80488):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_varn_double(input_ncid input_varid input_num input_starts input_counts input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2256](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2256) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_3da64b594d1f8ccf).

- [`document\netcdf\ncmpi_get_varn_double_all`](../../docs/core_catalog/bindings/document.lm2#L80498)

  **Форма вызова [`ncmpi_get_varn_double_all`](../../docs/core_catalog/bindings/document.lm2#L80498):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_varn_double_all(input_ncid input_varid input_num input_starts input_counts input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2260) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_bdeedfb42ee677ee).

- [`document\netcdf\ncmpi_get_varn_float`](../../docs/core_catalog/bindings/document.lm2#L81730)

  **Форма вызова [`ncmpi_get_varn_float`](../../docs/core_catalog/bindings/document.lm2#L81730):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_varn_float(input_ncid input_varid input_num input_starts input_counts input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2247](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2247) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_9ec9a18fecf0ff5f).

- [`document\netcdf\ncmpi_get_varn_float_all`](../../docs/core_catalog/bindings/document.lm2#L81740)

  **Форма вызова [`ncmpi_get_varn_float_all`](../../docs/core_catalog/bindings/document.lm2#L81740):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_varn_float_all(input_ncid input_varid input_num input_starts input_counts input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2251](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2251) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_5d5858ae1d8140a4).

- [`document\netcdf\ncmpi_get_varn_int`](../../docs/core_catalog/bindings/document.lm2#L81571)

  **Форма вызова [`ncmpi_get_varn_int`](../../docs/core_catalog/bindings/document.lm2#L81571):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_varn_int(input_ncid input_varid input_num input_starts input_counts input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2238](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2238) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_4eea748245024060).

- [`document\netcdf\ncmpi_get_varn_int_all`](../../docs/core_catalog/bindings/document.lm2#L81581)

  **Форма вызова [`ncmpi_get_varn_int_all`](../../docs/core_catalog/bindings/document.lm2#L81581):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_varn_int_all(input_ncid input_varid input_num input_starts input_counts input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2242](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2242) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_891cfcda9eafdbd9).

- [`document\netcdf\ncmpi_get_varn_long`](../../docs/core_catalog/bindings/document.lm2#L81217)

  **Форма вызова [`ncmpi_get_varn_long`](../../docs/core_catalog/bindings/document.lm2#L81217):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_varn_long(input_ncid input_varid input_num input_starts input_counts input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2304](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2304) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_26c366c73860dc62).

- [`document\netcdf\ncmpi_get_varn_long_all`](../../docs/core_catalog/bindings/document.lm2#L81227)

  **Форма вызова [`ncmpi_get_varn_long_all`](../../docs/core_catalog/bindings/document.lm2#L81227):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_varn_long_all(input_ncid input_varid input_num input_starts input_counts input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2308](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2308) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_3ae590a16f905af6).

- [`document\netcdf\ncmpi_get_varn_longlong`](../../docs/core_catalog/bindings/document.lm2#L80939)

  **Форма вызова [`ncmpi_get_varn_longlong`](../../docs/core_catalog/bindings/document.lm2#L80939):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_varn_longlong(input_ncid input_varid input_num input_starts input_counts input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2265](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2265) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_a7056f378fad99a5).

- [`document\netcdf\ncmpi_get_varn_longlong_all`](../../docs/core_catalog/bindings/document.lm2#L80949)

  **Форма вызова [`ncmpi_get_varn_longlong_all`](../../docs/core_catalog/bindings/document.lm2#L80949):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_varn_longlong_all(input_ncid input_varid input_num input_starts input_counts input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2269](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2269) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_480ff2d3e62d22f8).

- [`document\netcdf\ncmpi_get_varn_schar`](../../docs/core_catalog/bindings/document.lm2#L81511)

  **Форма вызова [`ncmpi_get_varn_schar`](../../docs/core_catalog/bindings/document.lm2#L81511):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_varn_schar(input_ncid input_varid input_num input_starts input_counts input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2220](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2220) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_e5fda81dd7014681).

- [`document\netcdf\ncmpi_get_varn_schar_all`](../../docs/core_catalog/bindings/document.lm2#L81521)

  **Форма вызова [`ncmpi_get_varn_schar_all`](../../docs/core_catalog/bindings/document.lm2#L81521):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_varn_schar_all(input_ncid input_varid input_num input_starts input_counts input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2224](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2224) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_9ab63f9c0cf12ff9).

- [`document\netcdf\ncmpi_get_varn_short`](../../docs/core_catalog/bindings/document.lm2#L80835)

  **Форма вызова [`ncmpi_get_varn_short`](../../docs/core_catalog/bindings/document.lm2#L80835):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_varn_short(input_ncid input_varid input_num input_starts input_counts input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2229](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2229) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_5877813906f62dc7).

- [`document\netcdf\ncmpi_get_varn_short_all`](../../docs/core_catalog/bindings/document.lm2#L80845)

  **Форма вызова [`ncmpi_get_varn_short_all`](../../docs/core_catalog/bindings/document.lm2#L80845):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_varn_short_all(input_ncid input_varid input_num input_starts input_counts input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2233](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2233) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_b8dd73d92cefd4c2).

- [`document\netcdf\ncmpi_get_varn_text`](../../docs/core_catalog/bindings/document.lm2#L81330)

  Прототипы End Skip для binding Fortran

  **Форма вызова [`ncmpi_get_varn_text`](../../docs/core_catalog/bindings/document.lm2#L81330):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_varn_text(input_ncid input_varid input_num input_starts input_counts input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2208](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2208) · [pnetcdf.h.in:2211](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2211)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_f3b2be7e0ceb2571).

- [`document\netcdf\ncmpi_get_varn_text_all`](../../docs/core_catalog/bindings/document.lm2#L81340)

  **Форма вызова [`ncmpi_get_varn_text_all`](../../docs/core_catalog/bindings/document.lm2#L81340):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_varn_text_all(input_ncid input_varid input_num input_starts input_counts input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2215](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2215) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_25f1778ec57451df).

- [`document\netcdf\ncmpi_get_varn_uchar`](../../docs/core_catalog/bindings/document.lm2#L80970)

  type пропуска: uchar, ubyte, ushort, uint, long, ulonglong string.

  **Форма вызова [`ncmpi_get_varn_uchar`](../../docs/core_catalog/bindings/document.lm2#L80970):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_varn_uchar(input_ncid input_varid input_num input_starts input_counts input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2274](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2274) · [pnetcdf.h.in:2277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2277)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_df2864906fe64074).

- [`document\netcdf\ncmpi_get_varn_uchar_all`](../../docs/core_catalog/bindings/document.lm2#L80980)

  **Форма вызова [`ncmpi_get_varn_uchar_all`](../../docs/core_catalog/bindings/document.lm2#L80980):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_varn_uchar_all(input_ncid input_varid input_num input_starts input_counts input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2281](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2281) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_0c8895c4320e54c5).

- [`document\netcdf\ncmpi_get_varn_uint`](../../docs/core_catalog/bindings/document.lm2#L80458)

  **Форма вызова [`ncmpi_get_varn_uint`](../../docs/core_catalog/bindings/document.lm2#L80458):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_varn_uint(input_ncid input_varid input_num input_starts input_counts input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2295](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2295) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_c1d0fb6408822c4c).

- [`document\netcdf\ncmpi_get_varn_uint_all`](../../docs/core_catalog/bindings/document.lm2#L80468)

  **Форма вызова [`ncmpi_get_varn_uint_all`](../../docs/core_catalog/bindings/document.lm2#L80468):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_varn_uint_all(input_ncid input_varid input_num input_starts input_counts input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2299](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2299) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_a01fadda13600ec4).

- [`document\netcdf\ncmpi_get_varn_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L80263)

  **Форма вызова [`ncmpi_get_varn_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L80263):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_varn_ulonglong(input_ncid input_varid input_num input_starts input_counts input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2313](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2313) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_16124ebab61a9e12).

- [`document\netcdf\ncmpi_get_varn_ulonglong_all`](../../docs/core_catalog/bindings/document.lm2#L80273)

  **Форма вызова [`ncmpi_get_varn_ulonglong_all`](../../docs/core_catalog/bindings/document.lm2#L80273):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_varn_ulonglong_all(input_ncid input_varid input_num input_starts input_counts input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2317) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_c6fbaa379e4b782f).

- [`document\netcdf\ncmpi_get_varn_ushort`](../../docs/core_catalog/bindings/document.lm2#L80382)

  **Форма вызова [`ncmpi_get_varn_ushort`](../../docs/core_catalog/bindings/document.lm2#L80382):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_varn_ushort(input_ncid input_varid input_num input_starts input_counts input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2286) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_7fdf24fae86416fb).

- [`document\netcdf\ncmpi_get_varn_ushort_all`](../../docs/core_catalog/bindings/document.lm2#L80392)

  **Форма вызова [`ncmpi_get_varn_ushort_all`](../../docs/core_catalog/bindings/document.lm2#L80392):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_varn_ushort_all(input_ncid input_varid input_num input_starts input_counts input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2290](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2290) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_1ecb3073310e64fe).

- [`document\netcdf\ncmpi_iget_varn`](../../docs/core_catalog/bindings/document.lm2#L80362)

  **Форма вызова [`ncmpi_iget_varn`](../../docs/core_catalog/bindings/document.lm2#L80362):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_varn(input_ncid input_varid input_num input_starts input_counts input_op input_bufcount input_buftype input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:3263](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3263) · [var_getput.m4:376](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L376)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_010329751e030bbb).

- [`document\netcdf\ncmpi_iget_varn_double`](../../docs/core_catalog/bindings/document.lm2#L81038)

  **Форма вызова [`ncmpi_iget_varn_double`](../../docs/core_catalog/bindings/document.lm2#L81038):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_varn_double(input_ncid input_varid input_num input_starts input_counts input_ip input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:3359](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3359) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_55695e2488f4e303).

- [`document\netcdf\ncmpi_iget_varn_float`](../../docs/core_catalog/bindings/document.lm2#L80622)

  **Форма вызова [`ncmpi_iget_varn_float`](../../docs/core_catalog/bindings/document.lm2#L80622):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_varn_float(input_ncid input_varid input_num input_starts input_counts input_ip input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:3354](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3354) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_4a58d6ebe4da9b90).

- [`document\netcdf\ncmpi_iget_varn_int`](../../docs/core_catalog/bindings/document.lm2#L80897)

  **Форма вызова [`ncmpi_iget_varn_int`](../../docs/core_catalog/bindings/document.lm2#L80897):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_varn_int(input_ncid input_varid input_num input_starts input_counts input_ip input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:3349](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3349) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_c5ed44aac06617d2).

- [`document\netcdf\ncmpi_iget_varn_long`](../../docs/core_catalog/bindings/document.lm2#L81392)

  **Форма вызова [`ncmpi_iget_varn_long`](../../docs/core_catalog/bindings/document.lm2#L81392):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_varn_long(input_ncid input_varid input_num input_starts input_counts input_ip input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:3388](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3388) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_165fdbda84fe6654).

- [`document\netcdf\ncmpi_iget_varn_longlong`](../../docs/core_catalog/bindings/document.lm2#L80919)

  **Форма вызова [`ncmpi_iget_varn_longlong`](../../docs/core_catalog/bindings/document.lm2#L80919):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_varn_longlong(input_ncid input_varid input_num input_starts input_counts input_ip input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:3364](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3364) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_a78d687d4ae3b8b2).

- [`document\netcdf\ncmpi_iget_varn_schar`](../../docs/core_catalog/bindings/document.lm2#L81414)

  **Форма вызова [`ncmpi_iget_varn_schar`](../../docs/core_catalog/bindings/document.lm2#L81414):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_varn_schar(input_ncid input_varid input_num input_starts input_counts input_ip input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:3339](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3339) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_ec3c7ce39b1c5ef1).

- [`document\netcdf\ncmpi_iget_varn_short`](../../docs/core_catalog/bindings/document.lm2#L81134)

  **Форма вызова [`ncmpi_iget_varn_short`](../../docs/core_catalog/bindings/document.lm2#L81134):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_varn_short(input_ncid input_varid input_num input_starts input_counts input_ip input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:3344](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3344) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_f58970224bbba885).

- [`document\netcdf\ncmpi_iget_varn_text`](../../docs/core_catalog/bindings/document.lm2#L80438)

  Прототипы End Skip для binding Fortran

  **Форма вызова [`ncmpi_iget_varn_text`](../../docs/core_catalog/bindings/document.lm2#L80438):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_varn_text(input_ncid input_varid input_num input_starts input_counts input_ip input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:3331](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3331) · [pnetcdf.h.in:3334](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3334)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_db8a0c73a9703a9e).

- [`document\netcdf\ncmpi_iget_varn_uchar`](../../docs/core_catalog/bindings/document.lm2#L80415)

  type пропуска: uchar, ubyte, ushort, uint, long, ulonglong string.

  **Форма вызова [`ncmpi_iget_varn_uchar`](../../docs/core_catalog/bindings/document.lm2#L80415):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_varn_uchar(input_ncid input_varid input_num input_starts input_counts input_ip input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:3370](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3370) · [pnetcdf.h.in:3373](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3373)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_faf99d4fc477041a).

### Один элемент

Индекс содержит по одной координате для каждого измерения переменной.

| Аргументы | Назначение и использование |
| --- | --- |
| `ncid`, `varid` | Идентификатор файла/группы и, при работе с данными, переменной. Суффиксы in/out различают источник и назначение копирования. |
| `ip` | Назначение чтения: буфер одной переменной или массив буферов для нескольких переменных. Типизированный суффикс выбирает представление элементов в памяти. |
| `start`, `indexp` | Indexp/start выбирает начальные координаты от 0, count — число элементов по каждой оси. Varn использует num пар starts/counts, mget/mput — num переменных из varids. |
| `bufcount`, `buftype` | Обобщённый PnetCDF-интерфейс описывает память количеством и MPI datatype; filetype задаёт расположение данных в файле для vard. |
| `req` | Получает идентификатор неблокирующего запроса. Его передают wait/wait_all; используемый запросом буфер сохраняют до завершения. |

- [`document\netcdf\nc_get_var1`](../../docs/core_catalog/bindings/document.lm2#L67115)

  Прочитайте одно значение.

  **Форма вызова [`nc_get_var1`](../../docs/core_catalog/bindings/document.lm2#L67115):**

  ```lm2
  document\netcdf\netcdf\nc_get_var1(input_ncid input_varid input_indexp input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [netcdf.h:909](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L909) · [netcdf.h:911](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L911)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_a471243a43cccbbb).

- [`document\netcdf\nc_get_var1_double`](../../docs/core_catalog/bindings/document.lm2#L67179)

  **Форма вызова [`nc_get_var1_double`](../../docs/core_catalog/bindings/document.lm2#L67179):**

  ```lm2
  document\netcdf\netcdf\nc_get_var1_double(input_ncid input_varid input_indexp input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [netcdf.h:1333](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1333) · [netcdf.m4:1277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1277)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_65b2ee01a98d8ba4).

- [`document\netcdf\nc_get_var1_float`](../../docs/core_catalog/bindings/document.lm2#L67195)

  **Форма вызова [`nc_get_var1_float`](../../docs/core_catalog/bindings/document.lm2#L67195):**

  ```lm2
  document\netcdf\netcdf\nc_get_var1_float(input_ncid input_varid input_indexp input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [netcdf.h:1327](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1327) · [netcdf.m4:1277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1277)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_154cbf128e3297a4).

- [`document\netcdf\nc_get_var1_int`](../../docs/core_catalog/bindings/document.lm2#L67211)

  **Форма вызова [`nc_get_var1_int`](../../docs/core_catalog/bindings/document.lm2#L67211):**

  ```lm2
  document\netcdf\netcdf\nc_get_var1_int(input_ncid input_varid input_indexp input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [netcdf.h:1315](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1315) · [netcdf.m4:1277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1277)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_af34312d994bb2e9).

- [`document\netcdf\nc_get_var1_long`](../../docs/core_catalog/bindings/document.lm2#L67131)

  **Форма вызова [`nc_get_var1_long`](../../docs/core_catalog/bindings/document.lm2#L67131):**

  ```lm2
  document\netcdf\netcdf\nc_get_var1_long(input_ncid input_varid input_indexp input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [netcdf.h:1321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1321) · [netcdf.m4:1277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1277)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_50a04881e8545ff4).

- [`document\netcdf\nc_get_var1_longlong`](../../docs/core_catalog/bindings/document.lm2#L69387)

  **Форма вызова [`nc_get_var1_longlong`](../../docs/core_catalog/bindings/document.lm2#L69387):**

  ```lm2
  document\netcdf\netcdf\nc_get_var1_longlong(input_ncid input_varid input_indexp input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [netcdf.h:1356](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1356) · [netcdf.m4:1277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1277)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_ccade67a83b0b08e).

- [`document\netcdf\nc_get_var1_schar`](../../docs/core_catalog/bindings/document.lm2#L68290)

  **Форма вызова [`nc_get_var1_schar`](../../docs/core_catalog/bindings/document.lm2#L68290):**

  ```lm2
  document\netcdf\netcdf\nc_get_var1_schar(input_ncid input_varid input_indexp input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [netcdf.h:1300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1300) · [netcdf.m4:1277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1277)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_820e0204f8611fad).

- [`document\netcdf\nc_get_var1_short`](../../docs/core_catalog/bindings/document.lm2#L67147)

  **Форма вызова [`nc_get_var1_short`](../../docs/core_catalog/bindings/document.lm2#L67147):**

  ```lm2
  document\netcdf\netcdf\nc_get_var1_short(input_ncid input_varid input_indexp input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [netcdf.h:1308](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1308) · [netcdf.m4:1277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1277)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_c5c05cab3bff13a3).

- [`document\netcdf\nc_get_var1_string`](../../docs/core_catalog/bindings/document.lm2#L67227)

  **Форма вызова [`nc_get_var1_string`](../../docs/core_catalog/bindings/document.lm2#L67227):**

  ```lm2
  document\netcdf\netcdf\nc_get_var1_string(input_ncid input_varid input_indexp input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [netcdf.h:1372](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1372) · [netcdf.m4:1277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1277)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_b76023b5b5fe675d).

- [`document\netcdf\nc_get_var1_text`](../../docs/core_catalog/bindings/document.lm2#L67163)

  **Форма вызова [`nc_get_var1_text`](../../docs/core_catalog/bindings/document.lm2#L67163):**

  ```lm2
  document\netcdf\netcdf\nc_get_var1_text(input_ncid input_varid input_indexp input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [netcdf.h:1285](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1285) · [netcdf.m4:1277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1277)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_f12d93e4c42a82ba).

- [`document\netcdf\nc_get_var1_ubyte`](../../docs/core_catalog/bindings/document.lm2#L68422)

  **Форма вызова [`nc_get_var1_ubyte`](../../docs/core_catalog/bindings/document.lm2#L68422):**

  ```lm2
  document\netcdf\netcdf\nc_get_var1_ubyte(input_ncid input_varid input_indexp input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [netcdf.h:1912](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1912) · [netcdf.m4:1277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1277)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_7d2b02b2a4361f1b).

- [`document\netcdf\nc_get_var1_uchar`](../../docs/core_catalog/bindings/document.lm2#L68430)

  **Форма вызова [`nc_get_var1_uchar`](../../docs/core_catalog/bindings/document.lm2#L68430):**

  ```lm2
  document\netcdf\netcdf\nc_get_var1_uchar(input_ncid input_varid input_indexp input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [netcdf.h:1292](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1292) · [netcdf.m4:1277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1277)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_dc8751494f569cee).

- [`document\netcdf\nc_get_var1_uint`](../../docs/core_catalog/bindings/document.lm2#L68347)

  **Форма вызова [`nc_get_var1_uint`](../../docs/core_catalog/bindings/document.lm2#L68347):**

  ```lm2
  document\netcdf\netcdf\nc_get_var1_uint(input_ncid input_varid input_indexp input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [netcdf.h:1348](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1348) · [netcdf.m4:1277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1277)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_e681ca87d6ae1718).

- [`document\netcdf\nc_get_var1_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L69289)

  **Форма вызова [`nc_get_var1_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L69289):**

  ```lm2
  document\netcdf\netcdf\nc_get_var1_ulonglong(input_ncid input_varid input_indexp input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [netcdf.h:1364](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1364) · [netcdf.m4:1277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1277)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_ea9a22701d4ad59a).

- [`document\netcdf\nc_get_var1_ushort`](../../docs/core_catalog/bindings/document.lm2#L68522)

  **Форма вызова [`nc_get_var1_ushort`](../../docs/core_catalog/bindings/document.lm2#L68522):**

  ```lm2
  document\netcdf\netcdf\nc_get_var1_ushort(input_ncid input_varid input_indexp input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [netcdf.h:1340](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1340) · [netcdf.m4:1277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1277)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_28509043defc9c5d).

- [`document\netcdf\ncmpi_get_var1`](../../docs/core_catalog/bindings/document.lm2#L77657)

  **Форма вызова [`ncmpi_get_var1`](../../docs/core_catalog/bindings/document.lm2#L77657):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_var1(input_ncid input_varid input_start input_ip input_bufcount input_buftype)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:1127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1127) · [var_getput.m4:376](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L376)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_9aa616035240f632).

- [`document\netcdf\ncmpi_get_var1_all`](../../docs/core_catalog/bindings/document.lm2#L77667)

  **Форма вызова [`ncmpi_get_var1_all`](../../docs/core_catalog/bindings/document.lm2#L77667):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_var1_all(input_ncid input_varid input_start input_ip input_bufcount input_buftype)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:1130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1130) · [var_getput.m4:376](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L376)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_fdca5d4a07d12fc9).

- [`document\netcdf\ncmpi_get_var1_double`](../../docs/core_catalog/bindings/document.lm2#L73069)

  **Форма вызова [`ncmpi_get_var1_double`](../../docs/core_catalog/bindings/document.lm2#L73069):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_var1_double(input_ncid input_varid input_start input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:1169](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1169) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_922cc24a1a079d36).

- [`document\netcdf\ncmpi_get_var1_double_all`](../../docs/core_catalog/bindings/document.lm2#L73077)

  **Форма вызова [`ncmpi_get_var1_double_all`](../../docs/core_catalog/bindings/document.lm2#L73077):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_var1_double_all(input_ncid input_varid input_start input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:1172](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1172) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_872ef64ca00bc9d7).

- [`document\netcdf\ncmpi_get_var1_float`](../../docs/core_catalog/bindings/document.lm2#L73093)

  **Форма вызова [`ncmpi_get_var1_float`](../../docs/core_catalog/bindings/document.lm2#L73093):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_var1_float(input_ncid input_varid input_start input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:1162](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1162) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_394dae5b4f3aec41).

- [`document\netcdf\ncmpi_get_var1_float_all`](../../docs/core_catalog/bindings/document.lm2#L73101)

  **Форма вызова [`ncmpi_get_var1_float_all`](../../docs/core_catalog/bindings/document.lm2#L73101):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_var1_float_all(input_ncid input_varid input_start input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:1165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1165) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_bd1e28ed75830c5f).

- [`document\netcdf\ncmpi_get_var1_int`](../../docs/core_catalog/bindings/document.lm2#L73117)

  **Форма вызова [`ncmpi_get_var1_int`](../../docs/core_catalog/bindings/document.lm2#L73117):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_var1_int(input_ncid input_varid input_start input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:1155](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1155) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_57858b6eae7dabff).

- [`document\netcdf\ncmpi_get_var1_int_all`](../../docs/core_catalog/bindings/document.lm2#L73125)

  **Форма вызова [`ncmpi_get_var1_int_all`](../../docs/core_catalog/bindings/document.lm2#L73125):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_var1_int_all(input_ncid input_varid input_start input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:1158](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1158) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_aee8ef1bb42eac2c).

- [`document\netcdf\ncmpi_get_var1_long`](../../docs/core_catalog/bindings/document.lm2#L73021)

  **Форма вызова [`ncmpi_get_var1_long`](../../docs/core_catalog/bindings/document.lm2#L73021):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_var1_long(input_ncid input_varid input_start input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:1242](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1242) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_e35fabbfddf9805c).

- [`document\netcdf\ncmpi_get_var1_long_all`](../../docs/core_catalog/bindings/document.lm2#L73029)

  **Форма вызова [`ncmpi_get_var1_long_all`](../../docs/core_catalog/bindings/document.lm2#L73029):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_var1_long_all(input_ncid input_varid input_start input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:1245](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1245) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_a71d7042bd390612).

- [`document\netcdf\ncmpi_get_var1_longlong`](../../docs/core_catalog/bindings/document.lm2#L78035)

  **Форма вызова [`ncmpi_get_var1_longlong`](../../docs/core_catalog/bindings/document.lm2#L78035):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_var1_longlong(input_ncid input_varid input_start input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:1176](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1176) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_204b0dc681ac0c89).

- [`document\netcdf\ncmpi_get_var1_longlong_all`](../../docs/core_catalog/bindings/document.lm2#L78043)

  **Форма вызова [`ncmpi_get_var1_longlong_all`](../../docs/core_catalog/bindings/document.lm2#L78043):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_var1_longlong_all(input_ncid input_varid input_start input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:1179](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1179) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_015f0f3ea91df7b3).

- [`document\netcdf\ncmpi_get_var1_schar`](../../docs/core_catalog/bindings/document.lm2#L74725)

  **Форма вызова [`ncmpi_get_var1_schar`](../../docs/core_catalog/bindings/document.lm2#L74725):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_var1_schar(input_ncid input_varid input_start input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:1141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1141) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_548c3a392f19191e).

- [`document\netcdf\ncmpi_get_var1_schar_all`](../../docs/core_catalog/bindings/document.lm2#L74733)

  **Форма вызова [`ncmpi_get_var1_schar_all`](../../docs/core_catalog/bindings/document.lm2#L74733):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_var1_schar_all(input_ncid input_varid input_start input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:1144](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1144) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_04e5297e6af893f4).

- [`document\netcdf\ncmpi_get_var1_short`](../../docs/core_catalog/bindings/document.lm2#L78436)

  **Форма вызова [`ncmpi_get_var1_short`](../../docs/core_catalog/bindings/document.lm2#L78436):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_var1_short(input_ncid input_varid input_start input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:1148](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1148) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_402eb989caaa8292).

- [`document\netcdf\ncmpi_get_var1_short_all`](../../docs/core_catalog/bindings/document.lm2#L78444)

  **Форма вызова [`ncmpi_get_var1_short_all`](../../docs/core_catalog/bindings/document.lm2#L78444):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_var1_short_all(input_ncid input_varid input_start input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:1151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1151) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_9a268fb3bd55c2cd).

- [`document\netcdf\ncmpi_get_var1_text`](../../docs/core_catalog/bindings/document.lm2#L73045)

  **Форма вызова [`ncmpi_get_var1_text`](../../docs/core_catalog/bindings/document.lm2#L73045):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_var1_text(input_ncid input_varid input_start input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:1134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1134) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_696659d870d52165).

- [`document\netcdf\ncmpi_get_var1_text_all`](../../docs/core_catalog/bindings/document.lm2#L73053)

  **Форма вызова [`ncmpi_get_var1_text_all`](../../docs/core_catalog/bindings/document.lm2#L73053):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_var1_text_all(input_ncid input_varid input_start input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:1137](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1137) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_97e1a1f8759a66b1).

- [`document\netcdf\ncmpi_get_var1_uchar`](../../docs/core_catalog/bindings/document.lm2#L75082)

  **Форма вызова [`ncmpi_get_var1_uchar`](../../docs/core_catalog/bindings/document.lm2#L75082):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_var1_uchar(input_ncid input_varid input_start input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:1221](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1221) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_2cf36ae57108f1a4).

- [`document\netcdf\ncmpi_get_var1_uchar_all`](../../docs/core_catalog/bindings/document.lm2#L75090)

  **Форма вызова [`ncmpi_get_var1_uchar_all`](../../docs/core_catalog/bindings/document.lm2#L75090):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_var1_uchar_all(input_ncid input_varid input_start input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:1224](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1224) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_b8c1b92faa39273a).

- [`document\netcdf\ncmpi_get_var1_uint`](../../docs/core_catalog/bindings/document.lm2#L76095)

  **Форма вызова [`ncmpi_get_var1_uint`](../../docs/core_catalog/bindings/document.lm2#L76095):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_var1_uint(input_ncid input_varid input_start input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:1235](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1235) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_56bdc3059f574e91).

- [`document\netcdf\ncmpi_get_var1_uint_all`](../../docs/core_catalog/bindings/document.lm2#L76103)

  **Форма вызова [`ncmpi_get_var1_uint_all`](../../docs/core_catalog/bindings/document.lm2#L76103):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_var1_uint_all(input_ncid input_varid input_start input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:1238](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1238) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_30135a6b5bdb6411).

- [`document\netcdf\ncmpi_get_var1_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L75856)

  **Форма вызова [`ncmpi_get_var1_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L75856):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_var1_ulonglong(input_ncid input_varid input_start input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:1249](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1249) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_80fbd92e8f214fbc).

- [`document\netcdf\ncmpi_get_var1_ulonglong_all`](../../docs/core_catalog/bindings/document.lm2#L75864)

  **Форма вызова [`ncmpi_get_var1_ulonglong_all`](../../docs/core_catalog/bindings/document.lm2#L75864):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_var1_ulonglong_all(input_ncid input_varid input_start input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:1252](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1252) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_901ed9fbebcee6cd).

- [`document\netcdf\ncmpi_get_var1_ushort`](../../docs/core_catalog/bindings/document.lm2#L74278)

  **Форма вызова [`ncmpi_get_var1_ushort`](../../docs/core_catalog/bindings/document.lm2#L74278):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_var1_ushort(input_ncid input_varid input_start input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:1228](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1228) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_28c7ffa26e81ef66).

- [`document\netcdf\ncmpi_get_var1_ushort_all`](../../docs/core_catalog/bindings/document.lm2#L74286)

  **Форма вызова [`ncmpi_get_var1_ushort_all`](../../docs/core_catalog/bindings/document.lm2#L74286):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_var1_ushort_all(input_ncid input_varid input_start input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:1231](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1231) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_e34b9f6198754189).

- [`document\netcdf\ncmpi_iget_var1`](../../docs/core_catalog/bindings/document.lm2#L77347)

  **Форма вызова [`ncmpi_iget_var1`](../../docs/core_catalog/bindings/document.lm2#L77347):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_var1(input_ncid input_varid input_start input_ip input_bufcount input_buftype input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2405](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2405) · [var_getput.m4:376](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L376)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_88c5d52ea5bfa67a).

- [`document\netcdf\ncmpi_iget_var1_double`](../../docs/core_catalog/bindings/document.lm2#L73301)

  **Форма вызова [`ncmpi_iget_var1_double`](../../docs/core_catalog/bindings/document.lm2#L73301):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_var1_double(input_ncid input_varid input_start input_ip input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2429](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2429) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_e2a580899dc09142).

- [`document\netcdf\ncmpi_iget_var1_float`](../../docs/core_catalog/bindings/document.lm2#L76283)

  **Форма вызова [`ncmpi_iget_var1_float`](../../docs/core_catalog/bindings/document.lm2#L76283):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_var1_float(input_ncid input_varid input_start input_ip input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2425](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2425) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_814ea5586f996585).

- [`document\netcdf\ncmpi_iget_var1_int`](../../docs/core_catalog/bindings/document.lm2#L77440)

  **Форма вызова [`ncmpi_iget_var1_int`](../../docs/core_catalog/bindings/document.lm2#L77440):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_var1_int(input_ncid input_varid input_start input_ip input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2421](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2421) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_09342f776c2d5077).

- [`document\netcdf\ncmpi_iget_var1_long`](../../docs/core_catalog/bindings/document.lm2#L76235)

  **Форма вызова [`ncmpi_iget_var1_long`](../../docs/core_catalog/bindings/document.lm2#L76235):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_var1_long(input_ncid input_varid input_start input_ip input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2504](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2504) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_ef780992bb843873).

- [`document\netcdf\ncmpi_iget_var1_longlong`](../../docs/core_catalog/bindings/document.lm2#L76141)

  **Форма вызова [`ncmpi_iget_var1_longlong`](../../docs/core_catalog/bindings/document.lm2#L76141):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_var1_longlong(input_ncid input_varid input_start input_ip input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2433](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2433) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_f0e891a59b9aceb7).

- [`document\netcdf\ncmpi_iget_var1_schar`](../../docs/core_catalog/bindings/document.lm2#L74334)

  **Форма вызова [`ncmpi_iget_var1_schar`](../../docs/core_catalog/bindings/document.lm2#L74334):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_var1_schar(input_ncid input_varid input_start input_ip input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2409](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2409) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_5428c63aeefaef28).

- [`document\netcdf\ncmpi_iget_var1_short`](../../docs/core_catalog/bindings/document.lm2#L78095)

  **Форма вызова [`ncmpi_iget_var1_short`](../../docs/core_catalog/bindings/document.lm2#L78095):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_var1_short(input_ncid input_varid input_start input_ip input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2417](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2417) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_02b1fc7896af1f7b).

- [`document\netcdf\ncmpi_iget_var1_text`](../../docs/core_catalog/bindings/document.lm2#L77422)

  **Форма вызова [`ncmpi_iget_var1_text`](../../docs/core_catalog/bindings/document.lm2#L77422):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_var1_text(input_ncid input_varid input_start input_ip input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2413](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2413) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_736102db7f65278b).

- [`document\netcdf\ncmpi_iget_var1_uchar`](../../docs/core_catalog/bindings/document.lm2#L78733)

  **Форма вызова [`ncmpi_iget_var1_uchar`](../../docs/core_catalog/bindings/document.lm2#L78733):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_var1_uchar(input_ncid input_varid input_start input_ip input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2492](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2492) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_36631699e94d596f).

- [`document\netcdf\ncmpi_iget_var1_uint`](../../docs/core_catalog/bindings/document.lm2#L74406)

  **Форма вызова [`ncmpi_iget_var1_uint`](../../docs/core_catalog/bindings/document.lm2#L74406):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_var1_uint(input_ncid input_varid input_start input_ip input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2500](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2500) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_1336da3fbbe03540).

- [`document\netcdf\ncmpi_iget_var1_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L78514)

  **Форма вызова [`ncmpi_iget_var1_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L78514):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_var1_ulonglong(input_ncid input_varid input_start input_ip input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2508](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2508) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_4ca09308a6a05bc7).

- [`document\netcdf\ncmpi_iget_var1_ushort`](../../docs/core_catalog/bindings/document.lm2#L76765)

  **Форма вызова [`ncmpi_iget_var1_ushort`](../../docs/core_catalog/bindings/document.lm2#L76765):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_var1_ushort(input_ncid input_varid input_start input_ip input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2496](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2496) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_5b3db5c36a6b8c7b).

### Прямоугольный блок

start задаёт начало, count — число элементов по каждой оси.

| Аргументы | Назначение и использование |
| --- | --- |
| `ncid`, `varid` | Идентификатор файла/группы и, при работе с данными, переменной. Суффиксы in/out различают источник и назначение копирования. |
| `ip` | Назначение чтения: буфер одной переменной или массив буферов для нескольких переменных. Типизированный суффикс выбирает представление элементов в памяти. |
| `start`, `count`, `startp`, `countp` | Indexp/start выбирает начальные координаты от 0, count — число элементов по каждой оси. Varn использует num пар starts/counts, mget/mput — num переменных из varids. |
| `bufcount`, `buftype` | Обобщённый PnetCDF-интерфейс описывает память количеством и MPI datatype; filetype задаёт расположение данных в файле для vard. |
| `req` | Получает идентификатор неблокирующего запроса. Его передают wait/wait_all; используемый запросом буфер сохраняют до завершения. |

- [`document\netcdf\nc_get_vara`](../../docs/core_catalog/bindings/document.lm2#L67599)

  Прочитайте array значений.

  **Форма вызова [`nc_get_vara`](../../docs/core_catalog/bindings/document.lm2#L67599):**

  ```lm2
  document\netcdf\netcdf\nc_get_vara(input_ncid input_varid input_startp input_countp input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [netcdf.h:918](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L918) · [netcdf.h:920](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L920)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_3331d2877bd62314).

- [`document\netcdf\nc_get_vara_double`](../../docs/core_catalog/bindings/document.lm2#L68034)

  **Форма вызова [`nc_get_vara_double`](../../docs/core_catalog/bindings/document.lm2#L68034):**

  ```lm2
  document\netcdf\netcdf\nc_get_vara_double(input_ncid input_varid input_startp input_countp input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [netcdf.h:1439](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1439) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_9303683bf308d7f0).

- [`document\netcdf\nc_get_vara_float`](../../docs/core_catalog/bindings/document.lm2#L67739)

  **Форма вызова [`nc_get_vara_float`](../../docs/core_catalog/bindings/document.lm2#L67739):**

  ```lm2
  document\netcdf\netcdf\nc_get_vara_float(input_ncid input_varid input_startp input_countp input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [netcdf.h:1431](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1431) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_153347aea144ab65).

- [`document\netcdf\nc_get_vara_int`](../../docs/core_catalog/bindings/document.lm2#L68737)

  **Форма вызова [`nc_get_vara_int`](../../docs/core_catalog/bindings/document.lm2#L68737):**

  ```lm2
  document\netcdf\netcdf\nc_get_vara_int(input_ncid input_varid input_startp input_countp input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [netcdf.h:1415](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1415) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_d15d238a9de600d7).

- [`document\netcdf\nc_get_vara_long`](../../docs/core_catalog/bindings/document.lm2#L68795)

  **Форма вызова [`nc_get_vara_long`](../../docs/core_catalog/bindings/document.lm2#L68795):**

  ```lm2
  document\netcdf\netcdf\nc_get_vara_long(input_ncid input_varid input_startp input_countp input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [netcdf.h:1423](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1423) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_29311d6659fbf454).

- [`document\netcdf\nc_get_vara_longlong`](../../docs/core_catalog/bindings/document.lm2#L68213)

  **Форма вызова [`nc_get_vara_longlong`](../../docs/core_catalog/bindings/document.lm2#L68213):**

  ```lm2
  document\netcdf\netcdf\nc_get_vara_longlong(input_ncid input_varid input_startp input_countp input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [netcdf.h:1463](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1463) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_e6edffdf4b92f6bb).

- [`document\netcdf\nc_get_vara_schar`](../../docs/core_catalog/bindings/document.lm2#L69351)

  **Форма вызова [`nc_get_vara_schar`](../../docs/core_catalog/bindings/document.lm2#L69351):**

  ```lm2
  document\netcdf\netcdf\nc_get_vara_schar(input_ncid input_varid input_startp input_countp input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [netcdf.h:1399](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1399) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_78a6d425402ab53d).

- [`document\netcdf\nc_get_vara_short`](../../docs/core_catalog/bindings/document.lm2#L68173)

  **Форма вызова [`nc_get_vara_short`](../../docs/core_catalog/bindings/document.lm2#L68173):**

  ```lm2
  document\netcdf\netcdf\nc_get_vara_short(input_ncid input_varid input_startp input_countp input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [netcdf.h:1407](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1407) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_fb7d368498ebff92).

- [`document\netcdf\nc_get_vara_string`](../../docs/core_catalog/bindings/document.lm2#L68755)

  **Форма вызова [`nc_get_vara_string`](../../docs/core_catalog/bindings/document.lm2#L68755):**

  ```lm2
  document\netcdf\netcdf\nc_get_vara_string(input_ncid input_varid input_startp input_countp input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [netcdf.h:1479](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1479) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_490f42b1f5b34333).

- [`document\netcdf\nc_get_vara_text`](../../docs/core_catalog/bindings/document.lm2#L67637)

  **Форма вызова [`nc_get_vara_text`](../../docs/core_catalog/bindings/document.lm2#L67637):**

  ```lm2
  document\netcdf\netcdf\nc_get_vara_text(input_ncid input_varid input_startp input_countp input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [netcdf.h:1383](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1383) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_14f1c0d75910d5ad).

- [`document\netcdf\nc_get_vara_ubyte`](../../docs/core_catalog/bindings/document.lm2#L67892)

  **Форма вызова [`nc_get_vara_ubyte`](../../docs/core_catalog/bindings/document.lm2#L67892):**

  ```lm2
  document\netcdf\netcdf\nc_get_vara_ubyte(input_ncid input_varid input_startp input_countp input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [netcdf.h:1918](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1918) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_97337955dddadd26).

- [`document\netcdf\nc_get_vara_uchar`](../../docs/core_catalog/bindings/document.lm2#L67901)

  **Форма вызова [`nc_get_vara_uchar`](../../docs/core_catalog/bindings/document.lm2#L67901):**

  ```lm2
  document\netcdf\netcdf\nc_get_vara_uchar(input_ncid input_varid input_startp input_countp input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [netcdf.h:1391](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1391) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_d00c2940483953d1).

- [`document\netcdf\nc_get_vara_uint`](../../docs/core_catalog/bindings/document.lm2#L68388)

  **Форма вызова [`nc_get_vara_uint`](../../docs/core_catalog/bindings/document.lm2#L68388):**

  ```lm2
  document\netcdf\netcdf\nc_get_vara_uint(input_ncid input_varid input_startp input_countp input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [netcdf.h:1455](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1455) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_4c0b4d8ac3b6f187).

- [`document\netcdf\nc_get_vara_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L67939)

  **Форма вызова [`nc_get_vara_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L67939):**

  ```lm2
  document\netcdf\netcdf\nc_get_vara_ulonglong(input_ncid input_varid input_startp input_countp input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [netcdf.h:1471](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1471) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_006e227b973fbd89).

- [`document\netcdf\nc_get_vara_ushort`](../../docs/core_catalog/bindings/document.lm2#L67802)

  **Форма вызова [`nc_get_vara_ushort`](../../docs/core_catalog/bindings/document.lm2#L67802):**

  ```lm2
  document\netcdf\netcdf\nc_get_vara_ushort(input_ncid input_varid input_startp input_countp input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [netcdf.h:1447](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1447) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_95dea61f39bff82a).

- [`document\netcdf\ncmpi_get_vara`](../../docs/core_catalog/bindings/document.lm2#L74755)

  **Форма вызова [`ncmpi_get_vara`](../../docs/core_catalog/bindings/document.lm2#L74755):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_vara(input_ncid input_varid input_start input_count input_ip input_bufcount input_buftype)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:1463](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1463) · [var_getput.m4:376](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L376)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_e1e720860c97c2b4).

- [`document\netcdf\ncmpi_get_vara_all`](../../docs/core_catalog/bindings/document.lm2#L74766)

  **Форма вызова [`ncmpi_get_vara_all`](../../docs/core_catalog/bindings/document.lm2#L74766):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_vara_all(input_ncid input_varid input_start input_count input_ip input_bufcount input_buftype)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:1467](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1467) · [var_getput.m4:376](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L376)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_5d856e8cc1b34d59).

- [`document\netcdf\ncmpi_get_vara_double`](../../docs/core_catalog/bindings/document.lm2#L75552)

  **Форма вызова [`ncmpi_get_vara_double`](../../docs/core_catalog/bindings/document.lm2#L75552):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_vara_double(input_ncid input_varid input_start input_count input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:1507](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1507) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_f648541785a160e7).

- [`document\netcdf\ncmpi_get_vara_double_all`](../../docs/core_catalog/bindings/document.lm2#L75561)

  **Форма вызова [`ncmpi_get_vara_double_all`](../../docs/core_catalog/bindings/document.lm2#L75561):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_vara_double_all(input_ncid input_varid input_start input_count input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:1510](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1510) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_53d67dac3251ce42).

- [`document\netcdf\ncmpi_get_vara_float`](../../docs/core_catalog/bindings/document.lm2#L74646)

  **Форма вызова [`ncmpi_get_vara_float`](../../docs/core_catalog/bindings/document.lm2#L74646):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_vara_float(input_ncid input_varid input_start input_count input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:1500](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1500) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_b8a4065236f57da7).

- [`document\netcdf\ncmpi_get_vara_float_all`](../../docs/core_catalog/bindings/document.lm2#L74655)

  **Форма вызова [`ncmpi_get_vara_float_all`](../../docs/core_catalog/bindings/document.lm2#L74655):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_vara_float_all(input_ncid input_varid input_start input_count input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:1503](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1503) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_905a84804c3cb3c8).

- [`document\netcdf\ncmpi_get_vara_int`](../../docs/core_catalog/bindings/document.lm2#L75385)

  **Форма вызова [`ncmpi_get_vara_int`](../../docs/core_catalog/bindings/document.lm2#L75385):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_vara_int(input_ncid input_varid input_start input_count input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:1493](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1493) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_97509db9e5d4943e).

- [`document\netcdf\ncmpi_get_vara_int_all`](../../docs/core_catalog/bindings/document.lm2#L75394)

  **Форма вызова [`ncmpi_get_vara_int_all`](../../docs/core_catalog/bindings/document.lm2#L75394):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_vara_int_all(input_ncid input_varid input_start input_count input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:1496](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1496) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_ea74f9950be02d27).

- [`document\netcdf\ncmpi_get_vara_long`](../../docs/core_catalog/bindings/document.lm2#L76526)

  **Форма вызова [`ncmpi_get_vara_long`](../../docs/core_catalog/bindings/document.lm2#L76526):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_vara_long(input_ncid input_varid input_start input_count input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:1580](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1580) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_c8bcd0b8084d99f2).

- [`document\netcdf\ncmpi_get_vara_long_all`](../../docs/core_catalog/bindings/document.lm2#L76535)

  **Форма вызова [`ncmpi_get_vara_long_all`](../../docs/core_catalog/bindings/document.lm2#L76535):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_vara_long_all(input_ncid input_varid input_start input_count input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:1583](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1583) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_a58e697892e6b582).

- [`document\netcdf\ncmpi_get_vara_longlong`](../../docs/core_catalog/bindings/document.lm2#L75525)

  **Форма вызова [`ncmpi_get_vara_longlong`](../../docs/core_catalog/bindings/document.lm2#L75525):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_vara_longlong(input_ncid input_varid input_start input_count input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:1514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1514) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_f8aec1f2b2e7d2eb).

- [`document\netcdf\ncmpi_get_vara_longlong_all`](../../docs/core_catalog/bindings/document.lm2#L75534)

  **Форма вызова [`ncmpi_get_vara_longlong_all`](../../docs/core_catalog/bindings/document.lm2#L75534):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_vara_longlong_all(input_ncid input_varid input_start input_count input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:1517](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1517) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_bc595dc6a7f840d0).

- [`document\netcdf\ncmpi_get_vara_schar`](../../docs/core_catalog/bindings/document.lm2#L77759)

  **Форма вызова [`ncmpi_get_vara_schar`](../../docs/core_catalog/bindings/document.lm2#L77759):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_vara_schar(input_ncid input_varid input_start input_count input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:1479](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1479) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_d968d3be9309c0f6).

- [`document\netcdf\ncmpi_get_vara_schar_all`](../../docs/core_catalog/bindings/document.lm2#L77768)

  **Форма вызова [`ncmpi_get_vara_schar_all`](../../docs/core_catalog/bindings/document.lm2#L77768):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_vara_schar_all(input_ncid input_varid input_start input_count input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:1482](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1482) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_13636eeadf93770f).

- [`document\netcdf\ncmpi_get_vara_short`](../../docs/core_catalog/bindings/document.lm2#L73244)

  **Форма вызова [`ncmpi_get_vara_short`](../../docs/core_catalog/bindings/document.lm2#L73244):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_vara_short(input_ncid input_varid input_start input_count input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:1486](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1486) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_4ece339801443803).

- [`document\netcdf\ncmpi_get_vara_short_all`](../../docs/core_catalog/bindings/document.lm2#L73253)

  **Форма вызова [`ncmpi_get_vara_short_all`](../../docs/core_catalog/bindings/document.lm2#L73253):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_vara_short_all(input_ncid input_varid input_start input_count input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:1489](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1489) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_b6925bb7ce7b12eb).

- [`document\netcdf\ncmpi_get_vara_text`](../../docs/core_catalog/bindings/document.lm2#L75358)

  **Форма вызова [`ncmpi_get_vara_text`](../../docs/core_catalog/bindings/document.lm2#L75358):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_vara_text(input_ncid input_varid input_start input_count input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:1472](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1472) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_514974af164bef7e).

- [`document\netcdf\ncmpi_get_vara_text_all`](../../docs/core_catalog/bindings/document.lm2#L75367)

  **Форма вызова [`ncmpi_get_vara_text_all`](../../docs/core_catalog/bindings/document.lm2#L75367):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_vara_text_all(input_ncid input_varid input_start input_count input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:1475](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1475) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_6a0a6bee52b4b75e).

- [`document\netcdf\ncmpi_get_vara_uchar`](../../docs/core_catalog/bindings/document.lm2#L77732)

  **Форма вызова [`ncmpi_get_vara_uchar`](../../docs/core_catalog/bindings/document.lm2#L77732):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_vara_uchar(input_ncid input_varid input_start input_count input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:1559](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1559) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_9ddfe15675b350f9).

- [`document\netcdf\ncmpi_get_vara_uchar_all`](../../docs/core_catalog/bindings/document.lm2#L77741)

  **Форма вызова [`ncmpi_get_vara_uchar_all`](../../docs/core_catalog/bindings/document.lm2#L77741):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_vara_uchar_all(input_ncid input_varid input_start input_count input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:1562](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1562) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_eacf54748b257d77).

- [`document\netcdf\ncmpi_get_vara_uint`](../../docs/core_catalog/bindings/document.lm2#L76948)

  **Форма вызова [`ncmpi_get_vara_uint`](../../docs/core_catalog/bindings/document.lm2#L76948):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_vara_uint(input_ncid input_varid input_start input_count input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:1573](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1573) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_d8bfbc095dddf4ff).

- [`document\netcdf\ncmpi_get_vara_uint_all`](../../docs/core_catalog/bindings/document.lm2#L76957)

  **Форма вызова [`ncmpi_get_vara_uint_all`](../../docs/core_catalog/bindings/document.lm2#L76957):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_vara_uint_all(input_ncid input_varid input_start input_count input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:1576](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1576) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_84727e78fe6667ca).

- [`document\netcdf\ncmpi_get_vara_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L76999)

  **Форма вызова [`ncmpi_get_vara_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L76999):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_vara_ulonglong(input_ncid input_varid input_start input_count input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:1587](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1587) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_e8decd7c218fbd87).

- [`document\netcdf\ncmpi_get_vara_ulonglong_all`](../../docs/core_catalog/bindings/document.lm2#L77008)

  **Форма вызова [`ncmpi_get_vara_ulonglong_all`](../../docs/core_catalog/bindings/document.lm2#L77008):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_vara_ulonglong_all(input_ncid input_varid input_start input_count input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:1590](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1590) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_93f23c8a7ba9a489).

- [`document\netcdf\ncmpi_get_vara_ushort`](../../docs/core_catalog/bindings/document.lm2#L78585)

  **Форма вызова [`ncmpi_get_vara_ushort`](../../docs/core_catalog/bindings/document.lm2#L78585):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_vara_ushort(input_ncid input_varid input_start input_count input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:1566](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1566) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_d143d6ba33274d60).

- [`document\netcdf\ncmpi_get_vara_ushort_all`](../../docs/core_catalog/bindings/document.lm2#L78594)

  **Форма вызова [`ncmpi_get_vara_ushort_all`](../../docs/core_catalog/bindings/document.lm2#L78594):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_vara_ushort_all(input_ncid input_varid input_start input_count input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:1569](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1569) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_4eabf02c9483132b).

- [`document\netcdf\ncmpi_iget_vara`](../../docs/core_catalog/bindings/document.lm2#L75020)

  **Форма вызова [`ncmpi_iget_vara`](../../docs/core_catalog/bindings/document.lm2#L75020):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_vara(input_ncid input_varid input_start input_count input_ip input_bufcount input_buftype input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2702](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2702) · [var_getput.m4:376](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L376)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_839a6c7365955220).

- [`document\netcdf\ncmpi_iget_vara_double`](../../docs/core_catalog/bindings/document.lm2#L73604)

  **Форма вызова [`ncmpi_iget_vara_double`](../../docs/core_catalog/bindings/document.lm2#L73604):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_vara_double(input_ncid input_varid input_start input_count input_ip input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2727](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2727) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_9a4f78784c84e072).

- [`document\netcdf\ncmpi_iget_vara_float`](../../docs/core_catalog/bindings/document.lm2#L78115)

  **Форма вызова [`ncmpi_iget_vara_float`](../../docs/core_catalog/bindings/document.lm2#L78115):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_vara_float(input_ncid input_varid input_start input_count input_ip input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2723](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2723) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_9113d97fe95a49df).

- [`document\netcdf\ncmpi_iget_vara_int`](../../docs/core_catalog/bindings/document.lm2#L77687)

  **Форма вызова [`ncmpi_iget_vara_int`](../../docs/core_catalog/bindings/document.lm2#L77687):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_vara_int(input_ncid input_varid input_start input_count input_ip input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2719](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2719) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_38d295e069eaa462).

- [`document\netcdf\ncmpi_iget_vara_long`](../../docs/core_catalog/bindings/document.lm2#L73172)

  **Форма вызова [`ncmpi_iget_vara_long`](../../docs/core_catalog/bindings/document.lm2#L73172):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_vara_long(input_ncid input_varid input_start input_count input_ip input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2804](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2804) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_952eb52e838b3243).

- [`document\netcdf\ncmpi_iget_vara_longlong`](../../docs/core_catalog/bindings/document.lm2#L74847)

  **Форма вызова [`ncmpi_iget_vara_longlong`](../../docs/core_catalog/bindings/document.lm2#L74847):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_vara_longlong(input_ncid input_varid input_start input_count input_ip input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2731](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2731) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_107517a768862e07).

- [`document\netcdf\ncmpi_iget_vara_schar`](../../docs/core_catalog/bindings/document.lm2#L76861)

  **Форма вызова [`ncmpi_iget_vara_schar`](../../docs/core_catalog/bindings/document.lm2#L76861):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_vara_schar(input_ncid input_varid input_start input_count input_ip input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2707](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2707) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_32597bd295fafdcd).

- [`document\netcdf\ncmpi_iget_vara_short`](../../docs/core_catalog/bindings/document.lm2#L74867)

  **Форма вызова [`ncmpi_iget_vara_short`](../../docs/core_catalog/bindings/document.lm2#L74867):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_vara_short(input_ncid input_varid input_start input_count input_ip input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2715](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2715) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_a1e33e6fa311689d).

- [`document\netcdf\ncmpi_iget_vara_text`](../../docs/core_catalog/bindings/document.lm2#L76303)

  **Форма вызова [`ncmpi_iget_vara_text`](../../docs/core_catalog/bindings/document.lm2#L76303):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_vara_text(input_ncid input_varid input_start input_count input_ip input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2711](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2711) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_d65cf93e2e3054a3).

- [`document\netcdf\ncmpi_iget_vara_uchar`](../../docs/core_catalog/bindings/document.lm2#L76123)

  **Форма вызова [`ncmpi_iget_vara_uchar`](../../docs/core_catalog/bindings/document.lm2#L76123):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_vara_uchar(input_ncid input_varid input_start input_count input_ip input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2792](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2792) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_ea84a904bf7203b4).

- [`document\netcdf\ncmpi_iget_vara_uint`](../../docs/core_catalog/bindings/document.lm2#L75746)

  **Форма вызова [`ncmpi_iget_vara_uint`](../../docs/core_catalog/bindings/document.lm2#L75746):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_vara_uint(input_ncid input_varid input_start input_count input_ip input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2800](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2800) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_8624778209ec5750).

- [`document\netcdf\ncmpi_iget_vara_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L73909)

  **Форма вызова [`ncmpi_iget_vara_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L73909):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_vara_ulonglong(input_ncid input_varid input_start input_count input_ip input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2808](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2808) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_85fe0aa8a92bd10b).

- [`document\netcdf\ncmpi_iget_vara_ushort`](../../docs/core_catalog/bindings/document.lm2#L78534)

  **Форма вызова [`ncmpi_iget_vara_ushort`](../../docs/core_catalog/bindings/document.lm2#L78534):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_vara_ushort(input_ncid input_varid input_start input_count input_ip input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2796](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2796) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_6fa828e8a02cafa6).

### Блок с шагом по координатам

stride выбирает расстояние между соседними элементами по каждой оси файла.

| Аргументы | Назначение и использование |
| --- | --- |
| `ncid`, `varid` | Идентификатор файла/группы и, при работе с данными, переменной. Суффиксы in/out различают источник и назначение копирования. |
| `ip` | Назначение чтения: буфер одной переменной или массив буферов для нескольких переменных. Типизированный суффикс выбирает представление элементов в памяти. |
| `start`, `count`, `startp`, `countp` | Indexp/start выбирает начальные координаты от 0, count — число элементов по каждой оси. Varn использует num пар starts/counts, mget/mput — num переменных из varids. |
| `stride`, `stridep` | Stride задаёт шаг по координатам файла. Imap задаёт шаг между элементами по осям в памяти, в единицах элементов, а не байтов; массивы относятся к отдельным переменным. |
| `bufcount`, `buftype` | Обобщённый PnetCDF-интерфейс описывает память количеством и MPI datatype; filetype задаёт расположение данных в файле для vard. |

- [`document\netcdf\nc_get_vars`](../../docs/core_catalog/bindings/document.lm2#L67680)

  Чтение фрагментов array значений.

  **Форма вызова [`nc_get_vars`](../../docs/core_catalog/bindings/document.lm2#L67680):**

  ```lm2
  document\netcdf\netcdf\nc_get_vars(input_ncid input_varid input_startp input_countp input_stridep input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [netcdf.h:929](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L929) · [netcdf.h:931](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L931)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_e8141bdc3075ef89).

- [`document\netcdf\nc_get_vars_double`](../../docs/core_catalog/bindings/document.lm2#L69221)

  **Форма вызова [`nc_get_vars_double`](../../docs/core_catalog/bindings/document.lm2#L69221):**

  ```lm2
  document\netcdf\netcdf\nc_get_vars_double(input_ncid input_varid input_startp input_countp input_stridep input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [netcdf.h:1561](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1561) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_e4caa6fa01973266).

- [`document\netcdf\nc_get_vars_float`](../../docs/core_catalog/bindings/document.lm2#L68950)

  **Форма вызова [`nc_get_vars_float`](../../docs/core_catalog/bindings/document.lm2#L68950):**

  ```lm2
  document\netcdf\netcdf\nc_get_vars_float(input_ncid input_varid input_startp input_countp input_stridep input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [netcdf.h:1551](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1551) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_1845a114802777ea).

- [`document\netcdf\nc_get_vars_int`](../../docs/core_catalog/bindings/document.lm2#L68862)

  **Форма вызова [`nc_get_vars_int`](../../docs/core_catalog/bindings/document.lm2#L68862):**

  ```lm2
  document\netcdf\netcdf\nc_get_vars_int(input_ncid input_varid input_startp input_countp input_stridep input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [netcdf.h:1531](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1531) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_d19971c7e7214344).

- [`document\netcdf\nc_get_vars_long`](../../docs/core_catalog/bindings/document.lm2#L67921)

  **Форма вызова [`nc_get_vars_long`](../../docs/core_catalog/bindings/document.lm2#L67921):**

  ```lm2
  document\netcdf\netcdf\nc_get_vars_long(input_ncid input_varid input_startp input_countp input_stridep input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [netcdf.h:1541](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1541) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_c13c95162afa149c).

- [`document\netcdf\nc_get_vars_longlong`](../../docs/core_catalog/bindings/document.lm2#L69101)

  **Форма вызова [`nc_get_vars_longlong`](../../docs/core_catalog/bindings/document.lm2#L69101):**

  ```lm2
  document\netcdf\netcdf\nc_get_vars_longlong(input_ncid input_varid input_startp input_countp input_stridep input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [netcdf.h:1591](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1591) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_36a7308548d207f3).

- [`document\netcdf\nc_get_vars_schar`](../../docs/core_catalog/bindings/document.lm2#L68310)

  **Форма вызова [`nc_get_vars_schar`](../../docs/core_catalog/bindings/document.lm2#L68310):**

  ```lm2
  document\netcdf\netcdf\nc_get_vars_schar(input_ncid input_varid input_startp input_countp input_stridep input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [netcdf.h:1511](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1511) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_58d87e7f678ae7f5).

- [`document\netcdf\nc_get_vars_short`](../../docs/core_catalog/bindings/document.lm2#L67619)

  **Форма вызова [`nc_get_vars_short`](../../docs/core_catalog/bindings/document.lm2#L67619):**

  ```lm2
  document\netcdf\netcdf\nc_get_vars_short(input_ncid input_varid input_startp input_countp input_stridep input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [netcdf.h:1521](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1521) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_347db1c0a940bbd1).

- [`document\netcdf\nc_get_vars_string`](../../docs/core_catalog/bindings/document.lm2#L68054)

  **Форма вызова [`nc_get_vars_string`](../../docs/core_catalog/bindings/document.lm2#L68054):**

  ```lm2
  document\netcdf\netcdf\nc_get_vars_string(input_ncid input_varid input_startp input_countp input_stridep input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [netcdf.h:1611](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1611) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_04dde6303bfd1f60).

- [`document\netcdf\nc_get_vars_text`](../../docs/core_catalog/bindings/document.lm2#L67289)

  **Форма вызова [`nc_get_vars_text`](../../docs/core_catalog/bindings/document.lm2#L67289):**

  ```lm2
  document\netcdf\netcdf\nc_get_vars_text(input_ncid input_varid input_startp input_countp input_stridep input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [netcdf.h:1491](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1491) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_82968208d987a89c).

- [`document\netcdf\nc_get_vars_ubyte`](../../docs/core_catalog/bindings/document.lm2#L67844)

  **Форма вызова [`nc_get_vars_ubyte`](../../docs/core_catalog/bindings/document.lm2#L67844):**

  ```lm2
  document\netcdf\netcdf\nc_get_vars_ubyte(input_ncid input_varid input_startp input_countp input_stridep input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [netcdf.h:1925](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1925) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_c9a4fbb445eaa706).

- [`document\netcdf\nc_get_vars_uchar`](../../docs/core_catalog/bindings/document.lm2#L67854)

  **Форма вызова [`nc_get_vars_uchar`](../../docs/core_catalog/bindings/document.lm2#L67854):**

  ```lm2
  document\netcdf\netcdf\nc_get_vars_uchar(input_ncid input_varid input_startp input_countp input_stridep input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [netcdf.h:1501](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1501) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_88360c96f22d26c3).

- [`document\netcdf\nc_get_vars_uint`](../../docs/core_catalog/bindings/document.lm2#L67309)

  **Форма вызова [`nc_get_vars_uint`](../../docs/core_catalog/bindings/document.lm2#L67309):**

  ```lm2
  document\netcdf\netcdf\nc_get_vars_uint(input_ncid input_varid input_startp input_countp input_stridep input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [netcdf.h:1581](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1581) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_d7b6dd899aa1e69a).

- [`document\netcdf\nc_get_vars_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L67247)

  **Форма вызова [`nc_get_vars_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L67247):**

  ```lm2
  document\netcdf\netcdf\nc_get_vars_ulonglong(input_ncid input_varid input_startp input_countp input_stridep input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [netcdf.h:1601](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1601) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_fc05a12022fe9283).

- [`document\netcdf\nc_get_vars_ushort`](../../docs/core_catalog/bindings/document.lm2#L68600)

  **Форма вызова [`nc_get_vars_ushort`](../../docs/core_catalog/bindings/document.lm2#L68600):**

  ```lm2
  document\netcdf\netcdf\nc_get_vars_ushort(input_ncid input_varid input_startp input_countp input_stridep input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [netcdf.h:1571](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1571) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_8d4803545d2cb362).

- [`document\netcdf\ncmpi_get_vars`](../../docs/core_catalog/bindings/document.lm2#L73379)

  **Форма вызова [`ncmpi_get_vars`](../../docs/core_catalog/bindings/document.lm2#L73379):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_vars(input_ncid input_varid input_start input_count input_stride input_ip input_bufcount input_buftype)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:1672](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1672) · [var_getput.m4:376](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L376)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_037f8a0d1d9f0aac).

- [`document\netcdf\ncmpi_get_vars_all`](../../docs/core_catalog/bindings/document.lm2#L73391)

  **Форма вызова [`ncmpi_get_vars_all`](../../docs/core_catalog/bindings/document.lm2#L73391):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_vars_all(input_ncid input_varid input_start input_count input_stride input_ip input_bufcount input_buftype)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:1676](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1676) · [var_getput.m4:376](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L376)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_881e15e2b0ce21e9).

- [`document\netcdf\ncmpi_get_vars_double`](../../docs/core_catalog/bindings/document.lm2#L73273)

  **Форма вызова [`ncmpi_get_vars_double`](../../docs/core_catalog/bindings/document.lm2#L73273):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_vars_double(input_ncid input_varid input_start input_count input_stride input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:1718](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1718) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_fee0660f64bb0052).

- [`document\netcdf\ncmpi_get_vars_double_all`](../../docs/core_catalog/bindings/document.lm2#L73283)

  **Форма вызова [`ncmpi_get_vars_double_all`](../../docs/core_catalog/bindings/document.lm2#L73283):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_vars_double_all(input_ncid input_varid input_start input_count input_stride input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:1721](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1721) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_b13c9a3e40186bca).

- [`document\netcdf\ncmpi_get_vars_float`](../../docs/core_catalog/bindings/document.lm2#L77132)

  **Форма вызова [`ncmpi_get_vars_float`](../../docs/core_catalog/bindings/document.lm2#L77132):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_vars_float(input_ncid input_varid input_start input_count input_stride input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:1711](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1711) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_965ee5f2a159a299).

- [`document\netcdf\ncmpi_get_vars_float_all`](../../docs/core_catalog/bindings/document.lm2#L77142)

  **Форма вызова [`ncmpi_get_vars_float_all`](../../docs/core_catalog/bindings/document.lm2#L77142):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_vars_float_all(input_ncid input_varid input_start input_count input_stride input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:1714](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1714) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_8c0ca5f061e378d1).

- [`document\netcdf\ncmpi_get_vars_int`](../../docs/core_catalog/bindings/document.lm2#L78337)

  **Форма вызова [`ncmpi_get_vars_int`](../../docs/core_catalog/bindings/document.lm2#L78337):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_vars_int(input_ncid input_varid input_start input_count input_stride input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:1704](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1704) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_5ecd7a15cd428605).

- [`document\netcdf\ncmpi_get_vars_int_all`](../../docs/core_catalog/bindings/document.lm2#L78347)

  **Форма вызова [`ncmpi_get_vars_int_all`](../../docs/core_catalog/bindings/document.lm2#L78347):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_vars_int_all(input_ncid input_varid input_start input_count input_stride input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:1707](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1707) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_fb9307434fde394d).

- [`document\netcdf\ncmpi_get_vars_long`](../../docs/core_catalog/bindings/document.lm2#L76255)

  **Форма вызова [`ncmpi_get_vars_long`](../../docs/core_catalog/bindings/document.lm2#L76255):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_vars_long(input_ncid input_varid input_start input_count input_stride input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:1809](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1809) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_1b1ba5d33b09ffde).

- [`document\netcdf\ncmpi_get_vars_long_all`](../../docs/core_catalog/bindings/document.lm2#L76265)

  **Форма вызова [`ncmpi_get_vars_long_all`](../../docs/core_catalog/bindings/document.lm2#L76265):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_vars_long_all(input_ncid input_varid input_start input_count input_stride input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:1813](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1813) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_bd88e04ba3ca5dd6).

- [`document\netcdf\ncmpi_get_vars_longlong`](../../docs/core_catalog/bindings/document.lm2#L75227)

  **Форма вызова [`ncmpi_get_vars_longlong`](../../docs/core_catalog/bindings/document.lm2#L75227):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_vars_longlong(input_ncid input_varid input_start input_count input_stride input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:1725](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1725) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_47031b4f3fd8a3cf).

- [`document\netcdf\ncmpi_get_vars_longlong_all`](../../docs/core_catalog/bindings/document.lm2#L75237)

  **Форма вызова [`ncmpi_get_vars_longlong_all`](../../docs/core_catalog/bindings/document.lm2#L75237):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_vars_longlong_all(input_ncid input_varid input_start input_count input_stride input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:1729](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1729) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_eefc6c6172a33048).

- [`document\netcdf\ncmpi_get_vars_schar`](../../docs/core_catalog/bindings/document.lm2#L77252)

  **Форма вызова [`ncmpi_get_vars_schar`](../../docs/core_catalog/bindings/document.lm2#L77252):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_vars_schar(input_ncid input_varid input_start input_count input_stride input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:1681](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1681) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_65842e59410aade4).

- [`document\netcdf\ncmpi_get_vars_schar_all`](../../docs/core_catalog/bindings/document.lm2#L77262)

  **Форма вызова [`ncmpi_get_vars_schar_all`](../../docs/core_catalog/bindings/document.lm2#L77262):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_vars_schar_all(input_ncid input_varid input_start input_count input_stride input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:1685](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1685) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_ea73c0363e146589).

- [`document\netcdf\ncmpi_get_vars_short`](../../docs/core_catalog/bindings/document.lm2#L73462)

  **Форма вызова [`ncmpi_get_vars_short`](../../docs/core_catalog/bindings/document.lm2#L73462):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_vars_short(input_ncid input_varid input_start input_count input_stride input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:1697](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1697) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_91ef83b1f600dd30).

- [`document\netcdf\ncmpi_get_vars_short_all`](../../docs/core_catalog/bindings/document.lm2#L73472)

  **Форма вызова [`ncmpi_get_vars_short_all`](../../docs/core_catalog/bindings/document.lm2#L73472):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_vars_short_all(input_ncid input_varid input_start input_count input_stride input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:1700](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1700) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_f5b2f0aa8d67269e).

- [`document\netcdf\ncmpi_get_vars_text`](../../docs/core_catalog/bindings/document.lm2#L73519)

  **Форма вызова [`ncmpi_get_vars_text`](../../docs/core_catalog/bindings/document.lm2#L73519):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_vars_text(input_ncid input_varid input_start input_count input_stride input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:1690](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1690) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_6f4fbcaaeb81e0f0).

- [`document\netcdf\ncmpi_get_vars_text_all`](../../docs/core_catalog/bindings/document.lm2#L73529)

  **Форма вызова [`ncmpi_get_vars_text_all`](../../docs/core_catalog/bindings/document.lm2#L73529):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_vars_text_all(input_ncid input_varid input_start input_count input_stride input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:1693](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1693) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_c603d2b3dedce4be).

- [`document\netcdf\ncmpi_get_vars_uchar`](../../docs/core_catalog/bindings/document.lm2#L74618)

  **Форма вызова [`ncmpi_get_vars_uchar`](../../docs/core_catalog/bindings/document.lm2#L74618):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_vars_uchar(input_ncid input_varid input_start input_count input_stride input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:1782](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1782) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_95337bf8bfac4a2d).

- [`document\netcdf\ncmpi_get_vars_uchar_all`](../../docs/core_catalog/bindings/document.lm2#L74628)

  **Форма вызова [`ncmpi_get_vars_uchar_all`](../../docs/core_catalog/bindings/document.lm2#L74628):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_vars_uchar_all(input_ncid input_varid input_start input_count input_stride input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:1786](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1786) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_5b646d372a9729b4).

- [`document\netcdf\ncmpi_get_vars_uint`](../../docs/core_catalog/bindings/document.lm2#L73675)

  **Форма вызова [`ncmpi_get_vars_uint`](../../docs/core_catalog/bindings/document.lm2#L73675):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_vars_uint(input_ncid input_varid input_start input_count input_stride input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:1800](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1800) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_9473003d3de9b053).

- [`document\netcdf\ncmpi_get_vars_uint_all`](../../docs/core_catalog/bindings/document.lm2#L73685)

  **Форма вызова [`ncmpi_get_vars_uint_all`](../../docs/core_catalog/bindings/document.lm2#L73685):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_vars_uint_all(input_ncid input_varid input_start input_count input_stride input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:1804](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1804) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_80bfee7484ae6971).

- [`document\netcdf\ncmpi_get_vars_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L78009)

  **Форма вызова [`ncmpi_get_vars_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L78009):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_vars_ulonglong(input_ncid input_varid input_start input_count input_stride input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:1818](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1818) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_015f1803f76c661e).

- [`document\netcdf\ncmpi_get_vars_ulonglong_all`](../../docs/core_catalog/bindings/document.lm2#L78019)

  **Форма вызова [`ncmpi_get_vars_ulonglong_all`](../../docs/core_catalog/bindings/document.lm2#L78019):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_vars_ulonglong_all(input_ncid input_varid input_start input_count input_stride input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:1822](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1822) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_b2da4cfcd6c6adf1).

- [`document\netcdf\ncmpi_get_vars_ushort`](../../docs/core_catalog/bindings/document.lm2#L77195)

  **Форма вызова [`ncmpi_get_vars_ushort`](../../docs/core_catalog/bindings/document.lm2#L77195):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_vars_ushort(input_ncid input_varid input_start input_count input_stride input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:1791](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1791) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_0fd8a79ac5d8e9a0).

- [`document\netcdf\ncmpi_get_vars_ushort_all`](../../docs/core_catalog/bindings/document.lm2#L77205)

  **Форма вызова [`ncmpi_get_vars_ushort_all`](../../docs/core_catalog/bindings/document.lm2#L77205):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_vars_ushort_all(input_ncid input_varid input_start input_count input_stride input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:1795](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1795) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_20af33bff8f98ac3).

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

- [`document\netcdf\NC_NOTNC3_get_varm`](../../docs/core_catalog/bindings/document.lm2#L68822)

  Эти function предназначены для уровней диспетчеризации, которые не хотят реализовывать устаревшие function varm. Они возвращают NC_ENOTNC3.

  **Результат:** ::NC_ENOTNC3 Не является файлом классического format netCDF.

  **Форма вызова [`NC_NOTNC3_get_varm`](../../docs/core_catalog/bindings/document.lm2#L68822):**

  ```lm2
  document\netcdf\netcdf\NC_NOTNC3_get_varm(input_ncid input_varid input_start input_edges input_stride input_imapp input_value0 input_memtype)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [dnotnc3.c:12](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dnotnc3.c#L12) · [netcdf_dispatch.h.in:240](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L240)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_89dd6b64e108e650).

- [`document\netcdf\nc_get_varm`](../../docs/core_catalog/bindings/document.lm2#L67762)

  Чтение сопоставленных фрагментов array значений.

  **Форма вызова [`nc_get_varm`](../../docs/core_catalog/bindings/document.lm2#L67762):**

  ```lm2
  document\netcdf\netcdf\nc_get_varm(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [netcdf.h:941](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L941) · [netcdf.h:943](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L943)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_4458c297146ec4d4).

- [`document\netcdf\nc_get_varm_double`](../../docs/core_catalog/bindings/document.lm2#L68682)

  **Форма вызова [`nc_get_varm_double`](../../docs/core_catalog/bindings/document.lm2#L68682):**

  ```lm2
  document\netcdf\netcdf\nc_get_varm_double(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [netcdf.h:1694](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1694) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_65eca8f57e721b99).

- [`document\netcdf\nc_get_varm_float`](../../docs/core_catalog/bindings/document.lm2#L67366)

  **Форма вызова [`nc_get_varm_float`](../../docs/core_catalog/bindings/document.lm2#L67366):**

  ```lm2
  document\netcdf\netcdf\nc_get_varm_float(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [netcdf.h:1684](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1684) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_cb3fb1868cd5bc30).

- [`document\netcdf\nc_get_varm_int`](../../docs/core_catalog/bindings/document.lm2#L67580)

  **Форма вызова [`nc_get_varm_int`](../../docs/core_catalog/bindings/document.lm2#L67580):**

  ```lm2
  document\netcdf\netcdf\nc_get_varm_int(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [netcdf.h:1664](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1664) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_6bd5b192cf92721f).

- [`document\netcdf\nc_get_varm_long`](../../docs/core_catalog/bindings/document.lm2#L68972)

  **Форма вызова [`nc_get_varm_long`](../../docs/core_catalog/bindings/document.lm2#L68972):**

  ```lm2
  document\netcdf\netcdf\nc_get_varm_long(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [netcdf.h:1674](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1674) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_067c28d5a699a2f3).

- [`document\netcdf\nc_get_varm_longlong`](../../docs/core_catalog/bindings/document.lm2#L68622)

  **Форма вызова [`nc_get_varm_longlong`](../../docs/core_catalog/bindings/document.lm2#L68622):**

  ```lm2
  document\netcdf\netcdf\nc_get_varm_longlong(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [netcdf.h:1724](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1724) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_9378fae2c103d6ae).

- [`document\netcdf\nc_get_varm_schar`](../../docs/core_catalog/bindings/document.lm2#L68660)

  **Форма вызова [`nc_get_varm_schar`](../../docs/core_catalog/bindings/document.lm2#L68660):**

  ```lm2
  document\netcdf\netcdf\nc_get_varm_schar(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [netcdf.h:1644](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1644) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_5ece48cf4cf9cdd5).

- [`document\netcdf\nc_get_varm_short`](../../docs/core_catalog/bindings/document.lm2#L68777)

  **Форма вызова [`nc_get_varm_short`](../../docs/core_catalog/bindings/document.lm2#L68777):**

  ```lm2
  document\netcdf\netcdf\nc_get_varm_short(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [netcdf.h:1654](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1654) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_15a4540577edb28e).

- [`document\netcdf\nc_get_varm_string`](../../docs/core_catalog/bindings/document.lm2#L69333)

  **Форма вызова [`nc_get_varm_string`](../../docs/core_catalog/bindings/document.lm2#L69333):**

  ```lm2
  document\netcdf\netcdf\nc_get_varm_string(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [netcdf.h:1744](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1744) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_599fe5c498abfbc8).

- [`document\netcdf\nc_get_varm_text`](../../docs/core_catalog/bindings/document.lm2#L67388)

  **Форма вызова [`nc_get_varm_text`](../../docs/core_catalog/bindings/document.lm2#L67388):**

  ```lm2
  document\netcdf\netcdf\nc_get_varm_text(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [netcdf.h:1624](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1624) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_107aaa0b2bced2db).

- [`document\netcdf\nc_get_varm_ubyte`](../../docs/core_catalog/bindings/document.lm2#L69032)

  **Форма вызова [`nc_get_varm_ubyte`](../../docs/core_catalog/bindings/document.lm2#L69032):**

  ```lm2
  document\netcdf\netcdf\nc_get_varm_ubyte(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [netcdf.h:1933](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1933) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_77df858f1fe6fa2a).

- [`document\netcdf\nc_get_varm_uchar`](../../docs/core_catalog/bindings/document.lm2#L69043)

  **Форма вызова [`nc_get_varm_uchar`](../../docs/core_catalog/bindings/document.lm2#L69043):**

  ```lm2
  document\netcdf\netcdf\nc_get_varm_uchar(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [netcdf.h:1634](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1634) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_06d98ccb64ba8278).

- [`document\netcdf\nc_get_varm_uint`](../../docs/core_catalog/bindings/document.lm2#L67659)

  **Форма вызова [`nc_get_varm_uint`](../../docs/core_catalog/bindings/document.lm2#L67659):**

  ```lm2
  document\netcdf\netcdf\nc_get_varm_uint(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [netcdf.h:1714](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1714) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_327b279bf2da909e).

- [`document\netcdf\nc_get_varm_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L68016)

  **Форма вызова [`nc_get_varm_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L68016):**

  ```lm2
  document\netcdf\netcdf\nc_get_varm_ulonglong(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [netcdf.h:1734](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1734) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_4ff5f4fe763c0a75).

- [`document\netcdf\nc_get_varm_ushort`](../../docs/core_catalog/bindings/document.lm2#L67824)

  **Форма вызова [`nc_get_varm_ushort`](../../docs/core_catalog/bindings/document.lm2#L67824):**

  ```lm2
  document\netcdf\netcdf\nc_get_varm_ushort(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [netcdf.h:1704](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1704) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_b975e91eb6f251a3).

- [`document\netcdf\ncmpi_get_varm`](../../docs/core_catalog/bindings/document.lm2#L74161)

  **Форма вызова [`ncmpi_get_varm`](../../docs/core_catalog/bindings/document.lm2#L74161):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_varm(input_ncid input_varid input_start input_count input_stride input_imap input_ip input_bufcount input_buftype)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:1907](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1907) · [var_getput.m4:376](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L376)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_0cde8682920ca1da).

- [`document\netcdf\ncmpi_get_varm_all`](../../docs/core_catalog/bindings/document.lm2#L74174)

  **Форма вызова [`ncmpi_get_varm_all`](../../docs/core_catalog/bindings/document.lm2#L74174):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_varm_all(input_ncid input_varid input_start input_count input_stride input_imap input_ip input_bufcount input_buftype)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:1912](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1912) · [var_getput.m4:376](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L376)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_229786e3f0b33916).

- [`document\netcdf\ncmpi_get_varm_double`](../../docs/core_catalog/bindings/document.lm2#L76424)

  **Форма вызова [`ncmpi_get_varm_double`](../../docs/core_catalog/bindings/document.lm2#L76424):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_varm_double(input_ncid input_varid input_start input_count input_stride input_imap input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:1963](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1963) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_7f8dbd418d48ec2e).

- [`document\netcdf\ncmpi_get_varm_double_all`](../../docs/core_catalog/bindings/document.lm2#L76435)

  **Форма вызова [`ncmpi_get_varm_double_all`](../../docs/core_catalog/bindings/document.lm2#L76435):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_varm_double_all(input_ncid input_varid input_start input_count input_stride input_imap input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:1967](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1967) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_9ebdc7e6c9d1d746).

- [`document\netcdf\ncmpi_get_varm_float`](../../docs/core_catalog/bindings/document.lm2#L75946)

  **Форма вызова [`ncmpi_get_varm_float`](../../docs/core_catalog/bindings/document.lm2#L75946):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_varm_float(input_ncid input_varid input_start input_count input_stride input_imap input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:1954](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1954) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_f3682410e2c32654).

- [`document\netcdf\ncmpi_get_varm_float_all`](../../docs/core_catalog/bindings/document.lm2#L75957)

  **Форма вызова [`ncmpi_get_varm_float_all`](../../docs/core_catalog/bindings/document.lm2#L75957):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_varm_float_all(input_ncid input_varid input_start input_count input_stride input_imap input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:1958](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1958) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_8627485bb4fe2912).

- [`document\netcdf\ncmpi_get_varm_int`](../../docs/core_catalog/bindings/document.lm2#L76736)

  **Форма вызова [`ncmpi_get_varm_int`](../../docs/core_catalog/bindings/document.lm2#L76736):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_varm_int(input_ncid input_varid input_start input_count input_stride input_imap input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:1945](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1945) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_21569cd3ff506e8e).

- [`document\netcdf\ncmpi_get_varm_int_all`](../../docs/core_catalog/bindings/document.lm2#L76747)

  **Форма вызова [`ncmpi_get_varm_int_all`](../../docs/core_catalog/bindings/document.lm2#L76747):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_varm_int_all(input_ncid input_varid input_start input_count input_stride input_imap input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:1949](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1949) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_c22c264d39230c9c).

- [`document\netcdf\ncmpi_get_varm_long`](../../docs/core_catalog/bindings/document.lm2#L76612)

  **Форма вызова [`ncmpi_get_varm_long`](../../docs/core_catalog/bindings/document.lm2#L76612):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_varm_long(input_ncid input_varid input_start input_count input_stride input_imap input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2056](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2056) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_a9f826adc656f609).

- [`document\netcdf\ncmpi_get_varm_long_all`](../../docs/core_catalog/bindings/document.lm2#L76623)

  **Форма вызова [`ncmpi_get_varm_long_all`](../../docs/core_catalog/bindings/document.lm2#L76623):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_varm_long_all(input_ncid input_varid input_start input_count input_stride input_imap input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2060](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2060) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_4f15d5a21f041c99).

- [`document\netcdf\ncmpi_get_varm_longlong`](../../docs/core_catalog/bindings/document.lm2#L75259)

  **Форма вызова [`ncmpi_get_varm_longlong`](../../docs/core_catalog/bindings/document.lm2#L75259):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_varm_longlong(input_ncid input_varid input_start input_count input_stride input_imap input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:1972](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1972) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_7f449cbe917dd419).

- [`document\netcdf\ncmpi_get_varm_longlong_all`](../../docs/core_catalog/bindings/document.lm2#L75270)

  **Форма вызова [`ncmpi_get_varm_longlong_all`](../../docs/core_catalog/bindings/document.lm2#L75270):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_varm_longlong_all(input_ncid input_varid input_start input_count input_stride input_imap input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:1976](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1976) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_3dec4efe11f8c513).

- [`document\netcdf\ncmpi_get_varm_schar`](../../docs/core_catalog/bindings/document.lm2#L75139)

  **Форма вызова [`ncmpi_get_varm_schar`](../../docs/core_catalog/bindings/document.lm2#L75139):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_varm_schar(input_ncid input_varid input_start input_count input_stride input_imap input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:1918](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1918) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_afe4a04890a1268d).

- [`document\netcdf\ncmpi_get_varm_schar_all`](../../docs/core_catalog/bindings/document.lm2#L75150)

  **Форма вызова [`ncmpi_get_varm_schar_all`](../../docs/core_catalog/bindings/document.lm2#L75150):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_varm_schar_all(input_ncid input_varid input_start input_count input_stride input_imap input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:1922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1922) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_c1bd9f8f7a242143).

- [`document\netcdf\ncmpi_get_varm_short`](../../docs/core_catalog/bindings/document.lm2#L74124)

  **Форма вызова [`ncmpi_get_varm_short`](../../docs/core_catalog/bindings/document.lm2#L74124):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_varm_short(input_ncid input_varid input_start input_count input_stride input_imap input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:1936](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1936) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_c6a888f0b39545e4).

- [`document\netcdf\ncmpi_get_varm_short_all`](../../docs/core_catalog/bindings/document.lm2#L74135)

  **Форма вызова [`ncmpi_get_varm_short_all`](../../docs/core_catalog/bindings/document.lm2#L74135):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_varm_short_all(input_ncid input_varid input_start input_count input_stride input_imap input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:1940](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1940) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_ed42121a5081819e).

- [`document\netcdf\ncmpi_get_varm_text`](../../docs/core_catalog/bindings/document.lm2#L76325)

  **Форма вызова [`ncmpi_get_varm_text`](../../docs/core_catalog/bindings/document.lm2#L76325):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_varm_text(input_ncid input_varid input_start input_count input_stride input_imap input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:1927](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1927) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_bb209dcabfd79dfa).

- [`document\netcdf\ncmpi_get_varm_text_all`](../../docs/core_catalog/bindings/document.lm2#L76336)

  **Форма вызова [`ncmpi_get_varm_text_all`](../../docs/core_catalog/bindings/document.lm2#L76336):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_varm_text_all(input_ncid input_varid input_start input_count input_stride input_imap input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:1931](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1931) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_255bbcce4a607080).

- [`document\netcdf\ncmpi_get_varm_uchar`](../../docs/core_catalog/bindings/document.lm2#L78556)

  **Форма вызова [`ncmpi_get_varm_uchar`](../../docs/core_catalog/bindings/document.lm2#L78556):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_varm_uchar(input_ncid input_varid input_start input_count input_stride input_imap input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2029](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2029) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_dcc8833bce5b585c).

- [`document\netcdf\ncmpi_get_varm_uchar_all`](../../docs/core_catalog/bindings/document.lm2#L78567)

  **Форма вызова [`ncmpi_get_varm_uchar_all`](../../docs/core_catalog/bindings/document.lm2#L78567):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_varm_uchar_all(input_ncid input_varid input_start input_count input_stride input_imap input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2033](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2033) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_13d9a1a77a9f0f13).

- [`document\netcdf\ncmpi_get_varm_uint`](../../docs/core_catalog/bindings/document.lm2#L74196)

  **Форма вызова [`ncmpi_get_varm_uint`](../../docs/core_catalog/bindings/document.lm2#L74196):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_varm_uint(input_ncid input_varid input_start input_count input_stride input_imap input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2047](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2047) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_81012e68d6eefc0f).

- [`document\netcdf\ncmpi_get_varm_uint_all`](../../docs/core_catalog/bindings/document.lm2#L74207)

  **Форма вызова [`ncmpi_get_varm_uint_all`](../../docs/core_catalog/bindings/document.lm2#L74207):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_varm_uint_all(input_ncid input_varid input_start input_count input_stride input_imap input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2051](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2051) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_47878b0577c41881).

- [`document\netcdf\ncmpi_get_varm_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L76883)

  **Форма вызова [`ncmpi_get_varm_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L76883):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_varm_ulonglong(input_ncid input_varid input_start input_count input_stride input_imap input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2065](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2065) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_7fcaa3d61445c127).

- [`document\netcdf\ncmpi_get_varm_ulonglong_all`](../../docs/core_catalog/bindings/document.lm2#L76894)

  **Форма вызова [`ncmpi_get_varm_ulonglong_all`](../../docs/core_catalog/bindings/document.lm2#L76894):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_varm_ulonglong_all(input_ncid input_varid input_start input_count input_stride input_imap input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2069](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2069) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_2e05f7943cfff3c9).

- [`document\netcdf\ncmpi_get_varm_ushort`](../../docs/core_catalog/bindings/document.lm2#L77369)

  **Форма вызова [`ncmpi_get_varm_ushort`](../../docs/core_catalog/bindings/document.lm2#L77369):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_varm_ushort(input_ncid input_varid input_start input_count input_stride input_imap input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2038](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2038) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_c15aee46846c74b6).

- [`document\netcdf\ncmpi_get_varm_ushort_all`](../../docs/core_catalog/bindings/document.lm2#L77380)

  **Форма вызова [`ncmpi_get_varm_ushort_all`](../../docs/core_catalog/bindings/document.lm2#L77380):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_varm_ushort_all(input_ncid input_varid input_start input_count input_stride input_imap input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2042](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2042) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_835e41d89a2d35f5).

- [`document\netcdf\ncmpi_iget_varm`](../../docs/core_catalog/bindings/document.lm2#L78496)

  **Форма вызова [`ncmpi_iget_varm`](../../docs/core_catalog/bindings/document.lm2#L78496):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_varm(input_ncid input_varid input_start input_count input_stride input_imap input_ip input_bufcount input_buftype input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:3087](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3087) · [var_getput.m4:376](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L376)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_e88fdc92097d865e).

- [`document\netcdf\ncmpi_iget_varm_double`](../../docs/core_catalog/bindings/document.lm2#L74069)

  **Форма вызова [`ncmpi_iget_varm_double`](../../docs/core_catalog/bindings/document.lm2#L74069):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_varm_double(input_ncid input_varid input_start input_count input_stride input_imap input_ip input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:3118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3118) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_cb107943dc96f2e3).

- [`document\netcdf\ncmpi_iget_varm_float`](../../docs/core_catalog/bindings/document.lm2#L78803)

  **Форма вызова [`ncmpi_iget_varm_float`](../../docs/core_catalog/bindings/document.lm2#L78803):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_varm_float(input_ncid input_varid input_start input_count input_stride input_imap input_ip input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:3113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3113) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_ca0ae2e30040a689).

- [`document\netcdf\ncmpi_iget_varm_int`](../../docs/core_catalog/bindings/document.lm2#L73226)

  **Форма вызова [`ncmpi_iget_varm_int`](../../docs/core_catalog/bindings/document.lm2#L73226):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_varm_int(input_ncid input_varid input_start input_count input_stride input_imap input_ip input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:3108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3108) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_f081d1e18134523a).

- [`document\netcdf\ncmpi_iget_varm_long`](../../docs/core_catalog/bindings/document.lm2#L76981)

  **Форма вызова [`ncmpi_iget_varm_long`](../../docs/core_catalog/bindings/document.lm2#L76981):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_varm_long(input_ncid input_varid input_start input_count input_stride input_imap input_ip input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:3213](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3213) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_b1e75104c1bb4e9e).

- [`document\netcdf\ncmpi_iget_varm_longlong`](../../docs/core_catalog/bindings/document.lm2#L75451)

  **Форма вызова [`ncmpi_iget_varm_longlong`](../../docs/core_catalog/bindings/document.lm2#L75451):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_varm_longlong(input_ncid input_varid input_start input_count input_stride input_imap input_ip input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:3123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3123) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_ef5ee847a2a12429).

- [`document\netcdf\ncmpi_iget_varm_schar`](../../docs/core_catalog/bindings/document.lm2#L78193)

  **Форма вызова [`ncmpi_iget_varm_schar`](../../docs/core_catalog/bindings/document.lm2#L78193):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_varm_schar(input_ncid input_varid input_start input_count input_stride input_imap input_ip input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:3093](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3093) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_3ed3149c40b6c7c4).

- [`document\netcdf\ncmpi_iget_varm_short`](../../docs/core_catalog/bindings/document.lm2#L73655)

  **Форма вызова [`ncmpi_iget_varm_short`](../../docs/core_catalog/bindings/document.lm2#L73655):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_varm_short(input_ncid input_varid input_start input_count input_stride input_imap input_ip input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:3103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3103) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_7fbaff516abb32d7).

- [`document\netcdf\ncmpi_iget_varm_text`](../../docs/core_catalog/bindings/document.lm2#L76789)

  **Форма вызова [`ncmpi_iget_varm_text`](../../docs/core_catalog/bindings/document.lm2#L76789):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_varm_text(input_ncid input_varid input_start input_count input_stride input_imap input_ip input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:3098](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3098) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_b7bc9df631c1271b).

- [`document\netcdf\ncmpi_iget_varm_uchar`](../../docs/core_catalog/bindings/document.lm2#L78169)

  **Форма вызова [`ncmpi_iget_varm_uchar`](../../docs/core_catalog/bindings/document.lm2#L78169):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_varm_uchar(input_ncid input_varid input_start input_count input_stride input_imap input_ip input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:3198](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3198) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_0c07a77093440a04).

- [`document\netcdf\ncmpi_iget_varm_uint`](../../docs/core_catalog/bindings/document.lm2#L75066)

  **Форма вызова [`ncmpi_iget_varm_uint`](../../docs/core_catalog/bindings/document.lm2#L75066):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_varm_uint(input_ncid input_varid input_start input_count input_stride input_imap input_ip input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:3208](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3208) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_80840096d7302afa).

- [`document\netcdf\ncmpi_iget_varm_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L77404)

  **Форма вызова [`ncmpi_iget_varm_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L77404):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_varm_ulonglong(input_ncid input_varid input_start input_count input_stride input_imap input_ip input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:3218](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3218) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_b00e63d9df45c2c7).

- [`document\netcdf\ncmpi_iget_varm_ushort`](../../docs/core_catalog/bindings/document.lm2#L75318)

  **Форма вызова [`ncmpi_iget_varm_ushort`](../../docs/core_catalog/bindings/document.lm2#L75318):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_varm_ushort(input_ncid input_varid input_start input_count input_stride input_imap input_ip input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:3203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3203) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_3149ab4e5be47dd1).

### Вся переменная

Варианты с _all в PnetCDF являются коллективными; iget/iput возвращают запрос для последующего завершения.

| Аргументы | Назначение и использование |
| --- | --- |
| `ncid`, `varid` | Идентификатор файла/группы и, при работе с данными, переменной. Суффиксы in/out различают источник и назначение копирования. |
| `ip` | Назначение чтения: буфер одной переменной или массив буферов для нескольких переменных. Типизированный суффикс выбирает представление элементов в памяти. |
| `bufcount`, `buftype` | Обобщённый PnetCDF-интерфейс описывает память количеством и MPI datatype; filetype задаёт расположение данных в файле для vard. |
| `req` | Получает идентификатор неблокирующего запроса. Его передают wait/wait_all; используемый запросом буфер сохраняют до завершения. |

- [`document\netcdf\NC_NOTNC4_get_var_chunk_cache`](../../docs/core_catalog/bindings/document.lm2#L70428)

  Не реализовано для таблицы отправки.

  **Результат:** ::NC_ENOTNC4 Не реализовано для таблицы отправки.

  **Форма вызова [`NC_NOTNC4_get_var_chunk_cache`](../../docs/core_catalog/bindings/document.lm2#L70428):**

  ```lm2
  document\netcdf\netcdf\NC_NOTNC4_get_var_chunk_cache(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [dnotnc4.c:461](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dnotnc4.c#L461) · [netcdf_dispatch.h.in:219](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L219)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_dd43b7680f3ed37a).

- [`document\netcdf\nc_get_var`](../../docs/core_catalog/bindings/document.lm2#L69743)

  Прочитать всю переменную любого type.

  **Форма вызова [`nc_get_var`](../../docs/core_catalog/bindings/document.lm2#L69743):**

  ```lm2
  document\netcdf\netcdf\nc_get_var(input_ncid input_varid input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [netcdf.h:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L900) · [netcdf.h:902](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L902)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_80ad593fed319566).

- [`document\netcdf\nc_get_var_chunk_cache`](../../docs/core_catalog/bindings/document.lm2#L70453)

  Получите размер cache для каждой переменной, нелемы и политику вытеснения.

  **Результат:** ::NC_NOERR Нет ошибок.
  ::NC_EBADID Неверный NCID.
  ::NC_ENOTVAR Недопустимая переменная ID.
  ::NC_ESTRICTNC3 Попытка операции netcdf-4 со строгим файлом nc3 netcdf-4.
  ::NC_EINVAL Неверный ввод

  **Форма вызова [`nc_get_var_chunk_cache`](../../docs/core_catalog/bindings/document.lm2#L70453):**

  ```lm2
  document\netcdf\netcdf\nc_get_var_chunk_cache(input_ncid input_varid input_sizep input_nelemsp input_preemptionp)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [dvar.c:1408](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvar.c#L1408) · [netcdf.h:1043](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1043)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_0cfa80e658569fcf).

- [`document\netcdf\nc_get_var_double`](../../docs/core_catalog/bindings/document.lm2#L69999)

  **Форма вызова [`nc_get_var_double`](../../docs/core_catalog/bindings/document.lm2#L69999):**

  ```lm2
  document\netcdf\netcdf\nc_get_var_double(input_ncid input_varid input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [netcdf.h:1797](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1797) · [dvarget.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L117)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_5bfe1173aa04125f).

- [`document\netcdf\nc_get_var_float`](../../docs/core_catalog/bindings/document.lm2#L70013)

  **Форма вызова [`nc_get_var_float`](../../docs/core_catalog/bindings/document.lm2#L70013):**

  ```lm2
  document\netcdf\netcdf\nc_get_var_float(input_ncid input_varid input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [netcdf.h:1791](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1791) · [dvarget.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L117)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_e499176b4a2eccae).

- [`document\netcdf\nc_get_var_int`](../../docs/core_catalog/bindings/document.lm2#L70108)

  **Форма вызова [`nc_get_var_int`](../../docs/core_catalog/bindings/document.lm2#L70108):**

  ```lm2
  document\netcdf\netcdf\nc_get_var_int(input_ncid input_varid input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [netcdf.h:1779](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1779) · [dvarget.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L117)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_fc94b88ea2f4b979).

- [`document\netcdf\nc_get_var_long`](../../docs/core_catalog/bindings/document.lm2#L69828)

  **Форма вызова [`nc_get_var_long`](../../docs/core_catalog/bindings/document.lm2#L69828):**

  ```lm2
  document\netcdf\netcdf\nc_get_var_long(input_ncid input_varid input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [netcdf.h:1785](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1785) · [dvarget.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L117)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_47bb6c12512e554c).

- [`document\netcdf\nc_get_var_longlong`](../../docs/core_catalog/bindings/document.lm2#L65852)

  **Форма вызова [`nc_get_var_longlong`](../../docs/core_catalog/bindings/document.lm2#L65852):**

  ```lm2
  document\netcdf\netcdf\nc_get_var_longlong(input_ncid input_varid input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [netcdf.h:1815](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1815) · [dvarget.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L117)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_7a1a4eb4141ecbd2).

- [`document\netcdf\nc_get_var_schar`](../../docs/core_catalog/bindings/document.lm2#L69518)

  **Форма вызова [`nc_get_var_schar`](../../docs/core_catalog/bindings/document.lm2#L69518):**

  ```lm2
  document\netcdf\netcdf\nc_get_var_schar(input_ncid input_varid input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [netcdf.h:1767](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1767) · [dvarget.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L117)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_5358a5d57f6227b7).

- [`document\netcdf\nc_get_var_short`](../../docs/core_catalog/bindings/document.lm2#L69859)

  **Форма вызова [`nc_get_var_short`](../../docs/core_catalog/bindings/document.lm2#L69859):**

  ```lm2
  document\netcdf\netcdf\nc_get_var_short(input_ncid input_varid input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [netcdf.h:1773](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1773) · [dvarget.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L117)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_698b1a72ff375499).

- [`document\netcdf\nc_get_var_string`](../../docs/core_catalog/bindings/document.lm2#L70336)

  **Форма вызова [`nc_get_var_string`](../../docs/core_catalog/bindings/document.lm2#L70336):**

  ```lm2
  document\netcdf\netcdf\nc_get_var_string(input_ncid input_varid input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [netcdf.h:1827](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1827) · [dvarget.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L117)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_4c13b5150ed48b72).

- [`document\netcdf\nc_get_var_text`](../../docs/core_catalog/bindings/document.lm2#L69892)

  **Форма вызова [`nc_get_var_text`](../../docs/core_catalog/bindings/document.lm2#L69892):**

  ```lm2
  document\netcdf\netcdf\nc_get_var_text(input_ncid input_varid input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [netcdf.h:1755](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1755) · [dvarget.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L117)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_0a8e1f39cd7602d7).

- [`document\netcdf\nc_get_var_ubyte`](../../docs/core_catalog/bindings/document.lm2#L69532)

  **Форма вызова [`nc_get_var_ubyte`](../../docs/core_catalog/bindings/document.lm2#L69532):**

  ```lm2
  document\netcdf\netcdf\nc_get_var_ubyte(input_ncid input_varid input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [netcdf.h:1940](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1940) · [dvarget.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L117)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_2f8327af9bbf754a).

- [`document\netcdf\nc_get_var_uchar`](../../docs/core_catalog/bindings/document.lm2#L69539)

  **Форма вызова [`nc_get_var_uchar`](../../docs/core_catalog/bindings/document.lm2#L69539):**

  ```lm2
  document\netcdf\netcdf\nc_get_var_uchar(input_ncid input_varid input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [netcdf.h:1761](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1761) · [dvarget.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L117)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_38f54e2d765bda83).

- [`document\netcdf\nc_get_var_uint`](../../docs/core_catalog/bindings/document.lm2#L69553)

  **Форма вызова [`nc_get_var_uint`](../../docs/core_catalog/bindings/document.lm2#L69553):**

  ```lm2
  document\netcdf\netcdf\nc_get_var_uint(input_ncid input_varid input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [netcdf.h:1809](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1809) · [dvarget.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L117)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_e1a0c46b2b335657).

- [`document\netcdf\nc_get_var_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L69591)

  **Форма вызова [`nc_get_var_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L69591):**

  ```lm2
  document\netcdf\netcdf\nc_get_var_ulonglong(input_ncid input_varid input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [netcdf.h:1821](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1821) · [dvarget.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L117)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_fa0821a90e7e11fd).

- [`document\netcdf\nc_get_var_ushort`](../../docs/core_catalog/bindings/document.lm2#L69605)

  **Форма вызова [`nc_get_var_ushort`](../../docs/core_catalog/bindings/document.lm2#L69605):**

  ```lm2
  document\netcdf\netcdf\nc_get_var_ushort(input_ncid input_varid input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [netcdf.h:1803](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1803) · [dvarget.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L117)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_4e49869f7a046fd9).

- [`document\netcdf\ncmpi_get_var`](../../docs/core_catalog/bindings/document.lm2#L81816)

  **Форма вызова [`ncmpi_get_var`](../../docs/core_catalog/bindings/document.lm2#L81816):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_var(input_ncid input_varid input_ip input_bufcount input_buftype)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:1304](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1304) · [var_getput.m4:376](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L376)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_417778e22e681813).

- [`document\netcdf\ncmpi_get_var_all`](../../docs/core_catalog/bindings/document.lm2#L81825)

  **Форма вызова [`ncmpi_get_var_all`](../../docs/core_catalog/bindings/document.lm2#L81825):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_var_all(input_ncid input_varid input_ip input_bufcount input_buftype)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:1307](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1307) · [var_getput.m4:376](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L376)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_bcacf15c72dde8a7).

- [`document\netcdf\ncmpi_get_var_double`](../../docs/core_catalog/bindings/document.lm2#L82076)

  **Форма вызова [`ncmpi_get_var_double`](../../docs/core_catalog/bindings/document.lm2#L82076):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_var_double(input_ncid input_varid input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:1336](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1336) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_64774a8bcf6c90c2).

- [`document\netcdf\ncmpi_get_var_double_all`](../../docs/core_catalog/bindings/document.lm2#L82083)

  **Форма вызова [`ncmpi_get_var_double_all`](../../docs/core_catalog/bindings/document.lm2#L82083):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_var_double_all(input_ncid input_varid input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:1338](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1338) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_421fa412cf9548ec).

- [`document\netcdf\ncmpi_get_var_float`](../../docs/core_catalog/bindings/document.lm2#L82113)

  **Форма вызова [`ncmpi_get_var_float`](../../docs/core_catalog/bindings/document.lm2#L82113):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_var_float(input_ncid input_varid input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:1331](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1331) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_deeb923396e41b5e).

- [`document\netcdf\ncmpi_get_var_float_all`](../../docs/core_catalog/bindings/document.lm2#L82120)

  **Форма вызова [`ncmpi_get_var_float_all`](../../docs/core_catalog/bindings/document.lm2#L82120):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_var_float_all(input_ncid input_varid input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:1333](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1333) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_9157bdf95646650e).

- [`document\netcdf\ncmpi_get_var_int`](../../docs/core_catalog/bindings/document.lm2#L82190)

  **Форма вызова [`ncmpi_get_var_int`](../../docs/core_catalog/bindings/document.lm2#L82190):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_var_int(input_ncid input_varid input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:1326](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1326) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_9a51ddcb261bbe96).

- [`document\netcdf\ncmpi_get_var_int_all`](../../docs/core_catalog/bindings/document.lm2#L82197)

  **Форма вызова [`ncmpi_get_var_int_all`](../../docs/core_catalog/bindings/document.lm2#L82197):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_var_int_all(input_ncid input_varid input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:1328](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1328) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_2f8d9e8f0bdc1410).

- [`document\netcdf\ncmpi_get_var_long`](../../docs/core_catalog/bindings/document.lm2#L81887)

  **Форма вызова [`ncmpi_get_var_long`](../../docs/core_catalog/bindings/document.lm2#L81887):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_var_long(input_ncid input_varid input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:1389](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1389) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_177b786d0a79d78a).

- [`document\netcdf\ncmpi_get_var_long_all`](../../docs/core_catalog/bindings/document.lm2#L81894)

  **Форма вызова [`ncmpi_get_var_long_all`](../../docs/core_catalog/bindings/document.lm2#L81894):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_var_long_all(input_ncid input_varid input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:1391](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1391) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_b33212d1010984a2).

- [`document\netcdf\ncmpi_get_var_longlong`](../../docs/core_catalog/bindings/document.lm2#L72982)

  **Форма вызова [`ncmpi_get_var_longlong`](../../docs/core_catalog/bindings/document.lm2#L72982):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_var_longlong(input_ncid input_varid input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:1341](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1341) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_26a45c3fdc9bb8f7).

- [`document\netcdf\ncmpi_get_var_longlong_all`](../../docs/core_catalog/bindings/document.lm2#L72989)

  **Форма вызова [`ncmpi_get_var_longlong_all`](../../docs/core_catalog/bindings/document.lm2#L72989):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_var_longlong_all(input_ncid input_varid input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:1343](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1343) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_90dc7ebb03c0454c).

- [`document\netcdf\ncmpi_get_var_schar`](../../docs/core_catalog/bindings/document.lm2#L80042)

  **Форма вызова [`ncmpi_get_var_schar`](../../docs/core_catalog/bindings/document.lm2#L80042):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_var_schar(input_ncid input_varid input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:1316](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1316) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_ac40a6872136e74d).

- [`document\netcdf\ncmpi_get_var_schar_all`](../../docs/core_catalog/bindings/document.lm2#L80049)

  **Форма вызова [`ncmpi_get_var_schar_all`](../../docs/core_catalog/bindings/document.lm2#L80049):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_var_schar_all(input_ncid input_varid input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:1318](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1318) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_a34978dec666a423).

- [`document\netcdf\ncmpi_get_var_short`](../../docs/core_catalog/bindings/document.lm2#L81938)

  **Форма вызова [`ncmpi_get_var_short`](../../docs/core_catalog/bindings/document.lm2#L81938):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_var_short(input_ncid input_varid input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:1321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1321) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_5af84fe96c543ae7).

- [`document\netcdf\ncmpi_get_var_short_all`](../../docs/core_catalog/bindings/document.lm2#L81945)

  **Форма вызова [`ncmpi_get_var_short_all`](../../docs/core_catalog/bindings/document.lm2#L81945):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_var_short_all(input_ncid input_varid input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:1323](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1323) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_d62283652b18fbc2).

- [`document\netcdf\ncmpi_get_var_text`](../../docs/core_catalog/bindings/document.lm2#L81988)

  **Форма вызова [`ncmpi_get_var_text`](../../docs/core_catalog/bindings/document.lm2#L81988):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_var_text(input_ncid input_varid input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:1311](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1311) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_cf1dff04ee785108).

- [`document\netcdf\ncmpi_get_var_text_all`](../../docs/core_catalog/bindings/document.lm2#L81995)

  **Форма вызова [`ncmpi_get_var_text_all`](../../docs/core_catalog/bindings/document.lm2#L81995):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_var_text_all(input_ncid input_varid input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:1313](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1313) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_63e1c96e55d86844).

- [`document\netcdf\ncmpi_get_var_uchar`](../../docs/core_catalog/bindings/document.lm2#L80079)

  **Форма вызова [`ncmpi_get_var_uchar`](../../docs/core_catalog/bindings/document.lm2#L80079):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_var_uchar(input_ncid input_varid input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:1374](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1374) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_4abea0ef97a00a92).

- [`document\netcdf\ncmpi_get_var_uchar_all`](../../docs/core_catalog/bindings/document.lm2#L80086)

  **Форма вызова [`ncmpi_get_var_uchar_all`](../../docs/core_catalog/bindings/document.lm2#L80086):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_var_uchar_all(input_ncid input_varid input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:1376](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1376) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_bba11f10cd2c19cc).

- [`document\netcdf\ncmpi_get_var_uint`](../../docs/core_catalog/bindings/document.lm2#L80116)

  **Форма вызова [`ncmpi_get_var_uint`](../../docs/core_catalog/bindings/document.lm2#L80116):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_var_uint(input_ncid input_varid input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:1384](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1384) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_6e111c7c1ea1e465).

- [`document\netcdf\ncmpi_get_var_uint_all`](../../docs/core_catalog/bindings/document.lm2#L80123)

  **Форма вызова [`ncmpi_get_var_uint_all`](../../docs/core_catalog/bindings/document.lm2#L80123):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_var_uint_all(input_ncid input_varid input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:1386](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1386) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_9976dbd4deb86827).

- [`document\netcdf\ncmpi_get_var_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L80153)

  **Форма вызова [`ncmpi_get_var_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L80153):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_var_ulonglong(input_ncid input_varid input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:1394](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1394) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_1a3ae95b294e01a1).

- [`document\netcdf\ncmpi_get_var_ulonglong_all`](../../docs/core_catalog/bindings/document.lm2#L80160)

  **Форма вызова [`ncmpi_get_var_ulonglong_all`](../../docs/core_catalog/bindings/document.lm2#L80160):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_var_ulonglong_all(input_ncid input_varid input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:1396](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1396) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_67f1dd68a449c9c8).

- [`document\netcdf\ncmpi_get_var_ushort`](../../docs/core_catalog/bindings/document.lm2#L80190)

  **Форма вызова [`ncmpi_get_var_ushort`](../../docs/core_catalog/bindings/document.lm2#L80190):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_var_ushort(input_ncid input_varid input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:1379](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1379) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_08e67c11833cee9e).

- [`document\netcdf\ncmpi_get_var_ushort_all`](../../docs/core_catalog/bindings/document.lm2#L80197)

  **Форма вызова [`ncmpi_get_var_ushort_all`](../../docs/core_catalog/bindings/document.lm2#L80197):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_var_ushort_all(input_ncid input_varid input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:1381](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1381) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_53474226b103c33b).

- [`document\netcdf\ncmpi_iget_var`](../../docs/core_catalog/bindings/document.lm2#L81845)

  **Форма вызова [`ncmpi_iget_var`](../../docs/core_catalog/bindings/document.lm2#L81845):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_var(input_ncid input_varid input_ip input_bufcount input_buftype input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2563](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2563) · [var_getput.m4:376](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L376)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_ea39df38e72b3034).

- [`document\netcdf\ncmpi_iget_var_double`](../../docs/core_catalog/bindings/document.lm2#L82099)

  **Форма вызова [`ncmpi_iget_var_double`](../../docs/core_catalog/bindings/document.lm2#L82099):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_var_double(input_ncid input_varid input_ip input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2582](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2582) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_92bf6a4af16d484e).

- [`document\netcdf\ncmpi_iget_var_float`](../../docs/core_catalog/bindings/document.lm2#L82136)

  **Форма вызова [`ncmpi_iget_var_float`](../../docs/core_catalog/bindings/document.lm2#L82136):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_var_float(input_ncid input_varid input_ip input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2579](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2579) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_3609806d99f95bb2).

- [`document\netcdf\ncmpi_iget_var_int`](../../docs/core_catalog/bindings/document.lm2#L86231)

  **Форма вызова [`ncmpi_iget_var_int`](../../docs/core_catalog/bindings/document.lm2#L86231):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_var_int(input_ncid input_varid input_ip input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2576](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2576) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_8497842c7fc990f2).

- [`document\netcdf\ncmpi_iget_var_long`](../../docs/core_catalog/bindings/document.lm2#L81910)

  **Форма вызова [`ncmpi_iget_var_long`](../../docs/core_catalog/bindings/document.lm2#L81910):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_var_long(input_ncid input_varid input_ip input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2641](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2641) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_15f99c8cc446235e).

- [`document\netcdf\ncmpi_iget_var_longlong`](../../docs/core_catalog/bindings/document.lm2#L73005)

  **Форма вызова [`ncmpi_iget_var_longlong`](../../docs/core_catalog/bindings/document.lm2#L73005):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_var_longlong(input_ncid input_varid input_ip input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2585](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2585) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_7b5a55ade35c41e3).

- [`document\netcdf\ncmpi_iget_var_schar`](../../docs/core_catalog/bindings/document.lm2#L80065)

  **Форма вызова [`ncmpi_iget_var_schar`](../../docs/core_catalog/bindings/document.lm2#L80065):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_var_schar(input_ncid input_varid input_ip input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2567](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2567) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_471884245d7086e5).

- [`document\netcdf\ncmpi_iget_var_short`](../../docs/core_catalog/bindings/document.lm2#L81961)

  **Форма вызова [`ncmpi_iget_var_short`](../../docs/core_catalog/bindings/document.lm2#L81961):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_var_short(input_ncid input_varid input_ip input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2573](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2573) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_221108e6ca89a12a).

- [`document\netcdf\ncmpi_iget_var_text`](../../docs/core_catalog/bindings/document.lm2#L82062)

  **Форма вызова [`ncmpi_iget_var_text`](../../docs/core_catalog/bindings/document.lm2#L82062):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_var_text(input_ncid input_varid input_ip input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2570](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2570) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_7d347a7964cae941).

- [`document\netcdf\ncmpi_iget_var_uchar`](../../docs/core_catalog/bindings/document.lm2#L80102)

  **Форма вызова [`ncmpi_iget_var_uchar`](../../docs/core_catalog/bindings/document.lm2#L80102):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_var_uchar(input_ncid input_varid input_ip input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2632](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2632) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_8f4c21d38c8fc9eb).

- [`document\netcdf\ncmpi_iget_var_uint`](../../docs/core_catalog/bindings/document.lm2#L80139)

  **Форма вызова [`ncmpi_iget_var_uint`](../../docs/core_catalog/bindings/document.lm2#L80139):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_var_uint(input_ncid input_varid input_ip input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2638](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2638) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_60eb570226dc37db).

- [`document\netcdf\ncmpi_iget_var_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L80176)

  **Форма вызова [`ncmpi_iget_var_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L80176):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_var_ulonglong(input_ncid input_varid input_ip input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2644](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2644) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_7dfb07dfb7f88900).

- [`document\netcdf\ncmpi_iget_var_ushort`](../../docs/core_catalog/bindings/document.lm2#L80213)

  **Форма вызова [`ncmpi_iget_var_ushort`](../../docs/core_catalog/bindings/document.lm2#L80213):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_var_ushort(input_ncid input_varid input_ip input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2635](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2635) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_cb73e696a581c63f).

### Переменная длина, cache и интерфейсы форматов

| Аргументы | Назначение и использование |
| --- | --- |
| `ncid` | Идентификатор файла/группы и, при работе с данными, переменной. Суффиксы in/out различают источник и назначение копирования. |
| `typeid1` | Тип хранимого или передаваемого значения. Аргументы с окончанием p возвращают идентификатор типа там, где метод его создаёт/запрашивает. |
| `vlen_element`, `len`, `data`, `typeid1` | Variable-length значение, число его элементов и данные. get_vlen_element читает содержимое, put_vlen_element формирует значение заданного типа. |
| `arg1`, `arg2`, `arg3`, `arg4`, `arg5` | В сигнатурах NC_NOTNC4_get/put_vlen_element позиции arg1–5 соответствуют ncid, typeid1, vlen_element, len и data. У get len передаётся как место результата, у put — как число элементов. |

- [`document\netcdf\NC_NOTNC4_get_vlen_element`](../../docs/core_catalog/bindings/document.lm2#L69485)

  Не реализовано для таблицы отправки.

  **Результат:** ::NC_ENOTNC4 Не реализовано для таблицы отправки.

  **Форма вызова [`NC_NOTNC4_get_vlen_element`](../../docs/core_catalog/bindings/document.lm2#L69485):**

  ```lm2
  document\netcdf\netcdf\NC_NOTNC4_get_vlen_element(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [dnotnc4.c:423](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dnotnc4.c#L423) · [netcdf_dispatch.h.in:208](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L208)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_e0c5f9110dca339a).

- [`document\netcdf\nc_get_vlen_element`](../../docs/core_catalog/bindings/document.lm2#L69504)

  **Результат:** ::NC_NOERR Нет ошибок.
  ::NC_EBADID Неверный `ncid`.
  ::NC_EBADTYPE Неверный идентификатор type.
  ::NC_ENOTNC4 Не включен файл netCDF-4  или классическая модель.
  ::NC_EHDFERR Об ошибке сообщил слой HDF5.

  **Форма вызова [`nc_get_vlen_element`](../../docs/core_catalog/bindings/document.lm2#L69504):**

  ```lm2
  document\netcdf\netcdf\nc_get_vlen_element(input_ncid input_typeid1 input_vlen_element input_len input_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [dvlen.c:158](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvlen.c#L158) · [netcdf.h:835](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L835)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_2cb7f0194e63ae30).

[Все группы операторов](../operators.ru.md) · [Многомерные научные данные](document-netcdf.ru.md)
