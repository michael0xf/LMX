# Types and compound values

Types and compound values — the netCDF library.

[All operator groups](../operators.en.md) · [Multidimensional scientific data](document-netcdf.en.md)

Group: `document\netcdf`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| netCDF | [Help](../../docs/core_catalog/bindings/scientific_formats_netcdf.help.lmx) | [Adapters](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3) | Reading and writing scientific arrays, dimensions, variables and metadata. |

<a id="purpose-types"></a>
## Types and compound values

User-defined types describe compounds, enums, opaque data and variable-length values. Define a type before variables that use it; queries expose its size and structure.

### Compound types and fields

- `document\netcdf\NC_NOTNC4_def_compound`
- `document\netcdf\NC_NOTNC4_inq_compound_field`
- `document\netcdf\NC_NOTNC4_inq_compound_fieldindex`
- `document\netcdf\NC_NOTNC4_insert_array_compound`
- `document\netcdf\NC_NOTNC4_insert_compound`
- `document\netcdf\nc_def_compound`
- `document\netcdf\nc_inq_compound`
- `document\netcdf\nc_inq_compound_field`
- `document\netcdf\nc_inq_compound_fielddim_sizes`
- `document\netcdf\nc_inq_compound_fieldindex`
- `document\netcdf\nc_inq_compound_fieldname`
- `document\netcdf\nc_inq_compound_fieldndims`
- `document\netcdf\nc_inq_compound_fieldoffset`
- `document\netcdf\nc_inq_compound_fieldtype`
- `document\netcdf\nc_inq_compound_name`
- `document\netcdf\nc_inq_compound_nfields`
- `document\netcdf\nc_inq_compound_size`
- `document\netcdf\nc_insert_array_compound`
- `document\netcdf\nc_insert_compound`
- `document\netcdf\ncaux_abort_compound`
- `document\netcdf\ncaux_begin_compound`
- `document\netcdf\ncaux_end_compound`

### Enumerations

- `document\netcdf\NC_NOTNC4_def_enum`
- `document\netcdf\NC_NOTNC4_inq_enum_ident`
- `document\netcdf\NC_NOTNC4_inq_enum_member`
- `document\netcdf\NC_NOTNC4_insert_enum`
- `document\netcdf\nc_def_enum`
- `document\netcdf\nc_inq_enum`
- `document\netcdf\nc_inq_enum_ident`
- `document\netcdf\nc_inq_enum_member`
- `document\netcdf\nc_insert_enum`

### Variable-length and opaque values

- `document\netcdf\NC_NOTNC4_def_opaque`
- `document\netcdf\NC_NOTNC4_def_vlen`
- `document\netcdf\nc_def_opaque`
- `document\netcdf\nc_def_vlen`
- `document\netcdf\nc_free_vlen`
- `document\netcdf\nc_free_vlens`
- `document\netcdf\nc_inq_opaque`
- `document\netcdf\nc_inq_vlen`

### Copying and releasing values

- `document\netcdf\nc_copy_data` — Copy vector of arbitrary type instances.
- `document\netcdf\nc_copy_data_all`
- `document\netcdf\nc_free_string`
- `document\netcdf\nc_reclaim_data`
- `document\netcdf\nc_reclaim_data_all`
- `document\netcdf\ncaux_copy_data`
- `document\netcdf\ncaux_copy_data_all`
- `document\netcdf\ncaux_reclaim_data`
- `document\netcdf\ncaux_reclaim_data_all`

### Type lookup, size and alignment

- `document\netcdf\NC_NOTNC4_inq_typeid`
- `document\netcdf\NC_NOTNC4_inq_typeids`
- `document\netcdf\NC_NOTNC4_inq_user_type`
- `document\netcdf\nc_inq_type`
- `document\netcdf\nc_inq_typeid`
- `document\netcdf\nc_inq_typeids`
- `document\netcdf\nc_inq_user_type`
- `document\netcdf\ncaux_inq_any_type`
- `document\netcdf\ncaux_type_alignment`
- `document\netcdf\nctypelen`

[All operator groups](../operators.en.md) · [Multidimensional scientific data](document-netcdf.en.md)
