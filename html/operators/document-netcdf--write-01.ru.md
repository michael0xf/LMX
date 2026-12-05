# Запись переменных — 1

Запись переменных — библиотеки netCDF и PnetCDF.

[Все группы операторов](../operators.ru.md) · [Многомерные научные данные](document-netcdf.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\netcdf`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| netCDF | [Справка](../../docs/core_catalog/bindings/scientific_formats_netcdf.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3) | Чтение и запись научных массивов, размерностей, переменных и метаданных. |
| PnetCDF | [Справка](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3) | Параллельный NetCDF предоставляет метаданные научных массивов и ввод-вывод через файловые дескрипторы с поддержкой MPI. |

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

- [`document\netcdf\ncmpi_bput_varn`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L9372)
- [`document\netcdf\ncmpi_bput_varn_double`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L9392)
- [`document\netcdf\ncmpi_bput_varn_float`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L9410)
- [`document\netcdf\ncmpi_bput_varn_int`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L9428)
- [`document\netcdf\ncmpi_bput_varn_long`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L9446)
- [`document\netcdf\ncmpi_bput_varn_longlong`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L9464)
- [`document\netcdf\ncmpi_bput_varn_schar`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L9482)
- [`document\netcdf\ncmpi_bput_varn_short`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L9500)
- [`document\netcdf\ncmpi_bput_varn_text`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L9518)
- [`document\netcdf\ncmpi_bput_varn_uchar`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L9536)
- [`document\netcdf\ncmpi_bput_varn_uint`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L9554)
- [`document\netcdf\ncmpi_bput_varn_ulonglong`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L9572)
- [`document\netcdf\ncmpi_bput_varn_ushort`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L9590)
- [`document\netcdf\ncmpi_iput_varn`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L15698)
- [`document\netcdf\ncmpi_iput_varn_double`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L15718)
- [`document\netcdf\ncmpi_iput_varn_float`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L15736)
- [`document\netcdf\ncmpi_iput_varn_int`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L15754)
- [`document\netcdf\ncmpi_iput_varn_long`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L15772)
- [`document\netcdf\ncmpi_iput_varn_longlong`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L15790)
- [`document\netcdf\ncmpi_iput_varn_schar`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L15808)
- [`document\netcdf\ncmpi_iput_varn_short`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L15826)
- [`document\netcdf\ncmpi_iput_varn_text`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L15844)
- [`document\netcdf\ncmpi_iput_varn_uchar`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L15862)
- [`document\netcdf\ncmpi_iput_varn_uint`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L15880)
- [`document\netcdf\ncmpi_iput_varn_ulonglong`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L15898)
- [`document\netcdf\ncmpi_iput_varn_ushort`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L15916)
- [`document\netcdf\ncmpi_mput_var`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L18400)
- [`document\netcdf\ncmpi_mput_var1`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L18417)
- [`document\netcdf\ncmpi_mput_var1_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L18435)
- [`document\netcdf\ncmpi_mput_var1_double`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L18453)
- [`document\netcdf\ncmpi_mput_var1_double_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L18469)
- [`document\netcdf\ncmpi_mput_var1_float`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L18485)
- [`document\netcdf\ncmpi_mput_var1_float_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L18501)
- [`document\netcdf\ncmpi_mput_var1_int`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L18517)
- [`document\netcdf\ncmpi_mput_var1_int_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L18533)
- [`document\netcdf\ncmpi_mput_var1_long`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L18549)
- [`document\netcdf\ncmpi_mput_var1_long_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L18565)
- [`document\netcdf\ncmpi_mput_var1_longlong`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L18581)
- [`document\netcdf\ncmpi_mput_var1_longlong_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L18597)
- [`document\netcdf\ncmpi_mput_var1_schar`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L18613)
- [`document\netcdf\ncmpi_mput_var1_schar_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L18629)
- [`document\netcdf\ncmpi_mput_var1_short`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L18645)
- [`document\netcdf\ncmpi_mput_var1_short_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L18661)
- [`document\netcdf\ncmpi_mput_var1_text`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L18677)
- [`document\netcdf\ncmpi_mput_var1_text_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L18693)
- [`document\netcdf\ncmpi_mput_var1_uchar`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L18709)
- [`document\netcdf\ncmpi_mput_var1_uchar_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L18725)
- [`document\netcdf\ncmpi_mput_var1_uint`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L18741)
- [`document\netcdf\ncmpi_mput_var1_uint_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L18757)
- [`document\netcdf\ncmpi_mput_var1_ulonglong`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L18773)
- [`document\netcdf\ncmpi_mput_var1_ulonglong_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L18789)
- [`document\netcdf\ncmpi_mput_var1_ushort`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L18805)
- [`document\netcdf\ncmpi_mput_var1_ushort_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L18821)
- [`document\netcdf\ncmpi_mput_var_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L18837)
- [`document\netcdf\ncmpi_mput_var_double`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L18854)
- [`document\netcdf\ncmpi_mput_var_double_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L18869)
- [`document\netcdf\ncmpi_mput_var_float`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L18884)
- [`document\netcdf\ncmpi_mput_var_float_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L18899)
- [`document\netcdf\ncmpi_mput_var_int`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L18914)
- [`document\netcdf\ncmpi_mput_var_int_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L18929)
- [`document\netcdf\ncmpi_mput_var_long`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L18944)
- [`document\netcdf\ncmpi_mput_var_long_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L18959)
- [`document\netcdf\ncmpi_mput_var_longlong`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L18974)
- [`document\netcdf\ncmpi_mput_var_longlong_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L18989)
- [`document\netcdf\ncmpi_mput_var_schar`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L19004)
- [`document\netcdf\ncmpi_mput_var_schar_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L19019)
- [`document\netcdf\ncmpi_mput_var_short`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L19034)
- [`document\netcdf\ncmpi_mput_var_short_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L19049)
- [`document\netcdf\ncmpi_mput_var_text`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L19064)
- [`document\netcdf\ncmpi_mput_var_text_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L19079)
- [`document\netcdf\ncmpi_mput_var_uchar`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L19094)
- [`document\netcdf\ncmpi_mput_var_uchar_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L19109)
- [`document\netcdf\ncmpi_mput_var_uint`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L19124)
- [`document\netcdf\ncmpi_mput_var_uint_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L19139)
- [`document\netcdf\ncmpi_mput_var_ulonglong`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L19154)
- [`document\netcdf\ncmpi_mput_var_ulonglong_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L19169)
- [`document\netcdf\ncmpi_mput_var_ushort`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L19184)
- [`document\netcdf\ncmpi_mput_var_ushort_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L19199)
- [`document\netcdf\ncmpi_mput_vara`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L19214)
- [`document\netcdf\ncmpi_mput_vara_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L19233)
- [`document\netcdf\ncmpi_mput_vara_double`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L19252)
- [`document\netcdf\ncmpi_mput_vara_double_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L19269)
- [`document\netcdf\ncmpi_mput_vara_float`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L19286)
- [`document\netcdf\ncmpi_mput_vara_float_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L19303)
- [`document\netcdf\ncmpi_mput_vara_int`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L19320)
- [`document\netcdf\ncmpi_mput_vara_int_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L19337)
- [`document\netcdf\ncmpi_mput_vara_long`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L19354)
- [`document\netcdf\ncmpi_mput_vara_long_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L19371)
- [`document\netcdf\ncmpi_mput_vara_longlong`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L19388)
- [`document\netcdf\ncmpi_mput_vara_longlong_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L19405)
- [`document\netcdf\ncmpi_mput_vara_schar`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L19422)

### Один элемент

Индекс содержит по одной координате для каждого измерения переменной.

| Аргументы | Назначение и использование |
| --- | --- |
| `ncid`, `varid` | Идентификатор файла/группы и, при работе с данными, переменной. Суффиксы in/out различают источник и назначение копирования. |
| `op` | Источник записи: буфер значений или массив буферов. Типизированный вариант задаёт представление исходных элементов в памяти. |
| `start`, `indexp` | Indexp/start выбирает начальные координаты от 0, count — число элементов по каждой оси. Varn использует num пар starts/counts, mget/mput — num переменных из varids. |
| `bufcount`, `buftype` | Обобщённый PnetCDF-интерфейс описывает память количеством и MPI datatype; filetype задаёт расположение данных в файле для vard. |
| `req` | Получает идентификатор неблокирующего запроса. Его передают wait/wait_all; используемый запросом буфер сохраняют до завершения. |

- [`document\netcdf\nc_put_var1`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L9458)
- [`document\netcdf\nc_put_var1_double`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L9473)
- [`document\netcdf\nc_put_var1_float`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L9488)
- [`document\netcdf\nc_put_var1_int`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L9503)
- [`document\netcdf\nc_put_var1_long`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L9518)
- [`document\netcdf\nc_put_var1_longlong`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L9533)
- [`document\netcdf\nc_put_var1_schar`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L9548)
- [`document\netcdf\nc_put_var1_short`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L9563)
- [`document\netcdf\nc_put_var1_string`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L9578)
- [`document\netcdf\nc_put_var1_text`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L9593)
- [`document\netcdf\nc_put_var1_ubyte`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L9608)
- [`document\netcdf\nc_put_var1_uchar`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L9623)
- [`document\netcdf\nc_put_var1_uint`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L9638)
- [`document\netcdf\nc_put_var1_ulonglong`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L9653)
- [`document\netcdf\nc_put_var1_ushort`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L9668)
- [`document\netcdf\ncmpi_bput_var1`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L8510)
- [`document\netcdf\ncmpi_bput_var1_double`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L8528)
- [`document\netcdf\ncmpi_bput_var1_float`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L8544)
- [`document\netcdf\ncmpi_bput_var1_int`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L8560)
- [`document\netcdf\ncmpi_bput_var1_long`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L8576)
- [`document\netcdf\ncmpi_bput_var1_longlong`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L8592)
- [`document\netcdf\ncmpi_bput_var1_schar`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L8608)
- [`document\netcdf\ncmpi_bput_var1_short`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L8624)
- [`document\netcdf\ncmpi_bput_var1_text`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L8640)
- [`document\netcdf\ncmpi_bput_var1_uchar`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L8656)
- [`document\netcdf\ncmpi_bput_var1_uint`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L8672)
- [`document\netcdf\ncmpi_bput_var1_ulonglong`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L8688)
- [`document\netcdf\ncmpi_bput_var1_ushort`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L8704)
- [`document\netcdf\ncmpi_iput_var1`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L14836)
- [`document\netcdf\ncmpi_iput_var1_double`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L14854)
- [`document\netcdf\ncmpi_iput_var1_float`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L14870)
- [`document\netcdf\ncmpi_iput_var1_int`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L14886)
- [`document\netcdf\ncmpi_iput_var1_long`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L14902)
- [`document\netcdf\ncmpi_iput_var1_longlong`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L14918)
- [`document\netcdf\ncmpi_iput_var1_schar`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L14934)
- [`document\netcdf\ncmpi_iput_var1_short`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L14950)
- [`document\netcdf\ncmpi_iput_var1_text`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L14966)
- [`document\netcdf\ncmpi_iput_var1_uchar`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L14982)
- [`document\netcdf\ncmpi_iput_var1_uint`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L14998)
- [`document\netcdf\ncmpi_iput_var1_ulonglong`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L15014)
- [`document\netcdf\ncmpi_iput_var1_ushort`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L15030)

### Прямоугольный блок

start задаёт начало, count — число элементов по каждой оси.

| Аргументы | Назначение и использование |
| --- | --- |
| `ncid`, `varid` | Идентификатор файла/группы и, при работе с данными, переменной. Суффиксы in/out различают источник и назначение копирования. |
| `op`, `value` | Источник записи: буфер значений или массив буферов. Типизированный вариант задаёт представление исходных элементов в памяти. |
| `start`, `count`, `startp`, `countp` | Indexp/start выбирает начальные координаты от 0, count — число элементов по каждой оси. Varn использует num пар starts/counts, mget/mput — num переменных из varids. |
| `bufcount`, `buftype` | Обобщённый PnetCDF-интерфейс описывает память количеством и MPI datatype; filetype задаёт расположение данных в файле для vard. |
| `req` | Получает идентификатор неблокирующего запроса. Его передают wait/wait_all; используемый запросом буфер сохраняют до завершения. |

- [`document\netcdf\NC_RO_put_vara`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L5703)
- [`document\netcdf\nc_put_vara`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L9879)
- [`document\netcdf\nc_put_vara_double`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L9895)
- [`document\netcdf\nc_put_vara_float`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L9911)
- [`document\netcdf\nc_put_vara_int`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L9927)
- [`document\netcdf\nc_put_vara_long`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L9943)
- [`document\netcdf\nc_put_vara_longlong`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L9959)
- [`document\netcdf\nc_put_vara_schar`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L9975)
- [`document\netcdf\nc_put_vara_short`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L9991)
- [`document\netcdf\nc_put_vara_string`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L10007)
- [`document\netcdf\nc_put_vara_text`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L10023)
- [`document\netcdf\nc_put_vara_ubyte`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L10039)
- [`document\netcdf\nc_put_vara_uchar`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L10055)
- [`document\netcdf\nc_put_vara_uint`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L10071)
- [`document\netcdf\nc_put_vara_ulonglong`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L10087)
- [`document\netcdf\nc_put_vara_ushort`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L10103)
- [`document\netcdf\ncmpi_bput_vara`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L8900)
- [`document\netcdf\ncmpi_bput_vara_double`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L8919)
- [`document\netcdf\ncmpi_bput_vara_float`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L8936)
- [`document\netcdf\ncmpi_bput_vara_int`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L8953)
- [`document\netcdf\ncmpi_bput_vara_long`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L8970)
- [`document\netcdf\ncmpi_bput_vara_longlong`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L8987)
- [`document\netcdf\ncmpi_bput_vara_schar`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L9004)
- [`document\netcdf\ncmpi_bput_vara_short`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L9021)
- [`document\netcdf\ncmpi_bput_vara_text`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L9038)
- [`document\netcdf\ncmpi_bput_vara_uchar`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L9055)
- [`document\netcdf\ncmpi_bput_vara_uint`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L9072)
- [`document\netcdf\ncmpi_bput_vara_ulonglong`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L9089)
- [`document\netcdf\ncmpi_bput_vara_ushort`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L9106)
- [`document\netcdf\ncmpi_iput_vara`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L15226)
- [`document\netcdf\ncmpi_iput_vara_double`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L15245)
- [`document\netcdf\ncmpi_iput_vara_float`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L15262)
- [`document\netcdf\ncmpi_iput_vara_int`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L15279)
- [`document\netcdf\ncmpi_iput_vara_long`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L15296)
- [`document\netcdf\ncmpi_iput_vara_longlong`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L15313)
- [`document\netcdf\ncmpi_iput_vara_schar`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L15330)
- [`document\netcdf\ncmpi_iput_vara_short`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L15347)
- [`document\netcdf\ncmpi_iput_vara_text`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L15364)
- [`document\netcdf\ncmpi_iput_vara_uchar`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L15381)
- [`document\netcdf\ncmpi_iput_vara_uint`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L15398)
- [`document\netcdf\ncmpi_iput_vara_ulonglong`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L15415)
- [`document\netcdf\ncmpi_iput_vara_ushort`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L15432)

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

- [`document\netcdf\nc_put_vars`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L10389)
- [`document\netcdf\nc_put_vars_double`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L10406)
- [`document\netcdf\nc_put_vars_float`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L10423)
- [`document\netcdf\nc_put_vars_int`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L10440)
- [`document\netcdf\nc_put_vars_long`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L10457)
- [`document\netcdf\nc_put_vars_longlong`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L10474)
- [`document\netcdf\nc_put_vars_schar`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L10491)
- [`document\netcdf\nc_put_vars_short`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L10508)
- [`document\netcdf\nc_put_vars_string`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L10525)
- [`document\netcdf\nc_put_vars_text`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L10542)
- [`document\netcdf\nc_put_vars_ubyte`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L10559)
- [`document\netcdf\nc_put_vars_uchar`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L10576)
- [`document\netcdf\nc_put_vars_uint`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L10593)
- [`document\netcdf\nc_put_vars_ulonglong`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L10610)
- [`document\netcdf\nc_put_vars_ushort`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L10627)
- [`document\netcdf\ncmpi_bput_vars`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L9608)
- [`document\netcdf\ncmpi_bput_vars_double`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L9628)
- [`document\netcdf\ncmpi_bput_vars_float`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L9646)
- [`document\netcdf\ncmpi_bput_vars_int`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L9664)
- [`document\netcdf\ncmpi_bput_vars_long`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L9682)
- [`document\netcdf\ncmpi_bput_vars_longlong`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L9700)
- [`document\netcdf\ncmpi_bput_vars_schar`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L9718)
- [`document\netcdf\ncmpi_bput_vars_short`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L9736)
- [`document\netcdf\ncmpi_bput_vars_text`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L9754)
- [`document\netcdf\ncmpi_bput_vars_uchar`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L9772)
- [`document\netcdf\ncmpi_bput_vars_uint`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L9790)
- [`document\netcdf\ncmpi_bput_vars_ulonglong`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L9808)
- [`document\netcdf\ncmpi_bput_vars_ushort`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L9826)
- [`document\netcdf\ncmpi_iput_vars`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L15934)
- [`document\netcdf\ncmpi_iput_vars_double`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L15954)
- [`document\netcdf\ncmpi_iput_vars_float`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L15972)
- [`document\netcdf\ncmpi_iput_vars_int`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L15990)
- [`document\netcdf\ncmpi_iput_vars_long`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L16008)
- [`document\netcdf\ncmpi_iput_vars_longlong`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L16026)
- [`document\netcdf\ncmpi_iput_vars_schar`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L16044)
- [`document\netcdf\ncmpi_iput_vars_short`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L16062)
- [`document\netcdf\ncmpi_iput_vars_text`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L16080)
- [`document\netcdf\ncmpi_iput_vars_uchar`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L16098)
- [`document\netcdf\ncmpi_iput_vars_uint`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L16116)
- [`document\netcdf\ncmpi_iput_vars_ulonglong`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L16134)
- [`document\netcdf\ncmpi_iput_vars_ushort`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L16152)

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

- [`document\netcdf\NC_NOTNC3_put_varm`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L4998)
- [`document\netcdf\nc_put_varm`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L10119)
- [`document\netcdf\nc_put_varm_double`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L10137)
- [`document\netcdf\nc_put_varm_float`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L10155)
- [`document\netcdf\nc_put_varm_int`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L10173)
- [`document\netcdf\nc_put_varm_long`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L10191)
- [`document\netcdf\nc_put_varm_longlong`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L10209)
- [`document\netcdf\nc_put_varm_schar`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L10227)
- [`document\netcdf\nc_put_varm_short`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L10245)
- [`document\netcdf\nc_put_varm_string`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L10263)
- [`document\netcdf\nc_put_varm_text`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L10281)
- [`document\netcdf\nc_put_varm_ubyte`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L10299)
- [`document\netcdf\nc_put_varm_uchar`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L10317)
- [`document\netcdf\nc_put_varm_uint`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L10335)
- [`document\netcdf\nc_put_varm_ulonglong`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L10353)
- [`document\netcdf\nc_put_varm_ushort`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L10371)
- [`document\netcdf\ncmpi_bput_varm`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L9123)
- [`document\netcdf\ncmpi_bput_varm_double`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L9144)
- [`document\netcdf\ncmpi_bput_varm_float`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L9163)
- [`document\netcdf\ncmpi_bput_varm_int`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L9182)
- [`document\netcdf\ncmpi_bput_varm_long`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L9201)
- [`document\netcdf\ncmpi_bput_varm_longlong`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L9220)
- [`document\netcdf\ncmpi_bput_varm_schar`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L9239)
- [`document\netcdf\ncmpi_bput_varm_short`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L9258)
- [`document\netcdf\ncmpi_bput_varm_text`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L9277)
- [`document\netcdf\ncmpi_bput_varm_uchar`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L9296)
- [`document\netcdf\ncmpi_bput_varm_uint`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L9315)
- [`document\netcdf\ncmpi_bput_varm_ulonglong`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L9334)
- [`document\netcdf\ncmpi_bput_varm_ushort`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L9353)
- [`document\netcdf\ncmpi_iput_varm`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L15449)
- [`document\netcdf\ncmpi_iput_varm_double`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L15470)
- [`document\netcdf\ncmpi_iput_varm_float`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L15489)
- [`document\netcdf\ncmpi_iput_varm_int`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L15508)
- [`document\netcdf\ncmpi_iput_varm_long`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L15527)
- [`document\netcdf\ncmpi_iput_varm_longlong`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L15546)
- [`document\netcdf\ncmpi_iput_varm_schar`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L15565)
- [`document\netcdf\ncmpi_iput_varm_short`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L15584)
- [`document\netcdf\ncmpi_iput_varm_text`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L15603)
- [`document\netcdf\ncmpi_iput_varm_uchar`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L15622)
- [`document\netcdf\ncmpi_iput_varm_uint`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L15641)
- [`document\netcdf\ncmpi_iput_varm_ulonglong`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L15660)
- [`document\netcdf\ncmpi_iput_varm_ushort`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L15679)

### Вся переменная

Варианты с _all в PnetCDF являются коллективными; iget/iput возвращают запрос для последующего завершения.

| Аргументы | Назначение и использование |
| --- | --- |
| `ncid`, `varid` | Идентификатор файла/группы и, при работе с данными, переменной. Суффиксы in/out различают источник и назначение копирования. |
| `op` | Источник записи: буфер значений или массив буферов. Типизированный вариант задаёт представление исходных элементов в памяти. |
| `bufcount`, `buftype` | Обобщённый PnetCDF-интерфейс описывает память количеством и MPI datatype; filetype задаёт расположение данных в файле для vard. |
| `req` | Получает идентификатор неблокирующего запроса. Его передают wait/wait_all; используемый запросом буфер сохраняют до завершения. |

- [`document\netcdf\nc_put_var`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L9444)
- [`document\netcdf\nc_put_var_double`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L9683)
- [`document\netcdf\nc_put_var_float`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L9697)
- [`document\netcdf\nc_put_var_int`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L9711)
- [`document\netcdf\nc_put_var_long`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L9725)
- [`document\netcdf\nc_put_var_longlong`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L9739)
- [`document\netcdf\nc_put_var_schar`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L9753)
- [`document\netcdf\nc_put_var_short`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L9767)
- [`document\netcdf\nc_put_var_string`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L9781)
- [`document\netcdf\nc_put_var_text`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L9795)
- [`document\netcdf\nc_put_var_ubyte`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L9809)
- [`document\netcdf\nc_put_var_uchar`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L9823)
- [`document\netcdf\nc_put_var_uint`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L9837)
- [`document\netcdf\nc_put_var_ulonglong`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L9851)
- [`document\netcdf\nc_put_var_ushort`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L9865)
- [`document\netcdf\ncmpi_bput_var`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L8493)
- [`document\netcdf\ncmpi_bput_var_double`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L8720)
- [`document\netcdf\ncmpi_bput_var_float`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L8735)
- [`document\netcdf\ncmpi_bput_var_int`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L8750)
- [`document\netcdf\ncmpi_bput_var_long`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L8765)
- [`document\netcdf\ncmpi_bput_var_longlong`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L8780)
- [`document\netcdf\ncmpi_bput_var_schar`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L8795)
- [`document\netcdf\ncmpi_bput_var_short`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L8810)
- [`document\netcdf\ncmpi_bput_var_text`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L8825)
- [`document\netcdf\ncmpi_bput_var_uchar`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L8840)
- [`document\netcdf\ncmpi_bput_var_uint`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L8855)
- [`document\netcdf\ncmpi_bput_var_ulonglong`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L8870)
- [`document\netcdf\ncmpi_bput_var_ushort`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L8885)
- [`document\netcdf\ncmpi_iput_var`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L14819)
- [`document\netcdf\ncmpi_iput_var_double`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L15046)
- [`document\netcdf\ncmpi_iput_var_float`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L15061)
- [`document\netcdf\ncmpi_iput_var_int`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L15076)
- [`document\netcdf\ncmpi_iput_var_long`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L15091)
- [`document\netcdf\ncmpi_iput_var_longlong`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L15106)
- [`document\netcdf\ncmpi_iput_var_schar`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L15121)
- [`document\netcdf\ncmpi_iput_var_short`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L15136)
- [`document\netcdf\ncmpi_iput_var_text`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L15151)
- [`document\netcdf\ncmpi_iput_var_uchar`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L15166)
- [`document\netcdf\ncmpi_iput_var_uint`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L15181)
- [`document\netcdf\ncmpi_iput_var_ulonglong`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L15196)
- [`document\netcdf\ncmpi_iput_var_ushort`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L15211)

### Переменная длина, cache и интерфейсы форматов

| Аргументы | Назначение и использование |
| --- | --- |
| `ncid` | Идентификатор файла/группы и, при работе с данными, переменной. Суффиксы in/out различают источник и назначение копирования. |
| `typeid1` | Тип хранимого или передаваемого значения. Аргументы с окончанием p возвращают идентификатор типа там, где метод его создаёт/запрашивает. |
| `vlen_element`, `len`, `data`, `typeid1` | Variable-length значение, число его элементов и данные. get_vlen_element читает содержимое, put_vlen_element формирует значение заданного типа. |
| `arg1`, `arg2`, `arg3`, `arg4`, `arg5` | В сигнатурах NC_NOTNC4_get/put_vlen_element позиции arg1–5 соответствуют ncid, typeid1, vlen_element, len и data. У get len передаётся как место результата, у put — как число элементов. |

- [`document\netcdf\NC_NOTNC4_put_vlen_element`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L5530)
- [`document\netcdf\nc_put_vlen_element`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L10644)

[Все группы операторов](../operators.ru.md) · [Многомерные научные данные](document-netcdf.ru.md)
