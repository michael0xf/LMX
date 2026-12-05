# Types and compound values

Types and compound values — the netCDF library.

[All operator groups](../operators.en.md) · [Multidimensional scientific data](document-netcdf.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document\netcdf`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| netCDF | [Help](../../docs/core_catalog/bindings/scientific_formats_netcdf.help.lmx) | [Adapters](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3) | Reading and writing scientific arrays, dimensions, variables and metadata. |

<a id="purpose-types"></a>
## Types and compound values

User-defined types describe compounds, enums, opaque data and variable-length values. Define a type before variables that use it; queries expose its size and structure.

### Compound types and fields

| Arguments | Meaning and use |
| --- | --- |
| `ncid` | A file/group ID and, for data operations, a variable ID. In/out suffixes distinguish copy source and destination. |
| `name` | An object/attribute name or file path. For inq operations, a name is either a lookup key or a returned value as defined by the method signature. |
| `xtype`, `xtypeid`, `typeidp` | The stored/transferred value’s type. Arguments ending in p return a type ID where the method creates or queries one. |
| `fieldid`, `sizep`, `nfieldsp`, `field_typeid`, `field_typeidp`, `offset`, `offsetp`, `dim_sizes` | Compound size, member index/type, byte offset and array-member shape. Def/insert receives this description; inq returns it through the corresponding result locations. |

- [`document\netcdf\NC_NOTNC4_def_compound`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L5017)
- [`document\netcdf\NC_NOTNC4_inq_compound_field`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L5213)
- [`document\netcdf\NC_NOTNC4_inq_compound_fieldindex`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L5232)
- [`document\netcdf\NC_NOTNC4_insert_array_compound`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L5481)
- [`document\netcdf\NC_NOTNC4_insert_compound`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L5499)
- [`document\netcdf\nc_def_compound`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L6056)
- [`document\netcdf\nc_inq_compound`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L8065)
- [`document\netcdf\nc_inq_compound_field`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L8081)
- [`document\netcdf\nc_inq_compound_fielddim_sizes`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L8100)
- [`document\netcdf\nc_inq_compound_fieldindex`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L8115)
- [`document\netcdf\nc_inq_compound_fieldname`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L8130)
- [`document\netcdf\nc_inq_compound_fieldndims`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L8145)
- [`document\netcdf\nc_inq_compound_fieldoffset`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L8160)
- [`document\netcdf\nc_inq_compound_fieldtype`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L8175)
- [`document\netcdf\nc_inq_compound_name`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L8190)
- [`document\netcdf\nc_inq_compound_nfields`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L8204)
- [`document\netcdf\nc_inq_compound_size`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L8218)
- [`document\netcdf\nc_insert_array_compound`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L9029)
- [`document\netcdf\nc_insert_compound`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L9047)
- [`document\netcdf\ncaux_abort_compound`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L11060)
- [`document\netcdf\ncaux_begin_compound`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L11088)
- [`document\netcdf\ncaux_end_compound`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L11164)

### Enumerations

| Arguments | Meaning and use |
| --- | --- |
| `ncid` | A file/group ID and, for data operations, a variable ID. In/out suffixes distinguish copy source and destination. |
| `name` | An object/attribute name or file path. For inq operations, a name is either a lookup key or a returned value as defined by the method signature. |
| `xtype`, `typeidp`, `base_typeid`, `base_nc_typep` | The stored/transferred value’s type. Arguments ending in p return a type ID where the method creates or queries one. |
| `value`, `base_typeid`, `base_nc_typep`, `base_sizep`, `num_membersp`, `identifier`, `idx` | An enum’s base integer type, member name/value or index. Queries separately return base-type size and member count. |

- [`document\netcdf\NC_NOTNC4_def_enum`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L5032)
- [`document\netcdf\NC_NOTNC4_inq_enum_ident`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L5262)
- [`document\netcdf\NC_NOTNC4_inq_enum_member`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L5277)
- [`document\netcdf\NC_NOTNC4_insert_enum`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L5515)
- [`document\netcdf\nc_def_enum`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L6086)
- [`document\netcdf\nc_inq_enum`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L8304)
- [`document\netcdf\nc_inq_enum_ident`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L8321)
- [`document\netcdf\nc_inq_enum_member`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L8336)
- [`document\netcdf\nc_insert_enum`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L9063)

### Variable-length and opaque values

| Arguments | Meaning and use |
| --- | --- |
| `ncid` | A file/group ID and, for data operations, a variable ID. In/out suffixes distinguish copy source and destination. |
| `name` | An object/attribute name or file path. For inq operations, a name is either a lookup key or a returned value as defined by the method signature. |
| `xtype`, `xtypep`, `base_typeid`, `base_nc_typep` | The stored/transferred value’s type. Arguments ending in p return a type ID where the method creates or queries one. |
| `size`, `sizep`, `vl`, `vlens`, `nelems`, `datum_sizep` | An opaque datatype size or variable-length values. Vl/vlens supplies one value or an array; nelems is the array’s element count. |

- [`document\netcdf\NC_NOTNC4_def_opaque`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L5061)
- [`document\netcdf\NC_NOTNC4_def_vlen`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L5166)
- [`document\netcdf\nc_def_opaque`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L6115)
- [`document\netcdf\nc_def_vlen`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L6326)
- [`document\netcdf\nc_free_vlen`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L6428)
- [`document\netcdf\nc_free_vlens`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L6440)
- [`document\netcdf\nc_inq_opaque`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L8551)
- [`document\netcdf\nc_inq_vlen`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L9013)

### Copying and releasing values

| Arguments | Meaning and use |
| --- | --- |
| `ncid` | A file/group ID and, for data operations, a variable ID. In/out suffixes distinguish copy source and destination. |
| `xtype`, `xtypeid` | The stored/transferred value’s type. Arguments ending in p return a type ID where the method creates or queries one. |
| `memory`, `count`, `nelems`, `copy`, `copyp`, `data` | An array and element count for deep copying/reclamation. Copyp receives a new buffer; the datatype identifies nested strings and variable-length values. |

- [`document\netcdf\nc_copy_data`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L5949) — Copy vector of arbitrary type instances.
- [`document\netcdf\nc_copy_data_all`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L5965)
- [`document\netcdf\nc_free_string`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L6415)
- [`document\netcdf\nc_reclaim_data`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L10685)
- [`document\netcdf\nc_reclaim_data_all`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L10700)
- [`document\netcdf\ncaux_copy_data`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L11116)
- [`document\netcdf\ncaux_copy_data_all`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L11132)
- [`document\netcdf\ncaux_reclaim_data`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L11421)
- [`document\netcdf\ncaux_reclaim_data_all`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L11436)

### Type lookup, size and alignment

| Arguments | Meaning and use |
| --- | --- |
| `ncid` | A file/group ID and, for data operations, a variable ID. In/out suffixes distinguish copy source and destination. |
| `name` | An object/attribute name or file path. For inq operations, a name is either a lookup key or a returned value as defined by the method signature. |
| `xtype`, `typeidp`, `base_nc_typep`, `datatype` | The stored/transferred value’s type. Arguments ending in p return a type ID where the method creates or queries one. |
| `size`, `nfieldsp`, `classp`, `ntypes`, `typeids`, `basetypep`, `alignp`, `datatype` | Outputs for size, class, base type and alignment; typeids/ntypes returns the user-defined type list. |

- [`document\netcdf\NC_NOTNC4_inq_typeid`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L5375)
- [`document\netcdf\NC_NOTNC4_inq_typeids`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L5389)
- [`document\netcdf\NC_NOTNC4_inq_user_type`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L5403)
- [`document\netcdf\nc_inq_type`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L8580)
- [`document\netcdf\nc_inq_typeid`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L8611)
- [`document\netcdf\nc_inq_typeids`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L8625)
- [`document\netcdf\nc_inq_user_type`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L8680)
- [`document\netcdf\ncaux_inq_any_type`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L11246)
- [`document\netcdf\ncaux_type_alignment`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L11451)
- [`document\netcdf\nctypelen`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L11808)

[All operator groups](../operators.en.md) · [Multidimensional scientific data](document-netcdf.en.md)
