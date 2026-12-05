# Opening, creation and closing

Opening, creation and closing — the netCDF and PnetCDF libraries.

[All operator groups](../operators.en.md) · [Multidimensional scientific data](document-netcdf.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document\netcdf`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| netCDF | [Help](../../docs/core_catalog/bindings/scientific_formats_netcdf.help.lmx) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L83783) | Reading and writing scientific arrays, dimensions, variables and metadata. |
| PnetCDF | [Help](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.help.lmx) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L93103) | Parallel NetCDF exposes scientific-array metadata and I/O through MPI-aware file handles. |

<a id="purpose-files"></a>
## Opening, creation and closing

Creation selects file format and mode. Define dimensions, types and variables in define mode, then transfer data; sync flushes changes and close ends use of the handle.

### Opening, creating and closing

| Arguments | Meaning and use |
| --- | --- |
| `ncid`, `hid` | A file/group ID and, for data operations, a variable ID. In/out suffixes distinguish copy source and destination. |
| `path`, `filename` | An object/attribute name or file path. For inq operations, a name is either a lookup key or a returned value as defined by the method signature. |
| `ncidp`, `mode`, `cmode`, `chunksizehintp`, `initialsz`, `initialsize`, `memory`, `size` | Create/open mode and file-ID result storage; memory plus size supplies an in-memory source. Parallel opening takes MPI comm and info. |

- [`document\netcdf\NC_RO_create`](../../docs/core_catalog/bindings/document.lm2#L108439)
- [`document\netcdf\cdl_hdr_close`](../../docs/core_catalog/bindings/document.lm2#L108452)
- [`document\netcdf\cdl_hdr_open`](../../docs/core_catalog/bindings/document.lm2#L108460)
- [`document\netcdf\nc__create`](../../docs/core_catalog/bindings/document.lm2#L108461)
- [`document\netcdf\nc__create_mp`](../../docs/core_catalog/bindings/document.lm2#L108462)
- [`document\netcdf\nc__open`](../../docs/core_catalog/bindings/document.lm2#L108464)
- [`document\netcdf\nc__open_mp`](../../docs/core_catalog/bindings/document.lm2#L108465)
- [`document\netcdf\nc_abort`](../../docs/core_catalog/bindings/document.lm2#L108466)
- [`document\netcdf\nc_close`](../../docs/core_catalog/bindings/document.lm2#L108468)
- [`document\netcdf\nc_create`](../../docs/core_catalog/bindings/document.lm2#L108474)
- [`document\netcdf\nc_create_mem`](../../docs/core_catalog/bindings/document.lm2#L108475)
- [`document\netcdf\nc_delete`](../../docs/core_catalog/bindings/document.lm2#L108498)
- [`document\netcdf\nc_delete_mp`](../../docs/core_catalog/bindings/document.lm2#L108499)
- [`document\netcdf\nc_open`](../../docs/core_catalog/bindings/document.lm2#L108678)
- [`document\netcdf\nc_open_mem`](../../docs/core_catalog/bindings/document.lm2#L108679)
- [`document\netcdf\ncabort`](../../docs/core_catalog/bindings/document.lm2#L108798)
- [`document\netcdf\ncclose`](../../docs/core_catalog/bindings/document.lm2#L108836)
- [`document\netcdf\nccreate`](../../docs/core_catalog/bindings/document.lm2#L108837)
- [`document\netcdf\ncopen`](../../docs/core_catalog/bindings/document.lm2#L109759)

### Definition mode, fill and synchronization

| Arguments | Meaning and use |
| --- | --- |
| `ncid` | A file/group ID and, for data operations, a variable ID. In/out suffixes distinguish copy source and destination. |
| `fillmode`, `old_modep`, `h_minfree`, `v_align`, `v_minfree`, `r_align` | Fill mode and its previous value; enddef settings reserve header/data space and align variable/record placement. |

- [`document\netcdf\NC_RO__enddef`](../../docs/core_catalog/bindings/document.lm2#L108438)
- [`document\netcdf\NC_RO_redef`](../../docs/core_catalog/bindings/document.lm2#L108446)
- [`document\netcdf\NC_RO_set_fill`](../../docs/core_catalog/bindings/document.lm2#L108450)
- [`document\netcdf\NC_RO_sync`](../../docs/core_catalog/bindings/document.lm2#L108451)
- [`document\netcdf\nc__enddef`](../../docs/core_catalog/bindings/document.lm2#L108463)
- [`document\netcdf\nc_enddef`](../../docs/core_catalog/bindings/document.lm2#L108500)
- [`document\netcdf\nc_redef`](../../docs/core_catalog/bindings/document.lm2#L108781)
- [`document\netcdf\nc_set_fill`](../../docs/core_catalog/bindings/document.lm2#L108790)
- [`document\netcdf\nc_sync`](../../docs/core_catalog/bindings/document.lm2#L108796)
- [`document\netcdf\ncendef`](../../docs/core_catalog/bindings/document.lm2#L108842)
- [`document\netcdf\ncredef`](../../docs/core_catalog/bindings/document.lm2#L109763)
- [`document\netcdf\ncsetfill`](../../docs/core_catalog/bindings/document.lm2#L109764)
- [`document\netcdf\ncsync`](../../docs/core_catalog/bindings/document.lm2#L109765)

### File and variable information

| Arguments | Meaning and use |
| --- | --- |
| `ncid`, `hid`, `varid`, `grp_ncid` | A file/group ID and, for data operations, a variable ID. In/out suffixes distinguish copy source and destination. |
| `name` | An object/attribute name or file path. For inq operations, a name is either a lookup key or a returned value as defined by the method signature. |
| `xtypep` | The stored/transferred value’s type. Arguments ending in p return a type ID where the method creates or queries one. |
| `ndimsp`, `nattsp`, `nvarsp`, `formatp`, `unlimdimidp`, `modep`, `xtypep`, `dimidsp` | File/variable information outputs: dimension, variable and attribute counts, format, type and dimension list. |

- [`document\netcdf\NC_NOTNC4_inq_ncid`](../../docs/core_catalog/bindings/document.lm2#L108423)
- [`document\netcdf\cdl_hdr_inq_format`](../../docs/core_catalog/bindings/document.lm2#L108455)
- [`document\netcdf\cdl_hdr_inq_nattrs`](../../docs/core_catalog/bindings/document.lm2#L108456)
- [`document\netcdf\cdl_hdr_inq_ndims`](../../docs/core_catalog/bindings/document.lm2#L108457)
- [`document\netcdf\cdl_hdr_inq_nvars`](../../docs/core_catalog/bindings/document.lm2#L108458)
- [`document\netcdf\nc_inq`](../../docs/core_catalog/bindings/document.lm2#L108602)
- [`document\netcdf\nc_inq_format`](../../docs/core_catalog/bindings/document.lm2#L108629)
- [`document\netcdf\nc_inq_format_extended`](../../docs/core_catalog/bindings/document.lm2#L108630)
- [`document\netcdf\nc_inq_libvers`](../../docs/core_catalog/bindings/document.lm2#L108638)
- [`document\netcdf\nc_inq_natts`](../../docs/core_catalog/bindings/document.lm2#L108639)
- [`document\netcdf\nc_inq_ncid`](../../docs/core_catalog/bindings/document.lm2#L108640)
- [`document\netcdf\nc_inq_ndims`](../../docs/core_catalog/bindings/document.lm2#L108641)
- [`document\netcdf\nc_inq_nvars`](../../docs/core_catalog/bindings/document.lm2#L108642)
- [`document\netcdf\nc_inq_user_format`](../../docs/core_catalog/bindings/document.lm2#L108651)
- [`document\netcdf\ncinquire`](../../docs/core_catalog/bindings/document.lm2#L108843)
- [`document\netcdf\ncrecinq`](../../docs/core_catalog/bindings/document.lm2#L109761)
- [`document\netcdf\ncvarinq`](../../docs/core_catalog/bindings/document.lm2#L109773)

### Initialization, settings and diagnostics

| Arguments | Meaning and use |
| --- | --- |
| `key` | An object/attribute name or file path. For inq operations, a name is either a lookup key or a returned value as defined by the method signature. |
| `key`, `value`, `new_level`, `ncerr`, `format`, `old_formatp`, `mode_flag`, `dispatch_table` | A runtime setting, log level or error code; user-format registration supplies mode, dispatch table and identifying initial bytes. |

- [`document\netcdf\nc_def_user_format`](../../docs/core_catalog/bindings/document.lm2#L108483)
- [`document\netcdf\nc_finalize`](../../docs/core_catalog/bindings/document.lm2#L108502)
- [`document\netcdf\nc_initialize`](../../docs/core_catalog/bindings/document.lm2#L108601)
- [`document\netcdf\nc_rc_get`](../../docs/core_catalog/bindings/document.lm2#L108777)
- [`document\netcdf\nc_rc_set`](../../docs/core_catalog/bindings/document.lm2#L108778)
- [`document\netcdf\nc_set_default_format`](../../docs/core_catalog/bindings/document.lm2#L108789)
- [`document\netcdf\nc_set_log_level`](../../docs/core_catalog/bindings/document.lm2#L108791)
- [`document\netcdf\nc_strerror`](../../docs/core_catalog/bindings/document.lm2#L108795)
- [`document\netcdf\util_initialize`](../../docs/core_catalog/bindings/document.lm2#L109779)

[All operator groups](../operators.en.md) · [Multidimensional scientific data](document-netcdf.en.md)
