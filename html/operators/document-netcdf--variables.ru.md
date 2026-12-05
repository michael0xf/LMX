# Описание переменных

Описание переменных — библиотеки netCDF и PnetCDF.

[Все группы операторов](../operators.ru.md) · [Многомерные научные данные](document-netcdf.ru.md)

Группа: `document\netcdf`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| netCDF | [Справка](../../docs/core_catalog/bindings/scientific_formats_netcdf.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3) | Чтение и запись научных массивов, размерностей, переменных и метаданных. |
| PnetCDF | [Справка](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3) | Параллельный NetCDF предоставляет метаданные научных массивов и ввод-вывод через файловые дескрипторы с поддержкой MPI. |

<a id="purpose-variables"></a>
## Описание переменных

Переменную объявляют именем, типом и списком измерений. Её идентификатор затем используют для чтения, записи и настройки chunk, фильтров или заполнения; поиск имени возвращает отдельный код результата.

### Объявление, поиск и описание переменной

- `document\netcdf\NC_NOTNC4_inq_varids`
- `document\netcdf\NC_RO_def_var`
- `document\netcdf\NC_RO_rename_var`
- `document\netcdf\cdl_hdr_inq_var`
- `document\netcdf\nc_def_var`
- `document\netcdf\nc_inq_var`
- `document\netcdf\nc_inq_varid`
- `document\netcdf\nc_inq_varids`
- `document\netcdf\nc_inq_varname`
- `document\netcdf\nc_inq_varnatts`
- `document\netcdf\nc_inq_varndims`
- `document\netcdf\nc_inq_vartype`
- `document\netcdf\nc_rename_var`
- `document\netcdf\ncmpi_def_var`
- `document\netcdf\ncmpi_inq_var`
- `document\netcdf\ncmpi_inq_varid`
- `document\netcdf\ncmpi_inq_varname`
- `document\netcdf\ncmpi_inq_varnatts`
- `document\netcdf\ncmpi_inq_varndims`
- `document\netcdf\ncmpi_inq_vartype`
- `document\netcdf\ncmpi_rename_var`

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

- `document\netcdf\NC_NOOP_inq_var_filter_ids`
- `document\netcdf\NC_NOOP_inq_var_filter_info`
- `document\netcdf\NC_NOTNC4_def_var_chunking`
- `document\netcdf\NC_NOTNC4_def_var_deflate`
- `document\netcdf\NC_NOTNC4_def_var_endian`
- `document\netcdf\NC_NOTNC4_def_var_filter`
- `document\netcdf\NC_NOTNC4_def_var_fletcher32`
- `document\netcdf\NC_NOTNC4_def_var_quantize`
- `document\netcdf\NC_NOTNC4_inq_var_filter_ids`
- `document\netcdf\NC_NOTNC4_inq_var_filter_info`
- `document\netcdf\NC_NOTNC4_inq_var_quantize`
- `document\netcdf\NC_NOTNC4_set_var_chunk_cache`
- `document\netcdf\NC_NOTNC4_var_par_access`
- `document\netcdf\NC_RO_def_var_fill`
- `document\netcdf\nc_copy_var`
- `document\netcdf\nc_def_var_blosc`
- `document\netcdf\nc_def_var_bzip2`
- `document\netcdf\nc_def_var_chunking`
- `document\netcdf\nc_def_var_deflate`
- `document\netcdf\nc_def_var_endian`
- `document\netcdf\nc_def_var_fill`
- `document\netcdf\nc_def_var_filter`
- `document\netcdf\nc_def_var_fletcher32`
- `document\netcdf\nc_def_var_quantize`
- `document\netcdf\nc_def_var_szip`
- `document\netcdf\nc_def_var_zstandard`
- `document\netcdf\nc_inq_type_equal`
- `document\netcdf\nc_inq_var_blosc`
- `document\netcdf\nc_inq_var_bzip2`
- `document\netcdf\nc_inq_var_chunking`
- `document\netcdf\nc_inq_var_deflate`
- `document\netcdf\nc_inq_var_endian`
- `document\netcdf\nc_inq_var_fill`
- `document\netcdf\nc_inq_var_filter`
- `document\netcdf\nc_inq_var_filter_ids`
- `document\netcdf\nc_inq_var_filter_info`
- `document\netcdf\nc_inq_var_fletcher32`
- `document\netcdf\nc_inq_var_quantize`
- `document\netcdf\nc_inq_var_szip`
- `document\netcdf\nc_inq_var_zstandard`
- `document\netcdf\nc_set_var_chunk_cache`
- `document\netcdf\nc_var_par_access`
- `document\netcdf\ncmpi_def_var_fill`
- `document\netcdf\ncmpi_fill_var_rec`
- `document\netcdf\ncmpi_inq_num_fix_vars`
- `document\netcdf\ncmpi_inq_num_rec_vars`
- `document\netcdf\ncmpi_inq_var_fill`
- `document\netcdf\ncmpi_inq_varoffset`
- `document\netcdf\ncvardef`
- `document\netcdf\ncvarid`

[Все группы операторов](../operators.ru.md) · [Многомерные научные данные](document-netcdf.ru.md)
