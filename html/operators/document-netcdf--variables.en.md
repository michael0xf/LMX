# Variable definitions

Variable definitions — the netCDF and PnetCDF libraries.

[All operator groups](../operators.en.md) · [Multidimensional scientific data](document-netcdf.en.md)

Group: `document\netcdf`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| netCDF | [Help](../../docs/core_catalog/bindings/scientific_formats_netcdf.help.lmx) | [Adapters](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3) | Reading and writing scientific arrays, dimensions, variables and metadata. |
| PnetCDF | [Help](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.help.lmx) | [Adapters](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3) | Parallel NetCDF exposes scientific-array metadata and I/O through MPI-aware file handles. |

<a id="purpose-variables"></a>
## Variable definitions

Declare a variable with a name, type and dimension list. Its identifier is then used for reading, writing and chunk, filter or fill settings; name lookup returns its own status code.

### Defining, finding and describing variables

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
#### Example: `document\netcdf\nc_inq_varid`

Look up a name that is absent from a valid empty dataset and check NC_ENOTVAR.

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

[LMX example](../../docs/core_catalog/bindings/scientific_formats_netcdf.help.lmx#L55) · [LMX test](../../docs/core_catalog/bindings/scientific_formats_netcdf.help.lmx#L72)

<a id="example-capi_8896a1fa5c62cfff"></a>
#### Example: `document\netcdf\ncmpi_inq_varid`

Query a missing variable in a valid empty PnetCDF dataset and check NC_ENOTVAR.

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

[LMX example](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.help.lmx#L52) · [LMX test](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.help.lmx#L69)

### Layout, fill and filters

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

[All operator groups](../operators.en.md) · [Multidimensional scientific data](document-netcdf.en.md)
