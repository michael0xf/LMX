# Запись переменных — 1

Запись переменных — библиотеки netCDF и PnetCDF.

[Все группы операторов](../operators.ru.md) · [Многомерные научные данные](document-netcdf.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\netcdf`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| netCDF | [Справка](../../docs/core_catalog/bindings/scientific_formats_netcdf.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L75714) | Чтение и запись научных массивов, размерностей, переменных и метаданных. |
| PnetCDF | [Справка](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L84068) | Параллельный NetCDF предоставляет метаданные научных массивов и ввод-вывод через файловые дескрипторы с поддержкой MPI. |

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

- [`document\netcdf\ncmpi_bput_varn`](../../docs/core_catalog/bindings/document.lm2#L84172)
- [`document\netcdf\ncmpi_bput_varn_double`](../../docs/core_catalog/bindings/document.lm2#L84331)
- [`document\netcdf\ncmpi_bput_varn_float`](../../docs/core_catalog/bindings/document.lm2#L84336)
- [`document\netcdf\ncmpi_bput_varn_int`](../../docs/core_catalog/bindings/document.lm2#L84341)
- [`document\netcdf\ncmpi_bput_varn_long`](../../docs/core_catalog/bindings/document.lm2#L84346)
- [`document\netcdf\ncmpi_bput_varn_longlong`](../../docs/core_catalog/bindings/document.lm2#L84351)
- [`document\netcdf\ncmpi_bput_varn_schar`](../../docs/core_catalog/bindings/document.lm2#L84356)
- [`document\netcdf\ncmpi_bput_varn_short`](../../docs/core_catalog/bindings/document.lm2#L84361)
- [`document\netcdf\ncmpi_bput_varn_text`](../../docs/core_catalog/bindings/document.lm2#L84366)
- [`document\netcdf\ncmpi_bput_varn_uchar`](../../docs/core_catalog/bindings/document.lm2#L84371)
- [`document\netcdf\ncmpi_bput_varn_uint`](../../docs/core_catalog/bindings/document.lm2#L84376)
- [`document\netcdf\ncmpi_bput_varn_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L84381)
- [`document\netcdf\ncmpi_bput_varn_ushort`](../../docs/core_catalog/bindings/document.lm2#L84386)
- [`document\netcdf\ncmpi_iput_varn`](../../docs/core_catalog/bindings/document.lm2#L84182)
- [`document\netcdf\ncmpi_iput_varn_double`](../../docs/core_catalog/bindings/document.lm2#L84391)
- [`document\netcdf\ncmpi_iput_varn_float`](../../docs/core_catalog/bindings/document.lm2#L84396)
- [`document\netcdf\ncmpi_iput_varn_int`](../../docs/core_catalog/bindings/document.lm2#L84401)
- [`document\netcdf\ncmpi_iput_varn_long`](../../docs/core_catalog/bindings/document.lm2#L84406)
- [`document\netcdf\ncmpi_iput_varn_longlong`](../../docs/core_catalog/bindings/document.lm2#L84411)
- [`document\netcdf\ncmpi_iput_varn_schar`](../../docs/core_catalog/bindings/document.lm2#L84416)
- [`document\netcdf\ncmpi_iput_varn_short`](../../docs/core_catalog/bindings/document.lm2#L84421)
- [`document\netcdf\ncmpi_iput_varn_text`](../../docs/core_catalog/bindings/document.lm2#L84426)
- [`document\netcdf\ncmpi_iput_varn_uchar`](../../docs/core_catalog/bindings/document.lm2#L84431)
- [`document\netcdf\ncmpi_iput_varn_uint`](../../docs/core_catalog/bindings/document.lm2#L84436)
- [`document\netcdf\ncmpi_iput_varn_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L84441)
- [`document\netcdf\ncmpi_iput_varn_ushort`](../../docs/core_catalog/bindings/document.lm2#L84446)
- [`document\netcdf\ncmpi_mput_var`](../../docs/core_catalog/bindings/document.lm2#L85545)
- [`document\netcdf\ncmpi_mput_var1`](../../docs/core_catalog/bindings/document.lm2#L85567)
- [`document\netcdf\ncmpi_mput_var1_all`](../../docs/core_catalog/bindings/document.lm2#L85572)
- [`document\netcdf\ncmpi_mput_var1_double`](../../docs/core_catalog/bindings/document.lm2#L86769)
- [`document\netcdf\ncmpi_mput_var1_double_all`](../../docs/core_catalog/bindings/document.lm2#L86774)
- [`document\netcdf\ncmpi_mput_var1_float`](../../docs/core_catalog/bindings/document.lm2#L86779)
- [`document\netcdf\ncmpi_mput_var1_float_all`](../../docs/core_catalog/bindings/document.lm2#L86784)
- [`document\netcdf\ncmpi_mput_var1_int`](../../docs/core_catalog/bindings/document.lm2#L86789)
- [`document\netcdf\ncmpi_mput_var1_int_all`](../../docs/core_catalog/bindings/document.lm2#L86794)
- [`document\netcdf\ncmpi_mput_var1_long`](../../docs/core_catalog/bindings/document.lm2#L86799)
- [`document\netcdf\ncmpi_mput_var1_long_all`](../../docs/core_catalog/bindings/document.lm2#L86804)
- [`document\netcdf\ncmpi_mput_var1_longlong`](../../docs/core_catalog/bindings/document.lm2#L86809)
- [`document\netcdf\ncmpi_mput_var1_longlong_all`](../../docs/core_catalog/bindings/document.lm2#L86814)
- [`document\netcdf\ncmpi_mput_var1_schar`](../../docs/core_catalog/bindings/document.lm2#L86819)
- [`document\netcdf\ncmpi_mput_var1_schar_all`](../../docs/core_catalog/bindings/document.lm2#L86824)
- [`document\netcdf\ncmpi_mput_var1_short`](../../docs/core_catalog/bindings/document.lm2#L86829)
- [`document\netcdf\ncmpi_mput_var1_short_all`](../../docs/core_catalog/bindings/document.lm2#L86834)
- [`document\netcdf\ncmpi_mput_var1_text`](../../docs/core_catalog/bindings/document.lm2#L86839)
- [`document\netcdf\ncmpi_mput_var1_text_all`](../../docs/core_catalog/bindings/document.lm2#L86844)
- [`document\netcdf\ncmpi_mput_var1_uchar`](../../docs/core_catalog/bindings/document.lm2#L86849)
- [`document\netcdf\ncmpi_mput_var1_uchar_all`](../../docs/core_catalog/bindings/document.lm2#L86854)
- [`document\netcdf\ncmpi_mput_var1_uint`](../../docs/core_catalog/bindings/document.lm2#L86859)
- [`document\netcdf\ncmpi_mput_var1_uint_all`](../../docs/core_catalog/bindings/document.lm2#L86864)
- [`document\netcdf\ncmpi_mput_var1_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L86869)
- [`document\netcdf\ncmpi_mput_var1_ulonglong_all`](../../docs/core_catalog/bindings/document.lm2#L86874)
- [`document\netcdf\ncmpi_mput_var1_ushort`](../../docs/core_catalog/bindings/document.lm2#L86879)
- [`document\netcdf\ncmpi_mput_var1_ushort_all`](../../docs/core_catalog/bindings/document.lm2#L86884)
- [`document\netcdf\ncmpi_mput_var_all`](../../docs/core_catalog/bindings/document.lm2#L85550)
- [`document\netcdf\ncmpi_mput_var_double`](../../docs/core_catalog/bindings/document.lm2#L87407)
- [`document\netcdf\ncmpi_mput_var_double_all`](../../docs/core_catalog/bindings/document.lm2#L87412)
- [`document\netcdf\ncmpi_mput_var_float`](../../docs/core_catalog/bindings/document.lm2#L87417)
- [`document\netcdf\ncmpi_mput_var_float_all`](../../docs/core_catalog/bindings/document.lm2#L87422)
- [`document\netcdf\ncmpi_mput_var_int`](../../docs/core_catalog/bindings/document.lm2#L87427)
- [`document\netcdf\ncmpi_mput_var_int_all`](../../docs/core_catalog/bindings/document.lm2#L87432)
- [`document\netcdf\ncmpi_mput_var_long`](../../docs/core_catalog/bindings/document.lm2#L87437)
- [`document\netcdf\ncmpi_mput_var_long_all`](../../docs/core_catalog/bindings/document.lm2#L87442)
- [`document\netcdf\ncmpi_mput_var_longlong`](../../docs/core_catalog/bindings/document.lm2#L87447)
- [`document\netcdf\ncmpi_mput_var_longlong_all`](../../docs/core_catalog/bindings/document.lm2#L87452)
- [`document\netcdf\ncmpi_mput_var_schar`](../../docs/core_catalog/bindings/document.lm2#L87457)
- [`document\netcdf\ncmpi_mput_var_schar_all`](../../docs/core_catalog/bindings/document.lm2#L87462)
- [`document\netcdf\ncmpi_mput_var_short`](../../docs/core_catalog/bindings/document.lm2#L87467)
- [`document\netcdf\ncmpi_mput_var_short_all`](../../docs/core_catalog/bindings/document.lm2#L87472)
- [`document\netcdf\ncmpi_mput_var_text`](../../docs/core_catalog/bindings/document.lm2#L87477)
- [`document\netcdf\ncmpi_mput_var_text_all`](../../docs/core_catalog/bindings/document.lm2#L87482)
- [`document\netcdf\ncmpi_mput_var_uchar`](../../docs/core_catalog/bindings/document.lm2#L87487)
- [`document\netcdf\ncmpi_mput_var_uchar_all`](../../docs/core_catalog/bindings/document.lm2#L87492)
- [`document\netcdf\ncmpi_mput_var_uint`](../../docs/core_catalog/bindings/document.lm2#L87497)
- [`document\netcdf\ncmpi_mput_var_uint_all`](../../docs/core_catalog/bindings/document.lm2#L87502)
- [`document\netcdf\ncmpi_mput_var_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L87507)
- [`document\netcdf\ncmpi_mput_var_ulonglong_all`](../../docs/core_catalog/bindings/document.lm2#L87512)
- [`document\netcdf\ncmpi_mput_var_ushort`](../../docs/core_catalog/bindings/document.lm2#L87517)
- [`document\netcdf\ncmpi_mput_var_ushort_all`](../../docs/core_catalog/bindings/document.lm2#L87522)
- [`document\netcdf\ncmpi_mput_vara`](../../docs/core_catalog/bindings/document.lm2#L89466)
- [`document\netcdf\ncmpi_mput_vara_all`](../../docs/core_catalog/bindings/document.lm2#L89471)
- [`document\netcdf\ncmpi_mput_vara_double`](../../docs/core_catalog/bindings/document.lm2#L85603)
- [`document\netcdf\ncmpi_mput_vara_double_all`](../../docs/core_catalog/bindings/document.lm2#L85608)
- [`document\netcdf\ncmpi_mput_vara_float`](../../docs/core_catalog/bindings/document.lm2#L85613)
- [`document\netcdf\ncmpi_mput_vara_float_all`](../../docs/core_catalog/bindings/document.lm2#L85618)
- [`document\netcdf\ncmpi_mput_vara_int`](../../docs/core_catalog/bindings/document.lm2#L85623)
- [`document\netcdf\ncmpi_mput_vara_int_all`](../../docs/core_catalog/bindings/document.lm2#L85628)
- [`document\netcdf\ncmpi_mput_vara_long`](../../docs/core_catalog/bindings/document.lm2#L85633)
- [`document\netcdf\ncmpi_mput_vara_long_all`](../../docs/core_catalog/bindings/document.lm2#L85638)
- [`document\netcdf\ncmpi_mput_vara_longlong`](../../docs/core_catalog/bindings/document.lm2#L85643)
- [`document\netcdf\ncmpi_mput_vara_longlong_all`](../../docs/core_catalog/bindings/document.lm2#L85648)
- [`document\netcdf\ncmpi_mput_vara_schar`](../../docs/core_catalog/bindings/document.lm2#L85653)

### Один элемент

Индекс содержит по одной координате для каждого измерения переменной.

| Аргументы | Назначение и использование |
| --- | --- |
| `ncid`, `varid` | Идентификатор файла/группы и, при работе с данными, переменной. Суффиксы in/out различают источник и назначение копирования. |
| `op` | Источник записи: буфер значений или массив буферов. Типизированный вариант задаёт представление исходных элементов в памяти. |
| `start`, `indexp` | Indexp/start выбирает начальные координаты от 0, count — число элементов по каждой оси. Varn использует num пар starts/counts, mget/mput — num переменных из varids. |
| `bufcount`, `buftype` | Обобщённый PnetCDF-интерфейс описывает память количеством и MPI datatype; filetype задаёт расположение данных в файле для vard. |
| `req` | Получает идентификатор неблокирующего запроса. Его передают wait/wait_all; используемый запросом буфер сохраняют до завершения. |

- [`document\netcdf\nc_put_var1`](../../docs/core_catalog/bindings/document.lm2#L78065)
- [`document\netcdf\nc_put_var1_double`](../../docs/core_catalog/bindings/document.lm2#L78070)
- [`document\netcdf\nc_put_var1_float`](../../docs/core_catalog/bindings/document.lm2#L78075)
- [`document\netcdf\nc_put_var1_int`](../../docs/core_catalog/bindings/document.lm2#L78080)
- [`document\netcdf\nc_put_var1_long`](../../docs/core_catalog/bindings/document.lm2#L78085)
- [`document\netcdf\nc_put_var1_longlong`](../../docs/core_catalog/bindings/document.lm2#L78090)
- [`document\netcdf\nc_put_var1_schar`](../../docs/core_catalog/bindings/document.lm2#L78095)
- [`document\netcdf\nc_put_var1_short`](../../docs/core_catalog/bindings/document.lm2#L78100)
- [`document\netcdf\nc_put_var1_string`](../../docs/core_catalog/bindings/document.lm2#L78105)
- [`document\netcdf\nc_put_var1_text`](../../docs/core_catalog/bindings/document.lm2#L78110)
- [`document\netcdf\nc_put_var1_ubyte`](../../docs/core_catalog/bindings/document.lm2#L78115)
- [`document\netcdf\nc_put_var1_uchar`](../../docs/core_catalog/bindings/document.lm2#L78120)
- [`document\netcdf\nc_put_var1_uint`](../../docs/core_catalog/bindings/document.lm2#L78125)
- [`document\netcdf\nc_put_var1_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L78130)
- [`document\netcdf\nc_put_var1_ushort`](../../docs/core_catalog/bindings/document.lm2#L78135)
- [`document\netcdf\ncmpi_bput_var1`](../../docs/core_catalog/bindings/document.lm2#L85524)
- [`document\netcdf\ncmpi_bput_var1_double`](../../docs/core_catalog/bindings/document.lm2#L87249)
- [`document\netcdf\ncmpi_bput_var1_float`](../../docs/core_catalog/bindings/document.lm2#L87254)
- [`document\netcdf\ncmpi_bput_var1_int`](../../docs/core_catalog/bindings/document.lm2#L87259)
- [`document\netcdf\ncmpi_bput_var1_long`](../../docs/core_catalog/bindings/document.lm2#L87170)
- [`document\netcdf\ncmpi_bput_var1_longlong`](../../docs/core_catalog/bindings/document.lm2#L87264)
- [`document\netcdf\ncmpi_bput_var1_schar`](../../docs/core_catalog/bindings/document.lm2#L87269)
- [`document\netcdf\ncmpi_bput_var1_short`](../../docs/core_catalog/bindings/document.lm2#L87274)
- [`document\netcdf\ncmpi_bput_var1_text`](../../docs/core_catalog/bindings/document.lm2#L87279)
- [`document\netcdf\ncmpi_bput_var1_uchar`](../../docs/core_catalog/bindings/document.lm2#L87284)
- [`document\netcdf\ncmpi_bput_var1_uint`](../../docs/core_catalog/bindings/document.lm2#L87289)
- [`document\netcdf\ncmpi_bput_var1_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L87294)
- [`document\netcdf\ncmpi_bput_var1_ushort`](../../docs/core_catalog/bindings/document.lm2#L87299)
- [`document\netcdf\ncmpi_iput_var1`](../../docs/core_catalog/bindings/document.lm2#L85529)
- [`document\netcdf\ncmpi_iput_var1_double`](../../docs/core_catalog/bindings/document.lm2#L87304)
- [`document\netcdf\ncmpi_iput_var1_float`](../../docs/core_catalog/bindings/document.lm2#L87309)
- [`document\netcdf\ncmpi_iput_var1_int`](../../docs/core_catalog/bindings/document.lm2#L87314)
- [`document\netcdf\ncmpi_iput_var1_long`](../../docs/core_catalog/bindings/document.lm2#L87235)
- [`document\netcdf\ncmpi_iput_var1_longlong`](../../docs/core_catalog/bindings/document.lm2#L87319)
- [`document\netcdf\ncmpi_iput_var1_schar`](../../docs/core_catalog/bindings/document.lm2#L87324)
- [`document\netcdf\ncmpi_iput_var1_short`](../../docs/core_catalog/bindings/document.lm2#L87329)
- [`document\netcdf\ncmpi_iput_var1_text`](../../docs/core_catalog/bindings/document.lm2#L87334)
- [`document\netcdf\ncmpi_iput_var1_uchar`](../../docs/core_catalog/bindings/document.lm2#L87339)
- [`document\netcdf\ncmpi_iput_var1_uint`](../../docs/core_catalog/bindings/document.lm2#L87344)
- [`document\netcdf\ncmpi_iput_var1_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L87349)
- [`document\netcdf\ncmpi_iput_var1_ushort`](../../docs/core_catalog/bindings/document.lm2#L87354)

### Прямоугольный блок

start задаёт начало, count — число элементов по каждой оси.

| Аргументы | Назначение и использование |
| --- | --- |
| `ncid`, `varid` | Идентификатор файла/группы и, при работе с данными, переменной. Суффиксы in/out различают источник и назначение копирования. |
| `op`, `value` | Источник записи: буфер значений или массив буферов. Типизированный вариант задаёт представление исходных элементов в памяти. |
| `start`, `count`, `startp`, `countp` | Indexp/start выбирает начальные координаты от 0, count — число элементов по каждой оси. Varn использует num пар starts/counts, mget/mput — num переменных из varids. |
| `bufcount`, `buftype` | Обобщённый PnetCDF-интерфейс описывает память количеством и MPI datatype; filetype задаёт расположение данных в файле для vard. |
| `req` | Получает идентификатор неблокирующего запроса. Его передают wait/wait_all; используемый запросом буфер сохраняют до завершения. |

- [`document\netcdf\NC_RO_put_vara`](../../docs/core_catalog/bindings/document.lm2#L78705)
- [`document\netcdf\nc_put_vara`](../../docs/core_catalog/bindings/document.lm2#L77811)
- [`document\netcdf\nc_put_vara_double`](../../docs/core_catalog/bindings/document.lm2#L77816)
- [`document\netcdf\nc_put_vara_float`](../../docs/core_catalog/bindings/document.lm2#L77821)
- [`document\netcdf\nc_put_vara_int`](../../docs/core_catalog/bindings/document.lm2#L77826)
- [`document\netcdf\nc_put_vara_long`](../../docs/core_catalog/bindings/document.lm2#L77831)
- [`document\netcdf\nc_put_vara_longlong`](../../docs/core_catalog/bindings/document.lm2#L77836)
- [`document\netcdf\nc_put_vara_schar`](../../docs/core_catalog/bindings/document.lm2#L77841)
- [`document\netcdf\nc_put_vara_short`](../../docs/core_catalog/bindings/document.lm2#L77846)
- [`document\netcdf\nc_put_vara_string`](../../docs/core_catalog/bindings/document.lm2#L77851)
- [`document\netcdf\nc_put_vara_text`](../../docs/core_catalog/bindings/document.lm2#L77856)
- [`document\netcdf\nc_put_vara_ubyte`](../../docs/core_catalog/bindings/document.lm2#L77861)
- [`document\netcdf\nc_put_vara_uchar`](../../docs/core_catalog/bindings/document.lm2#L77866)
- [`document\netcdf\nc_put_vara_uint`](../../docs/core_catalog/bindings/document.lm2#L77871)
- [`document\netcdf\nc_put_vara_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L77876)
- [`document\netcdf\nc_put_vara_ushort`](../../docs/core_catalog/bindings/document.lm2#L77881)
- [`document\netcdf\ncmpi_bput_vara`](../../docs/core_catalog/bindings/document.lm2#L86550)
- [`document\netcdf\ncmpi_bput_vara_double`](../../docs/core_catalog/bindings/document.lm2#L85803)
- [`document\netcdf\ncmpi_bput_vara_float`](../../docs/core_catalog/bindings/document.lm2#L85808)
- [`document\netcdf\ncmpi_bput_vara_int`](../../docs/core_catalog/bindings/document.lm2#L85813)
- [`document\netcdf\ncmpi_bput_vara_long`](../../docs/core_catalog/bindings/document.lm2#L85818)
- [`document\netcdf\ncmpi_bput_vara_longlong`](../../docs/core_catalog/bindings/document.lm2#L85823)
- [`document\netcdf\ncmpi_bput_vara_schar`](../../docs/core_catalog/bindings/document.lm2#L85828)
- [`document\netcdf\ncmpi_bput_vara_short`](../../docs/core_catalog/bindings/document.lm2#L85833)
- [`document\netcdf\ncmpi_bput_vara_text`](../../docs/core_catalog/bindings/document.lm2#L85838)
- [`document\netcdf\ncmpi_bput_vara_uchar`](../../docs/core_catalog/bindings/document.lm2#L85843)
- [`document\netcdf\ncmpi_bput_vara_uint`](../../docs/core_catalog/bindings/document.lm2#L85848)
- [`document\netcdf\ncmpi_bput_vara_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L85853)
- [`document\netcdf\ncmpi_bput_vara_ushort`](../../docs/core_catalog/bindings/document.lm2#L85858)
- [`document\netcdf\ncmpi_iput_vara`](../../docs/core_catalog/bindings/document.lm2#L86555)
- [`document\netcdf\ncmpi_iput_vara_double`](../../docs/core_catalog/bindings/document.lm2#L85863)
- [`document\netcdf\ncmpi_iput_vara_float`](../../docs/core_catalog/bindings/document.lm2#L85868)
- [`document\netcdf\ncmpi_iput_vara_int`](../../docs/core_catalog/bindings/document.lm2#L85873)
- [`document\netcdf\ncmpi_iput_vara_long`](../../docs/core_catalog/bindings/document.lm2#L85878)
- [`document\netcdf\ncmpi_iput_vara_longlong`](../../docs/core_catalog/bindings/document.lm2#L85883)
- [`document\netcdf\ncmpi_iput_vara_schar`](../../docs/core_catalog/bindings/document.lm2#L85888)
- [`document\netcdf\ncmpi_iput_vara_short`](../../docs/core_catalog/bindings/document.lm2#L85893)
- [`document\netcdf\ncmpi_iput_vara_text`](../../docs/core_catalog/bindings/document.lm2#L85898)
- [`document\netcdf\ncmpi_iput_vara_uchar`](../../docs/core_catalog/bindings/document.lm2#L85903)
- [`document\netcdf\ncmpi_iput_vara_uint`](../../docs/core_catalog/bindings/document.lm2#L85908)
- [`document\netcdf\ncmpi_iput_vara_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L85913)
- [`document\netcdf\ncmpi_iput_vara_ushort`](../../docs/core_catalog/bindings/document.lm2#L85918)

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

- [`document\netcdf\nc_put_vars`](../../docs/core_catalog/bindings/document.lm2#L77542)
- [`document\netcdf\nc_put_vars_double`](../../docs/core_catalog/bindings/document.lm2#L77547)
- [`document\netcdf\nc_put_vars_float`](../../docs/core_catalog/bindings/document.lm2#L77552)
- [`document\netcdf\nc_put_vars_int`](../../docs/core_catalog/bindings/document.lm2#L77557)
- [`document\netcdf\nc_put_vars_long`](../../docs/core_catalog/bindings/document.lm2#L77562)
- [`document\netcdf\nc_put_vars_longlong`](../../docs/core_catalog/bindings/document.lm2#L77567)
- [`document\netcdf\nc_put_vars_schar`](../../docs/core_catalog/bindings/document.lm2#L77572)
- [`document\netcdf\nc_put_vars_short`](../../docs/core_catalog/bindings/document.lm2#L77577)
- [`document\netcdf\nc_put_vars_string`](../../docs/core_catalog/bindings/document.lm2#L77582)
- [`document\netcdf\nc_put_vars_text`](../../docs/core_catalog/bindings/document.lm2#L77587)
- [`document\netcdf\nc_put_vars_ubyte`](../../docs/core_catalog/bindings/document.lm2#L77592)
- [`document\netcdf\nc_put_vars_uchar`](../../docs/core_catalog/bindings/document.lm2#L77597)
- [`document\netcdf\nc_put_vars_uint`](../../docs/core_catalog/bindings/document.lm2#L77602)
- [`document\netcdf\nc_put_vars_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L77607)
- [`document\netcdf\nc_put_vars_ushort`](../../docs/core_catalog/bindings/document.lm2#L77612)
- [`document\netcdf\ncmpi_bput_vars`](../../docs/core_catalog/bindings/document.lm2#L85320)
- [`document\netcdf\ncmpi_bput_vars_double`](../../docs/core_catalog/bindings/document.lm2#L89017)
- [`document\netcdf\ncmpi_bput_vars_float`](../../docs/core_catalog/bindings/document.lm2#L89022)
- [`document\netcdf\ncmpi_bput_vars_int`](../../docs/core_catalog/bindings/document.lm2#L89027)
- [`document\netcdf\ncmpi_bput_vars_long`](../../docs/core_catalog/bindings/document.lm2#L89032)
- [`document\netcdf\ncmpi_bput_vars_longlong`](../../docs/core_catalog/bindings/document.lm2#L89037)
- [`document\netcdf\ncmpi_bput_vars_schar`](../../docs/core_catalog/bindings/document.lm2#L89042)
- [`document\netcdf\ncmpi_bput_vars_short`](../../docs/core_catalog/bindings/document.lm2#L89047)
- [`document\netcdf\ncmpi_bput_vars_text`](../../docs/core_catalog/bindings/document.lm2#L89052)
- [`document\netcdf\ncmpi_bput_vars_uchar`](../../docs/core_catalog/bindings/document.lm2#L89057)
- [`document\netcdf\ncmpi_bput_vars_uint`](../../docs/core_catalog/bindings/document.lm2#L89062)
- [`document\netcdf\ncmpi_bput_vars_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L89067)
- [`document\netcdf\ncmpi_bput_vars_ushort`](../../docs/core_catalog/bindings/document.lm2#L89072)
- [`document\netcdf\ncmpi_iput_vars`](../../docs/core_catalog/bindings/document.lm2#L85325)
- [`document\netcdf\ncmpi_iput_vars_double`](../../docs/core_catalog/bindings/document.lm2#L89077)
- [`document\netcdf\ncmpi_iput_vars_float`](../../docs/core_catalog/bindings/document.lm2#L89082)
- [`document\netcdf\ncmpi_iput_vars_int`](../../docs/core_catalog/bindings/document.lm2#L89087)
- [`document\netcdf\ncmpi_iput_vars_long`](../../docs/core_catalog/bindings/document.lm2#L89092)
- [`document\netcdf\ncmpi_iput_vars_longlong`](../../docs/core_catalog/bindings/document.lm2#L89097)
- [`document\netcdf\ncmpi_iput_vars_schar`](../../docs/core_catalog/bindings/document.lm2#L89102)
- [`document\netcdf\ncmpi_iput_vars_short`](../../docs/core_catalog/bindings/document.lm2#L89107)
- [`document\netcdf\ncmpi_iput_vars_text`](../../docs/core_catalog/bindings/document.lm2#L89112)
- [`document\netcdf\ncmpi_iput_vars_uchar`](../../docs/core_catalog/bindings/document.lm2#L89117)
- [`document\netcdf\ncmpi_iput_vars_uint`](../../docs/core_catalog/bindings/document.lm2#L89122)
- [`document\netcdf\ncmpi_iput_vars_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L89127)
- [`document\netcdf\ncmpi_iput_vars_ushort`](../../docs/core_catalog/bindings/document.lm2#L89132)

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

- [`document\netcdf\NC_NOTNC3_put_varm`](../../docs/core_catalog/bindings/document.lm2#L77436)
- [`document\netcdf\nc_put_varm`](../../docs/core_catalog/bindings/document.lm2#L78578)
- [`document\netcdf\nc_put_varm_double`](../../docs/core_catalog/bindings/document.lm2#L78583)
- [`document\netcdf\nc_put_varm_float`](../../docs/core_catalog/bindings/document.lm2#L78588)
- [`document\netcdf\nc_put_varm_int`](../../docs/core_catalog/bindings/document.lm2#L78593)
- [`document\netcdf\nc_put_varm_long`](../../docs/core_catalog/bindings/document.lm2#L78598)
- [`document\netcdf\nc_put_varm_longlong`](../../docs/core_catalog/bindings/document.lm2#L78603)
- [`document\netcdf\nc_put_varm_schar`](../../docs/core_catalog/bindings/document.lm2#L78608)
- [`document\netcdf\nc_put_varm_short`](../../docs/core_catalog/bindings/document.lm2#L78613)
- [`document\netcdf\nc_put_varm_string`](../../docs/core_catalog/bindings/document.lm2#L78618)
- [`document\netcdf\nc_put_varm_text`](../../docs/core_catalog/bindings/document.lm2#L78623)
- [`document\netcdf\nc_put_varm_ubyte`](../../docs/core_catalog/bindings/document.lm2#L78628)
- [`document\netcdf\nc_put_varm_uchar`](../../docs/core_catalog/bindings/document.lm2#L78633)
- [`document\netcdf\nc_put_varm_uint`](../../docs/core_catalog/bindings/document.lm2#L78638)
- [`document\netcdf\nc_put_varm_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L78643)
- [`document\netcdf\nc_put_varm_ushort`](../../docs/core_catalog/bindings/document.lm2#L78648)
- [`document\netcdf\ncmpi_bput_varm`](../../docs/core_catalog/bindings/document.lm2#L85445)
- [`document\netcdf\ncmpi_bput_varm_double`](../../docs/core_catalog/bindings/document.lm2#L86400)
- [`document\netcdf\ncmpi_bput_varm_float`](../../docs/core_catalog/bindings/document.lm2#L86405)
- [`document\netcdf\ncmpi_bput_varm_int`](../../docs/core_catalog/bindings/document.lm2#L86410)
- [`document\netcdf\ncmpi_bput_varm_long`](../../docs/core_catalog/bindings/document.lm2#L86415)
- [`document\netcdf\ncmpi_bput_varm_longlong`](../../docs/core_catalog/bindings/document.lm2#L86420)
- [`document\netcdf\ncmpi_bput_varm_schar`](../../docs/core_catalog/bindings/document.lm2#L86425)
- [`document\netcdf\ncmpi_bput_varm_short`](../../docs/core_catalog/bindings/document.lm2#L86430)
- [`document\netcdf\ncmpi_bput_varm_text`](../../docs/core_catalog/bindings/document.lm2#L86435)
- [`document\netcdf\ncmpi_bput_varm_uchar`](../../docs/core_catalog/bindings/document.lm2#L86440)
- [`document\netcdf\ncmpi_bput_varm_uint`](../../docs/core_catalog/bindings/document.lm2#L86445)
- [`document\netcdf\ncmpi_bput_varm_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L86450)
- [`document\netcdf\ncmpi_bput_varm_ushort`](../../docs/core_catalog/bindings/document.lm2#L86455)
- [`document\netcdf\ncmpi_iput_varm`](../../docs/core_catalog/bindings/document.lm2#L85450)
- [`document\netcdf\ncmpi_iput_varm_double`](../../docs/core_catalog/bindings/document.lm2#L86460)
- [`document\netcdf\ncmpi_iput_varm_float`](../../docs/core_catalog/bindings/document.lm2#L86465)
- [`document\netcdf\ncmpi_iput_varm_int`](../../docs/core_catalog/bindings/document.lm2#L86470)
- [`document\netcdf\ncmpi_iput_varm_long`](../../docs/core_catalog/bindings/document.lm2#L86475)
- [`document\netcdf\ncmpi_iput_varm_longlong`](../../docs/core_catalog/bindings/document.lm2#L86480)
- [`document\netcdf\ncmpi_iput_varm_schar`](../../docs/core_catalog/bindings/document.lm2#L86485)
- [`document\netcdf\ncmpi_iput_varm_short`](../../docs/core_catalog/bindings/document.lm2#L86490)
- [`document\netcdf\ncmpi_iput_varm_text`](../../docs/core_catalog/bindings/document.lm2#L86495)
- [`document\netcdf\ncmpi_iput_varm_uchar`](../../docs/core_catalog/bindings/document.lm2#L86500)
- [`document\netcdf\ncmpi_iput_varm_uint`](../../docs/core_catalog/bindings/document.lm2#L86505)
- [`document\netcdf\ncmpi_iput_varm_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L86510)
- [`document\netcdf\ncmpi_iput_varm_ushort`](../../docs/core_catalog/bindings/document.lm2#L86515)

### Вся переменная

Варианты с _all в PnetCDF являются коллективными; iget/iput возвращают запрос для последующего завершения.

| Аргументы | Назначение и использование |
| --- | --- |
| `ncid`, `varid` | Идентификатор файла/группы и, при работе с данными, переменной. Суффиксы in/out различают источник и назначение копирования. |
| `op` | Источник записи: буфер значений или массив буферов. Типизированный вариант задаёт представление исходных элементов в памяти. |
| `bufcount`, `buftype` | Обобщённый PnetCDF-интерфейс описывает память количеством и MPI datatype; filetype задаёт расположение данных в файле для vard. |
| `req` | Получает идентификатор неблокирующего запроса. Его передают wait/wait_all; используемый запросом буфер сохраняют до завершения. |

- [`document\netcdf\nc_put_var`](../../docs/core_catalog/bindings/document.lm2#L77186)
- [`document\netcdf\nc_put_var_double`](../../docs/core_catalog/bindings/document.lm2#L77191)
- [`document\netcdf\nc_put_var_float`](../../docs/core_catalog/bindings/document.lm2#L77196)
- [`document\netcdf\nc_put_var_int`](../../docs/core_catalog/bindings/document.lm2#L77201)
- [`document\netcdf\nc_put_var_long`](../../docs/core_catalog/bindings/document.lm2#L77206)
- [`document\netcdf\nc_put_var_longlong`](../../docs/core_catalog/bindings/document.lm2#L77211)
- [`document\netcdf\nc_put_var_schar`](../../docs/core_catalog/bindings/document.lm2#L77216)
- [`document\netcdf\nc_put_var_short`](../../docs/core_catalog/bindings/document.lm2#L77221)
- [`document\netcdf\nc_put_var_string`](../../docs/core_catalog/bindings/document.lm2#L77226)
- [`document\netcdf\nc_put_var_text`](../../docs/core_catalog/bindings/document.lm2#L77231)
- [`document\netcdf\nc_put_var_ubyte`](../../docs/core_catalog/bindings/document.lm2#L77236)
- [`document\netcdf\nc_put_var_uchar`](../../docs/core_catalog/bindings/document.lm2#L77241)
- [`document\netcdf\nc_put_var_uint`](../../docs/core_catalog/bindings/document.lm2#L77246)
- [`document\netcdf\nc_put_var_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L77251)
- [`document\netcdf\nc_put_var_ushort`](../../docs/core_catalog/bindings/document.lm2#L77256)
- [`document\netcdf\ncmpi_bput_var`](../../docs/core_catalog/bindings/document.lm2#L85356)
- [`document\netcdf\ncmpi_bput_var_double`](../../docs/core_catalog/bindings/document.lm2#L87754)
- [`document\netcdf\ncmpi_bput_var_float`](../../docs/core_catalog/bindings/document.lm2#L87759)
- [`document\netcdf\ncmpi_bput_var_int`](../../docs/core_catalog/bindings/document.lm2#L87764)
- [`document\netcdf\ncmpi_bput_var_long`](../../docs/core_catalog/bindings/document.lm2#L87769)
- [`document\netcdf\ncmpi_bput_var_longlong`](../../docs/core_catalog/bindings/document.lm2#L87774)
- [`document\netcdf\ncmpi_bput_var_schar`](../../docs/core_catalog/bindings/document.lm2#L87779)
- [`document\netcdf\ncmpi_bput_var_short`](../../docs/core_catalog/bindings/document.lm2#L87784)
- [`document\netcdf\ncmpi_bput_var_text`](../../docs/core_catalog/bindings/document.lm2#L87789)
- [`document\netcdf\ncmpi_bput_var_uchar`](../../docs/core_catalog/bindings/document.lm2#L87794)
- [`document\netcdf\ncmpi_bput_var_uint`](../../docs/core_catalog/bindings/document.lm2#L87799)
- [`document\netcdf\ncmpi_bput_var_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L87804)
- [`document\netcdf\ncmpi_bput_var_ushort`](../../docs/core_catalog/bindings/document.lm2#L87809)
- [`document\netcdf\ncmpi_iput_var`](../../docs/core_catalog/bindings/document.lm2#L85361)
- [`document\netcdf\ncmpi_iput_var_double`](../../docs/core_catalog/bindings/document.lm2#L87814)
- [`document\netcdf\ncmpi_iput_var_float`](../../docs/core_catalog/bindings/document.lm2#L87819)
- [`document\netcdf\ncmpi_iput_var_int`](../../docs/core_catalog/bindings/document.lm2#L87824)
- [`document\netcdf\ncmpi_iput_var_long`](../../docs/core_catalog/bindings/document.lm2#L87829)
- [`document\netcdf\ncmpi_iput_var_longlong`](../../docs/core_catalog/bindings/document.lm2#L87834)
- [`document\netcdf\ncmpi_iput_var_schar`](../../docs/core_catalog/bindings/document.lm2#L87839)
- [`document\netcdf\ncmpi_iput_var_short`](../../docs/core_catalog/bindings/document.lm2#L87844)
- [`document\netcdf\ncmpi_iput_var_text`](../../docs/core_catalog/bindings/document.lm2#L87849)
- [`document\netcdf\ncmpi_iput_var_uchar`](../../docs/core_catalog/bindings/document.lm2#L87854)
- [`document\netcdf\ncmpi_iput_var_uint`](../../docs/core_catalog/bindings/document.lm2#L87859)
- [`document\netcdf\ncmpi_iput_var_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L87864)
- [`document\netcdf\ncmpi_iput_var_ushort`](../../docs/core_catalog/bindings/document.lm2#L87869)

### Переменная длина, cache и интерфейсы форматов

| Аргументы | Назначение и использование |
| --- | --- |
| `ncid` | Идентификатор файла/группы и, при работе с данными, переменной. Суффиксы in/out различают источник и назначение копирования. |
| `typeid1` | Тип хранимого или передаваемого значения. Аргументы с окончанием p возвращают идентификатор типа там, где метод его создаёт/запрашивает. |
| `vlen_element`, `len`, `data`, `typeid1` | Variable-length значение, число его элементов и данные. get_vlen_element читает содержимое, put_vlen_element формирует значение заданного типа. |
| `arg1`, `arg2`, `arg3`, `arg4`, `arg5` | В сигнатурах NC_NOTNC4_get/put_vlen_element позиции arg1–5 соответствуют ncid, typeid1, vlen_element, len и data. У get len передаётся как место результата, у put — как число элементов. |

- [`document\netcdf\NC_NOTNC4_put_vlen_element`](../../docs/core_catalog/bindings/document.lm2#L75989)
- [`document\netcdf\nc_put_vlen_element`](../../docs/core_catalog/bindings/document.lm2#L78720)

[Все группы операторов](../operators.ru.md) · [Многомерные научные данные](document-netcdf.ru.md)
