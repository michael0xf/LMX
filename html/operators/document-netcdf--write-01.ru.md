# Запись переменных — 1

Запись переменных — библиотеки netCDF и PnetCDF.

[Все группы операторов](../operators.ru.md) · [Многомерные научные данные](document-netcdf.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\netcdf`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| netCDF | [Справка](../../docs/core_catalog/bindings/scientific_formats_netcdf.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L63547) | Чтение и запись научных массивов, размерностей, переменных и метаданных. |
| PnetCDF | [Справка](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L72604) | Параллельный NetCDF предоставляет метаданные научных массивов и ввод-вывод через файловые дескрипторы с поддержкой MPI. |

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

- [`document\netcdf\ncmpi_bput_varn`](../../docs/core_catalog/bindings/document.lm2#L81094)

  Начало неблокируемого bput_varn{вид}

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_varn(ncid := input_ncid; varid := input_varid; num := input_num; starts := input_starts; counts := input_counts; op := input_op; bufcount := input_bufcount; buftype := input_buftype; req := input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:3401](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3401) · [pnetcdf.h.in:3404](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3404)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_d489a3f3f8bb477c).

- [`document\netcdf\ncmpi_bput_varn_double`](../../docs/core_catalog/bindings/document.lm2#L81662)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_varn_double(ncid := input_ncid; varid := input_varid; num := input_num; starts := input_starts; counts := input_counts; op := input_op; req := input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:3434](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3434)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_9c086d2c4d853405).

- [`document\netcdf\ncmpi_bput_varn_float`](../../docs/core_catalog/bindings/document.lm2#L80769)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_varn_float(ncid := input_ncid; varid := input_varid; num := input_num; starts := input_starts; counts := input_counts; op := input_op; req := input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:3429](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3429)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_c014020c2c7620ec).

- [`document\netcdf\ncmpi_bput_varn_int`](../../docs/core_catalog/bindings/document.lm2#L81182)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_varn_int(ncid := input_ncid; varid := input_varid; num := input_num; starts := input_starts; counts := input_counts; op := input_op; req := input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:3424](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3424)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_d905af63014756ee).

- [`document\netcdf\ncmpi_bput_varn_long`](../../docs/core_catalog/bindings/document.lm2#L80703)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_varn_long(ncid := input_ncid; varid := input_varid; num := input_num; starts := input_starts; counts := input_counts; op := input_op; req := input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:3463](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3463)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_7fe2a42d4c487279).

- [`document\netcdf\ncmpi_bput_varn_longlong`](../../docs/core_catalog/bindings/document.lm2#L81695)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_varn_longlong(ncid := input_ncid; varid := input_varid; num := input_num; starts := input_starts; counts := input_counts; op := input_op; req := input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:3439](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3439)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_64f453586dacbf43).

- [`document\netcdf\ncmpi_bput_varn_schar`](../../docs/core_catalog/bindings/document.lm2#L81629)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_varn_schar(ncid := input_ncid; varid := input_varid; num := input_num; starts := input_starts; counts := input_counts; op := input_op; req := input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:3414](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3414)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_7ae2e392406aeed1).

- [`document\netcdf\ncmpi_bput_varn_short`](../../docs/core_catalog/bindings/document.lm2#L80291)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_varn_short(ncid := input_ncid; varid := input_varid; num := input_num; starts := input_starts; counts := input_counts; op := input_op; req := input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:3419](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3419)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_5a54203c205d7000).

- [`document\netcdf\ncmpi_bput_varn_text`](../../docs/core_catalog/bindings/document.lm2#L81056)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_varn_text(ncid := input_ncid; varid := input_varid; num := input_num; starts := input_starts; counts := input_counts; op := input_op; req := input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:3409](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3409)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_c4ae8332206fcd2d).

- [`document\netcdf\ncmpi_bput_varn_uchar`](../../docs/core_catalog/bindings/document.lm2#L80584)

  type пропуска: uchar, ubyte, ushort, uint, long, ulonglong string.

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_varn_uchar(ncid := input_ncid; varid := input_varid; num := input_num; starts := input_starts; counts := input_counts; op := input_op; req := input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:3445](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3445) · [pnetcdf.h.in:3448](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3448)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_81893032d9402dcc).

- [`document\netcdf\ncmpi_bput_varn_uint`](../../docs/core_catalog/bindings/document.lm2#L81454)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_varn_uint(ncid := input_ncid; varid := input_varid; num := input_num; starts := input_starts; counts := input_counts; op := input_op; req := input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:3458](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3458)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_783ce3aa1892fa46).

- [`document\netcdf\ncmpi_bput_varn_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L80670)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_varn_ulonglong(ncid := input_ncid; varid := input_varid; num := input_num; starts := input_starts; counts := input_counts; op := input_op; req := input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:3468](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3468)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_aac5faca08c156a5).

- [`document\netcdf\ncmpi_bput_varn_ushort`](../../docs/core_catalog/bindings/document.lm2#L80736)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_varn_ushort(ncid := input_ncid; varid := input_varid; num := input_num; starts := input_starts; counts := input_counts; op := input_op; req := input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:3453](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3453)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_aa88babd117fec23).

- [`document\netcdf\ncmpi_iput_varn`](../../docs/core_catalog/bindings/document.lm2#L81108)

  Начало неблокирующего {iput,iget}_varn{kind}

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_varn(ncid := input_ncid; varid := input_varid; num := input_num; starts := input_starts; counts := input_counts; op := input_op; bufcount := input_bufcount; buftype := input_buftype; req := input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:3255](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3255) · [pnetcdf.h.in:3258](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3258)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_ca23d5acce988e8c).

- [`document\netcdf\ncmpi_iput_varn_double`](../../docs/core_catalog/bindings/document.lm2#L81673)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_varn_double(ncid := input_ncid; varid := input_varid; num := input_num; starts := input_starts; counts := input_counts; op := input_op; req := input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:3293](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3293)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_c5ff7eac7031f2ba).

- [`document\netcdf\ncmpi_iput_varn_float`](../../docs/core_catalog/bindings/document.lm2#L80780)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_varn_float(ncid := input_ncid; varid := input_varid; num := input_num; starts := input_starts; counts := input_counts; op := input_op; req := input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:3288](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3288)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_d8d9a6a710a8cc91).

- [`document\netcdf\ncmpi_iput_varn_int`](../../docs/core_catalog/bindings/document.lm2#L81193)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_varn_int(ncid := input_ncid; varid := input_varid; num := input_num; starts := input_starts; counts := input_counts; op := input_op; req := input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:3283](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3283)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_1c150a1c02d3125e).

- [`document\netcdf\ncmpi_iput_varn_long`](../../docs/core_catalog/bindings/document.lm2#L80714)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_varn_long(ncid := input_ncid; varid := input_varid; num := input_num; starts := input_starts; counts := input_counts; op := input_op; req := input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:3322](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3322)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_0771494c9081926b).

- [`document\netcdf\ncmpi_iput_varn_longlong`](../../docs/core_catalog/bindings/document.lm2#L81706)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_varn_longlong(ncid := input_ncid; varid := input_varid; num := input_num; starts := input_starts; counts := input_counts; op := input_op; req := input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:3298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3298)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_6b4c198ed06fb82d).

- [`document\netcdf\ncmpi_iput_varn_schar`](../../docs/core_catalog/bindings/document.lm2#L81640)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_varn_schar(ncid := input_ncid; varid := input_varid; num := input_num; starts := input_starts; counts := input_counts; op := input_op; req := input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:3273](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3273)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_db1d7acf14896c7d).

- [`document\netcdf\ncmpi_iput_varn_short`](../../docs/core_catalog/bindings/document.lm2#L80302)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_varn_short(ncid := input_ncid; varid := input_varid; num := input_num; starts := input_starts; counts := input_counts; op := input_op; req := input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:3278](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3278)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_261a3a42a1b6b0d4).

- [`document\netcdf\ncmpi_iput_varn_text`](../../docs/core_catalog/bindings/document.lm2#L81067)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_varn_text(ncid := input_ncid; varid := input_varid; num := input_num; starts := input_starts; counts := input_counts; op := input_op; req := input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:3268](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3268)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_44d0820f30926459).

- [`document\netcdf\ncmpi_iput_varn_uchar`](../../docs/core_catalog/bindings/document.lm2#L80596)

  type пропуска: uchar, ubyte, ushort, uint, long, ulonglong string.

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_varn_uchar(ncid := input_ncid; varid := input_varid; num := input_num; starts := input_starts; counts := input_counts; op := input_op; req := input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:3304](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3304) · [pnetcdf.h.in:3307](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3307)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_58b33d86e362f18c).

- [`document\netcdf\ncmpi_iput_varn_uint`](../../docs/core_catalog/bindings/document.lm2#L81465)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_varn_uint(ncid := input_ncid; varid := input_varid; num := input_num; starts := input_starts; counts := input_counts; op := input_op; req := input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:3317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3317)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_47818c2057219698).

- [`document\netcdf\ncmpi_iput_varn_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L80681)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_varn_ulonglong(ncid := input_ncid; varid := input_varid; num := input_num; starts := input_starts; counts := input_counts; op := input_op; req := input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:3327](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3327)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_b8991e283b28fad1).

- [`document\netcdf\ncmpi_iput_varn_ushort`](../../docs/core_catalog/bindings/document.lm2#L80747)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_varn_ushort(ncid := input_ncid; varid := input_varid; num := input_num; starts := input_starts; counts := input_counts; op := input_op; req := input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:3312](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3312)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_620b7342745f272d).

- [`document\netcdf\ncmpi_mput_var`](../../docs/core_catalog/bindings/document.lm2#L86170)

  пропустить все API mput/mget, поскольку Фортран не может обрабатывать array buffer

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var(ncid := input_ncid; num := input_num; varids := input_varids; buf := input_buf; bufcounts := input_bufcounts; datatypes := input_datatypes)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:3479](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3479) · [pnetcdf.h.in:3482](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3482)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_5bd5328a709ce3f8).

- [`document\netcdf\ncmpi_mput_var1`](../../docs/core_catalog/bindings/document.lm2#L84986)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var1(ncid := input_ncid; num := input_num; varids := input_varids; starts := input_starts; buf := input_buf; bufcounts := input_bufcounts; datatypes := input_datatypes)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:3553](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3553)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_b1ec5bb6578e2102).

- [`document\netcdf\ncmpi_mput_var1_all`](../../docs/core_catalog/bindings/document.lm2#L84997)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var1_all(ncid := input_ncid; num := input_num; varids := input_varids; starts := input_starts; buf := input_buf; bufcounts := input_bufcounts; datatypes := input_datatypes)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:3557](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3557)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_29039778508dcdce).

- [`document\netcdf\ncmpi_mput_var1_double`](../../docs/core_catalog/bindings/document.lm2#L82834)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var1_double(ncid := input_ncid; num := input_num; varids := input_varids; starts := input_starts; buf := input_buf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:3625](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3625)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_6ccc3eac32ec02a1).

- [`document\netcdf\ncmpi_mput_var1_double_all`](../../docs/core_catalog/bindings/document.lm2#L82843)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var1_double_all(ncid := input_ncid; num := input_num; varids := input_varids; starts := input_starts; buf := input_buf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:3628](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3628)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_e29ecdca9278d953).

- [`document\netcdf\ncmpi_mput_var1_float`](../../docs/core_catalog/bindings/document.lm2#L84712)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var1_float(ncid := input_ncid; num := input_num; varids := input_varids; starts := input_starts; buf := input_buf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:3618](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3618)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_047179a3394e4fa3).

- [`document\netcdf\ncmpi_mput_var1_float_all`](../../docs/core_catalog/bindings/document.lm2#L84721)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var1_float_all(ncid := input_ncid; num := input_num; varids := input_varids; starts := input_starts; buf := input_buf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:3621](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3621)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_d8b474916c3d9e47).

- [`document\netcdf\ncmpi_mput_var1_int`](../../docs/core_catalog/bindings/document.lm2#L83086)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var1_int(ncid := input_ncid; num := input_num; varids := input_varids; starts := input_starts; buf := input_buf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:3597](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3597)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_d7812b94c1fe4c7d).

- [`document\netcdf\ncmpi_mput_var1_int_all`](../../docs/core_catalog/bindings/document.lm2#L83095)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var1_int_all(ncid := input_ncid; num := input_num; varids := input_varids; starts := input_starts; buf := input_buf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:3600](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3600)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_5c78998e3a32efef).

- [`document\netcdf\ncmpi_mput_var1_long`](../../docs/core_catalog/bindings/document.lm2#L85042)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var1_long(ncid := input_ncid; num := input_num; varids := input_varids; starts := input_starts; buf := input_buf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:3611](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3611)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_2dca88be62e59e28).

- [`document\netcdf\ncmpi_mput_var1_long_all`](../../docs/core_catalog/bindings/document.lm2#L85051)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var1_long_all(ncid := input_ncid; num := input_num; varids := input_varids; starts := input_starts; buf := input_buf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:3614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_3d214542fac561ae).

- [`document\netcdf\ncmpi_mput_var1_longlong`](../../docs/core_catalog/bindings/document.lm2#L83953)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var1_longlong(ncid := input_ncid; num := input_num; varids := input_varids; starts := input_starts; buf := input_buf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:3632](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3632)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_5fb26715c98c84ad).

- [`document\netcdf\ncmpi_mput_var1_longlong_all`](../../docs/core_catalog/bindings/document.lm2#L83962)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var1_longlong_all(ncid := input_ncid; num := input_num; varids := input_varids; starts := input_starts; buf := input_buf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:3635](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3635)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_b954087e6cec09b7).

- [`document\netcdf\ncmpi_mput_var1_schar`](../../docs/core_catalog/bindings/document.lm2#L83926)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var1_schar(ncid := input_ncid; num := input_num; varids := input_varids; starts := input_starts; buf := input_buf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:3569](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3569)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_c49a2ae9e11f5988).

- [`document\netcdf\ncmpi_mput_var1_schar_all`](../../docs/core_catalog/bindings/document.lm2#L83935)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var1_schar_all(ncid := input_ncid; num := input_num; varids := input_varids; starts := input_starts; buf := input_buf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:3572](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3572)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_d3cc024f1d24a0ba).

- [`document\netcdf\ncmpi_mput_var1_short`](../../docs/core_catalog/bindings/document.lm2#L83518)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var1_short(ncid := input_ncid; num := input_num; varids := input_varids; starts := input_starts; buf := input_buf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:3583](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3583)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_f4675bd1cae52378).

- [`document\netcdf\ncmpi_mput_var1_short_all`](../../docs/core_catalog/bindings/document.lm2#L83527)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var1_short_all(ncid := input_ncid; num := input_num; varids := input_varids; starts := input_starts; buf := input_buf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:3586](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3586)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_4ee7b4edc2cccbee).

- [`document\netcdf\ncmpi_mput_var1_text`](../../docs/core_catalog/bindings/document.lm2#L83746)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var1_text(ncid := input_ncid; num := input_num; varids := input_varids; starts := input_starts; buf := input_buf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:3562](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3562)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_6121ce1624ebd00d).

- [`document\netcdf\ncmpi_mput_var1_text_all`](../../docs/core_catalog/bindings/document.lm2#L83755)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var1_text_all(ncid := input_ncid; num := input_num; varids := input_varids; starts := input_starts; buf := input_buf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:3565](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3565)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_4e87946d5949e3cb).

- [`document\netcdf\ncmpi_mput_var1_uchar`](../../docs/core_catalog/bindings/document.lm2#L84457)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var1_uchar(ncid := input_ncid; num := input_num; varids := input_varids; starts := input_starts; buf := input_buf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:3576](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3576)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_5591b6a446a12a04).

- [`document\netcdf\ncmpi_mput_var1_uchar_all`](../../docs/core_catalog/bindings/document.lm2#L84466)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var1_uchar_all(ncid := input_ncid; num := input_num; varids := input_varids; starts := input_starts; buf := input_buf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:3579](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3579)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_f5c63ff4258e41a8).

- [`document\netcdf\ncmpi_mput_var1_uint`](../../docs/core_catalog/bindings/document.lm2#L85015)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var1_uint(ncid := input_ncid; num := input_num; varids := input_varids; starts := input_starts; buf := input_buf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:3604](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3604)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_40c29cafc6ff46f1).

- [`document\netcdf\ncmpi_mput_var1_uint_all`](../../docs/core_catalog/bindings/document.lm2#L85024)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var1_uint_all(ncid := input_ncid; num := input_num; varids := input_varids; starts := input_starts; buf := input_buf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:3607](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3607)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_e97c9eb0a22e609b).

- [`document\netcdf\ncmpi_mput_var1_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L83899)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var1_ulonglong(ncid := input_ncid; num := input_num; varids := input_varids; starts := input_starts; buf := input_buf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:3639](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3639)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_bb608f75ecf136f6).

- [`document\netcdf\ncmpi_mput_var1_ulonglong_all`](../../docs/core_catalog/bindings/document.lm2#L83908)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var1_ulonglong_all(ncid := input_ncid; num := input_num; varids := input_varids; starts := input_starts; buf := input_buf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:3642](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3642)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_87e5622189b3f798).

- [`document\netcdf\ncmpi_mput_var1_ushort`](../../docs/core_catalog/bindings/document.lm2#L83872)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var1_ushort(ncid := input_ncid; num := input_num; varids := input_varids; starts := input_starts; buf := input_buf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:3590](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3590)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_806b2f9e577744e6).

- [`document\netcdf\ncmpi_mput_var1_ushort_all`](../../docs/core_catalog/bindings/document.lm2#L83881)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var1_ushort_all(ncid := input_ncid; num := input_num; varids := input_varids; starts := input_starts; buf := input_buf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:3593](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3593)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_86f7aaf380ae2f42).

- [`document\netcdf\ncmpi_mput_var_all`](../../docs/core_catalog/bindings/document.lm2#L86180)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var_all(ncid := input_ncid; num := input_num; varids := input_varids; buf := input_buf; bufcounts := input_bufcounts; datatypes := input_datatypes)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:3486](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3486)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_be85d52947ce11f4).

- [`document\netcdf\ncmpi_mput_var_double`](../../docs/core_catalog/bindings/document.lm2#L85631)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var_double(ncid := input_ncid; num := input_num; varids := input_varids; buf := input_buf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:3536](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3536)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_27a3fd26a13c4471).

- [`document\netcdf\ncmpi_mput_var_double_all`](../../docs/core_catalog/bindings/document.lm2#L85639)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var_double_all(ncid := input_ncid; num := input_num; varids := input_varids; buf := input_buf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:3538](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3538)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_56325266dff6a566).

- [`document\netcdf\ncmpi_mput_var_float`](../../docs/core_catalog/bindings/document.lm2#L85655)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var_float(ncid := input_ncid; num := input_num; varids := input_varids; buf := input_buf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:3531](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3531)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_b427e7f9c9a6acf5).

- [`document\netcdf\ncmpi_mput_var_float_all`](../../docs/core_catalog/bindings/document.lm2#L85663)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var_float_all(ncid := input_ncid; num := input_num; varids := input_varids; buf := input_buf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:3533](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3533)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_7d6de66e1037f8ca).

- [`document\netcdf\ncmpi_mput_var_int`](../../docs/core_catalog/bindings/document.lm2#L85727)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var_int(ncid := input_ncid; num := input_num; varids := input_varids; buf := input_buf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:3516](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3516)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_a9191ae210bf2798).

- [`document\netcdf\ncmpi_mput_var_int_all`](../../docs/core_catalog/bindings/document.lm2#L85735)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var_int_all(ncid := input_ncid; num := input_num; varids := input_varids; buf := input_buf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:3518](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3518)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_3881825fe64f4b7f).

- [`document\netcdf\ncmpi_mput_var_long`](../../docs/core_catalog/bindings/document.lm2#L85775)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var_long(ncid := input_ncid; num := input_num; varids := input_varids; buf := input_buf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:3526](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3526)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_ee9708e2c7aa0faf).

- [`document\netcdf\ncmpi_mput_var_long_all`](../../docs/core_catalog/bindings/document.lm2#L85783)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var_long_all(ncid := input_ncid; num := input_num; varids := input_varids; buf := input_buf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:3528](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3528)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_ab378e11f8fa7604).

- [`document\netcdf\ncmpi_mput_var_longlong`](../../docs/core_catalog/bindings/document.lm2#L85823)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var_longlong(ncid := input_ncid; num := input_num; varids := input_varids; buf := input_buf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:3541](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3541)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_0e1302ba884922d2).

- [`document\netcdf\ncmpi_mput_var_longlong_all`](../../docs/core_catalog/bindings/document.lm2#L85831)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var_longlong_all(ncid := input_ncid; num := input_num; varids := input_varids; buf := input_buf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:3543](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3543)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_0f99a1b1b54bb835).

- [`document\netcdf\ncmpi_mput_var_schar`](../../docs/core_catalog/bindings/document.lm2#L85919)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var_schar(ncid := input_ncid; num := input_num; varids := input_varids; buf := input_buf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:3495](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3495)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_120135ff0240f097).

- [`document\netcdf\ncmpi_mput_var_schar_all`](../../docs/core_catalog/bindings/document.lm2#L85927)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var_schar_all(ncid := input_ncid; num := input_num; varids := input_varids; buf := input_buf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:3497](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3497)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_5eca4c1663e70361).

- [`document\netcdf\ncmpi_mput_var_short`](../../docs/core_catalog/bindings/document.lm2#L85847)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var_short(ncid := input_ncid; num := input_num; varids := input_varids; buf := input_buf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:3505](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3505)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_cd5f09e65b682db5).

- [`document\netcdf\ncmpi_mput_var_short_all`](../../docs/core_catalog/bindings/document.lm2#L85855)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var_short_all(ncid := input_ncid; num := input_num; varids := input_varids; buf := input_buf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:3507](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3507)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_ffafb57306d9ccbd).

- [`document\netcdf\ncmpi_mput_var_text`](../../docs/core_catalog/bindings/document.lm2#L85583)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var_text(ncid := input_ncid; num := input_num; varids := input_varids; buf := input_buf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:3490](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3490)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_ed513f3a1a9ddfc6).

- [`document\netcdf\ncmpi_mput_var_text_all`](../../docs/core_catalog/bindings/document.lm2#L85591)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var_text_all(ncid := input_ncid; num := input_num; varids := input_varids; buf := input_buf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:3492](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3492)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_a5df81223e49c69d).

- [`document\netcdf\ncmpi_mput_var_uchar`](../../docs/core_catalog/bindings/document.lm2#L85967)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var_uchar(ncid := input_ncid; num := input_num; varids := input_varids; buf := input_buf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:3500](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3500)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_caefc7ebec2d866b).

- [`document\netcdf\ncmpi_mput_var_uchar_all`](../../docs/core_catalog/bindings/document.lm2#L85975)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var_uchar_all(ncid := input_ncid; num := input_num; varids := input_varids; buf := input_buf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:3502](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3502)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_67d3959dfe33c4f0).

- [`document\netcdf\ncmpi_mput_var_uint`](../../docs/core_catalog/bindings/document.lm2#L86015)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var_uint(ncid := input_ncid; num := input_num; varids := input_varids; buf := input_buf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:3521](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3521)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_dbe40954e08404f9).

- [`document\netcdf\ncmpi_mput_var_uint_all`](../../docs/core_catalog/bindings/document.lm2#L86023)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var_uint_all(ncid := input_ncid; num := input_num; varids := input_varids; buf := input_buf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:3523](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3523)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_f4f9bf8f37cba5dd).

- [`document\netcdf\ncmpi_mput_var_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L86039)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var_ulonglong(ncid := input_ncid; num := input_num; varids := input_varids; buf := input_buf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:3546](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3546)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_3b194bb6756ac14e).

- [`document\netcdf\ncmpi_mput_var_ulonglong_all`](../../docs/core_catalog/bindings/document.lm2#L86047)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var_ulonglong_all(ncid := input_ncid; num := input_num; varids := input_varids; buf := input_buf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:3549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3549)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_a71314a91d1af58e).

- [`document\netcdf\ncmpi_mput_var_ushort`](../../docs/core_catalog/bindings/document.lm2#L86111)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var_ushort(ncid := input_ncid; num := input_num; varids := input_varids; buf := input_buf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:3510](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3510)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_c21d5057ee8891c5).

- [`document\netcdf\ncmpi_mput_var_ushort_all`](../../docs/core_catalog/bindings/document.lm2#L86119)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var_ushort_all(ncid := input_ncid; num := input_num; varids := input_varids; buf := input_buf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:3512](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3512)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_e2924ceb34ed2495).

- [`document\netcdf\ncmpi_mput_vara`](../../docs/core_catalog/bindings/document.lm2#L84157)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_vara(ncid := input_ncid; num := input_num; varids := input_varids; starts := input_starts; counts := input_counts; buf := input_buf; bufcounts := input_bufcounts; datatypes := input_datatypes)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:3647](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3647)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_7b5734aaf96e4c8b).

- [`document\netcdf\ncmpi_mput_vara_all`](../../docs/core_catalog/bindings/document.lm2#L84169)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_vara_all(ncid := input_ncid; num := input_num; varids := input_varids; starts := input_starts; counts := input_counts; buf := input_buf; bufcounts := input_bufcounts; datatypes := input_datatypes)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:3651](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3651)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_be8571905251b77b).

- [`document\netcdf\ncmpi_mput_vara_double`](../../docs/core_catalog/bindings/document.lm2#L83301)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_vara_double(ncid := input_ncid; num := input_num; varids := input_varids; starts := input_starts; counts := input_counts; buf := input_buf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:3737](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3737)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_5ed373b6f62bd2d4).

- [`document\netcdf\ncmpi_mput_vara_double_all`](../../docs/core_catalog/bindings/document.lm2#L83311)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_vara_double_all(ncid := input_ncid; num := input_num; varids := input_varids; starts := input_starts; counts := input_counts; buf := input_buf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:3741](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3741)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_cc6f85240548d50e).

- [`document\netcdf\ncmpi_mput_vara_float`](../../docs/core_catalog/bindings/document.lm2#L85137)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_vara_float(ncid := input_ncid; num := input_num; varids := input_varids; starts := input_starts; counts := input_counts; buf := input_buf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:3728](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3728)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_425357da1b815113).

- [`document\netcdf\ncmpi_mput_vara_float_all`](../../docs/core_catalog/bindings/document.lm2#L85147)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_vara_float_all(ncid := input_ncid; num := input_num; varids := input_varids; starts := input_starts; counts := input_counts; buf := input_buf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:3732](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3732)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_c97288c53a592b37).

- [`document\netcdf\ncmpi_mput_vara_int`](../../docs/core_catalog/bindings/document.lm2#L84684)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_vara_int(ncid := input_ncid; num := input_num; varids := input_varids; starts := input_starts; counts := input_counts; buf := input_buf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:3701](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3701)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_022e27cad8f3e3a6).

- [`document\netcdf\ncmpi_mput_vara_int_all`](../../docs/core_catalog/bindings/document.lm2#L84694)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_vara_int_all(ncid := input_ncid; num := input_num; varids := input_varids; starts := input_starts; counts := input_counts; buf := input_buf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:3705](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3705)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_2922e1089722c0e2).

- [`document\netcdf\ncmpi_mput_vara_long`](../../docs/core_catalog/bindings/document.lm2#L85533)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_vara_long(ncid := input_ncid; num := input_num; varids := input_varids; starts := input_starts; counts := input_counts; buf := input_buf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:3719](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3719)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_a96c78737da3d21c).

- [`document\netcdf\ncmpi_mput_vara_long_all`](../../docs/core_catalog/bindings/document.lm2#L85543)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_vara_long_all(ncid := input_ncid; num := input_num; varids := input_varids; starts := input_starts; counts := input_counts; buf := input_buf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:3723](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3723)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_56a2e72f2fdf3519).

- [`document\netcdf\ncmpi_mput_vara_longlong`](../../docs/core_catalog/bindings/document.lm2#L83685)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_vara_longlong(ncid := input_ncid; num := input_num; varids := input_varids; starts := input_starts; counts := input_counts; buf := input_buf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:3746](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3746)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_0a264825965e6993).

- [`document\netcdf\ncmpi_mput_vara_longlong_all`](../../docs/core_catalog/bindings/document.lm2#L83695)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_vara_longlong_all(ncid := input_ncid; num := input_num; varids := input_varids; starts := input_starts; counts := input_counts; buf := input_buf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:3750](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3750)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_8237a09ce5972cf5).

- [`document\netcdf\ncmpi_mput_vara_schar`](../../docs/core_catalog/bindings/document.lm2#L82935)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_vara_schar(ncid := input_ncid; num := input_num; varids := input_varids; starts := input_starts; counts := input_counts; buf := input_buf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:3665](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3665)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_a7fd8a90bd957d88).

### Один элемент

Индекс содержит по одной координате для каждого измерения переменной.

| Аргументы | Назначение и использование |
| --- | --- |
| `ncid`, `varid` | Идентификатор файла/группы и, при работе с данными, переменной. Суффиксы in/out различают источник и назначение копирования. |
| `op` | Источник записи: буфер значений или массив буферов. Типизированный вариант задаёт представление исходных элементов в памяти. |
| `start`, `indexp` | Indexp/start выбирает начальные координаты от 0, count — число элементов по каждой оси. Varn использует num пар starts/counts, mget/mput — num переменных из varids. |
| `bufcount`, `buftype` | Обобщённый PnetCDF-интерфейс описывает память количеством и MPI datatype; filetype задаёт расположение данных в файле для vard. |
| `req` | Получает идентификатор неблокирующего запроса. Его передают wait/wait_all; используемый запросом буфер сохраняют до завершения. |

- [`document\netcdf\nc_put_var1`](../../docs/core_catalog/bindings/document.lm2#L67340)

  Напишите одно значение.

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\nc_put_var1(ncid := input_ncid; varid := input_varid; indexp := input_indexp; op := input_op)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [netcdf.h:904](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L904) · [netcdf.h:906](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L906)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_0e65af8e3e8bb5d8).

- [`document\netcdf\nc_put_var1_double`](../../docs/core_catalog/bindings/document.lm2#L69175)

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\nc_put_var1_double(ncid := input_ncid; varid := input_varid; indexp := input_indexp; op := input_op)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [netcdf.h:1330](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1330)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_26c7b209d53cd3a6).

- [`document\netcdf\nc_put_var1_float`](../../docs/core_catalog/bindings/document.lm2#L69233)

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\nc_put_var1_float(ncid := input_ncid; varid := input_varid; indexp := input_indexp; op := input_op)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [netcdf.h:1324](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1324)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_0f3fb3be19ae7fba).

- [`document\netcdf\nc_put_var1_int`](../../docs/core_catalog/bindings/document.lm2#L68694)

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\nc_put_var1_int(ncid := input_ncid; varid := input_varid; indexp := input_indexp; op := input_op)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [netcdf.h:1312](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1312)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_7a60a4a0c99ebb1a).

- [`document\netcdf\nc_put_var1_long`](../../docs/core_catalog/bindings/document.lm2#L68926)

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\nc_put_var1_long(ncid := input_ncid; varid := input_varid; indexp := input_indexp; op := input_op)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [netcdf.h:1318](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1318)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_79325b498fb649ac).

- [`document\netcdf\nc_put_var1_longlong`](../../docs/core_catalog/bindings/document.lm2#L68634)

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\nc_put_var1_longlong(ncid := input_ncid; varid := input_varid; indexp := input_indexp; op := input_op)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [netcdf.h:1352](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1352)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_f36296f0dde88893).

- [`document\netcdf\nc_put_var1_schar`](../../docs/core_catalog/bindings/document.lm2#L68576)

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\nc_put_var1_schar(ncid := input_ncid; varid := input_varid; indexp := input_indexp; op := input_op)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [netcdf.h:1296](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1296)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_72469a1f8411edef).

- [`document\netcdf\nc_put_var1_short`](../../docs/core_catalog/bindings/document.lm2#L68894)

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\nc_put_var1_short(ncid := input_ncid; varid := input_varid; indexp := input_indexp; op := input_op)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [netcdf.h:1304](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1304)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_9d02c41003ebfc26).

- [`document\netcdf\nc_put_var1_string`](../../docs/core_catalog/bindings/document.lm2#L69249)

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\nc_put_var1_string(ncid := input_ncid; varid := input_varid; indexp := input_indexp; op := input_op)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [netcdf.h:1368](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1368)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_e498384723b9fabe).

- [`document\netcdf\nc_put_var1_text`](../../docs/core_catalog/bindings/document.lm2#L68270)

  Начать {put,get}_var1

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\nc_put_var1_text(ncid := input_ncid; varid := input_varid; indexp := input_indexp; op := input_op)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [netcdf.h:1279](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1279) · [netcdf.h:1282](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1282)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_7ef2193a767e418f).

- [`document\netcdf\nc_put_var1_ubyte`](../../docs/core_catalog/bindings/document.lm2#L67400)

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\nc_put_var1_ubyte(ncid := input_ncid; varid := input_varid; indexp := input_indexp; op := input_op)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [netcdf.h:1909](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1909)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_ad25bf415c38d35c).

- [`document\netcdf\nc_put_var1_uchar`](../../docs/core_catalog/bindings/document.lm2#L67408)

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\nc_put_var1_uchar(ncid := input_ncid; varid := input_varid; indexp := input_indexp; op := input_op)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [netcdf.h:1288](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1288)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_c44ce604ae02b3f0).

- [`document\netcdf\nc_put_var1_uint`](../../docs/core_catalog/bindings/document.lm2#L68910)

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\nc_put_var1_uint(ncid := input_ncid; varid := input_varid; indexp := input_indexp; op := input_op)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [netcdf.h:1344](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1344)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_fd5505d3f5ae778d).

- [`document\netcdf\nc_put_var1_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L68151)

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\nc_put_var1_ulonglong(ncid := input_ncid; varid := input_varid; indexp := input_indexp; op := input_op)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [netcdf.h:1360](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1360)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_167dbf546830a2aa).

- [`document\netcdf\nc_put_var1_ushort`](../../docs/core_catalog/bindings/document.lm2#L68086)

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\nc_put_var1_ushort(ncid := input_ncid; varid := input_varid; indexp := input_indexp; op := input_op)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [netcdf.h:1336](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1336)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_1be12ab7e20fbbab).

- [`document\netcdf\ncmpi_bput_var1`](../../docs/core_catalog/bindings/document.lm2#L76063)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_var1(ncid := input_ncid; varid := input_varid; start := input_start; op := input_op; bufcount := input_bufcount; buftype := input_buftype; req := input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2437](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2437)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_51a115799f68939a).

- [`document\netcdf\ncmpi_bput_var1_double`](../../docs/core_catalog/bindings/document.lm2#L75760)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_var1_double(ncid := input_ncid; varid := input_varid; start := input_start; op := input_op; req := input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2461](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2461)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_021cb39af5fb1ccb).

- [`document\netcdf\ncmpi_bput_var1_float`](../../docs/core_catalog/bindings/document.lm2#L77276)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_var1_float(ncid := input_ncid; varid := input_varid; start := input_start; op := input_op; req := input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2457)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_fb684facb21d822c).

- [`document\netcdf\ncmpi_bput_var1_int`](../../docs/core_catalog/bindings/document.lm2#L73342)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_var1_int(ncid := input_ncid; varid := input_varid; start := input_start; op := input_op; req := input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2453](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2453)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_d56dd4ed6e651ce1).

- [`document\netcdf\ncmpi_bput_var1_long`](../../docs/core_catalog/bindings/document.lm2#L77099)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_var1_long(ncid := input_ncid; varid := input_varid; start := input_start; ip := input_ip; req := input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2524](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2524)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_8b225f0e9ba32de2).

- [`document\netcdf\ncmpi_bput_var1_longlong`](../../docs/core_catalog/bindings/document.lm2#L76204)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_var1_longlong(ncid := input_ncid; varid := input_varid; start := input_start; op := input_op; req := input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2465](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2465)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_3ae284f816cd1391).

- [`document\netcdf\ncmpi_bput_var1_schar`](../../docs/core_catalog/bindings/document.lm2#L73618)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_var1_schar(ncid := input_ncid; varid := input_varid; start := input_start; op := input_op; req := input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2445](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2445)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_1f1959a41ff1778c).

- [`document\netcdf\ncmpi_bput_var1_short`](../../docs/core_catalog/bindings/document.lm2#L73876)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_var1_short(ncid := input_ncid; varid := input_varid; start := input_start; op := input_op; req := input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2449](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2449)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_d6a295b4e936b586).

- [`document\netcdf\ncmpi_bput_var1_text`](../../docs/core_catalog/bindings/document.lm2#L73849)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_var1_text(ncid := input_ncid; varid := input_varid; start := input_start; op := input_op; req := input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2441](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2441)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_4cbfe2c7b99d06fc).

- [`document\netcdf\ncmpi_bput_var1_uchar`](../../docs/core_catalog/bindings/document.lm2#L77596)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_var1_uchar(ncid := input_ncid; varid := input_varid; start := input_start; op := input_op; req := input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2512](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2512)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_ad74cf63ecd011c8).

- [`document\netcdf\ncmpi_bput_var1_uint`](../../docs/core_catalog/bindings/document.lm2#L76155)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_var1_uint(ncid := input_ncid; varid := input_varid; start := input_start; op := input_op; req := input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2520](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2520)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_ab256124765df0a3).

- [`document\netcdf\ncmpi_bput_var1_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L77624)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_var1_ulonglong(ncid := input_ncid; varid := input_varid; start := input_start; op := input_op; req := input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2528](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2528)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_68b8994c75aad0b1).

- [`document\netcdf\ncmpi_bput_var1_ushort`](../../docs/core_catalog/bindings/document.lm2#L75104)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_var1_ushort(ncid := input_ncid; varid := input_varid; start := input_start; op := input_op; req := input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2516](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2516)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_d84ab7267d226bb6).

- [`document\netcdf\ncmpi_iput_var1`](../../docs/core_catalog/bindings/document.lm2#L76075)

  Начать {iput,iget,bput}_var1

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_var1(ncid := input_ncid; varid := input_varid; start := input_start; op := input_op; bufcount := input_bufcount; buftype := input_buftype; req := input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2369](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2369) · [pnetcdf.h.in:2372](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2372)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_4dbe572680b2dcd9).

- [`document\netcdf\ncmpi_iput_var1_double`](../../docs/core_catalog/bindings/document.lm2#L75769)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_var1_double(ncid := input_ncid; varid := input_varid; start := input_start; op := input_op; req := input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2397](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2397)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_46de9dc137341655).

- [`document\netcdf\ncmpi_iput_var1_float`](../../docs/core_catalog/bindings/document.lm2#L77285)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_var1_float(ncid := input_ncid; varid := input_varid; start := input_start; op := input_op; req := input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2393](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2393)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_049fc9ac1a690695).

- [`document\netcdf\ncmpi_iput_var1_int`](../../docs/core_catalog/bindings/document.lm2#L73351)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_var1_int(ncid := input_ncid; varid := input_varid; start := input_start; op := input_op; req := input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2389](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2389)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_9db224411a5cc374).

- [`document\netcdf\ncmpi_iput_var1_long`](../../docs/core_catalog/bindings/document.lm2#L77108)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_var1_long(ncid := input_ncid; varid := input_varid; start := input_start; ip := input_ip; req := input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2484](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2484)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_ff1779ab906bf0e2).

- [`document\netcdf\ncmpi_iput_var1_longlong`](../../docs/core_catalog/bindings/document.lm2#L76213)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_var1_longlong(ncid := input_ncid; varid := input_varid; start := input_start; op := input_op; req := input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2401](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2401)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_437285a9aca35ebe).

- [`document\netcdf\ncmpi_iput_var1_schar`](../../docs/core_catalog/bindings/document.lm2#L73627)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_var1_schar(ncid := input_ncid; varid := input_varid; start := input_start; op := input_op; req := input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2381](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2381)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_c4f5f57d04c778f3).

- [`document\netcdf\ncmpi_iput_var1_short`](../../docs/core_catalog/bindings/document.lm2#L73885)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_var1_short(ncid := input_ncid; varid := input_varid; start := input_start; op := input_op; req := input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2385](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2385)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_deaa57d098ca5c51).

- [`document\netcdf\ncmpi_iput_var1_text`](../../docs/core_catalog/bindings/document.lm2#L73858)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_var1_text(ncid := input_ncid; varid := input_varid; start := input_start; op := input_op; req := input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2377](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2377)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_f8870a47df253e8b).

- [`document\netcdf\ncmpi_iput_var1_uchar`](../../docs/core_catalog/bindings/document.lm2#L77606)

  type пропуска: uchar, ubyte, ushort, uint, long, ulonglong string.

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_var1_uchar(ncid := input_ncid; varid := input_varid; start := input_start; op := input_op; req := input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2469](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2469) · [pnetcdf.h.in:2472](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2472)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_e055cbd3e81e8f16).

- [`document\netcdf\ncmpi_iput_var1_uint`](../../docs/core_catalog/bindings/document.lm2#L76164)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_var1_uint(ncid := input_ncid; varid := input_varid; start := input_start; op := input_op; req := input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2480](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2480)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_d1c69b60249d319f).

- [`document\netcdf\ncmpi_iput_var1_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L77633)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_var1_ulonglong(ncid := input_ncid; varid := input_varid; start := input_start; op := input_op; req := input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2488](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2488)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_3e214239e5956670).

- [`document\netcdf\ncmpi_iput_var1_ushort`](../../docs/core_catalog/bindings/document.lm2#L75113)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_var1_ushort(ncid := input_ncid; varid := input_varid; start := input_start; op := input_op; req := input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2476](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2476)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_d191781d86c422e2).

### Прямоугольный блок

start задаёт начало, count — число элементов по каждой оси.

| Аргументы | Назначение и использование |
| --- | --- |
| `ncid`, `varid` | Идентификатор файла/группы и, при работе с данными, переменной. Суффиксы in/out различают источник и назначение копирования. |
| `op`, `value` | Источник записи: буфер значений или массив буферов. Типизированный вариант задаёт представление исходных элементов в памяти. |
| `start`, `count`, `startp`, `countp` | Indexp/start выбирает начальные координаты от 0, count — число элементов по каждой оси. Varn использует num пар starts/counts, mget/mput — num переменных из varids. |
| `bufcount`, `buftype` | Обобщённый PnetCDF-интерфейс описывает память количеством и MPI datatype; filetype задаёт расположение данных в файле для vard. |
| `req` | Получает идентификатор неблокирующего запроса. Его передают wait/wait_all; используемый запросом буфер сохраняют до завершения. |

- [`document\netcdf\NC_RO_put_vara`](../../docs/core_catalog/bindings/document.lm2#L68878)

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\NC_RO_put_vara(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; value := input_value; arg6 := input_arg6)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [netcdf_dispatch.h.in:179](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L179)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_2a9b435e0f2014c0).

- [`document\netcdf\nc_put_vara`](../../docs/core_catalog/bindings/document.lm2#L67445)

  Напишите array значений.

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\nc_put_vara(ncid := input_ncid; varid := input_varid; startp := input_startp; countp := input_countp; op := input_op)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [netcdf.h:913](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L913) · [netcdf.h:915](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L915)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_c839cd27849faf59).

- [`document\netcdf\nc_put_vara_double`](../../docs/core_catalog/bindings/document.lm2#L68986)

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\nc_put_vara_double(ncid := input_ncid; varid := input_varid; startp := input_startp; countp := input_countp; op := input_op)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [netcdf.h:1435](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1435)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_db39e07f68c68dfa).

- [`document\netcdf\nc_put_vara_float`](../../docs/core_catalog/bindings/document.lm2#L68253)

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\nc_put_vara_float(ncid := input_ncid; varid := input_varid; startp := input_startp; countp := input_countp; op := input_op)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [netcdf.h:1427](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1427)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_2879f84372d9381a).

- [`document\netcdf\nc_put_vara_int`](../../docs/core_catalog/bindings/document.lm2#L67426)

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\nc_put_vara_int(ncid := input_ncid; varid := input_varid; startp := input_startp; countp := input_countp; op := input_op)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [netcdf.h:1411](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1411)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_41e96f4e4d6a1f0c).

- [`document\netcdf\nc_put_vara_long`](../../docs/core_catalog/bindings/document.lm2#L68444)

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\nc_put_vara_long(ncid := input_ncid; varid := input_varid; startp := input_startp; countp := input_countp; op := input_op)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [netcdf.h:1419](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1419)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_37698ac5061b2777).

- [`document\netcdf\nc_put_vara_longlong`](../../docs/core_catalog/bindings/document.lm2#L68502)

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\nc_put_vara_longlong(ncid := input_ncid; varid := input_varid; startp := input_startp; countp := input_countp; op := input_op)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [netcdf.h:1459](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1459)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_bdcb7fab8a1299e1).

- [`document\netcdf\nc_put_vara_schar`](../../docs/core_catalog/bindings/document.lm2#L67323)

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\nc_put_vara_schar(ncid := input_ncid; varid := input_varid; startp := input_startp; countp := input_countp; op := input_op)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [netcdf.h:1395](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1395)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_580e5594aefd24d9).

- [`document\netcdf\nc_put_vara_short`](../../docs/core_catalog/bindings/document.lm2#L69057)

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\nc_put_vara_short(ncid := input_ncid; varid := input_varid; startp := input_startp; countp := input_countp; op := input_op)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [netcdf.h:1403](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1403)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_04cf3ef355159d95).

- [`document\netcdf\nc_put_vara_string`](../../docs/core_catalog/bindings/document.lm2#L69159)

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\nc_put_vara_string(ncid := input_ncid; varid := input_varid; startp := input_startp; countp := input_countp; op := input_op)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [netcdf.h:1475](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1475)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_07f58ba0a17c0142).

- [`document\netcdf\nc_put_vara_text`](../../docs/core_catalog/bindings/document.lm2#L67717)

  Начать {put,get}_vara

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\nc_put_vara_text(ncid := input_ncid; varid := input_varid; startp := input_startp; countp := input_countp; op := input_op)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [netcdf.h:1376](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1376) · [netcdf.h:1379](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1379)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_e759c4be5d2e7508).

- [`document\netcdf\nc_put_vara_ubyte`](../../docs/core_catalog/bindings/document.lm2#L68126)

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\nc_put_vara_ubyte(ncid := input_ncid; varid := input_varid; startp := input_startp; countp := input_countp; op := input_op)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [netcdf.h:1915](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1915)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_63fc7bedf91e7e6d).

- [`document\netcdf\nc_put_vara_uchar`](../../docs/core_catalog/bindings/document.lm2#L68135)

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\nc_put_vara_uchar(ncid := input_ncid; varid := input_varid; startp := input_startp; countp := input_countp; op := input_op)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [netcdf.h:1387](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1387)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_7456a781804fc3fe).

- [`document\netcdf\nc_put_vara_uint`](../../docs/core_catalog/bindings/document.lm2#L67493)

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\nc_put_vara_uint(ncid := input_ncid; varid := input_varid; startp := input_startp; countp := input_countp; op := input_op)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [netcdf.h:1451](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1451)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_e79a39c52e3c98a4).

- [`document\netcdf\nc_put_vara_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L68402)

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\nc_put_vara_ulonglong(ncid := input_ncid; varid := input_varid; startp := input_startp; countp := input_countp; op := input_op)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [netcdf.h:1467](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1467)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_16f535464358e122).

- [`document\netcdf\nc_put_vara_ushort`](../../docs/core_catalog/bindings/document.lm2#L67554)

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\nc_put_vara_ushort(ncid := input_ncid; varid := input_varid; startp := input_startp; countp := input_countp; op := input_op)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [netcdf.h:1443](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1443)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_3c567c40cf6750d0).

- [`document\netcdf\ncmpi_bput_vara`](../../docs/core_catalog/bindings/document.lm2#L76667)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_vara(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; op := input_op; bufcount := input_bufcount; buftype := input_buftype; req := input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2735](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2735)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_9ca7a8b9c1f8f829).

- [`document\netcdf\ncmpi_bput_vara_double`](../../docs/core_catalog/bindings/document.lm2#L76352)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_vara_double(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; op := input_op; req := input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2760](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2760)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_fe6178f3366f5f94).

- [`document\netcdf\ncmpi_bput_vara_float`](../../docs/core_catalog/bindings/document.lm2#L74374)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_vara_float(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; op := input_op; req := input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2756](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2756)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_f8e02ec5f3a07220).

- [`document\netcdf\ncmpi_bput_vara_int`](../../docs/core_catalog/bindings/document.lm2#L75493)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_vara_int(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; op := input_op; req := input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2752](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2752)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_f976fe3ceda9f68e).

- [`document\netcdf\ncmpi_bput_vara_long`](../../docs/core_catalog/bindings/document.lm2#L74455)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_vara_long(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; op := input_op; req := input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2824](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2824)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_dccddb57c7b3892e).

- [`document\netcdf\ncmpi_bput_vara_longlong`](../../docs/core_catalog/bindings/document.lm2#L75577)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_vara_longlong(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; op := input_op; req := input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2764](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2764)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_6c5340f1a4ecd6e4).

- [`document\netcdf\ncmpi_bput_vara_schar`](../../docs/core_catalog/bindings/document.lm2#L78406)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_vara_schar(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; op := input_op; req := input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2740](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2740)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_df6cffa322f78176).

- [`document\netcdf\ncmpi_bput_vara_short`](../../docs/core_catalog/bindings/document.lm2#L78668)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_vara_short(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; op := input_op; req := input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2748](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2748)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_a491cc9affebf042).

- [`document\netcdf\ncmpi_bput_vara_text`](../../docs/core_catalog/bindings/document.lm2#L76700)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_vara_text(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; op := input_op; req := input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2744](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2744)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_17ec7d33e3de1475).

- [`document\netcdf\ncmpi_bput_vara_uchar`](../../docs/core_catalog/bindings/document.lm2#L73820)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_vara_uchar(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; op := input_op; req := input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2812](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2812)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_37df0793dba63f20).

- [`document\netcdf\ncmpi_bput_vara_uint`](../../docs/core_catalog/bindings/document.lm2#L74031)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_vara_uint(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; op := input_op; req := input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2820](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2820)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_01b4f6891d726aef).

- [`document\netcdf\ncmpi_bput_vara_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L74302)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_vara_ulonglong(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; op := input_op; req := input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2828](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2828)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_0e849d8fad15bba3).

- [`document\netcdf\ncmpi_bput_vara_ushort`](../../docs/core_catalog/bindings/document.lm2#L76827)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_vara_ushort(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; op := input_op; req := input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2816](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2816)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_ca0c10b91cbb7220).

- [`document\netcdf\ncmpi_iput_vara`](../../docs/core_catalog/bindings/document.lm2#L76680)

  Начать {iput,iget,bput}_vara

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_vara(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; op := input_op; bufcount := input_bufcount; buftype := input_buftype; req := input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2666](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2666) · [pnetcdf.h.in:2669](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2669)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_3bc5df134be2ac0f).

- [`document\netcdf\ncmpi_iput_vara_double`](../../docs/core_catalog/bindings/document.lm2#L76362)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_vara_double(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; op := input_op; req := input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2694](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2694)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_b520fc7cec1ecf09).

- [`document\netcdf\ncmpi_iput_vara_float`](../../docs/core_catalog/bindings/document.lm2#L74384)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_vara_float(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; op := input_op; req := input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2690](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2690)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_5132b6c508d7674e).

- [`document\netcdf\ncmpi_iput_vara_int`](../../docs/core_catalog/bindings/document.lm2#L75503)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_vara_int(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; op := input_op; req := input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2686](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2686)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_73a38b82e2d74157).

- [`document\netcdf\ncmpi_iput_vara_long`](../../docs/core_catalog/bindings/document.lm2#L74465)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_vara_long(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; op := input_op; req := input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2783](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2783)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_0bab6108cb44c3cf).

- [`document\netcdf\ncmpi_iput_vara_longlong`](../../docs/core_catalog/bindings/document.lm2#L75587)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_vara_longlong(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; op := input_op; req := input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2698](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2698)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_fa47e0762a88dee0).

- [`document\netcdf\ncmpi_iput_vara_schar`](../../docs/core_catalog/bindings/document.lm2#L78416)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_vara_schar(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; op := input_op; req := input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2674](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2674)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_b4c773066ac9b997).

- [`document\netcdf\ncmpi_iput_vara_short`](../../docs/core_catalog/bindings/document.lm2#L78678)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_vara_short(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; op := input_op; req := input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2682](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2682)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_f5b5950f917fb5b3).

- [`document\netcdf\ncmpi_iput_vara_text`](../../docs/core_catalog/bindings/document.lm2#L76710)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_vara_text(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; op := input_op; req := input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2678](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2678)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_397b04466ed8e9b2).

- [`document\netcdf\ncmpi_iput_vara_uchar`](../../docs/core_catalog/bindings/document.lm2#L73831)

  type пропуска: uchar, ubyte, ushort, uint, long, ulonglong string.

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_vara_uchar(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; op := input_op; req := input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2768](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2768) · [pnetcdf.h.in:2771](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2771)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_a7fef58c33f7351b).

- [`document\netcdf\ncmpi_iput_vara_uint`](../../docs/core_catalog/bindings/document.lm2#L74041)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_vara_uint(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; op := input_op; req := input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2779](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2779)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_00919b6beadb550c).

- [`document\netcdf\ncmpi_iput_vara_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L74312)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_vara_ulonglong(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; op := input_op; req := input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2787](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2787)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_4024064b9c7c710f).

- [`document\netcdf\ncmpi_iput_vara_ushort`](../../docs/core_catalog/bindings/document.lm2#L76837)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_vara_ushort(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; op := input_op; req := input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2775](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2775)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_533b3c55e88076bb).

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

- [`document\netcdf\nc_put_vars`](../../docs/core_catalog/bindings/document.lm2#L68327)

  Запишите фрагменты array значений.

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\nc_put_vars(ncid := input_ncid; varid := input_varid; startp := input_startp; countp := input_countp; stridep := input_stridep; op := input_op)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [netcdf.h:923](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L923) · [netcdf.h:925](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L925)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_cbe044c35f1a5049).

- [`document\netcdf\nc_put_vars_double`](../../docs/core_catalog/bindings/document.lm2#L67870)

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\nc_put_vars_double(ncid := input_ncid; varid := input_varid; startp := input_startp; countp := input_countp; stridep := input_stridep; op := input_op)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [netcdf.h:1556](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1556)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_5d4cd1806a999c41).

- [`document\netcdf\nc_put_vars_float`](../../docs/core_catalog/bindings/document.lm2#L69367)

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\nc_put_vars_float(ncid := input_ncid; varid := input_varid; startp := input_startp; countp := input_countp; stridep := input_stridep; op := input_op)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [netcdf.h:1546](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1546)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_1679ba527cf90511).

- [`document\netcdf\nc_put_vars_int`](../../docs/core_catalog/bindings/document.lm2#L68838)

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\nc_put_vars_int(ncid := input_ncid; varid := input_varid; startp := input_startp; countp := input_countp; stridep := input_stridep; op := input_op)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [netcdf.h:1526](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1526)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_5eed9b0e07b8eebc).

- [`document\netcdf\nc_put_vars_long`](../../docs/core_catalog/bindings/document.lm2#L68070)

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\nc_put_vars_long(ncid := input_ncid; varid := input_varid; startp := input_startp; countp := input_countp; stridep := input_stridep; op := input_op)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [netcdf.h:1536](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1536)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_785bd341612e8110).

- [`document\netcdf\nc_put_vars_longlong`](../../docs/core_catalog/bindings/document.lm2#L69077)

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\nc_put_vars_longlong(ncid := input_ncid; varid := input_varid; startp := input_startp; countp := input_countp; stridep := input_stridep; op := input_op)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [netcdf.h:1586](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1586)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_4a27ddb5070b4ab1).

- [`document\netcdf\nc_put_vars_schar`](../../docs/core_catalog/bindings/document.lm2#L69269)

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\nc_put_vars_schar(ncid := input_ncid; varid := input_varid; startp := input_startp; countp := input_countp; stridep := input_stridep; op := input_op)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [netcdf.h:1506](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1506)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_55a7138402b39aed).

- [`document\netcdf\nc_put_vars_short`](../../docs/core_catalog/bindings/document.lm2#L68484)

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\nc_put_vars_short(ncid := input_ncid; varid := input_varid; startp := input_startp; countp := input_countp; stridep := input_stridep; op := input_op)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [netcdf.h:1516](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1516)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_37079110469ab295).

- [`document\netcdf\nc_put_vars_string`](../../docs/core_catalog/bindings/document.lm2#L69006)

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\nc_put_vars_string(ncid := input_ncid; varid := input_varid; startp := input_startp; countp := input_countp; stridep := input_stridep; op := input_op)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [netcdf.h:1606](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1606)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_ab2d03b39bb6276f).

- [`document\netcdf\nc_put_vars_text`](../../docs/core_catalog/bindings/document.lm2#L68715)

  Начать {put,get}_vars

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\nc_put_vars_text(ncid := input_ncid; varid := input_varid; startp := input_startp; countp := input_countp; stridep := input_stridep; op := input_op)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [netcdf.h:1483](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1483) · [netcdf.h:1486](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1486)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_e7f60fbf9747d967).

- [`document\netcdf\nc_put_vars_ubyte`](../../docs/core_catalog/bindings/document.lm2#L67465)

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\nc_put_vars_ubyte(ncid := input_ncid; varid := input_varid; startp := input_startp; countp := input_countp; stridep := input_stridep; op := input_op)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [netcdf.h:1921](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1921)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_b4e6abba1cea451b).

- [`document\netcdf\nc_put_vars_uchar`](../../docs/core_catalog/bindings/document.lm2#L67475)

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\nc_put_vars_uchar(ncid := input_ncid; varid := input_varid; startp := input_startp; countp := input_countp; stridep := input_stridep; op := input_op)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [netcdf.h:1496](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1496)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_ab18b33c1b4f2f53).

- [`document\netcdf\nc_put_vars_uint`](../../docs/core_catalog/bindings/document.lm2#L68464)

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\nc_put_vars_uint(ncid := input_ncid; varid := input_varid; startp := input_startp; countp := input_countp; stridep := input_stridep; op := input_op)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [netcdf.h:1576](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1576)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_18b6ad228f421465).

- [`document\netcdf\nc_put_vars_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L67513)

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\nc_put_vars_ulonglong(ncid := input_ncid; varid := input_varid; startp := input_startp; countp := input_countp; stridep := input_stridep; op := input_op)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [netcdf.h:1596](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1596)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_7ade7ed717bf1a98).

- [`document\netcdf\nc_put_vars_ushort`](../../docs/core_catalog/bindings/document.lm2#L68538)

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\nc_put_vars_ushort(ncid := input_ncid; varid := input_varid; startp := input_startp; countp := input_countp; stridep := input_stridep; op := input_op)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [netcdf.h:1566](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1566)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_5a559ab4e30553f6).

- [`document\netcdf\ncmpi_bput_vars`](../../docs/core_catalog/bindings/document.lm2#L77790)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_vars(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; stride := input_stride; op := input_op; bufcount := input_bufcount; buftype := input_buftype; req := input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2920](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2920)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_81f4d009e1335d4d).

- [`document\netcdf\ncmpi_bput_vars_double`](../../docs/core_catalog/bindings/document.lm2#L78233)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_vars_double(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; stride := input_stride; op := input_op; req := input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2951](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2951)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_e0a6b3b81f3cf158).

- [`document\netcdf\ncmpi_bput_vars_float`](../../docs/core_catalog/bindings/document.lm2#L78266)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_vars_float(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; stride := input_stride; op := input_op; req := input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2946](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2946)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_451e0d80a75544e6).

- [`document\netcdf\ncmpi_bput_vars_int`](../../docs/core_catalog/bindings/document.lm2#L75412)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_vars_int(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; stride := input_stride; op := input_op; req := input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2941](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2941)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_16d128fa8fe051f0).

- [`document\netcdf\ncmpi_bput_vars_long`](../../docs/core_catalog/bindings/document.lm2#L75168)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_vars_long(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; stride := input_stride; op := input_op; req := input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:3029](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3029)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_4cef4d903833badf).

- [`document\netcdf\ncmpi_bput_vars_longlong`](../../docs/core_catalog/bindings/document.lm2#L77160)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_vars_longlong(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; stride := input_stride; op := input_op; req := input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2956](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2956)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_476677ef96c78eae).

- [`document\netcdf\ncmpi_bput_vars_schar`](../../docs/core_catalog/bindings/document.lm2#L74547)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_vars_schar(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; stride := input_stride; op := input_op; req := input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2926](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2926)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_b8122db79851d2a6).

- [`document\netcdf\ncmpi_bput_vars_short`](../../docs/core_catalog/bindings/document.lm2#L74087)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_vars_short(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; stride := input_stride; op := input_op; req := input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2936](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2936)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_fc61fc9766523df0).

- [`document\netcdf\ncmpi_bput_vars_text`](../../docs/core_catalog/bindings/document.lm2#L77567)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_vars_text(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; stride := input_stride; op := input_op; req := input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2931](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2931)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_a98b1033c286c4b5).

- [`document\netcdf\ncmpi_bput_vars_uchar`](../../docs/core_catalog/bindings/document.lm2#L75824)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_vars_uchar(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; stride := input_stride; op := input_op; req := input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:3014](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3014)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_b387de7ec3ba1427).

- [`document\netcdf\ncmpi_bput_vars_uint`](../../docs/core_catalog/bindings/document.lm2#L76030)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_vars_uint(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; stride := input_stride; op := input_op; req := input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:3024](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3024)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_7f181af7901640b0).

- [`document\netcdf\ncmpi_bput_vars_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L78700)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_vars_ulonglong(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; stride := input_stride; op := input_op; req := input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:3034](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3034)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_683175096c5a5189).

- [`document\netcdf\ncmpi_bput_vars_ushort`](../../docs/core_catalog/bindings/document.lm2#L74424)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_vars_ushort(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; stride := input_stride; op := input_op; req := input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:3019](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3019)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_65baa80daaa3ce76).

- [`document\netcdf\ncmpi_iput_vars`](../../docs/core_catalog/bindings/document.lm2#L77804)

  Начать {iput,iget,bput}_vars

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_vars(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; stride := input_stride; op := input_op; bufcount := input_bufcount; buftype := input_buftype; req := input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2836](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2836) · [pnetcdf.h.in:2839](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2839)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_a89aa74bf22da588).

- [`document\netcdf\ncmpi_iput_vars_double`](../../docs/core_catalog/bindings/document.lm2#L78244)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_vars_double(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; stride := input_stride; op := input_op; req := input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2870](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2870)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_e4ad294d55bc9885).

- [`document\netcdf\ncmpi_iput_vars_float`](../../docs/core_catalog/bindings/document.lm2#L78277)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_vars_float(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; stride := input_stride; op := input_op; req := input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2865](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2865)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_3af78c316b400c0c).

- [`document\netcdf\ncmpi_iput_vars_int`](../../docs/core_catalog/bindings/document.lm2#L75423)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_vars_int(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; stride := input_stride; op := input_op; req := input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2860](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2860)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_3eb507d744c61b66).

- [`document\netcdf\ncmpi_iput_vars_long`](../../docs/core_catalog/bindings/document.lm2#L75179)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_vars_long(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; stride := input_stride; op := input_op; req := input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2979](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2979)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_9ec8219ce40f6e1e).

- [`document\netcdf\ncmpi_iput_vars_longlong`](../../docs/core_catalog/bindings/document.lm2#L77171)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_vars_longlong(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; stride := input_stride; op := input_op; req := input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2875](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2875)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_3c411446a6252c2a).

- [`document\netcdf\ncmpi_iput_vars_schar`](../../docs/core_catalog/bindings/document.lm2#L74558)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_vars_schar(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; stride := input_stride; op := input_op; req := input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2845](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2845)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_c6bf903e4530f505).

- [`document\netcdf\ncmpi_iput_vars_short`](../../docs/core_catalog/bindings/document.lm2#L74098)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_vars_short(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; stride := input_stride; op := input_op; req := input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2855](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2855)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_6ac3e7c0dd5b8f00).

- [`document\netcdf\ncmpi_iput_vars_text`](../../docs/core_catalog/bindings/document.lm2#L77578)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_vars_text(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; stride := input_stride; op := input_op; req := input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2850](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2850)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_18f6036896c9a662).

- [`document\netcdf\ncmpi_iput_vars_uchar`](../../docs/core_catalog/bindings/document.lm2#L75836)

  type пропуска: uchar, ubyte, ushort, uint, long, ulonglong string.

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_vars_uchar(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; stride := input_stride; op := input_op; req := input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2961](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2961) · [pnetcdf.h.in:2964](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2964)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_a18293b6f2a0599c).

- [`document\netcdf\ncmpi_iput_vars_uint`](../../docs/core_catalog/bindings/document.lm2#L76041)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_vars_uint(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; stride := input_stride; op := input_op; req := input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2974](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2974)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_f596b76f3fcf2ca0).

- [`document\netcdf\ncmpi_iput_vars_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L78711)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_vars_ulonglong(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; stride := input_stride; op := input_op; req := input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2984](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2984)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_4973bd3e57d0d5ea).

- [`document\netcdf\ncmpi_iput_vars_ushort`](../../docs/core_catalog/bindings/document.lm2#L74435)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_vars_ushort(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; stride := input_stride; op := input_op; req := input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2969](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2969)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_f314eb337f4d9cde).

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

- [`document\netcdf\NC_NOTNC3_put_varm`](../../docs/core_catalog/bindings/document.lm2#L68235)

  Эта function делает что-либо только для файлов netcdf-3.

  **Результат:** ::NC_ENOTNC3 Не является файлом классического format netCDF.

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\NC_NOTNC3_put_varm(ncid := input_ncid; varid := input_varid; start := input_start; edges := input_edges; stride := input_stride; imapp := input_imapp; value0 := input_value0; memtype := input_memtype)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [dnotnc3.c:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dnotnc3.c#L35) · [netcdf_dispatch.h.in:246](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L246)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_e4bdd0f8ad60c9ba).

- [`document\netcdf\nc_put_varm`](../../docs/core_catalog/bindings/document.lm2#L67536)

  Запишите сопоставленные фрагменты array значений.

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\nc_put_varm(ncid := input_ncid; varid := input_varid; startp := input_startp; countp := input_countp; stridep := input_stridep; imapp := input_imapp; op := input_op)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [netcdf.h:935](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L935) · [netcdf.h:937](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L937)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_6d48329350e69b9e).

- [`document\netcdf\nc_put_varm_double`](../../docs/core_catalog/bindings/document.lm2#L67698)

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\nc_put_varm_double(ncid := input_ncid; varid := input_varid; startp := input_startp; countp := input_countp; stridep := input_stridep; imapp := input_imapp; op := input_op)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [netcdf.h:1689](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1689)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_1427550fef33cabf).

- [`document\netcdf\nc_put_varm_float`](../../docs/core_catalog/bindings/document.lm2#L67265)

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\nc_put_varm_float(ncid := input_ncid; varid := input_varid; startp := input_startp; countp := input_countp; stridep := input_stridep; imapp := input_imapp; op := input_op)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [netcdf.h:1679](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1679)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_524bf85180a8e6d4).

- [`document\netcdf\nc_put_varm_int`](../../docs/core_catalog/bindings/document.lm2#L68108)

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\nc_put_varm_int(ncid := input_ncid; varid := input_varid; startp := input_startp; countp := input_countp; stridep := input_stridep; imapp := input_imapp; op := input_op)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [netcdf.h:1659](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1659)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_60016076b4bbc8a6).

- [`document\netcdf\nc_put_varm_long`](../../docs/core_catalog/bindings/document.lm2#L68191)

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\nc_put_varm_long(ncid := input_ncid; varid := input_varid; startp := input_startp; countp := input_countp; stridep := input_stridep; imapp := input_imapp; op := input_op)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [netcdf.h:1669](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1669)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_ffb52f692b54d4e0).

- [`document\netcdf\nc_put_varm_longlong`](../../docs/core_catalog/bindings/document.lm2#L69197)

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\nc_put_varm_longlong(ncid := input_ncid; varid := input_varid; startp := input_startp; countp := input_countp; stridep := input_stridep; imapp := input_imapp; op := input_op)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [netcdf.h:1719](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1719)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_58d8832afaedb96f).

- [`document\netcdf\nc_put_varm_schar`](../../docs/core_catalog/bindings/document.lm2#L67957)

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\nc_put_varm_schar(ncid := input_ncid; varid := input_varid; startp := input_startp; countp := input_countp; stridep := input_stridep; imapp := input_imapp; op := input_op)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [netcdf.h:1639](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1639)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_175f4b593dea77ad).

- [`document\netcdf\nc_put_varm_short`](../../docs/core_catalog/bindings/document.lm2#L69141)

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\nc_put_varm_short(ncid := input_ncid; varid := input_varid; startp := input_startp; countp := input_countp; stridep := input_stridep; imapp := input_imapp; op := input_op)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [netcdf.h:1649](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1649)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_31ae203d94245f99).

- [`document\netcdf\nc_put_varm_string`](../../docs/core_catalog/bindings/document.lm2#L68560)

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\nc_put_varm_string(ncid := input_ncid; varid := input_varid; startp := input_startp; countp := input_countp; stridep := input_stridep; imapp := input_imapp; op := input_op)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [netcdf.h:1739](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1739)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_e6e62221957414c9).

- [`document\netcdf\nc_put_varm_text`](../../docs/core_catalog/bindings/document.lm2#L68366)

  Начать {put,get}_varm

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\nc_put_varm_text(ncid := input_ncid; varid := input_varid; startp := input_startp; countp := input_countp; stridep := input_stridep; imapp := input_imapp; op := input_op)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [netcdf.h:1616](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1616) · [netcdf.h:1619](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1619)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_54c7354e2366437e).

- [`document\netcdf\nc_put_varm_ubyte`](../../docs/core_catalog/bindings/document.lm2#L67979)

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\nc_put_varm_ubyte(ncid := input_ncid; varid := input_varid; startp := input_startp; countp := input_countp; stridep := input_stridep; imapp := input_imapp; op := input_op)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [netcdf.h:1929](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1929)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_85a7c08085c194a3).

- [`document\netcdf\nc_put_varm_uchar`](../../docs/core_catalog/bindings/document.lm2#L67990)

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\nc_put_varm_uchar(ncid := input_ncid; varid := input_varid; startp := input_startp; countp := input_countp; stridep := input_stridep; imapp := input_imapp; op := input_op)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [netcdf.h:1629](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1629)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_f84c178b3dcc7273).

- [`document\netcdf\nc_put_varm_uint`](../../docs/core_catalog/bindings/document.lm2#L69119)

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\nc_put_varm_uint(ncid := input_ncid; varid := input_varid; startp := input_startp; countp := input_countp; stridep := input_stridep; imapp := input_imapp; op := input_op)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [netcdf.h:1709](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1709)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_4561601d1b3a8a95).

- [`document\netcdf\nc_put_varm_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L69307)

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\nc_put_varm_ulonglong(ncid := input_ncid; varid := input_varid; startp := input_startp; countp := input_countp; stridep := input_stridep; imapp := input_imapp; op := input_op)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [netcdf.h:1729](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1729)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_260a51b0ca474002).

- [`document\netcdf\nc_put_varm_ushort`](../../docs/core_catalog/bindings/document.lm2#L67780)

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\nc_put_varm_ushort(ncid := input_ncid; varid := input_varid; startp := input_startp; countp := input_countp; stridep := input_stridep; imapp := input_imapp; op := input_op)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [netcdf.h:1699](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1699)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_9e1dcccbf8c75443).

- [`document\netcdf\ncmpi_bput_varm`](../../docs/core_catalog/bindings/document.lm2#L78371)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_varm(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; stride := input_stride; imap := input_imap; op := input_op; bufcount := input_bufcount; buftype := input_buftype; req := input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:3128](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3128)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_72120e885fe2f110).

- [`document\netcdf\ncmpi_bput_varm_double`](../../docs/core_catalog/bindings/document.lm2#L74887)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_varm_double(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; stride := input_stride; imap := input_imap; op := input_op; req := input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:3159](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3159)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_e74429780c8db077).

- [`document\netcdf\ncmpi_bput_varm_float`](../../docs/core_catalog/bindings/document.lm2#L75647)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_varm_float(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; stride := input_stride; imap := input_imap; op := input_op; req := input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:3154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3154)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_88e121230bbf6071).

- [`document\netcdf\ncmpi_bput_varm_int`](../../docs/core_catalog/bindings/document.lm2#L78301)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_varm_int(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; stride := input_stride; imap := input_imap; op := input_op; req := input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:3149](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3149)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_0e5b706cecaad9e1).

- [`document\netcdf\ncmpi_bput_varm_long`](../../docs/core_catalog/bindings/document.lm2#L77500)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_varm_long(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; stride := input_stride; imap := input_imap; op := input_op; req := input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:3241](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3241)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_173d0afbc482baf6).

- [`document\netcdf\ncmpi_bput_varm_longlong`](../../docs/core_catalog/bindings/document.lm2#L74923)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_varm_longlong(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; stride := input_stride; imap := input_imap; op := input_op; req := input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:3164](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3164)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_59bbd7fb05a342c6).

- [`document\netcdf\ncmpi_bput_varm_schar`](../../docs/core_catalog/bindings/document.lm2#L76492)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_varm_schar(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; stride := input_stride; imap := input_imap; op := input_op; req := input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:3134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3134)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_3eee8af9099d1860).

- [`document\netcdf\ncmpi_bput_varm_short`](../../docs/core_catalog/bindings/document.lm2#L74582)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_varm_short(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; stride := input_stride; imap := input_imap; op := input_op; req := input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:3144](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3144)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_dd50f35baa9e1186).

- [`document\netcdf\ncmpi_bput_varm_text`](../../docs/core_catalog/bindings/document.lm2#L75611)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_varm_text(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; stride := input_stride; imap := input_imap; op := input_op; req := input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:3139](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3139)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_7851fe71417a62a2).

- [`document\netcdf\ncmpi_bput_varm_uchar`](../../docs/core_catalog/bindings/document.lm2#L76455)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_varm_uchar(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; stride := input_stride; imap := input_imap; op := input_op; req := input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:3223](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3223)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_b8b42c7e6b0b1067).

- [`document\netcdf\ncmpi_bput_varm_uint`](../../docs/core_catalog/bindings/document.lm2#L76386)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_varm_uint(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; stride := input_stride; imap := input_imap; op := input_op; req := input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:3235](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3235)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_75779c0b5b87360c).

- [`document\netcdf\ncmpi_bput_varm_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L76914)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_varm_ulonglong(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; stride := input_stride; imap := input_imap; op := input_op; req := input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:3246](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3246)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_7e392ba4b673010f).

- [`document\netcdf\ncmpi_bput_varm_ushort`](../../docs/core_catalog/bindings/document.lm2#L77309)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_varm_ushort(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; stride := input_stride; imap := input_imap; op := input_op; req := input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:3229](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3229)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_6592220b351ccedc).

- [`document\netcdf\ncmpi_iput_varm`](../../docs/core_catalog/bindings/document.lm2#L78386)

  Начать {iput,iget,bput}_varm

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_varm(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; stride := input_stride; imap := input_imap; op := input_op; bufcount := input_bufcount; buftype := input_buftype; req := input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:3042](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3042) · [pnetcdf.h.in:3045](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3045)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_f14d13823e960fcb).

- [`document\netcdf\ncmpi_iput_varm_double`](../../docs/core_catalog/bindings/document.lm2#L74899)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_varm_double(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; stride := input_stride; imap := input_imap; op := input_op; req := input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:3077](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3077)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_9062faf86811986e).

- [`document\netcdf\ncmpi_iput_varm_float`](../../docs/core_catalog/bindings/document.lm2#L75659)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_varm_float(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; stride := input_stride; imap := input_imap; op := input_op; req := input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:3072](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3072)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_9972d62d98659cef).

- [`document\netcdf\ncmpi_iput_varm_int`](../../docs/core_catalog/bindings/document.lm2#L78313)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_varm_int(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; stride := input_stride; imap := input_imap; op := input_op; req := input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:3067](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3067)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_c173c77e4fa37f3d).

- [`document\netcdf\ncmpi_iput_varm_long`](../../docs/core_catalog/bindings/document.lm2#L77512)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_varm_long(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; stride := input_stride; imap := input_imap; op := input_op; req := input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:3187](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3187)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_99df27f8d3f2b2fa).

- [`document\netcdf\ncmpi_iput_varm_longlong`](../../docs/core_catalog/bindings/document.lm2#L74935)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_varm_longlong(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; stride := input_stride; imap := input_imap; op := input_op; req := input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:3082](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3082)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_8765d449d0a3e12f).

- [`document\netcdf\ncmpi_iput_varm_schar`](../../docs/core_catalog/bindings/document.lm2#L76504)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_varm_schar(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; stride := input_stride; imap := input_imap; op := input_op; req := input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:3051](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3051)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_399ef0ea3e97df79).

- [`document\netcdf\ncmpi_iput_varm_short`](../../docs/core_catalog/bindings/document.lm2#L74594)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_varm_short(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; stride := input_stride; imap := input_imap; op := input_op; req := input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:3062](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3062)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_a18d414551dfa268).

- [`document\netcdf\ncmpi_iput_varm_text`](../../docs/core_catalog/bindings/document.lm2#L75623)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_varm_text(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; stride := input_stride; imap := input_imap; op := input_op; req := input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:3057](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3057)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_c205a40b29f96c2a).

- [`document\netcdf\ncmpi_iput_varm_uchar`](../../docs/core_catalog/bindings/document.lm2#L76468)

  type пропуска: uchar, ubyte, ushort, uint, long, ulonglong string.

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_varm_uchar(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; stride := input_stride; imap := input_imap; op := input_op; req := input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:3169](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3169) · [pnetcdf.h.in:3172](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3172)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_39a0f3a42032abbe).

- [`document\netcdf\ncmpi_iput_varm_uint`](../../docs/core_catalog/bindings/document.lm2#L76398)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_varm_uint(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; stride := input_stride; imap := input_imap; op := input_op; req := input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:3182](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3182)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_835ecadd2c6d0555).

- [`document\netcdf\ncmpi_iput_varm_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L76926)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_varm_ulonglong(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; stride := input_stride; imap := input_imap; op := input_op; req := input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:3192](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3192)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_01f5f9975ae81e52).

- [`document\netcdf\ncmpi_iput_varm_ushort`](../../docs/core_catalog/bindings/document.lm2#L77321)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_varm_ushort(ncid := input_ncid; varid := input_varid; start := input_start; count := input_count; stride := input_stride; imap := input_imap; op := input_op; req := input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:3177](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L3177)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_2a8691f3d2d09c94).

### Вся переменная

Варианты с _all в PnetCDF являются коллективными; iget/iput возвращают запрос для последующего завершения.

| Аргументы | Назначение и использование |
| --- | --- |
| `ncid`, `varid` | Идентификатор файла/группы и, при работе с данными, переменной. Суффиксы in/out различают источник и назначение копирования. |
| `op` | Источник записи: буфер значений или массив буферов. Типизированный вариант задаёт представление исходных элементов в памяти. |
| `bufcount`, `buftype` | Обобщённый PnetCDF-интерфейс описывает память количеством и MPI datatype; filetype задаёт расположение данных в файле для vard. |
| `req` | Получает идентификатор неблокирующего запроса. Его передают wait/wait_all; используемый запросом буфер сохраняют до завершения. |

- [`document\netcdf\nc_put_var`](../../docs/core_catalog/bindings/document.lm2#L69461)

  Напишите целую переменную любого type.

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\nc_put_var(ncid := input_ncid; varid := input_varid; op := input_op)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [netcdf.h:896](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L896) · [netcdf.h:898](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L898)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_fbb74916c051a8c7).

- [`document\netcdf\nc_put_var_double`](../../docs/core_catalog/bindings/document.lm2#L66850)

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\nc_put_var_double(ncid := input_ncid; varid := input_varid; op := input_op)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [netcdf.h:1794](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1794)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_1242e5a89d5a12ff).

- [`document\netcdf\nc_put_var_float`](../../docs/core_catalog/bindings/document.lm2#L66864)

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\nc_put_var_float(ncid := input_ncid; varid := input_varid; op := input_op)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [netcdf.h:1788](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1788)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_c0b6619bd583fc5b).

- [`document\netcdf\nc_put_var_int`](../../docs/core_catalog/bindings/document.lm2#L66878)

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\nc_put_var_int(ncid := input_ncid; varid := input_varid; op := input_op)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [netcdf.h:1776](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1776)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_2efa108038890ad2).

- [`document\netcdf\nc_put_var_long`](../../docs/core_catalog/bindings/document.lm2#L67035)

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\nc_put_var_long(ncid := input_ncid; varid := input_varid; op := input_op)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [netcdf.h:1782](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1782)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_ecc50dd14c949114).

- [`document\netcdf\nc_put_var_longlong`](../../docs/core_catalog/bindings/document.lm2#L67066)

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\nc_put_var_longlong(ncid := input_ncid; varid := input_varid; op := input_op)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [netcdf.h:1812](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1812)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_7006effbc3cf1be1).

- [`document\netcdf\nc_put_var_schar`](../../docs/core_catalog/bindings/document.lm2#L67094)

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\nc_put_var_schar(ncid := input_ncid; varid := input_varid; op := input_op)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [netcdf.h:1764](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1764)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_475a97cb4a6fdeaa).

- [`document\netcdf\nc_put_var_short`](../../docs/core_catalog/bindings/document.lm2#L67080)

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\nc_put_var_short(ncid := input_ncid; varid := input_varid; op := input_op)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [netcdf.h:1770](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1770)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_ac76c64d3b9296dd).

- [`document\netcdf\nc_put_var_string`](../../docs/core_catalog/bindings/document.lm2#L66836)

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\nc_put_var_string(ncid := input_ncid; varid := input_varid; op := input_op)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [netcdf.h:1824](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1824)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_f740ee1176140d21).

- [`document\netcdf\nc_put_var_text`](../../docs/core_catalog/bindings/document.lm2#L66564)

  Начать {put,get}_var

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\nc_put_var_text(ncid := input_ncid; varid := input_varid; op := input_op)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [netcdf.h:1749](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1749) · [netcdf.h:1752](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1752)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_5890863367ed3b36).

- [`document\netcdf\nc_put_var_ubyte`](../../docs/core_catalog/bindings/document.lm2#L69397)

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\nc_put_var_ubyte(ncid := input_ncid; varid := input_varid; op := input_op)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [netcdf.h:1937](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1937)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_c8b8bccd2667545f).

- [`document\netcdf\nc_put_var_uchar`](../../docs/core_catalog/bindings/document.lm2#L69404)

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\nc_put_var_uchar(ncid := input_ncid; varid := input_varid; op := input_op)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [netcdf.h:1758](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1758)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_35f6559489961d68).

- [`document\netcdf\nc_put_var_uint`](../../docs/core_catalog/bindings/document.lm2#L69418)

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\nc_put_var_uint(ncid := input_ncid; varid := input_varid; op := input_op)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [netcdf.h:1806](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1806)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_090f058fefb61fd2).

- [`document\netcdf\nc_put_var_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L69432)

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\nc_put_var_ulonglong(ncid := input_ncid; varid := input_varid; op := input_op)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [netcdf.h:1818](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1818)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_ec372efccb0ca21b).

- [`document\netcdf\nc_put_var_ushort`](../../docs/core_catalog/bindings/document.lm2#L69446)

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\nc_put_var_ushort(ncid := input_ncid; varid := input_varid; op := input_op)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [netcdf.h:1800](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1800)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_b4c06a52b498625a).

- [`document\netcdf\ncmpi_bput_var`](../../docs/core_catalog/bindings/document.lm2#L80013)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_var(ncid := input_ncid; varid := input_varid; op := input_op; bufcount := input_bufcount; buftype := input_buftype; req := input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2588](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2588)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_119393e41b132389).

- [`document\netcdf\ncmpi_bput_var_double`](../../docs/core_catalog/bindings/document.lm2#L79505)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_var_double(ncid := input_ncid; varid := input_varid; op := input_op; req := input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2607](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2607)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_91cea71f013a7f1e).

- [`document\netcdf\ncmpi_bput_var_float`](../../docs/core_catalog/bindings/document.lm2#L79550)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_var_float(ncid := input_ncid; varid := input_varid; op := input_op; req := input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2604](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2604)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_03b2b3e1f3a652df).

- [`document\netcdf\ncmpi_bput_var_int`](../../docs/core_catalog/bindings/document.lm2#L79595)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_var_int(ncid := input_ncid; varid := input_varid; op := input_op; req := input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2601](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2601)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_486d7629e115fda4).

- [`document\netcdf\ncmpi_bput_var_long`](../../docs/core_catalog/bindings/document.lm2#L79640)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_var_long(ncid := input_ncid; varid := input_varid; op := input_op; req := input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2656](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2656)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_8b494e186d074360).

- [`document\netcdf\ncmpi_bput_var_longlong`](../../docs/core_catalog/bindings/document.lm2#L79685)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_var_longlong(ncid := input_ncid; varid := input_varid; op := input_op; req := input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2610](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2610)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_ee1d71415845e46f).

- [`document\netcdf\ncmpi_bput_var_schar`](../../docs/core_catalog/bindings/document.lm2#L79775)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_var_schar(ncid := input_ncid; varid := input_varid; op := input_op; req := input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2592](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2592)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_1b2d85e0ddadba8b).

- [`document\netcdf\ncmpi_bput_var_short`](../../docs/core_catalog/bindings/document.lm2#L79730)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_var_short(ncid := input_ncid; varid := input_varid; op := input_op; req := input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2598](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2598)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_e2c480355caab966).

- [`document\netcdf\ncmpi_bput_var_text`](../../docs/core_catalog/bindings/document.lm2#L79460)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_var_text(ncid := input_ncid; varid := input_varid; op := input_op; req := input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2595](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2595)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_c91eb8128f270e18).

- [`document\netcdf\ncmpi_bput_var_uchar`](../../docs/core_catalog/bindings/document.lm2#L79821)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_var_uchar(ncid := input_ncid; varid := input_varid; op := input_op; req := input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2647](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2647)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_8bc6dd4599f6d08f).

- [`document\netcdf\ncmpi_bput_var_uint`](../../docs/core_catalog/bindings/document.lm2#L79867)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_var_uint(ncid := input_ncid; varid := input_varid; op := input_op; req := input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2653](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2653)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_156ce377c7ef96b5).

- [`document\netcdf\ncmpi_bput_var_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L79891)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_var_ulonglong(ncid := input_ncid; varid := input_varid; op := input_op; req := input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2659](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2659)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_068e1f47e78e88d7).

- [`document\netcdf\ncmpi_bput_var_ushort`](../../docs/core_catalog/bindings/document.lm2#L79936)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_var_ushort(ncid := input_ncid; varid := input_varid; op := input_op; req := input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2650](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2650)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_f9b6efe21676cbb8).

- [`document\netcdf\ncmpi_iput_var`](../../docs/core_catalog/bindings/document.lm2#L80024)

  Начать {iput,iget,bput}_var

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_var(ncid := input_ncid; varid := input_varid; op := input_op; bufcount := input_bufcount; buftype := input_buftype; req := input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2535](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2535) · [pnetcdf.h.in:2538](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2538)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_671ea1884b223e23).

- [`document\netcdf\ncmpi_iput_var_double`](../../docs/core_catalog/bindings/document.lm2#L79513)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_var_double(ncid := input_ncid; varid := input_varid; op := input_op; req := input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2557](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2557)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_f369ffe235fede07).

- [`document\netcdf\ncmpi_iput_var_float`](../../docs/core_catalog/bindings/document.lm2#L79558)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_var_float(ncid := input_ncid; varid := input_varid; op := input_op; req := input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2554](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2554)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_823241a51487afa0).

- [`document\netcdf\ncmpi_iput_var_int`](../../docs/core_catalog/bindings/document.lm2#L79603)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_var_int(ncid := input_ncid; varid := input_varid; op := input_op; req := input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2551](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2551)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_7c4ec33667aa187c).

- [`document\netcdf\ncmpi_iput_var_long`](../../docs/core_catalog/bindings/document.lm2#L79648)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_var_long(ncid := input_ncid; varid := input_varid; op := input_op; req := input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2625](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2625)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_c7955a768e811bdd).

- [`document\netcdf\ncmpi_iput_var_longlong`](../../docs/core_catalog/bindings/document.lm2#L79693)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_var_longlong(ncid := input_ncid; varid := input_varid; op := input_op; req := input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2560](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2560)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_a8a8f18297a3e663).

- [`document\netcdf\ncmpi_iput_var_schar`](../../docs/core_catalog/bindings/document.lm2#L79783)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_var_schar(ncid := input_ncid; varid := input_varid; op := input_op; req := input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2542](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2542)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_062f1b9166e9cbe8).

- [`document\netcdf\ncmpi_iput_var_short`](../../docs/core_catalog/bindings/document.lm2#L79738)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_var_short(ncid := input_ncid; varid := input_varid; op := input_op; req := input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2548](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2548)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_44d787fad23388c7).

- [`document\netcdf\ncmpi_iput_var_text`](../../docs/core_catalog/bindings/document.lm2#L79468)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_var_text(ncid := input_ncid; varid := input_varid; op := input_op; req := input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2545](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2545)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_e6c4c4bd3f75de9e).

- [`document\netcdf\ncmpi_iput_var_uchar`](../../docs/core_catalog/bindings/document.lm2#L79830)

  type пропуска: uchar, ubyte, ushort, uint, long, ulonglong string.

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_var_uchar(ncid := input_ncid; varid := input_varid; op := input_op; req := input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2613](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2613) · [pnetcdf.h.in:2616](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2616)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_b7eb930cd1242750).

- [`document\netcdf\ncmpi_iput_var_uint`](../../docs/core_catalog/bindings/document.lm2#L79875)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_var_uint(ncid := input_ncid; varid := input_varid; op := input_op; req := input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2622](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2622)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_58a94560a5967373).

- [`document\netcdf\ncmpi_iput_var_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L79899)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_var_ulonglong(ncid := input_ncid; varid := input_varid; op := input_op; req := input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2628](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2628)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_2cd2ded52ea533ba).

- [`document\netcdf\ncmpi_iput_var_ushort`](../../docs/core_catalog/bindings/document.lm2#L79944)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_var_ushort(ncid := input_ncid; varid := input_varid; op := input_op; req := input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2619](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2619)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_b0e8425cb102d0ed).

### Переменная длина, cache и интерфейсы форматов

| Аргументы | Назначение и использование |
| --- | --- |
| `ncid` | Идентификатор файла/группы и, при работе с данными, переменной. Суффиксы in/out различают источник и назначение копирования. |
| `typeid1` | Тип хранимого или передаваемого значения. Аргументы с окончанием p возвращают идентификатор типа там, где метод его создаёт/запрашивает. |
| `vlen_element`, `len`, `data`, `typeid1` | Variable-length значение, число его элементов и данные. get_vlen_element читает содержимое, put_vlen_element формирует значение заданного типа. |
| `arg1`, `arg2`, `arg3`, `arg4`, `arg5` | В сигнатурах NC_NOTNC4_get/put_vlen_element позиции arg1–5 соответствуют ncid, typeid1, vlen_element, len и data. У get len передаётся как место результата, у put — как число элементов. |

- [`document\netcdf\NC_NOTNC4_put_vlen_element`](../../docs/core_catalog/bindings/document.lm2#L69789)

  Не реализовано для таблицы отправки.

  **Результат:** ::NC_ENOTNC4 Не файл netCDF-4 .

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\NC_NOTNC4_put_vlen_element(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4; arg5 := input_arg5)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [dnotnc4.c:404](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dnotnc4.c#L404) · [netcdf_dispatch.h.in:207](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L207)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_75c2c788e1ed3430).

- [`document\netcdf\nc_put_vlen_element`](../../docs/core_catalog/bindings/document.lm2#L69810)

  Поместите или получите один элемент в array vlen.

  **Результат:** ::NC_NOERR Нет ошибок.
  ::NC_EBADID Неверный `ncid`.
  ::NC_EBADTYPE Неверный идентификатор type.
  ::NC_ENOTNC4 Не включен файл netCDF-4  или классическая модель.
  ::NC_EHDFERR Об ошибке сообщил слой HDF5.
  ::NC_EPERM Попытка записи в файл, доступный read-only.

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\nc_put_vlen_element(ncid := input_ncid; typeid1 := input_typeid1; vlen_element := input_vlen_element; len := input_len; data := input_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [dvlen.c:130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvlen.c#L130) · [netcdf.h:829](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L829)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_d846a8435725ec33).

[Все группы операторов](../operators.ru.md) · [Многомерные научные данные](document-netcdf.ru.md)
