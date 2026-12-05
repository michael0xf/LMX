# Opening, creation and closing

Opening, creation and closing — the netCDF and PnetCDF libraries.

[All operator groups](../operators.en.md) · [Multidimensional scientific data](document-netcdf.en.md)

Group: `document\netcdf`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| netCDF | [Help](../../docs/core_catalog/bindings/scientific_formats_netcdf.help.lmx) | [Adapters](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3) | Reading and writing scientific arrays, dimensions, variables and metadata. |
| PnetCDF | [Help](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.help.lmx) | [Adapters](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3) | Parallel NetCDF exposes scientific-array metadata and I/O through MPI-aware file handles. |

<a id="purpose-files"></a>
## Opening, creation and closing

Creation selects file format and mode. Define dimensions, types and variables in define mode, then transfer data; sync flushes changes and close ends use of the handle.

### Opening, creating and closing

- `document\netcdf\NC_RO_create`
- `document\netcdf\cdl_hdr_close`
- `document\netcdf\cdl_hdr_open`
- `document\netcdf\nc__create`
- `document\netcdf\nc__create_mp`
- `document\netcdf\nc__open`
- `document\netcdf\nc__open_mp`
- `document\netcdf\nc_abort`
- `document\netcdf\nc_close`
- `document\netcdf\nc_create`
- `document\netcdf\nc_create_mem`
- `document\netcdf\nc_delete`
- `document\netcdf\nc_delete_mp`
- `document\netcdf\nc_open`
- `document\netcdf\nc_open_mem`
- `document\netcdf\ncabort`
- `document\netcdf\ncclose`
- `document\netcdf\nccreate`
- `document\netcdf\ncopen`

### Definition mode, fill and synchronization

- `document\netcdf\NC_RO__enddef`
- `document\netcdf\NC_RO_redef`
- `document\netcdf\NC_RO_set_fill`
- `document\netcdf\NC_RO_sync`
- `document\netcdf\nc__enddef`
- `document\netcdf\nc_enddef`
- `document\netcdf\nc_redef`
- `document\netcdf\nc_set_fill`
- `document\netcdf\nc_sync`
- `document\netcdf\ncendef`
- `document\netcdf\ncredef`
- `document\netcdf\ncsetfill`
- `document\netcdf\ncsync`

### File and variable information

- `document\netcdf\NC_NOTNC4_inq_ncid`
- `document\netcdf\cdl_hdr_inq_format`
- `document\netcdf\cdl_hdr_inq_nattrs`
- `document\netcdf\cdl_hdr_inq_ndims`
- `document\netcdf\cdl_hdr_inq_nvars`
- `document\netcdf\nc_inq`
- `document\netcdf\nc_inq_format`
- `document\netcdf\nc_inq_format_extended`
- `document\netcdf\nc_inq_libvers`
- `document\netcdf\nc_inq_natts`
- `document\netcdf\nc_inq_ncid`
- `document\netcdf\nc_inq_ndims`
- `document\netcdf\nc_inq_nvars`
- `document\netcdf\nc_inq_user_format`
- `document\netcdf\ncinquire`
- `document\netcdf\ncrecinq`
- `document\netcdf\ncvarinq`

### Initialization, settings and diagnostics

- `document\netcdf\nc_def_user_format`
- `document\netcdf\nc_finalize`
- `document\netcdf\nc_initialize`
- `document\netcdf\nc_rc_get`
- `document\netcdf\nc_rc_set`
- `document\netcdf\nc_set_default_format`
- `document\netcdf\nc_set_log_level`
- `document\netcdf\nc_strerror`
- `document\netcdf\util_initialize`

[All operator groups](../operators.en.md) · [Multidimensional scientific data](document-netcdf.en.md)
