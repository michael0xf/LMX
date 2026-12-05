# Types and compound values

Types and compound values — the netCDF library.

[All operator groups](../operators.en.md) · [Multidimensional scientific data](document-netcdf.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document\netcdf`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| netCDF | [Help](../../docs/core_catalog/bindings/scientific_formats_netcdf.help.lmx) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L75714) | Reading and writing scientific arrays, dimensions, variables and metadata. |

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

- [`document\netcdf\NC_NOTNC4_def_compound`](../../docs/core_catalog/bindings/document.lm2#L76199)
- [`document\netcdf\NC_NOTNC4_inq_compound_field`](../../docs/core_catalog/bindings/document.lm2#L75847)
- [`document\netcdf\NC_NOTNC4_inq_compound_fieldindex`](../../docs/core_catalog/bindings/document.lm2#L75895)
- [`document\netcdf\NC_NOTNC4_insert_array_compound`](../../docs/core_catalog/bindings/document.lm2#L75974)
- [`document\netcdf\NC_NOTNC4_insert_compound`](../../docs/core_catalog/bindings/document.lm2#L75957)
- [`document\netcdf\nc_def_compound`](../../docs/core_catalog/bindings/document.lm2#L79453)
- [`document\netcdf\nc_inq_compound`](../../docs/core_catalog/bindings/document.lm2#L77914)
- [`document\netcdf\nc_inq_compound_field`](../../docs/core_catalog/bindings/document.lm2#L76912)
- [`document\netcdf\nc_inq_compound_fielddim_sizes`](../../docs/core_catalog/bindings/document.lm2#L76827)
- [`document\netcdf\nc_inq_compound_fieldindex`](../../docs/core_catalog/bindings/document.lm2#L78378)
- [`document\netcdf\nc_inq_compound_fieldname`](../../docs/core_catalog/bindings/document.lm2#L76853)
- [`document\netcdf\nc_inq_compound_fieldndims`](../../docs/core_catalog/bindings/document.lm2#L76866)
- [`document\netcdf\nc_inq_compound_fieldoffset`](../../docs/core_catalog/bindings/document.lm2#L76879)
- [`document\netcdf\nc_inq_compound_fieldtype`](../../docs/core_catalog/bindings/document.lm2#L76840)
- [`document\netcdf\nc_inq_compound_name`](../../docs/core_catalog/bindings/document.lm2#L77280)
- [`document\netcdf\nc_inq_compound_nfields`](../../docs/core_catalog/bindings/document.lm2#L77292)
- [`document\netcdf\nc_inq_compound_size`](../../docs/core_catalog/bindings/document.lm2#L77304)
- [`document\netcdf\nc_insert_array_compound`](../../docs/core_catalog/bindings/document.lm2#L78826)
- [`document\netcdf\nc_insert_compound`](../../docs/core_catalog/bindings/document.lm2#L78878)
- [`document\netcdf\ncaux_abort_compound`](../../docs/core_catalog/bindings/document.lm2#L79778)
- [`document\netcdf\ncaux_begin_compound`](../../docs/core_catalog/bindings/document.lm2#L79179)
- [`document\netcdf\ncaux_end_compound`](../../docs/core_catalog/bindings/document.lm2#L79789)

### Enumerations

| Arguments | Meaning and use |
| --- | --- |
| `ncid` | A file/group ID and, for data operations, a variable ID. In/out suffixes distinguish copy source and destination. |
| `name` | An object/attribute name or file path. For inq operations, a name is either a lookup key or a returned value as defined by the method signature. |
| `xtype`, `typeidp`, `base_typeid`, `base_nc_typep` | The stored/transferred value’s type. Arguments ending in p return a type ID where the method creates or queries one. |
| `value`, `base_typeid`, `base_nc_typep`, `base_sizep`, `num_membersp`, `identifier`, `idx` | An enum’s base integer type, member name/value or index. Queries separately return base-type size and member count. |

- [`document\netcdf\NC_NOTNC4_def_enum`](../../docs/core_catalog/bindings/document.lm2#L75890)
- [`document\netcdf\NC_NOTNC4_inq_enum_ident`](../../docs/core_catalog/bindings/document.lm2#L75876)
- [`document\netcdf\NC_NOTNC4_inq_enum_member`](../../docs/core_catalog/bindings/document.lm2#L75862)
- [`document\netcdf\NC_NOTNC4_insert_enum`](../../docs/core_catalog/bindings/document.lm2#L75905)
- [`document\netcdf\nc_def_enum`](../../docs/core_catalog/bindings/document.lm2#L77928)
- [`document\netcdf\nc_inq_enum`](../../docs/core_catalog/bindings/document.lm2#L77632)
- [`document\netcdf\nc_inq_enum_ident`](../../docs/core_catalog/bindings/document.lm2#L76926)
- [`document\netcdf\nc_inq_enum_member`](../../docs/core_catalog/bindings/document.lm2#L76894)
- [`document\netcdf\nc_insert_enum`](../../docs/core_catalog/bindings/document.lm2#L78417)

### Variable-length and opaque values

| Arguments | Meaning and use |
| --- | --- |
| `ncid` | A file/group ID and, for data operations, a variable ID. In/out suffixes distinguish copy source and destination. |
| `name` | An object/attribute name or file path. For inq operations, a name is either a lookup key or a returned value as defined by the method signature. |
| `xtype`, `xtypep`, `base_typeid`, `base_nc_typep` | The stored/transferred value’s type. Arguments ending in p return a type ID where the method creates or queries one. |
| `size`, `sizep`, `vl`, `vlens`, `nelems`, `datum_sizep` | An opaque datatype size or variable-length values. Vl/vlens supplies one value or an array; nelems is the array’s element count. |

- [`document\netcdf\NC_NOTNC4_def_opaque`](../../docs/core_catalog/bindings/document.lm2#L76204)
- [`document\netcdf\NC_NOTNC4_def_vlen`](../../docs/core_catalog/bindings/document.lm2#L76093)
- [`document\netcdf\nc_def_opaque`](../../docs/core_catalog/bindings/document.lm2#L79466)
- [`document\netcdf\nc_def_vlen`](../../docs/core_catalog/bindings/document.lm2#L79192)
- [`document\netcdf\nc_free_vlen`](../../docs/core_catalog/bindings/document.lm2#L79848)
- [`document\netcdf\nc_free_vlens`](../../docs/core_catalog/bindings/document.lm2#L79515)
- [`document\netcdf\nc_inq_opaque`](../../docs/core_catalog/bindings/document.lm2#L78404)
- [`document\netcdf\nc_inq_vlen`](../../docs/core_catalog/bindings/document.lm2#L77900)

### Copying and releasing values

| Arguments | Meaning and use |
| --- | --- |
| `ncid` | A file/group ID and, for data operations, a variable ID. In/out suffixes distinguish copy source and destination. |
| `xtype`, `xtypeid` | The stored/transferred value’s type. Arguments ending in p return a type ID where the method creates or queries one. |
| `memory`, `count`, `nelems`, `copy`, `copyp`, `data` | An array and element count for deep copying/reclamation. Copyp receives a new buffer; the datatype identifies nested strings and variable-length values. |

- [`document\netcdf\nc_copy_data`](../../docs/core_catalog/bindings/document.lm2#L78795) — Copy vector of arbitrary type instances.
- [`document\netcdf\nc_copy_data_all`](../../docs/core_catalog/bindings/document.lm2#L78809)
- [`document\netcdf\nc_free_string`](../../docs/core_catalog/bindings/document.lm2#L79527)
- [`document\netcdf\nc_reclaim_data`](../../docs/core_catalog/bindings/document.lm2#L78858)
- [`document\netcdf\nc_reclaim_data_all`](../../docs/core_catalog/bindings/document.lm2#L78863)
- [`document\netcdf\ncaux_copy_data`](../../docs/core_catalog/bindings/document.lm2#L78753)
- [`document\netcdf\ncaux_copy_data_all`](../../docs/core_catalog/bindings/document.lm2#L78767)
- [`document\netcdf\ncaux_reclaim_data`](../../docs/core_catalog/bindings/document.lm2#L78840)
- [`document\netcdf\ncaux_reclaim_data_all`](../../docs/core_catalog/bindings/document.lm2#L78845)

### Type lookup, size and alignment

| Arguments | Meaning and use |
| --- | --- |
| `ncid` | A file/group ID and, for data operations, a variable ID. In/out suffixes distinguish copy source and destination. |
| `name` | An object/attribute name or file path. For inq operations, a name is either a lookup key or a returned value as defined by the method signature. |
| `xtype`, `typeidp`, `base_nc_typep`, `datatype` | The stored/transferred value’s type. Arguments ending in p return a type ID where the method creates or queries one. |
| `size`, `nfieldsp`, `classp`, `ntypes`, `typeids`, `basetypep`, `alignp`, `datatype` | Outputs for size, class, base type and alignment; typeids/ntypes returns the user-defined type list. |

- [`document\netcdf\NC_NOTNC4_inq_typeid`](../../docs/core_catalog/bindings/document.lm2#L76131)
- [`document\netcdf\NC_NOTNC4_inq_typeids`](../../docs/core_catalog/bindings/document.lm2#L76136)
- [`document\netcdf\NC_NOTNC4_inq_user_type`](../../docs/core_catalog/bindings/document.lm2#L75922)
- [`document\netcdf\nc_inq_type`](../../docs/core_catalog/bindings/document.lm2#L78391)
- [`document\netcdf\nc_inq_typeid`](../../docs/core_catalog/bindings/document.lm2#L79297)
- [`document\netcdf\nc_inq_typeids`](../../docs/core_catalog/bindings/document.lm2#L79321)
- [`document\netcdf\nc_inq_user_type`](../../docs/core_catalog/bindings/document.lm2#L78669)
- [`document\netcdf\ncaux_inq_any_type`](../../docs/core_catalog/bindings/document.lm2#L78434)
- [`document\netcdf\ncaux_type_alignment`](../../docs/core_catalog/bindings/document.lm2#L76185)
- [`document\netcdf\nctypelen`](../../docs/core_catalog/bindings/document.lm2#L75769)

[All operator groups](../operators.en.md) · [Multidimensional scientific data](document-netcdf.en.md)
