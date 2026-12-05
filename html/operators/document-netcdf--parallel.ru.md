# Параллельные операции и запросы

Параллельные операции и запросы — библиотеки netCDF и PnetCDF.

[Все группы операторов](../operators.ru.md) · [Многомерные научные данные](document-netcdf.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\netcdf`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| netCDF | [Справка](../../docs/core_catalog/bindings/scientific_formats_netcdf.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L83783) | Чтение и запись научных массивов, размерностей, переменных и метаданных. |
| PnetCDF | [Справка](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L93103) | Параллельный NetCDF предоставляет метаданные научных массивов и ввод-вывод через файловые дескрипторы с поддержкой MPI. |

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

- [`document\netcdf\nc_create_par`](../../docs/core_catalog/bindings/document.lm2#L108476)
- [`document\netcdf\nc_create_par_fortran`](../../docs/core_catalog/bindings/document.lm2#L108477)
- [`document\netcdf\nc_open_par`](../../docs/core_catalog/bindings/document.lm2#L108681)
- [`document\netcdf\nc_open_par_fortran`](../../docs/core_catalog/bindings/document.lm2#L108682)
- [`document\netcdf\ncmpi__enddef`](../../docs/core_catalog/bindings/document.lm2#L108844)
- [`document\netcdf\ncmpi_abort`](../../docs/core_catalog/bindings/document.lm2#L108845)
- [`document\netcdf\ncmpi_begin_indep_data`](../../docs/core_catalog/bindings/document.lm2#L108846)
- [`document\netcdf\ncmpi_close`](../../docs/core_catalog/bindings/document.lm2#L108928)
- [`document\netcdf\ncmpi_create`](../../docs/core_catalog/bindings/document.lm2#L108930)
- [`document\netcdf\ncmpi_delete`](../../docs/core_catalog/bindings/document.lm2#L108935)
- [`document\netcdf\ncmpi_end_indep_data`](../../docs/core_catalog/bindings/document.lm2#L108936)
- [`document\netcdf\ncmpi_enddef`](../../docs/core_catalog/bindings/document.lm2#L108937)
- [`document\netcdf\ncmpi_flush`](../../docs/core_catalog/bindings/document.lm2#L108939)
- [`document\netcdf\ncmpi_inq_files_opened`](../../docs/core_catalog/bindings/document.lm2#L109206)
- [`document\netcdf\ncmpi_open`](../../docs/core_catalog/bindings/document.lm2#L109574)
- [`document\netcdf\ncmpi_redef`](../../docs/core_catalog/bindings/document.lm2#L109747)
- [`document\netcdf\ncmpi_set_fill`](../../docs/core_catalog/bindings/document.lm2#L109752)
- [`document\netcdf\ncmpi_sync`](../../docs/core_catalog/bindings/document.lm2#L109755)
- [`document\netcdf\ncmpi_sync_numrecs`](../../docs/core_catalog/bindings/document.lm2#L109756)

### Запросы и буфер неблокирующей передачи

| Аргументы | Назначение и использование |
| --- | --- |
| `ncid` | Идентификатор файла/группы и, при работе с данными, переменной. Суффиксы in/out различают источник и назначение копирования. |
| `array_of_requests`, `array_of_statuses`, `count`, `reqs`, `statuses`, `num`, `buf_size`, `usage` | Массивы запросов и результатов с их числом. Wait/cancel обрабатывает каждый запрос; буферные запросы возвращают размер, занятый объём или число ожидающих операций. |

- [`document\netcdf\ncmpi_buffer_detach`](../../docs/core_catalog/bindings/document.lm2#L108926)
- [`document\netcdf\ncmpi_cancel`](../../docs/core_catalog/bindings/document.lm2#L108927)
- [`document\netcdf\ncmpi_inq_buffer_size`](../../docs/core_catalog/bindings/document.lm2#L109197)
- [`document\netcdf\ncmpi_inq_buffer_usage`](../../docs/core_catalog/bindings/document.lm2#L109198)
- [`document\netcdf\ncmpi_inq_nreqs`](../../docs/core_catalog/bindings/document.lm2#L109217)
- [`document\netcdf\ncmpi_wait`](../../docs/core_catalog/bindings/document.lm2#L109757)
- [`document\netcdf\ncmpi_wait_all`](../../docs/core_catalog/bindings/document.lm2#L109758)

### Описания фильтров и происхождения данных

| Аргументы | Назначение и использование |
| --- | --- |
| `txt`, `txt0`, `idp`, `nparamsp`, `paramsp`, `nuiparamsp`, `uiparams`, `formatp` | Текст описания фильтра или provenance и места для разобранных ID, параметров либо пар key/value. Счётчики возвращаются отдельно от массивов. |

- [`document\netcdf\ncaux_h5filterspec_parse`](../../docs/core_catalog/bindings/document.lm2#L108816)
- [`document\netcdf\ncaux_h5filterspec_parse_parameter`](../../docs/core_catalog/bindings/document.lm2#L108817)
- [`document\netcdf\ncaux_h5filterspec_parselist`](../../docs/core_catalog/bindings/document.lm2#L108818)
- [`document\netcdf\ncaux_parse_provenance`](../../docs/core_catalog/bindings/document.lm2#L108820) — Разобрать атрибут _NCProperties.

### Сведения, размеры и диагностика

| Аргументы | Назначение и использование |
| --- | --- |
| `ncid` | Идентификатор файла/группы и, при работе с данными, переменной. Суффиксы in/out различают источник и назначение копирования. |
| `filename` | Имя объекта/атрибута или путь к файлу. При inq имя используется для поиска либо заполняется результатом, как указано в сигнатуре метода. |
| `formatp`, `ndimsp`, `nvarsp`, `ngattsp`, `unlimdimidp` | Места для сведений о файле/переменной: количества измерений, переменных и атрибутов, формат, тип и список измерений. |

- [`document\netcdf\ncmpi_get_file_info`](../../docs/core_catalog/bindings/document.lm2#L108954)
- [`document\netcdf\ncmpi_inq`](../../docs/core_catalog/bindings/document.lm2#L109191)
- [`document\netcdf\ncmpi_inq_default_format`](../../docs/core_catalog/bindings/document.lm2#L109199)
- [`document\netcdf\ncmpi_inq_file_format`](../../docs/core_catalog/bindings/document.lm2#L109204)
- [`document\netcdf\ncmpi_inq_file_info`](../../docs/core_catalog/bindings/document.lm2#L109205)
- [`document\netcdf\ncmpi_inq_format`](../../docs/core_catalog/bindings/document.lm2#L109207)
- [`document\netcdf\ncmpi_inq_get_size`](../../docs/core_catalog/bindings/document.lm2#L109208)
- [`document\netcdf\ncmpi_inq_header_extent`](../../docs/core_catalog/bindings/document.lm2#L109209)
- [`document\netcdf\ncmpi_inq_header_size`](../../docs/core_catalog/bindings/document.lm2#L109210)
- [`document\netcdf\ncmpi_inq_libvers`](../../docs/core_catalog/bindings/document.lm2#L109211)
- [`document\netcdf\ncmpi_inq_malloc_list`](../../docs/core_catalog/bindings/document.lm2#L109212)
- [`document\netcdf\ncmpi_inq_malloc_max_size`](../../docs/core_catalog/bindings/document.lm2#L109213)
- [`document\netcdf\ncmpi_inq_malloc_size`](../../docs/core_catalog/bindings/document.lm2#L109214)
- [`document\netcdf\ncmpi_inq_natts`](../../docs/core_catalog/bindings/document.lm2#L109215)
- [`document\netcdf\ncmpi_inq_ndims`](../../docs/core_catalog/bindings/document.lm2#L109216)
- [`document\netcdf\ncmpi_inq_nvars`](../../docs/core_catalog/bindings/document.lm2#L109220)
- [`document\netcdf\ncmpi_inq_put_size`](../../docs/core_catalog/bindings/document.lm2#L109222)
- [`document\netcdf\ncmpi_inq_recsize`](../../docs/core_catalog/bindings/document.lm2#L109223)
- [`document\netcdf\ncmpi_inq_striping`](../../docs/core_catalog/bindings/document.lm2#L109224)
- [`document\netcdf\ncmpi_inq_version`](../../docs/core_catalog/bindings/document.lm2#L109235)
- [`document\netcdf\ncmpi_set_default_format`](../../docs/core_catalog/bindings/document.lm2#L109751)
- [`document\netcdf\ncmpi_strerrno`](../../docs/core_catalog/bindings/document.lm2#L109753)
- [`document\netcdf\ncmpi_strerror`](../../docs/core_catalog/bindings/document.lm2#L109754)

[Все группы операторов](../operators.ru.md) · [Многомерные научные данные](document-netcdf.ru.md)
