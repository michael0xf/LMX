# Attributes

Attributes — the netCDF and PnetCDF libraries.

[All operator groups](../operators.en.md) · [Multidimensional scientific data](document-netcdf.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document\netcdf`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| netCDF | [Help](../../docs/core_catalog/bindings/scientific_formats_netcdf.help.lmx) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L75714) | Reading and writing scientific arrays, dimensions, variables and metadata. |
| PnetCDF | [Help](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.help.lmx) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L84068) | Parallel NetCDF exposes scientific-array metadata and I/O through MPI-aware file handles. |

<a id="purpose-attributes"></a>
## Attributes

An attribute is a named value attached to a variable or file. Typed get/put variants select the in-memory representation; copying and renaming are separate metadata operations.

### Reading attribute values

| Arguments | Meaning and use |
| --- | --- |
| `ncid`, `varid` | A file/group ID and, for data operations, a variable ID. In/out suffixes distinguish copy source and destination. |
| `name` | An object/attribute name or file path. For inq operations, a name is either a lookup key or a returned value as defined by the method signature. |
| `ip`, `value` | The buffer in which get_att reads attribute values; the function suffix selects the in-memory element type. |

- [`document\netcdf\nc_get_att`](../../docs/core_catalog/bindings/document.lm2#L78166)
- [`document\netcdf\nc_get_att_double`](../../docs/core_catalog/bindings/document.lm2#L78171)
- [`document\netcdf\nc_get_att_float`](../../docs/core_catalog/bindings/document.lm2#L78176)
- [`document\netcdf\nc_get_att_int`](../../docs/core_catalog/bindings/document.lm2#L78181)
- [`document\netcdf\nc_get_att_long`](../../docs/core_catalog/bindings/document.lm2#L78186)
- [`document\netcdf\nc_get_att_longlong`](../../docs/core_catalog/bindings/document.lm2#L78191)
- [`document\netcdf\nc_get_att_schar`](../../docs/core_catalog/bindings/document.lm2#L78196)
- [`document\netcdf\nc_get_att_short`](../../docs/core_catalog/bindings/document.lm2#L78201)
- [`document\netcdf\nc_get_att_string`](../../docs/core_catalog/bindings/document.lm2#L78206)
- [`document\netcdf\nc_get_att_text`](../../docs/core_catalog/bindings/document.lm2#L78211)
- [`document\netcdf\nc_get_att_ubyte`](../../docs/core_catalog/bindings/document.lm2#L78216)
- [`document\netcdf\nc_get_att_uchar`](../../docs/core_catalog/bindings/document.lm2#L78221)
- [`document\netcdf\nc_get_att_uint`](../../docs/core_catalog/bindings/document.lm2#L78226)
- [`document\netcdf\nc_get_att_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L78231)
- [`document\netcdf\nc_get_att_ushort`](../../docs/core_catalog/bindings/document.lm2#L78236)
- [`document\netcdf\ncmpi_get_att`](../../docs/core_catalog/bindings/document.lm2#L87715)
- [`document\netcdf\ncmpi_get_att_double`](../../docs/core_catalog/bindings/document.lm2#L87616)
- [`document\netcdf\ncmpi_get_att_float`](../../docs/core_catalog/bindings/document.lm2#L87621)
- [`document\netcdf\ncmpi_get_att_int`](../../docs/core_catalog/bindings/document.lm2#L87626)
- [`document\netcdf\ncmpi_get_att_long`](../../docs/core_catalog/bindings/document.lm2#L87631)
- [`document\netcdf\ncmpi_get_att_longlong`](../../docs/core_catalog/bindings/document.lm2#L87636)
- [`document\netcdf\ncmpi_get_att_schar`](../../docs/core_catalog/bindings/document.lm2#L87641)
- [`document\netcdf\ncmpi_get_att_short`](../../docs/core_catalog/bindings/document.lm2#L87646)
- [`document\netcdf\ncmpi_get_att_text`](../../docs/core_catalog/bindings/document.lm2#L87651)
- [`document\netcdf\ncmpi_get_att_ubyte`](../../docs/core_catalog/bindings/document.lm2#L87656)
- [`document\netcdf\ncmpi_get_att_uchar`](../../docs/core_catalog/bindings/document.lm2#L87661)
- [`document\netcdf\ncmpi_get_att_uint`](../../docs/core_catalog/bindings/document.lm2#L87666)
- [`document\netcdf\ncmpi_get_att_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L87671)
- [`document\netcdf\ncmpi_get_att_ushort`](../../docs/core_catalog/bindings/document.lm2#L87676)

### Writing attribute values

| Arguments | Meaning and use |
| --- | --- |
| `ncid`, `varid` | A file/group ID and, for data operations, a variable ID. In/out suffixes distinguish copy source and destination. |
| `name` | An object/attribute name or file path. For inq operations, a name is either a lookup key or a returned value as defined by the method signature. |
| `xtype`, `datatype` | The stored/transferred value’s type. Arguments ending in p return a type ID where the method creates or queries one. |
| `len`, `op`, `value`, `nelems` | Source attribute values and their count. Text attributes use a char-element length; numeric attributes count elements of the selected type. |

- [`document\netcdf\NC_RO_put_att`](../../docs/core_catalog/bindings/document.lm2#L77413)
- [`document\netcdf\nc_put_att`](../../docs/core_catalog/bindings/document.lm2#L77320)
- [`document\netcdf\nc_put_att_double`](../../docs/core_catalog/bindings/document.lm2#L77325)
- [`document\netcdf\nc_put_att_float`](../../docs/core_catalog/bindings/document.lm2#L77330)
- [`document\netcdf\nc_put_att_int`](../../docs/core_catalog/bindings/document.lm2#L77335)
- [`document\netcdf\nc_put_att_long`](../../docs/core_catalog/bindings/document.lm2#L77340)
- [`document\netcdf\nc_put_att_longlong`](../../docs/core_catalog/bindings/document.lm2#L77345)
- [`document\netcdf\nc_put_att_schar`](../../docs/core_catalog/bindings/document.lm2#L77350)
- [`document\netcdf\nc_put_att_short`](../../docs/core_catalog/bindings/document.lm2#L77355)
- [`document\netcdf\nc_put_att_string`](../../docs/core_catalog/bindings/document.lm2#L78734)
- [`document\netcdf\nc_put_att_text`](../../docs/core_catalog/bindings/document.lm2#L78739)
- [`document\netcdf\nc_put_att_ubyte`](../../docs/core_catalog/bindings/document.lm2#L77360)
- [`document\netcdf\nc_put_att_uchar`](../../docs/core_catalog/bindings/document.lm2#L77365)
- [`document\netcdf\nc_put_att_uint`](../../docs/core_catalog/bindings/document.lm2#L77370)
- [`document\netcdf\nc_put_att_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L77375)
- [`document\netcdf\nc_put_att_ushort`](../../docs/core_catalog/bindings/document.lm2#L77380)
- [`document\netcdf\ncmpi_put_att`](../../docs/core_catalog/bindings/document.lm2#L85215)
- [`document\netcdf\ncmpi_put_att_double`](../../docs/core_catalog/bindings/document.lm2#L85145)
- [`document\netcdf\ncmpi_put_att_float`](../../docs/core_catalog/bindings/document.lm2#L85150)
- [`document\netcdf\ncmpi_put_att_int`](../../docs/core_catalog/bindings/document.lm2#L85155)
- [`document\netcdf\ncmpi_put_att_long`](../../docs/core_catalog/bindings/document.lm2#L85160)
- [`document\netcdf\ncmpi_put_att_longlong`](../../docs/core_catalog/bindings/document.lm2#L85165)
- [`document\netcdf\ncmpi_put_att_schar`](../../docs/core_catalog/bindings/document.lm2#L85170)
- [`document\netcdf\ncmpi_put_att_short`](../../docs/core_catalog/bindings/document.lm2#L85175)
- [`document\netcdf\ncmpi_put_att_text`](../../docs/core_catalog/bindings/document.lm2#L89448)
- [`document\netcdf\ncmpi_put_att_ubyte`](../../docs/core_catalog/bindings/document.lm2#L85180)
- [`document\netcdf\ncmpi_put_att_uchar`](../../docs/core_catalog/bindings/document.lm2#L85185)
- [`document\netcdf\ncmpi_put_att_uint`](../../docs/core_catalog/bindings/document.lm2#L85190)
- [`document\netcdf\ncmpi_put_att_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L85195)
- [`document\netcdf\ncmpi_put_att_ushort`](../../docs/core_catalog/bindings/document.lm2#L85200)

### Attribute names, types and changes

| Arguments | Meaning and use |
| --- | --- |
| `ncid`, `varid`, `ncid_in`, `ncid_out`, `varid_in`, `varid_out`, `hid` | A file/group ID and, for data operations, a variable ID. In/out suffixes distinguish copy source and destination. |
| `name`, `newname` | An object/attribute name or file path. For inq operations, a name is either a lookup key or a returned value as defined by the method signature. |
| `xtypep`, `xtype` | The stored/transferred value’s type. Arguments ending in p return a type ID where the method creates or queries one. |
| `xtypep`, `lenp`, `newname`, `attnum`, `idp`, `attrid`, `bufsize` | An attribute index/ID, type and length or a new name for renaming; bufsize bounds the buffer in generic interfaces that take it. |

- [`document\netcdf\NC_RO_del_att`](../../docs/core_catalog/bindings/document.lm2#L76995)
- [`document\netcdf\NC_RO_rename_att`](../../docs/core_catalog/bindings/document.lm2#L78267)
- [`document\netcdf\cdl_hdr_inq_attr`](../../docs/core_catalog/bindings/document.lm2#L84244)
- [`document\netcdf\nc_copy_att`](../../docs/core_catalog/bindings/document.lm2#L78684)
- [`document\netcdf\nc_del_att`](../../docs/core_catalog/bindings/document.lm2#L77130)
- [`document\netcdf\nc_inq_att`](../../docs/core_catalog/bindings/document.lm2#L77675)
- [`document\netcdf\nc_inq_attid`](../../docs/core_catalog/bindings/document.lm2#L78153)
- [`document\netcdf\nc_inq_attlen`](../../docs/core_catalog/bindings/document.lm2#L78254)
- [`document\netcdf\nc_inq_attname`](../../docs/core_catalog/bindings/document.lm2#L76783)
- [`document\netcdf\nc_inq_atttype`](../../docs/core_catalog/bindings/document.lm2#L78290)
- [`document\netcdf\nc_rename_att`](../../docs/core_catalog/bindings/document.lm2#L78272)
- [`document\netcdf\ncattcopy`](../../docs/core_catalog/bindings/document.lm2#L78689)
- [`document\netcdf\ncattdel`](../../docs/core_catalog/bindings/document.lm2#L77145)
- [`document\netcdf\ncattget`](../../docs/core_catalog/bindings/document.lm2#L78241)
- [`document\netcdf\ncattinq`](../../docs/core_catalog/bindings/document.lm2#L77680)
- [`document\netcdf\ncattname`](../../docs/core_catalog/bindings/document.lm2#L76788)
- [`document\netcdf\ncattput`](../../docs/core_catalog/bindings/document.lm2#L77396)
- [`document\netcdf\ncattrename`](../../docs/core_catalog/bindings/document.lm2#L78277)
- [`document\netcdf\ncmpi_buffer_attach`](../../docs/core_catalog/bindings/document.lm2#L89514)
- [`document\netcdf\ncmpi_copy_att`](../../docs/core_catalog/bindings/document.lm2#L89147)
- [`document\netcdf\ncmpi_del_att`](../../docs/core_catalog/bindings/document.lm2#L84944)
- [`document\netcdf\ncmpi_inq_att`](../../docs/core_catalog/bindings/document.lm2#L86898)
- [`document\netcdf\ncmpi_inq_attid`](../../docs/core_catalog/bindings/document.lm2#L87603)
- [`document\netcdf\ncmpi_inq_attlen`](../../docs/core_catalog/bindings/document.lm2#L87689)
- [`document\netcdf\ncmpi_inq_attname`](../../docs/core_catalog/bindings/document.lm2#L84140)
- [`document\netcdf\ncmpi_inq_atttype`](../../docs/core_catalog/bindings/document.lm2#L87728)
- [`document\netcdf\ncmpi_rename_att`](../../docs/core_catalog/bindings/document.lm2#L87702)

[All operator groups](../operators.en.md) · [Multidimensional scientific data](document-netcdf.en.md)
