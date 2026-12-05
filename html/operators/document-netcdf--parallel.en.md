# Parallel operations and requests

Parallel operations and requests — the netCDF and PnetCDF libraries.

[All operator groups](../operators.en.md) · [Multidimensional scientific data](document-netcdf.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document\netcdf`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| netCDF | [Help](../../docs/core_catalog/bindings/scientific_formats_netcdf.help.lmx) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L75714) | Reading and writing scientific arrays, dimensions, variables and metadata. |
| PnetCDF | [Help](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.help.lmx) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L84068) | Parallel NetCDF exposes scientific-array metadata and I/O through MPI-aware file handles. |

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

- [`document\netcdf\nc_create_par`](../../docs/core_catalog/bindings/document.lm2#L76411)
- [`document\netcdf\nc_create_par_fortran`](../../docs/core_catalog/bindings/document.lm2#L76301)
- [`document\netcdf\nc_open_par`](../../docs/core_catalog/bindings/document.lm2#L76425)
- [`document\netcdf\nc_open_par_fortran`](../../docs/core_catalog/bindings/document.lm2#L76315)
- [`document\netcdf\ncmpi__enddef`](../../docs/core_catalog/bindings/document.lm2#L89529)
- [`document\netcdf\ncmpi_abort`](../../docs/core_catalog/bindings/document.lm2#L89911)
- [`document\netcdf\ncmpi_begin_indep_data`](../../docs/core_catalog/bindings/document.lm2#L89916)
- [`document\netcdf\ncmpi_close`](../../docs/core_catalog/bindings/document.lm2#L89926)
- [`document\netcdf\ncmpi_create`](../../docs/core_catalog/bindings/document.lm2#L89746)
- [`document\netcdf\ncmpi_delete`](../../docs/core_catalog/bindings/document.lm2#L84126)
- [`document\netcdf\ncmpi_end_indep_data`](../../docs/core_catalog/bindings/document.lm2#L89931)
- [`document\netcdf\ncmpi_enddef`](../../docs/core_catalog/bindings/document.lm2#L89936)
- [`document\netcdf\ncmpi_flush`](../../docs/core_catalog/bindings/document.lm2#L89941)
- [`document\netcdf\ncmpi_inq_files_opened`](../../docs/core_catalog/bindings/document.lm2#L84103)
- [`document\netcdf\ncmpi_open`](../../docs/core_catalog/bindings/document.lm2#L89760)
- [`document\netcdf\ncmpi_redef`](../../docs/core_catalog/bindings/document.lm2#L89946)
- [`document\netcdf\ncmpi_set_fill`](../../docs/core_catalog/bindings/document.lm2#L84793)
- [`document\netcdf\ncmpi_sync`](../../docs/core_catalog/bindings/document.lm2#L89951)
- [`document\netcdf\ncmpi_sync_numrecs`](../../docs/core_catalog/bindings/document.lm2#L89956)

### Requests and nonblocking-transfer buffers

| Arguments | Meaning and use |
| --- | --- |
| `ncid` | A file/group ID and, for data operations, a variable ID. In/out suffixes distinguish copy source and destination. |
| `array_of_requests`, `array_of_statuses`, `count`, `reqs`, `statuses`, `num`, `buf_size`, `usage` | Request/status arrays and their count. Wait/cancel processes each request; buffer queries return capacity, usage or the number of pending operations. |

- [`document\netcdf\ncmpi_buffer_detach`](../../docs/core_catalog/bindings/document.lm2#L89921)
- [`document\netcdf\ncmpi_cancel`](../../docs/core_catalog/bindings/document.lm2#L87394)
- [`document\netcdf\ncmpi_inq_buffer_size`](../../docs/core_catalog/bindings/document.lm2#L89585)
- [`document\netcdf\ncmpi_inq_buffer_usage`](../../docs/core_catalog/bindings/document.lm2#L89715)
- [`document\netcdf\ncmpi_inq_nreqs`](../../docs/core_catalog/bindings/document.lm2#L89640)
- [`document\netcdf\ncmpi_wait`](../../docs/core_catalog/bindings/document.lm2#L84721)
- [`document\netcdf\ncmpi_wait_all`](../../docs/core_catalog/bindings/document.lm2#L84726)

### Filter descriptions and provenance

| Arguments | Meaning and use |
| --- | --- |
| `txt`, `txt0`, `idp`, `nparamsp`, `paramsp`, `nuiparamsp`, `uiparams`, `formatp` | A textual filter/provenance description and outputs for parsed IDs, parameters or key/value pairs. Counts are returned separately from arrays. |

- [`document\netcdf\ncaux_h5filterspec_parse`](../../docs/core_catalog/bindings/document.lm2#L79826)
- [`document\netcdf\ncaux_h5filterspec_parse_parameter`](../../docs/core_catalog/bindings/document.lm2#L79838)
- [`document\netcdf\ncaux_h5filterspec_parselist`](../../docs/core_catalog/bindings/document.lm2#L79813)
- [`document\netcdf\ncaux_parse_provenance`](../../docs/core_catalog/bindings/document.lm2#L79726) — Provide a parser for _NCProperties attribute.

### Information, sizes and diagnostics

| Arguments | Meaning and use |
| --- | --- |
| `ncid` | A file/group ID and, for data operations, a variable ID. In/out suffixes distinguish copy source and destination. |
| `filename` | An object/attribute name or file path. For inq operations, a name is either a lookup key or a returned value as defined by the method signature. |
| `formatp`, `ndimsp`, `nvarsp`, `ngattsp`, `unlimdimidp` | File/variable information outputs: dimension, variable and attribute counts, format, type and dimension list. |

- [`document\netcdf\ncmpi_get_file_info`](../../docs/core_catalog/bindings/document.lm2#L89967)
- [`document\netcdf\ncmpi_inq`](../../docs/core_catalog/bindings/document.lm2#L89789)
- [`document\netcdf\ncmpi_inq_default_format`](../../docs/core_catalog/bindings/document.lm2#L89875)
- [`document\netcdf\ncmpi_inq_file_format`](../../docs/core_catalog/bindings/document.lm2#L89865)
- [`document\netcdf\ncmpi_inq_file_info`](../../docs/core_catalog/bindings/document.lm2#L89972)
- [`document\netcdf\ncmpi_inq_format`](../../docs/core_catalog/bindings/document.lm2#L89607)
- [`document\netcdf\ncmpi_inq_get_size`](../../docs/core_catalog/bindings/document.lm2#L89683)
- [`document\netcdf\ncmpi_inq_header_extent`](../../docs/core_catalog/bindings/document.lm2#L89596)
- [`document\netcdf\ncmpi_inq_header_size`](../../docs/core_catalog/bindings/document.lm2#L89688)
- [`document\netcdf\ncmpi_inq_libvers`](../../docs/core_catalog/bindings/document.lm2#L89848)
- [`document\netcdf\ncmpi_inq_malloc_list`](../../docs/core_catalog/bindings/document.lm2#L89853)
- [`document\netcdf\ncmpi_inq_malloc_max_size`](../../docs/core_catalog/bindings/document.lm2#L89885)
- [`document\netcdf\ncmpi_inq_malloc_size`](../../docs/core_catalog/bindings/document.lm2#L89890)
- [`document\netcdf\ncmpi_inq_natts`](../../docs/core_catalog/bindings/document.lm2#L89629)
- [`document\netcdf\ncmpi_inq_ndims`](../../docs/core_catalog/bindings/document.lm2#L89618)
- [`document\netcdf\ncmpi_inq_nvars`](../../docs/core_catalog/bindings/document.lm2#L89661)
- [`document\netcdf\ncmpi_inq_put_size`](../../docs/core_catalog/bindings/document.lm2#L89693)
- [`document\netcdf\ncmpi_inq_recsize`](../../docs/core_catalog/bindings/document.lm2#L89672)
- [`document\netcdf\ncmpi_inq_striping`](../../docs/core_catalog/bindings/document.lm2#L89838)
- [`document\netcdf\ncmpi_inq_version`](../../docs/core_catalog/bindings/document.lm2#L89574)
- [`document\netcdf\ncmpi_set_default_format`](../../docs/core_catalog/bindings/document.lm2#L84091)
- [`document\netcdf\ncmpi_strerrno`](../../docs/core_catalog/bindings/document.lm2#L84074)
- [`document\netcdf\ncmpi_strerror`](../../docs/core_catalog/bindings/document.lm2#L84079)

[All operator groups](../operators.en.md) · [Multidimensional scientific data](document-netcdf.en.md)
