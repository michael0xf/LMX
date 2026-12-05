# Reading variables — 2

Reading variables — the netCDF and PnetCDF libraries.

[All operator groups](../operators.en.md) · [Multidimensional scientific data](document-netcdf.en.md)

Group: `document\netcdf`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| netCDF | [Help](../../docs/core_catalog/bindings/scientific_formats_netcdf.help.lmx) | [Adapters](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3) | Reading and writing scientific arrays, dimensions, variables and metadata. |
| PnetCDF | [Help](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.help.lmx) | [Adapters](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3) | Parallel NetCDF exposes scientific-array metadata and I/O through MPI-aware file handles. |

<a id="purpose-read"></a>
## Reading variables

The family selects the read region: var reads a whole variable, var1 one element, vara a rectangular block, vars a strided block, and varm a block with a memory mapping. A type suffix selects the result representation.

### Multiple variables or regions

varn describes multiple rectangular regions, vard uses an MPI datatype, and mget/mput process multiple variables.

- `document\netcdf\ncmpi_iget_varn_uint`
- `document\netcdf\ncmpi_iget_varn_ulonglong`
- `document\netcdf\ncmpi_iget_varn_ushort`
- `document\netcdf\ncmpi_mget_var`
- `document\netcdf\ncmpi_mget_var1`
- `document\netcdf\ncmpi_mget_var1_all`
- `document\netcdf\ncmpi_mget_var1_double`
- `document\netcdf\ncmpi_mget_var1_double_all`
- `document\netcdf\ncmpi_mget_var1_float`
- `document\netcdf\ncmpi_mget_var1_float_all`
- `document\netcdf\ncmpi_mget_var1_int`
- `document\netcdf\ncmpi_mget_var1_int_all`
- `document\netcdf\ncmpi_mget_var1_long`
- `document\netcdf\ncmpi_mget_var1_long_all`
- `document\netcdf\ncmpi_mget_var1_longlong`
- `document\netcdf\ncmpi_mget_var1_longlong_all`
- `document\netcdf\ncmpi_mget_var1_schar`
- `document\netcdf\ncmpi_mget_var1_schar_all`
- `document\netcdf\ncmpi_mget_var1_short`
- `document\netcdf\ncmpi_mget_var1_short_all`
- `document\netcdf\ncmpi_mget_var1_text`
- `document\netcdf\ncmpi_mget_var1_text_all`
- `document\netcdf\ncmpi_mget_var1_uchar`
- `document\netcdf\ncmpi_mget_var1_uchar_all`
- `document\netcdf\ncmpi_mget_var1_uint`
- `document\netcdf\ncmpi_mget_var1_uint_all`
- `document\netcdf\ncmpi_mget_var1_ulonglong`
- `document\netcdf\ncmpi_mget_var1_ulonglong_all`
- `document\netcdf\ncmpi_mget_var1_ushort`
- `document\netcdf\ncmpi_mget_var1_ushort_all`
- `document\netcdf\ncmpi_mget_var_all`
- `document\netcdf\ncmpi_mget_var_double`
- `document\netcdf\ncmpi_mget_var_double_all`
- `document\netcdf\ncmpi_mget_var_float`
- `document\netcdf\ncmpi_mget_var_float_all`
- `document\netcdf\ncmpi_mget_var_int`
- `document\netcdf\ncmpi_mget_var_int_all`
- `document\netcdf\ncmpi_mget_var_long`
- `document\netcdf\ncmpi_mget_var_long_all`
- `document\netcdf\ncmpi_mget_var_longlong`
- `document\netcdf\ncmpi_mget_var_longlong_all`
- `document\netcdf\ncmpi_mget_var_schar`
- `document\netcdf\ncmpi_mget_var_schar_all`
- `document\netcdf\ncmpi_mget_var_short`
- `document\netcdf\ncmpi_mget_var_short_all`
- `document\netcdf\ncmpi_mget_var_text`
- `document\netcdf\ncmpi_mget_var_text_all`
- `document\netcdf\ncmpi_mget_var_uchar`
- `document\netcdf\ncmpi_mget_var_uchar_all`
- `document\netcdf\ncmpi_mget_var_uint`
- `document\netcdf\ncmpi_mget_var_uint_all`
- `document\netcdf\ncmpi_mget_var_ulonglong`
- `document\netcdf\ncmpi_mget_var_ulonglong_all`
- `document\netcdf\ncmpi_mget_var_ushort`
- `document\netcdf\ncmpi_mget_var_ushort_all`
- `document\netcdf\ncmpi_mget_vara`
- `document\netcdf\ncmpi_mget_vara_all`
- `document\netcdf\ncmpi_mget_vara_double`
- `document\netcdf\ncmpi_mget_vara_double_all`
- `document\netcdf\ncmpi_mget_vara_float`
- `document\netcdf\ncmpi_mget_vara_float_all`
- `document\netcdf\ncmpi_mget_vara_int`
- `document\netcdf\ncmpi_mget_vara_int_all`
- `document\netcdf\ncmpi_mget_vara_long`
- `document\netcdf\ncmpi_mget_vara_long_all`
- `document\netcdf\ncmpi_mget_vara_longlong`
- `document\netcdf\ncmpi_mget_vara_longlong_all`
- `document\netcdf\ncmpi_mget_vara_schar`
- `document\netcdf\ncmpi_mget_vara_schar_all`
- `document\netcdf\ncmpi_mget_vara_short`
- `document\netcdf\ncmpi_mget_vara_short_all`
- `document\netcdf\ncmpi_mget_vara_text`
- `document\netcdf\ncmpi_mget_vara_text_all`
- `document\netcdf\ncmpi_mget_vara_uchar`
- `document\netcdf\ncmpi_mget_vara_uchar_all`
- `document\netcdf\ncmpi_mget_vara_uint`
- `document\netcdf\ncmpi_mget_vara_uint_all`
- `document\netcdf\ncmpi_mget_vara_ulonglong`
- `document\netcdf\ncmpi_mget_vara_ulonglong_all`
- `document\netcdf\ncmpi_mget_vara_ushort`
- `document\netcdf\ncmpi_mget_vara_ushort_all`
- `document\netcdf\ncmpi_mget_varm`
- `document\netcdf\ncmpi_mget_varm_all`
- `document\netcdf\ncmpi_mget_varm_double`
- `document\netcdf\ncmpi_mget_varm_double_all`
- `document\netcdf\ncmpi_mget_varm_float`
- `document\netcdf\ncmpi_mget_varm_float_all`
- `document\netcdf\ncmpi_mget_varm_int`
- `document\netcdf\ncmpi_mget_varm_int_all`
- `document\netcdf\ncmpi_mget_varm_long`
- `document\netcdf\ncmpi_mget_varm_long_all`
- `document\netcdf\ncmpi_mget_varm_longlong`
- `document\netcdf\ncmpi_mget_varm_longlong_all`
- `document\netcdf\ncmpi_mget_varm_schar`
- `document\netcdf\ncmpi_mget_varm_schar_all`
- `document\netcdf\ncmpi_mget_varm_short`
- `document\netcdf\ncmpi_mget_varm_short_all`
- `document\netcdf\ncmpi_mget_varm_text`
- `document\netcdf\ncmpi_mget_varm_text_all`
- `document\netcdf\ncmpi_mget_varm_uchar`
- `document\netcdf\ncmpi_mget_varm_uchar_all`
- `document\netcdf\ncmpi_mget_varm_uint`
- `document\netcdf\ncmpi_mget_varm_uint_all`
- `document\netcdf\ncmpi_mget_varm_ulonglong`
- `document\netcdf\ncmpi_mget_varm_ulonglong_all`
- `document\netcdf\ncmpi_mget_varm_ushort`
- `document\netcdf\ncmpi_mget_varm_ushort_all`
- `document\netcdf\ncmpi_mget_vars`
- `document\netcdf\ncmpi_mget_vars_all`
- `document\netcdf\ncmpi_mget_vars_double`
- `document\netcdf\ncmpi_mget_vars_double_all`
- `document\netcdf\ncmpi_mget_vars_float`
- `document\netcdf\ncmpi_mget_vars_float_all`
- `document\netcdf\ncmpi_mget_vars_int`
- `document\netcdf\ncmpi_mget_vars_int_all`
- `document\netcdf\ncmpi_mget_vars_long`
- `document\netcdf\ncmpi_mget_vars_long_all`
- `document\netcdf\ncmpi_mget_vars_longlong`
- `document\netcdf\ncmpi_mget_vars_longlong_all`
- `document\netcdf\ncmpi_mget_vars_schar`
- `document\netcdf\ncmpi_mget_vars_schar_all`
- `document\netcdf\ncmpi_mget_vars_short`
- `document\netcdf\ncmpi_mget_vars_short_all`
- `document\netcdf\ncmpi_mget_vars_text`
- `document\netcdf\ncmpi_mget_vars_text_all`
- `document\netcdf\ncmpi_mget_vars_uchar`
- `document\netcdf\ncmpi_mget_vars_uchar_all`
- `document\netcdf\ncmpi_mget_vars_uint`
- `document\netcdf\ncmpi_mget_vars_uint_all`
- `document\netcdf\ncmpi_mget_vars_ulonglong`
- `document\netcdf\ncmpi_mget_vars_ulonglong_all`
- `document\netcdf\ncmpi_mget_vars_ushort`
- `document\netcdf\ncmpi_mget_vars_ushort_all`

### Strided blocks

stride selects the distance between adjacent elements along each file dimension.

- `document\netcdf\ncmpi_iget_vars`
- `document\netcdf\ncmpi_iget_vars_double`
- `document\netcdf\ncmpi_iget_vars_float`
- `document\netcdf\ncmpi_iget_vars_int`
- `document\netcdf\ncmpi_iget_vars_long`
- `document\netcdf\ncmpi_iget_vars_longlong`
- `document\netcdf\ncmpi_iget_vars_schar`
- `document\netcdf\ncmpi_iget_vars_short`
- `document\netcdf\ncmpi_iget_vars_text`
- `document\netcdf\ncmpi_iget_vars_uchar`
- `document\netcdf\ncmpi_iget_vars_uint`
- `document\netcdf\ncmpi_iget_vars_ulonglong`
- `document\netcdf\ncmpi_iget_vars_ushort`

### Variable-length data, caches and format interfaces

- `document\netcdf\ncrecget`
- `document\netcdf\ncvarget`
- `document\netcdf\ncvarget1`
- `document\netcdf\ncvargetg`
- `document\netcdf\ncvargets`

[All operator groups](../operators.en.md) · [Multidimensional scientific data](document-netcdf.en.md)
