# Запись переменных — 2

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
| `starts`, `counts`, `num`, `varids` | Indexp/start выбирает начальные координаты от 0, count — число элементов по каждой оси. Varn использует num пар starts/counts, mget/mput — num переменных из varids. |
| `strides`, `imaps` | Stride задаёт шаг по координатам файла. Imap задаёт шаг между элементами по осям в памяти, в единицах элементов, а не байтов; массивы относятся к отдельным переменным. |
| `bufcount`, `bufcounts`, `buftype`, `datatypes`, `filetype` | Обобщённый PnetCDF-интерфейс описывает память количеством и MPI datatype; filetype задаёт расположение данных в файле для vard. |

- [`document\netcdf\ncmpi_mput_vara_schar_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L19439)
- [`document\netcdf\ncmpi_mput_vara_short`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L19456)
- [`document\netcdf\ncmpi_mput_vara_short_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L19473)
- [`document\netcdf\ncmpi_mput_vara_text`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L19490)
- [`document\netcdf\ncmpi_mput_vara_text_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L19507)
- [`document\netcdf\ncmpi_mput_vara_uchar`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L19524)
- [`document\netcdf\ncmpi_mput_vara_uchar_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L19541)
- [`document\netcdf\ncmpi_mput_vara_uint`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L19558)
- [`document\netcdf\ncmpi_mput_vara_uint_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L19575)
- [`document\netcdf\ncmpi_mput_vara_ulonglong`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L19592)
- [`document\netcdf\ncmpi_mput_vara_ulonglong_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L19609)
- [`document\netcdf\ncmpi_mput_vara_ushort`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L19626)
- [`document\netcdf\ncmpi_mput_vara_ushort_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L19643)
- [`document\netcdf\ncmpi_mput_varm`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L19660)
- [`document\netcdf\ncmpi_mput_varm_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L19681)
- [`document\netcdf\ncmpi_mput_varm_double`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L19702)
- [`document\netcdf\ncmpi_mput_varm_double_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L19721)
- [`document\netcdf\ncmpi_mput_varm_float`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L19740)
- [`document\netcdf\ncmpi_mput_varm_float_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L19759)
- [`document\netcdf\ncmpi_mput_varm_int`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L19778)
- [`document\netcdf\ncmpi_mput_varm_int_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L19797)
- [`document\netcdf\ncmpi_mput_varm_long`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L19816)
- [`document\netcdf\ncmpi_mput_varm_long_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L19835)
- [`document\netcdf\ncmpi_mput_varm_longlong`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L19854)
- [`document\netcdf\ncmpi_mput_varm_longlong_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L19873)
- [`document\netcdf\ncmpi_mput_varm_schar`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L19892)
- [`document\netcdf\ncmpi_mput_varm_schar_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L19911)
- [`document\netcdf\ncmpi_mput_varm_short`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L19930)
- [`document\netcdf\ncmpi_mput_varm_short_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L19949)
- [`document\netcdf\ncmpi_mput_varm_text`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L19968)
- [`document\netcdf\ncmpi_mput_varm_text_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L19987)
- [`document\netcdf\ncmpi_mput_varm_uchar`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L20006)
- [`document\netcdf\ncmpi_mput_varm_uchar_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L20025)
- [`document\netcdf\ncmpi_mput_varm_uint`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L20044)
- [`document\netcdf\ncmpi_mput_varm_uint_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L20063)
- [`document\netcdf\ncmpi_mput_varm_ulonglong`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L20082)
- [`document\netcdf\ncmpi_mput_varm_ulonglong_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L20101)
- [`document\netcdf\ncmpi_mput_varm_ushort`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L20120)
- [`document\netcdf\ncmpi_mput_varm_ushort_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L20139)
- [`document\netcdf\ncmpi_mput_vars`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L20158)
- [`document\netcdf\ncmpi_mput_vars_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L20178)
- [`document\netcdf\ncmpi_mput_vars_double`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L20198)
- [`document\netcdf\ncmpi_mput_vars_double_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L20216)
- [`document\netcdf\ncmpi_mput_vars_float`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L20234)
- [`document\netcdf\ncmpi_mput_vars_float_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L20252)
- [`document\netcdf\ncmpi_mput_vars_int`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L20270)
- [`document\netcdf\ncmpi_mput_vars_int_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L20288)
- [`document\netcdf\ncmpi_mput_vars_long`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L20306)
- [`document\netcdf\ncmpi_mput_vars_long_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L20324)
- [`document\netcdf\ncmpi_mput_vars_longlong`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L20342)
- [`document\netcdf\ncmpi_mput_vars_longlong_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L20360)
- [`document\netcdf\ncmpi_mput_vars_schar`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L20378)
- [`document\netcdf\ncmpi_mput_vars_schar_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L20396)
- [`document\netcdf\ncmpi_mput_vars_short`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L20414)
- [`document\netcdf\ncmpi_mput_vars_short_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L20432)
- [`document\netcdf\ncmpi_mput_vars_text`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L20450)
- [`document\netcdf\ncmpi_mput_vars_text_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L20468)
- [`document\netcdf\ncmpi_mput_vars_uchar`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L20486)
- [`document\netcdf\ncmpi_mput_vars_uchar_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L20504)
- [`document\netcdf\ncmpi_mput_vars_uint`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L20522)
- [`document\netcdf\ncmpi_mput_vars_uint_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L20540)
- [`document\netcdf\ncmpi_mput_vars_ulonglong`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L20558)
- [`document\netcdf\ncmpi_mput_vars_ulonglong_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L20576)
- [`document\netcdf\ncmpi_mput_vars_ushort`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L20594)
- [`document\netcdf\ncmpi_mput_vars_ushort_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L20612)
- [`document\netcdf\ncmpi_put_vard`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L22065)
- [`document\netcdf\ncmpi_put_vard_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L22082)
- [`document\netcdf\ncmpi_put_varn`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L22571)
- [`document\netcdf\ncmpi_put_varn_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L22590)
- [`document\netcdf\ncmpi_put_varn_double`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L22609)
- [`document\netcdf\ncmpi_put_varn_double_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L22626)
- [`document\netcdf\ncmpi_put_varn_float`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L22643)
- [`document\netcdf\ncmpi_put_varn_float_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L22660)
- [`document\netcdf\ncmpi_put_varn_int`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L22677)
- [`document\netcdf\ncmpi_put_varn_int_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L22694)
- [`document\netcdf\ncmpi_put_varn_long`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L22711)
- [`document\netcdf\ncmpi_put_varn_long_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L22728)
- [`document\netcdf\ncmpi_put_varn_longlong`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L22745)
- [`document\netcdf\ncmpi_put_varn_longlong_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L22762)
- [`document\netcdf\ncmpi_put_varn_schar`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L22779)
- [`document\netcdf\ncmpi_put_varn_schar_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L22796)
- [`document\netcdf\ncmpi_put_varn_short`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L22813)
- [`document\netcdf\ncmpi_put_varn_short_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L22830)
- [`document\netcdf\ncmpi_put_varn_text`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L22847)
- [`document\netcdf\ncmpi_put_varn_text_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L22864)
- [`document\netcdf\ncmpi_put_varn_uchar`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L22881)
- [`document\netcdf\ncmpi_put_varn_uchar_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L22898)
- [`document\netcdf\ncmpi_put_varn_uint`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L22915)
- [`document\netcdf\ncmpi_put_varn_uint_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L22932)
- [`document\netcdf\ncmpi_put_varn_ulonglong`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L22949)
- [`document\netcdf\ncmpi_put_varn_ulonglong_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L22966)
- [`document\netcdf\ncmpi_put_varn_ushort`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L22983)
- [`document\netcdf\ncmpi_put_varn_ushort_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L23000)

### Один элемент

Индекс содержит по одной координате для каждого измерения переменной.

| Аргументы | Назначение и использование |
| --- | --- |
| `ncid`, `varid` | Идентификатор файла/группы и, при работе с данными, переменной. Суффиксы in/out различают источник и назначение копирования. |
| `op` | Источник записи: буфер значений или массив буферов. Типизированный вариант задаёт представление исходных элементов в памяти. |
| `start` | Indexp/start выбирает начальные координаты от 0, count — число элементов по каждой оси. Varn использует num пар starts/counts, mget/mput — num переменных из varids. |
| `bufcount`, `buftype` | Обобщённый PnetCDF-интерфейс описывает память количеством и MPI datatype; filetype задаёт расположение данных в файле для vard. |

- [`document\netcdf\ncmpi_put_var1`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L20899)
- [`document\netcdf\ncmpi_put_var1_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L20916)
- [`document\netcdf\ncmpi_put_var1_double`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L20933)
- [`document\netcdf\ncmpi_put_var1_double_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L20948)
- [`document\netcdf\ncmpi_put_var1_float`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L20963)
- [`document\netcdf\ncmpi_put_var1_float_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L20978)
- [`document\netcdf\ncmpi_put_var1_int`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L20993)
- [`document\netcdf\ncmpi_put_var1_int_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L21008)
- [`document\netcdf\ncmpi_put_var1_long`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L21023)
- [`document\netcdf\ncmpi_put_var1_long_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L21038)
- [`document\netcdf\ncmpi_put_var1_longlong`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L21053)
- [`document\netcdf\ncmpi_put_var1_longlong_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L21068)
- [`document\netcdf\ncmpi_put_var1_schar`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L21083)
- [`document\netcdf\ncmpi_put_var1_schar_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L21098)
- [`document\netcdf\ncmpi_put_var1_short`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L21113)
- [`document\netcdf\ncmpi_put_var1_short_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L21128)
- [`document\netcdf\ncmpi_put_var1_text`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L21143)
- [`document\netcdf\ncmpi_put_var1_text_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L21158)
- [`document\netcdf\ncmpi_put_var1_uchar`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L21173)
- [`document\netcdf\ncmpi_put_var1_uchar_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L21188)
- [`document\netcdf\ncmpi_put_var1_uint`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L21203)
- [`document\netcdf\ncmpi_put_var1_uint_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L21218)
- [`document\netcdf\ncmpi_put_var1_ulonglong`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L21233)
- [`document\netcdf\ncmpi_put_var1_ulonglong_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L21248)
- [`document\netcdf\ncmpi_put_var1_ushort`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L21263)
- [`document\netcdf\ncmpi_put_var1_ushort_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L21278)

### Прямоугольный блок

start задаёт начало, count — число элементов по каждой оси.

| Аргументы | Назначение и использование |
| --- | --- |
| `ncid`, `varid` | Идентификатор файла/группы и, при работе с данными, переменной. Суффиксы in/out различают источник и назначение копирования. |
| `op` | Источник записи: буфер значений или массив буферов. Типизированный вариант задаёт представление исходных элементов в памяти. |
| `start`, `count` | Indexp/start выбирает начальные координаты от 0, count — число элементов по каждой оси. Varn использует num пар starts/counts, mget/mput — num переменных из varids. |
| `bufcount`, `buftype` | Обобщённый PnetCDF-интерфейс описывает память количеством и MPI datatype; filetype задаёт расположение данных в файле для vard. |

- [`document\netcdf\ncmpi_put_vara`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L21645)
- [`document\netcdf\ncmpi_put_vara_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L21663)
- [`document\netcdf\ncmpi_put_vara_double`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L21681)
- [`document\netcdf\ncmpi_put_vara_double_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L21697)
- [`document\netcdf\ncmpi_put_vara_float`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L21713)
- [`document\netcdf\ncmpi_put_vara_float_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L21729)
- [`document\netcdf\ncmpi_put_vara_int`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L21745)
- [`document\netcdf\ncmpi_put_vara_int_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L21761)
- [`document\netcdf\ncmpi_put_vara_long`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L21777)
- [`document\netcdf\ncmpi_put_vara_long_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L21793)
- [`document\netcdf\ncmpi_put_vara_longlong`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L21809)
- [`document\netcdf\ncmpi_put_vara_longlong_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L21825)
- [`document\netcdf\ncmpi_put_vara_schar`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L21841)
- [`document\netcdf\ncmpi_put_vara_schar_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L21857)
- [`document\netcdf\ncmpi_put_vara_short`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L21873)
- [`document\netcdf\ncmpi_put_vara_short_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L21889)
- [`document\netcdf\ncmpi_put_vara_text`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L21905)
- [`document\netcdf\ncmpi_put_vara_text_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L21921)
- [`document\netcdf\ncmpi_put_vara_uchar`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L21937)
- [`document\netcdf\ncmpi_put_vara_uchar_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L21953)
- [`document\netcdf\ncmpi_put_vara_uint`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L21969)
- [`document\netcdf\ncmpi_put_vara_uint_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L21985)
- [`document\netcdf\ncmpi_put_vara_ulonglong`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L22001)
- [`document\netcdf\ncmpi_put_vara_ulonglong_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L22017)
- [`document\netcdf\ncmpi_put_vara_ushort`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L22033)
- [`document\netcdf\ncmpi_put_vara_ushort_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L22049)

### Блок с шагом по координатам

stride выбирает расстояние между соседними элементами по каждой оси файла.

| Аргументы | Назначение и использование |
| --- | --- |
| `ncid`, `varid` | Идентификатор файла/группы и, при работе с данными, переменной. Суффиксы in/out различают источник и назначение копирования. |
| `op` | Источник записи: буфер значений или массив буферов. Типизированный вариант задаёт представление исходных элементов в памяти. |
| `start`, `count` | Indexp/start выбирает начальные координаты от 0, count — число элементов по каждой оси. Varn использует num пар starts/counts, mget/mput — num переменных из varids. |
| `stride` | Stride задаёт шаг по координатам файла. Imap задаёт шаг между элементами по осям в памяти, в единицах элементов, а не байтов; массивы относятся к отдельным переменным. |
| `bufcount`, `buftype` | Обобщённый PnetCDF-интерфейс описывает память количеством и MPI datatype; filetype задаёт расположение данных в файле для vard. |

- [`document\netcdf\ncmpi_put_vars`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L23017)
- [`document\netcdf\ncmpi_put_vars_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L23036)
- [`document\netcdf\ncmpi_put_vars_double`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L23055)
- [`document\netcdf\ncmpi_put_vars_double_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L23072)
- [`document\netcdf\ncmpi_put_vars_float`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L23089)
- [`document\netcdf\ncmpi_put_vars_float_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L23106)
- [`document\netcdf\ncmpi_put_vars_int`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L23123)
- [`document\netcdf\ncmpi_put_vars_int_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L23140)
- [`document\netcdf\ncmpi_put_vars_long`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L23157)
- [`document\netcdf\ncmpi_put_vars_long_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L23174)
- [`document\netcdf\ncmpi_put_vars_longlong`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L23191)
- [`document\netcdf\ncmpi_put_vars_longlong_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L23208)
- [`document\netcdf\ncmpi_put_vars_schar`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L23225)
- [`document\netcdf\ncmpi_put_vars_schar_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L23242)
- [`document\netcdf\ncmpi_put_vars_short`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L23259)
- [`document\netcdf\ncmpi_put_vars_short_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L23276)
- [`document\netcdf\ncmpi_put_vars_text`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L23293)
- [`document\netcdf\ncmpi_put_vars_text_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L23310)
- [`document\netcdf\ncmpi_put_vars_uchar`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L23327)
- [`document\netcdf\ncmpi_put_vars_uchar_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L23344)
- [`document\netcdf\ncmpi_put_vars_uint`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L23361)
- [`document\netcdf\ncmpi_put_vars_uint_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L23378)
- [`document\netcdf\ncmpi_put_vars_ulonglong`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L23395)
- [`document\netcdf\ncmpi_put_vars_ulonglong_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L23412)
- [`document\netcdf\ncmpi_put_vars_ushort`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L23429)
- [`document\netcdf\ncmpi_put_vars_ushort_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L23446)

### Размещение блока в памяти

imap задаёт расстояния между элементами по осям в памяти, отдельно от шага в файле.

| Аргументы | Назначение и использование |
| --- | --- |
| `ncid`, `varid` | Идентификатор файла/группы и, при работе с данными, переменной. Суффиксы in/out различают источник и назначение копирования. |
| `op` | Источник записи: буфер значений или массив буферов. Типизированный вариант задаёт представление исходных элементов в памяти. |
| `start`, `count` | Indexp/start выбирает начальные координаты от 0, count — число элементов по каждой оси. Varn использует num пар starts/counts, mget/mput — num переменных из varids. |
| `stride`, `imap` | Stride задаёт шаг по координатам файла. Imap задаёт шаг между элементами по осям в памяти, в единицах элементов, а не байтов; массивы относятся к отдельным переменным. |
| `bufcount`, `buftype` | Обобщённый PnetCDF-интерфейс описывает память количеством и MPI datatype; filetype задаёт расположение данных в файле для vard. |

- [`document\netcdf\ncmpi_put_varm`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L22099)
- [`document\netcdf\ncmpi_put_varm_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L22119)
- [`document\netcdf\ncmpi_put_varm_double`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L22139)
- [`document\netcdf\ncmpi_put_varm_double_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L22157)
- [`document\netcdf\ncmpi_put_varm_float`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L22175)
- [`document\netcdf\ncmpi_put_varm_float_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L22193)
- [`document\netcdf\ncmpi_put_varm_int`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L22211)
- [`document\netcdf\ncmpi_put_varm_int_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L22229)
- [`document\netcdf\ncmpi_put_varm_long`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L22247)
- [`document\netcdf\ncmpi_put_varm_long_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L22265)
- [`document\netcdf\ncmpi_put_varm_longlong`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L22283)
- [`document\netcdf\ncmpi_put_varm_longlong_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L22301)
- [`document\netcdf\ncmpi_put_varm_schar`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L22319)
- [`document\netcdf\ncmpi_put_varm_schar_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L22337)
- [`document\netcdf\ncmpi_put_varm_short`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L22355)
- [`document\netcdf\ncmpi_put_varm_short_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L22373)
- [`document\netcdf\ncmpi_put_varm_text`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L22391)
- [`document\netcdf\ncmpi_put_varm_text_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L22409)
- [`document\netcdf\ncmpi_put_varm_uchar`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L22427)
- [`document\netcdf\ncmpi_put_varm_uchar_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L22445)
- [`document\netcdf\ncmpi_put_varm_uint`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L22463)
- [`document\netcdf\ncmpi_put_varm_uint_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L22481)
- [`document\netcdf\ncmpi_put_varm_ulonglong`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L22499)
- [`document\netcdf\ncmpi_put_varm_ulonglong_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L22517)
- [`document\netcdf\ncmpi_put_varm_ushort`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L22535)
- [`document\netcdf\ncmpi_put_varm_ushort_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L22553)

### Вся переменная

Варианты с _all в PnetCDF являются коллективными; iget/iput возвращают запрос для последующего завершения.

| Аргументы | Назначение и использование |
| --- | --- |
| `ncid`, `varid` | Идентификатор файла/группы и, при работе с данными, переменной. Суффиксы in/out различают источник и назначение копирования. |
| `op` | Источник записи: буфер значений или массив буферов. Типизированный вариант задаёт представление исходных элементов в памяти. |
| `bufcount`, `buftype` | Обобщённый PnetCDF-интерфейс описывает память количеством и MPI datatype; filetype задаёт расположение данных в файле для vard. |

- [`document\netcdf\ncmpi_put_var`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L20883)
- [`document\netcdf\ncmpi_put_var_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L21293)
- [`document\netcdf\ncmpi_put_var_double`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L21309)
- [`document\netcdf\ncmpi_put_var_double_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L21323)
- [`document\netcdf\ncmpi_put_var_float`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L21337)
- [`document\netcdf\ncmpi_put_var_float_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L21351)
- [`document\netcdf\ncmpi_put_var_int`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L21365)
- [`document\netcdf\ncmpi_put_var_int_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L21379)
- [`document\netcdf\ncmpi_put_var_long`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L21393)
- [`document\netcdf\ncmpi_put_var_long_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L21407)
- [`document\netcdf\ncmpi_put_var_longlong`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L21421)
- [`document\netcdf\ncmpi_put_var_longlong_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L21435)
- [`document\netcdf\ncmpi_put_var_schar`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L21449)
- [`document\netcdf\ncmpi_put_var_schar_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L21463)
- [`document\netcdf\ncmpi_put_var_short`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L21477)
- [`document\netcdf\ncmpi_put_var_short_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L21491)
- [`document\netcdf\ncmpi_put_var_text`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L21505)
- [`document\netcdf\ncmpi_put_var_text_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L21519)
- [`document\netcdf\ncmpi_put_var_uchar`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L21533)
- [`document\netcdf\ncmpi_put_var_uchar_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L21547)
- [`document\netcdf\ncmpi_put_var_uint`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L21561)
- [`document\netcdf\ncmpi_put_var_uint_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L21575)
- [`document\netcdf\ncmpi_put_var_ulonglong`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L21589)
- [`document\netcdf\ncmpi_put_var_ulonglong_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L21603)
- [`document\netcdf\ncmpi_put_var_ushort`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L21617)
- [`document\netcdf\ncmpi_put_var_ushort_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L21631)

### Переменная длина, cache и интерфейсы форматов

| Аргументы | Назначение и использование |
| --- | --- |
| `ncid`, `varid` | Идентификатор файла/группы и, при работе с данными, переменной. Суффиксы in/out различают источник и назначение копирования. |
| `op`, `datap` | Источник записи: буфер значений или массив буферов. Типизированный вариант задаёт представление исходных элементов в памяти. |
| `startp`, `countp`, `indexp` | Indexp/start выбирает начальные координаты от 0, count — число элементов по каждой оси. Varn использует num пар starts/counts, mget/mput — num переменных из varids. |
| `stridep`, `imapp` | Stride задаёт шаг по координатам файла. Imap задаёт шаг между элементами по осям в памяти, в единицах элементов, а не байтов; массивы относятся к отдельным переменным. |

- [`document\netcdf\ncrecput`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L11757)
- [`document\netcdf\ncvarput`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L11933)
- [`document\netcdf\ncvarput1`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L11949)
- [`document\netcdf\ncvarputg`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L11964)
- [`document\netcdf\ncvarputs`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L11982)

[Все группы операторов](../operators.ru.md) · [Многомерные научные данные](document-netcdf.ru.md)
