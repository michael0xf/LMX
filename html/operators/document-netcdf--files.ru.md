# Открытие, создание и завершение

Открытие, создание и завершение — библиотеки netCDF и PnetCDF.

[Все группы операторов](../operators.ru.md) · [Многомерные научные данные](document-netcdf.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\netcdf`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| netCDF | [Справка](../../docs/core_catalog/bindings/scientific_formats_netcdf.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L83783) | Чтение и запись научных массивов, размерностей, переменных и метаданных. |
| PnetCDF | [Справка](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L93103) | Параллельный NetCDF предоставляет метаданные научных массивов и ввод-вывод через файловые дескрипторы с поддержкой MPI. |

<a id="purpose-files"></a>
## Открытие, создание и завершение

Создание задаёт формат и режим файла. В режиме описания объявляют измерения, типы и переменные, после чего передают данные; sync сохраняет изменения, close завершает работу с дескриптором.

### Открытие, создание и закрытие

| Аргументы | Назначение и использование |
| --- | --- |
| `ncid`, `hid` | Идентификатор файла/группы и, при работе с данными, переменной. Суффиксы in/out различают источник и назначение копирования. |
| `path`, `filename` | Имя объекта/атрибута или путь к файлу. При inq имя используется для поиска либо заполняется результатом, как указано в сигнатуре метода. |
| `ncidp`, `mode`, `cmode`, `chunksizehintp`, `initialsz`, `initialsize`, `memory`, `size` | Режим создания/открытия и место для идентификатора файла; память с размером задаёт источник in-memory. Параллельное открытие получает MPI comm и info. |

- [`document\netcdf\NC_RO_create`](../../docs/core_catalog/bindings/document.lm2#L108439)
- [`document\netcdf\cdl_hdr_close`](../../docs/core_catalog/bindings/document.lm2#L108452)
- [`document\netcdf\cdl_hdr_open`](../../docs/core_catalog/bindings/document.lm2#L108460)
- [`document\netcdf\nc__create`](../../docs/core_catalog/bindings/document.lm2#L108461)
- [`document\netcdf\nc__create_mp`](../../docs/core_catalog/bindings/document.lm2#L108462)
- [`document\netcdf\nc__open`](../../docs/core_catalog/bindings/document.lm2#L108464)
- [`document\netcdf\nc__open_mp`](../../docs/core_catalog/bindings/document.lm2#L108465)
- [`document\netcdf\nc_abort`](../../docs/core_catalog/bindings/document.lm2#L108466)
- [`document\netcdf\nc_close`](../../docs/core_catalog/bindings/document.lm2#L108468)
- [`document\netcdf\nc_create`](../../docs/core_catalog/bindings/document.lm2#L108474)
- [`document\netcdf\nc_create_mem`](../../docs/core_catalog/bindings/document.lm2#L108475)
- [`document\netcdf\nc_delete`](../../docs/core_catalog/bindings/document.lm2#L108498)
- [`document\netcdf\nc_delete_mp`](../../docs/core_catalog/bindings/document.lm2#L108499)
- [`document\netcdf\nc_open`](../../docs/core_catalog/bindings/document.lm2#L108678)
- [`document\netcdf\nc_open_mem`](../../docs/core_catalog/bindings/document.lm2#L108679)
- [`document\netcdf\ncabort`](../../docs/core_catalog/bindings/document.lm2#L108798)
- [`document\netcdf\ncclose`](../../docs/core_catalog/bindings/document.lm2#L108836)
- [`document\netcdf\nccreate`](../../docs/core_catalog/bindings/document.lm2#L108837)
- [`document\netcdf\ncopen`](../../docs/core_catalog/bindings/document.lm2#L109759)

### Режим описания, заполнение и сохранение

| Аргументы | Назначение и использование |
| --- | --- |
| `ncid` | Идентификатор файла/группы и, при работе с данными, переменной. Суффиксы in/out различают источник и назначение копирования. |
| `fillmode`, `old_modep`, `h_minfree`, `v_align`, `v_minfree`, `r_align` | Режим заполнения и его прежнее значение; параметры enddef резервируют место заголовка/данных и выравнивают размещение переменных и записей. |

- [`document\netcdf\NC_RO__enddef`](../../docs/core_catalog/bindings/document.lm2#L108438)
- [`document\netcdf\NC_RO_redef`](../../docs/core_catalog/bindings/document.lm2#L108446)
- [`document\netcdf\NC_RO_set_fill`](../../docs/core_catalog/bindings/document.lm2#L108450)
- [`document\netcdf\NC_RO_sync`](../../docs/core_catalog/bindings/document.lm2#L108451)
- [`document\netcdf\nc__enddef`](../../docs/core_catalog/bindings/document.lm2#L108463)
- [`document\netcdf\nc_enddef`](../../docs/core_catalog/bindings/document.lm2#L108500)
- [`document\netcdf\nc_redef`](../../docs/core_catalog/bindings/document.lm2#L108781)
- [`document\netcdf\nc_set_fill`](../../docs/core_catalog/bindings/document.lm2#L108790)
- [`document\netcdf\nc_sync`](../../docs/core_catalog/bindings/document.lm2#L108796)
- [`document\netcdf\ncendef`](../../docs/core_catalog/bindings/document.lm2#L108842)
- [`document\netcdf\ncredef`](../../docs/core_catalog/bindings/document.lm2#L109763)
- [`document\netcdf\ncsetfill`](../../docs/core_catalog/bindings/document.lm2#L109764)
- [`document\netcdf\ncsync`](../../docs/core_catalog/bindings/document.lm2#L109765)

### Сведения о файле и переменных

| Аргументы | Назначение и использование |
| --- | --- |
| `ncid`, `hid`, `varid`, `grp_ncid` | Идентификатор файла/группы и, при работе с данными, переменной. Суффиксы in/out различают источник и назначение копирования. |
| `name` | Имя объекта/атрибута или путь к файлу. При inq имя используется для поиска либо заполняется результатом, как указано в сигнатуре метода. |
| `xtypep` | Тип хранимого или передаваемого значения. Аргументы с окончанием p возвращают идентификатор типа там, где метод его создаёт/запрашивает. |
| `ndimsp`, `nattsp`, `nvarsp`, `formatp`, `unlimdimidp`, `modep`, `xtypep`, `dimidsp` | Места для сведений о файле/переменной: количества измерений, переменных и атрибутов, формат, тип и список измерений. |

- [`document\netcdf\NC_NOTNC4_inq_ncid`](../../docs/core_catalog/bindings/document.lm2#L108423)
- [`document\netcdf\cdl_hdr_inq_format`](../../docs/core_catalog/bindings/document.lm2#L108455)
- [`document\netcdf\cdl_hdr_inq_nattrs`](../../docs/core_catalog/bindings/document.lm2#L108456)
- [`document\netcdf\cdl_hdr_inq_ndims`](../../docs/core_catalog/bindings/document.lm2#L108457)
- [`document\netcdf\cdl_hdr_inq_nvars`](../../docs/core_catalog/bindings/document.lm2#L108458)
- [`document\netcdf\nc_inq`](../../docs/core_catalog/bindings/document.lm2#L108602)
- [`document\netcdf\nc_inq_format`](../../docs/core_catalog/bindings/document.lm2#L108629)
- [`document\netcdf\nc_inq_format_extended`](../../docs/core_catalog/bindings/document.lm2#L108630)
- [`document\netcdf\nc_inq_libvers`](../../docs/core_catalog/bindings/document.lm2#L108638)
- [`document\netcdf\nc_inq_natts`](../../docs/core_catalog/bindings/document.lm2#L108639)
- [`document\netcdf\nc_inq_ncid`](../../docs/core_catalog/bindings/document.lm2#L108640)
- [`document\netcdf\nc_inq_ndims`](../../docs/core_catalog/bindings/document.lm2#L108641)
- [`document\netcdf\nc_inq_nvars`](../../docs/core_catalog/bindings/document.lm2#L108642)
- [`document\netcdf\nc_inq_user_format`](../../docs/core_catalog/bindings/document.lm2#L108651)
- [`document\netcdf\ncinquire`](../../docs/core_catalog/bindings/document.lm2#L108843)
- [`document\netcdf\ncrecinq`](../../docs/core_catalog/bindings/document.lm2#L109761)
- [`document\netcdf\ncvarinq`](../../docs/core_catalog/bindings/document.lm2#L109773)

### Инициализация, параметры и диагностика

| Аргументы | Назначение и использование |
| --- | --- |
| `key` | Имя объекта/атрибута или путь к файлу. При inq имя используется для поиска либо заполняется результатом, как указано в сигнатуре метода. |
| `key`, `value`, `new_level`, `ncerr`, `format`, `old_formatp`, `mode_flag`, `dispatch_table` | Настройка runtime, уровень журнала или код ошибки; регистрация пользовательского формата задаёт режим, таблицу операций и начальные байты распознавания. |

- [`document\netcdf\nc_def_user_format`](../../docs/core_catalog/bindings/document.lm2#L108483)
- [`document\netcdf\nc_finalize`](../../docs/core_catalog/bindings/document.lm2#L108502)
- [`document\netcdf\nc_initialize`](../../docs/core_catalog/bindings/document.lm2#L108601)
- [`document\netcdf\nc_rc_get`](../../docs/core_catalog/bindings/document.lm2#L108777)
- [`document\netcdf\nc_rc_set`](../../docs/core_catalog/bindings/document.lm2#L108778)
- [`document\netcdf\nc_set_default_format`](../../docs/core_catalog/bindings/document.lm2#L108789)
- [`document\netcdf\nc_set_log_level`](../../docs/core_catalog/bindings/document.lm2#L108791)
- [`document\netcdf\nc_strerror`](../../docs/core_catalog/bindings/document.lm2#L108795)
- [`document\netcdf\util_initialize`](../../docs/core_catalog/bindings/document.lm2#L109779)

[Все группы операторов](../operators.ru.md) · [Многомерные научные данные](document-netcdf.ru.md)
