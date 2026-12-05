# Multidimensional scientific data

Multidimensional scientific data — the netCDF and PnetCDF libraries.

[All operator groups](../operators.en.md)

Group: `document\netcdf`.

| Library | Help | Adapters | Catalog |
| --- | --- | --- | --- |
| netCDF | [Help](../../docs/core_catalog/bindings/scientific_formats_netcdf.help.lmx) | [Adapters](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3) | [Catalog](../../docs/core_catalog/catalog/scientific_formats_netcdf.lmx) |
| PnetCDF | [Help](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.help.lmx) | [Adapters](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3) | [Catalog](../../docs/core_catalog/catalog/scientific_formats_pnetcdf.lmx) |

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

- [`document\netcdf\NC_NOTNC4_def_grp`](../../docs/core_catalog/catalog/scientific_formats_netcdf.lmx#L142)
- [`document\netcdf\NC_NOTNC4_inq_grp_full_ncid`](../../docs/core_catalog/catalog/scientific_formats_netcdf.lmx#L158)
- [`document\netcdf\NC_NOTNC4_inq_grp_parent`](../../docs/core_catalog/catalog/scientific_formats_netcdf.lmx#L159)
- [`document\netcdf\NC_NOTNC4_inq_grpname`](../../docs/core_catalog/catalog/scientific_formats_netcdf.lmx#L160)
- [`document\netcdf\NC_NOTNC4_inq_grpname_full`](../../docs/core_catalog/catalog/scientific_formats_netcdf.lmx#L161)
- [`document\netcdf\NC_NOTNC4_inq_grps`](../../docs/core_catalog/catalog/scientific_formats_netcdf.lmx#L162)
- [`document\netcdf\NC_NOTNC4_rename_grp`](../../docs/core_catalog/catalog/scientific_formats_netcdf.lmx#L175)
- [`document\netcdf\nc_def_grp`](../../docs/core_catalog/catalog/scientific_formats_netcdf.lmx#L274)
- [`document\netcdf\nc_filter_path_query`](../../docs/core_catalog/catalog/scientific_formats_netcdf.lmx#L294)
- [`document\netcdf\nc_inq_grp_full_ncid`](../../docs/core_catalog/catalog/scientific_formats_netcdf.lmx#L424)
- [`document\netcdf\nc_inq_grp_ncid`](../../docs/core_catalog/catalog/scientific_formats_netcdf.lmx#L425)
- [`document\netcdf\nc_inq_grp_parent`](../../docs/core_catalog/catalog/scientific_formats_netcdf.lmx#L426)
- [`document\netcdf\nc_inq_grpname`](../../docs/core_catalog/catalog/scientific_formats_netcdf.lmx#L427)
- [`document\netcdf\nc_inq_grpname_full`](../../docs/core_catalog/catalog/scientific_formats_netcdf.lmx#L428)
- [`document\netcdf\nc_inq_grpname_len`](../../docs/core_catalog/catalog/scientific_formats_netcdf.lmx#L429)
- [`document\netcdf\nc_inq_grps`](../../docs/core_catalog/catalog/scientific_formats_netcdf.lmx#L430)
- [`document\netcdf\nc_inq_path`](../../docs/core_catalog/catalog/scientific_formats_netcdf.lmx#L437)
- [`document\netcdf\nc_plugin_path_get`](../../docs/core_catalog/catalog/scientific_formats_netcdf.lmx#L476)
- [`document\netcdf\nc_plugin_path_ndirs`](../../docs/core_catalog/catalog/scientific_formats_netcdf.lmx#L477)
- [`document\netcdf\nc_plugin_path_set`](../../docs/core_catalog/catalog/scientific_formats_netcdf.lmx#L478) — Empty the current internal path sequence and replace with the sequence of directories argument.
- [`document\netcdf\nc_rename_grp`](../../docs/core_catalog/catalog/scientific_formats_netcdf.lmx#L577)
- [`document\netcdf\ncaux_plugin_path_append`](../../docs/core_catalog/catalog/scientific_formats_netcdf.lmx#L614) — Modify a plugin path set to append a new directory to the end.
- [`document\netcdf\ncaux_plugin_path_clear`](../../docs/core_catalog/catalog/scientific_formats_netcdf.lmx#L615) — Clear the contents of a NCPluginList object.
- [`document\netcdf\ncaux_plugin_path_parse`](../../docs/core_catalog/catalog/scientific_formats_netcdf.lmx#L616) — Parse a nul-terminated string into a sequence of path directories.
- [`document\netcdf\ncaux_plugin_path_parsen`](../../docs/core_catalog/catalog/scientific_formats_netcdf.lmx#L617) — Parse a counted string into a sequence of path directories.
- [`document\netcdf\ncaux_plugin_path_prepend`](../../docs/core_catalog/catalog/scientific_formats_netcdf.lmx#L618) — Modify a plugin path set to prepend a new directory to the front.
- [`document\netcdf\ncaux_plugin_path_reclaim`](../../docs/core_catalog/catalog/scientific_formats_netcdf.lmx#L619)
- [`document\netcdf\ncaux_plugin_path_stringget`](../../docs/core_catalog/catalog/scientific_formats_netcdf.lmx#L620)
- [`document\netcdf\ncaux_plugin_path_stringlen`](../../docs/core_catalog/catalog/scientific_formats_netcdf.lmx#L621)
- [`document\netcdf\ncaux_plugin_path_stringset`](../../docs/core_catalog/catalog/scientific_formats_netcdf.lmx#L622) — Set the current sequence of directories in the internal global plugin path list to the sequence of directories encoded as a string path using ';' as a path separator.
- [`document\netcdf\ncaux_plugin_path_tostring`](../../docs/core_catalog/catalog/scientific_formats_netcdf.lmx#L623) — Concatenate a vector of directories with the separator between.
- [`document\netcdf\ncmpi_inq_path`](../../docs/core_catalog/catalog/scientific_formats_pnetcdf.lmx#L491)
- [`document\netcdf\ncvarrename`](../../docs/core_catalog/catalog/scientific_formats_netcdf.lmx#L667)

<a id="purpose-dimensions"></a>
## Dimensions and sizes

- [`document\netcdf\NC_NOTNC4_inq_dimids`](../../docs/core_catalog/catalog/scientific_formats_netcdf.lmx#L155)
- [`document\netcdf\NC_RO_def_dim`](../../docs/core_catalog/catalog/scientific_formats_netcdf.lmx#L180)
- [`document\netcdf\NC_RO_rename_dim`](../../docs/core_catalog/catalog/scientific_formats_netcdf.lmx#L188)
- [`document\netcdf\cdl_hdr_inq_dim`](../../docs/core_catalog/catalog/scientific_formats_pnetcdf.lmx#L107)
- [`document\netcdf\nc_def_dim`](../../docs/core_catalog/catalog/scientific_formats_netcdf.lmx#L272)
- [`document\netcdf\nc_inq_dim`](../../docs/core_catalog/catalog/scientific_formats_netcdf.lmx#L413)
- [`document\netcdf\nc_inq_dimid`](../../docs/core_catalog/catalog/scientific_formats_netcdf.lmx#L414)
- [`document\netcdf\nc_inq_dimids`](../../docs/core_catalog/catalog/scientific_formats_netcdf.lmx#L415)
- [`document\netcdf\nc_inq_dimlen`](../../docs/core_catalog/catalog/scientific_formats_netcdf.lmx#L416)
- [`document\netcdf\nc_inq_dimname`](../../docs/core_catalog/catalog/scientific_formats_netcdf.lmx#L417)
- [`document\netcdf\nc_inq_unlimdim`](../../docs/core_catalog/catalog/scientific_formats_netcdf.lmx#L442)
- [`document\netcdf\nc_inq_unlimdims`](../../docs/core_catalog/catalog/scientific_formats_netcdf.lmx#L443)
- [`document\netcdf\nc_inq_vardimid`](../../docs/core_catalog/catalog/scientific_formats_netcdf.lmx#L460)
- [`document\netcdf\nc_rename_dim`](../../docs/core_catalog/catalog/scientific_formats_netcdf.lmx#L576)
- [`document\netcdf\ncdimdef`](../../docs/core_catalog/catalog/scientific_formats_netcdf.lmx#L631)
- [`document\netcdf\ncdimid`](../../docs/core_catalog/catalog/scientific_formats_netcdf.lmx#L632)
- [`document\netcdf\ncdiminq`](../../docs/core_catalog/catalog/scientific_formats_netcdf.lmx#L633)
- [`document\netcdf\ncdimrename`](../../docs/core_catalog/catalog/scientific_formats_netcdf.lmx#L634)
- [`document\netcdf\ncmpi_def_dim`](../../docs/core_catalog/catalog/scientific_formats_pnetcdf.lmx#L201)
- [`document\netcdf\ncmpi_inq_dim`](../../docs/core_catalog/catalog/scientific_formats_pnetcdf.lmx#L470)
- [`document\netcdf\ncmpi_inq_dimid`](../../docs/core_catalog/catalog/scientific_formats_pnetcdf.lmx#L471)
- [`document\netcdf\ncmpi_inq_dimlen`](../../docs/core_catalog/catalog/scientific_formats_pnetcdf.lmx#L472)
- [`document\netcdf\ncmpi_inq_dimname`](../../docs/core_catalog/catalog/scientific_formats_pnetcdf.lmx#L473)
- [`document\netcdf\ncmpi_inq_unlimdim`](../../docs/core_catalog/catalog/scientific_formats_pnetcdf.lmx#L495)
- [`document\netcdf\ncmpi_inq_vardimid`](../../docs/core_catalog/catalog/scientific_formats_pnetcdf.lmx#L498)
- [`document\netcdf\ncmpi_rename_dim`](../../docs/core_catalog/catalog/scientific_formats_pnetcdf.lmx#L1019)

<a id="purpose-storage"></a>
## Storage, filters and cache

- [`document\netcdf\NC_NOOP_inq_filter_avail`](../../docs/core_catalog/catalog/scientific_formats_netcdf.lmx#L135)
- [`document\netcdf\nc_close_memio`](../../docs/core_catalog/catalog/scientific_formats_netcdf.lmx#L262)
- [`document\netcdf\nc_get_alignment`](../../docs/core_catalog/catalog/scientific_formats_netcdf.lmx#L299)
- [`document\netcdf\nc_get_chunk_cache`](../../docs/core_catalog/catalog/scientific_formats_netcdf.lmx#L315)
- [`document\netcdf\nc_get_meta_block_size`](../../docs/core_catalog/catalog/scientific_formats_netcdf.lmx#L316)
- [`document\netcdf\nc_inq_base_pe`](../../docs/core_catalog/catalog/scientific_formats_netcdf.lmx#L401)
- [`document\netcdf\nc_inq_filter_avail`](../../docs/core_catalog/catalog/scientific_formats_netcdf.lmx#L421)
- [`document\netcdf\nc_open_memio`](../../docs/core_catalog/catalog/scientific_formats_netcdf.lmx#L473)
- [`document\netcdf\nc_set_alignment`](../../docs/core_catalog/catalog/scientific_formats_netcdf.lmx#L579)
- [`document\netcdf\nc_set_base_pe`](../../docs/core_catalog/catalog/scientific_formats_netcdf.lmx#L580)
- [`document\netcdf\nc_set_chunk_cache`](../../docs/core_catalog/catalog/scientific_formats_netcdf.lmx#L581)
- [`document\netcdf\nc_set_meta_block_size`](../../docs/core_catalog/catalog/scientific_formats_netcdf.lmx#L585)
- [`document\netcdf\nc_show_metadata`](../../docs/core_catalog/catalog/scientific_formats_netcdf.lmx#L587)
- [`document\netcdf\ncaux_class_alignment`](../../docs/core_catalog/catalog/scientific_formats_netcdf.lmx#L602)
- [`document\netcdf\ncaux_h5filterspec_fix8`](../../docs/core_catalog/catalog/scientific_formats_netcdf.lmx#L607)
- [`document\netcdf\ncaux_h5filterspec_free`](../../docs/core_catalog/catalog/scientific_formats_netcdf.lmx#L608)

<a id="purpose-support"></a>
## Supporting lists, strings and data

- [`document\netcdf\nc_advise`](../../docs/core_catalog/catalog/scientific_formats_netcdf.lmx#L260)
- [`document\netcdf\ncaux_add_field`](../../docs/core_catalog/catalog/scientific_formats_netcdf.lmx#L600)
- [`document\netcdf\ncaux_dump_data`](../../docs/core_catalog/catalog/scientific_formats_netcdf.lmx#L605)
- [`document\netcdf\ncaux_readfile`](../../docs/core_catalog/catalog/scientific_formats_netcdf.lmx#L624)
- [`document\netcdf\ncaux_writefile`](../../docs/core_catalog/catalog/scientific_formats_netcdf.lmx#L628)
- [`document\netcdf\vlistexpand`](../../docs/core_catalog/catalog/scientific_formats_netcdf.lmx#L687)
- [`document\netcdf\vlistfirst`](../../docs/core_catalog/catalog/scientific_formats_netcdf.lmx#L688)
- [`document\netcdf\vlistfree`](../../docs/core_catalog/catalog/scientific_formats_netcdf.lmx#L689)
- [`document\netcdf\vlistfreeall`](../../docs/core_catalog/catalog/scientific_formats_netcdf.lmx#L690)
- [`document\netcdf\vlistget`](../../docs/core_catalog/catalog/scientific_formats_netcdf.lmx#L691)
- [`document\netcdf\vlistinsert`](../../docs/core_catalog/catalog/scientific_formats_netcdf.lmx#L692)
- [`document\netcdf\vlistnew`](../../docs/core_catalog/catalog/scientific_formats_netcdf.lmx#L694)
- [`document\netcdf\vlistpush`](../../docs/core_catalog/catalog/scientific_formats_netcdf.lmx#L695)
- [`document\netcdf\vlistremove`](../../docs/core_catalog/catalog/scientific_formats_netcdf.lmx#L696)
- [`document\netcdf\vsappend`](../../docs/core_catalog/catalog/scientific_formats_netcdf.lmx#L698)
- [`document\netcdf\vsappendn`](../../docs/core_catalog/catalog/scientific_formats_netcdf.lmx#L699)
- [`document\netcdf\vsclone`](../../docs/core_catalog/catalog/scientific_formats_netcdf.lmx#L702)
- [`document\netcdf\vsexpand`](../../docs/core_catalog/catalog/scientific_formats_netcdf.lmx#L704)
- [`document\netcdf\vsextract`](../../docs/core_catalog/catalog/scientific_formats_netcdf.lmx#L705)
- [`document\netcdf\vsfree`](../../docs/core_catalog/catalog/scientific_formats_netcdf.lmx#L706)
- [`document\netcdf\vsgetp`](../../docs/core_catalog/catalog/scientific_formats_netcdf.lmx#L707)
- [`document\netcdf\vsinsertn`](../../docs/core_catalog/catalog/scientific_formats_netcdf.lmx#L708)
- [`document\netcdf\vsnew`](../../docs/core_catalog/catalog/scientific_formats_netcdf.lmx#L710)
- [`document\netcdf\vsremoven`](../../docs/core_catalog/catalog/scientific_formats_netcdf.lmx#L712)
- [`document\netcdf\vssetalloc`](../../docs/core_catalog/catalog/scientific_formats_netcdf.lmx#L713)
- [`document\netcdf\vssetcontents`](../../docs/core_catalog/catalog/scientific_formats_netcdf.lmx#L714)
- [`document\netcdf\vssetlength`](../../docs/core_catalog/catalog/scientific_formats_netcdf.lmx#L716)

[All operator groups](../operators.en.md)
