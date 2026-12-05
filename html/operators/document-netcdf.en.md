# Multidimensional scientific data

Multidimensional scientific data — the netCDF and PnetCDF libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document\netcdf`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| netCDF | [Help](../../docs/core_catalog/bindings/scientific_formats_netcdf.help.lmx) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L83783) | Reading and writing scientific arrays, dimensions, variables and metadata. |
| PnetCDF | [Help](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.help.lmx) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L93103) | Parallel NetCDF exposes scientific-array metadata and I/O through MPI-aware file handles. |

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

- [`document\netcdf\NC_NOTNC4_def_grp`](../../docs/core_catalog/bindings/document.lm2#L108402)
- [`document\netcdf\NC_NOTNC4_inq_grp_full_ncid`](../../docs/core_catalog/bindings/document.lm2#L108418)
- [`document\netcdf\NC_NOTNC4_inq_grp_parent`](../../docs/core_catalog/bindings/document.lm2#L108419)
- [`document\netcdf\NC_NOTNC4_inq_grpname`](../../docs/core_catalog/bindings/document.lm2#L108420)
- [`document\netcdf\NC_NOTNC4_inq_grpname_full`](../../docs/core_catalog/bindings/document.lm2#L108421)
- [`document\netcdf\NC_NOTNC4_inq_grps`](../../docs/core_catalog/bindings/document.lm2#L108422)
- [`document\netcdf\NC_NOTNC4_rename_grp`](../../docs/core_catalog/bindings/document.lm2#L108435)
- [`document\netcdf\nc_def_grp`](../../docs/core_catalog/bindings/document.lm2#L108481)
- [`document\netcdf\nc_filter_path_query`](../../docs/core_catalog/bindings/document.lm2#L108501)
- [`document\netcdf\nc_inq_grp_full_ncid`](../../docs/core_catalog/bindings/document.lm2#L108631)
- [`document\netcdf\nc_inq_grp_ncid`](../../docs/core_catalog/bindings/document.lm2#L108632)
- [`document\netcdf\nc_inq_grp_parent`](../../docs/core_catalog/bindings/document.lm2#L108633)
- [`document\netcdf\nc_inq_grpname`](../../docs/core_catalog/bindings/document.lm2#L108634)
- [`document\netcdf\nc_inq_grpname_full`](../../docs/core_catalog/bindings/document.lm2#L108635)
- [`document\netcdf\nc_inq_grpname_len`](../../docs/core_catalog/bindings/document.lm2#L108636)
- [`document\netcdf\nc_inq_grps`](../../docs/core_catalog/bindings/document.lm2#L108637)
- [`document\netcdf\nc_inq_path`](../../docs/core_catalog/bindings/document.lm2#L108644)
- [`document\netcdf\nc_plugin_path_get`](../../docs/core_catalog/bindings/document.lm2#L108683)
- [`document\netcdf\nc_plugin_path_ndirs`](../../docs/core_catalog/bindings/document.lm2#L108684)
- [`document\netcdf\nc_plugin_path_set`](../../docs/core_catalog/bindings/document.lm2#L108685) — Empty the current internal path sequence and replace with the sequence of directories argument.
- [`document\netcdf\nc_rename_grp`](../../docs/core_catalog/bindings/document.lm2#L108784)
- [`document\netcdf\ncaux_plugin_path_append`](../../docs/core_catalog/bindings/document.lm2#L108821) — Modify a plugin path set to append a new directory to the end.
- [`document\netcdf\ncaux_plugin_path_clear`](../../docs/core_catalog/bindings/document.lm2#L108822) — Clear the contents of a NCPluginList object.
- [`document\netcdf\ncaux_plugin_path_parse`](../../docs/core_catalog/bindings/document.lm2#L108823) — Parse a nul-terminated string into a sequence of path directories.
- [`document\netcdf\ncaux_plugin_path_parsen`](../../docs/core_catalog/bindings/document.lm2#L108824) — Parse a counted string into a sequence of path directories.
- [`document\netcdf\ncaux_plugin_path_prepend`](../../docs/core_catalog/bindings/document.lm2#L108825) — Modify a plugin path set to prepend a new directory to the front.
- [`document\netcdf\ncaux_plugin_path_reclaim`](../../docs/core_catalog/bindings/document.lm2#L108826)
- [`document\netcdf\ncaux_plugin_path_stringget`](../../docs/core_catalog/bindings/document.lm2#L108827)
- [`document\netcdf\ncaux_plugin_path_stringlen`](../../docs/core_catalog/bindings/document.lm2#L108828)
- [`document\netcdf\ncaux_plugin_path_stringset`](../../docs/core_catalog/bindings/document.lm2#L108829) — Set the current sequence of directories in the internal global plugin path list to the sequence of directories encoded as a string path using ';' as a path separator.
- [`document\netcdf\ncaux_plugin_path_tostring`](../../docs/core_catalog/bindings/document.lm2#L108830) — Concatenate a vector of directories with the separator between.
- [`document\netcdf\ncmpi_inq_path`](../../docs/core_catalog/bindings/document.lm2#L109221)
- [`document\netcdf\ncvarrename`](../../docs/core_catalog/bindings/document.lm2#L109778)

<a id="purpose-dimensions"></a>
## Dimensions and sizes

A dimension names one axis and its length. A variable uses a list of dimension identifiers; an unlimited dimension can grow as data is written.

| Arguments | Meaning and use |
| --- | --- |
| `ncid`, `varid`, `hid` | A file/group ID and, for data operations, a variable ID. In/out suffixes distinguish copy source and destination. |
| `name` | An object/attribute name or file path. For inq operations, a name is either a lookup key or a returned value as defined by the method signature. |
| `dimid`, `lenp`, `idp`, `len`, `dimidsp`, `unlimdimidp`, `dimids`, `ndims` | A dimension and its length; a variable receives ndims entries in dimids. Include_parents includes parent-group dimensions in a query. |

- [`document\netcdf\NC_NOTNC4_inq_dimids`](../../docs/core_catalog/bindings/document.lm2#L108415)
- [`document\netcdf\NC_RO_def_dim`](../../docs/core_catalog/bindings/document.lm2#L108440)
- [`document\netcdf\NC_RO_rename_dim`](../../docs/core_catalog/bindings/document.lm2#L108448)
- [`document\netcdf\cdl_hdr_inq_dim`](../../docs/core_catalog/bindings/document.lm2#L108454)
- [`document\netcdf\nc_def_dim`](../../docs/core_catalog/bindings/document.lm2#L108479)
- [`document\netcdf\nc_inq_dim`](../../docs/core_catalog/bindings/document.lm2#L108620)
- [`document\netcdf\nc_inq_dimid`](../../docs/core_catalog/bindings/document.lm2#L108621)
- [`document\netcdf\nc_inq_dimids`](../../docs/core_catalog/bindings/document.lm2#L108622)
- [`document\netcdf\nc_inq_dimlen`](../../docs/core_catalog/bindings/document.lm2#L108623)
- [`document\netcdf\nc_inq_dimname`](../../docs/core_catalog/bindings/document.lm2#L108624)
- [`document\netcdf\nc_inq_unlimdim`](../../docs/core_catalog/bindings/document.lm2#L108649)
- [`document\netcdf\nc_inq_unlimdims`](../../docs/core_catalog/bindings/document.lm2#L108650)
- [`document\netcdf\nc_inq_vardimid`](../../docs/core_catalog/bindings/document.lm2#L108667)
- [`document\netcdf\nc_rename_dim`](../../docs/core_catalog/bindings/document.lm2#L108783)
- [`document\netcdf\ncdimdef`](../../docs/core_catalog/bindings/document.lm2#L108838)
- [`document\netcdf\ncdimid`](../../docs/core_catalog/bindings/document.lm2#L108839)
- [`document\netcdf\ncdiminq`](../../docs/core_catalog/bindings/document.lm2#L108840)
- [`document\netcdf\ncdimrename`](../../docs/core_catalog/bindings/document.lm2#L108841)
- [`document\netcdf\ncmpi_def_dim`](../../docs/core_catalog/bindings/document.lm2#L108931)
- [`document\netcdf\ncmpi_inq_dim`](../../docs/core_catalog/bindings/document.lm2#L109200)
- [`document\netcdf\ncmpi_inq_dimid`](../../docs/core_catalog/bindings/document.lm2#L109201)
- [`document\netcdf\ncmpi_inq_dimlen`](../../docs/core_catalog/bindings/document.lm2#L109202)
- [`document\netcdf\ncmpi_inq_dimname`](../../docs/core_catalog/bindings/document.lm2#L109203)
- [`document\netcdf\ncmpi_inq_unlimdim`](../../docs/core_catalog/bindings/document.lm2#L109225)
- [`document\netcdf\ncmpi_inq_vardimid`](../../docs/core_catalog/bindings/document.lm2#L109228)
- [`document\netcdf\ncmpi_rename_dim`](../../docs/core_catalog/bindings/document.lm2#L109749)

<a id="purpose-storage"></a>
## Storage, filters and cache

Alignment, chunk caches and filters configure storage and access. File-level and variable-level settings have different scopes.

| Arguments | Meaning and use |
| --- | --- |
| `ncid` | A file/group ID and, for data operations, a variable ID. In/out suffixes distinguish copy source and destination. |
| `path` | An object/attribute name or file path. For inq operations, a name is either a lookup key or a returned value as defined by the method signature. |
| `size`, `sizep`, `id`, `nelems`, `nelemsp`, `preemption`, `preemptionp`, `threshold` | Chunk-cache capacity/entry count, eviction policy, alignment or a filter and parameter array. Inq retrieves current settings; set/def supplies new ones. |
| `info`, `thresholdp`, `alignmentp`, `mode`, `ncidp`, `mem` | Current-alignment outputs, open mode and file-ID result; mem describes in-memory input, and info supplies parallel-open settings. |

- [`document\netcdf\NC_NOOP_inq_filter_avail`](../../docs/core_catalog/bindings/document.lm2#L108395)
- [`document\netcdf\nc_close_memio`](../../docs/core_catalog/bindings/document.lm2#L108469)
- [`document\netcdf\nc_get_alignment`](../../docs/core_catalog/bindings/document.lm2#L108506)
- [`document\netcdf\nc_get_chunk_cache`](../../docs/core_catalog/bindings/document.lm2#L108522)
- [`document\netcdf\nc_get_meta_block_size`](../../docs/core_catalog/bindings/document.lm2#L108523)
- [`document\netcdf\nc_inq_base_pe`](../../docs/core_catalog/bindings/document.lm2#L108608)
- [`document\netcdf\nc_inq_filter_avail`](../../docs/core_catalog/bindings/document.lm2#L108628)
- [`document\netcdf\nc_open_memio`](../../docs/core_catalog/bindings/document.lm2#L108680)
- [`document\netcdf\nc_set_alignment`](../../docs/core_catalog/bindings/document.lm2#L108786)
- [`document\netcdf\nc_set_base_pe`](../../docs/core_catalog/bindings/document.lm2#L108787)
- [`document\netcdf\nc_set_chunk_cache`](../../docs/core_catalog/bindings/document.lm2#L108788)
- [`document\netcdf\nc_set_meta_block_size`](../../docs/core_catalog/bindings/document.lm2#L108792)
- [`document\netcdf\nc_show_metadata`](../../docs/core_catalog/bindings/document.lm2#L108794)
- [`document\netcdf\ncaux_class_alignment`](../../docs/core_catalog/bindings/document.lm2#L108809)
- [`document\netcdf\ncaux_h5filterspec_fix8`](../../docs/core_catalog/bindings/document.lm2#L108814)
- [`document\netcdf\ncaux_h5filterspec_free`](../../docs/core_catalog/bindings/document.lm2#L108815)

<a id="purpose-support"></a>
## Supporting lists, strings and data

Helper arrays, lists and field descriptions support netCDF compound data. File helpers read and write byte blocks whose buffers have separate lifetimes.

| Arguments | Meaning and use |
| --- | --- |
| `ncid` | A file/group ID and, for data operations, a variable ID. In/out suffixes distinguish copy source and destination. |
| `filename`, `name` | An object/attribute name or file path. For inq operations, a name is either a lookup key or a returned value as defined by the method signature. |
| `xtypeid` | The stored/transferred value’s type. Arguments ending in p return a type ID where the method creates or queries one. |
| `vs`, `l`, `pos`, `elem`, `index`, `content`, `contents`, `memory` | A helper list/range, element index and stored data. Byte contents have a length; typed-data helpers additionally take a datatype and element count. |

- [`document\netcdf\nc_advise`](../../docs/core_catalog/bindings/document.lm2#L108467)
- [`document\netcdf\ncaux_add_field`](../../docs/core_catalog/bindings/document.lm2#L108807)
- [`document\netcdf\ncaux_dump_data`](../../docs/core_catalog/bindings/document.lm2#L108812)
- [`document\netcdf\ncaux_readfile`](../../docs/core_catalog/bindings/document.lm2#L108831)
- [`document\netcdf\ncaux_writefile`](../../docs/core_catalog/bindings/document.lm2#L108835)
- [`document\netcdf\vlistexpand`](../../docs/core_catalog/bindings/document.lm2#L109780)
- [`document\netcdf\vlistfirst`](../../docs/core_catalog/bindings/document.lm2#L109781)
- [`document\netcdf\vlistfree`](../../docs/core_catalog/bindings/document.lm2#L109782)
- [`document\netcdf\vlistfreeall`](../../docs/core_catalog/bindings/document.lm2#L109783)
- [`document\netcdf\vlistget`](../../docs/core_catalog/bindings/document.lm2#L109784)
- [`document\netcdf\vlistinsert`](../../docs/core_catalog/bindings/document.lm2#L109785)
- [`document\netcdf\vlistnew`](../../docs/core_catalog/bindings/document.lm2#L109786)
- [`document\netcdf\vlistpush`](../../docs/core_catalog/bindings/document.lm2#L109787)
- [`document\netcdf\vlistremove`](../../docs/core_catalog/bindings/document.lm2#L109788)
- [`document\netcdf\vsappend`](../../docs/core_catalog/bindings/document.lm2#L109789)
- [`document\netcdf\vsappendn`](../../docs/core_catalog/bindings/document.lm2#L109790)
- [`document\netcdf\vsclone`](../../docs/core_catalog/bindings/document.lm2#L109791)
- [`document\netcdf\vsexpand`](../../docs/core_catalog/bindings/document.lm2#L109792)
- [`document\netcdf\vsextract`](../../docs/core_catalog/bindings/document.lm2#L109793)
- [`document\netcdf\vsfree`](../../docs/core_catalog/bindings/document.lm2#L109794)
- [`document\netcdf\vsgetp`](../../docs/core_catalog/bindings/document.lm2#L109795)
- [`document\netcdf\vsinsertn`](../../docs/core_catalog/bindings/document.lm2#L109796)
- [`document\netcdf\vsnew`](../../docs/core_catalog/bindings/document.lm2#L109797)
- [`document\netcdf\vsremoven`](../../docs/core_catalog/bindings/document.lm2#L109798)
- [`document\netcdf\vssetalloc`](../../docs/core_catalog/bindings/document.lm2#L109799)
- [`document\netcdf\vssetcontents`](../../docs/core_catalog/bindings/document.lm2#L109800)
- [`document\netcdf\vssetlength`](../../docs/core_catalog/bindings/document.lm2#L109801)

[All operator groups](../operators.en.md)
