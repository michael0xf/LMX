# Attributes

Attributes — the netCDF and PnetCDF libraries.

[All operator groups](../operators.en.md) · [Multidimensional scientific data](document-netcdf.en.md)

Group: `document\netcdf`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| netCDF | [Help](../../docs/core_catalog/bindings/scientific_formats_netcdf.help.lmx) | [Adapters](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3) | Reading and writing scientific arrays, dimensions, variables and metadata. |
| PnetCDF | [Help](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.help.lmx) | [Adapters](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3) | Parallel NetCDF exposes scientific-array metadata and I/O through MPI-aware file handles. |

<a id="purpose-attributes"></a>
## Attributes

An attribute is a named value attached to a variable or file. Typed get/put variants select the in-memory representation; copying and renaming are separate metadata operations.

### Reading attribute values

- `document\netcdf\nc_get_att`
- `document\netcdf\nc_get_att_double`
- `document\netcdf\nc_get_att_float`
- `document\netcdf\nc_get_att_int`
- `document\netcdf\nc_get_att_long`
- `document\netcdf\nc_get_att_longlong`
- `document\netcdf\nc_get_att_schar`
- `document\netcdf\nc_get_att_short`
- `document\netcdf\nc_get_att_string`
- `document\netcdf\nc_get_att_text`
- `document\netcdf\nc_get_att_ubyte`
- `document\netcdf\nc_get_att_uchar`
- `document\netcdf\nc_get_att_uint`
- `document\netcdf\nc_get_att_ulonglong`
- `document\netcdf\nc_get_att_ushort`
- `document\netcdf\ncmpi_get_att`
- `document\netcdf\ncmpi_get_att_double`
- `document\netcdf\ncmpi_get_att_float`
- `document\netcdf\ncmpi_get_att_int`
- `document\netcdf\ncmpi_get_att_long`
- `document\netcdf\ncmpi_get_att_longlong`
- `document\netcdf\ncmpi_get_att_schar`
- `document\netcdf\ncmpi_get_att_short`
- `document\netcdf\ncmpi_get_att_text`
- `document\netcdf\ncmpi_get_att_ubyte`
- `document\netcdf\ncmpi_get_att_uchar`
- `document\netcdf\ncmpi_get_att_uint`
- `document\netcdf\ncmpi_get_att_ulonglong`
- `document\netcdf\ncmpi_get_att_ushort`

### Writing attribute values

- `document\netcdf\NC_RO_put_att`
- `document\netcdf\nc_put_att`
- `document\netcdf\nc_put_att_double`
- `document\netcdf\nc_put_att_float`
- `document\netcdf\nc_put_att_int`
- `document\netcdf\nc_put_att_long`
- `document\netcdf\nc_put_att_longlong`
- `document\netcdf\nc_put_att_schar`
- `document\netcdf\nc_put_att_short`
- `document\netcdf\nc_put_att_string`
- `document\netcdf\nc_put_att_text`
- `document\netcdf\nc_put_att_ubyte`
- `document\netcdf\nc_put_att_uchar`
- `document\netcdf\nc_put_att_uint`
- `document\netcdf\nc_put_att_ulonglong`
- `document\netcdf\nc_put_att_ushort`
- `document\netcdf\ncmpi_put_att`
- `document\netcdf\ncmpi_put_att_double`
- `document\netcdf\ncmpi_put_att_float`
- `document\netcdf\ncmpi_put_att_int`
- `document\netcdf\ncmpi_put_att_long`
- `document\netcdf\ncmpi_put_att_longlong`
- `document\netcdf\ncmpi_put_att_schar`
- `document\netcdf\ncmpi_put_att_short`
- `document\netcdf\ncmpi_put_att_text`
- `document\netcdf\ncmpi_put_att_ubyte`
- `document\netcdf\ncmpi_put_att_uchar`
- `document\netcdf\ncmpi_put_att_uint`
- `document\netcdf\ncmpi_put_att_ulonglong`
- `document\netcdf\ncmpi_put_att_ushort`

### Attribute names, types and changes

- `document\netcdf\NC_RO_del_att`
- `document\netcdf\NC_RO_rename_att`
- `document\netcdf\cdl_hdr_inq_attr`
- `document\netcdf\nc_copy_att`
- `document\netcdf\nc_del_att`
- `document\netcdf\nc_inq_att`
- `document\netcdf\nc_inq_attid`
- `document\netcdf\nc_inq_attlen`
- `document\netcdf\nc_inq_attname`
- `document\netcdf\nc_inq_atttype`
- `document\netcdf\nc_rename_att`
- `document\netcdf\ncattcopy`
- `document\netcdf\ncattdel`
- `document\netcdf\ncattget`
- `document\netcdf\ncattinq`
- `document\netcdf\ncattname`
- `document\netcdf\ncattput`
- `document\netcdf\ncattrename`
- `document\netcdf\ncmpi_buffer_attach`
- `document\netcdf\ncmpi_copy_att`
- `document\netcdf\ncmpi_del_att`
- `document\netcdf\ncmpi_inq_att`
- `document\netcdf\ncmpi_inq_attid`
- `document\netcdf\ncmpi_inq_attlen`
- `document\netcdf\ncmpi_inq_attname`
- `document\netcdf\ncmpi_inq_atttype`
- `document\netcdf\ncmpi_rename_att`

[All operator groups](../operators.en.md) · [Multidimensional scientific data](document-netcdf.en.md)
