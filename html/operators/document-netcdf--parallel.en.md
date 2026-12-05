# Parallel operations and requests

Parallel operations and requests — the netCDF and PnetCDF libraries.

[All operator groups](../operators.en.md) · [Multidimensional scientific data](document-netcdf.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document\netcdf`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| netCDF | [Help](../../docs/core_catalog/bindings/scientific_formats_netcdf.help.lmx) | [Adapters](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3) | Reading and writing scientific arrays, dimensions, variables and metadata. |
| PnetCDF | [Help](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.help.lmx) | [Adapters](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3) | Parallel NetCDF exposes scientific-array metadata and I/O through MPI-aware file handles. |

<a id="purpose-parallel"></a>
## Parallel operations and requests

PnetCDF associates a file with an MPI communicator. Collective operations coordinate participants; nonblocking requests complete through wait or wait_all, and buffers remain valid until the required completion point.

### Files and parallel-access modes

| Arguments | Meaning and use |
| --- | --- |
| `ncid` | A file/group ID and, for data operations, a variable ID. In/out suffixes distinguish copy source and destination. |
| `path`, `filename` | An object/attribute name or file path. For inq operations, a name is either a lookup key or a returned value as defined by the method signature. |
| `info`, `ncidp`, `comm`, `cmode`, `mode`, `omode` | Create/open mode and file-ID result storage; memory plus size supplies an in-memory source. Parallel opening takes MPI comm and info. |
| `fillmode`, `old_modep`, `h_minfree`, `v_align`, `v_minfree`, `r_align` | Fill mode and its previous value; enddef settings reserve header/data space and align variable/record placement. |

- [`document\netcdf\nc_create_par`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L6024)
- [`document\netcdf\nc_create_par_fortran`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L6040)
- [`document\netcdf\nc_open_par`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L9123)
- [`document\netcdf\nc_open_par_fortran`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L9139)
- [`document\netcdf\ncmpi__enddef`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L8453)
- [`document\netcdf\ncmpi_abort`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L8469)
- [`document\netcdf\ncmpi_begin_indep_data`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L8481)
- [`document\netcdf\ncmpi_close`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L9884)
- [`document\netcdf\ncmpi_create`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L9912)
- [`document\netcdf\ncmpi_delete`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L9989)
- [`document\netcdf\ncmpi_end_indep_data`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L10002)
- [`document\netcdf\ncmpi_enddef`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L10014)
- [`document\netcdf\ncmpi_flush`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L10040)
- [`document\netcdf\ncmpi_inq_files_opened`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L14419)
- [`document\netcdf\ncmpi_open`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L20630)
- [`document\netcdf\ncmpi_redef`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L23463)
- [`document\netcdf\ncmpi_set_fill`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L23531)
- [`document\netcdf\ncmpi_sync`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L23569)
- [`document\netcdf\ncmpi_sync_numrecs`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L23581)

### Requests and nonblocking-transfer buffers

| Arguments | Meaning and use |
| --- | --- |
| `ncid` | A file/group ID and, for data operations, a variable ID. In/out suffixes distinguish copy source and destination. |
| `array_of_requests`, `array_of_statuses`, `count`, `reqs`, `statuses`, `num`, `buf_size`, `usage` | Request/status arrays and their count. Wait/cancel processes each request; buffer queries return capacity, usage or the number of pending operations. |

- [`document\netcdf\ncmpi_buffer_detach`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L9857)
- [`document\netcdf\ncmpi_cancel`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L9869)
- [`document\netcdf\ncmpi_inq_buffer_size`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L14298)
- [`document\netcdf\ncmpi_inq_buffer_usage`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L14311)
- [`document\netcdf\ncmpi_inq_nreqs`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L14556)
- [`document\netcdf\ncmpi_wait`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L23593)
- [`document\netcdf\ncmpi_wait_all`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L23608)

### Filter descriptions and provenance

| Arguments | Meaning and use |
| --- | --- |
| `txt`, `txt0`, `idp`, `nparamsp`, `paramsp`, `nuiparamsp`, `uiparams`, `formatp` | A textual filter/provenance description and outputs for parsed IDs, parameters or key/value pairs. Counts are returned separately from arrays. |

- [`document\netcdf\ncaux_h5filterspec_parse`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L11202)
- [`document\netcdf\ncaux_h5filterspec_parse_parameter`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L11217)
- [`document\netcdf\ncaux_h5filterspec_parselist`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L11231)
- [`document\netcdf\ncaux_parse_provenance`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L11264) — Provide a parser for _NCProperties attribute.

### Information, sizes and diagnostics

| Arguments | Meaning and use |
| --- | --- |
| `ncid` | A file/group ID and, for data operations, a variable ID. In/out suffixes distinguish copy source and destination. |
| `filename` | An object/attribute name or file path. For inq operations, a name is either a lookup key or a returned value as defined by the method signature. |
| `formatp`, `ndimsp`, `nvarsp`, `ngattsp`, `unlimdimidp` | File/variable information outputs: dimension, variable and attribute counts, format, type and dimension list. |

- [`document\netcdf\ncmpi_get_file_info`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L10262)
- [`document\netcdf\ncmpi_inq`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L14206)
- [`document\netcdf\ncmpi_inq_default_format`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L14324)
- [`document\netcdf\ncmpi_inq_file_format`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L14393)
- [`document\netcdf\ncmpi_inq_file_info`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L14406)
- [`document\netcdf\ncmpi_inq_format`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L14432)
- [`document\netcdf\ncmpi_inq_get_size`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L14445)
- [`document\netcdf\ncmpi_inq_header_extent`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L14458)
- [`document\netcdf\ncmpi_inq_header_size`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L14471)
- [`document\netcdf\ncmpi_inq_libvers`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L14484)
- [`document\netcdf\ncmpi_inq_malloc_list`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L14495)
- [`document\netcdf\ncmpi_inq_malloc_max_size`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L14506)
- [`document\netcdf\ncmpi_inq_malloc_size`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L14518)
- [`document\netcdf\ncmpi_inq_natts`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L14530)
- [`document\netcdf\ncmpi_inq_ndims`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L14543)
- [`document\netcdf\ncmpi_inq_nvars`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L14595)
- [`document\netcdf\ncmpi_inq_put_size`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L14622)
- [`document\netcdf\ncmpi_inq_recsize`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L14635)
- [`document\netcdf\ncmpi_inq_striping`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L14648)
- [`document\netcdf\ncmpi_inq_version`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L14806)
- [`document\netcdf\ncmpi_set_default_format`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L23518)
- [`document\netcdf\ncmpi_strerrno`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L23545)
- [`document\netcdf\ncmpi_strerror`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L23557)

[All operator groups](../operators.en.md) · [Multidimensional scientific data](document-netcdf.en.md)
