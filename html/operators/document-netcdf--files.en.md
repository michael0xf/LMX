# Opening, creation and closing

Opening, creation and closing — the netCDF and PnetCDF libraries.

[All operator groups](../operators.en.md) · [Multidimensional scientific data](document-netcdf.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document\netcdf`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| netCDF | [Help](../../docs/core_catalog/bindings/scientific_formats_netcdf.help.lmx) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L75714) | Reading and writing scientific arrays, dimensions, variables and metadata. |
| PnetCDF | [Help](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.help.lmx) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L84068) | Parallel NetCDF exposes scientific-array metadata and I/O through MPI-aware file handles. |

<a id="purpose-files"></a>
## Opening, creation and closing

Creation selects file format and mode. Define dimensions, types and variables in define mode, then transfer data; sync flushes changes and close ends use of the handle.

### Opening, creating and closing

| Arguments | Meaning and use |
| --- | --- |
| `ncid`, `hid` | A file/group ID and, for data operations, a variable ID. In/out suffixes distinguish copy source and destination. |
| `path`, `filename` | An object/attribute name or file path. For inq operations, a name is either a lookup key or a returned value as defined by the method signature. |
| `ncidp`, `mode`, `cmode`, `chunksizehintp`, `initialsz`, `initialsize`, `memory`, `size` | Create/open mode and file-ID result storage; memory plus size supplies an in-memory source. Parallel opening takes MPI comm and info. |

- [`document\netcdf\NC_RO_create`](../../docs/core_catalog/bindings/document.lm2#L76459)
- [`document\netcdf\cdl_hdr_close`](../../docs/core_catalog/bindings/document.lm2#L89901)
- [`document\netcdf\cdl_hdr_open`](../../docs/core_catalog/bindings/document.lm2#L84115)
- [`document\netcdf\nc__create`](../../docs/core_catalog/bindings/document.lm2#L76474)
- [`document\netcdf\nc__create_mp`](../../docs/core_catalog/bindings/document.lm2#L76441)
- [`document\netcdf\nc__open`](../../docs/core_catalog/bindings/document.lm2#L76358)
- [`document\netcdf\nc__open_mp`](../../docs/core_catalog/bindings/document.lm2#L76330)
- [`document\netcdf\nc_abort`](../../docs/core_catalog/bindings/document.lm2#L79894)
- [`document\netcdf\nc_close`](../../docs/core_catalog/bindings/document.lm2#L79899)
- [`document\netcdf\nc_create`](../../docs/core_catalog/bindings/document.lm2#L76384)
- [`document\netcdf\nc_create_mem`](../../docs/core_catalog/bindings/document.lm2#L76502)
- [`document\netcdf\nc_delete`](../../docs/core_catalog/bindings/document.lm2#L79746)
- [`document\netcdf\nc_delete_mp`](../../docs/core_catalog/bindings/document.lm2#L76264)
- [`document\netcdf\nc_open`](../../docs/core_catalog/bindings/document.lm2#L76396)
- [`document\netcdf\nc_open_mem`](../../docs/core_catalog/bindings/document.lm2#L76488)
- [`document\netcdf\ncabort`](../../docs/core_catalog/bindings/document.lm2#L79924)
- [`document\netcdf\ncclose`](../../docs/core_catalog/bindings/document.lm2#L79929)
- [`document\netcdf\nccreate`](../../docs/core_catalog/bindings/document.lm2#L76275)
- [`document\netcdf\ncopen`](../../docs/core_catalog/bindings/document.lm2#L76286)

### Definition mode, fill and synchronization

| Arguments | Meaning and use |
| --- | --- |
| `ncid` | A file/group ID and, for data operations, a variable ID. In/out suffixes distinguish copy source and destination. |
| `fillmode`, `old_modep`, `h_minfree`, `v_align`, `v_minfree`, `r_align` | Fill mode and its previous value; enddef settings reserve header/data space and align variable/record placement. |

- [`document\netcdf\NC_RO__enddef`](../../docs/core_catalog/bindings/document.lm2#L79481)
- [`document\netcdf\NC_RO_redef`](../../docs/core_catalog/bindings/document.lm2#L79884)
- [`document\netcdf\NC_RO_set_fill`](../../docs/core_catalog/bindings/document.lm2#L76978)
- [`document\netcdf\NC_RO_sync`](../../docs/core_catalog/bindings/document.lm2#L79889)
- [`document\netcdf\nc__enddef`](../../docs/core_catalog/bindings/document.lm2#L79486)
- [`document\netcdf\nc_enddef`](../../docs/core_catalog/bindings/document.lm2#L79904)
- [`document\netcdf\nc_redef`](../../docs/core_catalog/bindings/document.lm2#L79909)
- [`document\netcdf\nc_set_fill`](../../docs/core_catalog/bindings/document.lm2#L76983)
- [`document\netcdf\nc_sync`](../../docs/core_catalog/bindings/document.lm2#L79919)
- [`document\netcdf\ncendef`](../../docs/core_catalog/bindings/document.lm2#L79934)
- [`document\netcdf\ncredef`](../../docs/core_catalog/bindings/document.lm2#L79939)
- [`document\netcdf\ncsetfill`](../../docs/core_catalog/bindings/document.lm2#L76662)
- [`document\netcdf\ncsync`](../../docs/core_catalog/bindings/document.lm2#L79944)

### File and variable information

| Arguments | Meaning and use |
| --- | --- |
| `ncid`, `hid`, `varid`, `grp_ncid` | A file/group ID and, for data operations, a variable ID. In/out suffixes distinguish copy source and destination. |
| `name` | An object/attribute name or file path. For inq operations, a name is either a lookup key or a returned value as defined by the method signature. |
| `xtypep` | The stored/transferred value’s type. Arguments ending in p return a type ID where the method creates or queries one. |
| `ndimsp`, `nattsp`, `nvarsp`, `formatp`, `unlimdimidp`, `modep`, `xtypep`, `dimidsp` | File/variable information outputs: dimension, variable and attribute counts, format, type and dimension list. |

- [`document\netcdf\NC_NOTNC4_inq_ncid`](../../docs/core_catalog/bindings/document.lm2#L76126)
- [`document\netcdf\cdl_hdr_inq_format`](../../docs/core_catalog/bindings/document.lm2#L89541)
- [`document\netcdf\cdl_hdr_inq_nattrs`](../../docs/core_catalog/bindings/document.lm2#L84752)
- [`document\netcdf\cdl_hdr_inq_ndims`](../../docs/core_catalog/bindings/document.lm2#L89552)
- [`document\netcdf\cdl_hdr_inq_nvars`](../../docs/core_catalog/bindings/document.lm2#L89563)
- [`document\netcdf\nc_inq`](../../docs/core_catalog/bindings/document.lm2#L79234)
- [`document\netcdf\nc_inq_format`](../../docs/core_catalog/bindings/document.lm2#L79018)
- [`document\netcdf\nc_inq_format_extended`](../../docs/core_catalog/bindings/document.lm2#L79261)
- [`document\netcdf\nc_inq_libvers`](../../docs/core_catalog/bindings/document.lm2#L79574)
- [`document\netcdf\nc_inq_natts`](../../docs/core_catalog/bindings/document.lm2#L79072)
- [`document\netcdf\nc_inq_ncid`](../../docs/core_catalog/bindings/document.lm2#L79408)
- [`document\netcdf\nc_inq_ndims`](../../docs/core_catalog/bindings/document.lm2#L79083)
- [`document\netcdf\nc_inq_nvars`](../../docs/core_catalog/bindings/document.lm2#L79094)
- [`document\netcdf\nc_inq_user_format`](../../docs/core_catalog/bindings/document.lm2#L76158)
- [`document\netcdf\ncinquire`](../../docs/core_catalog/bindings/document.lm2#L79248)
- [`document\netcdf\ncrecinq`](../../docs/core_catalog/bindings/document.lm2#L79219)
- [`document\netcdf\ncvarinq`](../../docs/core_catalog/bindings/document.lm2#L78471)

### Initialization, settings and diagnostics

| Arguments | Meaning and use |
| --- | --- |
| `key` | An object/attribute name or file path. For inq operations, a name is either a lookup key or a returned value as defined by the method signature. |
| `key`, `value`, `new_level`, `ncerr`, `format`, `old_formatp`, `mode_flag`, `dispatch_table` | A runtime setting, log level or error code; user-format registration supplies mode, dispatch table and identifying initial bytes. |

- [`document\netcdf\nc_def_user_format`](../../docs/core_catalog/bindings/document.lm2#L76153)
- [`document\netcdf\nc_finalize`](../../docs/core_catalog/bindings/document.lm2#L79564)
- [`document\netcdf\nc_initialize`](../../docs/core_catalog/bindings/document.lm2#L79569)
- [`document\netcdf\nc_rc_get`](../../docs/core_catalog/bindings/document.lm2#L79668)
- [`document\netcdf\nc_rc_set`](../../docs/core_catalog/bindings/document.lm2#L79679)
- [`document\netcdf\nc_set_default_format`](../../docs/core_catalog/bindings/document.lm2#L76052)
- [`document\netcdf\nc_set_log_level`](../../docs/core_catalog/bindings/document.lm2#L75799)
- [`document\netcdf\nc_strerror`](../../docs/core_catalog/bindings/document.lm2#L75789)
- [`document\netcdf\util_initialize`](../../docs/core_catalog/bindings/document.lm2#L79584)

[All operator groups](../operators.en.md) · [Multidimensional scientific data](document-netcdf.en.md)
