# Типы и составные значения

Типы и составные значения — библиотека netCDF.

[Все группы операторов](../operators.ru.md) · [Многомерные научные данные](document-netcdf.ru.md)

Группа: `document\netcdf`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| netCDF | [Справка](../../docs/core_catalog/bindings/scientific_formats_netcdf.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3) | Чтение и запись научных массивов, размерностей, переменных и метаданных. |

<a id="purpose-types"></a>
## Типы и составные значения

Пользовательские типы описывают compound, enum, opaque и значения переменной длины. Тип задают до объявления использующих его переменных; запросы возвращают размер и состав описания.

### Составные типы и поля

- `document\netcdf\NC_NOTNC4_def_compound`
- `document\netcdf\NC_NOTNC4_inq_compound_field`
- `document\netcdf\NC_NOTNC4_inq_compound_fieldindex`
- `document\netcdf\NC_NOTNC4_insert_array_compound`
- `document\netcdf\NC_NOTNC4_insert_compound`
- `document\netcdf\nc_def_compound`
- `document\netcdf\nc_inq_compound`
- `document\netcdf\nc_inq_compound_field`
- `document\netcdf\nc_inq_compound_fielddim_sizes`
- `document\netcdf\nc_inq_compound_fieldindex`
- `document\netcdf\nc_inq_compound_fieldname`
- `document\netcdf\nc_inq_compound_fieldndims`
- `document\netcdf\nc_inq_compound_fieldoffset`
- `document\netcdf\nc_inq_compound_fieldtype`
- `document\netcdf\nc_inq_compound_name`
- `document\netcdf\nc_inq_compound_nfields`
- `document\netcdf\nc_inq_compound_size`
- `document\netcdf\nc_insert_array_compound`
- `document\netcdf\nc_insert_compound`
- `document\netcdf\ncaux_abort_compound`
- `document\netcdf\ncaux_begin_compound`
- `document\netcdf\ncaux_end_compound`

### Перечисления

- `document\netcdf\NC_NOTNC4_def_enum`
- `document\netcdf\NC_NOTNC4_inq_enum_ident`
- `document\netcdf\NC_NOTNC4_inq_enum_member`
- `document\netcdf\NC_NOTNC4_insert_enum`
- `document\netcdf\nc_def_enum`
- `document\netcdf\nc_inq_enum`
- `document\netcdf\nc_inq_enum_ident`
- `document\netcdf\nc_inq_enum_member`
- `document\netcdf\nc_insert_enum`

### Переменная длина и opaque-значения

- `document\netcdf\NC_NOTNC4_def_opaque`
- `document\netcdf\NC_NOTNC4_def_vlen`
- `document\netcdf\nc_def_opaque`
- `document\netcdf\nc_def_vlen`
- `document\netcdf\nc_free_vlen`
- `document\netcdf\nc_free_vlens`
- `document\netcdf\nc_inq_opaque`
- `document\netcdf\nc_inq_vlen`

### Копирование и освобождение значений

- `document\netcdf\nc_copy_data` — Скопировать вектор значений произвольного типа.
- `document\netcdf\nc_copy_data_all`
- `document\netcdf\nc_free_string`
- `document\netcdf\nc_reclaim_data`
- `document\netcdf\nc_reclaim_data_all`
- `document\netcdf\ncaux_copy_data`
- `document\netcdf\ncaux_copy_data_all`
- `document\netcdf\ncaux_reclaim_data`
- `document\netcdf\ncaux_reclaim_data_all`

### Поиск, размеры и выравнивание типа

- `document\netcdf\NC_NOTNC4_inq_typeid`
- `document\netcdf\NC_NOTNC4_inq_typeids`
- `document\netcdf\NC_NOTNC4_inq_user_type`
- `document\netcdf\nc_inq_type`
- `document\netcdf\nc_inq_typeid`
- `document\netcdf\nc_inq_typeids`
- `document\netcdf\nc_inq_user_type`
- `document\netcdf\ncaux_inq_any_type`
- `document\netcdf\ncaux_type_alignment`
- `document\netcdf\nctypelen`

[Все группы операторов](../operators.ru.md) · [Многомерные научные данные](document-netcdf.ru.md)
