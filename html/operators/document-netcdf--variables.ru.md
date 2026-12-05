# Описание переменных

Описание переменных — библиотеки netCDF и PnetCDF.

[Все группы операторов](../operators.ru.md) · [Многомерные научные данные](document-netcdf.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\netcdf`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| netCDF | [Справка](../../docs/core_catalog/bindings/scientific_formats_netcdf.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L83783) | Чтение и запись научных массивов, размерностей, переменных и метаданных. |
| PnetCDF | [Справка](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L93103) | Параллельный NetCDF предоставляет метаданные научных массивов и ввод-вывод через файловые дескрипторы с поддержкой MPI. |

<a id="purpose-variables"></a>
## Описание переменных

Переменную объявляют именем, типом и списком измерений. Её идентификатор затем используют для чтения, записи и настройки chunk, фильтров или заполнения; поиск имени возвращает отдельный код результата.

### Объявление, поиск и описание переменной

| Аргументы | Назначение и использование |
| --- | --- |
| `ncid`, `varid`, `hid` | Идентификатор файла/группы и, при работе с данными, переменной. Суффиксы in/out различают источник и назначение копирования. |
| `name` | Имя объекта/атрибута или путь к файлу. При inq имя используется для поиска либо заполняется результатом, как указано в сигнатуре метода. |
| `xtype`, `xtypep` | Тип хранимого или передаваемого значения. Аргументы с окончанием p возвращают идентификатор типа там, где метод его создаёт/запрашивает. |
| `dimidsp`, `ndims`, `ndimsp`, `dimids` | Измерение и его длина; переменная получает массив dimids из ndims элементов. Include_parents включает измерения родительских групп в запрос. |
| `varidp`, `dimidsp`, `xtypep`, `ndimsp`, `nattsp`, `nvars`, `varids` | Результаты поиска/описания переменной: ID, тип, размерности и число атрибутов; varids/nvars возвращают перечень переменных. |

- [`document\netcdf\NC_NOTNC4_inq_varids`](../../docs/core_catalog/bindings/document.lm2#L108430)
- [`document\netcdf\NC_RO_def_var`](../../docs/core_catalog/bindings/document.lm2#L108441)
- [`document\netcdf\NC_RO_rename_var`](../../docs/core_catalog/bindings/document.lm2#L108449)
- [`document\netcdf\cdl_hdr_inq_var`](../../docs/core_catalog/bindings/document.lm2#L108459)
- [`document\netcdf\nc_def_var`](../../docs/core_catalog/bindings/document.lm2#L108484)
- [`document\netcdf\nc_inq_var`](../../docs/core_catalog/bindings/document.lm2#L108653)
- [`document\netcdf\nc_inq_varid`](../../docs/core_catalog/bindings/document.lm2#L108668)
- [`document\netcdf\nc_inq_varids`](../../docs/core_catalog/bindings/document.lm2#L108669)
- [`document\netcdf\nc_inq_varname`](../../docs/core_catalog/bindings/document.lm2#L108670)
- [`document\netcdf\nc_inq_varnatts`](../../docs/core_catalog/bindings/document.lm2#L108671)
- [`document\netcdf\nc_inq_varndims`](../../docs/core_catalog/bindings/document.lm2#L108672)
- [`document\netcdf\nc_inq_vartype`](../../docs/core_catalog/bindings/document.lm2#L108673)
- [`document\netcdf\nc_rename_var`](../../docs/core_catalog/bindings/document.lm2#L108785)
- [`document\netcdf\ncmpi_def_var`](../../docs/core_catalog/bindings/document.lm2#L108932)
- [`document\netcdf\ncmpi_inq_var`](../../docs/core_catalog/bindings/document.lm2#L109226)
- [`document\netcdf\ncmpi_inq_varid`](../../docs/core_catalog/bindings/document.lm2#L109229)
- [`document\netcdf\ncmpi_inq_varname`](../../docs/core_catalog/bindings/document.lm2#L109230)
- [`document\netcdf\ncmpi_inq_varnatts`](../../docs/core_catalog/bindings/document.lm2#L109231)
- [`document\netcdf\ncmpi_inq_varndims`](../../docs/core_catalog/bindings/document.lm2#L109232)
- [`document\netcdf\ncmpi_inq_vartype`](../../docs/core_catalog/bindings/document.lm2#L109234)
- [`document\netcdf\ncmpi_rename_var`](../../docs/core_catalog/bindings/document.lm2#L109750)

<a id="example-capi_f5aee3a7923cf9c6"></a>
#### Пример: `document\netcdf\nc_inq_varid`

Поиск отсутствующего имени в корректном пустом наборе данных с проверкой NC_ENOTVAR.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: document\netcdf\netcdf\prepared\nc_inq_varid(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `arg_ncid` | Открытый набор данных NetCDF, принадлежащий примеру и не содержащий переменных. |
| `arg_name` | Доступная для чтения строка `missing_variable` с завершающим NUL. |
| `arg_varidp` | Доступная для записи выходная ячейка нативного `int`; при статусе `NC_ENOTVAR` её значение не используется. |

Условия примера:

- Используйте новый набор без записи на диск, если это поддерживается, либо изолированный временный набор. Перед поиском проверьте успешность создания.
- Набор данных должен оставаться открытым до завершения запроса. После проверки закройте его через `nc_close`.

В проверке примера ожидается: `-49`.

[Пример на LMX](../../docs/core_catalog/bindings/scientific_formats_netcdf.help.lmx#L57) · [Тест на LMX](../../docs/core_catalog/bindings/scientific_formats_netcdf.help.lmx#L73)

<a id="example-capi_8896a1fa5c62cfff"></a>
#### Пример: `document\netcdf\ncmpi_inq_varid`

Запрос отсутствующей переменной в корректном пустом наборе PnetCDF с проверкой NC_ENOTVAR.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: document\netcdf\pnetcdf\prepared\ncmpi_inq_varid(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `arg_ncid` | Идентификатор открытого файла PnetCDF для пустого набора данных, подготовленного примером. |
| `arg_name` | Доступное для чтения имя `missing_variable` с завершающим NUL. |
| `arg_varidp` | Доступная для записи ячейка `int`; её значение игнорируется при ожидаемой ошибке. |

Условия примера:

- Инициализируйте подключённый runtime MPI и создайте или откройте изолированный набор через `MPI_COMM_SELF` либо согласованную проверку с одним процессом MPI.
- Создание и закрытие файла соблюдают требования коллективных операций MPI. Запрос метаданных выполняется только после получения корректного идентификатора файла.
- Пример владеет набором данных и временем жизни MPI. Закройте набор до завершения MPI.

В проверке примера ожидается: `-49`.

[Пример на LMX](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.help.lmx#L54) · [Тест на LMX](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.help.lmx#L70)

### Размещение, заполнение и фильтры

| Аргументы | Назначение и использование |
| --- | --- |
| `ncid`, `varid`, `ncid_in`, `ncid_out` | Идентификатор файла/группы и, при работе с данными, переменной. Суффиксы in/out различают источник и назначение копирования. |
| `name` | Имя объекта/атрибута или путь к файлу. При inq имя используется для поиска либо заполняется результатом, как указано в сигнатуре метода. |
| `xtype`, `typeid1` | Тип хранимого или передаваемого значения. Аргументы с окончанием p возвращают идентификатор типа там, где метод его создаёт/запрашивает. |
| `nparams`, `id`, `params`, `filterids`, `nfilters`, `size`, `nelems`, `preemption` | Ёмкость и число элементов chunk cache, политика вытеснения, выравнивание или фильтр с массивом параметров. Inq получает текущие настройки, set/def задаёт новые. |
| `no_fill`, `fill_value`, `chunksizesp`, `storage`, `shuffle`, `deflate`, `deflate_level`, `endian` | Способ размещения и размеры chunk, заполнение, фильтры, порядок байтов и квантование. Fill_value имеет тип переменной. |

- [`document\netcdf\NC_NOOP_inq_var_filter_ids`](../../docs/core_catalog/bindings/document.lm2#L108396)
- [`document\netcdf\NC_NOOP_inq_var_filter_info`](../../docs/core_catalog/bindings/document.lm2#L108397)
- [`document\netcdf\NC_NOTNC4_def_var_chunking`](../../docs/core_catalog/bindings/document.lm2#L108404)
- [`document\netcdf\NC_NOTNC4_def_var_deflate`](../../docs/core_catalog/bindings/document.lm2#L108405)
- [`document\netcdf\NC_NOTNC4_def_var_endian`](../../docs/core_catalog/bindings/document.lm2#L108406)
- [`document\netcdf\NC_NOTNC4_def_var_filter`](../../docs/core_catalog/bindings/document.lm2#L108407)
- [`document\netcdf\NC_NOTNC4_def_var_fletcher32`](../../docs/core_catalog/bindings/document.lm2#L108408)
- [`document\netcdf\NC_NOTNC4_def_var_quantize`](../../docs/core_catalog/bindings/document.lm2#L108409)
- [`document\netcdf\NC_NOTNC4_inq_var_filter_ids`](../../docs/core_catalog/bindings/document.lm2#L108427)
- [`document\netcdf\NC_NOTNC4_inq_var_filter_info`](../../docs/core_catalog/bindings/document.lm2#L108428)
- [`document\netcdf\NC_NOTNC4_inq_var_quantize`](../../docs/core_catalog/bindings/document.lm2#L108429)
- [`document\netcdf\NC_NOTNC4_set_var_chunk_cache`](../../docs/core_catalog/bindings/document.lm2#L108436)
- [`document\netcdf\NC_NOTNC4_var_par_access`](../../docs/core_catalog/bindings/document.lm2#L108437)
- [`document\netcdf\NC_RO_def_var_fill`](../../docs/core_catalog/bindings/document.lm2#L108442)
- [`document\netcdf\nc_copy_var`](../../docs/core_catalog/bindings/document.lm2#L108473)
- [`document\netcdf\nc_def_var_blosc`](../../docs/core_catalog/bindings/document.lm2#L108485)
- [`document\netcdf\nc_def_var_bzip2`](../../docs/core_catalog/bindings/document.lm2#L108486)
- [`document\netcdf\nc_def_var_chunking`](../../docs/core_catalog/bindings/document.lm2#L108487)
- [`document\netcdf\nc_def_var_deflate`](../../docs/core_catalog/bindings/document.lm2#L108488)
- [`document\netcdf\nc_def_var_endian`](../../docs/core_catalog/bindings/document.lm2#L108489)
- [`document\netcdf\nc_def_var_fill`](../../docs/core_catalog/bindings/document.lm2#L108490)
- [`document\netcdf\nc_def_var_filter`](../../docs/core_catalog/bindings/document.lm2#L108491)
- [`document\netcdf\nc_def_var_fletcher32`](../../docs/core_catalog/bindings/document.lm2#L108492)
- [`document\netcdf\nc_def_var_quantize`](../../docs/core_catalog/bindings/document.lm2#L108493)
- [`document\netcdf\nc_def_var_szip`](../../docs/core_catalog/bindings/document.lm2#L108494)
- [`document\netcdf\nc_def_var_zstandard`](../../docs/core_catalog/bindings/document.lm2#L108495)
- [`document\netcdf\nc_inq_type_equal`](../../docs/core_catalog/bindings/document.lm2#L108646)
- [`document\netcdf\nc_inq_var_blosc`](../../docs/core_catalog/bindings/document.lm2#L108654)
- [`document\netcdf\nc_inq_var_bzip2`](../../docs/core_catalog/bindings/document.lm2#L108655)
- [`document\netcdf\nc_inq_var_chunking`](../../docs/core_catalog/bindings/document.lm2#L108656)
- [`document\netcdf\nc_inq_var_deflate`](../../docs/core_catalog/bindings/document.lm2#L108657)
- [`document\netcdf\nc_inq_var_endian`](../../docs/core_catalog/bindings/document.lm2#L108658)
- [`document\netcdf\nc_inq_var_fill`](../../docs/core_catalog/bindings/document.lm2#L108659)
- [`document\netcdf\nc_inq_var_filter`](../../docs/core_catalog/bindings/document.lm2#L108660)
- [`document\netcdf\nc_inq_var_filter_ids`](../../docs/core_catalog/bindings/document.lm2#L108661)
- [`document\netcdf\nc_inq_var_filter_info`](../../docs/core_catalog/bindings/document.lm2#L108662)
- [`document\netcdf\nc_inq_var_fletcher32`](../../docs/core_catalog/bindings/document.lm2#L108663)
- [`document\netcdf\nc_inq_var_quantize`](../../docs/core_catalog/bindings/document.lm2#L108664)
- [`document\netcdf\nc_inq_var_szip`](../../docs/core_catalog/bindings/document.lm2#L108665)
- [`document\netcdf\nc_inq_var_zstandard`](../../docs/core_catalog/bindings/document.lm2#L108666)
- [`document\netcdf\nc_set_var_chunk_cache`](../../docs/core_catalog/bindings/document.lm2#L108793)
- [`document\netcdf\nc_var_par_access`](../../docs/core_catalog/bindings/document.lm2#L108797)
- [`document\netcdf\ncmpi_def_var_fill`](../../docs/core_catalog/bindings/document.lm2#L108933)
- [`document\netcdf\ncmpi_fill_var_rec`](../../docs/core_catalog/bindings/document.lm2#L108938)
- [`document\netcdf\ncmpi_inq_num_fix_vars`](../../docs/core_catalog/bindings/document.lm2#L109218)
- [`document\netcdf\ncmpi_inq_num_rec_vars`](../../docs/core_catalog/bindings/document.lm2#L109219)
- [`document\netcdf\ncmpi_inq_var_fill`](../../docs/core_catalog/bindings/document.lm2#L109227)
- [`document\netcdf\ncmpi_inq_varoffset`](../../docs/core_catalog/bindings/document.lm2#L109233)
- [`document\netcdf\ncvardef`](../../docs/core_catalog/bindings/document.lm2#L109767)
- [`document\netcdf\ncvarid`](../../docs/core_catalog/bindings/document.lm2#L109772)

[Все группы операторов](../operators.ru.md) · [Многомерные научные данные](document-netcdf.ru.md)
