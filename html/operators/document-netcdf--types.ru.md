# Типы и составные значения

Типы и составные значения — библиотека netCDF.

[Все группы операторов](../operators.ru.md) · [Многомерные научные данные](document-netcdf.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\netcdf`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| netCDF | [Справка](../../docs/core_catalog/bindings/scientific_formats_netcdf.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L83783) | Чтение и запись научных массивов, размерностей, переменных и метаданных. |

<a id="purpose-types"></a>
## Типы и составные значения

Пользовательские типы описывают compound, enum, opaque и значения переменной длины. Тип задают до объявления использующих его переменных; запросы возвращают размер и состав описания.

### Составные типы и поля

| Аргументы | Назначение и использование |
| --- | --- |
| `ncid` | Идентификатор файла/группы и, при работе с данными, переменной. Суффиксы in/out различают источник и назначение копирования. |
| `name` | Имя объекта/атрибута или путь к файлу. При inq имя используется для поиска либо заполняется результатом, как указано в сигнатуре метода. |
| `xtype`, `xtypeid`, `typeidp` | Тип хранимого или передаваемого значения. Аргументы с окончанием p возвращают идентификатор типа там, где метод его создаёт/запрашивает. |
| `fieldid`, `sizep`, `nfieldsp`, `field_typeid`, `field_typeidp`, `offset`, `offsetp`, `dim_sizes` | Размер compound, номер/тип поля, его байтовое смещение и форма array-поля. Def/insert получает описание, inq возвращает его через соответствующие места. |

- [`document\netcdf\NC_NOTNC4_def_compound`](../../docs/core_catalog/bindings/document.lm2#L108400)
- [`document\netcdf\NC_NOTNC4_inq_compound_field`](../../docs/core_catalog/bindings/document.lm2#L108413)
- [`document\netcdf\NC_NOTNC4_inq_compound_fieldindex`](../../docs/core_catalog/bindings/document.lm2#L108414)
- [`document\netcdf\NC_NOTNC4_insert_array_compound`](../../docs/core_catalog/bindings/document.lm2#L108431)
- [`document\netcdf\NC_NOTNC4_insert_compound`](../../docs/core_catalog/bindings/document.lm2#L108432)
- [`document\netcdf\nc_def_compound`](../../docs/core_catalog/bindings/document.lm2#L108478)
- [`document\netcdf\nc_inq_compound`](../../docs/core_catalog/bindings/document.lm2#L108609)
- [`document\netcdf\nc_inq_compound_field`](../../docs/core_catalog/bindings/document.lm2#L108610)
- [`document\netcdf\nc_inq_compound_fielddim_sizes`](../../docs/core_catalog/bindings/document.lm2#L108611)
- [`document\netcdf\nc_inq_compound_fieldindex`](../../docs/core_catalog/bindings/document.lm2#L108612)
- [`document\netcdf\nc_inq_compound_fieldname`](../../docs/core_catalog/bindings/document.lm2#L108613)
- [`document\netcdf\nc_inq_compound_fieldndims`](../../docs/core_catalog/bindings/document.lm2#L108614)
- [`document\netcdf\nc_inq_compound_fieldoffset`](../../docs/core_catalog/bindings/document.lm2#L108615)
- [`document\netcdf\nc_inq_compound_fieldtype`](../../docs/core_catalog/bindings/document.lm2#L108616)
- [`document\netcdf\nc_inq_compound_name`](../../docs/core_catalog/bindings/document.lm2#L108617)
- [`document\netcdf\nc_inq_compound_nfields`](../../docs/core_catalog/bindings/document.lm2#L108618)
- [`document\netcdf\nc_inq_compound_size`](../../docs/core_catalog/bindings/document.lm2#L108619)
- [`document\netcdf\nc_insert_array_compound`](../../docs/core_catalog/bindings/document.lm2#L108675)
- [`document\netcdf\nc_insert_compound`](../../docs/core_catalog/bindings/document.lm2#L108676)
- [`document\netcdf\ncaux_abort_compound`](../../docs/core_catalog/bindings/document.lm2#L108806)
- [`document\netcdf\ncaux_begin_compound`](../../docs/core_catalog/bindings/document.lm2#L108808)
- [`document\netcdf\ncaux_end_compound`](../../docs/core_catalog/bindings/document.lm2#L108813)

### Перечисления

| Аргументы | Назначение и использование |
| --- | --- |
| `ncid` | Идентификатор файла/группы и, при работе с данными, переменной. Суффиксы in/out различают источник и назначение копирования. |
| `name` | Имя объекта/атрибута или путь к файлу. При inq имя используется для поиска либо заполняется результатом, как указано в сигнатуре метода. |
| `xtype`, `typeidp`, `base_typeid`, `base_nc_typep` | Тип хранимого или передаваемого значения. Аргументы с окончанием p возвращают идентификатор типа там, где метод его создаёт/запрашивает. |
| `value`, `base_typeid`, `base_nc_typep`, `base_sizep`, `num_membersp`, `identifier`, `idx` | Базовый целочисленный тип enum, имя и значение элемента либо его индекс. Запросы отдельно возвращают размер базового типа и число элементов. |

- [`document\netcdf\NC_NOTNC4_def_enum`](../../docs/core_catalog/bindings/document.lm2#L108401)
- [`document\netcdf\NC_NOTNC4_inq_enum_ident`](../../docs/core_catalog/bindings/document.lm2#L108416)
- [`document\netcdf\NC_NOTNC4_inq_enum_member`](../../docs/core_catalog/bindings/document.lm2#L108417)
- [`document\netcdf\NC_NOTNC4_insert_enum`](../../docs/core_catalog/bindings/document.lm2#L108433)
- [`document\netcdf\nc_def_enum`](../../docs/core_catalog/bindings/document.lm2#L108480)
- [`document\netcdf\nc_inq_enum`](../../docs/core_catalog/bindings/document.lm2#L108625)
- [`document\netcdf\nc_inq_enum_ident`](../../docs/core_catalog/bindings/document.lm2#L108626)
- [`document\netcdf\nc_inq_enum_member`](../../docs/core_catalog/bindings/document.lm2#L108627)
- [`document\netcdf\nc_insert_enum`](../../docs/core_catalog/bindings/document.lm2#L108677)

### Переменная длина и opaque-значения

| Аргументы | Назначение и использование |
| --- | --- |
| `ncid` | Идентификатор файла/группы и, при работе с данными, переменной. Суффиксы in/out различают источник и назначение копирования. |
| `name` | Имя объекта/атрибута или путь к файлу. При inq имя используется для поиска либо заполняется результатом, как указано в сигнатуре метода. |
| `xtype`, `xtypep`, `base_typeid`, `base_nc_typep` | Тип хранимого или передаваемого значения. Аргументы с окончанием p возвращают идентификатор типа там, где метод его создаёт/запрашивает. |
| `size`, `sizep`, `vl`, `vlens`, `nelems`, `datum_sizep` | Размер opaque-типа или значения переменной длины. Vl/vlens задаёт одно значение или массив таких значений; nelems — число элементов массива. |

- [`document\netcdf\NC_NOTNC4_def_opaque`](../../docs/core_catalog/bindings/document.lm2#L108403)
- [`document\netcdf\NC_NOTNC4_def_vlen`](../../docs/core_catalog/bindings/document.lm2#L108410)
- [`document\netcdf\nc_def_opaque`](../../docs/core_catalog/bindings/document.lm2#L108482)
- [`document\netcdf\nc_def_vlen`](../../docs/core_catalog/bindings/document.lm2#L108496)
- [`document\netcdf\nc_free_vlen`](../../docs/core_catalog/bindings/document.lm2#L108504)
- [`document\netcdf\nc_free_vlens`](../../docs/core_catalog/bindings/document.lm2#L108505)
- [`document\netcdf\nc_inq_opaque`](../../docs/core_catalog/bindings/document.lm2#L108643)
- [`document\netcdf\nc_inq_vlen`](../../docs/core_catalog/bindings/document.lm2#L108674)

### Копирование и освобождение значений

| Аргументы | Назначение и использование |
| --- | --- |
| `ncid` | Идентификатор файла/группы и, при работе с данными, переменной. Суффиксы in/out различают источник и назначение копирования. |
| `xtype`, `xtypeid` | Тип хранимого или передаваемого значения. Аргументы с окончанием p возвращают идентификатор типа там, где метод его создаёт/запрашивает. |
| `memory`, `count`, `nelems`, `copy`, `copyp`, `data` | Массив значений с числом элементов для глубокого копирования/освобождения. Copyp получает новый буфер; тип позволяет обработать вложенные строки и variable-length значения. |

- [`document\netcdf\nc_copy_data`](../../docs/core_catalog/bindings/document.lm2#L108471) — Скопировать вектор значений произвольного типа.
- [`document\netcdf\nc_copy_data_all`](../../docs/core_catalog/bindings/document.lm2#L108472)
- [`document\netcdf\nc_free_string`](../../docs/core_catalog/bindings/document.lm2#L108503)
- [`document\netcdf\nc_reclaim_data`](../../docs/core_catalog/bindings/document.lm2#L108779)
- [`document\netcdf\nc_reclaim_data_all`](../../docs/core_catalog/bindings/document.lm2#L108780)
- [`document\netcdf\ncaux_copy_data`](../../docs/core_catalog/bindings/document.lm2#L108810)
- [`document\netcdf\ncaux_copy_data_all`](../../docs/core_catalog/bindings/document.lm2#L108811)
- [`document\netcdf\ncaux_reclaim_data`](../../docs/core_catalog/bindings/document.lm2#L108832)
- [`document\netcdf\ncaux_reclaim_data_all`](../../docs/core_catalog/bindings/document.lm2#L108833)

### Поиск, размеры и выравнивание типа

| Аргументы | Назначение и использование |
| --- | --- |
| `ncid` | Идентификатор файла/группы и, при работе с данными, переменной. Суффиксы in/out различают источник и назначение копирования. |
| `name` | Имя объекта/атрибута или путь к файлу. При inq имя используется для поиска либо заполняется результатом, как указано в сигнатуре метода. |
| `xtype`, `typeidp`, `base_nc_typep`, `datatype` | Тип хранимого или передаваемого значения. Аргументы с окончанием p возвращают идентификатор типа там, где метод его создаёт/запрашивает. |
| `size`, `nfieldsp`, `classp`, `ntypes`, `typeids`, `basetypep`, `alignp`, `datatype` | Места для размера, класса, базового типа и выравнивания; typeids/ntypes возвращают перечень пользовательских типов. |

- [`document\netcdf\NC_NOTNC4_inq_typeid`](../../docs/core_catalog/bindings/document.lm2#L108424)
- [`document\netcdf\NC_NOTNC4_inq_typeids`](../../docs/core_catalog/bindings/document.lm2#L108425)
- [`document\netcdf\NC_NOTNC4_inq_user_type`](../../docs/core_catalog/bindings/document.lm2#L108426)
- [`document\netcdf\nc_inq_type`](../../docs/core_catalog/bindings/document.lm2#L108645)
- [`document\netcdf\nc_inq_typeid`](../../docs/core_catalog/bindings/document.lm2#L108647)
- [`document\netcdf\nc_inq_typeids`](../../docs/core_catalog/bindings/document.lm2#L108648)
- [`document\netcdf\nc_inq_user_type`](../../docs/core_catalog/bindings/document.lm2#L108652)
- [`document\netcdf\ncaux_inq_any_type`](../../docs/core_catalog/bindings/document.lm2#L108819)
- [`document\netcdf\ncaux_type_alignment`](../../docs/core_catalog/bindings/document.lm2#L108834)
- [`document\netcdf\nctypelen`](../../docs/core_catalog/bindings/document.lm2#L109766)

[Все группы операторов](../operators.ru.md) · [Многомерные научные данные](document-netcdf.ru.md)
