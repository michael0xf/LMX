# Чтение переменных — 2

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
| `bufs`, `ip` | Назначение чтения: буфер одной переменной или массив буферов для нескольких переменных. Типизированный суффикс выбирает представление элементов в памяти. |
| `num`, `varids`, `starts`, `counts` | Indexp/start выбирает начальные координаты от 0, count — число элементов по каждой оси. Varn использует num пар starts/counts, mget/mput — num переменных из varids. |
| `strides`, `imaps` | Stride задаёт шаг по координатам файла. Imap задаёт шаг между элементами по осям в памяти, в единицах элементов, а не байтов; массивы относятся к отдельным переменным. |
| `bufcounts`, `datatypes` | Обобщённый PnetCDF-интерфейс описывает память количеством и MPI datatype; filetype задаёт расположение данных в файле для vard. |
| `req` | Получает идентификатор неблокирующего запроса. Его передают wait/wait_all; используемый запросом буфер сохраняют до завершения. |

- [`document\netcdf\ncmpi_iget_varn_uint`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L13916)
- [`document\netcdf\ncmpi_iget_varn_ulonglong`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L13934)
- [`document\netcdf\ncmpi_iget_varn_ushort`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L13952)
- [`document\netcdf\ncmpi_mget_var`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L16170)
- [`document\netcdf\ncmpi_mget_var1`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L16187)
- [`document\netcdf\ncmpi_mget_var1_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L16205)
- [`document\netcdf\ncmpi_mget_var1_double`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L16223)
- [`document\netcdf\ncmpi_mget_var1_double_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L16239)
- [`document\netcdf\ncmpi_mget_var1_float`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L16255)
- [`document\netcdf\ncmpi_mget_var1_float_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L16271)
- [`document\netcdf\ncmpi_mget_var1_int`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L16287)
- [`document\netcdf\ncmpi_mget_var1_int_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L16303)
- [`document\netcdf\ncmpi_mget_var1_long`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L16319)
- [`document\netcdf\ncmpi_mget_var1_long_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L16335)
- [`document\netcdf\ncmpi_mget_var1_longlong`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L16351)
- [`document\netcdf\ncmpi_mget_var1_longlong_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L16367)
- [`document\netcdf\ncmpi_mget_var1_schar`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L16383)
- [`document\netcdf\ncmpi_mget_var1_schar_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L16399)
- [`document\netcdf\ncmpi_mget_var1_short`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L16415)
- [`document\netcdf\ncmpi_mget_var1_short_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L16431)
- [`document\netcdf\ncmpi_mget_var1_text`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L16447)
- [`document\netcdf\ncmpi_mget_var1_text_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L16463)
- [`document\netcdf\ncmpi_mget_var1_uchar`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L16479)
- [`document\netcdf\ncmpi_mget_var1_uchar_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L16495)
- [`document\netcdf\ncmpi_mget_var1_uint`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L16511)
- [`document\netcdf\ncmpi_mget_var1_uint_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L16527)
- [`document\netcdf\ncmpi_mget_var1_ulonglong`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L16543)
- [`document\netcdf\ncmpi_mget_var1_ulonglong_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L16559)
- [`document\netcdf\ncmpi_mget_var1_ushort`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L16575)
- [`document\netcdf\ncmpi_mget_var1_ushort_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L16591)
- [`document\netcdf\ncmpi_mget_var_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L16607)
- [`document\netcdf\ncmpi_mget_var_double`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L16624)
- [`document\netcdf\ncmpi_mget_var_double_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L16639)
- [`document\netcdf\ncmpi_mget_var_float`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L16654)
- [`document\netcdf\ncmpi_mget_var_float_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L16669)
- [`document\netcdf\ncmpi_mget_var_int`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L16684)
- [`document\netcdf\ncmpi_mget_var_int_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L16699)
- [`document\netcdf\ncmpi_mget_var_long`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L16714)
- [`document\netcdf\ncmpi_mget_var_long_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L16729)
- [`document\netcdf\ncmpi_mget_var_longlong`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L16744)
- [`document\netcdf\ncmpi_mget_var_longlong_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L16759)
- [`document\netcdf\ncmpi_mget_var_schar`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L16774)
- [`document\netcdf\ncmpi_mget_var_schar_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L16789)
- [`document\netcdf\ncmpi_mget_var_short`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L16804)
- [`document\netcdf\ncmpi_mget_var_short_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L16819)
- [`document\netcdf\ncmpi_mget_var_text`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L16834)
- [`document\netcdf\ncmpi_mget_var_text_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L16849)
- [`document\netcdf\ncmpi_mget_var_uchar`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L16864)
- [`document\netcdf\ncmpi_mget_var_uchar_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L16879)
- [`document\netcdf\ncmpi_mget_var_uint`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L16894)
- [`document\netcdf\ncmpi_mget_var_uint_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L16909)
- [`document\netcdf\ncmpi_mget_var_ulonglong`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L16924)
- [`document\netcdf\ncmpi_mget_var_ulonglong_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L16939)
- [`document\netcdf\ncmpi_mget_var_ushort`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L16954)
- [`document\netcdf\ncmpi_mget_var_ushort_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L16969)
- [`document\netcdf\ncmpi_mget_vara`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L16984)
- [`document\netcdf\ncmpi_mget_vara_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L17003)
- [`document\netcdf\ncmpi_mget_vara_double`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L17022)
- [`document\netcdf\ncmpi_mget_vara_double_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L17039)
- [`document\netcdf\ncmpi_mget_vara_float`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L17056)
- [`document\netcdf\ncmpi_mget_vara_float_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L17073)
- [`document\netcdf\ncmpi_mget_vara_int`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L17090)
- [`document\netcdf\ncmpi_mget_vara_int_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L17107)
- [`document\netcdf\ncmpi_mget_vara_long`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L17124)
- [`document\netcdf\ncmpi_mget_vara_long_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L17141)
- [`document\netcdf\ncmpi_mget_vara_longlong`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L17158)
- [`document\netcdf\ncmpi_mget_vara_longlong_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L17175)
- [`document\netcdf\ncmpi_mget_vara_schar`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L17192)
- [`document\netcdf\ncmpi_mget_vara_schar_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L17209)
- [`document\netcdf\ncmpi_mget_vara_short`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L17226)
- [`document\netcdf\ncmpi_mget_vara_short_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L17243)
- [`document\netcdf\ncmpi_mget_vara_text`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L17260)
- [`document\netcdf\ncmpi_mget_vara_text_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L17277)
- [`document\netcdf\ncmpi_mget_vara_uchar`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L17294)
- [`document\netcdf\ncmpi_mget_vara_uchar_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L17311)
- [`document\netcdf\ncmpi_mget_vara_uint`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L17328)
- [`document\netcdf\ncmpi_mget_vara_uint_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L17345)
- [`document\netcdf\ncmpi_mget_vara_ulonglong`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L17362)
- [`document\netcdf\ncmpi_mget_vara_ulonglong_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L17379)
- [`document\netcdf\ncmpi_mget_vara_ushort`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L17396)
- [`document\netcdf\ncmpi_mget_vara_ushort_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L17413)
- [`document\netcdf\ncmpi_mget_varm`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L17430)
- [`document\netcdf\ncmpi_mget_varm_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L17451)
- [`document\netcdf\ncmpi_mget_varm_double`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L17472)
- [`document\netcdf\ncmpi_mget_varm_double_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L17491)
- [`document\netcdf\ncmpi_mget_varm_float`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L17510)
- [`document\netcdf\ncmpi_mget_varm_float_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L17529)
- [`document\netcdf\ncmpi_mget_varm_int`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L17548)
- [`document\netcdf\ncmpi_mget_varm_int_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L17567)
- [`document\netcdf\ncmpi_mget_varm_long`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L17586)
- [`document\netcdf\ncmpi_mget_varm_long_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L17605)
- [`document\netcdf\ncmpi_mget_varm_longlong`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L17624)
- [`document\netcdf\ncmpi_mget_varm_longlong_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L17643)
- [`document\netcdf\ncmpi_mget_varm_schar`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L17662)
- [`document\netcdf\ncmpi_mget_varm_schar_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L17681)
- [`document\netcdf\ncmpi_mget_varm_short`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L17700)
- [`document\netcdf\ncmpi_mget_varm_short_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L17719)
- [`document\netcdf\ncmpi_mget_varm_text`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L17738)
- [`document\netcdf\ncmpi_mget_varm_text_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L17757)
- [`document\netcdf\ncmpi_mget_varm_uchar`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L17776)
- [`document\netcdf\ncmpi_mget_varm_uchar_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L17795)
- [`document\netcdf\ncmpi_mget_varm_uint`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L17814)
- [`document\netcdf\ncmpi_mget_varm_uint_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L17833)
- [`document\netcdf\ncmpi_mget_varm_ulonglong`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L17852)
- [`document\netcdf\ncmpi_mget_varm_ulonglong_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L17871)
- [`document\netcdf\ncmpi_mget_varm_ushort`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L17890)
- [`document\netcdf\ncmpi_mget_varm_ushort_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L17909)
- [`document\netcdf\ncmpi_mget_vars`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L17928)
- [`document\netcdf\ncmpi_mget_vars_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L17948)
- [`document\netcdf\ncmpi_mget_vars_double`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L17968)
- [`document\netcdf\ncmpi_mget_vars_double_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L17986)
- [`document\netcdf\ncmpi_mget_vars_float`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L18004)
- [`document\netcdf\ncmpi_mget_vars_float_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L18022)
- [`document\netcdf\ncmpi_mget_vars_int`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L18040)
- [`document\netcdf\ncmpi_mget_vars_int_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L18058)
- [`document\netcdf\ncmpi_mget_vars_long`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L18076)
- [`document\netcdf\ncmpi_mget_vars_long_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L18094)
- [`document\netcdf\ncmpi_mget_vars_longlong`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L18112)
- [`document\netcdf\ncmpi_mget_vars_longlong_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L18130)
- [`document\netcdf\ncmpi_mget_vars_schar`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L18148)
- [`document\netcdf\ncmpi_mget_vars_schar_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L18166)
- [`document\netcdf\ncmpi_mget_vars_short`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L18184)
- [`document\netcdf\ncmpi_mget_vars_short_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L18202)
- [`document\netcdf\ncmpi_mget_vars_text`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L18220)
- [`document\netcdf\ncmpi_mget_vars_text_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L18238)
- [`document\netcdf\ncmpi_mget_vars_uchar`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L18256)
- [`document\netcdf\ncmpi_mget_vars_uchar_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L18274)
- [`document\netcdf\ncmpi_mget_vars_uint`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L18292)
- [`document\netcdf\ncmpi_mget_vars_uint_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L18310)
- [`document\netcdf\ncmpi_mget_vars_ulonglong`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L18328)
- [`document\netcdf\ncmpi_mget_vars_ulonglong_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L18346)
- [`document\netcdf\ncmpi_mget_vars_ushort`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L18364)
- [`document\netcdf\ncmpi_mget_vars_ushort_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L18382)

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

- [`document\netcdf\ncmpi_iget_vars`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L13970)
- [`document\netcdf\ncmpi_iget_vars_double`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L13990)
- [`document\netcdf\ncmpi_iget_vars_float`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L14008)
- [`document\netcdf\ncmpi_iget_vars_int`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L14026)
- [`document\netcdf\ncmpi_iget_vars_long`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L14044)
- [`document\netcdf\ncmpi_iget_vars_longlong`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L14062)
- [`document\netcdf\ncmpi_iget_vars_schar`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L14080)
- [`document\netcdf\ncmpi_iget_vars_short`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L14098)
- [`document\netcdf\ncmpi_iget_vars_text`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L14116)
- [`document\netcdf\ncmpi_iget_vars_uchar`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L14134)
- [`document\netcdf\ncmpi_iget_vars_uint`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L14152)
- [`document\netcdf\ncmpi_iget_vars_ulonglong`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L14170)
- [`document\netcdf\ncmpi_iget_vars_ushort`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L14188)

### Переменная длина, cache и интерфейсы форматов

| Аргументы | Назначение и использование |
| --- | --- |
| `ncid`, `varid` | Идентификатор файла/группы и, при работе с данными, переменной. Суффиксы in/out различают источник и назначение копирования. |
| `ip`, `datap` | Назначение чтения: буфер одной переменной или массив буферов для нескольких переменных. Типизированный суффикс выбирает представление элементов в памяти. |
| `startp`, `countp`, `indexp` | Indexp/start выбирает начальные координаты от 0, count — число элементов по каждой оси. Varn использует num пар starts/counts, mget/mput — num переменных из varids. |
| `stridep`, `imapp` | Stride задаёт шаг по координатам файла. Imap задаёт шаг между элементами по осям в памяти, в единицах элементов, а не байтов; массивы относятся к отдельным переменным. |

- [`document\netcdf\ncrecget`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L11728)
- [`document\netcdf\ncvarget`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L11836)
- [`document\netcdf\ncvarget1`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L11852)
- [`document\netcdf\ncvargetg`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L11867)
- [`document\netcdf\ncvargets`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L11885)

[Все группы операторов](../operators.ru.md) · [Многомерные научные данные](document-netcdf.ru.md)
