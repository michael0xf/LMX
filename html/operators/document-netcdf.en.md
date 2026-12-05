# Multidimensional scientific data

Multidimensional scientific data — the netCDF and PnetCDF libraries.

[All operator groups](../operators.en.md)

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

- `document\netcdf\NC_NOTNC4_def_grp`
- `document\netcdf\NC_NOTNC4_inq_grp_full_ncid`
- `document\netcdf\NC_NOTNC4_inq_grp_parent`
- `document\netcdf\NC_NOTNC4_inq_grpname`
- `document\netcdf\NC_NOTNC4_inq_grpname_full`
- `document\netcdf\NC_NOTNC4_inq_grps`
- `document\netcdf\NC_NOTNC4_rename_grp`
- `document\netcdf\nc_def_grp`
- `document\netcdf\nc_filter_path_query`
- `document\netcdf\nc_inq_grp_full_ncid`
- `document\netcdf\nc_inq_grp_ncid`
- `document\netcdf\nc_inq_grp_parent`
- `document\netcdf\nc_inq_grpname`
- `document\netcdf\nc_inq_grpname_full`
- `document\netcdf\nc_inq_grpname_len`
- `document\netcdf\nc_inq_grps`
- `document\netcdf\nc_inq_path`
- `document\netcdf\nc_plugin_path_get`
- `document\netcdf\nc_plugin_path_ndirs`
- `document\netcdf\nc_plugin_path_set` — Empty the current internal path sequence and replace with the sequence of directories argument.
- `document\netcdf\nc_rename_grp`
- `document\netcdf\ncaux_plugin_path_append` — Modify a plugin path set to append a new directory to the end.
- `document\netcdf\ncaux_plugin_path_clear` — Clear the contents of a NCPluginList object.
- `document\netcdf\ncaux_plugin_path_parse` — Parse a nul-terminated string into a sequence of path directories.
- `document\netcdf\ncaux_plugin_path_parsen` — Parse a counted string into a sequence of path directories.
- `document\netcdf\ncaux_plugin_path_prepend` — Modify a plugin path set to prepend a new directory to the front.
- `document\netcdf\ncaux_plugin_path_reclaim`
- `document\netcdf\ncaux_plugin_path_stringget`
- `document\netcdf\ncaux_plugin_path_stringlen`
- `document\netcdf\ncaux_plugin_path_stringset` — Set the current sequence of directories in the internal global plugin path list to the sequence of directories encoded as a string path using ';' as a path separator.
- `document\netcdf\ncaux_plugin_path_tostring` — Concatenate a vector of directories with the separator between.
- `document\netcdf\ncmpi_inq_path`
- `document\netcdf\ncvarrename`

<a id="purpose-dimensions"></a>
## Dimensions and sizes

A dimension names one axis and its length. A variable uses a list of dimension identifiers; an unlimited dimension can grow as data is written.

- `document\netcdf\NC_NOTNC4_inq_dimids`
- `document\netcdf\NC_RO_def_dim`
- `document\netcdf\NC_RO_rename_dim`
- `document\netcdf\cdl_hdr_inq_dim`
- `document\netcdf\nc_def_dim`
- `document\netcdf\nc_inq_dim`
- `document\netcdf\nc_inq_dimid`
- `document\netcdf\nc_inq_dimids`
- `document\netcdf\nc_inq_dimlen`
- `document\netcdf\nc_inq_dimname`
- `document\netcdf\nc_inq_unlimdim`
- `document\netcdf\nc_inq_unlimdims`
- `document\netcdf\nc_inq_vardimid`
- `document\netcdf\nc_rename_dim`
- `document\netcdf\ncdimdef`
- `document\netcdf\ncdimid`
- `document\netcdf\ncdiminq`
- `document\netcdf\ncdimrename`
- `document\netcdf\ncmpi_def_dim`
- `document\netcdf\ncmpi_inq_dim`
- `document\netcdf\ncmpi_inq_dimid`
- `document\netcdf\ncmpi_inq_dimlen`
- `document\netcdf\ncmpi_inq_dimname`
- `document\netcdf\ncmpi_inq_unlimdim`
- `document\netcdf\ncmpi_inq_vardimid`
- `document\netcdf\ncmpi_rename_dim`

<a id="purpose-storage"></a>
## Storage, filters and cache

Alignment, chunk caches and filters configure storage and access. File-level and variable-level settings have different scopes.

- `document\netcdf\NC_NOOP_inq_filter_avail`
- `document\netcdf\nc_close_memio`
- `document\netcdf\nc_get_alignment`
- `document\netcdf\nc_get_chunk_cache`
- `document\netcdf\nc_get_meta_block_size`
- `document\netcdf\nc_inq_base_pe`
- `document\netcdf\nc_inq_filter_avail`
- `document\netcdf\nc_open_memio`
- `document\netcdf\nc_set_alignment`
- `document\netcdf\nc_set_base_pe`
- `document\netcdf\nc_set_chunk_cache`
- `document\netcdf\nc_set_meta_block_size`
- `document\netcdf\nc_show_metadata`
- `document\netcdf\ncaux_class_alignment`
- `document\netcdf\ncaux_h5filterspec_fix8`
- `document\netcdf\ncaux_h5filterspec_free`

<a id="purpose-support"></a>
## Supporting lists, strings and data

Helper arrays, lists and field descriptions support netCDF compound data. File helpers read and write byte blocks whose buffers have separate lifetimes.

- `document\netcdf\nc_advise`
- `document\netcdf\ncaux_add_field`
- `document\netcdf\ncaux_dump_data`
- `document\netcdf\ncaux_readfile`
- `document\netcdf\ncaux_writefile`
- `document\netcdf\vlistexpand`
- `document\netcdf\vlistfirst`
- `document\netcdf\vlistfree`
- `document\netcdf\vlistfreeall`
- `document\netcdf\vlistget`
- `document\netcdf\vlistinsert`
- `document\netcdf\vlistnew`
- `document\netcdf\vlistpush`
- `document\netcdf\vlistremove`
- `document\netcdf\vsappend`
- `document\netcdf\vsappendn`
- `document\netcdf\vsclone`
- `document\netcdf\vsexpand`
- `document\netcdf\vsextract`
- `document\netcdf\vsfree`
- `document\netcdf\vsgetp`
- `document\netcdf\vsinsertn`
- `document\netcdf\vsnew`
- `document\netcdf\vsremoven`
- `document\netcdf\vssetalloc`
- `document\netcdf\vssetcontents`
- `document\netcdf\vssetlength`

[All operator groups](../operators.en.md)
