# Открытие, создание и завершение

Открытие, создание и завершение — библиотеки netCDF и PnetCDF.

[Все группы операторов](../operators.ru.md) · [Многомерные научные данные](document-netcdf.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\netcdf`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| netCDF | [Справка](../../docs/core_catalog/bindings/scientific_formats_netcdf.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3) | Чтение и запись научных массивов, размерностей, переменных и метаданных. |
| PnetCDF | [Справка](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3) | Параллельный NetCDF предоставляет метаданные научных массивов и ввод-вывод через файловые дескрипторы с поддержкой MPI. |

<a id="purpose-files"></a>
## Открытие, создание и завершение

Создание задаёт формат и режим файла. В режиме описания объявляют измерения, типы и переменные, после чего передают данные; sync сохраняет изменения, close завершает работу с дескриптором.

### Открытие, создание и закрытие

| Аргументы | Назначение и использование |
| --- | --- |
| `ncid`, `hid` | Идентификатор файла/группы и, при работе с данными, переменной. Суффиксы in/out различают источник и назначение копирования. |
| `path`, `filename` | Имя объекта/атрибута или путь к файлу. При inq имя используется для поиска либо заполняется результатом, как указано в сигнатуре метода. |
| `ncidp`, `mode`, `cmode`, `chunksizehintp`, `initialsz`, `initialsize`, `memory`, `size` | Режим создания/открытия и место для идентификатора файла; память с размером задаёт источник in-memory. Параллельное открытие получает MPI comm и info. |

- [`document\netcdf\NC_RO_create`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L5605)
- [`document\netcdf\cdl_hdr_close`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L8325)
- [`document\netcdf\cdl_hdr_open`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L8440)
- [`document\netcdf\nc__create`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L5801)
- [`document\netcdf\nc__create_mp`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L5817)
- [`document\netcdf\nc__open`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L5850)
- [`document\netcdf\nc__open_mp`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L5865)
- [`document\netcdf\nc_abort`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L5881)
- [`document\netcdf\nc_close`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L5908)
- [`document\netcdf\nc_create`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L5995)
- [`document\netcdf\nc_create_mem`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L6009)
- [`document\netcdf\nc_delete`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L6355)
- [`document\netcdf\nc_delete_mp`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L6367)
- [`document\netcdf\nc_open`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L9078)
- [`document\netcdf\nc_open_mem`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L9092)
- [`document\netcdf\ncabort`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L10940)
- [`document\netcdf\ncclose`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L11479)
- [`document\netcdf\nccreate`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L11491)
- [`document\netcdf\ncopen`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L11588)

### Режим описания, заполнение и сохранение

| Аргументы | Назначение и использование |
| --- | --- |
| `ncid` | Идентификатор файла/группы и, при работе с данными, переменной. Суффиксы in/out различают источник и назначение копирования. |
| `fillmode`, `old_modep`, `h_minfree`, `v_align`, `v_minfree`, `r_align` | Режим заполнения и его прежнее значение; параметры enddef резервируют место заголовка/данных и выравнивают размещение переменных и записей. |

- [`document\netcdf\NC_RO__enddef`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L5589)
- [`document\netcdf\NC_RO_redef`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L5720)
- [`document\netcdf\NC_RO_set_fill`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L5775)
- [`document\netcdf\NC_RO_sync`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L5789)
- [`document\netcdf\nc__enddef`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L5834)
- [`document\netcdf\nc_enddef`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L6380)
- [`document\netcdf\nc_redef`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L10715)
- [`document\netcdf\nc_set_fill`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L10836)
- [`document\netcdf\nc_sync`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L10914)
- [`document\netcdf\ncendef`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L11560)
- [`document\netcdf\ncredef`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L11771)
- [`document\netcdf\ncsetfill`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L11783)
- [`document\netcdf\ncsync`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L11796)

### Сведения о файле и переменных

| Аргументы | Назначение и использование |
| --- | --- |
| `ncid`, `hid`, `varid`, `grp_ncid` | Идентификатор файла/группы и, при работе с данными, переменной. Суффиксы in/out различают источник и назначение копирования. |
| `name` | Имя объекта/атрибута или путь к файлу. При inq имя используется для поиска либо заполняется результатом, как указано в сигнатуре метода. |
| `xtypep` | Тип хранимого или передаваемого значения. Аргументы с окончанием p возвращают идентификатор типа там, где метод его создаёт/запрашивает. |
| `ndimsp`, `nattsp`, `nvarsp`, `formatp`, `unlimdimidp`, `modep`, `xtypep`, `dimidsp` | Места для сведений о файле/переменной: количества измерений, переменных и атрибутов, формат, тип и список измерений. |

- [`document\netcdf\NC_NOTNC4_inq_ncid`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L5361)
- [`document\netcdf\cdl_hdr_inq_format`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L8370)
- [`document\netcdf\cdl_hdr_inq_nattrs`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L8383)
- [`document\netcdf\cdl_hdr_inq_ndims`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L8397)
- [`document\netcdf\cdl_hdr_inq_nvars`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L8410)
- [`document\netcdf\nc_inq`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L7960)
- [`document\netcdf\nc_inq_format`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L8365)
- [`document\netcdf\nc_inq_format_extended`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L8378)
- [`document\netcdf\nc_inq_libvers`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L8487)
- [`document\netcdf\nc_inq_natts`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L8498)
- [`document\netcdf\nc_inq_ncid`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L8511)
- [`document\netcdf\nc_inq_ndims`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L8525)
- [`document\netcdf\nc_inq_nvars`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L8538)
- [`document\netcdf\nc_inq_user_format`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L8666)
- [`document\netcdf\ncinquire`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L11572)
- [`document\netcdf\ncrecinq`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L11742)
- [`document\netcdf\ncvarinq`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L11915)

### Инициализация, параметры и диагностика

| Аргументы | Назначение и использование |
| --- | --- |
| `key` | Имя объекта/атрибута или путь к файлу. При inq имя используется для поиска либо заполняется результатом, как указано в сигнатуре метода. |
| `key`, `value`, `new_level`, `ncerr`, `format`, `old_formatp`, `mode_flag`, `dispatch_table` | Настройка runtime, уровень журнала или код ошибки; регистрация пользовательского формата задаёт режим, таблицу операций и начальные байты распознавания. |

- [`document\netcdf\nc_def_user_format`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L6130)
- [`document\netcdf\nc_finalize`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L6404)
- [`document\netcdf\nc_initialize`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L7949)
- [`document\netcdf\nc_rc_get`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L10660)
- [`document\netcdf\nc_rc_set`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L10672)
- [`document\netcdf\nc_set_default_format`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L10823)
- [`document\netcdf\nc_set_log_level`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L10850)
- [`document\netcdf\nc_strerror`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L10902)
- [`document\netcdf\util_initialize`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L12013)

[Все группы операторов](../operators.ru.md) · [Многомерные научные данные](document-netcdf.ru.md)
