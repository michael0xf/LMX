# Атрибуты

Атрибуты — библиотеки netCDF и PnetCDF.

[Все группы операторов](../operators.ru.md) · [Многомерные научные данные](document-netcdf.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\netcdf`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| netCDF | [Справка](../../docs/core_catalog/bindings/scientific_formats_netcdf.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L83783) | Чтение и запись научных массивов, размерностей, переменных и метаданных. |
| PnetCDF | [Справка](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L93103) | Параллельный NetCDF предоставляет метаданные научных массивов и ввод-вывод через файловые дескрипторы с поддержкой MPI. |

<a id="purpose-attributes"></a>
## Атрибуты

Атрибут — именованное значение при переменной или файле. Типизированные get/put-варианты задают представление данных в памяти; копирование и переименование сохраняют отдельные операции над метаданными.

### Чтение значений атрибутов

| Аргументы | Назначение и использование |
| --- | --- |
| `ncid`, `varid` | Идентификатор файла/группы и, при работе с данными, переменной. Суффиксы in/out различают источник и назначение копирования. |
| `name` | Имя объекта/атрибута или путь к файлу. При inq имя используется для поиска либо заполняется результатом, как указано в сигнатуре метода. |
| `ip`, `value` | Буфер, в который get_att читает значения атрибута; выбранный суффикс функции задаёт тип элементов в памяти. |

- [`document\netcdf\nc_get_att`](../../docs/core_catalog/bindings/document.lm2#L108507)
- [`document\netcdf\nc_get_att_double`](../../docs/core_catalog/bindings/document.lm2#L108508)
- [`document\netcdf\nc_get_att_float`](../../docs/core_catalog/bindings/document.lm2#L108509)
- [`document\netcdf\nc_get_att_int`](../../docs/core_catalog/bindings/document.lm2#L108510)
- [`document\netcdf\nc_get_att_long`](../../docs/core_catalog/bindings/document.lm2#L108511)
- [`document\netcdf\nc_get_att_longlong`](../../docs/core_catalog/bindings/document.lm2#L108512)
- [`document\netcdf\nc_get_att_schar`](../../docs/core_catalog/bindings/document.lm2#L108513)
- [`document\netcdf\nc_get_att_short`](../../docs/core_catalog/bindings/document.lm2#L108514)
- [`document\netcdf\nc_get_att_string`](../../docs/core_catalog/bindings/document.lm2#L108515)
- [`document\netcdf\nc_get_att_text`](../../docs/core_catalog/bindings/document.lm2#L108516)
- [`document\netcdf\nc_get_att_ubyte`](../../docs/core_catalog/bindings/document.lm2#L108517)
- [`document\netcdf\nc_get_att_uchar`](../../docs/core_catalog/bindings/document.lm2#L108518)
- [`document\netcdf\nc_get_att_uint`](../../docs/core_catalog/bindings/document.lm2#L108519)
- [`document\netcdf\nc_get_att_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L108520)
- [`document\netcdf\nc_get_att_ushort`](../../docs/core_catalog/bindings/document.lm2#L108521)
- [`document\netcdf\ncmpi_get_att`](../../docs/core_catalog/bindings/document.lm2#L108940)
- [`document\netcdf\ncmpi_get_att_double`](../../docs/core_catalog/bindings/document.lm2#L108941)
- [`document\netcdf\ncmpi_get_att_float`](../../docs/core_catalog/bindings/document.lm2#L108942)
- [`document\netcdf\ncmpi_get_att_int`](../../docs/core_catalog/bindings/document.lm2#L108943)
- [`document\netcdf\ncmpi_get_att_long`](../../docs/core_catalog/bindings/document.lm2#L108944)
- [`document\netcdf\ncmpi_get_att_longlong`](../../docs/core_catalog/bindings/document.lm2#L108945)
- [`document\netcdf\ncmpi_get_att_schar`](../../docs/core_catalog/bindings/document.lm2#L108946)
- [`document\netcdf\ncmpi_get_att_short`](../../docs/core_catalog/bindings/document.lm2#L108947)
- [`document\netcdf\ncmpi_get_att_text`](../../docs/core_catalog/bindings/document.lm2#L108948)
- [`document\netcdf\ncmpi_get_att_ubyte`](../../docs/core_catalog/bindings/document.lm2#L108949)
- [`document\netcdf\ncmpi_get_att_uchar`](../../docs/core_catalog/bindings/document.lm2#L108950)
- [`document\netcdf\ncmpi_get_att_uint`](../../docs/core_catalog/bindings/document.lm2#L108951)
- [`document\netcdf\ncmpi_get_att_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L108952)
- [`document\netcdf\ncmpi_get_att_ushort`](../../docs/core_catalog/bindings/document.lm2#L108953)

### Запись значений атрибутов

| Аргументы | Назначение и использование |
| --- | --- |
| `ncid`, `varid` | Идентификатор файла/группы и, при работе с данными, переменной. Суффиксы in/out различают источник и назначение копирования. |
| `name` | Имя объекта/атрибута или путь к файлу. При inq имя используется для поиска либо заполняется результатом, как указано в сигнатуре метода. |
| `xtype`, `datatype` | Тип хранимого или передаваемого значения. Аргументы с окончанием p возвращают идентификатор типа там, где метод его создаёт/запрашивает. |
| `len`, `op`, `value`, `nelems` | Исходные значения атрибута и их число. Для текстового атрибута длина задаётся в символах типа char, для численного — в элементах выбранного типа. |

- [`document\netcdf\NC_RO_put_att`](../../docs/core_catalog/bindings/document.lm2#L108444)
- [`document\netcdf\nc_put_att`](../../docs/core_catalog/bindings/document.lm2#L108686)
- [`document\netcdf\nc_put_att_double`](../../docs/core_catalog/bindings/document.lm2#L108687)
- [`document\netcdf\nc_put_att_float`](../../docs/core_catalog/bindings/document.lm2#L108688)
- [`document\netcdf\nc_put_att_int`](../../docs/core_catalog/bindings/document.lm2#L108689)
- [`document\netcdf\nc_put_att_long`](../../docs/core_catalog/bindings/document.lm2#L108690)
- [`document\netcdf\nc_put_att_longlong`](../../docs/core_catalog/bindings/document.lm2#L108691)
- [`document\netcdf\nc_put_att_schar`](../../docs/core_catalog/bindings/document.lm2#L108692)
- [`document\netcdf\nc_put_att_short`](../../docs/core_catalog/bindings/document.lm2#L108693)
- [`document\netcdf\nc_put_att_string`](../../docs/core_catalog/bindings/document.lm2#L108694)
- [`document\netcdf\nc_put_att_text`](../../docs/core_catalog/bindings/document.lm2#L108695)
- [`document\netcdf\nc_put_att_ubyte`](../../docs/core_catalog/bindings/document.lm2#L108696)
- [`document\netcdf\nc_put_att_uchar`](../../docs/core_catalog/bindings/document.lm2#L108697)
- [`document\netcdf\nc_put_att_uint`](../../docs/core_catalog/bindings/document.lm2#L108698)
- [`document\netcdf\nc_put_att_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L108699)
- [`document\netcdf\nc_put_att_ushort`](../../docs/core_catalog/bindings/document.lm2#L108700)
- [`document\netcdf\ncmpi_put_att`](../../docs/core_catalog/bindings/document.lm2#L109575)
- [`document\netcdf\ncmpi_put_att_double`](../../docs/core_catalog/bindings/document.lm2#L109576)
- [`document\netcdf\ncmpi_put_att_float`](../../docs/core_catalog/bindings/document.lm2#L109577)
- [`document\netcdf\ncmpi_put_att_int`](../../docs/core_catalog/bindings/document.lm2#L109578)
- [`document\netcdf\ncmpi_put_att_long`](../../docs/core_catalog/bindings/document.lm2#L109579)
- [`document\netcdf\ncmpi_put_att_longlong`](../../docs/core_catalog/bindings/document.lm2#L109580)
- [`document\netcdf\ncmpi_put_att_schar`](../../docs/core_catalog/bindings/document.lm2#L109581)
- [`document\netcdf\ncmpi_put_att_short`](../../docs/core_catalog/bindings/document.lm2#L109582)
- [`document\netcdf\ncmpi_put_att_text`](../../docs/core_catalog/bindings/document.lm2#L109583)
- [`document\netcdf\ncmpi_put_att_ubyte`](../../docs/core_catalog/bindings/document.lm2#L109584)
- [`document\netcdf\ncmpi_put_att_uchar`](../../docs/core_catalog/bindings/document.lm2#L109585)
- [`document\netcdf\ncmpi_put_att_uint`](../../docs/core_catalog/bindings/document.lm2#L109586)
- [`document\netcdf\ncmpi_put_att_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L109587)
- [`document\netcdf\ncmpi_put_att_ushort`](../../docs/core_catalog/bindings/document.lm2#L109588)

### Имена, типы и изменение атрибутов

| Аргументы | Назначение и использование |
| --- | --- |
| `ncid`, `varid`, `ncid_in`, `ncid_out`, `varid_in`, `varid_out`, `hid` | Идентификатор файла/группы и, при работе с данными, переменной. Суффиксы in/out различают источник и назначение копирования. |
| `name`, `newname` | Имя объекта/атрибута или путь к файлу. При inq имя используется для поиска либо заполняется результатом, как указано в сигнатуре метода. |
| `xtypep`, `xtype` | Тип хранимого или передаваемого значения. Аргументы с окончанием p возвращают идентификатор типа там, где метод его создаёт/запрашивает. |
| `xtypep`, `lenp`, `newname`, `attnum`, `idp`, `attrid`, `bufsize` | Индекс/ID, тип и длина атрибута либо новое имя при переименовании; bufsize ограничивает буфер отдельных универсальных интерфейсов. |

- [`document\netcdf\NC_RO_del_att`](../../docs/core_catalog/bindings/document.lm2#L108443)
- [`document\netcdf\NC_RO_rename_att`](../../docs/core_catalog/bindings/document.lm2#L108447)
- [`document\netcdf\cdl_hdr_inq_attr`](../../docs/core_catalog/bindings/document.lm2#L108453)
- [`document\netcdf\nc_copy_att`](../../docs/core_catalog/bindings/document.lm2#L108470)
- [`document\netcdf\nc_del_att`](../../docs/core_catalog/bindings/document.lm2#L108497)
- [`document\netcdf\nc_inq_att`](../../docs/core_catalog/bindings/document.lm2#L108603)
- [`document\netcdf\nc_inq_attid`](../../docs/core_catalog/bindings/document.lm2#L108604)
- [`document\netcdf\nc_inq_attlen`](../../docs/core_catalog/bindings/document.lm2#L108605)
- [`document\netcdf\nc_inq_attname`](../../docs/core_catalog/bindings/document.lm2#L108606)
- [`document\netcdf\nc_inq_atttype`](../../docs/core_catalog/bindings/document.lm2#L108607)
- [`document\netcdf\nc_rename_att`](../../docs/core_catalog/bindings/document.lm2#L108782)
- [`document\netcdf\ncattcopy`](../../docs/core_catalog/bindings/document.lm2#L108799)
- [`document\netcdf\ncattdel`](../../docs/core_catalog/bindings/document.lm2#L108800)
- [`document\netcdf\ncattget`](../../docs/core_catalog/bindings/document.lm2#L108801)
- [`document\netcdf\ncattinq`](../../docs/core_catalog/bindings/document.lm2#L108802)
- [`document\netcdf\ncattname`](../../docs/core_catalog/bindings/document.lm2#L108803)
- [`document\netcdf\ncattput`](../../docs/core_catalog/bindings/document.lm2#L108804)
- [`document\netcdf\ncattrename`](../../docs/core_catalog/bindings/document.lm2#L108805)
- [`document\netcdf\ncmpi_buffer_attach`](../../docs/core_catalog/bindings/document.lm2#L108925)
- [`document\netcdf\ncmpi_copy_att`](../../docs/core_catalog/bindings/document.lm2#L108929)
- [`document\netcdf\ncmpi_del_att`](../../docs/core_catalog/bindings/document.lm2#L108934)
- [`document\netcdf\ncmpi_inq_att`](../../docs/core_catalog/bindings/document.lm2#L109192)
- [`document\netcdf\ncmpi_inq_attid`](../../docs/core_catalog/bindings/document.lm2#L109193)
- [`document\netcdf\ncmpi_inq_attlen`](../../docs/core_catalog/bindings/document.lm2#L109194)
- [`document\netcdf\ncmpi_inq_attname`](../../docs/core_catalog/bindings/document.lm2#L109195)
- [`document\netcdf\ncmpi_inq_atttype`](../../docs/core_catalog/bindings/document.lm2#L109196)
- [`document\netcdf\ncmpi_rename_att`](../../docs/core_catalog/bindings/document.lm2#L109748)

[Все группы операторов](../operators.ru.md) · [Многомерные научные данные](document-netcdf.ru.md)
