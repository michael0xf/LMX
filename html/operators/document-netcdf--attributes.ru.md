# Атрибуты

Атрибуты — библиотеки netCDF и PnetCDF.

[Все группы операторов](../operators.ru.md) · [Многомерные научные данные](document-netcdf.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\netcdf`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| netCDF | [Справка](../../docs/core_catalog/bindings/scientific_formats_netcdf.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3) | Чтение и запись научных массивов, размерностей, переменных и метаданных. |
| PnetCDF | [Справка](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3) | Параллельный NetCDF предоставляет метаданные научных массивов и ввод-вывод через файловые дескрипторы с поддержкой MPI. |

<a id="purpose-attributes"></a>
## Атрибуты

Атрибут — именованное значение при переменной или файле. Типизированные get/put-варианты задают представление данных в памяти; копирование и переименование сохраняют отдельные операции над метаданными.

### Чтение значений атрибутов

| Аргументы | Назначение и использование |
| --- | --- |
| `ncid`, `varid` | Идентификатор файла/группы и, при работе с данными, переменной. Суффиксы in/out различают источник и назначение копирования. |
| `name` | Имя объекта/атрибута или путь к файлу. При inq имя используется для поиска либо заполняется результатом, как указано в сигнатуре метода. |
| `ip`, `value` | Буфер, в который get_att читает значения атрибута; выбранный суффикс функции задаёт тип элементов в памяти. |

- [`document\netcdf\nc_get_att`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L6466)
- [`document\netcdf\nc_get_att_double`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L6481)
- [`document\netcdf\nc_get_att_float`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L6496)
- [`document\netcdf\nc_get_att_int`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L6511)
- [`document\netcdf\nc_get_att_long`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L6526)
- [`document\netcdf\nc_get_att_longlong`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L6541)
- [`document\netcdf\nc_get_att_schar`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L6556)
- [`document\netcdf\nc_get_att_short`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L6571)
- [`document\netcdf\nc_get_att_string`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L6586)
- [`document\netcdf\nc_get_att_text`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L6601)
- [`document\netcdf\nc_get_att_ubyte`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L6616)
- [`document\netcdf\nc_get_att_uchar`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L6631)
- [`document\netcdf\nc_get_att_uint`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L6646)
- [`document\netcdf\nc_get_att_ulonglong`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L6661)
- [`document\netcdf\nc_get_att_ushort`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L6676)
- [`document\netcdf\ncmpi_get_att`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L10052)
- [`document\netcdf\ncmpi_get_att_double`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L10067)
- [`document\netcdf\ncmpi_get_att_float`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L10082)
- [`document\netcdf\ncmpi_get_att_int`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L10097)
- [`document\netcdf\ncmpi_get_att_long`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L10112)
- [`document\netcdf\ncmpi_get_att_longlong`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L10127)
- [`document\netcdf\ncmpi_get_att_schar`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L10142)
- [`document\netcdf\ncmpi_get_att_short`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L10157)
- [`document\netcdf\ncmpi_get_att_text`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L10172)
- [`document\netcdf\ncmpi_get_att_ubyte`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L10187)
- [`document\netcdf\ncmpi_get_att_uchar`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L10202)
- [`document\netcdf\ncmpi_get_att_uint`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L10217)
- [`document\netcdf\ncmpi_get_att_ulonglong`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L10232)
- [`document\netcdf\ncmpi_get_att_ushort`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L10247)

### Запись значений атрибутов

| Аргументы | Назначение и использование |
| --- | --- |
| `ncid`, `varid` | Идентификатор файла/группы и, при работе с данными, переменной. Суффиксы in/out различают источник и назначение копирования. |
| `name` | Имя объекта/атрибута или путь к файлу. При inq имя используется для поиска либо заполняется результатом, как указано в сигнатуре метода. |
| `xtype`, `datatype` | Тип хранимого или передаваемого значения. Аргументы с окончанием p возвращают идентификатор типа там, где метод его создаёт/запрашивает. |
| `len`, `op`, `value`, `nelems` | Исходные значения атрибута и их число. Для текстового атрибута длина задаётся в символах типа char, для численного — в элементах выбранного типа. |

- [`document\netcdf\NC_RO_put_att`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L5685)
- [`document\netcdf\nc_put_att`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L9191)
- [`document\netcdf\nc_put_att_double`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L9208)
- [`document\netcdf\nc_put_att_float`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L9225)
- [`document\netcdf\nc_put_att_int`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L9242)
- [`document\netcdf\nc_put_att_long`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L9259)
- [`document\netcdf\nc_put_att_longlong`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L9276)
- [`document\netcdf\nc_put_att_schar`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L9293)
- [`document\netcdf\nc_put_att_short`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L9310)
- [`document\netcdf\nc_put_att_string`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L9327)
- [`document\netcdf\nc_put_att_text`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L9343)
- [`document\netcdf\nc_put_att_ubyte`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L9359)
- [`document\netcdf\nc_put_att_uchar`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L9376)
- [`document\netcdf\nc_put_att_uint`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L9393)
- [`document\netcdf\nc_put_att_ulonglong`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L9410)
- [`document\netcdf\nc_put_att_ushort`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L9427)
- [`document\netcdf\ncmpi_put_att`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L20646)
- [`document\netcdf\ncmpi_put_att_double`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L20663)
- [`document\netcdf\ncmpi_put_att_float`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L20680)
- [`document\netcdf\ncmpi_put_att_int`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L20697)
- [`document\netcdf\ncmpi_put_att_long`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L20714)
- [`document\netcdf\ncmpi_put_att_longlong`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L20731)
- [`document\netcdf\ncmpi_put_att_schar`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L20748)
- [`document\netcdf\ncmpi_put_att_short`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L20765)
- [`document\netcdf\ncmpi_put_att_text`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L20782)
- [`document\netcdf\ncmpi_put_att_ubyte`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L20798)
- [`document\netcdf\ncmpi_put_att_uchar`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L20815)
- [`document\netcdf\ncmpi_put_att_uint`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L20832)
- [`document\netcdf\ncmpi_put_att_ulonglong`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L20849)
- [`document\netcdf\ncmpi_put_att_ushort`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L20866)

### Имена, типы и изменение атрибутов

| Аргументы | Назначение и использование |
| --- | --- |
| `ncid`, `varid`, `ncid_in`, `ncid_out`, `varid_in`, `varid_out`, `hid` | Идентификатор файла/группы и, при работе с данными, переменной. Суффиксы in/out различают источник и назначение копирования. |
| `name`, `newname` | Имя объекта/атрибута или путь к файлу. При inq имя используется для поиска либо заполняется результатом, как указано в сигнатуре метода. |
| `xtypep`, `xtype` | Тип хранимого или передаваемого значения. Аргументы с окончанием p возвращают идентификатор типа там, где метод его создаёт/запрашивает. |
| `xtypep`, `lenp`, `newname`, `attnum`, `idp`, `attrid`, `bufsize` | Индекс/ID, тип и длина атрибута либо новое имя при переименовании; bufsize ограничивает буфер отдельных универсальных интерфейсов. |

- [`document\netcdf\NC_RO_del_att`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L5671)
- [`document\netcdf\NC_RO_rename_att`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L5732)
- [`document\netcdf\cdl_hdr_inq_attr`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L8337)
- [`document\netcdf\nc_copy_att`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L5933)
- [`document\netcdf\nc_del_att`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L6341)
- [`document\netcdf\nc_inq_att`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L7976)
- [`document\netcdf\nc_inq_attid`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L7992)
- [`document\netcdf\nc_inq_attlen`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L8007)
- [`document\netcdf\nc_inq_attname`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L8022)
- [`document\netcdf\nc_inq_atttype`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L8037)
- [`document\netcdf\nc_rename_att`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L10727)
- [`document\netcdf\ncattcopy`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L10952)
- [`document\netcdf\ncattdel`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L10968)
- [`document\netcdf\ncattget`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L10982)
- [`document\netcdf\ncattinq`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L10997)
- [`document\netcdf\ncattname`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L11013)
- [`document\netcdf\ncattput`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L11028)
- [`document\netcdf\ncattrename`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L11045)
- [`document\netcdf\ncmpi_buffer_attach`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L9844)
- [`document\netcdf\ncmpi_copy_att`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L9896)
- [`document\netcdf\ncmpi_del_att`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L9975)
- [`document\netcdf\ncmpi_inq_att`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L14222)
- [`document\netcdf\ncmpi_inq_attid`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L14238)
- [`document\netcdf\ncmpi_inq_attlen`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L14253)
- [`document\netcdf\ncmpi_inq_attname`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L14268)
- [`document\netcdf\ncmpi_inq_atttype`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L14283)
- [`document\netcdf\ncmpi_rename_att`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L23475)

[Все группы операторов](../operators.ru.md) · [Многомерные научные данные](document-netcdf.ru.md)
