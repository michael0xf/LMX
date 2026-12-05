# Чтение переменных — 1

Чтение переменных — библиотеки netCDF и PnetCDF.

[Все группы операторов](../operators.ru.md) · [Многомерные научные данные](document-netcdf.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\netcdf`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| netCDF | [Справка](../../docs/core_catalog/bindings/scientific_formats_netcdf.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L75714) | Чтение и запись научных массивов, размерностей, переменных и метаданных. |
| PnetCDF | [Справка](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L84068) | Параллельный NetCDF предоставляет метаданные научных массивов и ввод-вывод через файловые дескрипторы с поддержкой MPI. |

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

- [`document\netcdf\ncmpi_get_vard`](../../docs/core_catalog/bindings/document.lm2#L89487)
- [`document\netcdf\ncmpi_get_vard_all`](../../docs/core_catalog/bindings/document.lm2#L89492)
- [`document\netcdf\ncmpi_get_varn`](../../docs/core_catalog/bindings/document.lm2#L84200)
- [`document\netcdf\ncmpi_get_varn_all`](../../docs/core_catalog/bindings/document.lm2#L84205)
- [`document\netcdf\ncmpi_get_varn_double`](../../docs/core_catalog/bindings/document.lm2#L84462)
- [`document\netcdf\ncmpi_get_varn_double_all`](../../docs/core_catalog/bindings/document.lm2#L84467)
- [`document\netcdf\ncmpi_get_varn_float`](../../docs/core_catalog/bindings/document.lm2#L84472)
- [`document\netcdf\ncmpi_get_varn_float_all`](../../docs/core_catalog/bindings/document.lm2#L84477)
- [`document\netcdf\ncmpi_get_varn_int`](../../docs/core_catalog/bindings/document.lm2#L84482)
- [`document\netcdf\ncmpi_get_varn_int_all`](../../docs/core_catalog/bindings/document.lm2#L84487)
- [`document\netcdf\ncmpi_get_varn_long`](../../docs/core_catalog/bindings/document.lm2#L84492)
- [`document\netcdf\ncmpi_get_varn_long_all`](../../docs/core_catalog/bindings/document.lm2#L84497)
- [`document\netcdf\ncmpi_get_varn_longlong`](../../docs/core_catalog/bindings/document.lm2#L84502)
- [`document\netcdf\ncmpi_get_varn_longlong_all`](../../docs/core_catalog/bindings/document.lm2#L84507)
- [`document\netcdf\ncmpi_get_varn_schar`](../../docs/core_catalog/bindings/document.lm2#L84512)
- [`document\netcdf\ncmpi_get_varn_schar_all`](../../docs/core_catalog/bindings/document.lm2#L84517)
- [`document\netcdf\ncmpi_get_varn_short`](../../docs/core_catalog/bindings/document.lm2#L84522)
- [`document\netcdf\ncmpi_get_varn_short_all`](../../docs/core_catalog/bindings/document.lm2#L84527)
- [`document\netcdf\ncmpi_get_varn_text`](../../docs/core_catalog/bindings/document.lm2#L84532)
- [`document\netcdf\ncmpi_get_varn_text_all`](../../docs/core_catalog/bindings/document.lm2#L84537)
- [`document\netcdf\ncmpi_get_varn_uchar`](../../docs/core_catalog/bindings/document.lm2#L84542)
- [`document\netcdf\ncmpi_get_varn_uchar_all`](../../docs/core_catalog/bindings/document.lm2#L84547)
- [`document\netcdf\ncmpi_get_varn_uint`](../../docs/core_catalog/bindings/document.lm2#L84552)
- [`document\netcdf\ncmpi_get_varn_uint_all`](../../docs/core_catalog/bindings/document.lm2#L84557)
- [`document\netcdf\ncmpi_get_varn_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L84562)
- [`document\netcdf\ncmpi_get_varn_ulonglong_all`](../../docs/core_catalog/bindings/document.lm2#L84567)
- [`document\netcdf\ncmpi_get_varn_ushort`](../../docs/core_catalog/bindings/document.lm2#L84572)
- [`document\netcdf\ncmpi_get_varn_ushort_all`](../../docs/core_catalog/bindings/document.lm2#L84577)
- [`document\netcdf\ncmpi_iget_varn`](../../docs/core_catalog/bindings/document.lm2#L84177)
- [`document\netcdf\ncmpi_iget_varn_double`](../../docs/core_catalog/bindings/document.lm2#L84260)
- [`document\netcdf\ncmpi_iget_varn_float`](../../docs/core_catalog/bindings/document.lm2#L84265)
- [`document\netcdf\ncmpi_iget_varn_int`](../../docs/core_catalog/bindings/document.lm2#L84270)
- [`document\netcdf\ncmpi_iget_varn_long`](../../docs/core_catalog/bindings/document.lm2#L84275)
- [`document\netcdf\ncmpi_iget_varn_longlong`](../../docs/core_catalog/bindings/document.lm2#L84280)
- [`document\netcdf\ncmpi_iget_varn_schar`](../../docs/core_catalog/bindings/document.lm2#L84285)
- [`document\netcdf\ncmpi_iget_varn_short`](../../docs/core_catalog/bindings/document.lm2#L84290)
- [`document\netcdf\ncmpi_iget_varn_text`](../../docs/core_catalog/bindings/document.lm2#L84295)
- [`document\netcdf\ncmpi_iget_varn_uchar`](../../docs/core_catalog/bindings/document.lm2#L84300)

### Один элемент

Индекс содержит по одной координате для каждого измерения переменной.

| Аргументы | Назначение и использование |
| --- | --- |
| `ncid`, `varid` | Идентификатор файла/группы и, при работе с данными, переменной. Суффиксы in/out различают источник и назначение копирования. |
| `ip` | Назначение чтения: буфер одной переменной или массив буферов для нескольких переменных. Типизированный суффикс выбирает представление элементов в памяти. |
| `start`, `indexp` | Indexp/start выбирает начальные координаты от 0, count — число элементов по каждой оси. Varn использует num пар starts/counts, mget/mput — num переменных из varids. |
| `bufcount`, `buftype` | Обобщённый PnetCDF-интерфейс описывает память количеством и MPI datatype; filetype задаёт расположение данных в файле для vard. |
| `req` | Получает идентификатор неблокирующего запроса. Его передают wait/wait_all; используемый запросом буфер сохраняют до завершения. |

- [`document\netcdf\nc_get_var1`](../../docs/core_catalog/bindings/document.lm2#L77977)
- [`document\netcdf\nc_get_var1_double`](../../docs/core_catalog/bindings/document.lm2#L77982)
- [`document\netcdf\nc_get_var1_float`](../../docs/core_catalog/bindings/document.lm2#L77987)
- [`document\netcdf\nc_get_var1_int`](../../docs/core_catalog/bindings/document.lm2#L77992)
- [`document\netcdf\nc_get_var1_long`](../../docs/core_catalog/bindings/document.lm2#L77997)
- [`document\netcdf\nc_get_var1_longlong`](../../docs/core_catalog/bindings/document.lm2#L78002)
- [`document\netcdf\nc_get_var1_schar`](../../docs/core_catalog/bindings/document.lm2#L78007)
- [`document\netcdf\nc_get_var1_short`](../../docs/core_catalog/bindings/document.lm2#L78012)
- [`document\netcdf\nc_get_var1_string`](../../docs/core_catalog/bindings/document.lm2#L78017)
- [`document\netcdf\nc_get_var1_text`](../../docs/core_catalog/bindings/document.lm2#L78022)
- [`document\netcdf\nc_get_var1_ubyte`](../../docs/core_catalog/bindings/document.lm2#L78027)
- [`document\netcdf\nc_get_var1_uchar`](../../docs/core_catalog/bindings/document.lm2#L78032)
- [`document\netcdf\nc_get_var1_uint`](../../docs/core_catalog/bindings/document.lm2#L78037)
- [`document\netcdf\nc_get_var1_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L78042)
- [`document\netcdf\nc_get_var1_ushort`](../../docs/core_catalog/bindings/document.lm2#L78047)
- [`document\netcdf\ncmpi_get_var1`](../../docs/core_catalog/bindings/document.lm2#L85466)
- [`document\netcdf\ncmpi_get_var1_all`](../../docs/core_catalog/bindings/document.lm2#L85471)
- [`document\netcdf\ncmpi_get_var1_double`](../../docs/core_catalog/bindings/document.lm2#L87882)
- [`document\netcdf\ncmpi_get_var1_double_all`](../../docs/core_catalog/bindings/document.lm2#L87887)
- [`document\netcdf\ncmpi_get_var1_float`](../../docs/core_catalog/bindings/document.lm2#L87892)
- [`document\netcdf\ncmpi_get_var1_float_all`](../../docs/core_catalog/bindings/document.lm2#L87897)
- [`document\netcdf\ncmpi_get_var1_int`](../../docs/core_catalog/bindings/document.lm2#L87902)
- [`document\netcdf\ncmpi_get_var1_int_all`](../../docs/core_catalog/bindings/document.lm2#L87907)
- [`document\netcdf\ncmpi_get_var1_long`](../../docs/core_catalog/bindings/document.lm2#L87912)
- [`document\netcdf\ncmpi_get_var1_long_all`](../../docs/core_catalog/bindings/document.lm2#L87917)
- [`document\netcdf\ncmpi_get_var1_longlong`](../../docs/core_catalog/bindings/document.lm2#L87922)
- [`document\netcdf\ncmpi_get_var1_longlong_all`](../../docs/core_catalog/bindings/document.lm2#L87927)
- [`document\netcdf\ncmpi_get_var1_schar`](../../docs/core_catalog/bindings/document.lm2#L87932)
- [`document\netcdf\ncmpi_get_var1_schar_all`](../../docs/core_catalog/bindings/document.lm2#L87937)
- [`document\netcdf\ncmpi_get_var1_short`](../../docs/core_catalog/bindings/document.lm2#L87942)
- [`document\netcdf\ncmpi_get_var1_short_all`](../../docs/core_catalog/bindings/document.lm2#L87947)
- [`document\netcdf\ncmpi_get_var1_text`](../../docs/core_catalog/bindings/document.lm2#L87952)
- [`document\netcdf\ncmpi_get_var1_text_all`](../../docs/core_catalog/bindings/document.lm2#L87957)
- [`document\netcdf\ncmpi_get_var1_uchar`](../../docs/core_catalog/bindings/document.lm2#L87962)
- [`document\netcdf\ncmpi_get_var1_uchar_all`](../../docs/core_catalog/bindings/document.lm2#L87967)
- [`document\netcdf\ncmpi_get_var1_uint`](../../docs/core_catalog/bindings/document.lm2#L87972)
- [`document\netcdf\ncmpi_get_var1_uint_all`](../../docs/core_catalog/bindings/document.lm2#L87977)
- [`document\netcdf\ncmpi_get_var1_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L87982)
- [`document\netcdf\ncmpi_get_var1_ulonglong_all`](../../docs/core_catalog/bindings/document.lm2#L87987)
- [`document\netcdf\ncmpi_get_var1_ushort`](../../docs/core_catalog/bindings/document.lm2#L87992)
- [`document\netcdf\ncmpi_get_var1_ushort_all`](../../docs/core_catalog/bindings/document.lm2#L87997)
- [`document\netcdf\ncmpi_iget_var1`](../../docs/core_catalog/bindings/document.lm2#L85508)
- [`document\netcdf\ncmpi_iget_var1_double`](../../docs/core_catalog/bindings/document.lm2#L87175)
- [`document\netcdf\ncmpi_iget_var1_float`](../../docs/core_catalog/bindings/document.lm2#L87180)
- [`document\netcdf\ncmpi_iget_var1_int`](../../docs/core_catalog/bindings/document.lm2#L87185)
- [`document\netcdf\ncmpi_iget_var1_long`](../../docs/core_catalog/bindings/document.lm2#L87190)
- [`document\netcdf\ncmpi_iget_var1_longlong`](../../docs/core_catalog/bindings/document.lm2#L87195)
- [`document\netcdf\ncmpi_iget_var1_schar`](../../docs/core_catalog/bindings/document.lm2#L87200)
- [`document\netcdf\ncmpi_iget_var1_short`](../../docs/core_catalog/bindings/document.lm2#L87205)
- [`document\netcdf\ncmpi_iget_var1_text`](../../docs/core_catalog/bindings/document.lm2#L87210)
- [`document\netcdf\ncmpi_iget_var1_uchar`](../../docs/core_catalog/bindings/document.lm2#L87215)
- [`document\netcdf\ncmpi_iget_var1_uint`](../../docs/core_catalog/bindings/document.lm2#L87220)
- [`document\netcdf\ncmpi_iget_var1_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L87225)
- [`document\netcdf\ncmpi_iget_var1_ushort`](../../docs/core_catalog/bindings/document.lm2#L87230)

### Прямоугольный блок

start задаёт начало, count — число элементов по каждой оси.

| Аргументы | Назначение и использование |
| --- | --- |
| `ncid`, `varid` | Идентификатор файла/группы и, при работе с данными, переменной. Суффиксы in/out различают источник и назначение копирования. |
| `ip` | Назначение чтения: буфер одной переменной или массив буферов для нескольких переменных. Типизированный суффикс выбирает представление элементов в памяти. |
| `start`, `count`, `startp`, `countp` | Indexp/start выбирает начальные координаты от 0, count — число элементов по каждой оси. Varn использует num пар starts/counts, mget/mput — num переменных из varids. |
| `bufcount`, `buftype` | Обобщённый PnetCDF-интерфейс описывает память количеством и MPI datatype; filetype задаёт расположение данных в файле для vard. |
| `req` | Получает идентификатор неблокирующего запроса. Его передают wait/wait_all; используемый запросом буфер сохраняют до завершения. |

- [`document\netcdf\nc_get_vara`](../../docs/core_catalog/bindings/document.lm2#L77722)
- [`document\netcdf\nc_get_vara_double`](../../docs/core_catalog/bindings/document.lm2#L77727)
- [`document\netcdf\nc_get_vara_float`](../../docs/core_catalog/bindings/document.lm2#L77732)
- [`document\netcdf\nc_get_vara_int`](../../docs/core_catalog/bindings/document.lm2#L77737)
- [`document\netcdf\nc_get_vara_long`](../../docs/core_catalog/bindings/document.lm2#L77742)
- [`document\netcdf\nc_get_vara_longlong`](../../docs/core_catalog/bindings/document.lm2#L77747)
- [`document\netcdf\nc_get_vara_schar`](../../docs/core_catalog/bindings/document.lm2#L77752)
- [`document\netcdf\nc_get_vara_short`](../../docs/core_catalog/bindings/document.lm2#L77757)
- [`document\netcdf\nc_get_vara_string`](../../docs/core_catalog/bindings/document.lm2#L77762)
- [`document\netcdf\nc_get_vara_text`](../../docs/core_catalog/bindings/document.lm2#L77767)
- [`document\netcdf\nc_get_vara_ubyte`](../../docs/core_catalog/bindings/document.lm2#L77772)
- [`document\netcdf\nc_get_vara_uchar`](../../docs/core_catalog/bindings/document.lm2#L77777)
- [`document\netcdf\nc_get_vara_uint`](../../docs/core_catalog/bindings/document.lm2#L77782)
- [`document\netcdf\nc_get_vara_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L77787)
- [`document\netcdf\nc_get_vara_ushort`](../../docs/core_catalog/bindings/document.lm2#L77792)
- [`document\netcdf\ncmpi_get_vara`](../../docs/core_catalog/bindings/document.lm2#L86596)
- [`document\netcdf\ncmpi_get_vara_all`](../../docs/core_catalog/bindings/document.lm2#L86601)
- [`document\netcdf\ncmpi_get_vara_double`](../../docs/core_catalog/bindings/document.lm2#L86912)
- [`document\netcdf\ncmpi_get_vara_double_all`](../../docs/core_catalog/bindings/document.lm2#L86917)
- [`document\netcdf\ncmpi_get_vara_float`](../../docs/core_catalog/bindings/document.lm2#L86922)
- [`document\netcdf\ncmpi_get_vara_float_all`](../../docs/core_catalog/bindings/document.lm2#L86927)
- [`document\netcdf\ncmpi_get_vara_int`](../../docs/core_catalog/bindings/document.lm2#L86932)
- [`document\netcdf\ncmpi_get_vara_int_all`](../../docs/core_catalog/bindings/document.lm2#L86937)
- [`document\netcdf\ncmpi_get_vara_long`](../../docs/core_catalog/bindings/document.lm2#L86942)
- [`document\netcdf\ncmpi_get_vara_long_all`](../../docs/core_catalog/bindings/document.lm2#L86947)
- [`document\netcdf\ncmpi_get_vara_longlong`](../../docs/core_catalog/bindings/document.lm2#L86952)
- [`document\netcdf\ncmpi_get_vara_longlong_all`](../../docs/core_catalog/bindings/document.lm2#L86957)
- [`document\netcdf\ncmpi_get_vara_schar`](../../docs/core_catalog/bindings/document.lm2#L86962)
- [`document\netcdf\ncmpi_get_vara_schar_all`](../../docs/core_catalog/bindings/document.lm2#L86967)
- [`document\netcdf\ncmpi_get_vara_short`](../../docs/core_catalog/bindings/document.lm2#L86972)
- [`document\netcdf\ncmpi_get_vara_short_all`](../../docs/core_catalog/bindings/document.lm2#L86977)
- [`document\netcdf\ncmpi_get_vara_text`](../../docs/core_catalog/bindings/document.lm2#L86982)
- [`document\netcdf\ncmpi_get_vara_text_all`](../../docs/core_catalog/bindings/document.lm2#L86987)
- [`document\netcdf\ncmpi_get_vara_uchar`](../../docs/core_catalog/bindings/document.lm2#L86992)
- [`document\netcdf\ncmpi_get_vara_uchar_all`](../../docs/core_catalog/bindings/document.lm2#L86997)
- [`document\netcdf\ncmpi_get_vara_uint`](../../docs/core_catalog/bindings/document.lm2#L87002)
- [`document\netcdf\ncmpi_get_vara_uint_all`](../../docs/core_catalog/bindings/document.lm2#L87007)
- [`document\netcdf\ncmpi_get_vara_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L87012)
- [`document\netcdf\ncmpi_get_vara_ulonglong_all`](../../docs/core_catalog/bindings/document.lm2#L87017)
- [`document\netcdf\ncmpi_get_vara_ushort`](../../docs/core_catalog/bindings/document.lm2#L87022)
- [`document\netcdf\ncmpi_get_vara_ushort_all`](../../docs/core_catalog/bindings/document.lm2#L87027)
- [`document\netcdf\ncmpi_iget_vara`](../../docs/core_catalog/bindings/document.lm2#L86533)
- [`document\netcdf\ncmpi_iget_vara_double`](../../docs/core_catalog/bindings/document.lm2#L85733)
- [`document\netcdf\ncmpi_iget_vara_float`](../../docs/core_catalog/bindings/document.lm2#L85738)
- [`document\netcdf\ncmpi_iget_vara_int`](../../docs/core_catalog/bindings/document.lm2#L85743)
- [`document\netcdf\ncmpi_iget_vara_long`](../../docs/core_catalog/bindings/document.lm2#L85748)
- [`document\netcdf\ncmpi_iget_vara_longlong`](../../docs/core_catalog/bindings/document.lm2#L85753)
- [`document\netcdf\ncmpi_iget_vara_schar`](../../docs/core_catalog/bindings/document.lm2#L85758)
- [`document\netcdf\ncmpi_iget_vara_short`](../../docs/core_catalog/bindings/document.lm2#L85763)
- [`document\netcdf\ncmpi_iget_vara_text`](../../docs/core_catalog/bindings/document.lm2#L85768)
- [`document\netcdf\ncmpi_iget_vara_uchar`](../../docs/core_catalog/bindings/document.lm2#L85773)
- [`document\netcdf\ncmpi_iget_vara_uint`](../../docs/core_catalog/bindings/document.lm2#L85778)
- [`document\netcdf\ncmpi_iget_vara_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L85783)
- [`document\netcdf\ncmpi_iget_vara_ushort`](../../docs/core_catalog/bindings/document.lm2#L85788)

### Блок с шагом по координатам

stride выбирает расстояние между соседними элементами по каждой оси файла.

| Аргументы | Назначение и использование |
| --- | --- |
| `ncid`, `varid` | Идентификатор файла/группы и, при работе с данными, переменной. Суффиксы in/out различают источник и назначение копирования. |
| `ip` | Назначение чтения: буфер одной переменной или массив буферов для нескольких переменных. Типизированный суффикс выбирает представление элементов в памяти. |
| `start`, `count`, `startp`, `countp` | Indexp/start выбирает начальные координаты от 0, count — число элементов по каждой оси. Varn использует num пар starts/counts, mget/mput — num переменных из varids. |
| `stride`, `stridep` | Stride задаёт шаг по координатам файла. Imap задаёт шаг между элементами по осям в памяти, в единицах элементов, а не байтов; массивы относятся к отдельным переменным. |
| `bufcount`, `buftype` | Обобщённый PnetCDF-интерфейс описывает память количеством и MPI datatype; filetype задаёт расположение данных в файле для vard. |

- [`document\netcdf\nc_get_vars`](../../docs/core_catalog/bindings/document.lm2#L77452)
- [`document\netcdf\nc_get_vars_double`](../../docs/core_catalog/bindings/document.lm2#L77457)
- [`document\netcdf\nc_get_vars_float`](../../docs/core_catalog/bindings/document.lm2#L77462)
- [`document\netcdf\nc_get_vars_int`](../../docs/core_catalog/bindings/document.lm2#L77467)
- [`document\netcdf\nc_get_vars_long`](../../docs/core_catalog/bindings/document.lm2#L77472)
- [`document\netcdf\nc_get_vars_longlong`](../../docs/core_catalog/bindings/document.lm2#L77477)
- [`document\netcdf\nc_get_vars_schar`](../../docs/core_catalog/bindings/document.lm2#L77482)
- [`document\netcdf\nc_get_vars_short`](../../docs/core_catalog/bindings/document.lm2#L77487)
- [`document\netcdf\nc_get_vars_string`](../../docs/core_catalog/bindings/document.lm2#L77492)
- [`document\netcdf\nc_get_vars_text`](../../docs/core_catalog/bindings/document.lm2#L77497)
- [`document\netcdf\nc_get_vars_ubyte`](../../docs/core_catalog/bindings/document.lm2#L77502)
- [`document\netcdf\nc_get_vars_uchar`](../../docs/core_catalog/bindings/document.lm2#L77507)
- [`document\netcdf\nc_get_vars_uint`](../../docs/core_catalog/bindings/document.lm2#L77512)
- [`document\netcdf\nc_get_vars_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L77517)
- [`document\netcdf\nc_get_vars_ushort`](../../docs/core_catalog/bindings/document.lm2#L77522)
- [`document\netcdf\ncmpi_get_vars`](../../docs/core_catalog/bindings/document.lm2#L85379)
- [`document\netcdf\ncmpi_get_vars_all`](../../docs/core_catalog/bindings/document.lm2#L85384)
- [`document\netcdf\ncmpi_get_vars_double`](../../docs/core_catalog/bindings/document.lm2#L85933)
- [`document\netcdf\ncmpi_get_vars_double_all`](../../docs/core_catalog/bindings/document.lm2#L85938)
- [`document\netcdf\ncmpi_get_vars_float`](../../docs/core_catalog/bindings/document.lm2#L85943)
- [`document\netcdf\ncmpi_get_vars_float_all`](../../docs/core_catalog/bindings/document.lm2#L85948)
- [`document\netcdf\ncmpi_get_vars_int`](../../docs/core_catalog/bindings/document.lm2#L85953)
- [`document\netcdf\ncmpi_get_vars_int_all`](../../docs/core_catalog/bindings/document.lm2#L85958)
- [`document\netcdf\ncmpi_get_vars_long`](../../docs/core_catalog/bindings/document.lm2#L85963)
- [`document\netcdf\ncmpi_get_vars_long_all`](../../docs/core_catalog/bindings/document.lm2#L85968)
- [`document\netcdf\ncmpi_get_vars_longlong`](../../docs/core_catalog/bindings/document.lm2#L85973)
- [`document\netcdf\ncmpi_get_vars_longlong_all`](../../docs/core_catalog/bindings/document.lm2#L85978)
- [`document\netcdf\ncmpi_get_vars_schar`](../../docs/core_catalog/bindings/document.lm2#L85983)
- [`document\netcdf\ncmpi_get_vars_schar_all`](../../docs/core_catalog/bindings/document.lm2#L85988)
- [`document\netcdf\ncmpi_get_vars_short`](../../docs/core_catalog/bindings/document.lm2#L85993)
- [`document\netcdf\ncmpi_get_vars_short_all`](../../docs/core_catalog/bindings/document.lm2#L85998)
- [`document\netcdf\ncmpi_get_vars_text`](../../docs/core_catalog/bindings/document.lm2#L86003)
- [`document\netcdf\ncmpi_get_vars_text_all`](../../docs/core_catalog/bindings/document.lm2#L86008)
- [`document\netcdf\ncmpi_get_vars_uchar`](../../docs/core_catalog/bindings/document.lm2#L86013)
- [`document\netcdf\ncmpi_get_vars_uchar_all`](../../docs/core_catalog/bindings/document.lm2#L86018)
- [`document\netcdf\ncmpi_get_vars_uint`](../../docs/core_catalog/bindings/document.lm2#L86023)
- [`document\netcdf\ncmpi_get_vars_uint_all`](../../docs/core_catalog/bindings/document.lm2#L86028)
- [`document\netcdf\ncmpi_get_vars_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L86033)
- [`document\netcdf\ncmpi_get_vars_ulonglong_all`](../../docs/core_catalog/bindings/document.lm2#L86038)
- [`document\netcdf\ncmpi_get_vars_ushort`](../../docs/core_catalog/bindings/document.lm2#L86043)
- [`document\netcdf\ncmpi_get_vars_ushort_all`](../../docs/core_catalog/bindings/document.lm2#L86048)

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

- [`document\netcdf\NC_NOTNC3_get_varm`](../../docs/core_catalog/bindings/document.lm2#L77431)
- [`document\netcdf\nc_get_varm`](../../docs/core_catalog/bindings/document.lm2#L78487)
- [`document\netcdf\nc_get_varm_double`](../../docs/core_catalog/bindings/document.lm2#L78492)
- [`document\netcdf\nc_get_varm_float`](../../docs/core_catalog/bindings/document.lm2#L78497)
- [`document\netcdf\nc_get_varm_int`](../../docs/core_catalog/bindings/document.lm2#L78502)
- [`document\netcdf\nc_get_varm_long`](../../docs/core_catalog/bindings/document.lm2#L78507)
- [`document\netcdf\nc_get_varm_longlong`](../../docs/core_catalog/bindings/document.lm2#L78512)
- [`document\netcdf\nc_get_varm_schar`](../../docs/core_catalog/bindings/document.lm2#L78517)
- [`document\netcdf\nc_get_varm_short`](../../docs/core_catalog/bindings/document.lm2#L78522)
- [`document\netcdf\nc_get_varm_string`](../../docs/core_catalog/bindings/document.lm2#L78527)
- [`document\netcdf\nc_get_varm_text`](../../docs/core_catalog/bindings/document.lm2#L78532)
- [`document\netcdf\nc_get_varm_ubyte`](../../docs/core_catalog/bindings/document.lm2#L78537)
- [`document\netcdf\nc_get_varm_uchar`](../../docs/core_catalog/bindings/document.lm2#L78542)
- [`document\netcdf\nc_get_varm_uint`](../../docs/core_catalog/bindings/document.lm2#L78547)
- [`document\netcdf\nc_get_varm_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L78552)
- [`document\netcdf\nc_get_varm_ushort`](../../docs/core_catalog/bindings/document.lm2#L78557)
- [`document\netcdf\ncmpi_get_varm`](../../docs/core_catalog/bindings/document.lm2#L88144)
- [`document\netcdf\ncmpi_get_varm_all`](../../docs/core_catalog/bindings/document.lm2#L88149)
- [`document\netcdf\ncmpi_get_varm_double`](../../docs/core_catalog/bindings/document.lm2#L88684)
- [`document\netcdf\ncmpi_get_varm_double_all`](../../docs/core_catalog/bindings/document.lm2#L88689)
- [`document\netcdf\ncmpi_get_varm_float`](../../docs/core_catalog/bindings/document.lm2#L88694)
- [`document\netcdf\ncmpi_get_varm_float_all`](../../docs/core_catalog/bindings/document.lm2#L88699)
- [`document\netcdf\ncmpi_get_varm_int`](../../docs/core_catalog/bindings/document.lm2#L88704)
- [`document\netcdf\ncmpi_get_varm_int_all`](../../docs/core_catalog/bindings/document.lm2#L88709)
- [`document\netcdf\ncmpi_get_varm_long`](../../docs/core_catalog/bindings/document.lm2#L88714)
- [`document\netcdf\ncmpi_get_varm_long_all`](../../docs/core_catalog/bindings/document.lm2#L88719)
- [`document\netcdf\ncmpi_get_varm_longlong`](../../docs/core_catalog/bindings/document.lm2#L88724)
- [`document\netcdf\ncmpi_get_varm_longlong_all`](../../docs/core_catalog/bindings/document.lm2#L88729)
- [`document\netcdf\ncmpi_get_varm_schar`](../../docs/core_catalog/bindings/document.lm2#L88734)
- [`document\netcdf\ncmpi_get_varm_schar_all`](../../docs/core_catalog/bindings/document.lm2#L88739)
- [`document\netcdf\ncmpi_get_varm_short`](../../docs/core_catalog/bindings/document.lm2#L88744)
- [`document\netcdf\ncmpi_get_varm_short_all`](../../docs/core_catalog/bindings/document.lm2#L88749)
- [`document\netcdf\ncmpi_get_varm_text`](../../docs/core_catalog/bindings/document.lm2#L88754)
- [`document\netcdf\ncmpi_get_varm_text_all`](../../docs/core_catalog/bindings/document.lm2#L88759)
- [`document\netcdf\ncmpi_get_varm_uchar`](../../docs/core_catalog/bindings/document.lm2#L88764)
- [`document\netcdf\ncmpi_get_varm_uchar_all`](../../docs/core_catalog/bindings/document.lm2#L88769)
- [`document\netcdf\ncmpi_get_varm_uint`](../../docs/core_catalog/bindings/document.lm2#L88774)
- [`document\netcdf\ncmpi_get_varm_uint_all`](../../docs/core_catalog/bindings/document.lm2#L88779)
- [`document\netcdf\ncmpi_get_varm_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L88784)
- [`document\netcdf\ncmpi_get_varm_ulonglong_all`](../../docs/core_catalog/bindings/document.lm2#L88789)
- [`document\netcdf\ncmpi_get_varm_ushort`](../../docs/core_catalog/bindings/document.lm2#L88794)
- [`document\netcdf\ncmpi_get_varm_ushort_all`](../../docs/core_catalog/bindings/document.lm2#L88799)
- [`document\netcdf\ncmpi_iget_varm`](../../docs/core_catalog/bindings/document.lm2#L85426)
- [`document\netcdf\ncmpi_iget_varm_double`](../../docs/core_catalog/bindings/document.lm2#L86328)
- [`document\netcdf\ncmpi_iget_varm_float`](../../docs/core_catalog/bindings/document.lm2#L86333)
- [`document\netcdf\ncmpi_iget_varm_int`](../../docs/core_catalog/bindings/document.lm2#L86338)
- [`document\netcdf\ncmpi_iget_varm_long`](../../docs/core_catalog/bindings/document.lm2#L86343)
- [`document\netcdf\ncmpi_iget_varm_longlong`](../../docs/core_catalog/bindings/document.lm2#L86348)
- [`document\netcdf\ncmpi_iget_varm_schar`](../../docs/core_catalog/bindings/document.lm2#L86353)
- [`document\netcdf\ncmpi_iget_varm_short`](../../docs/core_catalog/bindings/document.lm2#L86358)
- [`document\netcdf\ncmpi_iget_varm_text`](../../docs/core_catalog/bindings/document.lm2#L86363)
- [`document\netcdf\ncmpi_iget_varm_uchar`](../../docs/core_catalog/bindings/document.lm2#L86368)
- [`document\netcdf\ncmpi_iget_varm_uint`](../../docs/core_catalog/bindings/document.lm2#L86373)
- [`document\netcdf\ncmpi_iget_varm_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L86378)
- [`document\netcdf\ncmpi_iget_varm_ushort`](../../docs/core_catalog/bindings/document.lm2#L86383)

### Вся переменная

Варианты с _all в PnetCDF являются коллективными; iget/iput возвращают запрос для последующего завершения.

| Аргументы | Назначение и использование |
| --- | --- |
| `ncid`, `varid` | Идентификатор файла/группы и, при работе с данными, переменной. Суффиксы in/out различают источник и назначение копирования. |
| `ip` | Назначение чтения: буфер одной переменной или массив буферов для нескольких переменных. Типизированный суффикс выбирает представление элементов в памяти. |
| `bufcount`, `buftype` | Обобщённый PnetCDF-интерфейс описывает память количеством и MPI datatype; filetype задаёт расположение данных в файле для vard. |
| `req` | Получает идентификатор неблокирующего запроса. Его передают wait/wait_all; используемый запросом буфер сохраняют до завершения. |

- [`document\netcdf\NC_NOTNC4_get_var_chunk_cache`](../../docs/core_catalog/bindings/document.lm2#L75937)
- [`document\netcdf\nc_get_var`](../../docs/core_catalog/bindings/document.lm2#L77043)
- [`document\netcdf\nc_get_var_chunk_cache`](../../docs/core_catalog/bindings/document.lm2#L77708)
- [`document\netcdf\nc_get_var_double`](../../docs/core_catalog/bindings/document.lm2#L77048)
- [`document\netcdf\nc_get_var_float`](../../docs/core_catalog/bindings/document.lm2#L77053)
- [`document\netcdf\nc_get_var_int`](../../docs/core_catalog/bindings/document.lm2#L77058)
- [`document\netcdf\nc_get_var_long`](../../docs/core_catalog/bindings/document.lm2#L77063)
- [`document\netcdf\nc_get_var_longlong`](../../docs/core_catalog/bindings/document.lm2#L77068)
- [`document\netcdf\nc_get_var_schar`](../../docs/core_catalog/bindings/document.lm2#L77073)
- [`document\netcdf\nc_get_var_short`](../../docs/core_catalog/bindings/document.lm2#L77078)
- [`document\netcdf\nc_get_var_string`](../../docs/core_catalog/bindings/document.lm2#L77083)
- [`document\netcdf\nc_get_var_text`](../../docs/core_catalog/bindings/document.lm2#L77088)
- [`document\netcdf\nc_get_var_ubyte`](../../docs/core_catalog/bindings/document.lm2#L77093)
- [`document\netcdf\nc_get_var_uchar`](../../docs/core_catalog/bindings/document.lm2#L77098)
- [`document\netcdf\nc_get_var_uint`](../../docs/core_catalog/bindings/document.lm2#L77103)
- [`document\netcdf\nc_get_var_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L77108)
- [`document\netcdf\nc_get_var_ushort`](../../docs/core_catalog/bindings/document.lm2#L77113)
- [`document\netcdf\ncmpi_get_var`](../../docs/core_catalog/bindings/document.lm2#L88187)
- [`document\netcdf\ncmpi_get_var_all`](../../docs/core_catalog/bindings/document.lm2#L88192)
- [`document\netcdf\ncmpi_get_var_double`](../../docs/core_catalog/bindings/document.lm2#L84817)
- [`document\netcdf\ncmpi_get_var_double_all`](../../docs/core_catalog/bindings/document.lm2#L84822)
- [`document\netcdf\ncmpi_get_var_float`](../../docs/core_catalog/bindings/document.lm2#L84827)
- [`document\netcdf\ncmpi_get_var_float_all`](../../docs/core_catalog/bindings/document.lm2#L84832)
- [`document\netcdf\ncmpi_get_var_int`](../../docs/core_catalog/bindings/document.lm2#L84837)
- [`document\netcdf\ncmpi_get_var_int_all`](../../docs/core_catalog/bindings/document.lm2#L84842)
- [`document\netcdf\ncmpi_get_var_long`](../../docs/core_catalog/bindings/document.lm2#L84847)
- [`document\netcdf\ncmpi_get_var_long_all`](../../docs/core_catalog/bindings/document.lm2#L84852)
- [`document\netcdf\ncmpi_get_var_longlong`](../../docs/core_catalog/bindings/document.lm2#L84857)
- [`document\netcdf\ncmpi_get_var_longlong_all`](../../docs/core_catalog/bindings/document.lm2#L84862)
- [`document\netcdf\ncmpi_get_var_schar`](../../docs/core_catalog/bindings/document.lm2#L84867)
- [`document\netcdf\ncmpi_get_var_schar_all`](../../docs/core_catalog/bindings/document.lm2#L84872)
- [`document\netcdf\ncmpi_get_var_short`](../../docs/core_catalog/bindings/document.lm2#L84877)
- [`document\netcdf\ncmpi_get_var_short_all`](../../docs/core_catalog/bindings/document.lm2#L84882)
- [`document\netcdf\ncmpi_get_var_text`](../../docs/core_catalog/bindings/document.lm2#L84887)
- [`document\netcdf\ncmpi_get_var_text_all`](../../docs/core_catalog/bindings/document.lm2#L84892)
- [`document\netcdf\ncmpi_get_var_uchar`](../../docs/core_catalog/bindings/document.lm2#L84897)
- [`document\netcdf\ncmpi_get_var_uchar_all`](../../docs/core_catalog/bindings/document.lm2#L84902)
- [`document\netcdf\ncmpi_get_var_uint`](../../docs/core_catalog/bindings/document.lm2#L84907)
- [`document\netcdf\ncmpi_get_var_uint_all`](../../docs/core_catalog/bindings/document.lm2#L84912)
- [`document\netcdf\ncmpi_get_var_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L84917)
- [`document\netcdf\ncmpi_get_var_ulonglong_all`](../../docs/core_catalog/bindings/document.lm2#L84922)
- [`document\netcdf\ncmpi_get_var_ushort`](../../docs/core_catalog/bindings/document.lm2#L84927)
- [`document\netcdf\ncmpi_get_var_ushort_all`](../../docs/core_catalog/bindings/document.lm2#L84932)
- [`document\netcdf\ncmpi_iget_var`](../../docs/core_catalog/bindings/document.lm2#L85341)
- [`document\netcdf\ncmpi_iget_var_double`](../../docs/core_catalog/bindings/document.lm2#L87535)
- [`document\netcdf\ncmpi_iget_var_float`](../../docs/core_catalog/bindings/document.lm2#L87540)
- [`document\netcdf\ncmpi_iget_var_int`](../../docs/core_catalog/bindings/document.lm2#L87545)
- [`document\netcdf\ncmpi_iget_var_long`](../../docs/core_catalog/bindings/document.lm2#L87550)
- [`document\netcdf\ncmpi_iget_var_longlong`](../../docs/core_catalog/bindings/document.lm2#L87555)
- [`document\netcdf\ncmpi_iget_var_schar`](../../docs/core_catalog/bindings/document.lm2#L87560)
- [`document\netcdf\ncmpi_iget_var_short`](../../docs/core_catalog/bindings/document.lm2#L87565)
- [`document\netcdf\ncmpi_iget_var_text`](../../docs/core_catalog/bindings/document.lm2#L87570)
- [`document\netcdf\ncmpi_iget_var_uchar`](../../docs/core_catalog/bindings/document.lm2#L87575)
- [`document\netcdf\ncmpi_iget_var_uint`](../../docs/core_catalog/bindings/document.lm2#L87580)
- [`document\netcdf\ncmpi_iget_var_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L87585)
- [`document\netcdf\ncmpi_iget_var_ushort`](../../docs/core_catalog/bindings/document.lm2#L87590)

### Переменная длина, cache и интерфейсы форматов

| Аргументы | Назначение и использование |
| --- | --- |
| `ncid` | Идентификатор файла/группы и, при работе с данными, переменной. Суффиксы in/out различают источник и назначение копирования. |
| `typeid1` | Тип хранимого или передаваемого значения. Аргументы с окончанием p возвращают идентификатор типа там, где метод его создаёт/запрашивает. |
| `vlen_element`, `len`, `data`, `typeid1` | Variable-length значение, число его элементов и данные. get_vlen_element читает содержимое, put_vlen_element формирует значение заданного типа. |
| `arg1`, `arg2`, `arg3`, `arg4`, `arg5` | В сигнатурах NC_NOTNC4_get/put_vlen_element позиции arg1–5 соответствуют ncid, typeid1, vlen_element, len и data. У get len передаётся как место результата, у put — как число элементов. |

- [`document\netcdf\NC_NOTNC4_get_vlen_element`](../../docs/core_catalog/bindings/document.lm2#L75942)
- [`document\netcdf\nc_get_vlen_element`](../../docs/core_catalog/bindings/document.lm2#L77647)

[Все группы операторов](../operators.ru.md) · [Многомерные научные данные](document-netcdf.ru.md)
