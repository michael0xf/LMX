# Параллельные операции и запросы

Параллельные операции и запросы — библиотеки netCDF и PnetCDF.

[Все группы операторов](../operators.ru.md) · [Многомерные научные данные](document-netcdf.ru.md)

Группа: `document\netcdf`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| netCDF | [Справка](../../docs/core_catalog/bindings/scientific_formats_netcdf.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3) | Чтение и запись научных массивов, размерностей, переменных и метаданных. |
| PnetCDF | [Справка](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3) | Параллельный NetCDF предоставляет метаданные научных массивов и ввод-вывод через файловые дескрипторы с поддержкой MPI. |

<a id="purpose-parallel"></a>
## Параллельные операции и запросы

PnetCDF связывает файл с MPI-коммуникатором. Коллективные операции координируют участников; неблокирующие запросы завершаются через wait или wait_all, а буферы сохраняют до предусмотренной точки завершения.

### Файлы и режимы параллельного доступа

- `document\netcdf\nc_create_par`
- `document\netcdf\nc_create_par_fortran`
- `document\netcdf\nc_open_par`
- `document\netcdf\nc_open_par_fortran`
- `document\netcdf\ncmpi__enddef`
- `document\netcdf\ncmpi_abort`
- `document\netcdf\ncmpi_begin_indep_data`
- `document\netcdf\ncmpi_close`
- `document\netcdf\ncmpi_create`
- `document\netcdf\ncmpi_delete`
- `document\netcdf\ncmpi_end_indep_data`
- `document\netcdf\ncmpi_enddef`
- `document\netcdf\ncmpi_flush`
- `document\netcdf\ncmpi_inq_files_opened`
- `document\netcdf\ncmpi_open`
- `document\netcdf\ncmpi_redef`
- `document\netcdf\ncmpi_set_fill`
- `document\netcdf\ncmpi_sync`
- `document\netcdf\ncmpi_sync_numrecs`

### Запросы и буфер неблокирующей передачи

- `document\netcdf\ncmpi_buffer_detach`
- `document\netcdf\ncmpi_cancel`
- `document\netcdf\ncmpi_inq_buffer_size`
- `document\netcdf\ncmpi_inq_buffer_usage`
- `document\netcdf\ncmpi_inq_nreqs`
- `document\netcdf\ncmpi_wait`
- `document\netcdf\ncmpi_wait_all`

### Описания фильтров и происхождения данных

- `document\netcdf\ncaux_h5filterspec_parse`
- `document\netcdf\ncaux_h5filterspec_parse_parameter`
- `document\netcdf\ncaux_h5filterspec_parselist`
- `document\netcdf\ncaux_parse_provenance` — Разобрать атрибут _NCProperties.

### Сведения, размеры и диагностика

- `document\netcdf\ncmpi_get_file_info`
- `document\netcdf\ncmpi_inq`
- `document\netcdf\ncmpi_inq_default_format`
- `document\netcdf\ncmpi_inq_file_format`
- `document\netcdf\ncmpi_inq_file_info`
- `document\netcdf\ncmpi_inq_format`
- `document\netcdf\ncmpi_inq_get_size`
- `document\netcdf\ncmpi_inq_header_extent`
- `document\netcdf\ncmpi_inq_header_size`
- `document\netcdf\ncmpi_inq_libvers`
- `document\netcdf\ncmpi_inq_malloc_list`
- `document\netcdf\ncmpi_inq_malloc_max_size`
- `document\netcdf\ncmpi_inq_malloc_size`
- `document\netcdf\ncmpi_inq_natts`
- `document\netcdf\ncmpi_inq_ndims`
- `document\netcdf\ncmpi_inq_nvars`
- `document\netcdf\ncmpi_inq_put_size`
- `document\netcdf\ncmpi_inq_recsize`
- `document\netcdf\ncmpi_inq_striping`
- `document\netcdf\ncmpi_inq_version`
- `document\netcdf\ncmpi_set_default_format`
- `document\netcdf\ncmpi_strerrno`
- `document\netcdf\ncmpi_strerror`

[Все группы операторов](../operators.ru.md) · [Многомерные научные данные](document-netcdf.ru.md)
