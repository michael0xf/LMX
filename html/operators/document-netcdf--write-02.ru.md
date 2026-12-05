# Запись переменных — 2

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

- `document\netcdf\ncmpi_mput_vara_schar_all`
- `document\netcdf\ncmpi_mput_vara_short`
- `document\netcdf\ncmpi_mput_vara_short_all`
- `document\netcdf\ncmpi_mput_vara_text`
- `document\netcdf\ncmpi_mput_vara_text_all`
- `document\netcdf\ncmpi_mput_vara_uchar`
- `document\netcdf\ncmpi_mput_vara_uchar_all`
- `document\netcdf\ncmpi_mput_vara_uint`
- `document\netcdf\ncmpi_mput_vara_uint_all`
- `document\netcdf\ncmpi_mput_vara_ulonglong`
- `document\netcdf\ncmpi_mput_vara_ulonglong_all`
- `document\netcdf\ncmpi_mput_vara_ushort`
- `document\netcdf\ncmpi_mput_vara_ushort_all`
- `document\netcdf\ncmpi_mput_varm`
- `document\netcdf\ncmpi_mput_varm_all`
- `document\netcdf\ncmpi_mput_varm_double`
- `document\netcdf\ncmpi_mput_varm_double_all`
- `document\netcdf\ncmpi_mput_varm_float`
- `document\netcdf\ncmpi_mput_varm_float_all`
- `document\netcdf\ncmpi_mput_varm_int`
- `document\netcdf\ncmpi_mput_varm_int_all`
- `document\netcdf\ncmpi_mput_varm_long`
- `document\netcdf\ncmpi_mput_varm_long_all`
- `document\netcdf\ncmpi_mput_varm_longlong`
- `document\netcdf\ncmpi_mput_varm_longlong_all`
- `document\netcdf\ncmpi_mput_varm_schar`
- `document\netcdf\ncmpi_mput_varm_schar_all`
- `document\netcdf\ncmpi_mput_varm_short`
- `document\netcdf\ncmpi_mput_varm_short_all`
- `document\netcdf\ncmpi_mput_varm_text`
- `document\netcdf\ncmpi_mput_varm_text_all`
- `document\netcdf\ncmpi_mput_varm_uchar`
- `document\netcdf\ncmpi_mput_varm_uchar_all`
- `document\netcdf\ncmpi_mput_varm_uint`
- `document\netcdf\ncmpi_mput_varm_uint_all`
- `document\netcdf\ncmpi_mput_varm_ulonglong`
- `document\netcdf\ncmpi_mput_varm_ulonglong_all`
- `document\netcdf\ncmpi_mput_varm_ushort`
- `document\netcdf\ncmpi_mput_varm_ushort_all`
- `document\netcdf\ncmpi_mput_vars`
- `document\netcdf\ncmpi_mput_vars_all`
- `document\netcdf\ncmpi_mput_vars_double`
- `document\netcdf\ncmpi_mput_vars_double_all`
- `document\netcdf\ncmpi_mput_vars_float`
- `document\netcdf\ncmpi_mput_vars_float_all`
- `document\netcdf\ncmpi_mput_vars_int`
- `document\netcdf\ncmpi_mput_vars_int_all`
- `document\netcdf\ncmpi_mput_vars_long`
- `document\netcdf\ncmpi_mput_vars_long_all`
- `document\netcdf\ncmpi_mput_vars_longlong`
- `document\netcdf\ncmpi_mput_vars_longlong_all`
- `document\netcdf\ncmpi_mput_vars_schar`
- `document\netcdf\ncmpi_mput_vars_schar_all`
- `document\netcdf\ncmpi_mput_vars_short`
- `document\netcdf\ncmpi_mput_vars_short_all`
- `document\netcdf\ncmpi_mput_vars_text`
- `document\netcdf\ncmpi_mput_vars_text_all`
- `document\netcdf\ncmpi_mput_vars_uchar`
- `document\netcdf\ncmpi_mput_vars_uchar_all`
- `document\netcdf\ncmpi_mput_vars_uint`
- `document\netcdf\ncmpi_mput_vars_uint_all`
- `document\netcdf\ncmpi_mput_vars_ulonglong`
- `document\netcdf\ncmpi_mput_vars_ulonglong_all`
- `document\netcdf\ncmpi_mput_vars_ushort`
- `document\netcdf\ncmpi_mput_vars_ushort_all`
- `document\netcdf\ncmpi_put_vard`
- `document\netcdf\ncmpi_put_vard_all`
- `document\netcdf\ncmpi_put_varn`
- `document\netcdf\ncmpi_put_varn_all`
- `document\netcdf\ncmpi_put_varn_double`
- `document\netcdf\ncmpi_put_varn_double_all`
- `document\netcdf\ncmpi_put_varn_float`
- `document\netcdf\ncmpi_put_varn_float_all`
- `document\netcdf\ncmpi_put_varn_int`
- `document\netcdf\ncmpi_put_varn_int_all`
- `document\netcdf\ncmpi_put_varn_long`
- `document\netcdf\ncmpi_put_varn_long_all`
- `document\netcdf\ncmpi_put_varn_longlong`
- `document\netcdf\ncmpi_put_varn_longlong_all`
- `document\netcdf\ncmpi_put_varn_schar`
- `document\netcdf\ncmpi_put_varn_schar_all`
- `document\netcdf\ncmpi_put_varn_short`
- `document\netcdf\ncmpi_put_varn_short_all`
- `document\netcdf\ncmpi_put_varn_text`
- `document\netcdf\ncmpi_put_varn_text_all`
- `document\netcdf\ncmpi_put_varn_uchar`
- `document\netcdf\ncmpi_put_varn_uchar_all`
- `document\netcdf\ncmpi_put_varn_uint`
- `document\netcdf\ncmpi_put_varn_uint_all`
- `document\netcdf\ncmpi_put_varn_ulonglong`
- `document\netcdf\ncmpi_put_varn_ulonglong_all`
- `document\netcdf\ncmpi_put_varn_ushort`
- `document\netcdf\ncmpi_put_varn_ushort_all`

### Один элемент

Индекс содержит по одной координате для каждого измерения переменной.

- `document\netcdf\ncmpi_put_var1`
- `document\netcdf\ncmpi_put_var1_all`
- `document\netcdf\ncmpi_put_var1_double`
- `document\netcdf\ncmpi_put_var1_double_all`
- `document\netcdf\ncmpi_put_var1_float`
- `document\netcdf\ncmpi_put_var1_float_all`
- `document\netcdf\ncmpi_put_var1_int`
- `document\netcdf\ncmpi_put_var1_int_all`
- `document\netcdf\ncmpi_put_var1_long`
- `document\netcdf\ncmpi_put_var1_long_all`
- `document\netcdf\ncmpi_put_var1_longlong`
- `document\netcdf\ncmpi_put_var1_longlong_all`
- `document\netcdf\ncmpi_put_var1_schar`
- `document\netcdf\ncmpi_put_var1_schar_all`
- `document\netcdf\ncmpi_put_var1_short`
- `document\netcdf\ncmpi_put_var1_short_all`
- `document\netcdf\ncmpi_put_var1_text`
- `document\netcdf\ncmpi_put_var1_text_all`
- `document\netcdf\ncmpi_put_var1_uchar`
- `document\netcdf\ncmpi_put_var1_uchar_all`
- `document\netcdf\ncmpi_put_var1_uint`
- `document\netcdf\ncmpi_put_var1_uint_all`
- `document\netcdf\ncmpi_put_var1_ulonglong`
- `document\netcdf\ncmpi_put_var1_ulonglong_all`
- `document\netcdf\ncmpi_put_var1_ushort`
- `document\netcdf\ncmpi_put_var1_ushort_all`

### Прямоугольный блок

start задаёт начало, count — число элементов по каждой оси.

- `document\netcdf\ncmpi_put_vara`
- `document\netcdf\ncmpi_put_vara_all`
- `document\netcdf\ncmpi_put_vara_double`
- `document\netcdf\ncmpi_put_vara_double_all`
- `document\netcdf\ncmpi_put_vara_float`
- `document\netcdf\ncmpi_put_vara_float_all`
- `document\netcdf\ncmpi_put_vara_int`
- `document\netcdf\ncmpi_put_vara_int_all`
- `document\netcdf\ncmpi_put_vara_long`
- `document\netcdf\ncmpi_put_vara_long_all`
- `document\netcdf\ncmpi_put_vara_longlong`
- `document\netcdf\ncmpi_put_vara_longlong_all`
- `document\netcdf\ncmpi_put_vara_schar`
- `document\netcdf\ncmpi_put_vara_schar_all`
- `document\netcdf\ncmpi_put_vara_short`
- `document\netcdf\ncmpi_put_vara_short_all`
- `document\netcdf\ncmpi_put_vara_text`
- `document\netcdf\ncmpi_put_vara_text_all`
- `document\netcdf\ncmpi_put_vara_uchar`
- `document\netcdf\ncmpi_put_vara_uchar_all`
- `document\netcdf\ncmpi_put_vara_uint`
- `document\netcdf\ncmpi_put_vara_uint_all`
- `document\netcdf\ncmpi_put_vara_ulonglong`
- `document\netcdf\ncmpi_put_vara_ulonglong_all`
- `document\netcdf\ncmpi_put_vara_ushort`
- `document\netcdf\ncmpi_put_vara_ushort_all`

### Блок с шагом по координатам

stride выбирает расстояние между соседними элементами по каждой оси файла.

- `document\netcdf\ncmpi_put_vars`
- `document\netcdf\ncmpi_put_vars_all`
- `document\netcdf\ncmpi_put_vars_double`
- `document\netcdf\ncmpi_put_vars_double_all`
- `document\netcdf\ncmpi_put_vars_float`
- `document\netcdf\ncmpi_put_vars_float_all`
- `document\netcdf\ncmpi_put_vars_int`
- `document\netcdf\ncmpi_put_vars_int_all`
- `document\netcdf\ncmpi_put_vars_long`
- `document\netcdf\ncmpi_put_vars_long_all`
- `document\netcdf\ncmpi_put_vars_longlong`
- `document\netcdf\ncmpi_put_vars_longlong_all`
- `document\netcdf\ncmpi_put_vars_schar`
- `document\netcdf\ncmpi_put_vars_schar_all`
- `document\netcdf\ncmpi_put_vars_short`
- `document\netcdf\ncmpi_put_vars_short_all`
- `document\netcdf\ncmpi_put_vars_text`
- `document\netcdf\ncmpi_put_vars_text_all`
- `document\netcdf\ncmpi_put_vars_uchar`
- `document\netcdf\ncmpi_put_vars_uchar_all`
- `document\netcdf\ncmpi_put_vars_uint`
- `document\netcdf\ncmpi_put_vars_uint_all`
- `document\netcdf\ncmpi_put_vars_ulonglong`
- `document\netcdf\ncmpi_put_vars_ulonglong_all`
- `document\netcdf\ncmpi_put_vars_ushort`
- `document\netcdf\ncmpi_put_vars_ushort_all`

### Размещение блока в памяти

imap задаёт расстояния между элементами по осям в памяти, отдельно от шага в файле.

- `document\netcdf\ncmpi_put_varm`
- `document\netcdf\ncmpi_put_varm_all`
- `document\netcdf\ncmpi_put_varm_double`
- `document\netcdf\ncmpi_put_varm_double_all`
- `document\netcdf\ncmpi_put_varm_float`
- `document\netcdf\ncmpi_put_varm_float_all`
- `document\netcdf\ncmpi_put_varm_int`
- `document\netcdf\ncmpi_put_varm_int_all`
- `document\netcdf\ncmpi_put_varm_long`
- `document\netcdf\ncmpi_put_varm_long_all`
- `document\netcdf\ncmpi_put_varm_longlong`
- `document\netcdf\ncmpi_put_varm_longlong_all`
- `document\netcdf\ncmpi_put_varm_schar`
- `document\netcdf\ncmpi_put_varm_schar_all`
- `document\netcdf\ncmpi_put_varm_short`
- `document\netcdf\ncmpi_put_varm_short_all`
- `document\netcdf\ncmpi_put_varm_text`
- `document\netcdf\ncmpi_put_varm_text_all`
- `document\netcdf\ncmpi_put_varm_uchar`
- `document\netcdf\ncmpi_put_varm_uchar_all`
- `document\netcdf\ncmpi_put_varm_uint`
- `document\netcdf\ncmpi_put_varm_uint_all`
- `document\netcdf\ncmpi_put_varm_ulonglong`
- `document\netcdf\ncmpi_put_varm_ulonglong_all`
- `document\netcdf\ncmpi_put_varm_ushort`
- `document\netcdf\ncmpi_put_varm_ushort_all`

### Вся переменная

Варианты с _all в PnetCDF являются коллективными; iget/iput возвращают запрос для последующего завершения.

- `document\netcdf\ncmpi_put_var`
- `document\netcdf\ncmpi_put_var_all`
- `document\netcdf\ncmpi_put_var_double`
- `document\netcdf\ncmpi_put_var_double_all`
- `document\netcdf\ncmpi_put_var_float`
- `document\netcdf\ncmpi_put_var_float_all`
- `document\netcdf\ncmpi_put_var_int`
- `document\netcdf\ncmpi_put_var_int_all`
- `document\netcdf\ncmpi_put_var_long`
- `document\netcdf\ncmpi_put_var_long_all`
- `document\netcdf\ncmpi_put_var_longlong`
- `document\netcdf\ncmpi_put_var_longlong_all`
- `document\netcdf\ncmpi_put_var_schar`
- `document\netcdf\ncmpi_put_var_schar_all`
- `document\netcdf\ncmpi_put_var_short`
- `document\netcdf\ncmpi_put_var_short_all`
- `document\netcdf\ncmpi_put_var_text`
- `document\netcdf\ncmpi_put_var_text_all`
- `document\netcdf\ncmpi_put_var_uchar`
- `document\netcdf\ncmpi_put_var_uchar_all`
- `document\netcdf\ncmpi_put_var_uint`
- `document\netcdf\ncmpi_put_var_uint_all`
- `document\netcdf\ncmpi_put_var_ulonglong`
- `document\netcdf\ncmpi_put_var_ulonglong_all`
- `document\netcdf\ncmpi_put_var_ushort`
- `document\netcdf\ncmpi_put_var_ushort_all`

### Переменная длина, cache и интерфейсы форматов

- `document\netcdf\ncrecput`
- `document\netcdf\ncvarput`
- `document\netcdf\ncvarput1`
- `document\netcdf\ncvarputg`
- `document\netcdf\ncvarputs`

[Все группы операторов](../operators.ru.md) · [Многомерные научные данные](document-netcdf.ru.md)
