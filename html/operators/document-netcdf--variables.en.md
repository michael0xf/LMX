# Variable definitions

Variable definitions — the netCDF and PnetCDF libraries.

[All operator groups](../operators.en.md) · [Multidimensional scientific data](document-netcdf.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document\netcdf`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| netCDF | [Help](../../docs/core_catalog/bindings/scientific_formats_netcdf.help.lmx) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L75714) | Reading and writing scientific arrays, dimensions, variables and metadata. |
| PnetCDF | [Help](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.help.lmx) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L84068) | Parallel NetCDF exposes scientific-array metadata and I/O through MPI-aware file handles. |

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

- [`document\netcdf\NC_NOTNC4_inq_varids`](../../docs/core_catalog/bindings/document.lm2#L76141)
- [`document\netcdf\NC_RO_def_var`](../../docs/core_catalog/bindings/document.lm2#L79160)
- [`document\netcdf\NC_RO_rename_var`](../../docs/core_catalog/bindings/document.lm2#L77125)
- [`document\netcdf\cdl_hdr_inq_var`](../../docs/core_catalog/bindings/document.lm2#L85588)
- [`document\netcdf\nc_def_var`](../../docs/core_catalog/bindings/document.lm2#L79165)
- [`document\netcdf\nc_inq_var`](../../docs/core_catalog/bindings/document.lm2#L78466)
- [`document\netcdf\nc_inq_varid`](../../docs/core_catalog/bindings/document.lm2#L79309)
- [`document\netcdf\nc_inq_varids`](../../docs/core_catalog/bindings/document.lm2#L79345)
- [`document\netcdf\nc_inq_varname`](../../docs/core_catalog/bindings/document.lm2#L77135)
- [`document\netcdf\nc_inq_varnatts`](../../docs/core_catalog/bindings/document.lm2#L77162)
- [`document\netcdf\nc_inq_varndims`](../../docs/core_catalog/bindings/document.lm2#L77174)
- [`document\netcdf\nc_inq_vartype`](../../docs/core_catalog/bindings/document.lm2#L77268)
- [`document\netcdf\nc_rename_var`](../../docs/core_catalog/bindings/document.lm2#L77140)
- [`document\netcdf\ncmpi_def_var`](../../docs/core_catalog/bindings/document.lm2#L89731)
- [`document\netcdf\ncmpi_inq_var`](../../docs/core_catalog/bindings/document.lm2#L88668)
- [`document\netcdf\ncmpi_inq_varid`](../../docs/core_catalog/bindings/document.lm2#L89814)
- [`document\netcdf\ncmpi_inq_varname`](../../docs/core_catalog/bindings/document.lm2#L84949)
- [`document\netcdf\ncmpi_inq_varnatts`](../../docs/core_catalog/bindings/document.lm2#L84966)
- [`document\netcdf\ncmpi_inq_varndims`](../../docs/core_catalog/bindings/document.lm2#L84978)
- [`document\netcdf\ncmpi_inq_vartype`](../../docs/core_catalog/bindings/document.lm2#L85129)
- [`document\netcdf\ncmpi_rename_var`](../../docs/core_catalog/bindings/document.lm2#L84954)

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

- [`document\netcdf\NC_NOOP_inq_var_filter_ids`](../../docs/core_catalog/bindings/document.lm2#L78303)
- [`document\netcdf\NC_NOOP_inq_var_filter_info`](../../docs/core_catalog/bindings/document.lm2#L78936)
- [`document\netcdf\NC_NOTNC4_def_var_chunking`](../../docs/core_catalog/bindings/document.lm2#L75824)
- [`document\netcdf\NC_NOTNC4_def_var_deflate`](../../docs/core_catalog/bindings/document.lm2#L75759)
- [`document\netcdf\NC_NOTNC4_def_var_endian`](../../docs/core_catalog/bindings/document.lm2#L75722)
- [`document\netcdf\NC_NOTNC4_def_var_filter`](../../docs/core_catalog/bindings/document.lm2#L76019)
- [`document\netcdf\NC_NOTNC4_def_var_fletcher32`](../../docs/core_catalog/bindings/document.lm2#L75727)
- [`document\netcdf\NC_NOTNC4_def_var_quantize`](../../docs/core_catalog/bindings/document.lm2#L75745)
- [`document\netcdf\NC_NOTNC4_inq_var_filter_ids`](../../docs/core_catalog/bindings/document.lm2#L78308)
- [`document\netcdf\NC_NOTNC4_inq_var_filter_info`](../../docs/core_catalog/bindings/document.lm2#L78941)
- [`document\netcdf\NC_NOTNC4_inq_var_quantize`](../../docs/core_catalog/bindings/document.lm2#L75900)
- [`document\netcdf\NC_NOTNC4_set_var_chunk_cache`](../../docs/core_catalog/bindings/document.lm2#L76004)
- [`document\netcdf\NC_NOTNC4_var_par_access`](../../docs/core_catalog/bindings/document.lm2#L75732)
- [`document\netcdf\NC_RO_def_var_fill`](../../docs/core_catalog/bindings/document.lm2#L75829)
- [`document\netcdf\nc_copy_var`](../../docs/core_catalog/bindings/document.lm2#L78891)
- [`document\netcdf\nc_def_var_blosc`](../../docs/core_catalog/bindings/document.lm2#L78977)
- [`document\netcdf\nc_def_var_bzip2`](../../docs/core_catalog/bindings/document.lm2#L76710)
- [`document\netcdf\nc_def_var_chunking`](../../docs/core_catalog/bindings/document.lm2#L76814)
- [`document\netcdf\nc_def_var_deflate`](../../docs/core_catalog/bindings/document.lm2#L76769)
- [`document\netcdf\nc_def_var_endian`](../../docs/core_catalog/bindings/document.lm2#L76686)
- [`document\netcdf\nc_def_var_fill`](../../docs/core_catalog/bindings/document.lm2#L76801)
- [`document\netcdf\nc_def_var_filter`](../../docs/core_catalog/bindings/document.lm2#L78961)
- [`document\netcdf\nc_def_var_fletcher32`](../../docs/core_catalog/bindings/document.lm2#L76698)
- [`document\netcdf\nc_def_var_quantize`](../../docs/core_catalog/bindings/document.lm2#L76754)
- [`document\netcdf\nc_def_var_szip`](../../docs/core_catalog/bindings/document.lm2#L76741)
- [`document\netcdf\nc_def_var_zstandard`](../../docs/core_catalog/bindings/document.lm2#L76715)
- [`document\netcdf\nc_inq_type_equal`](../../docs/core_catalog/bindings/document.lm2#L78906)
- [`document\netcdf\nc_inq_var_blosc`](../../docs/core_catalog/bindings/document.lm2#L78450)
- [`document\netcdf\nc_inq_var_bzip2`](../../docs/core_catalog/bindings/document.lm2#L77959)
- [`document\netcdf\nc_inq_var_chunking`](../../docs/core_catalog/bindings/document.lm2#L78365)
- [`document\netcdf\nc_inq_var_deflate`](../../docs/core_catalog/bindings/document.lm2#L77694)
- [`document\netcdf\nc_inq_var_endian`](../../docs/core_catalog/bindings/document.lm2#L77019)
- [`document\netcdf\nc_inq_var_fill`](../../docs/core_catalog/bindings/document.lm2#L78326)
- [`document\netcdf\nc_inq_var_filter`](../../docs/core_catalog/bindings/document.lm2#L77661)
- [`document\netcdf\nc_inq_var_filter_ids`](../../docs/core_catalog/bindings/document.lm2#L78313)
- [`document\netcdf\nc_inq_var_filter_info`](../../docs/core_catalog/bindings/document.lm2#L78946)
- [`document\netcdf\nc_inq_var_fletcher32`](../../docs/core_catalog/bindings/document.lm2#L77031)
- [`document\netcdf\nc_inq_var_quantize`](../../docs/core_catalog/bindings/document.lm2#L78352)
- [`document\netcdf\nc_inq_var_szip`](../../docs/core_catalog/bindings/document.lm2#L78339)
- [`document\netcdf\nc_inq_var_zstandard`](../../docs/core_catalog/bindings/document.lm2#L77964)
- [`document\netcdf\nc_set_var_chunk_cache`](../../docs/core_catalog/bindings/document.lm2#L78921)
- [`document\netcdf\nc_var_par_access`](../../docs/core_catalog/bindings/document.lm2#L76727)
- [`document\netcdf\ncmpi_def_var_fill`](../../docs/core_catalog/bindings/document.lm2#L84153)
- [`document\netcdf\ncmpi_fill_var_rec`](../../docs/core_catalog/bindings/document.lm2#L84739)
- [`document\netcdf\ncmpi_inq_num_fix_vars`](../../docs/core_catalog/bindings/document.lm2#L89651)
- [`document\netcdf\ncmpi_inq_num_rec_vars`](../../docs/core_catalog/bindings/document.lm2#L89656)
- [`document\netcdf\ncmpi_inq_var_fill`](../../docs/core_catalog/bindings/document.lm2#L87741)
- [`document\netcdf\ncmpi_inq_varoffset`](../../docs/core_catalog/bindings/document.lm2#L84990)
- [`document\netcdf\ncvardef`](../../docs/core_catalog/bindings/document.lm2#L79144)
- [`document\netcdf\ncvarid`](../../docs/core_catalog/bindings/document.lm2#L79061)

[All operator groups](../operators.en.md) · [Multidimensional scientific data](document-netcdf.en.md)
