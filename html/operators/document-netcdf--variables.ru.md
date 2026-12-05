# Описание переменных

Описание переменных — библиотеки netCDF и PnetCDF.

[Все группы операторов](../operators.ru.md) · [Многомерные научные данные](document-netcdf.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\netcdf`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| netCDF | [Справка](../../docs/core_catalog/bindings/scientific_formats_netcdf.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3) | Чтение и запись научных массивов, размерностей, переменных и метаданных. |
| PnetCDF | [Справка](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3) | Параллельный NetCDF предоставляет метаданные научных массивов и ввод-вывод через файловые дескрипторы с поддержкой MPI. |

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

- [`document\netcdf\NC_NOTNC4_inq_varids`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L5467)
- [`document\netcdf\NC_RO_def_var`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L5639)
- [`document\netcdf\NC_RO_rename_var`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L5761)
- [`document\netcdf\cdl_hdr_inq_var`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L8423)
- [`document\netcdf\nc_def_var`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L6144)
- [`document\netcdf\nc_inq_var`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L8698)
- [`document\netcdf\nc_inq_varid`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L8929)
- [`document\netcdf\nc_inq_varids`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L8943)
- [`document\netcdf\nc_inq_varname`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L8957)
- [`document\netcdf\nc_inq_varnatts`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L8971)
- [`document\netcdf\nc_inq_varndims`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L8985)
- [`document\netcdf\nc_inq_vartype`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L8999)
- [`document\netcdf\nc_rename_var`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L10769)
- [`document\netcdf\ncmpi_def_var`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L9943)
- [`document\netcdf\ncmpi_inq_var`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L14675)
- [`document\netcdf\ncmpi_inq_varid`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L14722)
- [`document\netcdf\ncmpi_inq_varname`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L14736)
- [`document\netcdf\ncmpi_inq_varnatts`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L14750)
- [`document\netcdf\ncmpi_inq_varndims`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L14764)
- [`document\netcdf\ncmpi_inq_vartype`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L14792)
- [`document\netcdf\ncmpi_rename_var`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L23504)

<a id="example-capi_f5aee3a7923cf9c6"></a>
#### Пример: `document\netcdf\nc_inq_varid`

Поиск отсутствующего имени в корректном пустом наборе данных с проверкой NC_ENOTVAR.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_scientific_formats_netcdf\capi_f5aee3a7923cf9c6(request := activeRequest)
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

[Пример на LMX](../../docs/core_catalog/bindings/scientific_formats_netcdf.help.lmx#L55) · [Тест на LMX](../../docs/core_catalog/bindings/scientific_formats_netcdf.help.lmx#L72)

<a id="example-capi_8896a1fa5c62cfff"></a>
#### Пример: `document\netcdf\ncmpi_inq_varid`

Запрос отсутствующей переменной в корректном пустом наборе PnetCDF с проверкой NC_ENOTVAR.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_scientific_formats_pnetcdf\capi_8896a1fa5c62cfff(request := activeRequest)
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

[Пример на LMX](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.help.lmx#L52) · [Тест на LMX](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.help.lmx#L69)

### Размещение, заполнение и фильтры

| Аргументы | Назначение и использование |
| --- | --- |
| `ncid`, `varid`, `ncid_in`, `ncid_out` | Идентификатор файла/группы и, при работе с данными, переменной. Суффиксы in/out различают источник и назначение копирования. |
| `name` | Имя объекта/атрибута или путь к файлу. При inq имя используется для поиска либо заполняется результатом, как указано в сигнатуре метода. |
| `xtype`, `typeid1` | Тип хранимого или передаваемого значения. Аргументы с окончанием p возвращают идентификатор типа там, где метод его создаёт/запрашивает. |
| `nparams`, `id`, `params`, `filterids`, `nfilters`, `size`, `nelems`, `preemption` | Ёмкость и число элементов chunk cache, политика вытеснения, выравнивание или фильтр с массивом параметров. Inq получает текущие настройки, set/def задаёт новые. |
| `no_fill`, `fill_value`, `chunksizesp`, `storage`, `shuffle`, `deflate`, `deflate_level`, `endian` | Способ размещения и размеры chunk, заполнение, фильтры, порядок байтов и квантование. Fill_value имеет тип переменной. |

- [`document\netcdf\NC_NOOP_inq_var_filter_ids`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L4948)
- [`document\netcdf\NC_NOOP_inq_var_filter_info`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L4963)
- [`document\netcdf\NC_NOTNC4_def_var_chunking`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L5076)
- [`document\netcdf\NC_NOTNC4_def_var_deflate`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L5091)
- [`document\netcdf\NC_NOTNC4_def_var_endian`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L5107)
- [`document\netcdf\NC_NOTNC4_def_var_filter`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L5121)
- [`document\netcdf\NC_NOTNC4_def_var_fletcher32`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L5137)
- [`document\netcdf\NC_NOTNC4_def_var_quantize`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L5151)
- [`document\netcdf\NC_NOTNC4_inq_var_filter_ids`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L5421)
- [`document\netcdf\NC_NOTNC4_inq_var_filter_info`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L5436)
- [`document\netcdf\NC_NOTNC4_inq_var_quantize`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L5452)
- [`document\netcdf\NC_NOTNC4_set_var_chunk_cache`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L5559)
- [`document\netcdf\NC_NOTNC4_var_par_access`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L5575)
- [`document\netcdf\NC_RO_def_var_fill`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L5656)
- [`document\netcdf\nc_copy_var`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L5981)
- [`document\netcdf\nc_def_var_blosc`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L6161)
- [`document\netcdf\nc_def_var_bzip2`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L6178)
- [`document\netcdf\nc_def_var_chunking`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L6192)
- [`document\netcdf\nc_def_var_deflate`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L6207)
- [`document\netcdf\nc_def_var_endian`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L6223)
- [`document\netcdf\nc_def_var_fill`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L6237)
- [`document\netcdf\nc_def_var_filter`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L6252)
- [`document\netcdf\nc_def_var_fletcher32`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L6268)
- [`document\netcdf\nc_def_var_quantize`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L6282)
- [`document\netcdf\nc_def_var_szip`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L6297)
- [`document\netcdf\nc_def_var_zstandard`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L6312)
- [`document\netcdf\nc_inq_type_equal`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L8595)
- [`document\netcdf\nc_inq_var_blosc`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L8716)
- [`document\netcdf\nc_inq_var_bzip2`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L8734)
- [`document\netcdf\nc_inq_var_chunking`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L8749)
- [`document\netcdf\nc_inq_var_deflate`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L8764)
- [`document\netcdf\nc_inq_var_endian`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L8780)
- [`document\netcdf\nc_inq_var_fill`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L8794)
- [`document\netcdf\nc_inq_var_filter`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L8809)
- [`document\netcdf\nc_inq_var_filter_ids`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L8825)
- [`document\netcdf\nc_inq_var_filter_info`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L8840)
- [`document\netcdf\nc_inq_var_fletcher32`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L8856)
- [`document\netcdf\nc_inq_var_quantize`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L8870)
- [`document\netcdf\nc_inq_var_szip`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L8885)
- [`document\netcdf\nc_inq_var_zstandard`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L8900)
- [`document\netcdf\nc_set_var_chunk_cache`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L10874)
- [`document\netcdf\nc_var_par_access`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L10926)
- [`document\netcdf\ncmpi_def_var_fill`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L9960)
- [`document\netcdf\ncmpi_fill_var_rec`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L10026)
- [`document\netcdf\ncmpi_inq_num_fix_vars`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L14569)
- [`document\netcdf\ncmpi_inq_num_rec_vars`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L14582)
- [`document\netcdf\ncmpi_inq_var_fill`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L14693)
- [`document\netcdf\ncmpi_inq_varoffset`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L14778)
- [`document\netcdf\ncvardef`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L11820)
- [`document\netcdf\ncvarid`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L11902)

[Все группы операторов](../operators.ru.md) · [Многомерные научные данные](document-netcdf.ru.md)
