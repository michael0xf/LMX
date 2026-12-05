# Чтение переменных — 2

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
| `bufs`, `ip` | Назначение чтения: буфер одной переменной или массив буферов для нескольких переменных. Типизированный суффикс выбирает представление элементов в памяти. |
| `num`, `varids`, `starts`, `counts` | Indexp/start выбирает начальные координаты от 0, count — число элементов по каждой оси. Varn использует num пар starts/counts, mget/mput — num переменных из varids. |
| `strides`, `imaps` | Stride задаёт шаг по координатам файла. Imap задаёт шаг между элементами по осям в памяти, в единицах элементов, а не байтов; массивы относятся к отдельным переменным. |
| `bufcounts`, `datatypes` | Обобщённый PnetCDF-интерфейс описывает память количеством и MPI datatype; filetype задаёт расположение данных в файле для vard. |
| `req` | Получает идентификатор неблокирующего запроса. Его передают wait/wait_all; используемый запросом буфер сохраняют до завершения. |

- [`document\netcdf\ncmpi_iget_varn_uint`](../../docs/core_catalog/bindings/document.lm2#L84305)
- [`document\netcdf\ncmpi_iget_varn_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L84310)
- [`document\netcdf\ncmpi_iget_varn_ushort`](../../docs/core_catalog/bindings/document.lm2#L84315)
- [`document\netcdf\ncmpi_mget_var`](../../docs/core_catalog/bindings/document.lm2#L85278)
- [`document\netcdf\ncmpi_mget_var1`](../../docs/core_catalog/bindings/document.lm2#L85232)
- [`document\netcdf\ncmpi_mget_var1_all`](../../docs/core_catalog/bindings/document.lm2#L85237)
- [`document\netcdf\ncmpi_mget_var1_double`](../../docs/core_catalog/bindings/document.lm2#L88380)
- [`document\netcdf\ncmpi_mget_var1_double_all`](../../docs/core_catalog/bindings/document.lm2#L88385)
- [`document\netcdf\ncmpi_mget_var1_float`](../../docs/core_catalog/bindings/document.lm2#L88390)
- [`document\netcdf\ncmpi_mget_var1_float_all`](../../docs/core_catalog/bindings/document.lm2#L88395)
- [`document\netcdf\ncmpi_mget_var1_int`](../../docs/core_catalog/bindings/document.lm2#L88400)
- [`document\netcdf\ncmpi_mget_var1_int_all`](../../docs/core_catalog/bindings/document.lm2#L88405)
- [`document\netcdf\ncmpi_mget_var1_long`](../../docs/core_catalog/bindings/document.lm2#L88410)
- [`document\netcdf\ncmpi_mget_var1_long_all`](../../docs/core_catalog/bindings/document.lm2#L88415)
- [`document\netcdf\ncmpi_mget_var1_longlong`](../../docs/core_catalog/bindings/document.lm2#L88420)
- [`document\netcdf\ncmpi_mget_var1_longlong_all`](../../docs/core_catalog/bindings/document.lm2#L88425)
- [`document\netcdf\ncmpi_mget_var1_schar`](../../docs/core_catalog/bindings/document.lm2#L88430)
- [`document\netcdf\ncmpi_mget_var1_schar_all`](../../docs/core_catalog/bindings/document.lm2#L88435)
- [`document\netcdf\ncmpi_mget_var1_short`](../../docs/core_catalog/bindings/document.lm2#L88440)
- [`document\netcdf\ncmpi_mget_var1_short_all`](../../docs/core_catalog/bindings/document.lm2#L88445)
- [`document\netcdf\ncmpi_mget_var1_text`](../../docs/core_catalog/bindings/document.lm2#L88450)
- [`document\netcdf\ncmpi_mget_var1_text_all`](../../docs/core_catalog/bindings/document.lm2#L88455)
- [`document\netcdf\ncmpi_mget_var1_uchar`](../../docs/core_catalog/bindings/document.lm2#L88460)
- [`document\netcdf\ncmpi_mget_var1_uchar_all`](../../docs/core_catalog/bindings/document.lm2#L88465)
- [`document\netcdf\ncmpi_mget_var1_uint`](../../docs/core_catalog/bindings/document.lm2#L88470)
- [`document\netcdf\ncmpi_mget_var1_uint_all`](../../docs/core_catalog/bindings/document.lm2#L88475)
- [`document\netcdf\ncmpi_mget_var1_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L88480)
- [`document\netcdf\ncmpi_mget_var1_ulonglong_all`](../../docs/core_catalog/bindings/document.lm2#L88485)
- [`document\netcdf\ncmpi_mget_var1_ushort`](../../docs/core_catalog/bindings/document.lm2#L88490)
- [`document\netcdf\ncmpi_mget_var1_ushort_all`](../../docs/core_catalog/bindings/document.lm2#L88495)
- [`document\netcdf\ncmpi_mget_var_all`](../../docs/core_catalog/bindings/document.lm2#L85283)
- [`document\netcdf\ncmpi_mget_var_double`](../../docs/core_catalog/bindings/document.lm2#L89161)
- [`document\netcdf\ncmpi_mget_var_double_all`](../../docs/core_catalog/bindings/document.lm2#L89166)
- [`document\netcdf\ncmpi_mget_var_float`](../../docs/core_catalog/bindings/document.lm2#L89171)
- [`document\netcdf\ncmpi_mget_var_float_all`](../../docs/core_catalog/bindings/document.lm2#L89176)
- [`document\netcdf\ncmpi_mget_var_int`](../../docs/core_catalog/bindings/document.lm2#L89181)
- [`document\netcdf\ncmpi_mget_var_int_all`](../../docs/core_catalog/bindings/document.lm2#L89186)
- [`document\netcdf\ncmpi_mget_var_long`](../../docs/core_catalog/bindings/document.lm2#L89191)
- [`document\netcdf\ncmpi_mget_var_long_all`](../../docs/core_catalog/bindings/document.lm2#L89196)
- [`document\netcdf\ncmpi_mget_var_longlong`](../../docs/core_catalog/bindings/document.lm2#L89201)
- [`document\netcdf\ncmpi_mget_var_longlong_all`](../../docs/core_catalog/bindings/document.lm2#L89206)
- [`document\netcdf\ncmpi_mget_var_schar`](../../docs/core_catalog/bindings/document.lm2#L89211)
- [`document\netcdf\ncmpi_mget_var_schar_all`](../../docs/core_catalog/bindings/document.lm2#L89216)
- [`document\netcdf\ncmpi_mget_var_short`](../../docs/core_catalog/bindings/document.lm2#L89221)
- [`document\netcdf\ncmpi_mget_var_short_all`](../../docs/core_catalog/bindings/document.lm2#L89226)
- [`document\netcdf\ncmpi_mget_var_text`](../../docs/core_catalog/bindings/document.lm2#L89231)
- [`document\netcdf\ncmpi_mget_var_text_all`](../../docs/core_catalog/bindings/document.lm2#L89236)
- [`document\netcdf\ncmpi_mget_var_uchar`](../../docs/core_catalog/bindings/document.lm2#L89241)
- [`document\netcdf\ncmpi_mget_var_uchar_all`](../../docs/core_catalog/bindings/document.lm2#L89246)
- [`document\netcdf\ncmpi_mget_var_uint`](../../docs/core_catalog/bindings/document.lm2#L89251)
- [`document\netcdf\ncmpi_mget_var_uint_all`](../../docs/core_catalog/bindings/document.lm2#L89256)
- [`document\netcdf\ncmpi_mget_var_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L89261)
- [`document\netcdf\ncmpi_mget_var_ulonglong_all`](../../docs/core_catalog/bindings/document.lm2#L89266)
- [`document\netcdf\ncmpi_mget_var_ushort`](../../docs/core_catalog/bindings/document.lm2#L89271)
- [`document\netcdf\ncmpi_mget_var_ushort_all`](../../docs/core_catalog/bindings/document.lm2#L89276)
- [`document\netcdf\ncmpi_mget_vara`](../../docs/core_catalog/bindings/document.lm2#L88229)
- [`document\netcdf\ncmpi_mget_vara_all`](../../docs/core_catalog/bindings/document.lm2#L88234)
- [`document\netcdf\ncmpi_mget_vara_double`](../../docs/core_catalog/bindings/document.lm2#L88250)
- [`document\netcdf\ncmpi_mget_vara_double_all`](../../docs/core_catalog/bindings/document.lm2#L88255)
- [`document\netcdf\ncmpi_mget_vara_float`](../../docs/core_catalog/bindings/document.lm2#L88260)
- [`document\netcdf\ncmpi_mget_vara_float_all`](../../docs/core_catalog/bindings/document.lm2#L88265)
- [`document\netcdf\ncmpi_mget_vara_int`](../../docs/core_catalog/bindings/document.lm2#L88270)
- [`document\netcdf\ncmpi_mget_vara_int_all`](../../docs/core_catalog/bindings/document.lm2#L88275)
- [`document\netcdf\ncmpi_mget_vara_long`](../../docs/core_catalog/bindings/document.lm2#L88280)
- [`document\netcdf\ncmpi_mget_vara_long_all`](../../docs/core_catalog/bindings/document.lm2#L88285)
- [`document\netcdf\ncmpi_mget_vara_longlong`](../../docs/core_catalog/bindings/document.lm2#L88290)
- [`document\netcdf\ncmpi_mget_vara_longlong_all`](../../docs/core_catalog/bindings/document.lm2#L88295)
- [`document\netcdf\ncmpi_mget_vara_schar`](../../docs/core_catalog/bindings/document.lm2#L88300)
- [`document\netcdf\ncmpi_mget_vara_schar_all`](../../docs/core_catalog/bindings/document.lm2#L88305)
- [`document\netcdf\ncmpi_mget_vara_short`](../../docs/core_catalog/bindings/document.lm2#L88310)
- [`document\netcdf\ncmpi_mget_vara_short_all`](../../docs/core_catalog/bindings/document.lm2#L88315)
- [`document\netcdf\ncmpi_mget_vara_text`](../../docs/core_catalog/bindings/document.lm2#L88320)
- [`document\netcdf\ncmpi_mget_vara_text_all`](../../docs/core_catalog/bindings/document.lm2#L88325)
- [`document\netcdf\ncmpi_mget_vara_uchar`](../../docs/core_catalog/bindings/document.lm2#L88330)
- [`document\netcdf\ncmpi_mget_vara_uchar_all`](../../docs/core_catalog/bindings/document.lm2#L88335)
- [`document\netcdf\ncmpi_mget_vara_uint`](../../docs/core_catalog/bindings/document.lm2#L88340)
- [`document\netcdf\ncmpi_mget_vara_uint_all`](../../docs/core_catalog/bindings/document.lm2#L88345)
- [`document\netcdf\ncmpi_mget_vara_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L88350)
- [`document\netcdf\ncmpi_mget_vara_ulonglong_all`](../../docs/core_catalog/bindings/document.lm2#L88355)
- [`document\netcdf\ncmpi_mget_vara_ushort`](../../docs/core_catalog/bindings/document.lm2#L88360)
- [`document\netcdf\ncmpi_mget_vara_ushort_all`](../../docs/core_catalog/bindings/document.lm2#L88365)
- [`document\netcdf\ncmpi_mget_varm`](../../docs/core_catalog/bindings/document.lm2#L85257)
- [`document\netcdf\ncmpi_mget_varm_all`](../../docs/core_catalog/bindings/document.lm2#L85262)
- [`document\netcdf\ncmpi_mget_varm_double`](../../docs/core_catalog/bindings/document.lm2#L89318)
- [`document\netcdf\ncmpi_mget_varm_double_all`](../../docs/core_catalog/bindings/document.lm2#L89323)
- [`document\netcdf\ncmpi_mget_varm_float`](../../docs/core_catalog/bindings/document.lm2#L89328)
- [`document\netcdf\ncmpi_mget_varm_float_all`](../../docs/core_catalog/bindings/document.lm2#L89333)
- [`document\netcdf\ncmpi_mget_varm_int`](../../docs/core_catalog/bindings/document.lm2#L89338)
- [`document\netcdf\ncmpi_mget_varm_int_all`](../../docs/core_catalog/bindings/document.lm2#L89343)
- [`document\netcdf\ncmpi_mget_varm_long`](../../docs/core_catalog/bindings/document.lm2#L89348)
- [`document\netcdf\ncmpi_mget_varm_long_all`](../../docs/core_catalog/bindings/document.lm2#L89353)
- [`document\netcdf\ncmpi_mget_varm_longlong`](../../docs/core_catalog/bindings/document.lm2#L89358)
- [`document\netcdf\ncmpi_mget_varm_longlong_all`](../../docs/core_catalog/bindings/document.lm2#L89363)
- [`document\netcdf\ncmpi_mget_varm_schar`](../../docs/core_catalog/bindings/document.lm2#L89368)
- [`document\netcdf\ncmpi_mget_varm_schar_all`](../../docs/core_catalog/bindings/document.lm2#L89373)
- [`document\netcdf\ncmpi_mget_varm_short`](../../docs/core_catalog/bindings/document.lm2#L89378)
- [`document\netcdf\ncmpi_mget_varm_short_all`](../../docs/core_catalog/bindings/document.lm2#L89383)
- [`document\netcdf\ncmpi_mget_varm_text`](../../docs/core_catalog/bindings/document.lm2#L89388)
- [`document\netcdf\ncmpi_mget_varm_text_all`](../../docs/core_catalog/bindings/document.lm2#L89393)
- [`document\netcdf\ncmpi_mget_varm_uchar`](../../docs/core_catalog/bindings/document.lm2#L89398)
- [`document\netcdf\ncmpi_mget_varm_uchar_all`](../../docs/core_catalog/bindings/document.lm2#L89403)
- [`document\netcdf\ncmpi_mget_varm_uint`](../../docs/core_catalog/bindings/document.lm2#L89408)
- [`document\netcdf\ncmpi_mget_varm_uint_all`](../../docs/core_catalog/bindings/document.lm2#L89413)
- [`document\netcdf\ncmpi_mget_varm_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L89418)
- [`document\netcdf\ncmpi_mget_varm_ulonglong_all`](../../docs/core_catalog/bindings/document.lm2#L89423)
- [`document\netcdf\ncmpi_mget_varm_ushort`](../../docs/core_catalog/bindings/document.lm2#L89428)
- [`document\netcdf\ncmpi_mget_varm_ushort_all`](../../docs/core_catalog/bindings/document.lm2#L89433)
- [`document\netcdf\ncmpi_mget_vars`](../../docs/core_catalog/bindings/document.lm2#L86574)
- [`document\netcdf\ncmpi_mget_vars_all`](../../docs/core_catalog/bindings/document.lm2#L86579)
- [`document\netcdf\ncmpi_mget_vars_double`](../../docs/core_catalog/bindings/document.lm2#L86639)
- [`document\netcdf\ncmpi_mget_vars_double_all`](../../docs/core_catalog/bindings/document.lm2#L86644)
- [`document\netcdf\ncmpi_mget_vars_float`](../../docs/core_catalog/bindings/document.lm2#L86649)
- [`document\netcdf\ncmpi_mget_vars_float_all`](../../docs/core_catalog/bindings/document.lm2#L86654)
- [`document\netcdf\ncmpi_mget_vars_int`](../../docs/core_catalog/bindings/document.lm2#L86659)
- [`document\netcdf\ncmpi_mget_vars_int_all`](../../docs/core_catalog/bindings/document.lm2#L86664)
- [`document\netcdf\ncmpi_mget_vars_long`](../../docs/core_catalog/bindings/document.lm2#L86669)
- [`document\netcdf\ncmpi_mget_vars_long_all`](../../docs/core_catalog/bindings/document.lm2#L86674)
- [`document\netcdf\ncmpi_mget_vars_longlong`](../../docs/core_catalog/bindings/document.lm2#L86679)
- [`document\netcdf\ncmpi_mget_vars_longlong_all`](../../docs/core_catalog/bindings/document.lm2#L86684)
- [`document\netcdf\ncmpi_mget_vars_schar`](../../docs/core_catalog/bindings/document.lm2#L86689)
- [`document\netcdf\ncmpi_mget_vars_schar_all`](../../docs/core_catalog/bindings/document.lm2#L86694)
- [`document\netcdf\ncmpi_mget_vars_short`](../../docs/core_catalog/bindings/document.lm2#L86699)
- [`document\netcdf\ncmpi_mget_vars_short_all`](../../docs/core_catalog/bindings/document.lm2#L86704)
- [`document\netcdf\ncmpi_mget_vars_text`](../../docs/core_catalog/bindings/document.lm2#L86709)
- [`document\netcdf\ncmpi_mget_vars_text_all`](../../docs/core_catalog/bindings/document.lm2#L86714)
- [`document\netcdf\ncmpi_mget_vars_uchar`](../../docs/core_catalog/bindings/document.lm2#L86719)
- [`document\netcdf\ncmpi_mget_vars_uchar_all`](../../docs/core_catalog/bindings/document.lm2#L86724)
- [`document\netcdf\ncmpi_mget_vars_uint`](../../docs/core_catalog/bindings/document.lm2#L86729)
- [`document\netcdf\ncmpi_mget_vars_uint_all`](../../docs/core_catalog/bindings/document.lm2#L86734)
- [`document\netcdf\ncmpi_mget_vars_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L86739)
- [`document\netcdf\ncmpi_mget_vars_ulonglong_all`](../../docs/core_catalog/bindings/document.lm2#L86744)
- [`document\netcdf\ncmpi_mget_vars_ushort`](../../docs/core_catalog/bindings/document.lm2#L86749)
- [`document\netcdf\ncmpi_mget_vars_ushort_all`](../../docs/core_catalog/bindings/document.lm2#L86754)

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

- [`document\netcdf\ncmpi_iget_vars`](../../docs/core_catalog/bindings/document.lm2#L85302)
- [`document\netcdf\ncmpi_iget_vars_double`](../../docs/core_catalog/bindings/document.lm2#L88946)
- [`document\netcdf\ncmpi_iget_vars_float`](../../docs/core_catalog/bindings/document.lm2#L88951)
- [`document\netcdf\ncmpi_iget_vars_int`](../../docs/core_catalog/bindings/document.lm2#L88956)
- [`document\netcdf\ncmpi_iget_vars_long`](../../docs/core_catalog/bindings/document.lm2#L88961)
- [`document\netcdf\ncmpi_iget_vars_longlong`](../../docs/core_catalog/bindings/document.lm2#L88966)
- [`document\netcdf\ncmpi_iget_vars_schar`](../../docs/core_catalog/bindings/document.lm2#L88971)
- [`document\netcdf\ncmpi_iget_vars_short`](../../docs/core_catalog/bindings/document.lm2#L88976)
- [`document\netcdf\ncmpi_iget_vars_text`](../../docs/core_catalog/bindings/document.lm2#L88981)
- [`document\netcdf\ncmpi_iget_vars_uchar`](../../docs/core_catalog/bindings/document.lm2#L88986)
- [`document\netcdf\ncmpi_iget_vars_uint`](../../docs/core_catalog/bindings/document.lm2#L88991)
- [`document\netcdf\ncmpi_iget_vars_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L88996)
- [`document\netcdf\ncmpi_iget_vars_ushort`](../../docs/core_catalog/bindings/document.lm2#L89001)

### Переменная длина, cache и интерфейсы форматов

| Аргументы | Назначение и использование |
| --- | --- |
| `ncid`, `varid` | Идентификатор файла/группы и, при работе с данными, переменной. Суффиксы in/out различают источник и назначение копирования. |
| `ip`, `datap` | Назначение чтения: буфер одной переменной или массив буферов для нескольких переменных. Типизированный суффикс выбирает представление элементов в памяти. |
| `startp`, `countp`, `indexp` | Indexp/start выбирает начальные координаты от 0, count — число элементов по каждой оси. Varn использует num пар starts/counts, mget/mput — num переменных из varids. |
| `stridep`, `imapp` | Stride задаёт шаг по координатам файла. Imap задаёт шаг между элементами по осям в памяти, в единицах элементов, а не байтов; массивы относятся к отдельным переменным. |

- [`document\netcdf\ncrecget`](../../docs/core_catalog/bindings/document.lm2#L78990)
- [`document\netcdf\ncvarget`](../../docs/core_catalog/bindings/document.lm2#L77797)
- [`document\netcdf\ncvarget1`](../../docs/core_catalog/bindings/document.lm2#L78052)
- [`document\netcdf\ncvargetg`](../../docs/core_catalog/bindings/document.lm2#L78562)
- [`document\netcdf\ncvargets`](../../docs/core_catalog/bindings/document.lm2#L77527)

[Все группы операторов](../operators.ru.md) · [Многомерные научные данные](document-netcdf.ru.md)
