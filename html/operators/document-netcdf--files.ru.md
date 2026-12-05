# Открытие, создание и завершение

Открытие, создание и завершение — библиотеки netCDF и PnetCDF.

[Все группы операторов](../operators.ru.md) · [Многомерные научные данные](document-netcdf.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\netcdf`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| netCDF | [Справка](../../docs/core_catalog/bindings/scientific_formats_netcdf.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L75714) | Чтение и запись научных массивов, размерностей, переменных и метаданных. |
| PnetCDF | [Справка](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L84068) | Параллельный NetCDF предоставляет метаданные научных массивов и ввод-вывод через файловые дескрипторы с поддержкой MPI. |

<a id="purpose-files"></a>
## Открытие, создание и завершение

Создание задаёт формат и режим файла. В режиме описания объявляют измерения, типы и переменные, после чего передают данные; sync сохраняет изменения, close завершает работу с дескриптором.

### Открытие, создание и закрытие

| Аргументы | Назначение и использование |
| --- | --- |
| `ncid`, `hid` | Идентификатор файла/группы и, при работе с данными, переменной. Суффиксы in/out различают источник и назначение копирования. |
| `path`, `filename` | Имя объекта/атрибута или путь к файлу. При inq имя используется для поиска либо заполняется результатом, как указано в сигнатуре метода. |
| `ncidp`, `mode`, `cmode`, `chunksizehintp`, `initialsz`, `initialsize`, `memory`, `size` | Режим создания/открытия и место для идентификатора файла; память с размером задаёт источник in-memory. Параллельное открытие получает MPI comm и info. |

- [`document\netcdf\NC_RO_create`](../../docs/core_catalog/bindings/document.lm2#L76459)
- [`document\netcdf\cdl_hdr_close`](../../docs/core_catalog/bindings/document.lm2#L89901)
- [`document\netcdf\cdl_hdr_open`](../../docs/core_catalog/bindings/document.lm2#L84115)
- [`document\netcdf\nc__create`](../../docs/core_catalog/bindings/document.lm2#L76474)
- [`document\netcdf\nc__create_mp`](../../docs/core_catalog/bindings/document.lm2#L76441)
- [`document\netcdf\nc__open`](../../docs/core_catalog/bindings/document.lm2#L76358)
- [`document\netcdf\nc__open_mp`](../../docs/core_catalog/bindings/document.lm2#L76330)
- [`document\netcdf\nc_abort`](../../docs/core_catalog/bindings/document.lm2#L79894)
- [`document\netcdf\nc_close`](../../docs/core_catalog/bindings/document.lm2#L79899)
- [`document\netcdf\nc_create`](../../docs/core_catalog/bindings/document.lm2#L76384)
- [`document\netcdf\nc_create_mem`](../../docs/core_catalog/bindings/document.lm2#L76502)
- [`document\netcdf\nc_delete`](../../docs/core_catalog/bindings/document.lm2#L79746)
- [`document\netcdf\nc_delete_mp`](../../docs/core_catalog/bindings/document.lm2#L76264)
- [`document\netcdf\nc_open`](../../docs/core_catalog/bindings/document.lm2#L76396)
- [`document\netcdf\nc_open_mem`](../../docs/core_catalog/bindings/document.lm2#L76488)
- [`document\netcdf\ncabort`](../../docs/core_catalog/bindings/document.lm2#L79924)
- [`document\netcdf\ncclose`](../../docs/core_catalog/bindings/document.lm2#L79929)
- [`document\netcdf\nccreate`](../../docs/core_catalog/bindings/document.lm2#L76275)
- [`document\netcdf\ncopen`](../../docs/core_catalog/bindings/document.lm2#L76286)

### Режим описания, заполнение и сохранение

| Аргументы | Назначение и использование |
| --- | --- |
| `ncid` | Идентификатор файла/группы и, при работе с данными, переменной. Суффиксы in/out различают источник и назначение копирования. |
| `fillmode`, `old_modep`, `h_minfree`, `v_align`, `v_minfree`, `r_align` | Режим заполнения и его прежнее значение; параметры enddef резервируют место заголовка/данных и выравнивают размещение переменных и записей. |

- [`document\netcdf\NC_RO__enddef`](../../docs/core_catalog/bindings/document.lm2#L79481)
- [`document\netcdf\NC_RO_redef`](../../docs/core_catalog/bindings/document.lm2#L79884)
- [`document\netcdf\NC_RO_set_fill`](../../docs/core_catalog/bindings/document.lm2#L76978)
- [`document\netcdf\NC_RO_sync`](../../docs/core_catalog/bindings/document.lm2#L79889)
- [`document\netcdf\nc__enddef`](../../docs/core_catalog/bindings/document.lm2#L79486)
- [`document\netcdf\nc_enddef`](../../docs/core_catalog/bindings/document.lm2#L79904)
- [`document\netcdf\nc_redef`](../../docs/core_catalog/bindings/document.lm2#L79909)
- [`document\netcdf\nc_set_fill`](../../docs/core_catalog/bindings/document.lm2#L76983)
- [`document\netcdf\nc_sync`](../../docs/core_catalog/bindings/document.lm2#L79919)
- [`document\netcdf\ncendef`](../../docs/core_catalog/bindings/document.lm2#L79934)
- [`document\netcdf\ncredef`](../../docs/core_catalog/bindings/document.lm2#L79939)
- [`document\netcdf\ncsetfill`](../../docs/core_catalog/bindings/document.lm2#L76662)
- [`document\netcdf\ncsync`](../../docs/core_catalog/bindings/document.lm2#L79944)

### Сведения о файле и переменных

| Аргументы | Назначение и использование |
| --- | --- |
| `ncid`, `hid`, `varid`, `grp_ncid` | Идентификатор файла/группы и, при работе с данными, переменной. Суффиксы in/out различают источник и назначение копирования. |
| `name` | Имя объекта/атрибута или путь к файлу. При inq имя используется для поиска либо заполняется результатом, как указано в сигнатуре метода. |
| `xtypep` | Тип хранимого или передаваемого значения. Аргументы с окончанием p возвращают идентификатор типа там, где метод его создаёт/запрашивает. |
| `ndimsp`, `nattsp`, `nvarsp`, `formatp`, `unlimdimidp`, `modep`, `xtypep`, `dimidsp` | Места для сведений о файле/переменной: количества измерений, переменных и атрибутов, формат, тип и список измерений. |

- [`document\netcdf\NC_NOTNC4_inq_ncid`](../../docs/core_catalog/bindings/document.lm2#L76126)
- [`document\netcdf\cdl_hdr_inq_format`](../../docs/core_catalog/bindings/document.lm2#L89541)
- [`document\netcdf\cdl_hdr_inq_nattrs`](../../docs/core_catalog/bindings/document.lm2#L84752)
- [`document\netcdf\cdl_hdr_inq_ndims`](../../docs/core_catalog/bindings/document.lm2#L89552)
- [`document\netcdf\cdl_hdr_inq_nvars`](../../docs/core_catalog/bindings/document.lm2#L89563)
- [`document\netcdf\nc_inq`](../../docs/core_catalog/bindings/document.lm2#L79234)
- [`document\netcdf\nc_inq_format`](../../docs/core_catalog/bindings/document.lm2#L79018)
- [`document\netcdf\nc_inq_format_extended`](../../docs/core_catalog/bindings/document.lm2#L79261)
- [`document\netcdf\nc_inq_libvers`](../../docs/core_catalog/bindings/document.lm2#L79574)
- [`document\netcdf\nc_inq_natts`](../../docs/core_catalog/bindings/document.lm2#L79072)
- [`document\netcdf\nc_inq_ncid`](../../docs/core_catalog/bindings/document.lm2#L79408)
- [`document\netcdf\nc_inq_ndims`](../../docs/core_catalog/bindings/document.lm2#L79083)
- [`document\netcdf\nc_inq_nvars`](../../docs/core_catalog/bindings/document.lm2#L79094)
- [`document\netcdf\nc_inq_user_format`](../../docs/core_catalog/bindings/document.lm2#L76158)
- [`document\netcdf\ncinquire`](../../docs/core_catalog/bindings/document.lm2#L79248)
- [`document\netcdf\ncrecinq`](../../docs/core_catalog/bindings/document.lm2#L79219)
- [`document\netcdf\ncvarinq`](../../docs/core_catalog/bindings/document.lm2#L78471)

### Инициализация, параметры и диагностика

| Аргументы | Назначение и использование |
| --- | --- |
| `key` | Имя объекта/атрибута или путь к файлу. При inq имя используется для поиска либо заполняется результатом, как указано в сигнатуре метода. |
| `key`, `value`, `new_level`, `ncerr`, `format`, `old_formatp`, `mode_flag`, `dispatch_table` | Настройка runtime, уровень журнала или код ошибки; регистрация пользовательского формата задаёт режим, таблицу операций и начальные байты распознавания. |

- [`document\netcdf\nc_def_user_format`](../../docs/core_catalog/bindings/document.lm2#L76153)
- [`document\netcdf\nc_finalize`](../../docs/core_catalog/bindings/document.lm2#L79564)
- [`document\netcdf\nc_initialize`](../../docs/core_catalog/bindings/document.lm2#L79569)
- [`document\netcdf\nc_rc_get`](../../docs/core_catalog/bindings/document.lm2#L79668)
- [`document\netcdf\nc_rc_set`](../../docs/core_catalog/bindings/document.lm2#L79679)
- [`document\netcdf\nc_set_default_format`](../../docs/core_catalog/bindings/document.lm2#L76052)
- [`document\netcdf\nc_set_log_level`](../../docs/core_catalog/bindings/document.lm2#L75799)
- [`document\netcdf\nc_strerror`](../../docs/core_catalog/bindings/document.lm2#L75789)
- [`document\netcdf\util_initialize`](../../docs/core_catalog/bindings/document.lm2#L79584)

[Все группы операторов](../operators.ru.md) · [Многомерные научные данные](document-netcdf.ru.md)
