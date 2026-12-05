# Parallel operations and requests

Parallel operations and requests — the netCDF and PnetCDF libraries.

[All operator groups](../operators.en.md) · [Multidimensional scientific data](document-netcdf.en.md)

Group: `document\netcdf`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| netCDF | [Help](../../docs/core_catalog/bindings/scientific_formats_netcdf.help.lmx) | [Adapters](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3) | Reading and writing scientific arrays, dimensions, variables and metadata. |
| PnetCDF | [Help](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.help.lmx) | [Adapters](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3) | Parallel NetCDF exposes scientific-array metadata and I/O through MPI-aware file handles. |

<a id="purpose-parallel"></a>
## Parallel operations and requests

PnetCDF associates a file with an MPI communicator. Collective operations coordinate participants; nonblocking requests complete through wait or wait_all, and buffers remain valid until the required completion point.

### Files and parallel-access modes

- `document\netcdf\nc_create_par`
- `document\netcdf\nc_create_par_fortran`
- `document\netcdf\nc_open_par`
- `document\netcdf\nc_open_par_fortran`
- `document\netcdf\ncmpi__enddef`
- `document\netcdf\ncmpi_abort`
- `document\netcdf\ncmpi_begin_indep_data`
- `document\netcdf\ncmpi_close`
- `document\netcdf\ncmpi_create`
- `document\netcdf\ncmpi_delete`
- `document\netcdf\ncmpi_end_indep_data`
- `document\netcdf\ncmpi_enddef`
- `document\netcdf\ncmpi_flush`
- `document\netcdf\ncmpi_inq_files_opened`
- `document\netcdf\ncmpi_open`
- `document\netcdf\ncmpi_redef`
- `document\netcdf\ncmpi_set_fill`
- `document\netcdf\ncmpi_sync`
- `document\netcdf\ncmpi_sync_numrecs`

### Requests and nonblocking-transfer buffers

- `document\netcdf\ncmpi_buffer_detach`
- `document\netcdf\ncmpi_cancel`
- `document\netcdf\ncmpi_inq_buffer_size`
- `document\netcdf\ncmpi_inq_buffer_usage`
- `document\netcdf\ncmpi_inq_nreqs`
- `document\netcdf\ncmpi_wait`
- `document\netcdf\ncmpi_wait_all`

### Filter descriptions and provenance

- `document\netcdf\ncaux_h5filterspec_parse`
- `document\netcdf\ncaux_h5filterspec_parse_parameter`
- `document\netcdf\ncaux_h5filterspec_parselist`
- `document\netcdf\ncaux_parse_provenance` — Provide a parser for _NCProperties attribute.

### Information, sizes and diagnostics

- `document\netcdf\ncmpi_get_file_info`
- `document\netcdf\ncmpi_inq`
- `document\netcdf\ncmpi_inq_default_format`
- `document\netcdf\ncmpi_inq_file_format`
- `document\netcdf\ncmpi_inq_file_info`
- `document\netcdf\ncmpi_inq_format`
- `document\netcdf\ncmpi_inq_get_size`
- `document\netcdf\ncmpi_inq_header_extent`
- `document\netcdf\ncmpi_inq_header_size`
- `document\netcdf\ncmpi_inq_libvers`
- `document\netcdf\ncmpi_inq_malloc_list`
- `document\netcdf\ncmpi_inq_malloc_max_size`
- `document\netcdf\ncmpi_inq_malloc_size`
- `document\netcdf\ncmpi_inq_natts`
- `document\netcdf\ncmpi_inq_ndims`
- `document\netcdf\ncmpi_inq_nvars`
- `document\netcdf\ncmpi_inq_put_size`
- `document\netcdf\ncmpi_inq_recsize`
- `document\netcdf\ncmpi_inq_striping`
- `document\netcdf\ncmpi_inq_version`
- `document\netcdf\ncmpi_set_default_format`
- `document\netcdf\ncmpi_strerrno`
- `document\netcdf\ncmpi_strerror`

[All operator groups](../operators.en.md) · [Multidimensional scientific data](document-netcdf.en.md)
