# Запись переменных — 2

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
| `starts`, `counts`, `num`, `varids` | Indexp/start выбирает начальные координаты от 0, count — число элементов по каждой оси. Varn использует num пар starts/counts, mget/mput — num переменных из varids. |
| `strides`, `imaps` | Stride задаёт шаг по координатам файла. Imap задаёт шаг между элементами по осям в памяти, в единицах элементов, а не байтов; массивы относятся к отдельным переменным. |
| `bufcount`, `bufcounts`, `buftype`, `datatypes`, `filetype` | Обобщённый PnetCDF-интерфейс описывает память количеством и MPI datatype; filetype задаёт расположение данных в файле для vard. |

- [`document\netcdf\ncmpi_mput_vara_schar_all`](../../docs/core_catalog/bindings/document.lm2#L85658)
- [`document\netcdf\ncmpi_mput_vara_short`](../../docs/core_catalog/bindings/document.lm2#L85663)
- [`document\netcdf\ncmpi_mput_vara_short_all`](../../docs/core_catalog/bindings/document.lm2#L85668)
- [`document\netcdf\ncmpi_mput_vara_text`](../../docs/core_catalog/bindings/document.lm2#L85673)
- [`document\netcdf\ncmpi_mput_vara_text_all`](../../docs/core_catalog/bindings/document.lm2#L85678)
- [`document\netcdf\ncmpi_mput_vara_uchar`](../../docs/core_catalog/bindings/document.lm2#L85683)
- [`document\netcdf\ncmpi_mput_vara_uchar_all`](../../docs/core_catalog/bindings/document.lm2#L85688)
- [`document\netcdf\ncmpi_mput_vara_uint`](../../docs/core_catalog/bindings/document.lm2#L85693)
- [`document\netcdf\ncmpi_mput_vara_uint_all`](../../docs/core_catalog/bindings/document.lm2#L85698)
- [`document\netcdf\ncmpi_mput_vara_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L85703)
- [`document\netcdf\ncmpi_mput_vara_ulonglong_all`](../../docs/core_catalog/bindings/document.lm2#L85708)
- [`document\netcdf\ncmpi_mput_vara_ushort`](../../docs/core_catalog/bindings/document.lm2#L85713)
- [`document\netcdf\ncmpi_mput_vara_ushort_all`](../../docs/core_catalog/bindings/document.lm2#L85718)
- [`document\netcdf\ncmpi_mput_varm`](../../docs/core_catalog/bindings/document.lm2#L88515)
- [`document\netcdf\ncmpi_mput_varm_all`](../../docs/core_catalog/bindings/document.lm2#L88520)
- [`document\netcdf\ncmpi_mput_varm_double`](../../docs/core_catalog/bindings/document.lm2#L86196)
- [`document\netcdf\ncmpi_mput_varm_double_all`](../../docs/core_catalog/bindings/document.lm2#L86201)
- [`document\netcdf\ncmpi_mput_varm_float`](../../docs/core_catalog/bindings/document.lm2#L86206)
- [`document\netcdf\ncmpi_mput_varm_float_all`](../../docs/core_catalog/bindings/document.lm2#L86211)
- [`document\netcdf\ncmpi_mput_varm_int`](../../docs/core_catalog/bindings/document.lm2#L86216)
- [`document\netcdf\ncmpi_mput_varm_int_all`](../../docs/core_catalog/bindings/document.lm2#L86221)
- [`document\netcdf\ncmpi_mput_varm_long`](../../docs/core_catalog/bindings/document.lm2#L86226)
- [`document\netcdf\ncmpi_mput_varm_long_all`](../../docs/core_catalog/bindings/document.lm2#L86231)
- [`document\netcdf\ncmpi_mput_varm_longlong`](../../docs/core_catalog/bindings/document.lm2#L86236)
- [`document\netcdf\ncmpi_mput_varm_longlong_all`](../../docs/core_catalog/bindings/document.lm2#L86241)
- [`document\netcdf\ncmpi_mput_varm_schar`](../../docs/core_catalog/bindings/document.lm2#L86246)
- [`document\netcdf\ncmpi_mput_varm_schar_all`](../../docs/core_catalog/bindings/document.lm2#L86251)
- [`document\netcdf\ncmpi_mput_varm_short`](../../docs/core_catalog/bindings/document.lm2#L86256)
- [`document\netcdf\ncmpi_mput_varm_short_all`](../../docs/core_catalog/bindings/document.lm2#L86261)
- [`document\netcdf\ncmpi_mput_varm_text`](../../docs/core_catalog/bindings/document.lm2#L86266)
- [`document\netcdf\ncmpi_mput_varm_text_all`](../../docs/core_catalog/bindings/document.lm2#L86271)
- [`document\netcdf\ncmpi_mput_varm_uchar`](../../docs/core_catalog/bindings/document.lm2#L86276)
- [`document\netcdf\ncmpi_mput_varm_uchar_all`](../../docs/core_catalog/bindings/document.lm2#L86281)
- [`document\netcdf\ncmpi_mput_varm_uint`](../../docs/core_catalog/bindings/document.lm2#L86286)
- [`document\netcdf\ncmpi_mput_varm_uint_all`](../../docs/core_catalog/bindings/document.lm2#L86291)
- [`document\netcdf\ncmpi_mput_varm_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L86296)
- [`document\netcdf\ncmpi_mput_varm_ulonglong_all`](../../docs/core_catalog/bindings/document.lm2#L86301)
- [`document\netcdf\ncmpi_mput_varm_ushort`](../../docs/core_catalog/bindings/document.lm2#L86306)
- [`document\netcdf\ncmpi_mput_varm_ushort_all`](../../docs/core_catalog/bindings/document.lm2#L86311)
- [`document\netcdf\ncmpi_mput_vars`](../../docs/core_catalog/bindings/document.lm2#L89295)
- [`document\netcdf\ncmpi_mput_vars_all`](../../docs/core_catalog/bindings/document.lm2#L89300)
- [`document\netcdf\ncmpi_mput_vars_double`](../../docs/core_catalog/bindings/document.lm2#L88537)
- [`document\netcdf\ncmpi_mput_vars_double_all`](../../docs/core_catalog/bindings/document.lm2#L88542)
- [`document\netcdf\ncmpi_mput_vars_float`](../../docs/core_catalog/bindings/document.lm2#L88547)
- [`document\netcdf\ncmpi_mput_vars_float_all`](../../docs/core_catalog/bindings/document.lm2#L88552)
- [`document\netcdf\ncmpi_mput_vars_int`](../../docs/core_catalog/bindings/document.lm2#L88557)
- [`document\netcdf\ncmpi_mput_vars_int_all`](../../docs/core_catalog/bindings/document.lm2#L88562)
- [`document\netcdf\ncmpi_mput_vars_long`](../../docs/core_catalog/bindings/document.lm2#L88567)
- [`document\netcdf\ncmpi_mput_vars_long_all`](../../docs/core_catalog/bindings/document.lm2#L88572)
- [`document\netcdf\ncmpi_mput_vars_longlong`](../../docs/core_catalog/bindings/document.lm2#L88577)
- [`document\netcdf\ncmpi_mput_vars_longlong_all`](../../docs/core_catalog/bindings/document.lm2#L88582)
- [`document\netcdf\ncmpi_mput_vars_schar`](../../docs/core_catalog/bindings/document.lm2#L88587)
- [`document\netcdf\ncmpi_mput_vars_schar_all`](../../docs/core_catalog/bindings/document.lm2#L88592)
- [`document\netcdf\ncmpi_mput_vars_short`](../../docs/core_catalog/bindings/document.lm2#L88597)
- [`document\netcdf\ncmpi_mput_vars_short_all`](../../docs/core_catalog/bindings/document.lm2#L88602)
- [`document\netcdf\ncmpi_mput_vars_text`](../../docs/core_catalog/bindings/document.lm2#L88607)
- [`document\netcdf\ncmpi_mput_vars_text_all`](../../docs/core_catalog/bindings/document.lm2#L88612)
- [`document\netcdf\ncmpi_mput_vars_uchar`](../../docs/core_catalog/bindings/document.lm2#L88617)
- [`document\netcdf\ncmpi_mput_vars_uchar_all`](../../docs/core_catalog/bindings/document.lm2#L88622)
- [`document\netcdf\ncmpi_mput_vars_uint`](../../docs/core_catalog/bindings/document.lm2#L88627)
- [`document\netcdf\ncmpi_mput_vars_uint_all`](../../docs/core_catalog/bindings/document.lm2#L88632)
- [`document\netcdf\ncmpi_mput_vars_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L88637)
- [`document\netcdf\ncmpi_mput_vars_ulonglong_all`](../../docs/core_catalog/bindings/document.lm2#L88642)
- [`document\netcdf\ncmpi_mput_vars_ushort`](../../docs/core_catalog/bindings/document.lm2#L88647)
- [`document\netcdf\ncmpi_mput_vars_ushort_all`](../../docs/core_catalog/bindings/document.lm2#L88652)
- [`document\netcdf\ncmpi_put_vard`](../../docs/core_catalog/bindings/document.lm2#L89497)
- [`document\netcdf\ncmpi_put_vard_all`](../../docs/core_catalog/bindings/document.lm2#L89502)
- [`document\netcdf\ncmpi_put_varn`](../../docs/core_catalog/bindings/document.lm2#L84222)
- [`document\netcdf\ncmpi_put_varn_all`](../../docs/core_catalog/bindings/document.lm2#L84227)
- [`document\netcdf\ncmpi_put_varn_double`](../../docs/core_catalog/bindings/document.lm2#L84592)
- [`document\netcdf\ncmpi_put_varn_double_all`](../../docs/core_catalog/bindings/document.lm2#L84597)
- [`document\netcdf\ncmpi_put_varn_float`](../../docs/core_catalog/bindings/document.lm2#L84602)
- [`document\netcdf\ncmpi_put_varn_float_all`](../../docs/core_catalog/bindings/document.lm2#L84607)
- [`document\netcdf\ncmpi_put_varn_int`](../../docs/core_catalog/bindings/document.lm2#L84612)
- [`document\netcdf\ncmpi_put_varn_int_all`](../../docs/core_catalog/bindings/document.lm2#L84617)
- [`document\netcdf\ncmpi_put_varn_long`](../../docs/core_catalog/bindings/document.lm2#L84622)
- [`document\netcdf\ncmpi_put_varn_long_all`](../../docs/core_catalog/bindings/document.lm2#L84627)
- [`document\netcdf\ncmpi_put_varn_longlong`](../../docs/core_catalog/bindings/document.lm2#L84632)
- [`document\netcdf\ncmpi_put_varn_longlong_all`](../../docs/core_catalog/bindings/document.lm2#L84637)
- [`document\netcdf\ncmpi_put_varn_schar`](../../docs/core_catalog/bindings/document.lm2#L84642)
- [`document\netcdf\ncmpi_put_varn_schar_all`](../../docs/core_catalog/bindings/document.lm2#L84647)
- [`document\netcdf\ncmpi_put_varn_short`](../../docs/core_catalog/bindings/document.lm2#L84652)
- [`document\netcdf\ncmpi_put_varn_short_all`](../../docs/core_catalog/bindings/document.lm2#L84657)
- [`document\netcdf\ncmpi_put_varn_text`](../../docs/core_catalog/bindings/document.lm2#L84662)
- [`document\netcdf\ncmpi_put_varn_text_all`](../../docs/core_catalog/bindings/document.lm2#L84667)
- [`document\netcdf\ncmpi_put_varn_uchar`](../../docs/core_catalog/bindings/document.lm2#L84672)
- [`document\netcdf\ncmpi_put_varn_uchar_all`](../../docs/core_catalog/bindings/document.lm2#L84677)
- [`document\netcdf\ncmpi_put_varn_uint`](../../docs/core_catalog/bindings/document.lm2#L84682)
- [`document\netcdf\ncmpi_put_varn_uint_all`](../../docs/core_catalog/bindings/document.lm2#L84687)
- [`document\netcdf\ncmpi_put_varn_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L84692)
- [`document\netcdf\ncmpi_put_varn_ulonglong_all`](../../docs/core_catalog/bindings/document.lm2#L84697)
- [`document\netcdf\ncmpi_put_varn_ushort`](../../docs/core_catalog/bindings/document.lm2#L84702)
- [`document\netcdf\ncmpi_put_varn_ushort_all`](../../docs/core_catalog/bindings/document.lm2#L84707)

### Один элемент

Индекс содержит по одной координате для каждого измерения переменной.

| Аргументы | Назначение и использование |
| --- | --- |
| `ncid`, `varid` | Идентификатор файла/группы и, при работе с данными, переменной. Суффиксы in/out различают источник и назначение копирования. |
| `op` | Источник записи: буфер значений или массив буферов. Типизированный вариант задаёт представление исходных элементов в памяти. |
| `start` | Indexp/start выбирает начальные координаты от 0, count — число элементов по каждой оси. Varn использует num пар starts/counts, mget/mput — num переменных из varids. |
| `bufcount`, `buftype` | Обобщённый PnetCDF-интерфейс описывает память количеством и MPI datatype; filetype задаёт расположение данных в файле для vard. |

- [`document\netcdf\ncmpi_put_var1`](../../docs/core_catalog/bindings/document.lm2#L85486)
- [`document\netcdf\ncmpi_put_var1_all`](../../docs/core_catalog/bindings/document.lm2#L85491)
- [`document\netcdf\ncmpi_put_var1_double`](../../docs/core_catalog/bindings/document.lm2#L88030)
- [`document\netcdf\ncmpi_put_var1_double_all`](../../docs/core_catalog/bindings/document.lm2#L88035)
- [`document\netcdf\ncmpi_put_var1_float`](../../docs/core_catalog/bindings/document.lm2#L88040)
- [`document\netcdf\ncmpi_put_var1_float_all`](../../docs/core_catalog/bindings/document.lm2#L88045)
- [`document\netcdf\ncmpi_put_var1_int`](../../docs/core_catalog/bindings/document.lm2#L88050)
- [`document\netcdf\ncmpi_put_var1_int_all`](../../docs/core_catalog/bindings/document.lm2#L88055)
- [`document\netcdf\ncmpi_put_var1_long`](../../docs/core_catalog/bindings/document.lm2#L88002)
- [`document\netcdf\ncmpi_put_var1_long_all`](../../docs/core_catalog/bindings/document.lm2#L88007)
- [`document\netcdf\ncmpi_put_var1_longlong`](../../docs/core_catalog/bindings/document.lm2#L88060)
- [`document\netcdf\ncmpi_put_var1_longlong_all`](../../docs/core_catalog/bindings/document.lm2#L88065)
- [`document\netcdf\ncmpi_put_var1_schar`](../../docs/core_catalog/bindings/document.lm2#L88070)
- [`document\netcdf\ncmpi_put_var1_schar_all`](../../docs/core_catalog/bindings/document.lm2#L88075)
- [`document\netcdf\ncmpi_put_var1_short`](../../docs/core_catalog/bindings/document.lm2#L88080)
- [`document\netcdf\ncmpi_put_var1_short_all`](../../docs/core_catalog/bindings/document.lm2#L88085)
- [`document\netcdf\ncmpi_put_var1_text`](../../docs/core_catalog/bindings/document.lm2#L88090)
- [`document\netcdf\ncmpi_put_var1_text_all`](../../docs/core_catalog/bindings/document.lm2#L88095)
- [`document\netcdf\ncmpi_put_var1_uchar`](../../docs/core_catalog/bindings/document.lm2#L88100)
- [`document\netcdf\ncmpi_put_var1_uchar_all`](../../docs/core_catalog/bindings/document.lm2#L88105)
- [`document\netcdf\ncmpi_put_var1_uint`](../../docs/core_catalog/bindings/document.lm2#L88110)
- [`document\netcdf\ncmpi_put_var1_uint_all`](../../docs/core_catalog/bindings/document.lm2#L88115)
- [`document\netcdf\ncmpi_put_var1_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L88012)
- [`document\netcdf\ncmpi_put_var1_ulonglong_all`](../../docs/core_catalog/bindings/document.lm2#L88017)
- [`document\netcdf\ncmpi_put_var1_ushort`](../../docs/core_catalog/bindings/document.lm2#L88120)
- [`document\netcdf\ncmpi_put_var1_ushort_all`](../../docs/core_catalog/bindings/document.lm2#L88125)

### Прямоугольный блок

start задаёт начало, count — число элементов по каждой оси.

| Аргументы | Назначение и использование |
| --- | --- |
| `ncid`, `varid` | Идентификатор файла/группы и, при работе с данными, переменной. Суффиксы in/out различают источник и назначение копирования. |
| `op` | Источник записи: буфер значений или массив буферов. Типизированный вариант задаёт представление исходных элементов в памяти. |
| `start`, `count` | Indexp/start выбирает начальные координаты от 0, count — число элементов по каждой оси. Varn использует num пар starts/counts, mget/mput — num переменных из varids. |
| `bufcount`, `buftype` | Обобщённый PnetCDF-интерфейс описывает память количеством и MPI datatype; filetype задаёт расположение данных в файле для vard. |

- [`document\netcdf\ncmpi_put_vara`](../../docs/core_catalog/bindings/document.lm2#L86617)
- [`document\netcdf\ncmpi_put_vara_all`](../../docs/core_catalog/bindings/document.lm2#L86622)
- [`document\netcdf\ncmpi_put_vara_double`](../../docs/core_catalog/bindings/document.lm2#L87041)
- [`document\netcdf\ncmpi_put_vara_double_all`](../../docs/core_catalog/bindings/document.lm2#L87046)
- [`document\netcdf\ncmpi_put_vara_float`](../../docs/core_catalog/bindings/document.lm2#L87051)
- [`document\netcdf\ncmpi_put_vara_float_all`](../../docs/core_catalog/bindings/document.lm2#L87056)
- [`document\netcdf\ncmpi_put_vara_int`](../../docs/core_catalog/bindings/document.lm2#L87061)
- [`document\netcdf\ncmpi_put_vara_int_all`](../../docs/core_catalog/bindings/document.lm2#L87066)
- [`document\netcdf\ncmpi_put_vara_long`](../../docs/core_catalog/bindings/document.lm2#L87071)
- [`document\netcdf\ncmpi_put_vara_long_all`](../../docs/core_catalog/bindings/document.lm2#L87076)
- [`document\netcdf\ncmpi_put_vara_longlong`](../../docs/core_catalog/bindings/document.lm2#L87081)
- [`document\netcdf\ncmpi_put_vara_longlong_all`](../../docs/core_catalog/bindings/document.lm2#L87086)
- [`document\netcdf\ncmpi_put_vara_schar`](../../docs/core_catalog/bindings/document.lm2#L87091)
- [`document\netcdf\ncmpi_put_vara_schar_all`](../../docs/core_catalog/bindings/document.lm2#L87096)
- [`document\netcdf\ncmpi_put_vara_short`](../../docs/core_catalog/bindings/document.lm2#L87101)
- [`document\netcdf\ncmpi_put_vara_short_all`](../../docs/core_catalog/bindings/document.lm2#L87106)
- [`document\netcdf\ncmpi_put_vara_text`](../../docs/core_catalog/bindings/document.lm2#L87111)
- [`document\netcdf\ncmpi_put_vara_text_all`](../../docs/core_catalog/bindings/document.lm2#L87116)
- [`document\netcdf\ncmpi_put_vara_uchar`](../../docs/core_catalog/bindings/document.lm2#L87121)
- [`document\netcdf\ncmpi_put_vara_uchar_all`](../../docs/core_catalog/bindings/document.lm2#L87126)
- [`document\netcdf\ncmpi_put_vara_uint`](../../docs/core_catalog/bindings/document.lm2#L87131)
- [`document\netcdf\ncmpi_put_vara_uint_all`](../../docs/core_catalog/bindings/document.lm2#L87136)
- [`document\netcdf\ncmpi_put_vara_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L87141)
- [`document\netcdf\ncmpi_put_vara_ulonglong_all`](../../docs/core_catalog/bindings/document.lm2#L87146)
- [`document\netcdf\ncmpi_put_vara_ushort`](../../docs/core_catalog/bindings/document.lm2#L87151)
- [`document\netcdf\ncmpi_put_vara_ushort_all`](../../docs/core_catalog/bindings/document.lm2#L87156)

### Блок с шагом по координатам

stride выбирает расстояние между соседними элементами по каждой оси файла.

| Аргументы | Назначение и использование |
| --- | --- |
| `ncid`, `varid` | Идентификатор файла/группы и, при работе с данными, переменной. Суффиксы in/out различают источник и назначение копирования. |
| `op` | Источник записи: буфер значений или массив буферов. Типизированный вариант задаёт представление исходных элементов в памяти. |
| `start`, `count` | Indexp/start выбирает начальные координаты от 0, count — число элементов по каждой оси. Varn использует num пар starts/counts, mget/mput — num переменных из varids. |
| `stride` | Stride задаёт шаг по координатам файла. Imap задаёт шаг между элементами по осям в памяти, в единицах элементов, а не байтов; массивы относятся к отдельным переменным. |
| `bufcount`, `buftype` | Обобщённый PnetCDF-интерфейс описывает память количеством и MPI datatype; filetype задаёт расположение данных в файле для vard. |

- [`document\netcdf\ncmpi_put_vars`](../../docs/core_catalog/bindings/document.lm2#L85401)
- [`document\netcdf\ncmpi_put_vars_all`](../../docs/core_catalog/bindings/document.lm2#L85406)
- [`document\netcdf\ncmpi_put_vars_double`](../../docs/core_catalog/bindings/document.lm2#L86063)
- [`document\netcdf\ncmpi_put_vars_double_all`](../../docs/core_catalog/bindings/document.lm2#L86068)
- [`document\netcdf\ncmpi_put_vars_float`](../../docs/core_catalog/bindings/document.lm2#L86073)
- [`document\netcdf\ncmpi_put_vars_float_all`](../../docs/core_catalog/bindings/document.lm2#L86078)
- [`document\netcdf\ncmpi_put_vars_int`](../../docs/core_catalog/bindings/document.lm2#L86083)
- [`document\netcdf\ncmpi_put_vars_int_all`](../../docs/core_catalog/bindings/document.lm2#L86088)
- [`document\netcdf\ncmpi_put_vars_long`](../../docs/core_catalog/bindings/document.lm2#L86093)
- [`document\netcdf\ncmpi_put_vars_long_all`](../../docs/core_catalog/bindings/document.lm2#L86098)
- [`document\netcdf\ncmpi_put_vars_longlong`](../../docs/core_catalog/bindings/document.lm2#L86103)
- [`document\netcdf\ncmpi_put_vars_longlong_all`](../../docs/core_catalog/bindings/document.lm2#L86108)
- [`document\netcdf\ncmpi_put_vars_schar`](../../docs/core_catalog/bindings/document.lm2#L86113)
- [`document\netcdf\ncmpi_put_vars_schar_all`](../../docs/core_catalog/bindings/document.lm2#L86118)
- [`document\netcdf\ncmpi_put_vars_short`](../../docs/core_catalog/bindings/document.lm2#L86123)
- [`document\netcdf\ncmpi_put_vars_short_all`](../../docs/core_catalog/bindings/document.lm2#L86128)
- [`document\netcdf\ncmpi_put_vars_text`](../../docs/core_catalog/bindings/document.lm2#L86133)
- [`document\netcdf\ncmpi_put_vars_text_all`](../../docs/core_catalog/bindings/document.lm2#L86138)
- [`document\netcdf\ncmpi_put_vars_uchar`](../../docs/core_catalog/bindings/document.lm2#L86143)
- [`document\netcdf\ncmpi_put_vars_uchar_all`](../../docs/core_catalog/bindings/document.lm2#L86148)
- [`document\netcdf\ncmpi_put_vars_uint`](../../docs/core_catalog/bindings/document.lm2#L86153)
- [`document\netcdf\ncmpi_put_vars_uint_all`](../../docs/core_catalog/bindings/document.lm2#L86158)
- [`document\netcdf\ncmpi_put_vars_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L86163)
- [`document\netcdf\ncmpi_put_vars_ulonglong_all`](../../docs/core_catalog/bindings/document.lm2#L86168)
- [`document\netcdf\ncmpi_put_vars_ushort`](../../docs/core_catalog/bindings/document.lm2#L86173)
- [`document\netcdf\ncmpi_put_vars_ushort_all`](../../docs/core_catalog/bindings/document.lm2#L86178)

### Размещение блока в памяти

imap задаёт расстояния между элементами по осям в памяти, отдельно от шага в файле.

| Аргументы | Назначение и использование |
| --- | --- |
| `ncid`, `varid` | Идентификатор файла/группы и, при работе с данными, переменной. Суффиксы in/out различают источник и назначение копирования. |
| `op` | Источник записи: буфер значений или массив буферов. Типизированный вариант задаёт представление исходных элементов в памяти. |
| `start`, `count` | Indexp/start выбирает начальные координаты от 0, count — число элементов по каждой оси. Varn использует num пар starts/counts, mget/mput — num переменных из varids. |
| `stride`, `imap` | Stride задаёт шаг по координатам файла. Imap задаёт шаг между элементами по осям в памяти, в единицах элементов, а не байтов; массивы относятся к отдельным переменным. |
| `bufcount`, `buftype` | Обобщённый PnetCDF-интерфейс описывает память количеством и MPI datatype; filetype задаёт расположение данных в файле для vard. |

- [`document\netcdf\ncmpi_put_varm`](../../docs/core_catalog/bindings/document.lm2#L88167)
- [`document\netcdf\ncmpi_put_varm_all`](../../docs/core_catalog/bindings/document.lm2#L88172)
- [`document\netcdf\ncmpi_put_varm_double`](../../docs/core_catalog/bindings/document.lm2#L88815)
- [`document\netcdf\ncmpi_put_varm_double_all`](../../docs/core_catalog/bindings/document.lm2#L88820)
- [`document\netcdf\ncmpi_put_varm_float`](../../docs/core_catalog/bindings/document.lm2#L88825)
- [`document\netcdf\ncmpi_put_varm_float_all`](../../docs/core_catalog/bindings/document.lm2#L88830)
- [`document\netcdf\ncmpi_put_varm_int`](../../docs/core_catalog/bindings/document.lm2#L88835)
- [`document\netcdf\ncmpi_put_varm_int_all`](../../docs/core_catalog/bindings/document.lm2#L88840)
- [`document\netcdf\ncmpi_put_varm_long`](../../docs/core_catalog/bindings/document.lm2#L88845)
- [`document\netcdf\ncmpi_put_varm_long_all`](../../docs/core_catalog/bindings/document.lm2#L88850)
- [`document\netcdf\ncmpi_put_varm_longlong`](../../docs/core_catalog/bindings/document.lm2#L88855)
- [`document\netcdf\ncmpi_put_varm_longlong_all`](../../docs/core_catalog/bindings/document.lm2#L88860)
- [`document\netcdf\ncmpi_put_varm_schar`](../../docs/core_catalog/bindings/document.lm2#L88865)
- [`document\netcdf\ncmpi_put_varm_schar_all`](../../docs/core_catalog/bindings/document.lm2#L88870)
- [`document\netcdf\ncmpi_put_varm_short`](../../docs/core_catalog/bindings/document.lm2#L88875)
- [`document\netcdf\ncmpi_put_varm_short_all`](../../docs/core_catalog/bindings/document.lm2#L88880)
- [`document\netcdf\ncmpi_put_varm_text`](../../docs/core_catalog/bindings/document.lm2#L88885)
- [`document\netcdf\ncmpi_put_varm_text_all`](../../docs/core_catalog/bindings/document.lm2#L88890)
- [`document\netcdf\ncmpi_put_varm_uchar`](../../docs/core_catalog/bindings/document.lm2#L88895)
- [`document\netcdf\ncmpi_put_varm_uchar_all`](../../docs/core_catalog/bindings/document.lm2#L88900)
- [`document\netcdf\ncmpi_put_varm_uint`](../../docs/core_catalog/bindings/document.lm2#L88905)
- [`document\netcdf\ncmpi_put_varm_uint_all`](../../docs/core_catalog/bindings/document.lm2#L88910)
- [`document\netcdf\ncmpi_put_varm_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L88915)
- [`document\netcdf\ncmpi_put_varm_ulonglong_all`](../../docs/core_catalog/bindings/document.lm2#L88920)
- [`document\netcdf\ncmpi_put_varm_ushort`](../../docs/core_catalog/bindings/document.lm2#L88925)
- [`document\netcdf\ncmpi_put_varm_ushort_all`](../../docs/core_catalog/bindings/document.lm2#L88930)

### Вся переменная

Варианты с _all в PnetCDF являются коллективными; iget/iput возвращают запрос для последующего завершения.

| Аргументы | Назначение и использование |
| --- | --- |
| `ncid`, `varid` | Идентификатор файла/группы и, при работе с данными, переменной. Суффиксы in/out различают источник и назначение копирования. |
| `op` | Источник записи: буфер значений или массив буферов. Типизированный вариант задаёт представление исходных элементов в памяти. |
| `bufcount`, `buftype` | Обобщённый PnetCDF-интерфейс описывает память количеством и MPI datatype; filetype задаёт расположение данных в файле для vard. |

- [`document\netcdf\ncmpi_put_var`](../../docs/core_catalog/bindings/document.lm2#L88206)
- [`document\netcdf\ncmpi_put_var_all`](../../docs/core_catalog/bindings/document.lm2#L88211)
- [`document\netcdf\ncmpi_put_var_double`](../../docs/core_catalog/bindings/document.lm2#L85002)
- [`document\netcdf\ncmpi_put_var_double_all`](../../docs/core_catalog/bindings/document.lm2#L85007)
- [`document\netcdf\ncmpi_put_var_float`](../../docs/core_catalog/bindings/document.lm2#L85012)
- [`document\netcdf\ncmpi_put_var_float_all`](../../docs/core_catalog/bindings/document.lm2#L85017)
- [`document\netcdf\ncmpi_put_var_int`](../../docs/core_catalog/bindings/document.lm2#L85022)
- [`document\netcdf\ncmpi_put_var_int_all`](../../docs/core_catalog/bindings/document.lm2#L85027)
- [`document\netcdf\ncmpi_put_var_long`](../../docs/core_catalog/bindings/document.lm2#L85032)
- [`document\netcdf\ncmpi_put_var_long_all`](../../docs/core_catalog/bindings/document.lm2#L85037)
- [`document\netcdf\ncmpi_put_var_longlong`](../../docs/core_catalog/bindings/document.lm2#L85042)
- [`document\netcdf\ncmpi_put_var_longlong_all`](../../docs/core_catalog/bindings/document.lm2#L85047)
- [`document\netcdf\ncmpi_put_var_schar`](../../docs/core_catalog/bindings/document.lm2#L85052)
- [`document\netcdf\ncmpi_put_var_schar_all`](../../docs/core_catalog/bindings/document.lm2#L85057)
- [`document\netcdf\ncmpi_put_var_short`](../../docs/core_catalog/bindings/document.lm2#L85062)
- [`document\netcdf\ncmpi_put_var_short_all`](../../docs/core_catalog/bindings/document.lm2#L85067)
- [`document\netcdf\ncmpi_put_var_text`](../../docs/core_catalog/bindings/document.lm2#L85072)
- [`document\netcdf\ncmpi_put_var_text_all`](../../docs/core_catalog/bindings/document.lm2#L85077)
- [`document\netcdf\ncmpi_put_var_uchar`](../../docs/core_catalog/bindings/document.lm2#L85082)
- [`document\netcdf\ncmpi_put_var_uchar_all`](../../docs/core_catalog/bindings/document.lm2#L85087)
- [`document\netcdf\ncmpi_put_var_uint`](../../docs/core_catalog/bindings/document.lm2#L85092)
- [`document\netcdf\ncmpi_put_var_uint_all`](../../docs/core_catalog/bindings/document.lm2#L85097)
- [`document\netcdf\ncmpi_put_var_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L85102)
- [`document\netcdf\ncmpi_put_var_ulonglong_all`](../../docs/core_catalog/bindings/document.lm2#L85107)
- [`document\netcdf\ncmpi_put_var_ushort`](../../docs/core_catalog/bindings/document.lm2#L85112)
- [`document\netcdf\ncmpi_put_var_ushort_all`](../../docs/core_catalog/bindings/document.lm2#L85117)

### Переменная длина, cache и интерфейсы форматов

| Аргументы | Назначение и использование |
| --- | --- |
| `ncid`, `varid` | Идентификатор файла/группы и, при работе с данными, переменной. Суффиксы in/out различают источник и назначение копирования. |
| `op`, `datap` | Источник записи: буфер значений или массив буферов. Типизированный вариант задаёт представление исходных элементов в памяти. |
| `startp`, `countp`, `indexp` | Indexp/start выбирает начальные координаты от 0, count — число элементов по каждой оси. Varn использует num пар starts/counts, mget/mput — num переменных из varids. |
| `stridep`, `imapp` | Stride задаёт шаг по координатам файла. Imap задаёт шаг между элементами по осям в памяти, в единицах элементов, а не байтов; массивы относятся к отдельным переменным. |

- [`document\netcdf\ncrecput`](../../docs/core_catalog/bindings/document.lm2#L78995)
- [`document\netcdf\ncvarput`](../../docs/core_catalog/bindings/document.lm2#L77886)
- [`document\netcdf\ncvarput1`](../../docs/core_catalog/bindings/document.lm2#L78140)
- [`document\netcdf\ncvarputg`](../../docs/core_catalog/bindings/document.lm2#L78653)
- [`document\netcdf\ncvarputs`](../../docs/core_catalog/bindings/document.lm2#L77617)

[Все группы операторов](../operators.ru.md) · [Многомерные научные данные](document-netcdf.ru.md)
