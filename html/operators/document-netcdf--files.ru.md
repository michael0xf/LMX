# Открытие, создание и завершение

Открытие, создание и завершение — библиотеки netCDF и PnetCDF.

[Все группы операторов](../operators.ru.md) · [Многомерные научные данные](document-netcdf.ru.md)

Группа: `document\netcdf`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| netCDF | [Справка](../../docs/core_catalog/bindings/scientific_formats_netcdf.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3) | Чтение и запись научных массивов, размерностей, переменных и метаданных. |
| PnetCDF | [Справка](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3) | Параллельный NetCDF предоставляет метаданные научных массивов и ввод-вывод через файловые дескрипторы с поддержкой MPI. |

<a id="purpose-files"></a>
## Открытие, создание и завершение

Создание задаёт формат и режим файла. В режиме описания объявляют измерения, типы и переменные, после чего передают данные; sync сохраняет изменения, close завершает работу с дескриптором.

### Открытие, создание и закрытие

- `document\netcdf\NC_RO_create`
- `document\netcdf\cdl_hdr_close`
- `document\netcdf\cdl_hdr_open`
- `document\netcdf\nc__create`
- `document\netcdf\nc__create_mp`
- `document\netcdf\nc__open`
- `document\netcdf\nc__open_mp`
- `document\netcdf\nc_abort`
- `document\netcdf\nc_close`
- `document\netcdf\nc_create`
- `document\netcdf\nc_create_mem`
- `document\netcdf\nc_delete`
- `document\netcdf\nc_delete_mp`
- `document\netcdf\nc_open`
- `document\netcdf\nc_open_mem`
- `document\netcdf\ncabort`
- `document\netcdf\ncclose`
- `document\netcdf\nccreate`
- `document\netcdf\ncopen`

### Режим описания, заполнение и сохранение

- `document\netcdf\NC_RO__enddef`
- `document\netcdf\NC_RO_redef`
- `document\netcdf\NC_RO_set_fill`
- `document\netcdf\NC_RO_sync`
- `document\netcdf\nc__enddef`
- `document\netcdf\nc_enddef`
- `document\netcdf\nc_redef`
- `document\netcdf\nc_set_fill`
- `document\netcdf\nc_sync`
- `document\netcdf\ncendef`
- `document\netcdf\ncredef`
- `document\netcdf\ncsetfill`
- `document\netcdf\ncsync`

### Сведения о файле и переменных

- `document\netcdf\NC_NOTNC4_inq_ncid`
- `document\netcdf\cdl_hdr_inq_format`
- `document\netcdf\cdl_hdr_inq_nattrs`
- `document\netcdf\cdl_hdr_inq_ndims`
- `document\netcdf\cdl_hdr_inq_nvars`
- `document\netcdf\nc_inq`
- `document\netcdf\nc_inq_format`
- `document\netcdf\nc_inq_format_extended`
- `document\netcdf\nc_inq_libvers`
- `document\netcdf\nc_inq_natts`
- `document\netcdf\nc_inq_ncid`
- `document\netcdf\nc_inq_ndims`
- `document\netcdf\nc_inq_nvars`
- `document\netcdf\nc_inq_user_format`
- `document\netcdf\ncinquire`
- `document\netcdf\ncrecinq`
- `document\netcdf\ncvarinq`

### Инициализация, параметры и диагностика

- `document\netcdf\nc_def_user_format`
- `document\netcdf\nc_finalize`
- `document\netcdf\nc_initialize`
- `document\netcdf\nc_rc_get`
- `document\netcdf\nc_rc_set`
- `document\netcdf\nc_set_default_format`
- `document\netcdf\nc_set_log_level`
- `document\netcdf\nc_strerror`
- `document\netcdf\util_initialize`

[Все группы операторов](../operators.ru.md) · [Многомерные научные данные](document-netcdf.ru.md)
