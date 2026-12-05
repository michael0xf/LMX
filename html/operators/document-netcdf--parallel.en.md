# Parallel operations and requests

Parallel operations and requests — the netCDF and PnetCDF libraries.

[All operator groups](../operators.en.md) · [Multidimensional scientific data](document-netcdf.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document\netcdf`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| netCDF | [Help](../../docs/core_catalog/bindings/scientific_formats_netcdf.help.lmx) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L83783) | Reading and writing scientific arrays, dimensions, variables and metadata. |
| PnetCDF | [Help](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.help.lmx) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L93103) | Parallel NetCDF exposes scientific-array metadata and I/O through MPI-aware file handles. |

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

- [`document\netcdf\nc_create_par`](../../docs/core_catalog/bindings/document.lm2#L108476)
- [`document\netcdf\nc_create_par_fortran`](../../docs/core_catalog/bindings/document.lm2#L108477)
- [`document\netcdf\nc_open_par`](../../docs/core_catalog/bindings/document.lm2#L108681)
- [`document\netcdf\nc_open_par_fortran`](../../docs/core_catalog/bindings/document.lm2#L108682)
- [`document\netcdf\ncmpi__enddef`](../../docs/core_catalog/bindings/document.lm2#L108844)
- [`document\netcdf\ncmpi_abort`](../../docs/core_catalog/bindings/document.lm2#L108845)
- [`document\netcdf\ncmpi_begin_indep_data`](../../docs/core_catalog/bindings/document.lm2#L108846)
- [`document\netcdf\ncmpi_close`](../../docs/core_catalog/bindings/document.lm2#L108928)
- [`document\netcdf\ncmpi_create`](../../docs/core_catalog/bindings/document.lm2#L108930)
- [`document\netcdf\ncmpi_delete`](../../docs/core_catalog/bindings/document.lm2#L108935)
- [`document\netcdf\ncmpi_end_indep_data`](../../docs/core_catalog/bindings/document.lm2#L108936)
- [`document\netcdf\ncmpi_enddef`](../../docs/core_catalog/bindings/document.lm2#L108937)
- [`document\netcdf\ncmpi_flush`](../../docs/core_catalog/bindings/document.lm2#L108939)
- [`document\netcdf\ncmpi_inq_files_opened`](../../docs/core_catalog/bindings/document.lm2#L109206)
- [`document\netcdf\ncmpi_open`](../../docs/core_catalog/bindings/document.lm2#L109574)
- [`document\netcdf\ncmpi_redef`](../../docs/core_catalog/bindings/document.lm2#L109747)
- [`document\netcdf\ncmpi_set_fill`](../../docs/core_catalog/bindings/document.lm2#L109752)
- [`document\netcdf\ncmpi_sync`](../../docs/core_catalog/bindings/document.lm2#L109755)
- [`document\netcdf\ncmpi_sync_numrecs`](../../docs/core_catalog/bindings/document.lm2#L109756)

### Requests and nonblocking-transfer buffers

| Arguments | Meaning and use |
| --- | --- |
| `ncid` | A file/group ID and, for data operations, a variable ID. In/out suffixes distinguish copy source and destination. |
| `array_of_requests`, `array_of_statuses`, `count`, `reqs`, `statuses`, `num`, `buf_size`, `usage` | Request/status arrays and their count. Wait/cancel processes each request; buffer queries return capacity, usage or the number of pending operations. |

- [`document\netcdf\ncmpi_buffer_detach`](../../docs/core_catalog/bindings/document.lm2#L108926)
- [`document\netcdf\ncmpi_cancel`](../../docs/core_catalog/bindings/document.lm2#L108927)
- [`document\netcdf\ncmpi_inq_buffer_size`](../../docs/core_catalog/bindings/document.lm2#L109197)
- [`document\netcdf\ncmpi_inq_buffer_usage`](../../docs/core_catalog/bindings/document.lm2#L109198)
- [`document\netcdf\ncmpi_inq_nreqs`](../../docs/core_catalog/bindings/document.lm2#L109217)
- [`document\netcdf\ncmpi_wait`](../../docs/core_catalog/bindings/document.lm2#L109757)
- [`document\netcdf\ncmpi_wait_all`](../../docs/core_catalog/bindings/document.lm2#L109758)

### Filter descriptions and provenance

| Arguments | Meaning and use |
| --- | --- |
| `txt`, `txt0`, `idp`, `nparamsp`, `paramsp`, `nuiparamsp`, `uiparams`, `formatp` | A textual filter/provenance description and outputs for parsed IDs, parameters or key/value pairs. Counts are returned separately from arrays. |

- [`document\netcdf\ncaux_h5filterspec_parse`](../../docs/core_catalog/bindings/document.lm2#L108816)
- [`document\netcdf\ncaux_h5filterspec_parse_parameter`](../../docs/core_catalog/bindings/document.lm2#L108817)
- [`document\netcdf\ncaux_h5filterspec_parselist`](../../docs/core_catalog/bindings/document.lm2#L108818)
- [`document\netcdf\ncaux_parse_provenance`](../../docs/core_catalog/bindings/document.lm2#L108820) — Provide a parser for _NCProperties attribute.

### Information, sizes and diagnostics

| Arguments | Meaning and use |
| --- | --- |
| `ncid` | A file/group ID and, for data operations, a variable ID. In/out suffixes distinguish copy source and destination. |
| `filename` | An object/attribute name or file path. For inq operations, a name is either a lookup key or a returned value as defined by the method signature. |
| `formatp`, `ndimsp`, `nvarsp`, `ngattsp`, `unlimdimidp` | File/variable information outputs: dimension, variable and attribute counts, format, type and dimension list. |

- [`document\netcdf\ncmpi_get_file_info`](../../docs/core_catalog/bindings/document.lm2#L108954)
- [`document\netcdf\ncmpi_inq`](../../docs/core_catalog/bindings/document.lm2#L109191)
- [`document\netcdf\ncmpi_inq_default_format`](../../docs/core_catalog/bindings/document.lm2#L109199)
- [`document\netcdf\ncmpi_inq_file_format`](../../docs/core_catalog/bindings/document.lm2#L109204)
- [`document\netcdf\ncmpi_inq_file_info`](../../docs/core_catalog/bindings/document.lm2#L109205)
- [`document\netcdf\ncmpi_inq_format`](../../docs/core_catalog/bindings/document.lm2#L109207)
- [`document\netcdf\ncmpi_inq_get_size`](../../docs/core_catalog/bindings/document.lm2#L109208)
- [`document\netcdf\ncmpi_inq_header_extent`](../../docs/core_catalog/bindings/document.lm2#L109209)
- [`document\netcdf\ncmpi_inq_header_size`](../../docs/core_catalog/bindings/document.lm2#L109210)
- [`document\netcdf\ncmpi_inq_libvers`](../../docs/core_catalog/bindings/document.lm2#L109211)
- [`document\netcdf\ncmpi_inq_malloc_list`](../../docs/core_catalog/bindings/document.lm2#L109212)
- [`document\netcdf\ncmpi_inq_malloc_max_size`](../../docs/core_catalog/bindings/document.lm2#L109213)
- [`document\netcdf\ncmpi_inq_malloc_size`](../../docs/core_catalog/bindings/document.lm2#L109214)
- [`document\netcdf\ncmpi_inq_natts`](../../docs/core_catalog/bindings/document.lm2#L109215)
- [`document\netcdf\ncmpi_inq_ndims`](../../docs/core_catalog/bindings/document.lm2#L109216)
- [`document\netcdf\ncmpi_inq_nvars`](../../docs/core_catalog/bindings/document.lm2#L109220)
- [`document\netcdf\ncmpi_inq_put_size`](../../docs/core_catalog/bindings/document.lm2#L109222)
- [`document\netcdf\ncmpi_inq_recsize`](../../docs/core_catalog/bindings/document.lm2#L109223)
- [`document\netcdf\ncmpi_inq_striping`](../../docs/core_catalog/bindings/document.lm2#L109224)
- [`document\netcdf\ncmpi_inq_version`](../../docs/core_catalog/bindings/document.lm2#L109235)
- [`document\netcdf\ncmpi_set_default_format`](../../docs/core_catalog/bindings/document.lm2#L109751)
- [`document\netcdf\ncmpi_strerrno`](../../docs/core_catalog/bindings/document.lm2#L109753)
- [`document\netcdf\ncmpi_strerror`](../../docs/core_catalog/bindings/document.lm2#L109754)

[All operator groups](../operators.en.md) · [Multidimensional scientific data](document-netcdf.en.md)
