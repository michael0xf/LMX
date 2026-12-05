# Запись переменных — 1

Запись переменных — библиотеки netCDF и PnetCDF.

[Все группы операторов](../operators.ru.md) · [Многомерные научные данные](document-netcdf.ru.md)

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

- `document\netcdf\ncmpi_bput_varn`
- `document\netcdf\ncmpi_bput_varn_double`
- `document\netcdf\ncmpi_bput_varn_float`
- `document\netcdf\ncmpi_bput_varn_int`
- `document\netcdf\ncmpi_bput_varn_long`
- `document\netcdf\ncmpi_bput_varn_longlong`
- `document\netcdf\ncmpi_bput_varn_schar`
- `document\netcdf\ncmpi_bput_varn_short`
- `document\netcdf\ncmpi_bput_varn_text`
- `document\netcdf\ncmpi_bput_varn_uchar`
- `document\netcdf\ncmpi_bput_varn_uint`
- `document\netcdf\ncmpi_bput_varn_ulonglong`
- `document\netcdf\ncmpi_bput_varn_ushort`
- `document\netcdf\ncmpi_iput_varn`
- `document\netcdf\ncmpi_iput_varn_double`
- `document\netcdf\ncmpi_iput_varn_float`
- `document\netcdf\ncmpi_iput_varn_int`
- `document\netcdf\ncmpi_iput_varn_long`
- `document\netcdf\ncmpi_iput_varn_longlong`
- `document\netcdf\ncmpi_iput_varn_schar`
- `document\netcdf\ncmpi_iput_varn_short`
- `document\netcdf\ncmpi_iput_varn_text`
- `document\netcdf\ncmpi_iput_varn_uchar`
- `document\netcdf\ncmpi_iput_varn_uint`
- `document\netcdf\ncmpi_iput_varn_ulonglong`
- `document\netcdf\ncmpi_iput_varn_ushort`
- `document\netcdf\ncmpi_mput_var`
- `document\netcdf\ncmpi_mput_var1`
- `document\netcdf\ncmpi_mput_var1_all`
- `document\netcdf\ncmpi_mput_var1_double`
- `document\netcdf\ncmpi_mput_var1_double_all`
- `document\netcdf\ncmpi_mput_var1_float`
- `document\netcdf\ncmpi_mput_var1_float_all`
- `document\netcdf\ncmpi_mput_var1_int`
- `document\netcdf\ncmpi_mput_var1_int_all`
- `document\netcdf\ncmpi_mput_var1_long`
- `document\netcdf\ncmpi_mput_var1_long_all`
- `document\netcdf\ncmpi_mput_var1_longlong`
- `document\netcdf\ncmpi_mput_var1_longlong_all`
- `document\netcdf\ncmpi_mput_var1_schar`
- `document\netcdf\ncmpi_mput_var1_schar_all`
- `document\netcdf\ncmpi_mput_var1_short`
- `document\netcdf\ncmpi_mput_var1_short_all`
- `document\netcdf\ncmpi_mput_var1_text`
- `document\netcdf\ncmpi_mput_var1_text_all`
- `document\netcdf\ncmpi_mput_var1_uchar`
- `document\netcdf\ncmpi_mput_var1_uchar_all`
- `document\netcdf\ncmpi_mput_var1_uint`
- `document\netcdf\ncmpi_mput_var1_uint_all`
- `document\netcdf\ncmpi_mput_var1_ulonglong`
- `document\netcdf\ncmpi_mput_var1_ulonglong_all`
- `document\netcdf\ncmpi_mput_var1_ushort`
- `document\netcdf\ncmpi_mput_var1_ushort_all`
- `document\netcdf\ncmpi_mput_var_all`
- `document\netcdf\ncmpi_mput_var_double`
- `document\netcdf\ncmpi_mput_var_double_all`
- `document\netcdf\ncmpi_mput_var_float`
- `document\netcdf\ncmpi_mput_var_float_all`
- `document\netcdf\ncmpi_mput_var_int`
- `document\netcdf\ncmpi_mput_var_int_all`
- `document\netcdf\ncmpi_mput_var_long`
- `document\netcdf\ncmpi_mput_var_long_all`
- `document\netcdf\ncmpi_mput_var_longlong`
- `document\netcdf\ncmpi_mput_var_longlong_all`
- `document\netcdf\ncmpi_mput_var_schar`
- `document\netcdf\ncmpi_mput_var_schar_all`
- `document\netcdf\ncmpi_mput_var_short`
- `document\netcdf\ncmpi_mput_var_short_all`
- `document\netcdf\ncmpi_mput_var_text`
- `document\netcdf\ncmpi_mput_var_text_all`
- `document\netcdf\ncmpi_mput_var_uchar`
- `document\netcdf\ncmpi_mput_var_uchar_all`
- `document\netcdf\ncmpi_mput_var_uint`
- `document\netcdf\ncmpi_mput_var_uint_all`
- `document\netcdf\ncmpi_mput_var_ulonglong`
- `document\netcdf\ncmpi_mput_var_ulonglong_all`
- `document\netcdf\ncmpi_mput_var_ushort`
- `document\netcdf\ncmpi_mput_var_ushort_all`
- `document\netcdf\ncmpi_mput_vara`
- `document\netcdf\ncmpi_mput_vara_all`
- `document\netcdf\ncmpi_mput_vara_double`
- `document\netcdf\ncmpi_mput_vara_double_all`
- `document\netcdf\ncmpi_mput_vara_float`
- `document\netcdf\ncmpi_mput_vara_float_all`
- `document\netcdf\ncmpi_mput_vara_int`
- `document\netcdf\ncmpi_mput_vara_int_all`
- `document\netcdf\ncmpi_mput_vara_long`
- `document\netcdf\ncmpi_mput_vara_long_all`
- `document\netcdf\ncmpi_mput_vara_longlong`
- `document\netcdf\ncmpi_mput_vara_longlong_all`
- `document\netcdf\ncmpi_mput_vara_schar`

### Один элемент

Индекс содержит по одной координате для каждого измерения переменной.

- `document\netcdf\nc_put_var1`
- `document\netcdf\nc_put_var1_double`
- `document\netcdf\nc_put_var1_float`
- `document\netcdf\nc_put_var1_int`
- `document\netcdf\nc_put_var1_long`
- `document\netcdf\nc_put_var1_longlong`
- `document\netcdf\nc_put_var1_schar`
- `document\netcdf\nc_put_var1_short`
- `document\netcdf\nc_put_var1_string`
- `document\netcdf\nc_put_var1_text`
- `document\netcdf\nc_put_var1_ubyte`
- `document\netcdf\nc_put_var1_uchar`
- `document\netcdf\nc_put_var1_uint`
- `document\netcdf\nc_put_var1_ulonglong`
- `document\netcdf\nc_put_var1_ushort`
- `document\netcdf\ncmpi_bput_var1`
- `document\netcdf\ncmpi_bput_var1_double`
- `document\netcdf\ncmpi_bput_var1_float`
- `document\netcdf\ncmpi_bput_var1_int`
- `document\netcdf\ncmpi_bput_var1_long`
- `document\netcdf\ncmpi_bput_var1_longlong`
- `document\netcdf\ncmpi_bput_var1_schar`
- `document\netcdf\ncmpi_bput_var1_short`
- `document\netcdf\ncmpi_bput_var1_text`
- `document\netcdf\ncmpi_bput_var1_uchar`
- `document\netcdf\ncmpi_bput_var1_uint`
- `document\netcdf\ncmpi_bput_var1_ulonglong`
- `document\netcdf\ncmpi_bput_var1_ushort`
- `document\netcdf\ncmpi_iput_var1`
- `document\netcdf\ncmpi_iput_var1_double`
- `document\netcdf\ncmpi_iput_var1_float`
- `document\netcdf\ncmpi_iput_var1_int`
- `document\netcdf\ncmpi_iput_var1_long`
- `document\netcdf\ncmpi_iput_var1_longlong`
- `document\netcdf\ncmpi_iput_var1_schar`
- `document\netcdf\ncmpi_iput_var1_short`
- `document\netcdf\ncmpi_iput_var1_text`
- `document\netcdf\ncmpi_iput_var1_uchar`
- `document\netcdf\ncmpi_iput_var1_uint`
- `document\netcdf\ncmpi_iput_var1_ulonglong`
- `document\netcdf\ncmpi_iput_var1_ushort`

### Прямоугольный блок

start задаёт начало, count — число элементов по каждой оси.

- `document\netcdf\NC_RO_put_vara`
- `document\netcdf\nc_put_vara`
- `document\netcdf\nc_put_vara_double`
- `document\netcdf\nc_put_vara_float`
- `document\netcdf\nc_put_vara_int`
- `document\netcdf\nc_put_vara_long`
- `document\netcdf\nc_put_vara_longlong`
- `document\netcdf\nc_put_vara_schar`
- `document\netcdf\nc_put_vara_short`
- `document\netcdf\nc_put_vara_string`
- `document\netcdf\nc_put_vara_text`
- `document\netcdf\nc_put_vara_ubyte`
- `document\netcdf\nc_put_vara_uchar`
- `document\netcdf\nc_put_vara_uint`
- `document\netcdf\nc_put_vara_ulonglong`
- `document\netcdf\nc_put_vara_ushort`
- `document\netcdf\ncmpi_bput_vara`
- `document\netcdf\ncmpi_bput_vara_double`
- `document\netcdf\ncmpi_bput_vara_float`
- `document\netcdf\ncmpi_bput_vara_int`
- `document\netcdf\ncmpi_bput_vara_long`
- `document\netcdf\ncmpi_bput_vara_longlong`
- `document\netcdf\ncmpi_bput_vara_schar`
- `document\netcdf\ncmpi_bput_vara_short`
- `document\netcdf\ncmpi_bput_vara_text`
- `document\netcdf\ncmpi_bput_vara_uchar`
- `document\netcdf\ncmpi_bput_vara_uint`
- `document\netcdf\ncmpi_bput_vara_ulonglong`
- `document\netcdf\ncmpi_bput_vara_ushort`
- `document\netcdf\ncmpi_iput_vara`
- `document\netcdf\ncmpi_iput_vara_double`
- `document\netcdf\ncmpi_iput_vara_float`
- `document\netcdf\ncmpi_iput_vara_int`
- `document\netcdf\ncmpi_iput_vara_long`
- `document\netcdf\ncmpi_iput_vara_longlong`
- `document\netcdf\ncmpi_iput_vara_schar`
- `document\netcdf\ncmpi_iput_vara_short`
- `document\netcdf\ncmpi_iput_vara_text`
- `document\netcdf\ncmpi_iput_vara_uchar`
- `document\netcdf\ncmpi_iput_vara_uint`
- `document\netcdf\ncmpi_iput_vara_ulonglong`
- `document\netcdf\ncmpi_iput_vara_ushort`

### Блок с шагом по координатам

stride выбирает расстояние между соседними элементами по каждой оси файла.

- `document\netcdf\nc_put_vars`
- `document\netcdf\nc_put_vars_double`
- `document\netcdf\nc_put_vars_float`
- `document\netcdf\nc_put_vars_int`
- `document\netcdf\nc_put_vars_long`
- `document\netcdf\nc_put_vars_longlong`
- `document\netcdf\nc_put_vars_schar`
- `document\netcdf\nc_put_vars_short`
- `document\netcdf\nc_put_vars_string`
- `document\netcdf\nc_put_vars_text`
- `document\netcdf\nc_put_vars_ubyte`
- `document\netcdf\nc_put_vars_uchar`
- `document\netcdf\nc_put_vars_uint`
- `document\netcdf\nc_put_vars_ulonglong`
- `document\netcdf\nc_put_vars_ushort`
- `document\netcdf\ncmpi_bput_vars`
- `document\netcdf\ncmpi_bput_vars_double`
- `document\netcdf\ncmpi_bput_vars_float`
- `document\netcdf\ncmpi_bput_vars_int`
- `document\netcdf\ncmpi_bput_vars_long`
- `document\netcdf\ncmpi_bput_vars_longlong`
- `document\netcdf\ncmpi_bput_vars_schar`
- `document\netcdf\ncmpi_bput_vars_short`
- `document\netcdf\ncmpi_bput_vars_text`
- `document\netcdf\ncmpi_bput_vars_uchar`
- `document\netcdf\ncmpi_bput_vars_uint`
- `document\netcdf\ncmpi_bput_vars_ulonglong`
- `document\netcdf\ncmpi_bput_vars_ushort`
- `document\netcdf\ncmpi_iput_vars`
- `document\netcdf\ncmpi_iput_vars_double`
- `document\netcdf\ncmpi_iput_vars_float`
- `document\netcdf\ncmpi_iput_vars_int`
- `document\netcdf\ncmpi_iput_vars_long`
- `document\netcdf\ncmpi_iput_vars_longlong`
- `document\netcdf\ncmpi_iput_vars_schar`
- `document\netcdf\ncmpi_iput_vars_short`
- `document\netcdf\ncmpi_iput_vars_text`
- `document\netcdf\ncmpi_iput_vars_uchar`
- `document\netcdf\ncmpi_iput_vars_uint`
- `document\netcdf\ncmpi_iput_vars_ulonglong`
- `document\netcdf\ncmpi_iput_vars_ushort`

### Размещение блока в памяти

imap задаёт расстояния между элементами по осям в памяти, отдельно от шага в файле.

- `document\netcdf\NC_NOTNC3_put_varm`
- `document\netcdf\nc_put_varm`
- `document\netcdf\nc_put_varm_double`
- `document\netcdf\nc_put_varm_float`
- `document\netcdf\nc_put_varm_int`
- `document\netcdf\nc_put_varm_long`
- `document\netcdf\nc_put_varm_longlong`
- `document\netcdf\nc_put_varm_schar`
- `document\netcdf\nc_put_varm_short`
- `document\netcdf\nc_put_varm_string`
- `document\netcdf\nc_put_varm_text`
- `document\netcdf\nc_put_varm_ubyte`
- `document\netcdf\nc_put_varm_uchar`
- `document\netcdf\nc_put_varm_uint`
- `document\netcdf\nc_put_varm_ulonglong`
- `document\netcdf\nc_put_varm_ushort`
- `document\netcdf\ncmpi_bput_varm`
- `document\netcdf\ncmpi_bput_varm_double`
- `document\netcdf\ncmpi_bput_varm_float`
- `document\netcdf\ncmpi_bput_varm_int`
- `document\netcdf\ncmpi_bput_varm_long`
- `document\netcdf\ncmpi_bput_varm_longlong`
- `document\netcdf\ncmpi_bput_varm_schar`
- `document\netcdf\ncmpi_bput_varm_short`
- `document\netcdf\ncmpi_bput_varm_text`
- `document\netcdf\ncmpi_bput_varm_uchar`
- `document\netcdf\ncmpi_bput_varm_uint`
- `document\netcdf\ncmpi_bput_varm_ulonglong`
- `document\netcdf\ncmpi_bput_varm_ushort`
- `document\netcdf\ncmpi_iput_varm`
- `document\netcdf\ncmpi_iput_varm_double`
- `document\netcdf\ncmpi_iput_varm_float`
- `document\netcdf\ncmpi_iput_varm_int`
- `document\netcdf\ncmpi_iput_varm_long`
- `document\netcdf\ncmpi_iput_varm_longlong`
- `document\netcdf\ncmpi_iput_varm_schar`
- `document\netcdf\ncmpi_iput_varm_short`
- `document\netcdf\ncmpi_iput_varm_text`
- `document\netcdf\ncmpi_iput_varm_uchar`
- `document\netcdf\ncmpi_iput_varm_uint`
- `document\netcdf\ncmpi_iput_varm_ulonglong`
- `document\netcdf\ncmpi_iput_varm_ushort`

### Вся переменная

Варианты с _all в PnetCDF являются коллективными; iget/iput возвращают запрос для последующего завершения.

- `document\netcdf\nc_put_var`
- `document\netcdf\nc_put_var_double`
- `document\netcdf\nc_put_var_float`
- `document\netcdf\nc_put_var_int`
- `document\netcdf\nc_put_var_long`
- `document\netcdf\nc_put_var_longlong`
- `document\netcdf\nc_put_var_schar`
- `document\netcdf\nc_put_var_short`
- `document\netcdf\nc_put_var_string`
- `document\netcdf\nc_put_var_text`
- `document\netcdf\nc_put_var_ubyte`
- `document\netcdf\nc_put_var_uchar`
- `document\netcdf\nc_put_var_uint`
- `document\netcdf\nc_put_var_ulonglong`
- `document\netcdf\nc_put_var_ushort`
- `document\netcdf\ncmpi_bput_var`
- `document\netcdf\ncmpi_bput_var_double`
- `document\netcdf\ncmpi_bput_var_float`
- `document\netcdf\ncmpi_bput_var_int`
- `document\netcdf\ncmpi_bput_var_long`
- `document\netcdf\ncmpi_bput_var_longlong`
- `document\netcdf\ncmpi_bput_var_schar`
- `document\netcdf\ncmpi_bput_var_short`
- `document\netcdf\ncmpi_bput_var_text`
- `document\netcdf\ncmpi_bput_var_uchar`
- `document\netcdf\ncmpi_bput_var_uint`
- `document\netcdf\ncmpi_bput_var_ulonglong`
- `document\netcdf\ncmpi_bput_var_ushort`
- `document\netcdf\ncmpi_iput_var`
- `document\netcdf\ncmpi_iput_var_double`
- `document\netcdf\ncmpi_iput_var_float`
- `document\netcdf\ncmpi_iput_var_int`
- `document\netcdf\ncmpi_iput_var_long`
- `document\netcdf\ncmpi_iput_var_longlong`
- `document\netcdf\ncmpi_iput_var_schar`
- `document\netcdf\ncmpi_iput_var_short`
- `document\netcdf\ncmpi_iput_var_text`
- `document\netcdf\ncmpi_iput_var_uchar`
- `document\netcdf\ncmpi_iput_var_uint`
- `document\netcdf\ncmpi_iput_var_ulonglong`
- `document\netcdf\ncmpi_iput_var_ushort`

### Переменная длина, cache и интерфейсы форматов

- `document\netcdf\NC_NOTNC4_put_vlen_element`
- `document\netcdf\nc_put_vlen_element`

[Все группы операторов](../operators.ru.md) · [Многомерные научные данные](document-netcdf.ru.md)
