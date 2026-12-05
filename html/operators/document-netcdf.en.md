# Multidimensional scientific data

Multidimensional scientific data — the netCDF and PnetCDF libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document\netcdf`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| netCDF | [Help](../../docs/core_catalog/bindings/scientific_formats_netcdf.help.lmx) | [Adapters](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3) | Reading and writing scientific arrays, dimensions, variables and metadata. |
| PnetCDF | [Help](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.help.lmx) | [Adapters](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3) | Parallel NetCDF exposes scientific-array metadata and I/O through MPI-aware file handles. |

## Operations by purpose

| Section | Operations |
| --- | ---: |
| [Opening, creation and closing](document-netcdf--files.en.md) | 58 |
| [Types and compound values](document-netcdf--types.en.md) | 58 |
| [Variable definitions](document-netcdf--variables.en.md) | 71 |
| [Attributes](document-netcdf--attributes.en.md) | 86 |
| [Reading variables — 1](document-netcdf--read-01.en.md) | 300 |
| [Reading variables — 2](document-netcdf--read-02.en.md) | 151 |
| [Writing variables — 1](document-netcdf--write-01.en.md) | 300 |
| [Writing variables — 2](document-netcdf--write-02.en.md) | 228 |
| [Parallel operations and requests](document-netcdf--parallel.en.md) | 53 |

## Contents

- [Groups and names](#purpose-groups)
- [Dimensions and sizes](#purpose-dimensions)
- [Storage, filters and cache](#purpose-storage)
- [Supporting lists, strings and data](#purpose-support)

<a id="purpose-groups"></a>
## Groups and names

A group associates names with variables, dimensions and child groups. Use identifiers in subsequent queries; full names differ from names relative to a parent.

| Arguments | Meaning and use |
| --- | --- |
| `ncid`, `parent_ncid`, `grp_ncid`, `varid` | A file/group ID and, for data operations, a variable ID. In/out suffixes distinguish copy source and destination. |
| `name`, `path`, `full_name`, `grp_name` | An object/attribute name or file path. For inq operations, a name is either a lookup key or a returned value as defined by the method signature. |
| `dirs`, `pathlen`, `sep`, `lenp`, `numgrps`, `ncids`, `new_ncid`, `grpid` | Storage for group IDs/counts or full-name length; path/dirs helpers split path components using the specified separator. |

- [`document\netcdf\NC_NOTNC4_def_grp`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L5047)
- [`document\netcdf\NC_NOTNC4_inq_grp_full_ncid`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L5293)
- [`document\netcdf\NC_NOTNC4_inq_grp_parent`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L5307)
- [`document\netcdf\NC_NOTNC4_inq_grpname`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L5320)
- [`document\netcdf\NC_NOTNC4_inq_grpname_full`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L5333)
- [`document\netcdf\NC_NOTNC4_inq_grps`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L5347)
- [`document\netcdf\NC_NOTNC4_rename_grp`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L5546)
- [`document\netcdf\nc_def_grp`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L6101)
- [`document\netcdf\nc_filter_path_query`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L6392)
- [`document\netcdf\nc_inq_grp_full_ncid`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L8392)
- [`document\netcdf\nc_inq_grp_ncid`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L8406)
- [`document\netcdf\nc_inq_grp_parent`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L8420)
- [`document\netcdf\nc_inq_grpname`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L8433)
- [`document\netcdf\nc_inq_grpname_full`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L8446)
- [`document\netcdf\nc_inq_grpname_len`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L8460)
- [`document\netcdf\nc_inq_grps`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L8473)
- [`document\netcdf\nc_inq_path`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L8566)
- [`document\netcdf\nc_plugin_path_get`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L9155)
- [`document\netcdf\nc_plugin_path_ndirs`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L9167)
- [`document\netcdf\nc_plugin_path_set`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L9179) — Empty the current internal path sequence and replace with the sequence of directories argument.
- [`document\netcdf\nc_rename_grp`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L10756)
- [`document\netcdf\ncaux_plugin_path_append`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L11277) — Modify a plugin path set to append a new directory to the end.
- [`document\netcdf\ncaux_plugin_path_clear`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L11290) — Clear the contents of a NCPluginList object.
- [`document\netcdf\ncaux_plugin_path_parse`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L11302) — Parse a nul-terminated string into a sequence of path directories.
- [`document\netcdf\ncaux_plugin_path_parsen`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L11316) — Parse a counted string into a sequence of path directories.
- [`document\netcdf\ncaux_plugin_path_prepend`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L11331) — Modify a plugin path set to prepend a new directory to the front.
- [`document\netcdf\ncaux_plugin_path_reclaim`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L11344)
- [`document\netcdf\ncaux_plugin_path_stringget`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L11356)
- [`document\netcdf\ncaux_plugin_path_stringlen`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L11369)
- [`document\netcdf\ncaux_plugin_path_stringset`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L11380) — Set the current sequence of directories in the internal global plugin path list to the sequence of directories encoded as a string path using ';' as a path separator.
- [`document\netcdf\ncaux_plugin_path_tostring`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L11393) — Concatenate a vector of directories with the separator between.
- [`document\netcdf\ncmpi_inq_path`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L14608)
- [`document\netcdf\ncvarrename`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L11999)

<a id="purpose-dimensions"></a>
## Dimensions and sizes

A dimension names one axis and its length. A variable uses a list of dimension identifiers; an unlimited dimension can grow as data is written.

| Arguments | Meaning and use |
| --- | --- |
| `ncid`, `varid`, `hid` | A file/group ID and, for data operations, a variable ID. In/out suffixes distinguish copy source and destination. |
| `name` | An object/attribute name or file path. For inq operations, a name is either a lookup key or a returned value as defined by the method signature. |
| `dimid`, `lenp`, `idp`, `len`, `dimidsp`, `unlimdimidp`, `dimids`, `ndims` | A dimension and its length; a variable receives ndims entries in dimids. Include_parents includes parent-group dimensions in a query. |

- [`document\netcdf\NC_NOTNC4_inq_dimids`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L5247)
- [`document\netcdf\NC_RO_def_dim`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L5624)
- [`document\netcdf\NC_RO_rename_dim`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L5747)
- [`document\netcdf\cdl_hdr_inq_dim`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L8355)
- [`document\netcdf\nc_def_dim`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L6071)
- [`document\netcdf\nc_inq_dim`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L8232)
- [`document\netcdf\nc_inq_dimid`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L8247)
- [`document\netcdf\nc_inq_dimids`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L8261)
- [`document\netcdf\nc_inq_dimlen`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L8276)
- [`document\netcdf\nc_inq_dimname`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L8290)
- [`document\netcdf\nc_inq_unlimdim`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L8639)
- [`document\netcdf\nc_inq_unlimdims`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L8652)
- [`document\netcdf\nc_inq_vardimid`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L8915)
- [`document\netcdf\nc_rename_dim`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L10742)
- [`document\netcdf\ncdimdef`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L11504)
- [`document\netcdf\ncdimid`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L11518)
- [`document\netcdf\ncdiminq`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L11531)
- [`document\netcdf\ncdimrename`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L11546)
- [`document\netcdf\ncmpi_def_dim`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L9928)
- [`document\netcdf\ncmpi_inq_dim`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L14336)
- [`document\netcdf\ncmpi_inq_dimid`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L14351)
- [`document\netcdf\ncmpi_inq_dimlen`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L14365)
- [`document\netcdf\ncmpi_inq_dimname`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L14379)
- [`document\netcdf\ncmpi_inq_unlimdim`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L14662)
- [`document\netcdf\ncmpi_inq_vardimid`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L14708)
- [`document\netcdf\ncmpi_rename_dim`](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3#L23490)

<a id="purpose-storage"></a>
## Storage, filters and cache

Alignment, chunk caches and filters configure storage and access. File-level and variable-level settings have different scopes.

| Arguments | Meaning and use |
| --- | --- |
| `ncid` | A file/group ID and, for data operations, a variable ID. In/out suffixes distinguish copy source and destination. |
| `path` | An object/attribute name or file path. For inq operations, a name is either a lookup key or a returned value as defined by the method signature. |
| `size`, `sizep`, `id`, `nelems`, `nelemsp`, `preemption`, `preemptionp`, `threshold` | Chunk-cache capacity/entry count, eviction policy, alignment or a filter and parameter array. Inq retrieves current settings; set/def supplies new ones. |
| `info`, `thresholdp`, `alignmentp`, `mode`, `ncidp`, `mem` | Current-alignment outputs, open mode and file-ID result; mem describes in-memory input, and info supplies parallel-open settings. |

- [`document\netcdf\NC_NOOP_inq_filter_avail`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L4935)
- [`document\netcdf\nc_close_memio`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L5920)
- [`document\netcdf\nc_get_alignment`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L6453)
- [`document\netcdf\nc_get_chunk_cache`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L6691)
- [`document\netcdf\nc_get_meta_block_size`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L6705)
- [`document\netcdf\nc_inq_base_pe`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L8052)
- [`document\netcdf\nc_inq_filter_avail`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L8352)
- [`document\netcdf\nc_open_memio`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L9108)
- [`document\netcdf\nc_set_alignment`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L10783)
- [`document\netcdf\nc_set_base_pe`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L10796)
- [`document\netcdf\nc_set_chunk_cache`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L10809)
- [`document\netcdf\nc_set_meta_block_size`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L10862)
- [`document\netcdf\nc_show_metadata`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L10890)
- [`document\netcdf\ncaux_class_alignment`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L11103)
- [`document\netcdf\ncaux_h5filterspec_fix8`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L11177)
- [`document\netcdf\ncaux_h5filterspec_free`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L11190)

<a id="purpose-support"></a>
## Supporting lists, strings and data

Helper arrays, lists and field descriptions support netCDF compound data. File helpers read and write byte blocks whose buffers have separate lifetimes.

| Arguments | Meaning and use |
| --- | --- |
| `ncid` | A file/group ID and, for data operations, a variable ID. In/out suffixes distinguish copy source and destination. |
| `filename`, `name` | An object/attribute name or file path. For inq operations, a name is either a lookup key or a returned value as defined by the method signature. |
| `xtypeid` | The stored/transferred value’s type. Arguments ending in p return a type ID where the method creates or queries one. |
| `vs`, `l`, `pos`, `elem`, `index`, `content`, `contents`, `memory` | A helper list/range, element index and stored data. Byte contents have a length; typed-data helpers additionally take a datatype and element count. |

- [`document\netcdf\nc_advise`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L5893)
- [`document\netcdf\ncaux_add_field`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L11072)
- [`document\netcdf\ncaux_dump_data`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L11148)
- [`document\netcdf\ncaux_readfile`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L11407)
- [`document\netcdf\ncaux_writefile`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L11465)
- [`document\netcdf\vlistexpand`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L12024)
- [`document\netcdf\vlistfirst`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L12036)
- [`document\netcdf\vlistfree`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L12048)
- [`document\netcdf\vlistfreeall`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L12060)
- [`document\netcdf\vlistget`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L12072)
- [`document\netcdf\vlistinsert`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L12085)
- [`document\netcdf\vlistnew`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L12099)
- [`document\netcdf\vlistpush`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L12110)
- [`document\netcdf\vlistremove`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L12123)
- [`document\netcdf\vsappend`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L12136)
- [`document\netcdf\vsappendn`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L12149)
- [`document\netcdf\vsclone`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L12163)
- [`document\netcdf\vsexpand`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L12175)
- [`document\netcdf\vsextract`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L12187)
- [`document\netcdf\vsfree`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L12199)
- [`document\netcdf\vsgetp`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L12211)
- [`document\netcdf\vsinsertn`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L12224)
- [`document\netcdf\vsnew`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L12239)
- [`document\netcdf\vsremoven`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L12250)
- [`document\netcdf\vssetalloc`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L12264)
- [`document\netcdf\vssetcontents`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L12277)
- [`document\netcdf\vssetlength`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L12291)

[All operator groups](../operators.en.md)
