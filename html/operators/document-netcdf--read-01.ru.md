# Чтение переменных — 1

Чтение переменных — библиотеки netCDF и PnetCDF.

[Все группы операторов](../operators.ru.md) · [Многомерные научные данные](document-netcdf.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\netcdf`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| netCDF | [Справка](../../docs/core_catalog/bindings/scientific_formats_netcdf.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3) | Чтение и запись научных массивов, размерностей, переменных и метаданных. |
| PnetCDF | [Справка](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3) | Параллельный NetCDF предоставляет метаданные научных массивов и ввод-вывод через файловые дескрипторы с поддержкой MPI. |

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

- [`document\netcdf\ncmpi_get_vard`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L11457)
- [`document\netcdf\ncmpi_get_vard_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L11474)
- [`document\netcdf\ncmpi_get_varn`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L11963)
- [`document\netcdf\ncmpi_get_varn_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L11982)
- [`document\netcdf\ncmpi_get_varn_double`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L12001)
- [`document\netcdf\ncmpi_get_varn_double_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L12018)
- [`document\netcdf\ncmpi_get_varn_float`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L12035)
- [`document\netcdf\ncmpi_get_varn_float_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L12052)
- [`document\netcdf\ncmpi_get_varn_int`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L12069)
- [`document\netcdf\ncmpi_get_varn_int_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L12086)
- [`document\netcdf\ncmpi_get_varn_long`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L12103)
- [`document\netcdf\ncmpi_get_varn_long_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L12120)
- [`document\netcdf\ncmpi_get_varn_longlong`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L12137)
- [`document\netcdf\ncmpi_get_varn_longlong_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L12154)
- [`document\netcdf\ncmpi_get_varn_schar`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L12171)
- [`document\netcdf\ncmpi_get_varn_schar_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L12188)
- [`document\netcdf\ncmpi_get_varn_short`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L12205)
- [`document\netcdf\ncmpi_get_varn_short_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L12222)
- [`document\netcdf\ncmpi_get_varn_text`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L12239)
- [`document\netcdf\ncmpi_get_varn_text_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L12256)
- [`document\netcdf\ncmpi_get_varn_uchar`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L12273)
- [`document\netcdf\ncmpi_get_varn_uchar_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L12290)
- [`document\netcdf\ncmpi_get_varn_uint`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L12307)
- [`document\netcdf\ncmpi_get_varn_uint_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L12324)
- [`document\netcdf\ncmpi_get_varn_ulonglong`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L12341)
- [`document\netcdf\ncmpi_get_varn_ulonglong_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L12358)
- [`document\netcdf\ncmpi_get_varn_ushort`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L12375)
- [`document\netcdf\ncmpi_get_varn_ushort_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L12392)
- [`document\netcdf\ncmpi_iget_varn`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L13734)
- [`document\netcdf\ncmpi_iget_varn_double`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L13754)
- [`document\netcdf\ncmpi_iget_varn_float`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L13772)
- [`document\netcdf\ncmpi_iget_varn_int`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L13790)
- [`document\netcdf\ncmpi_iget_varn_long`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L13808)
- [`document\netcdf\ncmpi_iget_varn_longlong`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L13826)
- [`document\netcdf\ncmpi_iget_varn_schar`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L13844)
- [`document\netcdf\ncmpi_iget_varn_short`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L13862)
- [`document\netcdf\ncmpi_iget_varn_text`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L13880)
- [`document\netcdf\ncmpi_iget_varn_uchar`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L13898)

### Один элемент

Индекс содержит по одной координате для каждого измерения переменной.

| Аргументы | Назначение и использование |
| --- | --- |
| `ncid`, `varid` | Идентификатор файла/группы и, при работе с данными, переменной. Суффиксы in/out различают источник и назначение копирования. |
| `ip` | Назначение чтения: буфер одной переменной или массив буферов для нескольких переменных. Типизированный суффикс выбирает представление элементов в памяти. |
| `start`, `indexp` | Indexp/start выбирает начальные координаты от 0, count — число элементов по каждой оси. Varn использует num пар starts/counts, mget/mput — num переменных из varids. |
| `bufcount`, `buftype` | Обобщённый PnetCDF-интерфейс описывает память количеством и MPI datatype; filetype задаёт расположение данных в файле для vard. |
| `req` | Получает идентификатор неблокирующего запроса. Его передают wait/wait_all; используемый запросом буфер сохраняют до завершения. |

- [`document\netcdf\nc_get_var1`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L6731)
- [`document\netcdf\nc_get_var1_double`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L6746)
- [`document\netcdf\nc_get_var1_float`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L6761)
- [`document\netcdf\nc_get_var1_int`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L6776)
- [`document\netcdf\nc_get_var1_long`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L6791)
- [`document\netcdf\nc_get_var1_longlong`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L6806)
- [`document\netcdf\nc_get_var1_schar`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L6821)
- [`document\netcdf\nc_get_var1_short`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L6836)
- [`document\netcdf\nc_get_var1_string`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L6851)
- [`document\netcdf\nc_get_var1_text`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L6866)
- [`document\netcdf\nc_get_var1_ubyte`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L6881)
- [`document\netcdf\nc_get_var1_uchar`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L6896)
- [`document\netcdf\nc_get_var1_uint`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L6911)
- [`document\netcdf\nc_get_var1_ulonglong`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L6926)
- [`document\netcdf\nc_get_var1_ushort`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L6941)
- [`document\netcdf\ncmpi_get_var1`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L10291)
- [`document\netcdf\ncmpi_get_var1_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L10308)
- [`document\netcdf\ncmpi_get_var1_double`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L10325)
- [`document\netcdf\ncmpi_get_var1_double_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L10340)
- [`document\netcdf\ncmpi_get_var1_float`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L10355)
- [`document\netcdf\ncmpi_get_var1_float_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L10370)
- [`document\netcdf\ncmpi_get_var1_int`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L10385)
- [`document\netcdf\ncmpi_get_var1_int_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L10400)
- [`document\netcdf\ncmpi_get_var1_long`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L10415)
- [`document\netcdf\ncmpi_get_var1_long_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L10430)
- [`document\netcdf\ncmpi_get_var1_longlong`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L10445)
- [`document\netcdf\ncmpi_get_var1_longlong_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L10460)
- [`document\netcdf\ncmpi_get_var1_schar`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L10475)
- [`document\netcdf\ncmpi_get_var1_schar_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L10490)
- [`document\netcdf\ncmpi_get_var1_short`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L10505)
- [`document\netcdf\ncmpi_get_var1_short_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L10520)
- [`document\netcdf\ncmpi_get_var1_text`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L10535)
- [`document\netcdf\ncmpi_get_var1_text_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L10550)
- [`document\netcdf\ncmpi_get_var1_uchar`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L10565)
- [`document\netcdf\ncmpi_get_var1_uchar_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L10580)
- [`document\netcdf\ncmpi_get_var1_uint`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L10595)
- [`document\netcdf\ncmpi_get_var1_uint_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L10610)
- [`document\netcdf\ncmpi_get_var1_ulonglong`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L10625)
- [`document\netcdf\ncmpi_get_var1_ulonglong_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L10640)
- [`document\netcdf\ncmpi_get_var1_ushort`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L10655)
- [`document\netcdf\ncmpi_get_var1_ushort_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L10670)
- [`document\netcdf\ncmpi_iget_var1`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L12872)
- [`document\netcdf\ncmpi_iget_var1_double`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L12890)
- [`document\netcdf\ncmpi_iget_var1_float`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L12906)
- [`document\netcdf\ncmpi_iget_var1_int`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L12922)
- [`document\netcdf\ncmpi_iget_var1_long`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L12938)
- [`document\netcdf\ncmpi_iget_var1_longlong`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L12954)
- [`document\netcdf\ncmpi_iget_var1_schar`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L12970)
- [`document\netcdf\ncmpi_iget_var1_short`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L12986)
- [`document\netcdf\ncmpi_iget_var1_text`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L13002)
- [`document\netcdf\ncmpi_iget_var1_uchar`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L13018)
- [`document\netcdf\ncmpi_iget_var1_uint`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L13034)
- [`document\netcdf\ncmpi_iget_var1_ulonglong`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L13050)
- [`document\netcdf\ncmpi_iget_var1_ushort`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L13066)

### Прямоугольный блок

start задаёт начало, count — число элементов по каждой оси.

| Аргументы | Назначение и использование |
| --- | --- |
| `ncid`, `varid` | Идентификатор файла/группы и, при работе с данными, переменной. Суффиксы in/out различают источник и назначение копирования. |
| `ip` | Назначение чтения: буфер одной переменной или массив буферов для нескольких переменных. Типизированный суффикс выбирает представление элементов в памяти. |
| `start`, `count`, `startp`, `countp` | Indexp/start выбирает начальные координаты от 0, count — число элементов по каждой оси. Varn использует num пар starts/counts, mget/mput — num переменных из varids. |
| `bufcount`, `buftype` | Обобщённый PnetCDF-интерфейс описывает память количеством и MPI datatype; filetype задаёт расположение данных в файле для vard. |
| `req` | Получает идентификатор неблокирующего запроса. Его передают wait/wait_all; используемый запросом буфер сохраняют до завершения. |

- [`document\netcdf\nc_get_vara`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L7168)
- [`document\netcdf\nc_get_vara_double`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L7184)
- [`document\netcdf\nc_get_vara_float`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L7200)
- [`document\netcdf\nc_get_vara_int`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L7216)
- [`document\netcdf\nc_get_vara_long`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L7232)
- [`document\netcdf\nc_get_vara_longlong`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L7248)
- [`document\netcdf\nc_get_vara_schar`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L7264)
- [`document\netcdf\nc_get_vara_short`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L7280)
- [`document\netcdf\nc_get_vara_string`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L7296)
- [`document\netcdf\nc_get_vara_text`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L7312)
- [`document\netcdf\nc_get_vara_ubyte`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L7328)
- [`document\netcdf\nc_get_vara_uchar`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L7344)
- [`document\netcdf\nc_get_vara_uint`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L7360)
- [`document\netcdf\nc_get_vara_ulonglong`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L7376)
- [`document\netcdf\nc_get_vara_ushort`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L7392)
- [`document\netcdf\ncmpi_get_vara`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L11037)
- [`document\netcdf\ncmpi_get_vara_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L11055)
- [`document\netcdf\ncmpi_get_vara_double`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L11073)
- [`document\netcdf\ncmpi_get_vara_double_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L11089)
- [`document\netcdf\ncmpi_get_vara_float`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L11105)
- [`document\netcdf\ncmpi_get_vara_float_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L11121)
- [`document\netcdf\ncmpi_get_vara_int`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L11137)
- [`document\netcdf\ncmpi_get_vara_int_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L11153)
- [`document\netcdf\ncmpi_get_vara_long`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L11169)
- [`document\netcdf\ncmpi_get_vara_long_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L11185)
- [`document\netcdf\ncmpi_get_vara_longlong`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L11201)
- [`document\netcdf\ncmpi_get_vara_longlong_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L11217)
- [`document\netcdf\ncmpi_get_vara_schar`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L11233)
- [`document\netcdf\ncmpi_get_vara_schar_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L11249)
- [`document\netcdf\ncmpi_get_vara_short`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L11265)
- [`document\netcdf\ncmpi_get_vara_short_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L11281)
- [`document\netcdf\ncmpi_get_vara_text`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L11297)
- [`document\netcdf\ncmpi_get_vara_text_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L11313)
- [`document\netcdf\ncmpi_get_vara_uchar`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L11329)
- [`document\netcdf\ncmpi_get_vara_uchar_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L11345)
- [`document\netcdf\ncmpi_get_vara_uint`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L11361)
- [`document\netcdf\ncmpi_get_vara_uint_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L11377)
- [`document\netcdf\ncmpi_get_vara_ulonglong`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L11393)
- [`document\netcdf\ncmpi_get_vara_ulonglong_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L11409)
- [`document\netcdf\ncmpi_get_vara_ushort`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L11425)
- [`document\netcdf\ncmpi_get_vara_ushort_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L11441)
- [`document\netcdf\ncmpi_iget_vara`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L13262)
- [`document\netcdf\ncmpi_iget_vara_double`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L13281)
- [`document\netcdf\ncmpi_iget_vara_float`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L13298)
- [`document\netcdf\ncmpi_iget_vara_int`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L13315)
- [`document\netcdf\ncmpi_iget_vara_long`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L13332)
- [`document\netcdf\ncmpi_iget_vara_longlong`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L13349)
- [`document\netcdf\ncmpi_iget_vara_schar`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L13366)
- [`document\netcdf\ncmpi_iget_vara_short`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L13383)
- [`document\netcdf\ncmpi_iget_vara_text`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L13400)
- [`document\netcdf\ncmpi_iget_vara_uchar`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L13417)
- [`document\netcdf\ncmpi_iget_vara_uint`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L13434)
- [`document\netcdf\ncmpi_iget_vara_ulonglong`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L13451)
- [`document\netcdf\ncmpi_iget_vara_ushort`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L13468)

### Блок с шагом по координатам

stride выбирает расстояние между соседними элементами по каждой оси файла.

| Аргументы | Назначение и использование |
| --- | --- |
| `ncid`, `varid` | Идентификатор файла/группы и, при работе с данными, переменной. Суффиксы in/out различают источник и назначение копирования. |
| `ip` | Назначение чтения: буфер одной переменной или массив буферов для нескольких переменных. Типизированный суффикс выбирает представление элементов в памяти. |
| `start`, `count`, `startp`, `countp` | Indexp/start выбирает начальные координаты от 0, count — число элементов по каждой оси. Varn использует num пар starts/counts, mget/mput — num переменных из varids. |
| `stride`, `stridep` | Stride задаёт шаг по координатам файла. Imap задаёт шаг между элементами по осям в памяти, в единицах элементов, а не байтов; массивы относятся к отдельным переменным. |
| `bufcount`, `buftype` | Обобщённый PnetCDF-интерфейс описывает память количеством и MPI datatype; filetype задаёт расположение данных в файле для vard. |

- [`document\netcdf\nc_get_vars`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L7678)
- [`document\netcdf\nc_get_vars_double`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L7695)
- [`document\netcdf\nc_get_vars_float`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L7712)
- [`document\netcdf\nc_get_vars_int`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L7729)
- [`document\netcdf\nc_get_vars_long`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L7746)
- [`document\netcdf\nc_get_vars_longlong`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L7763)
- [`document\netcdf\nc_get_vars_schar`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L7780)
- [`document\netcdf\nc_get_vars_short`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L7797)
- [`document\netcdf\nc_get_vars_string`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L7814)
- [`document\netcdf\nc_get_vars_text`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L7831)
- [`document\netcdf\nc_get_vars_ubyte`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L7848)
- [`document\netcdf\nc_get_vars_uchar`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L7865)
- [`document\netcdf\nc_get_vars_uint`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L7882)
- [`document\netcdf\nc_get_vars_ulonglong`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L7899)
- [`document\netcdf\nc_get_vars_ushort`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L7916)
- [`document\netcdf\ncmpi_get_vars`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L12409)
- [`document\netcdf\ncmpi_get_vars_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L12428)
- [`document\netcdf\ncmpi_get_vars_double`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L12447)
- [`document\netcdf\ncmpi_get_vars_double_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L12464)
- [`document\netcdf\ncmpi_get_vars_float`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L12481)
- [`document\netcdf\ncmpi_get_vars_float_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L12498)
- [`document\netcdf\ncmpi_get_vars_int`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L12515)
- [`document\netcdf\ncmpi_get_vars_int_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L12532)
- [`document\netcdf\ncmpi_get_vars_long`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L12549)
- [`document\netcdf\ncmpi_get_vars_long_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L12566)
- [`document\netcdf\ncmpi_get_vars_longlong`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L12583)
- [`document\netcdf\ncmpi_get_vars_longlong_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L12600)
- [`document\netcdf\ncmpi_get_vars_schar`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L12617)
- [`document\netcdf\ncmpi_get_vars_schar_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L12634)
- [`document\netcdf\ncmpi_get_vars_short`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L12651)
- [`document\netcdf\ncmpi_get_vars_short_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L12668)
- [`document\netcdf\ncmpi_get_vars_text`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L12685)
- [`document\netcdf\ncmpi_get_vars_text_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L12702)
- [`document\netcdf\ncmpi_get_vars_uchar`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L12719)
- [`document\netcdf\ncmpi_get_vars_uchar_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L12736)
- [`document\netcdf\ncmpi_get_vars_uint`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L12753)
- [`document\netcdf\ncmpi_get_vars_uint_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L12770)
- [`document\netcdf\ncmpi_get_vars_ulonglong`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L12787)
- [`document\netcdf\ncmpi_get_vars_ulonglong_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L12804)
- [`document\netcdf\ncmpi_get_vars_ushort`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L12821)
- [`document\netcdf\ncmpi_get_vars_ushort_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L12838)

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

- [`document\netcdf\NC_NOTNC3_get_varm`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L4979)
- [`document\netcdf\nc_get_varm`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L7408)
- [`document\netcdf\nc_get_varm_double`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L7426)
- [`document\netcdf\nc_get_varm_float`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L7444)
- [`document\netcdf\nc_get_varm_int`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L7462)
- [`document\netcdf\nc_get_varm_long`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L7480)
- [`document\netcdf\nc_get_varm_longlong`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L7498)
- [`document\netcdf\nc_get_varm_schar`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L7516)
- [`document\netcdf\nc_get_varm_short`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L7534)
- [`document\netcdf\nc_get_varm_string`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L7552)
- [`document\netcdf\nc_get_varm_text`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L7570)
- [`document\netcdf\nc_get_varm_ubyte`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L7588)
- [`document\netcdf\nc_get_varm_uchar`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L7606)
- [`document\netcdf\nc_get_varm_uint`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L7624)
- [`document\netcdf\nc_get_varm_ulonglong`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L7642)
- [`document\netcdf\nc_get_varm_ushort`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L7660)
- [`document\netcdf\ncmpi_get_varm`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L11491)
- [`document\netcdf\ncmpi_get_varm_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L11511)
- [`document\netcdf\ncmpi_get_varm_double`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L11531)
- [`document\netcdf\ncmpi_get_varm_double_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L11549)
- [`document\netcdf\ncmpi_get_varm_float`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L11567)
- [`document\netcdf\ncmpi_get_varm_float_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L11585)
- [`document\netcdf\ncmpi_get_varm_int`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L11603)
- [`document\netcdf\ncmpi_get_varm_int_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L11621)
- [`document\netcdf\ncmpi_get_varm_long`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L11639)
- [`document\netcdf\ncmpi_get_varm_long_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L11657)
- [`document\netcdf\ncmpi_get_varm_longlong`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L11675)
- [`document\netcdf\ncmpi_get_varm_longlong_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L11693)
- [`document\netcdf\ncmpi_get_varm_schar`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L11711)
- [`document\netcdf\ncmpi_get_varm_schar_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L11729)
- [`document\netcdf\ncmpi_get_varm_short`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L11747)
- [`document\netcdf\ncmpi_get_varm_short_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L11765)
- [`document\netcdf\ncmpi_get_varm_text`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L11783)
- [`document\netcdf\ncmpi_get_varm_text_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L11801)
- [`document\netcdf\ncmpi_get_varm_uchar`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L11819)
- [`document\netcdf\ncmpi_get_varm_uchar_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L11837)
- [`document\netcdf\ncmpi_get_varm_uint`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L11855)
- [`document\netcdf\ncmpi_get_varm_uint_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L11873)
- [`document\netcdf\ncmpi_get_varm_ulonglong`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L11891)
- [`document\netcdf\ncmpi_get_varm_ulonglong_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L11909)
- [`document\netcdf\ncmpi_get_varm_ushort`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L11927)
- [`document\netcdf\ncmpi_get_varm_ushort_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L11945)
- [`document\netcdf\ncmpi_iget_varm`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L13485)
- [`document\netcdf\ncmpi_iget_varm_double`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L13506)
- [`document\netcdf\ncmpi_iget_varm_float`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L13525)
- [`document\netcdf\ncmpi_iget_varm_int`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L13544)
- [`document\netcdf\ncmpi_iget_varm_long`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L13563)
- [`document\netcdf\ncmpi_iget_varm_longlong`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L13582)
- [`document\netcdf\ncmpi_iget_varm_schar`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L13601)
- [`document\netcdf\ncmpi_iget_varm_short`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L13620)
- [`document\netcdf\ncmpi_iget_varm_text`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L13639)
- [`document\netcdf\ncmpi_iget_varm_uchar`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L13658)
- [`document\netcdf\ncmpi_iget_varm_uint`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L13677)
- [`document\netcdf\ncmpi_iget_varm_ulonglong`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L13696)
- [`document\netcdf\ncmpi_iget_varm_ushort`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L13715)

### Вся переменная

Варианты с _all в PnetCDF являются коллективными; iget/iput возвращают запрос для последующего завершения.

| Аргументы | Назначение и использование |
| --- | --- |
| `ncid`, `varid` | Идентификатор файла/группы и, при работе с данными, переменной. Суффиксы in/out различают источник и назначение копирования. |
| `ip` | Назначение чтения: буфер одной переменной или массив буферов для нескольких переменных. Типизированный суффикс выбирает представление элементов в памяти. |
| `bufcount`, `buftype` | Обобщённый PnetCDF-интерфейс описывает память количеством и MPI datatype; filetype задаёт расположение данных в файле для vard. |
| `req` | Получает идентификатор неблокирующего запроса. Его передают wait/wait_all; используемый запросом буфер сохраняют до завершения. |

- [`document\netcdf\NC_NOTNC4_get_var_chunk_cache`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L5181)
- [`document\netcdf\nc_get_var`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L6717)
- [`document\netcdf\nc_get_var_chunk_cache`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L6956)
- [`document\netcdf\nc_get_var_double`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L6972)
- [`document\netcdf\nc_get_var_float`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L6986)
- [`document\netcdf\nc_get_var_int`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L7000)
- [`document\netcdf\nc_get_var_long`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L7014)
- [`document\netcdf\nc_get_var_longlong`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L7028)
- [`document\netcdf\nc_get_var_schar`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L7042)
- [`document\netcdf\nc_get_var_short`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L7056)
- [`document\netcdf\nc_get_var_string`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L7070)
- [`document\netcdf\nc_get_var_text`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L7084)
- [`document\netcdf\nc_get_var_ubyte`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L7098)
- [`document\netcdf\nc_get_var_uchar`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L7112)
- [`document\netcdf\nc_get_var_uint`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L7126)
- [`document\netcdf\nc_get_var_ulonglong`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L7140)
- [`document\netcdf\nc_get_var_ushort`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L7154)
- [`document\netcdf\ncmpi_get_var`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L10275)
- [`document\netcdf\ncmpi_get_var_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L10685)
- [`document\netcdf\ncmpi_get_var_double`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L10701)
- [`document\netcdf\ncmpi_get_var_double_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L10715)
- [`document\netcdf\ncmpi_get_var_float`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L10729)
- [`document\netcdf\ncmpi_get_var_float_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L10743)
- [`document\netcdf\ncmpi_get_var_int`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L10757)
- [`document\netcdf\ncmpi_get_var_int_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L10771)
- [`document\netcdf\ncmpi_get_var_long`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L10785)
- [`document\netcdf\ncmpi_get_var_long_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L10799)
- [`document\netcdf\ncmpi_get_var_longlong`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L10813)
- [`document\netcdf\ncmpi_get_var_longlong_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L10827)
- [`document\netcdf\ncmpi_get_var_schar`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L10841)
- [`document\netcdf\ncmpi_get_var_schar_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L10855)
- [`document\netcdf\ncmpi_get_var_short`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L10869)
- [`document\netcdf\ncmpi_get_var_short_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L10883)
- [`document\netcdf\ncmpi_get_var_text`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L10897)
- [`document\netcdf\ncmpi_get_var_text_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L10911)
- [`document\netcdf\ncmpi_get_var_uchar`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L10925)
- [`document\netcdf\ncmpi_get_var_uchar_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L10939)
- [`document\netcdf\ncmpi_get_var_uint`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L10953)
- [`document\netcdf\ncmpi_get_var_uint_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L10967)
- [`document\netcdf\ncmpi_get_var_ulonglong`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L10981)
- [`document\netcdf\ncmpi_get_var_ulonglong_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L10995)
- [`document\netcdf\ncmpi_get_var_ushort`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L11009)
- [`document\netcdf\ncmpi_get_var_ushort_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L11023)
- [`document\netcdf\ncmpi_iget_var`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L12855)
- [`document\netcdf\ncmpi_iget_var_double`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L13082)
- [`document\netcdf\ncmpi_iget_var_float`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L13097)
- [`document\netcdf\ncmpi_iget_var_int`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L13112)
- [`document\netcdf\ncmpi_iget_var_long`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L13127)
- [`document\netcdf\ncmpi_iget_var_longlong`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L13142)
- [`document\netcdf\ncmpi_iget_var_schar`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L13157)
- [`document\netcdf\ncmpi_iget_var_short`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L13172)
- [`document\netcdf\ncmpi_iget_var_text`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L13187)
- [`document\netcdf\ncmpi_iget_var_uchar`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L13202)
- [`document\netcdf\ncmpi_iget_var_uint`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L13217)
- [`document\netcdf\ncmpi_iget_var_ulonglong`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L13232)
- [`document\netcdf\ncmpi_iget_var_ushort`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L13247)

### Переменная длина, cache и интерфейсы форматов

| Аргументы | Назначение и использование |
| --- | --- |
| `ncid` | Идентификатор файла/группы и, при работе с данными, переменной. Суффиксы in/out различают источник и назначение копирования. |
| `typeid1` | Тип хранимого или передаваемого значения. Аргументы с окончанием p возвращают идентификатор типа там, где метод его создаёт/запрашивает. |
| `vlen_element`, `len`, `data`, `typeid1` | Variable-length значение, число его элементов и данные. get_vlen_element читает содержимое, put_vlen_element формирует значение заданного типа. |
| `arg1`, `arg2`, `arg3`, `arg4`, `arg5` | В сигнатурах NC_NOTNC4_get/put_vlen_element позиции arg1–5 соответствуют ncid, typeid1, vlen_element, len и data. У get len передаётся как место результата, у put — как число элементов. |

- [`document\netcdf\NC_NOTNC4_get_vlen_element`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L5197)
- [`document\netcdf\nc_get_vlen_element`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L7933)

[Все группы операторов](../operators.ru.md) · [Многомерные научные данные](document-netcdf.ru.md)
