# Чтение переменных — 2

Чтение переменных — библиотеки netCDF и PnetCDF.

[Все группы операторов](../operators.ru.md) · [Многомерные научные данные](document-netcdf.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\netcdf`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| netCDF | [Справка](../../docs/core_catalog/bindings/scientific_formats_netcdf.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L83783) | Чтение и запись научных массивов, размерностей, переменных и метаданных. |
| PnetCDF | [Справка](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L93103) | Параллельный NetCDF предоставляет метаданные научных массивов и ввод-вывод через файловые дескрипторы с поддержкой MPI. |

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

- [`document\netcdf\ncmpi_iget_varn_uint`](../../docs/core_catalog/bindings/document.lm2#L109175)
- [`document\netcdf\ncmpi_iget_varn_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L109176)
- [`document\netcdf\ncmpi_iget_varn_ushort`](../../docs/core_catalog/bindings/document.lm2#L109177)
- [`document\netcdf\ncmpi_mget_var`](../../docs/core_catalog/bindings/document.lm2#L109314)
- [`document\netcdf\ncmpi_mget_var1`](../../docs/core_catalog/bindings/document.lm2#L109315)
- [`document\netcdf\ncmpi_mget_var1_all`](../../docs/core_catalog/bindings/document.lm2#L109316)
- [`document\netcdf\ncmpi_mget_var1_double`](../../docs/core_catalog/bindings/document.lm2#L109317)
- [`document\netcdf\ncmpi_mget_var1_double_all`](../../docs/core_catalog/bindings/document.lm2#L109318)
- [`document\netcdf\ncmpi_mget_var1_float`](../../docs/core_catalog/bindings/document.lm2#L109319)
- [`document\netcdf\ncmpi_mget_var1_float_all`](../../docs/core_catalog/bindings/document.lm2#L109320)
- [`document\netcdf\ncmpi_mget_var1_int`](../../docs/core_catalog/bindings/document.lm2#L109321)
- [`document\netcdf\ncmpi_mget_var1_int_all`](../../docs/core_catalog/bindings/document.lm2#L109322)
- [`document\netcdf\ncmpi_mget_var1_long`](../../docs/core_catalog/bindings/document.lm2#L109323)
- [`document\netcdf\ncmpi_mget_var1_long_all`](../../docs/core_catalog/bindings/document.lm2#L109324)
- [`document\netcdf\ncmpi_mget_var1_longlong`](../../docs/core_catalog/bindings/document.lm2#L109325)
- [`document\netcdf\ncmpi_mget_var1_longlong_all`](../../docs/core_catalog/bindings/document.lm2#L109326)
- [`document\netcdf\ncmpi_mget_var1_schar`](../../docs/core_catalog/bindings/document.lm2#L109327)
- [`document\netcdf\ncmpi_mget_var1_schar_all`](../../docs/core_catalog/bindings/document.lm2#L109328)
- [`document\netcdf\ncmpi_mget_var1_short`](../../docs/core_catalog/bindings/document.lm2#L109329)
- [`document\netcdf\ncmpi_mget_var1_short_all`](../../docs/core_catalog/bindings/document.lm2#L109330)
- [`document\netcdf\ncmpi_mget_var1_text`](../../docs/core_catalog/bindings/document.lm2#L109331)
- [`document\netcdf\ncmpi_mget_var1_text_all`](../../docs/core_catalog/bindings/document.lm2#L109332)
- [`document\netcdf\ncmpi_mget_var1_uchar`](../../docs/core_catalog/bindings/document.lm2#L109333)
- [`document\netcdf\ncmpi_mget_var1_uchar_all`](../../docs/core_catalog/bindings/document.lm2#L109334)
- [`document\netcdf\ncmpi_mget_var1_uint`](../../docs/core_catalog/bindings/document.lm2#L109335)
- [`document\netcdf\ncmpi_mget_var1_uint_all`](../../docs/core_catalog/bindings/document.lm2#L109336)
- [`document\netcdf\ncmpi_mget_var1_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L109337)
- [`document\netcdf\ncmpi_mget_var1_ulonglong_all`](../../docs/core_catalog/bindings/document.lm2#L109338)
- [`document\netcdf\ncmpi_mget_var1_ushort`](../../docs/core_catalog/bindings/document.lm2#L109339)
- [`document\netcdf\ncmpi_mget_var1_ushort_all`](../../docs/core_catalog/bindings/document.lm2#L109340)
- [`document\netcdf\ncmpi_mget_var_all`](../../docs/core_catalog/bindings/document.lm2#L109341)
- [`document\netcdf\ncmpi_mget_var_double`](../../docs/core_catalog/bindings/document.lm2#L109342)
- [`document\netcdf\ncmpi_mget_var_double_all`](../../docs/core_catalog/bindings/document.lm2#L109343)
- [`document\netcdf\ncmpi_mget_var_float`](../../docs/core_catalog/bindings/document.lm2#L109344)
- [`document\netcdf\ncmpi_mget_var_float_all`](../../docs/core_catalog/bindings/document.lm2#L109345)
- [`document\netcdf\ncmpi_mget_var_int`](../../docs/core_catalog/bindings/document.lm2#L109346)
- [`document\netcdf\ncmpi_mget_var_int_all`](../../docs/core_catalog/bindings/document.lm2#L109347)
- [`document\netcdf\ncmpi_mget_var_long`](../../docs/core_catalog/bindings/document.lm2#L109348)
- [`document\netcdf\ncmpi_mget_var_long_all`](../../docs/core_catalog/bindings/document.lm2#L109349)
- [`document\netcdf\ncmpi_mget_var_longlong`](../../docs/core_catalog/bindings/document.lm2#L109350)
- [`document\netcdf\ncmpi_mget_var_longlong_all`](../../docs/core_catalog/bindings/document.lm2#L109351)
- [`document\netcdf\ncmpi_mget_var_schar`](../../docs/core_catalog/bindings/document.lm2#L109352)
- [`document\netcdf\ncmpi_mget_var_schar_all`](../../docs/core_catalog/bindings/document.lm2#L109353)
- [`document\netcdf\ncmpi_mget_var_short`](../../docs/core_catalog/bindings/document.lm2#L109354)
- [`document\netcdf\ncmpi_mget_var_short_all`](../../docs/core_catalog/bindings/document.lm2#L109355)
- [`document\netcdf\ncmpi_mget_var_text`](../../docs/core_catalog/bindings/document.lm2#L109356)
- [`document\netcdf\ncmpi_mget_var_text_all`](../../docs/core_catalog/bindings/document.lm2#L109357)
- [`document\netcdf\ncmpi_mget_var_uchar`](../../docs/core_catalog/bindings/document.lm2#L109358)
- [`document\netcdf\ncmpi_mget_var_uchar_all`](../../docs/core_catalog/bindings/document.lm2#L109359)
- [`document\netcdf\ncmpi_mget_var_uint`](../../docs/core_catalog/bindings/document.lm2#L109360)
- [`document\netcdf\ncmpi_mget_var_uint_all`](../../docs/core_catalog/bindings/document.lm2#L109361)
- [`document\netcdf\ncmpi_mget_var_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L109362)
- [`document\netcdf\ncmpi_mget_var_ulonglong_all`](../../docs/core_catalog/bindings/document.lm2#L109363)
- [`document\netcdf\ncmpi_mget_var_ushort`](../../docs/core_catalog/bindings/document.lm2#L109364)
- [`document\netcdf\ncmpi_mget_var_ushort_all`](../../docs/core_catalog/bindings/document.lm2#L109365)
- [`document\netcdf\ncmpi_mget_vara`](../../docs/core_catalog/bindings/document.lm2#L109366)
- [`document\netcdf\ncmpi_mget_vara_all`](../../docs/core_catalog/bindings/document.lm2#L109367)
- [`document\netcdf\ncmpi_mget_vara_double`](../../docs/core_catalog/bindings/document.lm2#L109368)
- [`document\netcdf\ncmpi_mget_vara_double_all`](../../docs/core_catalog/bindings/document.lm2#L109369)
- [`document\netcdf\ncmpi_mget_vara_float`](../../docs/core_catalog/bindings/document.lm2#L109370)
- [`document\netcdf\ncmpi_mget_vara_float_all`](../../docs/core_catalog/bindings/document.lm2#L109371)
- [`document\netcdf\ncmpi_mget_vara_int`](../../docs/core_catalog/bindings/document.lm2#L109372)
- [`document\netcdf\ncmpi_mget_vara_int_all`](../../docs/core_catalog/bindings/document.lm2#L109373)
- [`document\netcdf\ncmpi_mget_vara_long`](../../docs/core_catalog/bindings/document.lm2#L109374)
- [`document\netcdf\ncmpi_mget_vara_long_all`](../../docs/core_catalog/bindings/document.lm2#L109375)
- [`document\netcdf\ncmpi_mget_vara_longlong`](../../docs/core_catalog/bindings/document.lm2#L109376)
- [`document\netcdf\ncmpi_mget_vara_longlong_all`](../../docs/core_catalog/bindings/document.lm2#L109377)
- [`document\netcdf\ncmpi_mget_vara_schar`](../../docs/core_catalog/bindings/document.lm2#L109378)
- [`document\netcdf\ncmpi_mget_vara_schar_all`](../../docs/core_catalog/bindings/document.lm2#L109379)
- [`document\netcdf\ncmpi_mget_vara_short`](../../docs/core_catalog/bindings/document.lm2#L109380)
- [`document\netcdf\ncmpi_mget_vara_short_all`](../../docs/core_catalog/bindings/document.lm2#L109381)
- [`document\netcdf\ncmpi_mget_vara_text`](../../docs/core_catalog/bindings/document.lm2#L109382)
- [`document\netcdf\ncmpi_mget_vara_text_all`](../../docs/core_catalog/bindings/document.lm2#L109383)
- [`document\netcdf\ncmpi_mget_vara_uchar`](../../docs/core_catalog/bindings/document.lm2#L109384)
- [`document\netcdf\ncmpi_mget_vara_uchar_all`](../../docs/core_catalog/bindings/document.lm2#L109385)
- [`document\netcdf\ncmpi_mget_vara_uint`](../../docs/core_catalog/bindings/document.lm2#L109386)
- [`document\netcdf\ncmpi_mget_vara_uint_all`](../../docs/core_catalog/bindings/document.lm2#L109387)
- [`document\netcdf\ncmpi_mget_vara_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L109388)
- [`document\netcdf\ncmpi_mget_vara_ulonglong_all`](../../docs/core_catalog/bindings/document.lm2#L109389)
- [`document\netcdf\ncmpi_mget_vara_ushort`](../../docs/core_catalog/bindings/document.lm2#L109390)
- [`document\netcdf\ncmpi_mget_vara_ushort_all`](../../docs/core_catalog/bindings/document.lm2#L109391)
- [`document\netcdf\ncmpi_mget_varm`](../../docs/core_catalog/bindings/document.lm2#L109392)
- [`document\netcdf\ncmpi_mget_varm_all`](../../docs/core_catalog/bindings/document.lm2#L109393)
- [`document\netcdf\ncmpi_mget_varm_double`](../../docs/core_catalog/bindings/document.lm2#L109394)
- [`document\netcdf\ncmpi_mget_varm_double_all`](../../docs/core_catalog/bindings/document.lm2#L109395)
- [`document\netcdf\ncmpi_mget_varm_float`](../../docs/core_catalog/bindings/document.lm2#L109396)
- [`document\netcdf\ncmpi_mget_varm_float_all`](../../docs/core_catalog/bindings/document.lm2#L109397)
- [`document\netcdf\ncmpi_mget_varm_int`](../../docs/core_catalog/bindings/document.lm2#L109398)
- [`document\netcdf\ncmpi_mget_varm_int_all`](../../docs/core_catalog/bindings/document.lm2#L109399)
- [`document\netcdf\ncmpi_mget_varm_long`](../../docs/core_catalog/bindings/document.lm2#L109400)
- [`document\netcdf\ncmpi_mget_varm_long_all`](../../docs/core_catalog/bindings/document.lm2#L109401)
- [`document\netcdf\ncmpi_mget_varm_longlong`](../../docs/core_catalog/bindings/document.lm2#L109402)
- [`document\netcdf\ncmpi_mget_varm_longlong_all`](../../docs/core_catalog/bindings/document.lm2#L109403)
- [`document\netcdf\ncmpi_mget_varm_schar`](../../docs/core_catalog/bindings/document.lm2#L109404)
- [`document\netcdf\ncmpi_mget_varm_schar_all`](../../docs/core_catalog/bindings/document.lm2#L109405)
- [`document\netcdf\ncmpi_mget_varm_short`](../../docs/core_catalog/bindings/document.lm2#L109406)
- [`document\netcdf\ncmpi_mget_varm_short_all`](../../docs/core_catalog/bindings/document.lm2#L109407)
- [`document\netcdf\ncmpi_mget_varm_text`](../../docs/core_catalog/bindings/document.lm2#L109408)
- [`document\netcdf\ncmpi_mget_varm_text_all`](../../docs/core_catalog/bindings/document.lm2#L109409)
- [`document\netcdf\ncmpi_mget_varm_uchar`](../../docs/core_catalog/bindings/document.lm2#L109410)
- [`document\netcdf\ncmpi_mget_varm_uchar_all`](../../docs/core_catalog/bindings/document.lm2#L109411)
- [`document\netcdf\ncmpi_mget_varm_uint`](../../docs/core_catalog/bindings/document.lm2#L109412)
- [`document\netcdf\ncmpi_mget_varm_uint_all`](../../docs/core_catalog/bindings/document.lm2#L109413)
- [`document\netcdf\ncmpi_mget_varm_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L109414)
- [`document\netcdf\ncmpi_mget_varm_ulonglong_all`](../../docs/core_catalog/bindings/document.lm2#L109415)
- [`document\netcdf\ncmpi_mget_varm_ushort`](../../docs/core_catalog/bindings/document.lm2#L109416)
- [`document\netcdf\ncmpi_mget_varm_ushort_all`](../../docs/core_catalog/bindings/document.lm2#L109417)
- [`document\netcdf\ncmpi_mget_vars`](../../docs/core_catalog/bindings/document.lm2#L109418)
- [`document\netcdf\ncmpi_mget_vars_all`](../../docs/core_catalog/bindings/document.lm2#L109419)
- [`document\netcdf\ncmpi_mget_vars_double`](../../docs/core_catalog/bindings/document.lm2#L109420)
- [`document\netcdf\ncmpi_mget_vars_double_all`](../../docs/core_catalog/bindings/document.lm2#L109421)
- [`document\netcdf\ncmpi_mget_vars_float`](../../docs/core_catalog/bindings/document.lm2#L109422)
- [`document\netcdf\ncmpi_mget_vars_float_all`](../../docs/core_catalog/bindings/document.lm2#L109423)
- [`document\netcdf\ncmpi_mget_vars_int`](../../docs/core_catalog/bindings/document.lm2#L109424)
- [`document\netcdf\ncmpi_mget_vars_int_all`](../../docs/core_catalog/bindings/document.lm2#L109425)
- [`document\netcdf\ncmpi_mget_vars_long`](../../docs/core_catalog/bindings/document.lm2#L109426)
- [`document\netcdf\ncmpi_mget_vars_long_all`](../../docs/core_catalog/bindings/document.lm2#L109427)
- [`document\netcdf\ncmpi_mget_vars_longlong`](../../docs/core_catalog/bindings/document.lm2#L109428)
- [`document\netcdf\ncmpi_mget_vars_longlong_all`](../../docs/core_catalog/bindings/document.lm2#L109429)
- [`document\netcdf\ncmpi_mget_vars_schar`](../../docs/core_catalog/bindings/document.lm2#L109430)
- [`document\netcdf\ncmpi_mget_vars_schar_all`](../../docs/core_catalog/bindings/document.lm2#L109431)
- [`document\netcdf\ncmpi_mget_vars_short`](../../docs/core_catalog/bindings/document.lm2#L109432)
- [`document\netcdf\ncmpi_mget_vars_short_all`](../../docs/core_catalog/bindings/document.lm2#L109433)
- [`document\netcdf\ncmpi_mget_vars_text`](../../docs/core_catalog/bindings/document.lm2#L109434)
- [`document\netcdf\ncmpi_mget_vars_text_all`](../../docs/core_catalog/bindings/document.lm2#L109435)
- [`document\netcdf\ncmpi_mget_vars_uchar`](../../docs/core_catalog/bindings/document.lm2#L109436)
- [`document\netcdf\ncmpi_mget_vars_uchar_all`](../../docs/core_catalog/bindings/document.lm2#L109437)
- [`document\netcdf\ncmpi_mget_vars_uint`](../../docs/core_catalog/bindings/document.lm2#L109438)
- [`document\netcdf\ncmpi_mget_vars_uint_all`](../../docs/core_catalog/bindings/document.lm2#L109439)
- [`document\netcdf\ncmpi_mget_vars_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L109440)
- [`document\netcdf\ncmpi_mget_vars_ulonglong_all`](../../docs/core_catalog/bindings/document.lm2#L109441)
- [`document\netcdf\ncmpi_mget_vars_ushort`](../../docs/core_catalog/bindings/document.lm2#L109442)
- [`document\netcdf\ncmpi_mget_vars_ushort_all`](../../docs/core_catalog/bindings/document.lm2#L109443)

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

- [`document\netcdf\ncmpi_iget_vars`](../../docs/core_catalog/bindings/document.lm2#L109178)
- [`document\netcdf\ncmpi_iget_vars_double`](../../docs/core_catalog/bindings/document.lm2#L109179)
- [`document\netcdf\ncmpi_iget_vars_float`](../../docs/core_catalog/bindings/document.lm2#L109180)
- [`document\netcdf\ncmpi_iget_vars_int`](../../docs/core_catalog/bindings/document.lm2#L109181)
- [`document\netcdf\ncmpi_iget_vars_long`](../../docs/core_catalog/bindings/document.lm2#L109182)
- [`document\netcdf\ncmpi_iget_vars_longlong`](../../docs/core_catalog/bindings/document.lm2#L109183)
- [`document\netcdf\ncmpi_iget_vars_schar`](../../docs/core_catalog/bindings/document.lm2#L109184)
- [`document\netcdf\ncmpi_iget_vars_short`](../../docs/core_catalog/bindings/document.lm2#L109185)
- [`document\netcdf\ncmpi_iget_vars_text`](../../docs/core_catalog/bindings/document.lm2#L109186)
- [`document\netcdf\ncmpi_iget_vars_uchar`](../../docs/core_catalog/bindings/document.lm2#L109187)
- [`document\netcdf\ncmpi_iget_vars_uint`](../../docs/core_catalog/bindings/document.lm2#L109188)
- [`document\netcdf\ncmpi_iget_vars_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L109189)
- [`document\netcdf\ncmpi_iget_vars_ushort`](../../docs/core_catalog/bindings/document.lm2#L109190)

### Переменная длина, cache и интерфейсы форматов

| Аргументы | Назначение и использование |
| --- | --- |
| `ncid`, `varid` | Идентификатор файла/группы и, при работе с данными, переменной. Суффиксы in/out различают источник и назначение копирования. |
| `ip`, `datap` | Назначение чтения: буфер одной переменной или массив буферов для нескольких переменных. Типизированный суффикс выбирает представление элементов в памяти. |
| `startp`, `countp`, `indexp` | Indexp/start выбирает начальные координаты от 0, count — число элементов по каждой оси. Varn использует num пар starts/counts, mget/mput — num переменных из varids. |
| `stridep`, `imapp` | Stride задаёт шаг по координатам файла. Imap задаёт шаг между элементами по осям в памяти, в единицах элементов, а не байтов; массивы относятся к отдельным переменным. |

- [`document\netcdf\ncrecget`](../../docs/core_catalog/bindings/document.lm2#L109760)
- [`document\netcdf\ncvarget`](../../docs/core_catalog/bindings/document.lm2#L109768)
- [`document\netcdf\ncvarget1`](../../docs/core_catalog/bindings/document.lm2#L109769)
- [`document\netcdf\ncvargetg`](../../docs/core_catalog/bindings/document.lm2#L109770)
- [`document\netcdf\ncvargets`](../../docs/core_catalog/bindings/document.lm2#L109771)

[Все группы операторов](../operators.ru.md) · [Многомерные научные данные](document-netcdf.ru.md)
