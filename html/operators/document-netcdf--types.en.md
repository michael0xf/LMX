# Types and compound values

Types and compound values — the netCDF library.

[All operator groups](../operators.en.md) · [Multidimensional scientific data](document-netcdf.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document\netcdf`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| netCDF | [Help](../../docs/core_catalog/bindings/scientific_formats_netcdf.help.lmx) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L83783) | Reading and writing scientific arrays, dimensions, variables and metadata. |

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

- [`document\netcdf\NC_NOTNC4_def_compound`](../../docs/core_catalog/bindings/document.lm2#L108400)
- [`document\netcdf\NC_NOTNC4_inq_compound_field`](../../docs/core_catalog/bindings/document.lm2#L108413)
- [`document\netcdf\NC_NOTNC4_inq_compound_fieldindex`](../../docs/core_catalog/bindings/document.lm2#L108414)
- [`document\netcdf\NC_NOTNC4_insert_array_compound`](../../docs/core_catalog/bindings/document.lm2#L108431)
- [`document\netcdf\NC_NOTNC4_insert_compound`](../../docs/core_catalog/bindings/document.lm2#L108432)
- [`document\netcdf\nc_def_compound`](../../docs/core_catalog/bindings/document.lm2#L108478)
- [`document\netcdf\nc_inq_compound`](../../docs/core_catalog/bindings/document.lm2#L108609)
- [`document\netcdf\nc_inq_compound_field`](../../docs/core_catalog/bindings/document.lm2#L108610)
- [`document\netcdf\nc_inq_compound_fielddim_sizes`](../../docs/core_catalog/bindings/document.lm2#L108611)
- [`document\netcdf\nc_inq_compound_fieldindex`](../../docs/core_catalog/bindings/document.lm2#L108612)
- [`document\netcdf\nc_inq_compound_fieldname`](../../docs/core_catalog/bindings/document.lm2#L108613)
- [`document\netcdf\nc_inq_compound_fieldndims`](../../docs/core_catalog/bindings/document.lm2#L108614)
- [`document\netcdf\nc_inq_compound_fieldoffset`](../../docs/core_catalog/bindings/document.lm2#L108615)
- [`document\netcdf\nc_inq_compound_fieldtype`](../../docs/core_catalog/bindings/document.lm2#L108616)
- [`document\netcdf\nc_inq_compound_name`](../../docs/core_catalog/bindings/document.lm2#L108617)
- [`document\netcdf\nc_inq_compound_nfields`](../../docs/core_catalog/bindings/document.lm2#L108618)
- [`document\netcdf\nc_inq_compound_size`](../../docs/core_catalog/bindings/document.lm2#L108619)
- [`document\netcdf\nc_insert_array_compound`](../../docs/core_catalog/bindings/document.lm2#L108675)
- [`document\netcdf\nc_insert_compound`](../../docs/core_catalog/bindings/document.lm2#L108676)
- [`document\netcdf\ncaux_abort_compound`](../../docs/core_catalog/bindings/document.lm2#L108806)
- [`document\netcdf\ncaux_begin_compound`](../../docs/core_catalog/bindings/document.lm2#L108808)
- [`document\netcdf\ncaux_end_compound`](../../docs/core_catalog/bindings/document.lm2#L108813)

### Enumerations

| Arguments | Meaning and use |
| --- | --- |
| `ncid` | A file/group ID and, for data operations, a variable ID. In/out suffixes distinguish copy source and destination. |
| `name` | An object/attribute name or file path. For inq operations, a name is either a lookup key or a returned value as defined by the method signature. |
| `xtype`, `typeidp`, `base_typeid`, `base_nc_typep` | The stored/transferred value’s type. Arguments ending in p return a type ID where the method creates or queries one. |
| `value`, `base_typeid`, `base_nc_typep`, `base_sizep`, `num_membersp`, `identifier`, `idx` | An enum’s base integer type, member name/value or index. Queries separately return base-type size and member count. |

- [`document\netcdf\NC_NOTNC4_def_enum`](../../docs/core_catalog/bindings/document.lm2#L108401)
- [`document\netcdf\NC_NOTNC4_inq_enum_ident`](../../docs/core_catalog/bindings/document.lm2#L108416)
- [`document\netcdf\NC_NOTNC4_inq_enum_member`](../../docs/core_catalog/bindings/document.lm2#L108417)
- [`document\netcdf\NC_NOTNC4_insert_enum`](../../docs/core_catalog/bindings/document.lm2#L108433)
- [`document\netcdf\nc_def_enum`](../../docs/core_catalog/bindings/document.lm2#L108480)
- [`document\netcdf\nc_inq_enum`](../../docs/core_catalog/bindings/document.lm2#L108625)
- [`document\netcdf\nc_inq_enum_ident`](../../docs/core_catalog/bindings/document.lm2#L108626)
- [`document\netcdf\nc_inq_enum_member`](../../docs/core_catalog/bindings/document.lm2#L108627)
- [`document\netcdf\nc_insert_enum`](../../docs/core_catalog/bindings/document.lm2#L108677)

### Variable-length and opaque values

| Arguments | Meaning and use |
| --- | --- |
| `ncid` | A file/group ID and, for data operations, a variable ID. In/out suffixes distinguish copy source and destination. |
| `name` | An object/attribute name or file path. For inq operations, a name is either a lookup key or a returned value as defined by the method signature. |
| `xtype`, `xtypep`, `base_typeid`, `base_nc_typep` | The stored/transferred value’s type. Arguments ending in p return a type ID where the method creates or queries one. |
| `size`, `sizep`, `vl`, `vlens`, `nelems`, `datum_sizep` | An opaque datatype size or variable-length values. Vl/vlens supplies one value or an array; nelems is the array’s element count. |

- [`document\netcdf\NC_NOTNC4_def_opaque`](../../docs/core_catalog/bindings/document.lm2#L108403)
- [`document\netcdf\NC_NOTNC4_def_vlen`](../../docs/core_catalog/bindings/document.lm2#L108410)
- [`document\netcdf\nc_def_opaque`](../../docs/core_catalog/bindings/document.lm2#L108482)
- [`document\netcdf\nc_def_vlen`](../../docs/core_catalog/bindings/document.lm2#L108496)
- [`document\netcdf\nc_free_vlen`](../../docs/core_catalog/bindings/document.lm2#L108504)
- [`document\netcdf\nc_free_vlens`](../../docs/core_catalog/bindings/document.lm2#L108505)
- [`document\netcdf\nc_inq_opaque`](../../docs/core_catalog/bindings/document.lm2#L108643)
- [`document\netcdf\nc_inq_vlen`](../../docs/core_catalog/bindings/document.lm2#L108674)

### Copying and releasing values

| Arguments | Meaning and use |
| --- | --- |
| `ncid` | A file/group ID and, for data operations, a variable ID. In/out suffixes distinguish copy source and destination. |
| `xtype`, `xtypeid` | The stored/transferred value’s type. Arguments ending in p return a type ID where the method creates or queries one. |
| `memory`, `count`, `nelems`, `copy`, `copyp`, `data` | An array and element count for deep copying/reclamation. Copyp receives a new buffer; the datatype identifies nested strings and variable-length values. |

- [`document\netcdf\nc_copy_data`](../../docs/core_catalog/bindings/document.lm2#L108471) — Copy vector of arbitrary type instances.
- [`document\netcdf\nc_copy_data_all`](../../docs/core_catalog/bindings/document.lm2#L108472)
- [`document\netcdf\nc_free_string`](../../docs/core_catalog/bindings/document.lm2#L108503)
- [`document\netcdf\nc_reclaim_data`](../../docs/core_catalog/bindings/document.lm2#L108779)
- [`document\netcdf\nc_reclaim_data_all`](../../docs/core_catalog/bindings/document.lm2#L108780)
- [`document\netcdf\ncaux_copy_data`](../../docs/core_catalog/bindings/document.lm2#L108810)
- [`document\netcdf\ncaux_copy_data_all`](../../docs/core_catalog/bindings/document.lm2#L108811)
- [`document\netcdf\ncaux_reclaim_data`](../../docs/core_catalog/bindings/document.lm2#L108832)
- [`document\netcdf\ncaux_reclaim_data_all`](../../docs/core_catalog/bindings/document.lm2#L108833)

### Type lookup, size and alignment

| Arguments | Meaning and use |
| --- | --- |
| `ncid` | A file/group ID and, for data operations, a variable ID. In/out suffixes distinguish copy source and destination. |
| `name` | An object/attribute name or file path. For inq operations, a name is either a lookup key or a returned value as defined by the method signature. |
| `xtype`, `typeidp`, `base_nc_typep`, `datatype` | The stored/transferred value’s type. Arguments ending in p return a type ID where the method creates or queries one. |
| `size`, `nfieldsp`, `classp`, `ntypes`, `typeids`, `basetypep`, `alignp`, `datatype` | Outputs for size, class, base type and alignment; typeids/ntypes returns the user-defined type list. |

- [`document\netcdf\NC_NOTNC4_inq_typeid`](../../docs/core_catalog/bindings/document.lm2#L108424)
- [`document\netcdf\NC_NOTNC4_inq_typeids`](../../docs/core_catalog/bindings/document.lm2#L108425)
- [`document\netcdf\NC_NOTNC4_inq_user_type`](../../docs/core_catalog/bindings/document.lm2#L108426)
- [`document\netcdf\nc_inq_type`](../../docs/core_catalog/bindings/document.lm2#L108645)
- [`document\netcdf\nc_inq_typeid`](../../docs/core_catalog/bindings/document.lm2#L108647)
- [`document\netcdf\nc_inq_typeids`](../../docs/core_catalog/bindings/document.lm2#L108648)
- [`document\netcdf\nc_inq_user_type`](../../docs/core_catalog/bindings/document.lm2#L108652)
- [`document\netcdf\ncaux_inq_any_type`](../../docs/core_catalog/bindings/document.lm2#L108819)
- [`document\netcdf\ncaux_type_alignment`](../../docs/core_catalog/bindings/document.lm2#L108834)
- [`document\netcdf\nctypelen`](../../docs/core_catalog/bindings/document.lm2#L109766)

[All operator groups](../operators.en.md) · [Multidimensional scientific data](document-netcdf.en.md)
