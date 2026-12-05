# Атрибуты

Атрибуты — библиотеки netCDF и PnetCDF.

[Все группы операторов](../operators.ru.md) · [Многомерные научные данные](document-netcdf.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\netcdf`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| netCDF | [Справка](../../docs/core_catalog/bindings/scientific_formats_netcdf.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L75714) | Чтение и запись научных массивов, размерностей, переменных и метаданных. |
| PnetCDF | [Справка](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L84068) | Параллельный NetCDF предоставляет метаданные научных массивов и ввод-вывод через файловые дескрипторы с поддержкой MPI. |

<a id="purpose-attributes"></a>
## Атрибуты

Атрибут — именованное значение при переменной или файле. Типизированные get/put-варианты задают представление данных в памяти; копирование и переименование сохраняют отдельные операции над метаданными.

### Чтение значений атрибутов

| Аргументы | Назначение и использование |
| --- | --- |
| `ncid`, `varid` | Идентификатор файла/группы и, при работе с данными, переменной. Суффиксы in/out различают источник и назначение копирования. |
| `name` | Имя объекта/атрибута или путь к файлу. При inq имя используется для поиска либо заполняется результатом, как указано в сигнатуре метода. |
| `ip`, `value` | Буфер, в который get_att читает значения атрибута; выбранный суффикс функции задаёт тип элементов в памяти. |

- [`document\netcdf\nc_get_att`](../../docs/core_catalog/bindings/document.lm2#L78166)
- [`document\netcdf\nc_get_att_double`](../../docs/core_catalog/bindings/document.lm2#L78171)
- [`document\netcdf\nc_get_att_float`](../../docs/core_catalog/bindings/document.lm2#L78176)
- [`document\netcdf\nc_get_att_int`](../../docs/core_catalog/bindings/document.lm2#L78181)
- [`document\netcdf\nc_get_att_long`](../../docs/core_catalog/bindings/document.lm2#L78186)
- [`document\netcdf\nc_get_att_longlong`](../../docs/core_catalog/bindings/document.lm2#L78191)
- [`document\netcdf\nc_get_att_schar`](../../docs/core_catalog/bindings/document.lm2#L78196)
- [`document\netcdf\nc_get_att_short`](../../docs/core_catalog/bindings/document.lm2#L78201)
- [`document\netcdf\nc_get_att_string`](../../docs/core_catalog/bindings/document.lm2#L78206)
- [`document\netcdf\nc_get_att_text`](../../docs/core_catalog/bindings/document.lm2#L78211)
- [`document\netcdf\nc_get_att_ubyte`](../../docs/core_catalog/bindings/document.lm2#L78216)
- [`document\netcdf\nc_get_att_uchar`](../../docs/core_catalog/bindings/document.lm2#L78221)
- [`document\netcdf\nc_get_att_uint`](../../docs/core_catalog/bindings/document.lm2#L78226)
- [`document\netcdf\nc_get_att_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L78231)
- [`document\netcdf\nc_get_att_ushort`](../../docs/core_catalog/bindings/document.lm2#L78236)
- [`document\netcdf\ncmpi_get_att`](../../docs/core_catalog/bindings/document.lm2#L87715)
- [`document\netcdf\ncmpi_get_att_double`](../../docs/core_catalog/bindings/document.lm2#L87616)
- [`document\netcdf\ncmpi_get_att_float`](../../docs/core_catalog/bindings/document.lm2#L87621)
- [`document\netcdf\ncmpi_get_att_int`](../../docs/core_catalog/bindings/document.lm2#L87626)
- [`document\netcdf\ncmpi_get_att_long`](../../docs/core_catalog/bindings/document.lm2#L87631)
- [`document\netcdf\ncmpi_get_att_longlong`](../../docs/core_catalog/bindings/document.lm2#L87636)
- [`document\netcdf\ncmpi_get_att_schar`](../../docs/core_catalog/bindings/document.lm2#L87641)
- [`document\netcdf\ncmpi_get_att_short`](../../docs/core_catalog/bindings/document.lm2#L87646)
- [`document\netcdf\ncmpi_get_att_text`](../../docs/core_catalog/bindings/document.lm2#L87651)
- [`document\netcdf\ncmpi_get_att_ubyte`](../../docs/core_catalog/bindings/document.lm2#L87656)
- [`document\netcdf\ncmpi_get_att_uchar`](../../docs/core_catalog/bindings/document.lm2#L87661)
- [`document\netcdf\ncmpi_get_att_uint`](../../docs/core_catalog/bindings/document.lm2#L87666)
- [`document\netcdf\ncmpi_get_att_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L87671)
- [`document\netcdf\ncmpi_get_att_ushort`](../../docs/core_catalog/bindings/document.lm2#L87676)

### Запись значений атрибутов

| Аргументы | Назначение и использование |
| --- | --- |
| `ncid`, `varid` | Идентификатор файла/группы и, при работе с данными, переменной. Суффиксы in/out различают источник и назначение копирования. |
| `name` | Имя объекта/атрибута или путь к файлу. При inq имя используется для поиска либо заполняется результатом, как указано в сигнатуре метода. |
| `xtype`, `datatype` | Тип хранимого или передаваемого значения. Аргументы с окончанием p возвращают идентификатор типа там, где метод его создаёт/запрашивает. |
| `len`, `op`, `value`, `nelems` | Исходные значения атрибута и их число. Для текстового атрибута длина задаётся в символах типа char, для численного — в элементах выбранного типа. |

- [`document\netcdf\NC_RO_put_att`](../../docs/core_catalog/bindings/document.lm2#L77413)
- [`document\netcdf\nc_put_att`](../../docs/core_catalog/bindings/document.lm2#L77320)
- [`document\netcdf\nc_put_att_double`](../../docs/core_catalog/bindings/document.lm2#L77325)
- [`document\netcdf\nc_put_att_float`](../../docs/core_catalog/bindings/document.lm2#L77330)
- [`document\netcdf\nc_put_att_int`](../../docs/core_catalog/bindings/document.lm2#L77335)
- [`document\netcdf\nc_put_att_long`](../../docs/core_catalog/bindings/document.lm2#L77340)
- [`document\netcdf\nc_put_att_longlong`](../../docs/core_catalog/bindings/document.lm2#L77345)
- [`document\netcdf\nc_put_att_schar`](../../docs/core_catalog/bindings/document.lm2#L77350)
- [`document\netcdf\nc_put_att_short`](../../docs/core_catalog/bindings/document.lm2#L77355)
- [`document\netcdf\nc_put_att_string`](../../docs/core_catalog/bindings/document.lm2#L78734)
- [`document\netcdf\nc_put_att_text`](../../docs/core_catalog/bindings/document.lm2#L78739)
- [`document\netcdf\nc_put_att_ubyte`](../../docs/core_catalog/bindings/document.lm2#L77360)
- [`document\netcdf\nc_put_att_uchar`](../../docs/core_catalog/bindings/document.lm2#L77365)
- [`document\netcdf\nc_put_att_uint`](../../docs/core_catalog/bindings/document.lm2#L77370)
- [`document\netcdf\nc_put_att_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L77375)
- [`document\netcdf\nc_put_att_ushort`](../../docs/core_catalog/bindings/document.lm2#L77380)
- [`document\netcdf\ncmpi_put_att`](../../docs/core_catalog/bindings/document.lm2#L85215)
- [`document\netcdf\ncmpi_put_att_double`](../../docs/core_catalog/bindings/document.lm2#L85145)
- [`document\netcdf\ncmpi_put_att_float`](../../docs/core_catalog/bindings/document.lm2#L85150)
- [`document\netcdf\ncmpi_put_att_int`](../../docs/core_catalog/bindings/document.lm2#L85155)
- [`document\netcdf\ncmpi_put_att_long`](../../docs/core_catalog/bindings/document.lm2#L85160)
- [`document\netcdf\ncmpi_put_att_longlong`](../../docs/core_catalog/bindings/document.lm2#L85165)
- [`document\netcdf\ncmpi_put_att_schar`](../../docs/core_catalog/bindings/document.lm2#L85170)
- [`document\netcdf\ncmpi_put_att_short`](../../docs/core_catalog/bindings/document.lm2#L85175)
- [`document\netcdf\ncmpi_put_att_text`](../../docs/core_catalog/bindings/document.lm2#L89448)
- [`document\netcdf\ncmpi_put_att_ubyte`](../../docs/core_catalog/bindings/document.lm2#L85180)
- [`document\netcdf\ncmpi_put_att_uchar`](../../docs/core_catalog/bindings/document.lm2#L85185)
- [`document\netcdf\ncmpi_put_att_uint`](../../docs/core_catalog/bindings/document.lm2#L85190)
- [`document\netcdf\ncmpi_put_att_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L85195)
- [`document\netcdf\ncmpi_put_att_ushort`](../../docs/core_catalog/bindings/document.lm2#L85200)

### Имена, типы и изменение атрибутов

| Аргументы | Назначение и использование |
| --- | --- |
| `ncid`, `varid`, `ncid_in`, `ncid_out`, `varid_in`, `varid_out`, `hid` | Идентификатор файла/группы и, при работе с данными, переменной. Суффиксы in/out различают источник и назначение копирования. |
| `name`, `newname` | Имя объекта/атрибута или путь к файлу. При inq имя используется для поиска либо заполняется результатом, как указано в сигнатуре метода. |
| `xtypep`, `xtype` | Тип хранимого или передаваемого значения. Аргументы с окончанием p возвращают идентификатор типа там, где метод его создаёт/запрашивает. |
| `xtypep`, `lenp`, `newname`, `attnum`, `idp`, `attrid`, `bufsize` | Индекс/ID, тип и длина атрибута либо новое имя при переименовании; bufsize ограничивает буфер отдельных универсальных интерфейсов. |

- [`document\netcdf\NC_RO_del_att`](../../docs/core_catalog/bindings/document.lm2#L76995)
- [`document\netcdf\NC_RO_rename_att`](../../docs/core_catalog/bindings/document.lm2#L78267)
- [`document\netcdf\cdl_hdr_inq_attr`](../../docs/core_catalog/bindings/document.lm2#L84244)
- [`document\netcdf\nc_copy_att`](../../docs/core_catalog/bindings/document.lm2#L78684)
- [`document\netcdf\nc_del_att`](../../docs/core_catalog/bindings/document.lm2#L77130)
- [`document\netcdf\nc_inq_att`](../../docs/core_catalog/bindings/document.lm2#L77675)
- [`document\netcdf\nc_inq_attid`](../../docs/core_catalog/bindings/document.lm2#L78153)
- [`document\netcdf\nc_inq_attlen`](../../docs/core_catalog/bindings/document.lm2#L78254)
- [`document\netcdf\nc_inq_attname`](../../docs/core_catalog/bindings/document.lm2#L76783)
- [`document\netcdf\nc_inq_atttype`](../../docs/core_catalog/bindings/document.lm2#L78290)
- [`document\netcdf\nc_rename_att`](../../docs/core_catalog/bindings/document.lm2#L78272)
- [`document\netcdf\ncattcopy`](../../docs/core_catalog/bindings/document.lm2#L78689)
- [`document\netcdf\ncattdel`](../../docs/core_catalog/bindings/document.lm2#L77145)
- [`document\netcdf\ncattget`](../../docs/core_catalog/bindings/document.lm2#L78241)
- [`document\netcdf\ncattinq`](../../docs/core_catalog/bindings/document.lm2#L77680)
- [`document\netcdf\ncattname`](../../docs/core_catalog/bindings/document.lm2#L76788)
- [`document\netcdf\ncattput`](../../docs/core_catalog/bindings/document.lm2#L77396)
- [`document\netcdf\ncattrename`](../../docs/core_catalog/bindings/document.lm2#L78277)
- [`document\netcdf\ncmpi_buffer_attach`](../../docs/core_catalog/bindings/document.lm2#L89514)
- [`document\netcdf\ncmpi_copy_att`](../../docs/core_catalog/bindings/document.lm2#L89147)
- [`document\netcdf\ncmpi_del_att`](../../docs/core_catalog/bindings/document.lm2#L84944)
- [`document\netcdf\ncmpi_inq_att`](../../docs/core_catalog/bindings/document.lm2#L86898)
- [`document\netcdf\ncmpi_inq_attid`](../../docs/core_catalog/bindings/document.lm2#L87603)
- [`document\netcdf\ncmpi_inq_attlen`](../../docs/core_catalog/bindings/document.lm2#L87689)
- [`document\netcdf\ncmpi_inq_attname`](../../docs/core_catalog/bindings/document.lm2#L84140)
- [`document\netcdf\ncmpi_inq_atttype`](../../docs/core_catalog/bindings/document.lm2#L87728)
- [`document\netcdf\ncmpi_rename_att`](../../docs/core_catalog/bindings/document.lm2#L87702)

[Все группы операторов](../operators.ru.md) · [Многомерные научные данные](document-netcdf.ru.md)
