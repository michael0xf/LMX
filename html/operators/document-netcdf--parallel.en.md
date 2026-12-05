# Parallel operations and requests

Parallel operations and requests — the netCDF and PnetCDF libraries.

[All operator groups](../operators.en.md) · [Multidimensional scientific data](document-netcdf.en.md)

Group: `document\netcdf`.

| Library | Help | Adapters | Catalog |
| --- | --- | --- | --- |
| netCDF | [Help](../../docs/core_catalog/bindings/scientific_formats_netcdf.help.lmx) | [Adapters](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3) | [Catalog](../../docs/core_catalog/catalog/scientific_formats_netcdf.lmx) |
| PnetCDF | [Help](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.help.lmx) | [Adapters](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3) | [Catalog](../../docs/core_catalog/catalog/scientific_formats_pnetcdf.lmx) |

<a id="purpose-parallel"></a>
## Parallel operations and requests

- [`document\netcdf\nc_create_par`](../../docs/core_catalog/catalog/scientific_formats_netcdf.lmx#L269)
- [`document\netcdf\nc_create_par_fortran`](../../docs/core_catalog/catalog/scientific_formats_netcdf.lmx#L270)
- [`document\netcdf\nc_open_par`](../../docs/core_catalog/catalog/scientific_formats_netcdf.lmx#L474)
- [`document\netcdf\nc_open_par_fortran`](../../docs/core_catalog/catalog/scientific_formats_netcdf.lmx#L475)
- [`document\netcdf\ncaux_h5filterspec_parse`](../../docs/core_catalog/catalog/scientific_formats_netcdf.lmx#L609)
- [`document\netcdf\ncaux_h5filterspec_parse_parameter`](../../docs/core_catalog/catalog/scientific_formats_netcdf.lmx#L610)
- [`document\netcdf\ncaux_h5filterspec_parselist`](../../docs/core_catalog/catalog/scientific_formats_netcdf.lmx#L611)
- [`document\netcdf\ncaux_parse_provenance`](../../docs/core_catalog/catalog/scientific_formats_netcdf.lmx#L613) — Provide a parser for _NCProperties attribute.
- [`document\netcdf\ncmpi__enddef`](../../docs/core_catalog/catalog/scientific_formats_pnetcdf.lmx#L114)
- [`document\netcdf\ncmpi_abort`](../../docs/core_catalog/catalog/scientific_formats_pnetcdf.lmx#L115)
- [`document\netcdf\ncmpi_begin_indep_data`](../../docs/core_catalog/catalog/scientific_formats_pnetcdf.lmx#L116)
- [`document\netcdf\ncmpi_buffer_detach`](../../docs/core_catalog/catalog/scientific_formats_pnetcdf.lmx#L196)
- [`document\netcdf\ncmpi_cancel`](../../docs/core_catalog/catalog/scientific_formats_pnetcdf.lmx#L197)
- [`document\netcdf\ncmpi_close`](../../docs/core_catalog/catalog/scientific_formats_pnetcdf.lmx#L198)
- [`document\netcdf\ncmpi_create`](../../docs/core_catalog/catalog/scientific_formats_pnetcdf.lmx#L200)
- [`document\netcdf\ncmpi_delete`](../../docs/core_catalog/catalog/scientific_formats_pnetcdf.lmx#L205)
- [`document\netcdf\ncmpi_end_indep_data`](../../docs/core_catalog/catalog/scientific_formats_pnetcdf.lmx#L206)
- [`document\netcdf\ncmpi_enddef`](../../docs/core_catalog/catalog/scientific_formats_pnetcdf.lmx#L207)
- [`document\netcdf\ncmpi_flush`](../../docs/core_catalog/catalog/scientific_formats_pnetcdf.lmx#L209)
- [`document\netcdf\ncmpi_get_file_info`](../../docs/core_catalog/catalog/scientific_formats_pnetcdf.lmx#L224)
- [`document\netcdf\ncmpi_inq`](../../docs/core_catalog/catalog/scientific_formats_pnetcdf.lmx#L461)
- [`document\netcdf\ncmpi_inq_buffer_size`](../../docs/core_catalog/catalog/scientific_formats_pnetcdf.lmx#L467)
- [`document\netcdf\ncmpi_inq_buffer_usage`](../../docs/core_catalog/catalog/scientific_formats_pnetcdf.lmx#L468)
- [`document\netcdf\ncmpi_inq_default_format`](../../docs/core_catalog/catalog/scientific_formats_pnetcdf.lmx#L469)
- [`document\netcdf\ncmpi_inq_file_format`](../../docs/core_catalog/catalog/scientific_formats_pnetcdf.lmx#L474)
- [`document\netcdf\ncmpi_inq_file_info`](../../docs/core_catalog/catalog/scientific_formats_pnetcdf.lmx#L475)
- [`document\netcdf\ncmpi_inq_files_opened`](../../docs/core_catalog/catalog/scientific_formats_pnetcdf.lmx#L476)
- [`document\netcdf\ncmpi_inq_format`](../../docs/core_catalog/catalog/scientific_formats_pnetcdf.lmx#L477)
- [`document\netcdf\ncmpi_inq_get_size`](../../docs/core_catalog/catalog/scientific_formats_pnetcdf.lmx#L478)
- [`document\netcdf\ncmpi_inq_header_extent`](../../docs/core_catalog/catalog/scientific_formats_pnetcdf.lmx#L479)
- [`document\netcdf\ncmpi_inq_header_size`](../../docs/core_catalog/catalog/scientific_formats_pnetcdf.lmx#L480)
- [`document\netcdf\ncmpi_inq_libvers`](../../docs/core_catalog/catalog/scientific_formats_pnetcdf.lmx#L481)
- [`document\netcdf\ncmpi_inq_malloc_list`](../../docs/core_catalog/catalog/scientific_formats_pnetcdf.lmx#L482)
- [`document\netcdf\ncmpi_inq_malloc_max_size`](../../docs/core_catalog/catalog/scientific_formats_pnetcdf.lmx#L483)
- [`document\netcdf\ncmpi_inq_malloc_size`](../../docs/core_catalog/catalog/scientific_formats_pnetcdf.lmx#L484)
- [`document\netcdf\ncmpi_inq_natts`](../../docs/core_catalog/catalog/scientific_formats_pnetcdf.lmx#L485)
- [`document\netcdf\ncmpi_inq_ndims`](../../docs/core_catalog/catalog/scientific_formats_pnetcdf.lmx#L486)
- [`document\netcdf\ncmpi_inq_nreqs`](../../docs/core_catalog/catalog/scientific_formats_pnetcdf.lmx#L487)
- [`document\netcdf\ncmpi_inq_nvars`](../../docs/core_catalog/catalog/scientific_formats_pnetcdf.lmx#L490)
- [`document\netcdf\ncmpi_inq_put_size`](../../docs/core_catalog/catalog/scientific_formats_pnetcdf.lmx#L492)
- [`document\netcdf\ncmpi_inq_recsize`](../../docs/core_catalog/catalog/scientific_formats_pnetcdf.lmx#L493)
- [`document\netcdf\ncmpi_inq_striping`](../../docs/core_catalog/catalog/scientific_formats_pnetcdf.lmx#L494)
- [`document\netcdf\ncmpi_inq_version`](../../docs/core_catalog/catalog/scientific_formats_pnetcdf.lmx#L505)
- [`document\netcdf\ncmpi_open`](../../docs/core_catalog/catalog/scientific_formats_pnetcdf.lmx#L844)
- [`document\netcdf\ncmpi_redef`](../../docs/core_catalog/catalog/scientific_formats_pnetcdf.lmx#L1017)
- [`document\netcdf\ncmpi_set_default_format`](../../docs/core_catalog/catalog/scientific_formats_pnetcdf.lmx#L1021)
- [`document\netcdf\ncmpi_set_fill`](../../docs/core_catalog/catalog/scientific_formats_pnetcdf.lmx#L1022)
- [`document\netcdf\ncmpi_strerrno`](../../docs/core_catalog/catalog/scientific_formats_pnetcdf.lmx#L1023)
- [`document\netcdf\ncmpi_strerror`](../../docs/core_catalog/catalog/scientific_formats_pnetcdf.lmx#L1024)
- [`document\netcdf\ncmpi_sync`](../../docs/core_catalog/catalog/scientific_formats_pnetcdf.lmx#L1025)
- [`document\netcdf\ncmpi_sync_numrecs`](../../docs/core_catalog/catalog/scientific_formats_pnetcdf.lmx#L1026)
- [`document\netcdf\ncmpi_wait`](../../docs/core_catalog/catalog/scientific_formats_pnetcdf.lmx#L1027)
- [`document\netcdf\ncmpi_wait_all`](../../docs/core_catalog/catalog/scientific_formats_pnetcdf.lmx#L1028)

[All operator groups](../operators.en.md) · [Multidimensional scientific data](document-netcdf.en.md)
