# Запись переменных — 1

Запись переменных — библиотеки netCDF и PnetCDF.

[Все группы операторов](../operators.ru.md) · [Многомерные научные данные](document-netcdf.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\netcdf`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| netCDF | [Справка](../../docs/core_catalog/bindings/scientific_formats_netcdf.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L83783) | Чтение и запись научных массивов, размерностей, переменных и метаданных. |
| PnetCDF | [Справка](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L93103) | Параллельный NetCDF предоставляет метаданные научных массивов и ввод-вывод через файловые дескрипторы с поддержкой MPI. |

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

- [`document\netcdf\ncmpi_bput_varn`](../../docs/core_catalog/bindings/document.lm2#L108899)
- [`document\netcdf\ncmpi_bput_varn_double`](../../docs/core_catalog/bindings/document.lm2#L108900)
- [`document\netcdf\ncmpi_bput_varn_float`](../../docs/core_catalog/bindings/document.lm2#L108901)
- [`document\netcdf\ncmpi_bput_varn_int`](../../docs/core_catalog/bindings/document.lm2#L108902)
- [`document\netcdf\ncmpi_bput_varn_long`](../../docs/core_catalog/bindings/document.lm2#L108903)
- [`document\netcdf\ncmpi_bput_varn_longlong`](../../docs/core_catalog/bindings/document.lm2#L108904)
- [`document\netcdf\ncmpi_bput_varn_schar`](../../docs/core_catalog/bindings/document.lm2#L108905)
- [`document\netcdf\ncmpi_bput_varn_short`](../../docs/core_catalog/bindings/document.lm2#L108906)
- [`document\netcdf\ncmpi_bput_varn_text`](../../docs/core_catalog/bindings/document.lm2#L108907)
- [`document\netcdf\ncmpi_bput_varn_uchar`](../../docs/core_catalog/bindings/document.lm2#L108908)
- [`document\netcdf\ncmpi_bput_varn_uint`](../../docs/core_catalog/bindings/document.lm2#L108909)
- [`document\netcdf\ncmpi_bput_varn_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L108910)
- [`document\netcdf\ncmpi_bput_varn_ushort`](../../docs/core_catalog/bindings/document.lm2#L108911)
- [`document\netcdf\ncmpi_iput_varn`](../../docs/core_catalog/bindings/document.lm2#L109288)
- [`document\netcdf\ncmpi_iput_varn_double`](../../docs/core_catalog/bindings/document.lm2#L109289)
- [`document\netcdf\ncmpi_iput_varn_float`](../../docs/core_catalog/bindings/document.lm2#L109290)
- [`document\netcdf\ncmpi_iput_varn_int`](../../docs/core_catalog/bindings/document.lm2#L109291)
- [`document\netcdf\ncmpi_iput_varn_long`](../../docs/core_catalog/bindings/document.lm2#L109292)
- [`document\netcdf\ncmpi_iput_varn_longlong`](../../docs/core_catalog/bindings/document.lm2#L109293)
- [`document\netcdf\ncmpi_iput_varn_schar`](../../docs/core_catalog/bindings/document.lm2#L109294)
- [`document\netcdf\ncmpi_iput_varn_short`](../../docs/core_catalog/bindings/document.lm2#L109295)
- [`document\netcdf\ncmpi_iput_varn_text`](../../docs/core_catalog/bindings/document.lm2#L109296)
- [`document\netcdf\ncmpi_iput_varn_uchar`](../../docs/core_catalog/bindings/document.lm2#L109297)
- [`document\netcdf\ncmpi_iput_varn_uint`](../../docs/core_catalog/bindings/document.lm2#L109298)
- [`document\netcdf\ncmpi_iput_varn_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L109299)
- [`document\netcdf\ncmpi_iput_varn_ushort`](../../docs/core_catalog/bindings/document.lm2#L109300)
- [`document\netcdf\ncmpi_mput_var`](../../docs/core_catalog/bindings/document.lm2#L109444)
- [`document\netcdf\ncmpi_mput_var1`](../../docs/core_catalog/bindings/document.lm2#L109445)
- [`document\netcdf\ncmpi_mput_var1_all`](../../docs/core_catalog/bindings/document.lm2#L109446)
- [`document\netcdf\ncmpi_mput_var1_double`](../../docs/core_catalog/bindings/document.lm2#L109447)
- [`document\netcdf\ncmpi_mput_var1_double_all`](../../docs/core_catalog/bindings/document.lm2#L109448)
- [`document\netcdf\ncmpi_mput_var1_float`](../../docs/core_catalog/bindings/document.lm2#L109449)
- [`document\netcdf\ncmpi_mput_var1_float_all`](../../docs/core_catalog/bindings/document.lm2#L109450)
- [`document\netcdf\ncmpi_mput_var1_int`](../../docs/core_catalog/bindings/document.lm2#L109451)
- [`document\netcdf\ncmpi_mput_var1_int_all`](../../docs/core_catalog/bindings/document.lm2#L109452)
- [`document\netcdf\ncmpi_mput_var1_long`](../../docs/core_catalog/bindings/document.lm2#L109453)
- [`document\netcdf\ncmpi_mput_var1_long_all`](../../docs/core_catalog/bindings/document.lm2#L109454)
- [`document\netcdf\ncmpi_mput_var1_longlong`](../../docs/core_catalog/bindings/document.lm2#L109455)
- [`document\netcdf\ncmpi_mput_var1_longlong_all`](../../docs/core_catalog/bindings/document.lm2#L109456)
- [`document\netcdf\ncmpi_mput_var1_schar`](../../docs/core_catalog/bindings/document.lm2#L109457)
- [`document\netcdf\ncmpi_mput_var1_schar_all`](../../docs/core_catalog/bindings/document.lm2#L109458)
- [`document\netcdf\ncmpi_mput_var1_short`](../../docs/core_catalog/bindings/document.lm2#L109459)
- [`document\netcdf\ncmpi_mput_var1_short_all`](../../docs/core_catalog/bindings/document.lm2#L109460)
- [`document\netcdf\ncmpi_mput_var1_text`](../../docs/core_catalog/bindings/document.lm2#L109461)
- [`document\netcdf\ncmpi_mput_var1_text_all`](../../docs/core_catalog/bindings/document.lm2#L109462)
- [`document\netcdf\ncmpi_mput_var1_uchar`](../../docs/core_catalog/bindings/document.lm2#L109463)
- [`document\netcdf\ncmpi_mput_var1_uchar_all`](../../docs/core_catalog/bindings/document.lm2#L109464)
- [`document\netcdf\ncmpi_mput_var1_uint`](../../docs/core_catalog/bindings/document.lm2#L109465)
- [`document\netcdf\ncmpi_mput_var1_uint_all`](../../docs/core_catalog/bindings/document.lm2#L109466)
- [`document\netcdf\ncmpi_mput_var1_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L109467)
- [`document\netcdf\ncmpi_mput_var1_ulonglong_all`](../../docs/core_catalog/bindings/document.lm2#L109468)
- [`document\netcdf\ncmpi_mput_var1_ushort`](../../docs/core_catalog/bindings/document.lm2#L109469)
- [`document\netcdf\ncmpi_mput_var1_ushort_all`](../../docs/core_catalog/bindings/document.lm2#L109470)
- [`document\netcdf\ncmpi_mput_var_all`](../../docs/core_catalog/bindings/document.lm2#L109471)
- [`document\netcdf\ncmpi_mput_var_double`](../../docs/core_catalog/bindings/document.lm2#L109472)
- [`document\netcdf\ncmpi_mput_var_double_all`](../../docs/core_catalog/bindings/document.lm2#L109473)
- [`document\netcdf\ncmpi_mput_var_float`](../../docs/core_catalog/bindings/document.lm2#L109474)
- [`document\netcdf\ncmpi_mput_var_float_all`](../../docs/core_catalog/bindings/document.lm2#L109475)
- [`document\netcdf\ncmpi_mput_var_int`](../../docs/core_catalog/bindings/document.lm2#L109476)
- [`document\netcdf\ncmpi_mput_var_int_all`](../../docs/core_catalog/bindings/document.lm2#L109477)
- [`document\netcdf\ncmpi_mput_var_long`](../../docs/core_catalog/bindings/document.lm2#L109478)
- [`document\netcdf\ncmpi_mput_var_long_all`](../../docs/core_catalog/bindings/document.lm2#L109479)
- [`document\netcdf\ncmpi_mput_var_longlong`](../../docs/core_catalog/bindings/document.lm2#L109480)
- [`document\netcdf\ncmpi_mput_var_longlong_all`](../../docs/core_catalog/bindings/document.lm2#L109481)
- [`document\netcdf\ncmpi_mput_var_schar`](../../docs/core_catalog/bindings/document.lm2#L109482)
- [`document\netcdf\ncmpi_mput_var_schar_all`](../../docs/core_catalog/bindings/document.lm2#L109483)
- [`document\netcdf\ncmpi_mput_var_short`](../../docs/core_catalog/bindings/document.lm2#L109484)
- [`document\netcdf\ncmpi_mput_var_short_all`](../../docs/core_catalog/bindings/document.lm2#L109485)
- [`document\netcdf\ncmpi_mput_var_text`](../../docs/core_catalog/bindings/document.lm2#L109486)
- [`document\netcdf\ncmpi_mput_var_text_all`](../../docs/core_catalog/bindings/document.lm2#L109487)
- [`document\netcdf\ncmpi_mput_var_uchar`](../../docs/core_catalog/bindings/document.lm2#L109488)
- [`document\netcdf\ncmpi_mput_var_uchar_all`](../../docs/core_catalog/bindings/document.lm2#L109489)
- [`document\netcdf\ncmpi_mput_var_uint`](../../docs/core_catalog/bindings/document.lm2#L109490)
- [`document\netcdf\ncmpi_mput_var_uint_all`](../../docs/core_catalog/bindings/document.lm2#L109491)
- [`document\netcdf\ncmpi_mput_var_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L109492)
- [`document\netcdf\ncmpi_mput_var_ulonglong_all`](../../docs/core_catalog/bindings/document.lm2#L109493)
- [`document\netcdf\ncmpi_mput_var_ushort`](../../docs/core_catalog/bindings/document.lm2#L109494)
- [`document\netcdf\ncmpi_mput_var_ushort_all`](../../docs/core_catalog/bindings/document.lm2#L109495)
- [`document\netcdf\ncmpi_mput_vara`](../../docs/core_catalog/bindings/document.lm2#L109496)
- [`document\netcdf\ncmpi_mput_vara_all`](../../docs/core_catalog/bindings/document.lm2#L109497)
- [`document\netcdf\ncmpi_mput_vara_double`](../../docs/core_catalog/bindings/document.lm2#L109498)
- [`document\netcdf\ncmpi_mput_vara_double_all`](../../docs/core_catalog/bindings/document.lm2#L109499)
- [`document\netcdf\ncmpi_mput_vara_float`](../../docs/core_catalog/bindings/document.lm2#L109500)
- [`document\netcdf\ncmpi_mput_vara_float_all`](../../docs/core_catalog/bindings/document.lm2#L109501)
- [`document\netcdf\ncmpi_mput_vara_int`](../../docs/core_catalog/bindings/document.lm2#L109502)
- [`document\netcdf\ncmpi_mput_vara_int_all`](../../docs/core_catalog/bindings/document.lm2#L109503)
- [`document\netcdf\ncmpi_mput_vara_long`](../../docs/core_catalog/bindings/document.lm2#L109504)
- [`document\netcdf\ncmpi_mput_vara_long_all`](../../docs/core_catalog/bindings/document.lm2#L109505)
- [`document\netcdf\ncmpi_mput_vara_longlong`](../../docs/core_catalog/bindings/document.lm2#L109506)
- [`document\netcdf\ncmpi_mput_vara_longlong_all`](../../docs/core_catalog/bindings/document.lm2#L109507)
- [`document\netcdf\ncmpi_mput_vara_schar`](../../docs/core_catalog/bindings/document.lm2#L109508)

### Один элемент

Индекс содержит по одной координате для каждого измерения переменной.

| Аргументы | Назначение и использование |
| --- | --- |
| `ncid`, `varid` | Идентификатор файла/группы и, при работе с данными, переменной. Суффиксы in/out различают источник и назначение копирования. |
| `op` | Источник записи: буфер значений или массив буферов. Типизированный вариант задаёт представление исходных элементов в памяти. |
| `start`, `indexp` | Indexp/start выбирает начальные координаты от 0, count — число элементов по каждой оси. Varn использует num пар starts/counts, mget/mput — num переменных из varids. |
| `bufcount`, `buftype` | Обобщённый PnetCDF-интерфейс описывает память количеством и MPI datatype; filetype задаёт расположение данных в файле для vard. |
| `req` | Получает идентификатор неблокирующего запроса. Его передают wait/wait_all; используемый запросом буфер сохраняют до завершения. |

- [`document\netcdf\nc_put_var1`](../../docs/core_catalog/bindings/document.lm2#L108702)
- [`document\netcdf\nc_put_var1_double`](../../docs/core_catalog/bindings/document.lm2#L108703)
- [`document\netcdf\nc_put_var1_float`](../../docs/core_catalog/bindings/document.lm2#L108704)
- [`document\netcdf\nc_put_var1_int`](../../docs/core_catalog/bindings/document.lm2#L108705)
- [`document\netcdf\nc_put_var1_long`](../../docs/core_catalog/bindings/document.lm2#L108706)
- [`document\netcdf\nc_put_var1_longlong`](../../docs/core_catalog/bindings/document.lm2#L108707)
- [`document\netcdf\nc_put_var1_schar`](../../docs/core_catalog/bindings/document.lm2#L108708)
- [`document\netcdf\nc_put_var1_short`](../../docs/core_catalog/bindings/document.lm2#L108709)
- [`document\netcdf\nc_put_var1_string`](../../docs/core_catalog/bindings/document.lm2#L108710)
- [`document\netcdf\nc_put_var1_text`](../../docs/core_catalog/bindings/document.lm2#L108711)
- [`document\netcdf\nc_put_var1_ubyte`](../../docs/core_catalog/bindings/document.lm2#L108712)
- [`document\netcdf\nc_put_var1_uchar`](../../docs/core_catalog/bindings/document.lm2#L108713)
- [`document\netcdf\nc_put_var1_uint`](../../docs/core_catalog/bindings/document.lm2#L108714)
- [`document\netcdf\nc_put_var1_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L108715)
- [`document\netcdf\nc_put_var1_ushort`](../../docs/core_catalog/bindings/document.lm2#L108716)
- [`document\netcdf\ncmpi_bput_var1`](../../docs/core_catalog/bindings/document.lm2#L108848)
- [`document\netcdf\ncmpi_bput_var1_double`](../../docs/core_catalog/bindings/document.lm2#L108849)
- [`document\netcdf\ncmpi_bput_var1_float`](../../docs/core_catalog/bindings/document.lm2#L108850)
- [`document\netcdf\ncmpi_bput_var1_int`](../../docs/core_catalog/bindings/document.lm2#L108851)
- [`document\netcdf\ncmpi_bput_var1_long`](../../docs/core_catalog/bindings/document.lm2#L108852)
- [`document\netcdf\ncmpi_bput_var1_longlong`](../../docs/core_catalog/bindings/document.lm2#L108853)
- [`document\netcdf\ncmpi_bput_var1_schar`](../../docs/core_catalog/bindings/document.lm2#L108854)
- [`document\netcdf\ncmpi_bput_var1_short`](../../docs/core_catalog/bindings/document.lm2#L108855)
- [`document\netcdf\ncmpi_bput_var1_text`](../../docs/core_catalog/bindings/document.lm2#L108856)
- [`document\netcdf\ncmpi_bput_var1_uchar`](../../docs/core_catalog/bindings/document.lm2#L108857)
- [`document\netcdf\ncmpi_bput_var1_uint`](../../docs/core_catalog/bindings/document.lm2#L108858)
- [`document\netcdf\ncmpi_bput_var1_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L108859)
- [`document\netcdf\ncmpi_bput_var1_ushort`](../../docs/core_catalog/bindings/document.lm2#L108860)
- [`document\netcdf\ncmpi_iput_var1`](../../docs/core_catalog/bindings/document.lm2#L109237)
- [`document\netcdf\ncmpi_iput_var1_double`](../../docs/core_catalog/bindings/document.lm2#L109238)
- [`document\netcdf\ncmpi_iput_var1_float`](../../docs/core_catalog/bindings/document.lm2#L109239)
- [`document\netcdf\ncmpi_iput_var1_int`](../../docs/core_catalog/bindings/document.lm2#L109240)
- [`document\netcdf\ncmpi_iput_var1_long`](../../docs/core_catalog/bindings/document.lm2#L109241)
- [`document\netcdf\ncmpi_iput_var1_longlong`](../../docs/core_catalog/bindings/document.lm2#L109242)
- [`document\netcdf\ncmpi_iput_var1_schar`](../../docs/core_catalog/bindings/document.lm2#L109243)
- [`document\netcdf\ncmpi_iput_var1_short`](../../docs/core_catalog/bindings/document.lm2#L109244)
- [`document\netcdf\ncmpi_iput_var1_text`](../../docs/core_catalog/bindings/document.lm2#L109245)
- [`document\netcdf\ncmpi_iput_var1_uchar`](../../docs/core_catalog/bindings/document.lm2#L109246)
- [`document\netcdf\ncmpi_iput_var1_uint`](../../docs/core_catalog/bindings/document.lm2#L109247)
- [`document\netcdf\ncmpi_iput_var1_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L109248)
- [`document\netcdf\ncmpi_iput_var1_ushort`](../../docs/core_catalog/bindings/document.lm2#L109249)

### Прямоугольный блок

start задаёт начало, count — число элементов по каждой оси.

| Аргументы | Назначение и использование |
| --- | --- |
| `ncid`, `varid` | Идентификатор файла/группы и, при работе с данными, переменной. Суффиксы in/out различают источник и назначение копирования. |
| `op`, `value` | Источник записи: буфер значений или массив буферов. Типизированный вариант задаёт представление исходных элементов в памяти. |
| `start`, `count`, `startp`, `countp` | Indexp/start выбирает начальные координаты от 0, count — число элементов по каждой оси. Varn использует num пар starts/counts, mget/mput — num переменных из varids. |
| `bufcount`, `buftype` | Обобщённый PnetCDF-интерфейс описывает память количеством и MPI datatype; filetype задаёт расположение данных в файле для vard. |
| `req` | Получает идентификатор неблокирующего запроса. Его передают wait/wait_all; используемый запросом буфер сохраняют до завершения. |

- [`document\netcdf\NC_RO_put_vara`](../../docs/core_catalog/bindings/document.lm2#L108445)
- [`document\netcdf\nc_put_vara`](../../docs/core_catalog/bindings/document.lm2#L108731)
- [`document\netcdf\nc_put_vara_double`](../../docs/core_catalog/bindings/document.lm2#L108732)
- [`document\netcdf\nc_put_vara_float`](../../docs/core_catalog/bindings/document.lm2#L108733)
- [`document\netcdf\nc_put_vara_int`](../../docs/core_catalog/bindings/document.lm2#L108734)
- [`document\netcdf\nc_put_vara_long`](../../docs/core_catalog/bindings/document.lm2#L108735)
- [`document\netcdf\nc_put_vara_longlong`](../../docs/core_catalog/bindings/document.lm2#L108736)
- [`document\netcdf\nc_put_vara_schar`](../../docs/core_catalog/bindings/document.lm2#L108737)
- [`document\netcdf\nc_put_vara_short`](../../docs/core_catalog/bindings/document.lm2#L108738)
- [`document\netcdf\nc_put_vara_string`](../../docs/core_catalog/bindings/document.lm2#L108739)
- [`document\netcdf\nc_put_vara_text`](../../docs/core_catalog/bindings/document.lm2#L108740)
- [`document\netcdf\nc_put_vara_ubyte`](../../docs/core_catalog/bindings/document.lm2#L108741)
- [`document\netcdf\nc_put_vara_uchar`](../../docs/core_catalog/bindings/document.lm2#L108742)
- [`document\netcdf\nc_put_vara_uint`](../../docs/core_catalog/bindings/document.lm2#L108743)
- [`document\netcdf\nc_put_vara_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L108744)
- [`document\netcdf\nc_put_vara_ushort`](../../docs/core_catalog/bindings/document.lm2#L108745)
- [`document\netcdf\ncmpi_bput_vara`](../../docs/core_catalog/bindings/document.lm2#L108873)
- [`document\netcdf\ncmpi_bput_vara_double`](../../docs/core_catalog/bindings/document.lm2#L108874)
- [`document\netcdf\ncmpi_bput_vara_float`](../../docs/core_catalog/bindings/document.lm2#L108875)
- [`document\netcdf\ncmpi_bput_vara_int`](../../docs/core_catalog/bindings/document.lm2#L108876)
- [`document\netcdf\ncmpi_bput_vara_long`](../../docs/core_catalog/bindings/document.lm2#L108877)
- [`document\netcdf\ncmpi_bput_vara_longlong`](../../docs/core_catalog/bindings/document.lm2#L108878)
- [`document\netcdf\ncmpi_bput_vara_schar`](../../docs/core_catalog/bindings/document.lm2#L108879)
- [`document\netcdf\ncmpi_bput_vara_short`](../../docs/core_catalog/bindings/document.lm2#L108880)
- [`document\netcdf\ncmpi_bput_vara_text`](../../docs/core_catalog/bindings/document.lm2#L108881)
- [`document\netcdf\ncmpi_bput_vara_uchar`](../../docs/core_catalog/bindings/document.lm2#L108882)
- [`document\netcdf\ncmpi_bput_vara_uint`](../../docs/core_catalog/bindings/document.lm2#L108883)
- [`document\netcdf\ncmpi_bput_vara_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L108884)
- [`document\netcdf\ncmpi_bput_vara_ushort`](../../docs/core_catalog/bindings/document.lm2#L108885)
- [`document\netcdf\ncmpi_iput_vara`](../../docs/core_catalog/bindings/document.lm2#L109262)
- [`document\netcdf\ncmpi_iput_vara_double`](../../docs/core_catalog/bindings/document.lm2#L109263)
- [`document\netcdf\ncmpi_iput_vara_float`](../../docs/core_catalog/bindings/document.lm2#L109264)
- [`document\netcdf\ncmpi_iput_vara_int`](../../docs/core_catalog/bindings/document.lm2#L109265)
- [`document\netcdf\ncmpi_iput_vara_long`](../../docs/core_catalog/bindings/document.lm2#L109266)
- [`document\netcdf\ncmpi_iput_vara_longlong`](../../docs/core_catalog/bindings/document.lm2#L109267)
- [`document\netcdf\ncmpi_iput_vara_schar`](../../docs/core_catalog/bindings/document.lm2#L109268)
- [`document\netcdf\ncmpi_iput_vara_short`](../../docs/core_catalog/bindings/document.lm2#L109269)
- [`document\netcdf\ncmpi_iput_vara_text`](../../docs/core_catalog/bindings/document.lm2#L109270)
- [`document\netcdf\ncmpi_iput_vara_uchar`](../../docs/core_catalog/bindings/document.lm2#L109271)
- [`document\netcdf\ncmpi_iput_vara_uint`](../../docs/core_catalog/bindings/document.lm2#L109272)
- [`document\netcdf\ncmpi_iput_vara_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L109273)
- [`document\netcdf\ncmpi_iput_vara_ushort`](../../docs/core_catalog/bindings/document.lm2#L109274)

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

- [`document\netcdf\nc_put_vars`](../../docs/core_catalog/bindings/document.lm2#L108761)
- [`document\netcdf\nc_put_vars_double`](../../docs/core_catalog/bindings/document.lm2#L108762)
- [`document\netcdf\nc_put_vars_float`](../../docs/core_catalog/bindings/document.lm2#L108763)
- [`document\netcdf\nc_put_vars_int`](../../docs/core_catalog/bindings/document.lm2#L108764)
- [`document\netcdf\nc_put_vars_long`](../../docs/core_catalog/bindings/document.lm2#L108765)
- [`document\netcdf\nc_put_vars_longlong`](../../docs/core_catalog/bindings/document.lm2#L108766)
- [`document\netcdf\nc_put_vars_schar`](../../docs/core_catalog/bindings/document.lm2#L108767)
- [`document\netcdf\nc_put_vars_short`](../../docs/core_catalog/bindings/document.lm2#L108768)
- [`document\netcdf\nc_put_vars_string`](../../docs/core_catalog/bindings/document.lm2#L108769)
- [`document\netcdf\nc_put_vars_text`](../../docs/core_catalog/bindings/document.lm2#L108770)
- [`document\netcdf\nc_put_vars_ubyte`](../../docs/core_catalog/bindings/document.lm2#L108771)
- [`document\netcdf\nc_put_vars_uchar`](../../docs/core_catalog/bindings/document.lm2#L108772)
- [`document\netcdf\nc_put_vars_uint`](../../docs/core_catalog/bindings/document.lm2#L108773)
- [`document\netcdf\nc_put_vars_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L108774)
- [`document\netcdf\nc_put_vars_ushort`](../../docs/core_catalog/bindings/document.lm2#L108775)
- [`document\netcdf\ncmpi_bput_vars`](../../docs/core_catalog/bindings/document.lm2#L108912)
- [`document\netcdf\ncmpi_bput_vars_double`](../../docs/core_catalog/bindings/document.lm2#L108913)
- [`document\netcdf\ncmpi_bput_vars_float`](../../docs/core_catalog/bindings/document.lm2#L108914)
- [`document\netcdf\ncmpi_bput_vars_int`](../../docs/core_catalog/bindings/document.lm2#L108915)
- [`document\netcdf\ncmpi_bput_vars_long`](../../docs/core_catalog/bindings/document.lm2#L108916)
- [`document\netcdf\ncmpi_bput_vars_longlong`](../../docs/core_catalog/bindings/document.lm2#L108917)
- [`document\netcdf\ncmpi_bput_vars_schar`](../../docs/core_catalog/bindings/document.lm2#L108918)
- [`document\netcdf\ncmpi_bput_vars_short`](../../docs/core_catalog/bindings/document.lm2#L108919)
- [`document\netcdf\ncmpi_bput_vars_text`](../../docs/core_catalog/bindings/document.lm2#L108920)
- [`document\netcdf\ncmpi_bput_vars_uchar`](../../docs/core_catalog/bindings/document.lm2#L108921)
- [`document\netcdf\ncmpi_bput_vars_uint`](../../docs/core_catalog/bindings/document.lm2#L108922)
- [`document\netcdf\ncmpi_bput_vars_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L108923)
- [`document\netcdf\ncmpi_bput_vars_ushort`](../../docs/core_catalog/bindings/document.lm2#L108924)
- [`document\netcdf\ncmpi_iput_vars`](../../docs/core_catalog/bindings/document.lm2#L109301)
- [`document\netcdf\ncmpi_iput_vars_double`](../../docs/core_catalog/bindings/document.lm2#L109302)
- [`document\netcdf\ncmpi_iput_vars_float`](../../docs/core_catalog/bindings/document.lm2#L109303)
- [`document\netcdf\ncmpi_iput_vars_int`](../../docs/core_catalog/bindings/document.lm2#L109304)
- [`document\netcdf\ncmpi_iput_vars_long`](../../docs/core_catalog/bindings/document.lm2#L109305)
- [`document\netcdf\ncmpi_iput_vars_longlong`](../../docs/core_catalog/bindings/document.lm2#L109306)
- [`document\netcdf\ncmpi_iput_vars_schar`](../../docs/core_catalog/bindings/document.lm2#L109307)
- [`document\netcdf\ncmpi_iput_vars_short`](../../docs/core_catalog/bindings/document.lm2#L109308)
- [`document\netcdf\ncmpi_iput_vars_text`](../../docs/core_catalog/bindings/document.lm2#L109309)
- [`document\netcdf\ncmpi_iput_vars_uchar`](../../docs/core_catalog/bindings/document.lm2#L109310)
- [`document\netcdf\ncmpi_iput_vars_uint`](../../docs/core_catalog/bindings/document.lm2#L109311)
- [`document\netcdf\ncmpi_iput_vars_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L109312)
- [`document\netcdf\ncmpi_iput_vars_ushort`](../../docs/core_catalog/bindings/document.lm2#L109313)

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

- [`document\netcdf\NC_NOTNC3_put_varm`](../../docs/core_catalog/bindings/document.lm2#L108399)
- [`document\netcdf\nc_put_varm`](../../docs/core_catalog/bindings/document.lm2#L108746)
- [`document\netcdf\nc_put_varm_double`](../../docs/core_catalog/bindings/document.lm2#L108747)
- [`document\netcdf\nc_put_varm_float`](../../docs/core_catalog/bindings/document.lm2#L108748)
- [`document\netcdf\nc_put_varm_int`](../../docs/core_catalog/bindings/document.lm2#L108749)
- [`document\netcdf\nc_put_varm_long`](../../docs/core_catalog/bindings/document.lm2#L108750)
- [`document\netcdf\nc_put_varm_longlong`](../../docs/core_catalog/bindings/document.lm2#L108751)
- [`document\netcdf\nc_put_varm_schar`](../../docs/core_catalog/bindings/document.lm2#L108752)
- [`document\netcdf\nc_put_varm_short`](../../docs/core_catalog/bindings/document.lm2#L108753)
- [`document\netcdf\nc_put_varm_string`](../../docs/core_catalog/bindings/document.lm2#L108754)
- [`document\netcdf\nc_put_varm_text`](../../docs/core_catalog/bindings/document.lm2#L108755)
- [`document\netcdf\nc_put_varm_ubyte`](../../docs/core_catalog/bindings/document.lm2#L108756)
- [`document\netcdf\nc_put_varm_uchar`](../../docs/core_catalog/bindings/document.lm2#L108757)
- [`document\netcdf\nc_put_varm_uint`](../../docs/core_catalog/bindings/document.lm2#L108758)
- [`document\netcdf\nc_put_varm_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L108759)
- [`document\netcdf\nc_put_varm_ushort`](../../docs/core_catalog/bindings/document.lm2#L108760)
- [`document\netcdf\ncmpi_bput_varm`](../../docs/core_catalog/bindings/document.lm2#L108886)
- [`document\netcdf\ncmpi_bput_varm_double`](../../docs/core_catalog/bindings/document.lm2#L108887)
- [`document\netcdf\ncmpi_bput_varm_float`](../../docs/core_catalog/bindings/document.lm2#L108888)
- [`document\netcdf\ncmpi_bput_varm_int`](../../docs/core_catalog/bindings/document.lm2#L108889)
- [`document\netcdf\ncmpi_bput_varm_long`](../../docs/core_catalog/bindings/document.lm2#L108890)
- [`document\netcdf\ncmpi_bput_varm_longlong`](../../docs/core_catalog/bindings/document.lm2#L108891)
- [`document\netcdf\ncmpi_bput_varm_schar`](../../docs/core_catalog/bindings/document.lm2#L108892)
- [`document\netcdf\ncmpi_bput_varm_short`](../../docs/core_catalog/bindings/document.lm2#L108893)
- [`document\netcdf\ncmpi_bput_varm_text`](../../docs/core_catalog/bindings/document.lm2#L108894)
- [`document\netcdf\ncmpi_bput_varm_uchar`](../../docs/core_catalog/bindings/document.lm2#L108895)
- [`document\netcdf\ncmpi_bput_varm_uint`](../../docs/core_catalog/bindings/document.lm2#L108896)
- [`document\netcdf\ncmpi_bput_varm_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L108897)
- [`document\netcdf\ncmpi_bput_varm_ushort`](../../docs/core_catalog/bindings/document.lm2#L108898)
- [`document\netcdf\ncmpi_iput_varm`](../../docs/core_catalog/bindings/document.lm2#L109275)
- [`document\netcdf\ncmpi_iput_varm_double`](../../docs/core_catalog/bindings/document.lm2#L109276)
- [`document\netcdf\ncmpi_iput_varm_float`](../../docs/core_catalog/bindings/document.lm2#L109277)
- [`document\netcdf\ncmpi_iput_varm_int`](../../docs/core_catalog/bindings/document.lm2#L109278)
- [`document\netcdf\ncmpi_iput_varm_long`](../../docs/core_catalog/bindings/document.lm2#L109279)
- [`document\netcdf\ncmpi_iput_varm_longlong`](../../docs/core_catalog/bindings/document.lm2#L109280)
- [`document\netcdf\ncmpi_iput_varm_schar`](../../docs/core_catalog/bindings/document.lm2#L109281)
- [`document\netcdf\ncmpi_iput_varm_short`](../../docs/core_catalog/bindings/document.lm2#L109282)
- [`document\netcdf\ncmpi_iput_varm_text`](../../docs/core_catalog/bindings/document.lm2#L109283)
- [`document\netcdf\ncmpi_iput_varm_uchar`](../../docs/core_catalog/bindings/document.lm2#L109284)
- [`document\netcdf\ncmpi_iput_varm_uint`](../../docs/core_catalog/bindings/document.lm2#L109285)
- [`document\netcdf\ncmpi_iput_varm_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L109286)
- [`document\netcdf\ncmpi_iput_varm_ushort`](../../docs/core_catalog/bindings/document.lm2#L109287)

### Вся переменная

Варианты с _all в PnetCDF являются коллективными; iget/iput возвращают запрос для последующего завершения.

| Аргументы | Назначение и использование |
| --- | --- |
| `ncid`, `varid` | Идентификатор файла/группы и, при работе с данными, переменной. Суффиксы in/out различают источник и назначение копирования. |
| `op` | Источник записи: буфер значений или массив буферов. Типизированный вариант задаёт представление исходных элементов в памяти. |
| `bufcount`, `buftype` | Обобщённый PnetCDF-интерфейс описывает память количеством и MPI datatype; filetype задаёт расположение данных в файле для vard. |
| `req` | Получает идентификатор неблокирующего запроса. Его передают wait/wait_all; используемый запросом буфер сохраняют до завершения. |

- [`document\netcdf\nc_put_var`](../../docs/core_catalog/bindings/document.lm2#L108701)
- [`document\netcdf\nc_put_var_double`](../../docs/core_catalog/bindings/document.lm2#L108717)
- [`document\netcdf\nc_put_var_float`](../../docs/core_catalog/bindings/document.lm2#L108718)
- [`document\netcdf\nc_put_var_int`](../../docs/core_catalog/bindings/document.lm2#L108719)
- [`document\netcdf\nc_put_var_long`](../../docs/core_catalog/bindings/document.lm2#L108720)
- [`document\netcdf\nc_put_var_longlong`](../../docs/core_catalog/bindings/document.lm2#L108721)
- [`document\netcdf\nc_put_var_schar`](../../docs/core_catalog/bindings/document.lm2#L108722)
- [`document\netcdf\nc_put_var_short`](../../docs/core_catalog/bindings/document.lm2#L108723)
- [`document\netcdf\nc_put_var_string`](../../docs/core_catalog/bindings/document.lm2#L108724)
- [`document\netcdf\nc_put_var_text`](../../docs/core_catalog/bindings/document.lm2#L108725)
- [`document\netcdf\nc_put_var_ubyte`](../../docs/core_catalog/bindings/document.lm2#L108726)
- [`document\netcdf\nc_put_var_uchar`](../../docs/core_catalog/bindings/document.lm2#L108727)
- [`document\netcdf\nc_put_var_uint`](../../docs/core_catalog/bindings/document.lm2#L108728)
- [`document\netcdf\nc_put_var_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L108729)
- [`document\netcdf\nc_put_var_ushort`](../../docs/core_catalog/bindings/document.lm2#L108730)
- [`document\netcdf\ncmpi_bput_var`](../../docs/core_catalog/bindings/document.lm2#L108847)
- [`document\netcdf\ncmpi_bput_var_double`](../../docs/core_catalog/bindings/document.lm2#L108861)
- [`document\netcdf\ncmpi_bput_var_float`](../../docs/core_catalog/bindings/document.lm2#L108862)
- [`document\netcdf\ncmpi_bput_var_int`](../../docs/core_catalog/bindings/document.lm2#L108863)
- [`document\netcdf\ncmpi_bput_var_long`](../../docs/core_catalog/bindings/document.lm2#L108864)
- [`document\netcdf\ncmpi_bput_var_longlong`](../../docs/core_catalog/bindings/document.lm2#L108865)
- [`document\netcdf\ncmpi_bput_var_schar`](../../docs/core_catalog/bindings/document.lm2#L108866)
- [`document\netcdf\ncmpi_bput_var_short`](../../docs/core_catalog/bindings/document.lm2#L108867)
- [`document\netcdf\ncmpi_bput_var_text`](../../docs/core_catalog/bindings/document.lm2#L108868)
- [`document\netcdf\ncmpi_bput_var_uchar`](../../docs/core_catalog/bindings/document.lm2#L108869)
- [`document\netcdf\ncmpi_bput_var_uint`](../../docs/core_catalog/bindings/document.lm2#L108870)
- [`document\netcdf\ncmpi_bput_var_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L108871)
- [`document\netcdf\ncmpi_bput_var_ushort`](../../docs/core_catalog/bindings/document.lm2#L108872)
- [`document\netcdf\ncmpi_iput_var`](../../docs/core_catalog/bindings/document.lm2#L109236)
- [`document\netcdf\ncmpi_iput_var_double`](../../docs/core_catalog/bindings/document.lm2#L109250)
- [`document\netcdf\ncmpi_iput_var_float`](../../docs/core_catalog/bindings/document.lm2#L109251)
- [`document\netcdf\ncmpi_iput_var_int`](../../docs/core_catalog/bindings/document.lm2#L109252)
- [`document\netcdf\ncmpi_iput_var_long`](../../docs/core_catalog/bindings/document.lm2#L109253)
- [`document\netcdf\ncmpi_iput_var_longlong`](../../docs/core_catalog/bindings/document.lm2#L109254)
- [`document\netcdf\ncmpi_iput_var_schar`](../../docs/core_catalog/bindings/document.lm2#L109255)
- [`document\netcdf\ncmpi_iput_var_short`](../../docs/core_catalog/bindings/document.lm2#L109256)
- [`document\netcdf\ncmpi_iput_var_text`](../../docs/core_catalog/bindings/document.lm2#L109257)
- [`document\netcdf\ncmpi_iput_var_uchar`](../../docs/core_catalog/bindings/document.lm2#L109258)
- [`document\netcdf\ncmpi_iput_var_uint`](../../docs/core_catalog/bindings/document.lm2#L109259)
- [`document\netcdf\ncmpi_iput_var_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L109260)
- [`document\netcdf\ncmpi_iput_var_ushort`](../../docs/core_catalog/bindings/document.lm2#L109261)

### Переменная длина, cache и интерфейсы форматов

| Аргументы | Назначение и использование |
| --- | --- |
| `ncid` | Идентификатор файла/группы и, при работе с данными, переменной. Суффиксы in/out различают источник и назначение копирования. |
| `typeid1` | Тип хранимого или передаваемого значения. Аргументы с окончанием p возвращают идентификатор типа там, где метод его создаёт/запрашивает. |
| `vlen_element`, `len`, `data`, `typeid1` | Variable-length значение, число его элементов и данные. get_vlen_element читает содержимое, put_vlen_element формирует значение заданного типа. |
| `arg1`, `arg2`, `arg3`, `arg4`, `arg5` | В сигнатурах NC_NOTNC4_get/put_vlen_element позиции arg1–5 соответствуют ncid, typeid1, vlen_element, len и data. У get len передаётся как место результата, у put — как число элементов. |

- [`document\netcdf\NC_NOTNC4_put_vlen_element`](../../docs/core_catalog/bindings/document.lm2#L108434)
- [`document\netcdf\nc_put_vlen_element`](../../docs/core_catalog/bindings/document.lm2#L108776)

[Все группы операторов](../operators.ru.md) · [Многомерные научные данные](document-netcdf.ru.md)
