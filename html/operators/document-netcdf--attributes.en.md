# Attributes

Attributes — the netCDF and PnetCDF libraries.

[All operator groups](../operators.en.md) · [Multidimensional scientific data](document-netcdf.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document\netcdf`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| netCDF | [Help](../../docs/core_catalog/bindings/scientific_formats_netcdf.help.lmx) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L83783) | Reading and writing scientific arrays, dimensions, variables and metadata. |
| PnetCDF | [Help](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.help.lmx) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L93103) | Parallel NetCDF exposes scientific-array metadata and I/O through MPI-aware file handles. |

<a id="purpose-attributes"></a>
## Attributes

An attribute is a named value attached to a variable or file. Typed get/put variants select the in-memory representation; copying and renaming are separate metadata operations.

### Reading attribute values

| Arguments | Meaning and use |
| --- | --- |
| `ncid`, `varid` | A file/group ID and, for data operations, a variable ID. In/out suffixes distinguish copy source and destination. |
| `name` | An object/attribute name or file path. For inq operations, a name is either a lookup key or a returned value as defined by the method signature. |
| `ip`, `value` | The buffer in which get_att reads attribute values; the function suffix selects the in-memory element type. |

- [`document\netcdf\nc_get_att`](../../docs/core_catalog/bindings/document.lm2#L108507)
- [`document\netcdf\nc_get_att_double`](../../docs/core_catalog/bindings/document.lm2#L108508)
- [`document\netcdf\nc_get_att_float`](../../docs/core_catalog/bindings/document.lm2#L108509)
- [`document\netcdf\nc_get_att_int`](../../docs/core_catalog/bindings/document.lm2#L108510)
- [`document\netcdf\nc_get_att_long`](../../docs/core_catalog/bindings/document.lm2#L108511)
- [`document\netcdf\nc_get_att_longlong`](../../docs/core_catalog/bindings/document.lm2#L108512)
- [`document\netcdf\nc_get_att_schar`](../../docs/core_catalog/bindings/document.lm2#L108513)
- [`document\netcdf\nc_get_att_short`](../../docs/core_catalog/bindings/document.lm2#L108514)
- [`document\netcdf\nc_get_att_string`](../../docs/core_catalog/bindings/document.lm2#L108515)
- [`document\netcdf\nc_get_att_text`](../../docs/core_catalog/bindings/document.lm2#L108516)
- [`document\netcdf\nc_get_att_ubyte`](../../docs/core_catalog/bindings/document.lm2#L108517)
- [`document\netcdf\nc_get_att_uchar`](../../docs/core_catalog/bindings/document.lm2#L108518)
- [`document\netcdf\nc_get_att_uint`](../../docs/core_catalog/bindings/document.lm2#L108519)
- [`document\netcdf\nc_get_att_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L108520)
- [`document\netcdf\nc_get_att_ushort`](../../docs/core_catalog/bindings/document.lm2#L108521)
- [`document\netcdf\ncmpi_get_att`](../../docs/core_catalog/bindings/document.lm2#L108940)
- [`document\netcdf\ncmpi_get_att_double`](../../docs/core_catalog/bindings/document.lm2#L108941)
- [`document\netcdf\ncmpi_get_att_float`](../../docs/core_catalog/bindings/document.lm2#L108942)
- [`document\netcdf\ncmpi_get_att_int`](../../docs/core_catalog/bindings/document.lm2#L108943)
- [`document\netcdf\ncmpi_get_att_long`](../../docs/core_catalog/bindings/document.lm2#L108944)
- [`document\netcdf\ncmpi_get_att_longlong`](../../docs/core_catalog/bindings/document.lm2#L108945)
- [`document\netcdf\ncmpi_get_att_schar`](../../docs/core_catalog/bindings/document.lm2#L108946)
- [`document\netcdf\ncmpi_get_att_short`](../../docs/core_catalog/bindings/document.lm2#L108947)
- [`document\netcdf\ncmpi_get_att_text`](../../docs/core_catalog/bindings/document.lm2#L108948)
- [`document\netcdf\ncmpi_get_att_ubyte`](../../docs/core_catalog/bindings/document.lm2#L108949)
- [`document\netcdf\ncmpi_get_att_uchar`](../../docs/core_catalog/bindings/document.lm2#L108950)
- [`document\netcdf\ncmpi_get_att_uint`](../../docs/core_catalog/bindings/document.lm2#L108951)
- [`document\netcdf\ncmpi_get_att_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L108952)
- [`document\netcdf\ncmpi_get_att_ushort`](../../docs/core_catalog/bindings/document.lm2#L108953)

### Writing attribute values

| Arguments | Meaning and use |
| --- | --- |
| `ncid`, `varid` | A file/group ID and, for data operations, a variable ID. In/out suffixes distinguish copy source and destination. |
| `name` | An object/attribute name or file path. For inq operations, a name is either a lookup key or a returned value as defined by the method signature. |
| `xtype`, `datatype` | The stored/transferred value’s type. Arguments ending in p return a type ID where the method creates or queries one. |
| `len`, `op`, `value`, `nelems` | Source attribute values and their count. Text attributes use a char-element length; numeric attributes count elements of the selected type. |

- [`document\netcdf\NC_RO_put_att`](../../docs/core_catalog/bindings/document.lm2#L108444)
- [`document\netcdf\nc_put_att`](../../docs/core_catalog/bindings/document.lm2#L108686)
- [`document\netcdf\nc_put_att_double`](../../docs/core_catalog/bindings/document.lm2#L108687)
- [`document\netcdf\nc_put_att_float`](../../docs/core_catalog/bindings/document.lm2#L108688)
- [`document\netcdf\nc_put_att_int`](../../docs/core_catalog/bindings/document.lm2#L108689)
- [`document\netcdf\nc_put_att_long`](../../docs/core_catalog/bindings/document.lm2#L108690)
- [`document\netcdf\nc_put_att_longlong`](../../docs/core_catalog/bindings/document.lm2#L108691)
- [`document\netcdf\nc_put_att_schar`](../../docs/core_catalog/bindings/document.lm2#L108692)
- [`document\netcdf\nc_put_att_short`](../../docs/core_catalog/bindings/document.lm2#L108693)
- [`document\netcdf\nc_put_att_string`](../../docs/core_catalog/bindings/document.lm2#L108694)
- [`document\netcdf\nc_put_att_text`](../../docs/core_catalog/bindings/document.lm2#L108695)
- [`document\netcdf\nc_put_att_ubyte`](../../docs/core_catalog/bindings/document.lm2#L108696)
- [`document\netcdf\nc_put_att_uchar`](../../docs/core_catalog/bindings/document.lm2#L108697)
- [`document\netcdf\nc_put_att_uint`](../../docs/core_catalog/bindings/document.lm2#L108698)
- [`document\netcdf\nc_put_att_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L108699)
- [`document\netcdf\nc_put_att_ushort`](../../docs/core_catalog/bindings/document.lm2#L108700)
- [`document\netcdf\ncmpi_put_att`](../../docs/core_catalog/bindings/document.lm2#L109575)
- [`document\netcdf\ncmpi_put_att_double`](../../docs/core_catalog/bindings/document.lm2#L109576)
- [`document\netcdf\ncmpi_put_att_float`](../../docs/core_catalog/bindings/document.lm2#L109577)
- [`document\netcdf\ncmpi_put_att_int`](../../docs/core_catalog/bindings/document.lm2#L109578)
- [`document\netcdf\ncmpi_put_att_long`](../../docs/core_catalog/bindings/document.lm2#L109579)
- [`document\netcdf\ncmpi_put_att_longlong`](../../docs/core_catalog/bindings/document.lm2#L109580)
- [`document\netcdf\ncmpi_put_att_schar`](../../docs/core_catalog/bindings/document.lm2#L109581)
- [`document\netcdf\ncmpi_put_att_short`](../../docs/core_catalog/bindings/document.lm2#L109582)
- [`document\netcdf\ncmpi_put_att_text`](../../docs/core_catalog/bindings/document.lm2#L109583)
- [`document\netcdf\ncmpi_put_att_ubyte`](../../docs/core_catalog/bindings/document.lm2#L109584)
- [`document\netcdf\ncmpi_put_att_uchar`](../../docs/core_catalog/bindings/document.lm2#L109585)
- [`document\netcdf\ncmpi_put_att_uint`](../../docs/core_catalog/bindings/document.lm2#L109586)
- [`document\netcdf\ncmpi_put_att_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L109587)
- [`document\netcdf\ncmpi_put_att_ushort`](../../docs/core_catalog/bindings/document.lm2#L109588)

### Attribute names, types and changes

| Arguments | Meaning and use |
| --- | --- |
| `ncid`, `varid`, `ncid_in`, `ncid_out`, `varid_in`, `varid_out`, `hid` | A file/group ID and, for data operations, a variable ID. In/out suffixes distinguish copy source and destination. |
| `name`, `newname` | An object/attribute name or file path. For inq operations, a name is either a lookup key or a returned value as defined by the method signature. |
| `xtypep`, `xtype` | The stored/transferred value’s type. Arguments ending in p return a type ID where the method creates or queries one. |
| `xtypep`, `lenp`, `newname`, `attnum`, `idp`, `attrid`, `bufsize` | An attribute index/ID, type and length or a new name for renaming; bufsize bounds the buffer in generic interfaces that take it. |

- [`document\netcdf\NC_RO_del_att`](../../docs/core_catalog/bindings/document.lm2#L108443)
- [`document\netcdf\NC_RO_rename_att`](../../docs/core_catalog/bindings/document.lm2#L108447)
- [`document\netcdf\cdl_hdr_inq_attr`](../../docs/core_catalog/bindings/document.lm2#L108453)
- [`document\netcdf\nc_copy_att`](../../docs/core_catalog/bindings/document.lm2#L108470)
- [`document\netcdf\nc_del_att`](../../docs/core_catalog/bindings/document.lm2#L108497)
- [`document\netcdf\nc_inq_att`](../../docs/core_catalog/bindings/document.lm2#L108603)
- [`document\netcdf\nc_inq_attid`](../../docs/core_catalog/bindings/document.lm2#L108604)
- [`document\netcdf\nc_inq_attlen`](../../docs/core_catalog/bindings/document.lm2#L108605)
- [`document\netcdf\nc_inq_attname`](../../docs/core_catalog/bindings/document.lm2#L108606)
- [`document\netcdf\nc_inq_atttype`](../../docs/core_catalog/bindings/document.lm2#L108607)
- [`document\netcdf\nc_rename_att`](../../docs/core_catalog/bindings/document.lm2#L108782)
- [`document\netcdf\ncattcopy`](../../docs/core_catalog/bindings/document.lm2#L108799)
- [`document\netcdf\ncattdel`](../../docs/core_catalog/bindings/document.lm2#L108800)
- [`document\netcdf\ncattget`](../../docs/core_catalog/bindings/document.lm2#L108801)
- [`document\netcdf\ncattinq`](../../docs/core_catalog/bindings/document.lm2#L108802)
- [`document\netcdf\ncattname`](../../docs/core_catalog/bindings/document.lm2#L108803)
- [`document\netcdf\ncattput`](../../docs/core_catalog/bindings/document.lm2#L108804)
- [`document\netcdf\ncattrename`](../../docs/core_catalog/bindings/document.lm2#L108805)
- [`document\netcdf\ncmpi_buffer_attach`](../../docs/core_catalog/bindings/document.lm2#L108925)
- [`document\netcdf\ncmpi_copy_att`](../../docs/core_catalog/bindings/document.lm2#L108929)
- [`document\netcdf\ncmpi_del_att`](../../docs/core_catalog/bindings/document.lm2#L108934)
- [`document\netcdf\ncmpi_inq_att`](../../docs/core_catalog/bindings/document.lm2#L109192)
- [`document\netcdf\ncmpi_inq_attid`](../../docs/core_catalog/bindings/document.lm2#L109193)
- [`document\netcdf\ncmpi_inq_attlen`](../../docs/core_catalog/bindings/document.lm2#L109194)
- [`document\netcdf\ncmpi_inq_attname`](../../docs/core_catalog/bindings/document.lm2#L109195)
- [`document\netcdf\ncmpi_inq_atttype`](../../docs/core_catalog/bindings/document.lm2#L109196)
- [`document\netcdf\ncmpi_rename_att`](../../docs/core_catalog/bindings/document.lm2#L109748)

[All operator groups](../operators.en.md) · [Multidimensional scientific data](document-netcdf.en.md)
