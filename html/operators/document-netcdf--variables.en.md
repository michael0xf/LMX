# Variable definitions

Variable definitions — the netCDF and PnetCDF libraries.

[All operator groups](../operators.en.md) · [Multidimensional scientific data](document-netcdf.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document\netcdf`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| netCDF | [Help](../../docs/core_catalog/bindings/scientific_formats_netcdf.help.lmx) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L83783) | Reading and writing scientific arrays, dimensions, variables and metadata. |
| PnetCDF | [Help](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.help.lmx) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L93103) | Parallel NetCDF exposes scientific-array metadata and I/O through MPI-aware file handles. |

<a id="purpose-variables"></a>
## Variable definitions

Declare a variable with a name, type and dimension list. Its identifier is then used for reading, writing and chunk, filter or fill settings; name lookup returns its own status code.

### Defining, finding and describing variables

| Arguments | Meaning and use |
| --- | --- |
| `ncid`, `varid`, `hid` | A file/group ID and, for data operations, a variable ID. In/out suffixes distinguish copy source and destination. |
| `name` | An object/attribute name or file path. For inq operations, a name is either a lookup key or a returned value as defined by the method signature. |
| `xtype`, `xtypep` | The stored/transferred value’s type. Arguments ending in p return a type ID where the method creates or queries one. |
| `dimidsp`, `ndims`, `ndimsp`, `dimids` | A dimension and its length; a variable receives ndims entries in dimids. Include_parents includes parent-group dimensions in a query. |
| `varidp`, `dimidsp`, `xtypep`, `ndimsp`, `nattsp`, `nvars`, `varids` | Variable lookup/description outputs: ID, datatype, dimensions and attribute count; varids/nvars returns the variable list. |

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
#### Example: `document\netcdf\nc_inq_varid`

Look up a name that is absent from a valid empty dataset and check NC_ENOTVAR.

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

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `arg_ncid` | An open, fixture-owned NetCDF dataset containing no variables. |
| `arg_name` | A readable NUL-terminated string named missing_variable. |
| `arg_varidp` | A writable native int output slot; do not consume its value when the status is NC_ENOTVAR. |

Conditions of this example:

- Use a fresh diskless dataset where supported, or an isolated temporary dataset; verify creation before the lookup.
- Keep the dataset open through the request and close it with nc_close after the test.

The example check expects: `-49`.

[LMX example](../../docs/core_catalog/bindings/scientific_formats_netcdf.help.lmx#L57) · [LMX test](../../docs/core_catalog/bindings/scientific_formats_netcdf.help.lmx#L73)

<a id="example-capi_8896a1fa5c62cfff"></a>
#### Example: `document\netcdf\ncmpi_inq_varid`

Query a missing variable in a valid empty PnetCDF dataset and check NC_ENOTVAR.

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

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `arg_ncid` | An open PnetCDF file ID for an empty dataset prepared by the fixture. |
| `arg_name` | A readable NUL-terminated missing_variable name. |
| `arg_varidp` | A writable int slot whose value is ignored on the expected error. |

Conditions of this example:

- Initialize the admitted MPI runtime and create/open an isolated fixture with MPI_COMM_SELF or a coordinated single-rank test.
- The file creation and close follow MPI collective requirements; the metadata query is run only after a valid file ID has been obtained.
- The fixture owns the dataset and MPI lifetime. Close the dataset before finalizing MPI.

The example check expects: `-49`.

[LMX example](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.help.lmx#L54) · [LMX test](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.help.lmx#L70)

### Layout, fill and filters

| Arguments | Meaning and use |
| --- | --- |
| `ncid`, `varid`, `ncid_in`, `ncid_out` | A file/group ID and, for data operations, a variable ID. In/out suffixes distinguish copy source and destination. |
| `name` | An object/attribute name or file path. For inq operations, a name is either a lookup key or a returned value as defined by the method signature. |
| `xtype`, `typeid1` | The stored/transferred value’s type. Arguments ending in p return a type ID where the method creates or queries one. |
| `nparams`, `id`, `params`, `filterids`, `nfilters`, `size`, `nelems`, `preemption` | Chunk-cache capacity/entry count, eviction policy, alignment or a filter and parameter array. Inq retrieves current settings; set/def supplies new ones. |
| `no_fill`, `fill_value`, `chunksizesp`, `storage`, `shuffle`, `deflate`, `deflate_level`, `endian` | Storage layout/chunk dimensions, fill, filters, byte order and quantization. Fill_value has the variable’s datatype. |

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

[All operator groups](../operators.en.md) · [Multidimensional scientific data](document-netcdf.en.md)
