# Параллельные операции и запросы

Параллельные операции и запросы — библиотеки netCDF и PnetCDF.

[Все группы операторов](../operators.ru.md) · [Многомерные научные данные](document-netcdf.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\netcdf`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| netCDF | [Справка](../../docs/core_catalog/bindings/scientific_formats_netcdf.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3) | Чтение и запись научных массивов, размерностей, переменных и метаданных. |
| PnetCDF | [Справка](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3) | Параллельный NetCDF предоставляет метаданные научных массивов и ввод-вывод через файловые дескрипторы с поддержкой MPI. |

<a id="purpose-parallel"></a>
## Параллельные операции и запросы

PnetCDF связывает файл с MPI-коммуникатором. Коллективные операции координируют участников; неблокирующие запросы завершаются через wait или wait_all, а буферы сохраняют до предусмотренной точки завершения.

### Файлы и режимы параллельного доступа

| Аргументы | Назначение и использование |
| --- | --- |
| `ncid` | Идентификатор файла/группы и, при работе с данными, переменной. Суффиксы in/out различают источник и назначение копирования. |
| `path`, `filename` | Имя объекта/атрибута или путь к файлу. При inq имя используется для поиска либо заполняется результатом, как указано в сигнатуре метода. |
| `info`, `ncidp`, `comm`, `cmode`, `mode`, `omode` | Режим создания/открытия и место для идентификатора файла; память с размером задаёт источник in-memory. Параллельное открытие получает MPI comm и info. |
| `fillmode`, `old_modep`, `h_minfree`, `v_align`, `v_minfree`, `r_align` | Режим заполнения и его прежнее значение; параметры enddef резервируют место заголовка/данных и выравнивают размещение переменных и записей. |

- [`document\netcdf\nc_create_par`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L6024)
- [`document\netcdf\nc_create_par_fortran`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L6040)
- [`document\netcdf\nc_open_par`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L9123)
- [`document\netcdf\nc_open_par_fortran`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L9139)
- [`document\netcdf\ncmpi__enddef`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L8453)
- [`document\netcdf\ncmpi_abort`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L8469)
- [`document\netcdf\ncmpi_begin_indep_data`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L8481)
- [`document\netcdf\ncmpi_close`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L9884)
- [`document\netcdf\ncmpi_create`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L9912)
- [`document\netcdf\ncmpi_delete`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L9989)
- [`document\netcdf\ncmpi_end_indep_data`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L10002)
- [`document\netcdf\ncmpi_enddef`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L10014)
- [`document\netcdf\ncmpi_flush`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L10040)
- [`document\netcdf\ncmpi_inq_files_opened`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L14419)
- [`document\netcdf\ncmpi_open`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L20630)
- [`document\netcdf\ncmpi_redef`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L23463)
- [`document\netcdf\ncmpi_set_fill`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L23531)
- [`document\netcdf\ncmpi_sync`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L23569)
- [`document\netcdf\ncmpi_sync_numrecs`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L23581)

### Запросы и буфер неблокирующей передачи

| Аргументы | Назначение и использование |
| --- | --- |
| `ncid` | Идентификатор файла/группы и, при работе с данными, переменной. Суффиксы in/out различают источник и назначение копирования. |
| `array_of_requests`, `array_of_statuses`, `count`, `reqs`, `statuses`, `num`, `buf_size`, `usage` | Массивы запросов и результатов с их числом. Wait/cancel обрабатывает каждый запрос; буферные запросы возвращают размер, занятый объём или число ожидающих операций. |

- [`document\netcdf\ncmpi_buffer_detach`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L9857)
- [`document\netcdf\ncmpi_cancel`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L9869)
- [`document\netcdf\ncmpi_inq_buffer_size`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L14298)
- [`document\netcdf\ncmpi_inq_buffer_usage`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L14311)
- [`document\netcdf\ncmpi_inq_nreqs`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L14556)
- [`document\netcdf\ncmpi_wait`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L23593)
- [`document\netcdf\ncmpi_wait_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L23608)

### Описания фильтров и происхождения данных

| Аргументы | Назначение и использование |
| --- | --- |
| `txt`, `txt0`, `idp`, `nparamsp`, `paramsp`, `nuiparamsp`, `uiparams`, `formatp` | Текст описания фильтра или provenance и места для разобранных ID, параметров либо пар key/value. Счётчики возвращаются отдельно от массивов. |

- [`document\netcdf\ncaux_h5filterspec_parse`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L11202)
- [`document\netcdf\ncaux_h5filterspec_parse_parameter`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L11217)
- [`document\netcdf\ncaux_h5filterspec_parselist`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L11231)
- [`document\netcdf\ncaux_parse_provenance`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L11264) — Разобрать атрибут _NCProperties.

### Сведения, размеры и диагностика

| Аргументы | Назначение и использование |
| --- | --- |
| `ncid` | Идентификатор файла/группы и, при работе с данными, переменной. Суффиксы in/out различают источник и назначение копирования. |
| `filename` | Имя объекта/атрибута или путь к файлу. При inq имя используется для поиска либо заполняется результатом, как указано в сигнатуре метода. |
| `formatp`, `ndimsp`, `nvarsp`, `ngattsp`, `unlimdimidp` | Места для сведений о файле/переменной: количества измерений, переменных и атрибутов, формат, тип и список измерений. |

- [`document\netcdf\ncmpi_get_file_info`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L10262)
- [`document\netcdf\ncmpi_inq`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L14206)
- [`document\netcdf\ncmpi_inq_default_format`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L14324)
- [`document\netcdf\ncmpi_inq_file_format`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L14393)
- [`document\netcdf\ncmpi_inq_file_info`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L14406)
- [`document\netcdf\ncmpi_inq_format`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L14432)
- [`document\netcdf\ncmpi_inq_get_size`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L14445)
- [`document\netcdf\ncmpi_inq_header_extent`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L14458)
- [`document\netcdf\ncmpi_inq_header_size`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L14471)
- [`document\netcdf\ncmpi_inq_libvers`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L14484)
- [`document\netcdf\ncmpi_inq_malloc_list`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L14495)
- [`document\netcdf\ncmpi_inq_malloc_max_size`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L14506)
- [`document\netcdf\ncmpi_inq_malloc_size`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L14518)
- [`document\netcdf\ncmpi_inq_natts`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L14530)
- [`document\netcdf\ncmpi_inq_ndims`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L14543)
- [`document\netcdf\ncmpi_inq_nvars`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L14595)
- [`document\netcdf\ncmpi_inq_put_size`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L14622)
- [`document\netcdf\ncmpi_inq_recsize`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L14635)
- [`document\netcdf\ncmpi_inq_striping`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L14648)
- [`document\netcdf\ncmpi_inq_version`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L14806)
- [`document\netcdf\ncmpi_set_default_format`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L23518)
- [`document\netcdf\ncmpi_strerrno`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L23545)
- [`document\netcdf\ncmpi_strerror`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L23557)

[Все группы операторов](../operators.ru.md) · [Многомерные научные данные](document-netcdf.ru.md)
