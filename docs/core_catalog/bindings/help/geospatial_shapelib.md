# geospatial:shapelib — method reference

Pinned source version: `1.6.3`. License: MIT.

<a id="example"></a>
## LMX example · `DBFGetFieldCount`

An open DBF attribute table has a text field `NAME` and a numeric field `VALUE`. Count columns before reading rows.

```lm2
ColumnCount:
    const: geo\shapelib\DBFHandle: dbf
    return: int
    run:
        return: geo\shapelib\DBFGetFieldCount(dbf)
```

The result is 2. Adding rows does not change the number of fields.

[`DBFGetFieldCount`](#method-capi_cf7b23ed3f7790a9)

## Practical examples

- [Writing a Shapefile attribute table](#scenario-more_science_attribute_table_roundtrip)

## Function examples

[`DBFGetRecordCount`](#worked-capi_f8c7fffdff3fb2f1) · [`SHPCheckBoundsOverlap`](#worked-capi_37a064636768b6f6) · [`SHPOpen`](#worked-capi_b18d30bf83dba872)

## Reading the reference

In a call shape, a name starting with `input_` stands for a value in the argument table. Prepare objects and buffers before calling and keep them alive while the library uses them.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a meaning inferred from the argument name, type and purpose of the function. The source links follow each function.

<a id="method-capi_e62ed04d199d72a8"></a>
## `DBFAddField`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `hDBF` | `DBFHandle` | Opened DBF attribute table. † |
| `pszFieldName` | `const: @char` | Database-field name to create or look up. † |
| `eType` | `DBFFieldType` | Logical DBF field type selecting text, number, date or logical storage. † |
| `nWidth` | `int` | Field width in bytes in each fixed-width DBF record. † |
| `nDecimals` | `int` | Number of decimal fractional digits declared for the numeric field. † |

**LMX result type:** `int`.

```c
int SHPAPI_CALL DBFAddField ( DBFHandle hDBF , const char * pszFieldName , DBFFieldType eType , int nWidth , int nDecimals )
```

**Native result:** `int`.

**Upstream usage excerpt:**

```c
if (i < argc - 2 && strcmp(argv[i], "-s") == 0)
{
    const char *field = argv[i + 1];
    const int width = atoi(argv[i + 2]);
    const int decimals = 0;
    if (DBFAddField(hDBF, field, FTString, width, decimals) == -1)
    {
        printf("DBFAddField(%s,FTString,%d,0) failed.\n", field, width);
        DBFClose(hDBF);
        return 4;
    }
    i += 2;
}
```

Provide SHP and DBF files. Pass the names, fields and coordinates as arguments. Example license — MIT.

**Call shape [`DBFAddField`](../geo.lm2#L4683):**

```lm2
geo\shapelib\DBFAddField(input_hDBF input_pszFieldName input_eType input_nWidth input_nDecimals)
```

**C implementation:** [dbfopen.c:786](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=en#line-786)

Source: [shapefil.h:505](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-505) · [LMX adapter: geo.lm2:4670](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4670) · [dbfcreate.c:48](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fshapelib%2Fdbfcreate.c&lang=en#line-48)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [C source: shapefil.h:505 (shapelib: DBFAddField)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-505) · [LMX adapter: geo.lm2:4670](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4670)


<a id="method-capi_6311a53e49a54560"></a>
## `DBFAddNativeFieldType`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `hDBF` | `DBFHandle` | Opened DBF attribute table. † |
| `pszFieldName` | `const: @char` | Database-field name to create or look up. † |
| `chType` | `char` | Native one-character DBF field-type code. † |
| `nWidth` | `int` | Field width in bytes in each fixed-width DBF record. † |
| `nDecimals` | `int` | Number of decimal fractional digits declared for the numeric field. † |

**LMX result type:** `int`.

```c
int SHPAPI_CALL DBFAddNativeFieldType ( DBFHandle hDBF , const char * pszFieldName , char chType , int nWidth , int nDecimals )
```

**Native result:** `int`.

**Call shape [`DBFAddNativeFieldType`](../geo.lm2#L4701):**

```lm2
geo\shapelib\DBFAddNativeFieldType(input_hDBF input_pszFieldName input_chType input_nWidth input_nDecimals)
```

**C implementation:** [dbfopen.c:831](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=en#line-831)

Source: [shapefil.h:508](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-508) · [LMX adapter: geo.lm2:4688](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4688)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [C source: shapefil.h:508 (shapelib: DBFAddNativeFieldType)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-508) · [LMX adapter: geo.lm2:4688](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4688)


<a id="method-capi_f2143ce33fd2ba06"></a>
## `DBFAlterFieldDefn`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `psDBF` | `DBFHandle` | Opened DBF attribute table. † |
| `iField` | `int` | Zero-based index of the database column. † |
| `pszFieldName` | `const: @char` | Database-field name to create or look up. † |
| `chType` | `char` | Native one-character DBF field-type code. † |
| `nWidth` | `int` | Field width in bytes in each fixed-width DBF record. † |
| `nDecimals` | `int` | Number of decimal fractional digits declared for the numeric field. † |

**LMX result type:** `int`.

```c
int SHPAPI_CALL DBFAlterFieldDefn ( DBFHandle psDBF , int iField , const char * pszFieldName , char chType , int nWidth , int nDecimals )
```

**Native result:** `int`.

**Call shape [`DBFAlterFieldDefn`](../geo.lm2#L4755):**

```lm2
geo\shapelib\DBFAlterFieldDefn(input_psDBF input_iField input_pszFieldName input_chType input_nWidth input_nDecimals)
```

**C implementation:** [dbfopen.c:2191](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=en#line-2191)

Source: [shapefil.h:516](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-516) · [LMX adapter: geo.lm2:4740](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4740)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [C source: shapefil.h:516 (shapelib: DBFAlterFieldDefn)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-516) · [LMX adapter: geo.lm2:4740](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4740)


<a id="method-capi_118b2ecd01496d0c"></a>
## `DBFCloneEmpty`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `psDBF` | `const: DBFHandle` | Opened DBF attribute table. † |
| `pszFilename` | `const: @char` | Filesystem path of the DBF attribute file to open or create. † |

**LMX result type:** `DBFHandle`.

```c
DBFHandle SHPAPI_CALL DBFCloneEmpty ( const DBFHandle psDBF , const char * pszFilename )
```

**Native result:** `DBFHandle`.

**Call shape [`DBFCloneEmpty`](../geo.lm2#L4988):**

```lm2
geo\shapelib\DBFCloneEmpty(input_psDBF input_pszFilename)
```

**C implementation:** [dbfopen.c:1747](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=en#line-1747)

Source: [shapefil.h:566](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-566) · [LMX adapter: geo.lm2:4981](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4981)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [C source: shapefil.h:566 (shapelib: DBFCloneEmpty)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-566) · [LMX adapter: geo.lm2:4981](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4981)


<a id="method-capi_69b74a21db160888"></a>
## `DBFClose`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `hDBF` | `DBFHandle` | Opened DBF attribute table. † |

```c
void SHPAPI_CALL DBFClose ( DBFHandle hDBF )
```

**Native result:** `void`.

**Upstream usage excerpt:**

```c
// Do we have the correct number of arguments?
if (DBFGetFieldCount(hDBF) != argc - 2)
{
    printf("Got %d fields, but require %d\n", argc - 2,
           DBFGetFieldCount(hDBF));
    DBFClose(hDBF);
    return 3;
}

const int iRecord = DBFGetRecordCount(hDBF);

SHPDate date;
char boolean;
```

Provide SHP and DBF files. Pass the names, fields and coordinates as arguments. Example license — MIT.

**Call shape [`DBFClose`](../geo.lm2#L4498):**

```lm2
geo\shapelib\DBFClose(input_hDBF)
```

**C implementation:** [dbfopen.c:594](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=en#line-594)

Source: [shapefil.h:569](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-569) · [LMX adapter: geo.lm2:4494](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4494) · [dbfadd.c:41](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fshapelib%2Fdbfadd.c&lang=en#line-41)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [C source: shapefil.h:569 (shapelib: DBFClose)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-569) · [LMX adapter: geo.lm2:4494](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4494)


<a id="method-capi_43432f4ea6b843f3"></a>
## `DBFCreate`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pszDBFFile` | `const: @char` | Filesystem path of the DBF attribute file to open or create. † |

**LMX result type:** `DBFHandle`.

```c
DBFHandle SHPAPI_CALL DBFCreate ( const char * pszDBFFile )
```

**Native result:** `DBFHandle`.

**Upstream usage excerpt:**

```c
           "[-l field_name]]...\n");
    return 1;
}

// Create the database.
DBFHandle hDBF = DBFCreate(argv[1]);
if (hDBF == NULL)
{
    printf("DBFCreate(%s) failed.\n", argv[1]);
    return 2;
}

// Loop over the field definitions adding new fields.
```

Provide SHP and DBF files. Pass the names, fields and coordinates as arguments. Example license — MIT.

**Call shape [`DBFCreate`](../geo.lm2#L4653):**

```lm2
geo\shapelib\DBFCreate(input_pszDBFFile)
```

**C implementation:** [dbfopen.c:643](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=en#line-643)

Source: [shapefil.h:496](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-496) · [LMX adapter: geo.lm2:4648](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4648) · [dbfcreate.c:33](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fshapelib%2Fdbfcreate.c&lang=en#line-33)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [C source: shapefil.h:496 (shapelib: DBFCreate)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-496) · [LMX adapter: geo.lm2:4648](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4648)


<a id="method-capi_1f800c34a0e6a274"></a>
## `DBFCreateEx`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pszDBFFile` | `const: @char` | Filesystem path of the DBF attribute file to open or create. † |
| `pszCodePage` | `const: @char` | Code-page identifier specifying the text encoding of DBF fields. † |

**LMX result type:** `DBFHandle`.

```c
DBFHandle SHPAPI_CALL DBFCreateEx ( const char * pszDBFFile , const char * pszCodePage )
```

**Native result:** `DBFHandle`.

**Call shape [`DBFCreateEx`](../geo.lm2#L4644):**

```lm2
geo\shapelib\DBFCreateEx(input_pszDBFFile input_pszCodePage)
```

**C implementation:** [dbfopen.c:654](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=en#line-654)

Source: [shapefil.h:497](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-497) · [LMX adapter: geo.lm2:4637](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4637)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [C source: shapefil.h:497 (shapelib: DBFCreateEx)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-497) · [LMX adapter: geo.lm2:4637](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4637)


<a id="method-capi_bbbc9d39eeb277e8"></a>
## `DBFCreateLL`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pszDBFFile` | `const: @char` | Filesystem path of the DBF attribute file to open or create. † |
| `pszCodePage` | `const: @char` | Code-page identifier specifying the text encoding of DBF fields. † |
| `psHooks` | `const: @SAHooks` | Custom file-I/O, numeric-conversion and diagnostic hooks used to access the dataset. † |

**LMX result type:** `DBFHandle`.

```c
DBFHandle SHPAPI_CALL DBFCreateLL ( const char * pszDBFFile , const char * pszCodePage , const SAHooks * psHooks )
```

**Native result:** `DBFHandle`.

**Call shape [`DBFCreateLL`](../geo.lm2#L5101):**

```lm2
geo\shapelib\DBFCreateLL(input_pszDBFFile input_pszCodePage input_psHooks)
```

**C implementation:** [dbfopen.c:670](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=en#line-670)

Source: [shapefil.h:499](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-499) · [LMX adapter: geo.lm2:5091](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5091)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [C source: shapefil.h:499 (shapelib: DBFCreateLL)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-499) · [LMX adapter: geo.lm2:5091](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5091)


<a id="method-capi_e112e7e5653669c7"></a>
## `DBFDeleteField`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `hDBF` | `DBFHandle` | Opened DBF attribute table. † |
| `iField` | `int` | Zero-based index of the database column. † |

**LMX result type:** `int`.

```c
int SHPAPI_CALL DBFDeleteField ( DBFHandle hDBF , int iField )
```

**Native result:** `int`.

**Call shape [`DBFDeleteField`](../geo.lm2#L4725):**

```lm2
geo\shapelib\DBFDeleteField(input_hDBF input_iField)
```

**C implementation:** [dbfopen.c:1917](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=en#line-1917)

Source: [shapefil.h:512](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-512) · [LMX adapter: geo.lm2:4718](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4718)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [C source: shapefil.h:512 (shapelib: DBFDeleteField)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-512) · [LMX adapter: geo.lm2:4718](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4718)


<a id="method-capi_9ad92e988e9cfd97"></a>
## `DBFGetCodePage`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `psDBF` | `const: DBFHandle` | Opened DBF attribute table. † |

```c
const char SHPAPI_CALL1 ( * ) DBFGetCodePage ( const DBFHandle psDBF )
```

**Native result:** `const char SHPAPI_CALL1 ( * )`.

**Call form `DBFGetCodePage`:** the extracted source declaration is unresolved; result: parenthesized declarator has no target

**C implementation:** [dbfopen.c:1904](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=en#line-1904)

Source: [shapefil.h:573](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-573) · [LMX description: geospatial_shapelib.lmx:58](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgeospatial_shapelib.lmx&lang=en#line-58)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [C source: shapefil.h:573 (shapelib: DBFGetCodePage)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-573) · [LMX description: geospatial_shapelib.lmx:58](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgeospatial_shapelib.lmx&lang=en#line-58)


<a id="method-capi_cf7b23ed3f7790a9"></a>
## `DBFGetFieldCount`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `psDBF` | `const: DBFHandle` | Opened DBF attribute table. † |

**LMX result type:** `int`.

```c
int SHPAPI_CALL DBFGetFieldCount ( const DBFHandle psDBF )
```

**Native result:** `int`.

**Upstream usage excerpt:**

```c
    printf("DBFOpen(%s,\"rb+\") failed.\n", argv[1]);
    return 2;
}

// Do we have the correct number of arguments?
if (DBFGetFieldCount(hDBF) != argc - 2)
{
    printf("Got %d fields, but require %d\n", argc - 2,
           DBFGetFieldCount(hDBF));
    DBFClose(hDBF);
    return 3;
}

```

Provide SHP and DBF files. Pass the names, fields and coordinates as arguments. Example license — MIT.

**Call shape [`DBFGetFieldCount`](../geo.lm2#L4615):**

```lm2
geo\shapelib\DBFGetFieldCount(input_psDBF)
```

**C implementation:** [dbfopen.c:1304](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=en#line-1304)

Source: [shapefil.h:503](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-503) · [LMX adapter: geo.lm2:4610](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4610) · [dbfadd.c:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fshapelib%2Fdbfadd.c&lang=en#line-37)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [C source: shapefil.h:503 (shapelib: DBFGetFieldCount)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-503) · [LMX adapter: geo.lm2:4610](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4610)


<a id="method-capi_d524bfcb5be7ea8c"></a>
## `DBFGetFieldIndex`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `psDBF` | `const: DBFHandle` | Opened DBF attribute table. † |
| `pszFieldName` | `const: @char` | Database-field name to create or look up. † |

**LMX result type:** `int`.

```c
int SHPAPI_CALL DBFGetFieldIndex ( const DBFHandle psDBF , const char * pszFieldName )
```

**Native result:** `int`.

**Call shape [`DBFGetFieldIndex`](../geo.lm2#L4977):**

```lm2
geo\shapelib\DBFGetFieldIndex(input_psDBF input_pszFieldName)
```

**C implementation:** [dbfopen.c:1824](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=en#line-1824)

Source: [shapefil.h:524](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-524) · [LMX adapter: geo.lm2:4970](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4970)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [C source: shapefil.h:524 (shapelib: DBFGetFieldIndex)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-524) · [LMX adapter: geo.lm2:4970](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4970)


<a id="method-capi_dd4e9e59dd08320b"></a>
## `DBFGetFieldInfo`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `psDBF` | `const: DBFHandle` | Opened DBF attribute table. † |
| `iField` | `int` | Zero-based index of the database column. † |
| `pszFieldName` | `@char` | Destination for the selected field's name. † |
| `pnWidth` | `@int` | Receives the selected field's fixed width in bytes. † |
| `pnDecimals` | `@int` | Receives the number of decimal fractional digits declared for the field. † |

**LMX result type:** `DBFFieldType`.

```c
DBFFieldType SHPAPI_CALL DBFGetFieldInfo ( const DBFHandle psDBF , int iField , char * pszFieldName , int * pnWidth , int * pnDecimals )
```

**Native result:** `DBFFieldType`.

**Upstream usage excerpt:**

```c
// Loop assigning the new field values.
for (int i = 0; i < DBFGetFieldCount(hDBF); i++)
{
    if (strcmp(argv[i + 2], "") == 0)
        DBFWriteNULLAttribute(hDBF, iRecord, i);
    else if (DBFGetFieldInfo(hDBF, i, NULL, NULL, NULL) == FTString)
        DBFWriteStringAttribute(hDBF, iRecord, i, argv[i + 2]);
    else if (DBFGetFieldInfo(hDBF, i, NULL, NULL, NULL) == FTDate)
    {
        if (3 == sscanf(argv[i + 2], "%4d%2d%2d", &date.year, &date.month,
                        &date.day))
        {
            DBFWriteDateAttribute(hDBF, iRecord, i, &date);
```

Provide SHP and DBF files. Pass the names, fields and coordinates as arguments. Example license — MIT.

**Call shape [`DBFGetFieldInfo`](../geo.lm2#L5043):**

```lm2
geo\shapelib\DBFGetFieldInfo(input_psDBF input_iField input_pszFieldName input_pnWidth input_pnDecimals)
```

**C implementation:** [dbfopen.c:1328](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=en#line-1328)

Source: [shapefil.h:520](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-520) · [LMX adapter: geo.lm2:5030](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5030) · [dbfadd.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fshapelib%2Fdbfadd.c&lang=en#line-55)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [C source: shapefil.h:520 (shapelib: DBFGetFieldInfo)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-520) · [LMX adapter: geo.lm2:5030](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5030)


<a id="method-capi_7dd94e292b6d6e8d"></a>
## `DBFGetNativeFieldType`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `hDBF` | `const: DBFHandle` | Opened DBF attribute table. † |
| `iField` | `int` | Zero-based index of the database column. † |

**LMX result type:** `char`.

```c
char SHPAPI_CALL DBFGetNativeFieldType ( const DBFHandle hDBF , int iField )
```

**Native result:** `char`.

**Upstream usage excerpt:**

```c

if (bHeader)
{
    for (int i = 0; i < DBFGetFieldCount(hDBF); i++)
    {
        const char chNativeType = DBFGetNativeFieldType(hDBF, i);
        const DBFFieldType eType =
            DBFGetFieldInfo(hDBF, i, szTitle, &nWidth, &nDecimals);

        const char *pszTypeName = NULL;
        if (eType == FTString)
            pszTypeName = "String";
        else if (eType == FTInteger)
```

Provide SHP and DBF files. Pass the names, fields and coordinates as arguments. Example license — MIT.

**Call shape [`DBFGetNativeFieldType`](../geo.lm2#L5000):**

```lm2
geo\shapelib\DBFGetNativeFieldType(input_hDBF input_iField)
```

**C implementation:** [dbfopen.c:1808](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=en#line-1808)

Source: [shapefil.h:571](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-571) · [LMX adapter: geo.lm2:4993](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4993) · [dbfdump.c:87](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fshapelib%2Fdbfdump.c&lang=en#line-87)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [C source: shapefil.h:571 (shapelib: DBFGetNativeFieldType)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-571) · [LMX adapter: geo.lm2:4993](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4993)


<a id="method-capi_f8c7fffdff3fb2f1"></a>
## `DBFGetRecordCount`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `psDBF` | `const: DBFHandle` | Opened DBF attribute table. † |

**LMX result type:** `int`.

```c
int SHPAPI_CALL DBFGetRecordCount ( const DBFHandle psDBF )
```

**Native result:** `int`.

**Upstream usage excerpt:**

```c
           DBFGetFieldCount(hDBF));
    DBFClose(hDBF);
    return 3;
}

const int iRecord = DBFGetRecordCount(hDBF);

SHPDate date;
char boolean;

// Loop assigning the new field values.
for (int i = 0; i < DBFGetFieldCount(hDBF); i++)
{
```

Provide SHP and DBF files. Pass the names, fields and coordinates as arguments. Example license — MIT.

**Call shape [`DBFGetRecordCount`](../geo.lm2#L4620):**

```lm2
geo\shapelib\DBFGetRecordCount(input_psDBF)
```

<a id="worked-capi_f8c7fffdff3fb2f1"></a>
**LMX example · `DBFGetRecordCount`**

Compare the result of `DBFGetRecordCount` with a threshold of 16, including the boundary.

```lm2
int: measured := geo\shapelib\DBFGetRecordCount(psDBF)
int: atLeast16 := measured >= 16
```

The test is false for 15 and true for 16. The measured value remains available.

**C implementation:** [dbfopen.c:1315](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=en#line-1315)

Source: [shapefil.h:504](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-504) · [LMX adapter: geo.lm2:4610](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4610) · [dbfadd.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fshapelib%2Fdbfadd.c&lang=en#line-45)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [C source: shapefil.h:504 (shapelib: DBFGetRecordCount)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-504) · [LMX adapter: geo.lm2:4610](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4610)


<a id="method-capi_1cd9ebcaca83029b"></a>
## `DBFIsAttributeNULL`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `hDBF` | `const: DBFHandle` | Opened DBF attribute table. † |
| `iShape` | `int` | Zero-based row or shape-record index in the attribute table. † |
| `iField` | `int` | Zero-based index of the database column. † |

**LMX result type:** `int`.

```c
int SHPAPI_CALL DBFIsAttributeNULL ( const DBFHandle hDBF , int iShape , int iField )
```

**Native result:** `int`.

**Upstream usage excerpt:**

```c
/*      Print the record according to the type and formatting           */
/*      information implicit in the DBF field description.              */
/* -------------------------------------------------------------------- */
if (!bRaw)
{
    if (DBFIsAttributeNULL(hDBF, iRecord, i))
    {
        if (eType == FTString)
            sprintf(szFormat, "%%-%ds", nWidth);
        else
            sprintf(szFormat, "%%%ds", nWidth);

        printf(szFormat, "(NULL)");
```

Provide SHP and DBF files. Pass the names, fields and coordinates as arguments. Example license — MIT.

**Call shape [`DBFIsAttributeNULL`](../geo.lm2#L5025):**

```lm2
geo\shapelib\DBFIsAttributeNULL(input_hDBF input_iShape input_iField)
```

**C implementation:** [dbfopen.c:1286](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=en#line-1286)

Source: [shapefil.h:537](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-537) · [LMX adapter: geo.lm2:5016](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5016) · [dbfdump.c:160](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fshapelib%2Fdbfdump.c&lang=en#line-160)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [C source: shapefil.h:537 (shapelib: DBFIsAttributeNULL)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-537) · [LMX adapter: geo.lm2:5016](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5016)


<a id="method-capi_19f0b0ac9cd76dc8"></a>
## `DBFIsRecordDeleted`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `psDBF` | `const: DBFHandle` | Opened DBF attribute table. † |
| `iShape` | `int` | Zero-based row or shape-record index in the attribute table. † |

**LMX result type:** `int`.

```c
int SHPAPI_CALL DBFIsRecordDeleted ( const DBFHandle psDBF , int iShape )
```

**Native result:** `int`.

**Upstream usage excerpt:**

```c
        }

        fflush(stdout);
    }

    if (DBFIsRecordDeleted(hDBF, iRecord))
        printf("(DELETED)");

    printf("\n");
}

DBFClose(hDBF);
free(panWidth);
```

Provide SHP and DBF files. Pass the names, fields and coordinates as arguments. Example license — MIT.

**Call shape [`DBFIsRecordDeleted`](../geo.lm2#L5011):**

```lm2
geo\shapelib\DBFIsRecordDeleted(input_psDBF input_iShape)
```

**C implementation:** [dbfopen.c:1845](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=en#line-1845)

Source: [shapefil.h:562](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-562) · [LMX adapter: geo.lm2:5004](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5004) · [dbfdump.c:230](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fshapelib%2Fdbfdump.c&lang=en#line-230)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [C source: shapefil.h:562 (shapelib: DBFIsRecordDeleted)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-562) · [LMX adapter: geo.lm2:5004](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5004)


<a id="method-capi_2ed6d5cb1774045e"></a>
## `DBFMarkRecordDeleted`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `psDBF` | `DBFHandle` | Opened DBF attribute table. † |
| `iShape` | `int` | Zero-based row or shape-record index in the attribute table. † |
| `bIsDeleted` | `int` | Nonzero sets the record's deletion marker, while zero clears it. † |

**LMX result type:** `int`.

```c
int SHPAPI_CALL DBFMarkRecordDeleted ( DBFHandle psDBF , int iShape , int bIsDeleted )
```

**Native result:** `int`.

**Call shape [`DBFMarkRecordDeleted`](../geo.lm2#L4829):**

```lm2
geo\shapelib\DBFMarkRecordDeleted(input_psDBF input_iShape input_bIsDeleted)
```

**C implementation:** [dbfopen.c:1869](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=en#line-1869)

Source: [shapefil.h:563](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-563) · [LMX adapter: geo.lm2:4820](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4820)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [C source: shapefil.h:563 (shapelib: DBFMarkRecordDeleted)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-563) · [LMX adapter: geo.lm2:4820](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4820)


<a id="method-capi_5bac70c4629dca64"></a>
## `DBFOpen`

Normally only 254 characters should be used. We tolerate 255 historically

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pszDBFFile` | `const: @char` | Filesystem path of the DBF attribute file to open or create. † |
| `pszAccess` | `const: @char` | File-access mode selecting reading or updating of the dataset. † |

**LMX result type:** `DBFHandle`.

```c
DBFHandle SHPAPI_CALL DBFOpen ( const char * pszDBFFile , const char * pszAccess )
```

**Native result:** `DBFHandle`.

**Upstream usage excerpt:**

```c
{
    printf("dbfadd xbase_file field_values\n");
    return EXIT_FAILURE;
}

DBFHandle hDBF = DBFOpen(argv[1], "r+b");
if (hDBF == NULL)
{
    printf("DBFOpen(%s,\"rb+\") failed.\n", argv[1]);
    return 2;
}

// Do we have the correct number of arguments?
```

Provide SHP and DBF files. Pass the names, fields and coordinates as arguments. Example license — MIT.

**Call shape [`DBFOpen`](../geo.lm2#L4633):**

```lm2
geo\shapelib\DBFOpen(input_pszDBFFile input_pszAccess)
```

**C implementation:** [dbfopen.c:304](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=en#line-304)

Source: [shapefil.h:488](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-488) · [LMX adapter: geo.lm2:4625](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4625) · [shapefil.h:491](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-491) · [LMX adapter: geo.lm2:4625](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4625) · [dbfadd.c:29](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fshapelib%2Fdbfadd.c&lang=en#line-29)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [C source: shapefil.h:491 (shapelib: DBFOpen)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-491) · [LMX adapter: geo.lm2:4625](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4625)


<a id="method-capi_ed7a8a5e03b1f371"></a>
## `DBFOpenLL`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pszDBFFile` | `const: @char` | Filesystem path of the DBF attribute file to open or create. † |
| `pszAccess` | `const: @char` | File-access mode selecting reading or updating of the dataset. † |
| `psHooks` | `const: @SAHooks` | Custom file-I/O, numeric-conversion and diagnostic hooks used to access the dataset. † |

**LMX result type:** `DBFHandle`.

```c
DBFHandle SHPAPI_CALL DBFOpenLL ( const char * pszDBFFile , const char * pszAccess , const SAHooks * psHooks )
```

**Native result:** `DBFHandle`.

**Call shape [`DBFOpenLL`](../geo.lm2#L5087):**

```lm2
geo\shapelib\DBFOpenLL(input_pszDBFFile input_pszAccess input_psHooks)
```

**C implementation:** [dbfopen.c:337](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=en#line-337)

Source: [shapefil.h:493](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-493) · [LMX adapter: geo.lm2:5077](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5077)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [C source: shapefil.h:493 (shapelib: DBFOpenLL)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-493) · [LMX adapter: geo.lm2:5077](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5077)


<a id="method-capi_bfa5338d8e437c00"></a>
## `DBFReadDateAttribute`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `hDBF` | `DBFHandle` | Opened DBF attribute table. † |
| `iShape` | `int` | Zero-based row or shape-record index in the attribute table. † |
| `iField` | `int` | Zero-based index of the database column. † |

**LMX result type:** `SHPDate`.

```c
SHPDate SHPAPI_CALL DBFReadDateAttribute ( DBFHandle hDBF , int iShape , int iField )
```

**Native result:** `SHPDate`.

**Call shape [`DBFReadDateAttribute`](../geo.lm2#L4783):**

```lm2
geo\shapelib\DBFReadDateAttribute(input_hDBF input_iShape input_iField)
```

**C implementation:** [dbfopen.c:1195](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=en#line-1195)

Source: [shapefil.h:535](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-535) · [LMX adapter: geo.lm2:4774](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4774)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [C source: shapefil.h:535 (shapelib: DBFReadDateAttribute)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-535) · [LMX adapter: geo.lm2:4774](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4774)


<a id="method-capi_3510e59544563123"></a>
## `DBFReadDoubleAttribute`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `hDBF` | `DBFHandle` | Opened DBF attribute table. † |
| `iShape` | `int` | Zero-based row or shape-record index in the attribute table. † |
| `iField` | `int` | Zero-based index of the database column. † |

**LMX result type:** `double`.

```c
double SHPAPI_CALL DBFReadDoubleAttribute ( DBFHandle hDBF , int iShape , int iField )
```

**Native result:** `double`.

**Upstream usage excerpt:**

```c
    break;

case FTDouble:
    sprintf(szFormat, "%%%d.%dlf", nWidth, nDecimals);
    printf(szFormat,
           DBFReadDoubleAttribute(hDBF, iRecord, i));
    break;

case FTLogical:
    sprintf(szFormat, "%%-%ds", nWidth);
    printf(szFormat,
           DBFReadLogicalAttribute(hDBF, iRecord, i));
    break;
```

Provide SHP and DBF files. Pass the names, fields and coordinates as arguments. Example license — MIT.

**Call shape [`DBFReadDoubleAttribute`](../geo.lm2#L4796):**

```lm2
geo\shapelib\DBFReadDoubleAttribute(input_hDBF input_iShape input_iField)
```

**C implementation:** [dbfopen.c:1151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=en#line-1151)

Source: [shapefil.h:529](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-529) · [LMX adapter: geo.lm2:4787](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4787) · [dbfdump.c:189](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fshapelib%2Fdbfdump.c&lang=en#line-189)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [C source: shapefil.h:529 (shapelib: DBFReadDoubleAttribute)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-529) · [LMX adapter: geo.lm2:4787](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4787)


<a id="method-capi_716cc2a20e8c852a"></a>
## `DBFReadIntegerAttribute`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `hDBF` | `DBFHandle` | Opened DBF attribute table. † |
| `iShape` | `int` | Zero-based row or shape-record index in the attribute table. † |
| `iField` | `int` | Zero-based index of the database column. † |

**LMX result type:** `int`.

```c
int SHPAPI_CALL DBFReadIntegerAttribute ( DBFHandle hDBF , int iShape , int iField )
```

**Native result:** `int`.

**Upstream usage excerpt:**

```c
    break;

case FTInteger:
    sprintf(szFormat, "%%%dd", nWidth);
    printf(szFormat,
           DBFReadIntegerAttribute(hDBF, iRecord, i));
    break;

case FTDouble:
    sprintf(szFormat, "%%%d.%dlf", nWidth, nDecimals);
    printf(szFormat,
           DBFReadDoubleAttribute(hDBF, iRecord, i));
    break;
```

Provide SHP and DBF files. Pass the names, fields and coordinates as arguments. Example license — MIT.

**Call shape [`DBFReadIntegerAttribute`](../geo.lm2#L4809):**

```lm2
geo\shapelib\DBFReadIntegerAttribute(input_hDBF input_iShape input_iField)
```

**C implementation:** [dbfopen.c:1133](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=en#line-1133)

Source: [shapefil.h:527](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-527) · [LMX adapter: geo.lm2:4800](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4800) · [dbfdump.c:183](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fshapelib%2Fdbfdump.c&lang=en#line-183)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [C source: shapefil.h:527 (shapelib: DBFReadIntegerAttribute)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-527) · [LMX adapter: geo.lm2:4800](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4800)


<a id="method-capi_e6eb346035c2fa30"></a>
## `DBFReadLogicalAttribute`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `hDBF` | `DBFHandle` | Opened DBF attribute table. † |
| `iShape` | `int` | Zero-based row or shape-record index in the attribute table. † |
| `iField` | `int` | Zero-based index of the database column. † |

```c
const char SHPAPI_CALL1 ( * ) DBFReadLogicalAttribute ( DBFHandle hDBF , int iShape , int iField )
```

**Native result:** `const char SHPAPI_CALL1 ( * )`.

**Call form `DBFReadLogicalAttribute`:** the extracted source declaration is unresolved; result: parenthesized declarator has no target

**Upstream usage excerpt:**

```c
                break;

            case FTLogical:
                sprintf(szFormat, "%%-%ds", nWidth);
                printf(szFormat,
                       DBFReadLogicalAttribute(hDBF, iRecord, i));
                break;

            default:
                break;
        }
    }
}
```

Provide SHP and DBF files. Pass the names, fields and coordinates as arguments. Example license — MIT.

**C implementation:** [dbfopen.c:1183](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=en#line-1183)

Source: [shapefil.h:534](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-534) · [LMX description: geospatial_shapelib.lmx:72](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgeospatial_shapelib.lmx&lang=en#line-72) · [dbfdump.c:195](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fshapelib%2Fdbfdump.c&lang=en#line-195)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [C source: shapefil.h:534 (shapelib: DBFReadLogicalAttribute)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-534) · [LMX description: geospatial_shapelib.lmx:72](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgeospatial_shapelib.lmx&lang=en#line-72)


<a id="method-capi_bbb4707e8936138d"></a>
## `DBFReadStringAttribute`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `hDBF` | `DBFHandle` | Opened DBF attribute table. † |
| `iShape` | `int` | Zero-based row or shape-record index in the attribute table. † |
| `iField` | `int` | Zero-based index of the database column. † |

```c
const char SHPAPI_CALL1 ( * ) DBFReadStringAttribute ( DBFHandle hDBF , int iShape , int iField )
```

**Native result:** `const char SHPAPI_CALL1 ( * )`.

**Call form `DBFReadStringAttribute`:** the extracted source declaration is unresolved; result: parenthesized declarator has no target

**Upstream usage excerpt:**

```c
{
    case FTString:
    case FTDate:
        sprintf(szFormat, "%%-%ds", nWidth);
        printf(szFormat,
               DBFReadStringAttribute(hDBF, iRecord, i));
        break;

    case FTInteger:
        sprintf(szFormat, "%%%dd", nWidth);
        printf(szFormat,
               DBFReadIntegerAttribute(hDBF, iRecord, i));
        break;
```

Provide SHP and DBF files. Pass the names, fields and coordinates as arguments. Example license — MIT.

**C implementation:** [dbfopen.c:1170](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=en#line-1170)

Source: [shapefil.h:532](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-532) · [LMX description: geospatial_shapelib.lmx:73](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgeospatial_shapelib.lmx&lang=en#line-73) · [dbfdump.c:177](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fshapelib%2Fdbfdump.c&lang=en#line-177)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [C source: shapefil.h:532 (shapelib: DBFReadStringAttribute)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-532) · [LMX description: geospatial_shapelib.lmx:73](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgeospatial_shapelib.lmx&lang=en#line-73)


<a id="method-capi_a6f5a02774453f3e"></a>
## `DBFReadTuple`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `psDBF` | `DBFHandle` | Opened DBF attribute table. † |
| `hEntity` | `int` | Zero-based row or shape-record index in the attribute table. † |

```c
const char SHPAPI_CALL1 ( * ) DBFReadTuple ( DBFHandle psDBF , int hEntity )
```

**Native result:** `const char SHPAPI_CALL1 ( * )`.

**Call form `DBFReadTuple`:** the extracted source declaration is unresolved; result: parenthesized declarator has no target

**C implementation:** [dbfopen.c:1729](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=en#line-1729)

Source: [shapefil.h:558](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-558) · [LMX description: geospatial_shapelib.lmx:74](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgeospatial_shapelib.lmx&lang=en#line-74)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [C source: shapefil.h:558 (shapelib: DBFReadTuple)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-558) · [LMX description: geospatial_shapelib.lmx:74](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgeospatial_shapelib.lmx&lang=en#line-74)


<a id="method-capi_0abc0284029bac60"></a>
## `DBFReorderFields`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `psDBF` | `DBFHandle` | Opened DBF attribute table. † |
| `panMap` | `const: @int` | New-position array containing the old field index to place at each position. † |

**LMX result type:** `int`.

```c
int SHPAPI_CALL DBFReorderFields ( DBFHandle psDBF , const int * panMap )
```

**Native result:** `int`.

**Call shape [`DBFReorderFields`](../geo.lm2#L4713):**

```lm2
geo\shapelib\DBFReorderFields(input_psDBF input_panMap)
```

**C implementation:** [dbfopen.c:2045](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=en#line-2045)

Source: [shapefil.h:514](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-514) · [LMX adapter: geo.lm2:4706](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4706)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [C source: shapefil.h:514 (shapelib: DBFReorderFields)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-514) · [LMX adapter: geo.lm2:4706](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4706)


<a id="method-capi_1f93d707183c4eb5"></a>
## `DBFSetLastModifiedDate`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `psDBF` | `DBFHandle` | Opened DBF attribute table. † |
| `nYYSince1900` | `int` | Modification year stored as the number of years since 1900. † |
| `nMM` | `int` | Modification month number from 1 to 12. † |
| `nDD` | `int` | Modification day of the month. † |

```c
void SHPAPI_CALL DBFSetLastModifiedDate ( DBFHandle psDBF , int nYYSince1900 , int nMM , int nDD )
```

**Native result:** `void`.

**Call shape [`DBFSetLastModifiedDate`](../geo.lm2#L4923):**

```lm2
geo\shapelib\DBFSetLastModifiedDate(input_psDBF input_nYYSince1900 input_nMM input_nDD)
```

**C implementation:** [dbfopen.c:290](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=en#line-290)

Source: [shapefil.h:575](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-575) · [LMX adapter: geo.lm2:4913](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4913)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [C source: shapefil.h:575 (shapelib: DBFSetLastModifiedDate)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-575) · [LMX adapter: geo.lm2:4913](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4913)


<a id="method-capi_623f678b414e0653"></a>
## `DBFSetWriteEndOfFileChar`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `psDBF` | `DBFHandle` | Opened DBF attribute table. † |
| `bWriteFlag` | `int` | Nonzero requests writing the DBF end-of-file marker. † |

```c
void SHPAPI_CALL DBFSetWriteEndOfFileChar ( DBFHandle psDBF , int bWriteFlag )
```

**Native result:** `void`.

**Call shape [`DBFSetWriteEndOfFileChar`](../geo.lm2#L4735):**

```lm2
geo\shapelib\DBFSetWriteEndOfFileChar(input_psDBF input_bWriteFlag)
```

**C implementation:** [dbfopen.c:2464](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=en#line-2464)

Source: [shapefil.h:578](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-578) · [LMX adapter: geo.lm2:4729](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4729)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [C source: shapefil.h:578 (shapelib: DBFSetWriteEndOfFileChar)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-578) · [LMX adapter: geo.lm2:4729](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4729)


<a id="method-capi_3c5a2d8e9b7ed53a"></a>
## `DBFUpdateHeader`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `hDBF` | `DBFHandle` | Opened DBF attribute table. † |

```c
void SHPAPI_CALL DBFUpdateHeader ( DBFHandle hDBF )
```

**Native result:** `void`.

**Call shape [`DBFUpdateHeader`](../geo.lm2#L4503):**

```lm2
geo\shapelib\DBFUpdateHeader(input_hDBF)
```

**C implementation:** [dbfopen.c:256](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=en#line-256)

Source: [shapefil.h:570](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-570) · [LMX adapter: geo.lm2:4494](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4494)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [C source: shapefil.h:570 (shapelib: DBFUpdateHeader)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-570) · [LMX adapter: geo.lm2:4494](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4494)


<a id="method-capi_5972e37d939055b3"></a>
## `DBFWriteAttributeDirectly`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `psDBF` | `DBFHandle` | Opened DBF attribute table. † |
| `hEntity` | `int` | Zero-based row or shape-record index in the attribute table. † |
| `iField` | `int` | Zero-based index of the database column. † |
| `pValue` | `const: @` | Already formatted field bytes copied directly into the fixed-width record. † |

**LMX result type:** `int`.

```c
int SHPAPI_CALL DBFWriteAttributeDirectly ( DBFHandle psDBF , int hEntity , int iField , const void * pValue )
```

**Native result:** `int`.

**Call shape [`DBFWriteAttributeDirectly`](../geo.lm2#L4877):**

```lm2
geo\shapelib\DBFWriteAttributeDirectly(input_psDBF input_hEntity input_iField input_pValue)
```

**C implementation:** [dbfopen.c:1516](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=en#line-1516)

Source: [shapefil.h:556](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-556) · [LMX adapter: geo.lm2:4866](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4866)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [C source: shapefil.h:556 (shapelib: DBFWriteAttributeDirectly)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-556) · [LMX adapter: geo.lm2:4866](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4866)


<a id="method-capi_b580c8c6eb4a9194"></a>
## `DBFWriteDateAttribute`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `hDBF` | `DBFHandle` | Opened DBF attribute table. † |
| `iShape` | `int` | Zero-based row or shape-record index in the attribute table. † |
| `iField` | `int` | Zero-based index of the database column. † |
| `dateFieldValue` | `const: @SHPDate` | Date components to encode into the selected DBF field. † |

**LMX result type:** `int`.

```c
int SHPAPI_CALL DBFWriteDateAttribute ( DBFHandle hDBF , int iShape , int iField , const SHPDate * dateFieldValue )
```

**Native result:** `int`.

**Upstream usage excerpt:**

```c
else if (DBFGetFieldInfo(hDBF, i, NULL, NULL, NULL) == FTDate)
{
    if (3 == sscanf(argv[i + 2], "%4d%2d%2d", &date.year, &date.month,
                    &date.day))
    {
        DBFWriteDateAttribute(hDBF, iRecord, i, &date);
    }
}
else if (DBFGetFieldInfo(hDBF, i, NULL, NULL, NULL) == FTLogical)
{
    if (1 == sscanf(argv[i + 2], "%c", &boolean))
    {
        DBFWriteLogicalAttribute(hDBF, iRecord, i, boolean);
```

Provide SHP and DBF files. Pass the names, fields and coordinates as arguments. Example license — MIT.

**Call shape [`DBFWriteDateAttribute`](../geo.lm2#L4939):**

```lm2
geo\shapelib\DBFWriteDateAttribute(input_hDBF input_iShape input_iField input_dateFieldValue)
```

**C implementation:** [dbfopen.c:1653](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=en#line-1653)

Source: [shapefil.h:553](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-553) · [LMX adapter: geo.lm2:4928](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4928) · [dbfadd.c:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fshapelib%2Fdbfadd.c&lang=en#line-62)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [C source: shapefil.h:553 (shapelib: DBFWriteDateAttribute)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-553) · [LMX adapter: geo.lm2:4928](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4928)


<a id="method-capi_e5c0acacfee7701e"></a>
## `DBFWriteDoubleAttribute`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `hDBF` | `DBFHandle` | Opened DBF attribute table. † |
| `iShape` | `int` | Zero-based row or shape-record index in the attribute table. † |
| `iField` | `int` | Zero-based index of the database column. † |
| `dFieldValue` | `double` | Real numeric value assigned to the selected field. † |

**LMX result type:** `int`.

```c
int SHPAPI_CALL DBFWriteDoubleAttribute ( DBFHandle hDBF , int iShape , int iField , double dFieldValue )
```

**Native result:** `int`.

**Upstream usage excerpt:**

```c
                DBFWriteLogicalAttribute(hDBF, iRecord, i, boolean);
            }
        }
        else

            DBFWriteDoubleAttribute(hDBF, iRecord, i, atof(argv[i + 2]));
    }

    DBFClose(hDBF);

    return 0;
}
```

Provide SHP and DBF files. Pass the names, fields and coordinates as arguments. Example license — MIT.

**Call shape [`DBFWriteDoubleAttribute`](../geo.lm2#L4893):**

```lm2
geo\shapelib\DBFWriteDoubleAttribute(input_hDBF input_iShape input_iField input_dFieldValue)
```

**C implementation:** [dbfopen.c:1586](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=en#line-1586)

Source: [shapefil.h:542](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-542) · [LMX adapter: geo.lm2:4882](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4882) · [dbfadd.c:74](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fshapelib%2Fdbfadd.c&lang=en#line-74)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [C source: shapefil.h:542 (shapelib: DBFWriteDoubleAttribute)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-542) · [LMX adapter: geo.lm2:4882](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4882)

<a id="scenario-more_science_attribute_table_roundtrip"></a>
**Writing a Shapefile attribute table**

Create a DBF attribute table with a numeric HEIGHT field and write 31.25. Close the table and reopen it for reading.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/extensions/geospatial_shapelib.lm2"

AttributeTableRoundtrip:
    return: int
    run:
        geo\shapelib\DBFHandle: table := geo\DBFCreate("attributes.dbf")
        Standard\assert(table != 0)
        Standard\assert(geo\DBFAddField(table "HEIGHT" ShapelibNative\doubleField() 10 2) = 0)
        Standard\assert(geo\DBFWriteDoubleAttribute(table 0 0 31.25))
        geo\DBFClose(table)
        table := geo\DBFOpen("attributes.dbf" "rb")
        Standard\assert(table != 0)
        Standard\assert(geo\DBFGetRecordCount(table) = 1 && geo\DBFGetFieldCount(table) = 1)
        Standard\assert(geo\DBFReadDoubleAttribute(table 0 0) = 31.25)
        geo\DBFClose(table)
        Standard\assert(Standard\remove("attributes.dbf") = 0)
        Standard\puts("DBF: one record; HEIGHT = 31.25")
        return: 0
```

The table has one record and one field, and the value reads back as 31.25. Close it and remove the temporary .dbf file.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_attribute_table_roundtrip.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_attribute_table_roundtrip.lm3&lang=en&ref=main#line-1)


<a id="method-capi_9293fdbbd018212a"></a>
## `DBFWriteIntegerAttribute`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `hDBF` | `DBFHandle` | Opened DBF attribute table. † |
| `iShape` | `int` | Zero-based row or shape-record index in the attribute table. † |
| `iField` | `int` | Zero-based index of the database column. † |
| `nFieldValue` | `int` | Integer value assigned to the selected field. † |

**LMX result type:** `int`.

```c
int SHPAPI_CALL DBFWriteIntegerAttribute ( DBFHandle hDBF , int iShape , int iField , int nFieldValue )
```

**Native result:** `int`.

**Call shape [`DBFWriteIntegerAttribute`](../geo.lm2#L4909):**

```lm2
geo\shapelib\DBFWriteIntegerAttribute(input_hDBF input_iShape input_iField input_nFieldValue)
```

**C implementation:** [dbfopen.c:1599](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=en#line-1599)

Source: [shapefil.h:540](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-540) · [LMX adapter: geo.lm2:4898](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4898)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [C source: shapefil.h:540 (shapelib: DBFWriteIntegerAttribute)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-540) · [LMX adapter: geo.lm2:4898](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4898)


<a id="method-capi_a1fb3a21a8baaaf0"></a>
## `DBFWriteLogicalAttribute`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `hDBF` | `DBFHandle` | Opened DBF attribute table. † |
| `iShape` | `int` | Zero-based row or shape-record index in the attribute table. † |
| `iField` | `int` | Zero-based index of the database column. † |
| `lFieldValue` | `const: char` | DBF logical-value character written to the selected field. † |

**LMX result type:** `int`.

```c
int SHPAPI_CALL DBFWriteLogicalAttribute ( DBFHandle hDBF , int iShape , int iField , const char lFieldValue )
```

**Native result:** `int`.

**Upstream usage excerpt:**

```c
    }
    else if (DBFGetFieldInfo(hDBF, i, NULL, NULL, NULL) == FTLogical)
    {
        if (1 == sscanf(argv[i + 2], "%c", &boolean))
        {
            DBFWriteLogicalAttribute(hDBF, iRecord, i, boolean);
        }
    }
    else

        DBFWriteDoubleAttribute(hDBF, iRecord, i, atof(argv[i + 2]));
}

```

Provide SHP and DBF files. Pass the names, fields and coordinates as arguments. Example license — MIT.

**Call shape [`DBFWriteLogicalAttribute`](../geo.lm2#L4845):**

```lm2
geo\shapelib\DBFWriteLogicalAttribute(input_hDBF input_iShape input_iField input_lFieldValue)
```

**C implementation:** [dbfopen.c:1639](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=en#line-1639)

Source: [shapefil.h:550](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-550) · [LMX adapter: geo.lm2:4834](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4834) · [dbfadd.c:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fshapelib%2Fdbfadd.c&lang=en#line-69)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [C source: shapefil.h:550 (shapelib: DBFWriteLogicalAttribute)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-550) · [LMX adapter: geo.lm2:4834](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4834)


<a id="method-capi_e04316de78b858f3"></a>
## `DBFWriteNULLAttribute`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `hDBF` | `DBFHandle` | Opened DBF attribute table. † |
| `iShape` | `int` | Zero-based row or shape-record index in the attribute table. † |
| `iField` | `int` | Zero-based index of the database column. † |

**LMX result type:** `int`.

```c
int SHPAPI_CALL DBFWriteNULLAttribute ( DBFHandle hDBF , int iShape , int iField )
```

**Native result:** `int`.

**Upstream usage excerpt:**

```c

// Loop assigning the new field values.
for (int i = 0; i < DBFGetFieldCount(hDBF); i++)
{
    if (strcmp(argv[i + 2], "") == 0)
        DBFWriteNULLAttribute(hDBF, iRecord, i);
    else if (DBFGetFieldInfo(hDBF, i, NULL, NULL, NULL) == FTString)
        DBFWriteStringAttribute(hDBF, iRecord, i, argv[i + 2]);
    else if (DBFGetFieldInfo(hDBF, i, NULL, NULL, NULL) == FTDate)
    {
        if (3 == sscanf(argv[i + 2], "%4d%2d%2d", &date.year, &date.month,
                        &date.day))
        {
```

Provide SHP and DBF files. Pass the names, fields and coordinates as arguments. Example license — MIT.

**Call shape [`DBFWriteNULLAttribute`](../geo.lm2#L4816):**

```lm2
geo\shapelib\DBFWriteNULLAttribute(input_hDBF input_iShape input_iField)
```

**C implementation:** [dbfopen.c:1628](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=en#line-1628)

Source: [shapefil.h:547](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-547) · [LMX adapter: geo.lm2:4800](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4800) · [dbfadd.c:54](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fshapelib%2Fdbfadd.c&lang=en#line-54)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [C source: shapefil.h:547 (shapelib: DBFWriteNULLAttribute)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-547) · [LMX adapter: geo.lm2:4800](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4800)


<a id="method-capi_3a6e4069fc0c46fe"></a>
## `DBFWriteStringAttribute`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `hDBF` | `DBFHandle` | Opened DBF attribute table. † |
| `iShape` | `int` | Zero-based row or shape-record index in the attribute table. † |
| `iField` | `int` | Zero-based index of the database column. † |
| `pszFieldValue` | `const: @char` | Text value written to the selected database field. † |

**LMX result type:** `int`.

```c
int SHPAPI_CALL DBFWriteStringAttribute ( DBFHandle hDBF , int iShape , int iField , const char * pszFieldValue )
```

**Native result:** `int`.

**Upstream usage excerpt:**

```c
for (int i = 0; i < DBFGetFieldCount(hDBF); i++)
{
    if (strcmp(argv[i + 2], "") == 0)
        DBFWriteNULLAttribute(hDBF, iRecord, i);
    else if (DBFGetFieldInfo(hDBF, i, NULL, NULL, NULL) == FTString)
        DBFWriteStringAttribute(hDBF, iRecord, i, argv[i + 2]);
    else if (DBFGetFieldInfo(hDBF, i, NULL, NULL, NULL) == FTDate)
    {
        if (3 == sscanf(argv[i + 2], "%4d%2d%2d", &date.year, &date.month,
                        &date.day))
        {
            DBFWriteDateAttribute(hDBF, iRecord, i, &date);
        }
```

Provide SHP and DBF files. Pass the names, fields and coordinates as arguments. Example license — MIT.

**Call shape [`DBFWriteStringAttribute`](../geo.lm2#L4861):**

```lm2
geo\shapelib\DBFWriteStringAttribute(input_hDBF input_iShape input_iField input_pszFieldValue)
```

**C implementation:** [dbfopen.c:1614](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=en#line-1614)

Source: [shapefil.h:544](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-544) · [LMX adapter: geo.lm2:4850](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4850) · [dbfadd.c:56](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fshapelib%2Fdbfadd.c&lang=en#line-56)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [C source: shapefil.h:544 (shapelib: DBFWriteStringAttribute)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-544) · [LMX adapter: geo.lm2:4850](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4850)


<a id="method-capi_5b96a251d6b58187"></a>
## `DBFWriteTuple`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `psDBF` | `DBFHandle` | Opened DBF attribute table. † |
| `hEntity` | `int` | Zero-based row or shape-record index in the attribute table. † |
| `pRawTuple` | `const: @` | Complete raw fixed-width DBF record bytes to write. † |

**LMX result type:** `int`.

```c
int SHPAPI_CALL DBFWriteTuple ( DBFHandle psDBF , int hEntity , const void * pRawTuple )
```

**Native result:** `int`.

**Call shape [`DBFWriteTuple`](../geo.lm2#L4769):**

```lm2
geo\shapelib\DBFWriteTuple(input_psDBF input_hEntity input_pRawTuple)
```

**C implementation:** [dbfopen.c:1677](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=en#line-1677)

Source: [shapefil.h:559](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-559) · [LMX adapter: geo.lm2:4760](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4760)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [C source: shapefil.h:559 (shapelib: DBFWriteTuple)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-559) · [LMX adapter: geo.lm2:4760](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4760)


<a id="method-capi_47bba231084448d8"></a>
## `SASetupDefaultHooks`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `psHooks` | `@SAHooks` | Hook table initialized with standard file operations or their UTF-8 path variant. † |

```c
void SHPAPI_CALL SASetupDefaultHooks ( SAHooks * psHooks )
```

**Native result:** `void`.

**Call shape [`SASetupDefaultHooks`](../geo.lm2#L5264):**

```lm2
geo\shapelib\SASetupDefaultHooks(input_psHooks)
```

**C implementation:** [safileio.c:91](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fsafileio.c&lang=en#line-91)

Source: [shapefil.h:154](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-154) · [LMX adapter: geo.lm2:5260](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5260)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [C source: shapefil.h:154 (shapelib: SASetupDefaultHooks)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-154) · [LMX adapter: geo.lm2:5260](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5260)


<a id="method-capi_f8a996e87e68f258"></a>
## `SASetupUtf8Hooks`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `psHooks` | `@SAHooks` | Hook table initialized with standard file operations or their UTF-8 path variant. † |

```c
void SHPAPI_CALL SASetupUtf8Hooks ( SAHooks * psHooks )
```

**Native result:** `void`.

**Call shape [`SASetupUtf8Hooks`](../geo.lm2#L5269):**

```lm2
geo\shapelib\SASetupUtf8Hooks(input_psHooks)
```

**C implementation:** [safileio.c:172](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fsafileio.c&lang=en#line-172)

Source: [shapefil.h:156](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-156) · [LMX adapter: geo.lm2:5260](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5260)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [C source: shapefil.h:156 (shapelib: SASetupUtf8Hooks)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-156) · [LMX adapter: geo.lm2:5260](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5260)


<a id="method-capi_4c3a95578d51f3cf"></a>
## `SBNCloseDiskTree`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `hSBN` | `SBNSearchHandle` | Open on-disk SBN spatial-index handle used to locate candidate shapes. † |

```c
void SHPAPI_CALL SBNCloseDiskTree ( SBNSearchHandle hSBN )
```

**Native result:** `void`.

**Call shape [`SBNCloseDiskTree`](../geo.lm2#L4532):**

```lm2
geo\shapelib\SBNCloseDiskTree(input_hSBN)
```

**C implementation:** [sbnsearch.c:498](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fsbnsearch.c&lang=en#line-498)

Source: [shapefil.h:405](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-405) · [LMX adapter: geo.lm2:4528](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4528)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [C source: shapefil.h:405 (shapelib: SBNCloseDiskTree)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-405) · [LMX adapter: geo.lm2:4528](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4528)


<a id="method-capi_04ea363aa761df7f"></a>
## `SBNOpenDiskTree`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pszSBNFilename` | `const: @char` | Filesystem path of the SBN spatial-index file. † |
| `psHooks` | `const: @SAHooks` | Custom file-I/O, numeric-conversion and diagnostic hooks used to access the dataset. † |

**LMX result type:** `SBNSearchHandle`.

```c
SBNSearchHandle SHPAPI_CALL SBNOpenDiskTree ( const char * pszSBNFilename , const SAHooks * psHooks )
```

**Native result:** `SBNSearchHandle`.

**Call shape [`SBNOpenDiskTree`](../geo.lm2#L5198):**

```lm2
geo\shapelib\SBNOpenDiskTree(input_pszSBNFilename input_psHooks)
```

**C implementation:** [sbnsearch.c:123](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fsbnsearch.c&lang=en#line-123)

Source: [shapefil.h:402](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-402) · [LMX adapter: geo.lm2:5190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5190)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [C source: shapefil.h:402 (shapelib: SBNOpenDiskTree)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-402) · [LMX adapter: geo.lm2:5190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5190)


<a id="method-capi_f530265a350a0308"></a>
## `SBNSearchDiskTree`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `hSBN` | `const: SBNSearchHandle` | Open on-disk SBN spatial-index handle used to locate candidate shapes. † |
| `padfBoundsMin` | `const: @double` | Minimum coordinates of the query or root bounding box, one per dimension. † |
| `padfBoundsMax` | `const: @double` | Maximum coordinates of the query or root bounding box, one per dimension. † |
| `pnShapeCount` | `@int` | Receives the number of candidate shape identifiers returned by the spatial query. † |

```c
int SHPAPI_CALL1 ( * ) SBNSearchDiskTree ( const SBNSearchHandle hSBN , const double * padfBoundsMin , const double * padfBoundsMax , int * pnShapeCount )
```

**Native result:** `int SHPAPI_CALL1 ( * )`.

**Call form `SBNSearchDiskTree`:** the extracted source declaration is unresolved; result: parenthesized declarator has no target

**C implementation:** [sbnsearch.c:858](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fsbnsearch.c&lang=en#line-858)

Source: [shapefil.h:408](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-408) · [LMX description: geospatial_shapelib.lmx:100](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgeospatial_shapelib.lmx&lang=en#line-100)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [C source: shapefil.h:408 (shapelib: SBNSearchDiskTree)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-408) · [LMX description: geospatial_shapelib.lmx:100](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgeospatial_shapelib.lmx&lang=en#line-100)


<a id="method-capi_791a9652eb0b7669"></a>
## `SBNSearchDiskTreeInteger`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `hSBN` | `const: SBNSearchHandle` | Open on-disk SBN spatial-index handle used to locate candidate shapes. † |
| `bMinX` | `int` | Quantized minimum horizontal coordinate of the search rectangle. † |
| `bMinY` | `int` | Quantized minimum vertical coordinate of the search rectangle. † |
| `bMaxX` | `int` | Quantized maximum horizontal coordinate of the search rectangle. † |
| `bMaxY` | `int` | Quantized maximum vertical coordinate of the search rectangle. † |
| `pnShapeCount` | `@int` | Receives the number of candidate shape identifiers returned by the spatial query. † |

```c
int SHPAPI_CALL1 ( * ) SBNSearchDiskTreeInteger ( const SBNSearchHandle hSBN , int bMinX , int bMinY , int bMaxX , int bMaxY , int * pnShapeCount )
```

**Native result:** `int SHPAPI_CALL1 ( * )`.

**Call form `SBNSearchDiskTreeInteger`:** the extracted source declaration is unresolved; result: parenthesized declarator has no target

**C implementation:** [sbnsearch.c:957](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fsbnsearch.c&lang=en#line-957)

Source: [shapefil.h:413](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-413) · [LMX description: geospatial_shapelib.lmx:101](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgeospatial_shapelib.lmx&lang=en#line-101)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [C source: shapefil.h:413 (shapelib: SBNSearchDiskTreeInteger)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-413) · [LMX description: geospatial_shapelib.lmx:101](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgeospatial_shapelib.lmx&lang=en#line-101)


<a id="method-capi_fbd910666f5636af"></a>
## `SBNSearchFreeIds`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `panShapeId` | `@int` | Allocated array of spatial-search result identifiers to release. † |

```c
void SHPAPI_CALL SBNSearchFreeIds ( int * panShapeId )
```

**Native result:** `void`.

**Call shape [`SBNSearchFreeIds`](../geo.lm2#L5306):**

```lm2
geo\shapelib\SBNSearchFreeIds(input_panShapeId)
```

**C implementation:** [sbnsearch.c:1015](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fsbnsearch.c&lang=en#line-1015)

Source: [shapefil.h:417](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-417) · [LMX adapter: geo.lm2:5302](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5302)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [C source: shapefil.h:417 (shapelib: SBNSearchFreeIds)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-417) · [LMX adapter: geo.lm2:5302](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5302)


<a id="method-capi_37a064636768b6f6"></a>
## `SHPCheckBoundsOverlap`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @double` | Minimum coordinate vector of one of the two compared bounding boxes. † |
| `arg2` | `const: @double` | Maximum coordinate vector of one of the two compared bounding boxes. † |
| `arg3` | `const: @double` | Minimum coordinate vector of one of the two compared bounding boxes. † |
| `arg4` | `const: @double` | Maximum coordinate vector of one of the two compared bounding boxes. † |
| `arg5` | `int` | Number of coordinate dimensions used by the bounding boxes. † |

**LMX result type:** `int`.

```c
int SHPAPI_CALL SHPCheckBoundsOverlap ( const double * , const double * , const double * , const double * , int )
```

**Native result:** `int`.

**Call shape [`SHPCheckBoundsOverlap`](../geo.lm2#L5216):**

```lm2
geo\shapelib\SHPCheckBoundsOverlap(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
```

<a id="worked-capi_37a064636768b6f6"></a>
**LMX example · `SHPCheckBoundsOverlap`**

Compare the result of `SHPCheckBoundsOverlap` with a reference value `expected` of the same type.

```lm2
int: observed := geo\shapelib\SHPCheckBoundsOverlap(inputDoublePtr1 inputDoublePtr2 inputDoublePtr3 inputDoublePtr4 inputInt5)
int: matches := observed = expected
```

The call runs once. On a mismatch both the actual and expected values remain available.

**C implementation:** [shptree.c:240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshptree.c&lang=en#line-240)

Source: [shapefil.h:374](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-374) · [LMX adapter: geo.lm2:5203](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5203) · [shptree.c:240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshptree.c&lang=en#line-240)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [C source: shapefil.h:374 (shapelib: SHPCheckBoundsOverlap)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-374) · [LMX adapter: geo.lm2:5203](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5203)


<a id="method-capi_68ee366bec06b40a"></a>
## `SHPClose`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `hSHP` | `SHPHandle` | Opened Shapefile geometry dataset. † |

```c
void SHPAPI_CALL SHPClose ( SHPHandle hSHP )
```

**Native result:** `void`.

**Upstream usage excerpt:**

```c
/* -------------------------------------------------------------------- */
SHPHandle hSHPOut = SHPCreate(argv[2], nShapeType);

if (hSHPOut == NULL)
{
    SHPClose(hSHP);
    printf("Unable to create:%s\n", argv[2]);
    exit(1);
}

/* -------------------------------------------------------------------- */
/*  Skim over the list of shapes, printing all the vertices.            */
/* -------------------------------------------------------------------- */
```

Provide SHP and DBF files. Pass the names, fields and coordinates as arguments. Example license — MIT.

**Call shape [`SHPClose`](../geo.lm2#L4561):**

```lm2
geo\shapelib\SHPClose(input_hSHP)
```

**C implementation:** [shpopen.c:896](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshpopen.c&lang=en#line-896)

Source: [shapefil.h:316](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-316) · [LMX adapter: geo.lm2:4557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4557) · [shprewind.c:56](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fshapelib%2Fshprewind.c&lang=en#line-56)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [C source: shapefil.h:316 (shapelib: SHPClose)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-316) · [LMX adapter: geo.lm2:4557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4557)


<a id="method-capi_8f4de9ef3c1ecd4a"></a>
## `SHPCloseDiskTree`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `hDiskTree` | `SHPTreeDiskHandle` | Open disk-backed QIX spatial-index handle. † |

```c
void SHPAPI_CALL SHPCloseDiskTree ( SHPTreeDiskHandle hDiskTree )
```

**Native result:** `void`.

**Call shape [`SHPCloseDiskTree`](../geo.lm2#L4605):**

```lm2
geo\shapelib\SHPCloseDiskTree(input_hDiskTree)
```

**C implementation:** [shptree.c:704](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshptree.c&lang=en#line-704)

Source: [shapefil.h:386](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-386) · [LMX adapter: geo.lm2:4601](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4601)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [C source: shapefil.h:386 (shapelib: SHPCloseDiskTree)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-386) · [LMX adapter: geo.lm2:4601](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4601)


<a id="method-capi_b2ed158928c6df30"></a>
## `SHPComputeExtents`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `psObject` | `@SHPObject` | Shapefile geometry object with vertices and part boundaries. † |

```c
void SHPAPI_CALL SHPComputeExtents ( SHPObject * psObject )
```

**Native result:** `void`.

**Call shape [`SHPComputeExtents`](../geo.lm2#L5278):**

```lm2
geo\shapelib\SHPComputeExtents(input_psObject)
```

**C implementation:** [shpopen.c:1203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshpopen.c&lang=en#line-1203)

Source: [shapefil.h:304](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-304) · [LMX adapter: geo.lm2:5274](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5274)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [C source: shapefil.h:304 (shapelib: SHPComputeExtents)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-304) · [LMX adapter: geo.lm2:5274](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5274)


<a id="method-capi_11a4e0339e3e6710"></a>
## `SHPCreate`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pszShapeFile` | `const: @char` | Filesystem base path of the shapefile geometry dataset. † |
| `nShapeType` | `int` | Geometry type code, such as point, polyline, polygon or multipatch. † |

**LMX result type:** `SHPHandle`.

```c
SHPHandle SHPAPI_CALL SHPCreate ( const char * pszShapeFile , int nShapeType )
```

**Native result:** `SHPHandle`.

**Upstream usage excerpt:**

```c
SHPGetInfo(hSHP, &nEntities, &nShapeType, adfMinBound, adfMaxBound);

/* -------------------------------------------------------------------- */
/*      Create output shapefile.                                        */
/* -------------------------------------------------------------------- */
SHPHandle hSHPOut = SHPCreate(argv[2], nShapeType);

if (hSHPOut == NULL)
{
    SHPClose(hSHP);
    printf("Unable to create:%s\n", argv[2]);
    exit(1);
}
```

Provide SHP and DBF files. Pass the names, fields and coordinates as arguments. Example license — MIT.

**Call shape [`SHPCreate`](../geo.lm2#L5158):**

```lm2
geo\shapelib\SHPCreate(input_pszShapeFile input_nShapeType)
```

**C implementation:** [shpopen.c:992](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshpopen.c&lang=en#line-992)

Source: [shapefil.h:292](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-292) · [LMX adapter: geo.lm2:5151](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5151) · [shprewind.c:52](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fshapelib%2Fshprewind.c&lang=en#line-52)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [C source: shapefil.h:292 (shapelib: SHPCreate)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-292) · [LMX adapter: geo.lm2:5151](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5151)


<a id="method-capi_7eeca180b22e557a"></a>
## `SHPCreateLL`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pszShapeFile` | `const: @char` | Filesystem base path of the shapefile geometry dataset. † |
| `nShapeType` | `int` | Geometry type code, such as point, polyline, polygon or multipatch. † |
| `psHooks` | `const: @SAHooks` | Custom file-I/O, numeric-conversion and diagnostic hooks used to access the dataset. † |

**LMX result type:** `SHPHandle`.

```c
SHPHandle SHPAPI_CALL SHPCreateLL ( const char * pszShapeFile , int nShapeType , const SAHooks * psHooks )
```

**Native result:** `SHPHandle`.

**Call shape [`SHPCreateLL`](../geo.lm2#L5173):**

```lm2
geo\shapelib\SHPCreateLL(input_pszShapeFile input_nShapeType input_psHooks)
```

**C implementation:** [shpopen.c:1008](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshpopen.c&lang=en#line-1008)

Source: [shapefil.h:293](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-293) · [LMX adapter: geo.lm2:5163](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5163)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [C source: shapefil.h:293 (shapelib: SHPCreateLL)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-293) · [LMX adapter: geo.lm2:5163](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5163)


<a id="method-capi_b3659026b8636f48"></a>
## `SHPCreateObject`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `nSHPType` | `int` | Geometry type code, such as point, polyline, polygon or multipatch. † |
| `nShapeId` | `int` | Shape record identifier stored in the created geometry object. † |
| `nParts` | `int` | Number of constituent parts or rings in the geometry. † |
| `panPartStart` | `const: @int` | Vertex-array starting index of each geometry part. † |
| `panPartType` | `const: @int` | Type code of each geometry part, particularly for multipatch objects. † |
| `nVertices` | `int` | Total number of vertices in the supplied coordinate arrays. † |
| `padfX` | `const: @double` | Array of horizontal X coordinates, one per vertex. † |
| `padfY` | `const: @double` | Array of vertical Y coordinates, one per vertex. † |
| `padfZ` | `const: @double` | Optional array of elevation Z coordinates, one per vertex. † |
| `padfM` | `const: @double` | Optional array of per-vertex measure values. † |

```c
SHPObject SHPAPI_CALL1 ( * ) SHPCreateObject ( int nSHPType , int nShapeId , int nParts , const int * panPartStart , const int * panPartType , int nVertices , const double * padfX , const double * padfY , const double * padfZ , const double * padfM )
```

**Native result:** `SHPObject SHPAPI_CALL1 ( * )`.

**Call form `SHPCreateObject`:** the extracted source declaration is unresolved; result: parenthesized declarator has no target

**Upstream usage excerpt:**

```c

/* -------------------------------------------------------------------- */
/*      Write the new entity to the shape file.                         */
/* -------------------------------------------------------------------- */
SHPObject *psObject =
    SHPCreateObject(nShapeType, -1, nParts, panParts, NULL, nVertices,
                    padfX, padfY, padfZ, padfM);
SHPWriteObject(hSHP, -1, psObject);
SHPDestroyObject(psObject);

SHPClose(hSHP);

free(panParts);
```

Provide SHP and DBF files. Pass the names, fields and coordinates as arguments. Example license — MIT.

**C implementation:** [shpopen.c:1238](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshpopen.c&lang=en#line-1238)

Source: [shapefil.h:306](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-306) · [LMX description: geospatial_shapelib.lmx:112](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgeospatial_shapelib.lmx&lang=en#line-112) · [shpadd.c:132](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fshapelib%2Fshpadd.c&lang=en#line-132)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [C source: shapefil.h:306 (shapelib: SHPCreateObject)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-306) · [LMX description: geospatial_shapelib.lmx:112](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgeospatial_shapelib.lmx&lang=en#line-112)


<a id="method-capi_0566945f89c56218"></a>
## `SHPCreateSimpleObject`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `nSHPType` | `int` | Geometry type code, such as point, polyline, polygon or multipatch. † |
| `nVertices` | `int` | Total number of vertices in the supplied coordinate arrays. † |
| `padfX` | `const: @double` | Array of horizontal X coordinates, one per vertex. † |
| `padfY` | `const: @double` | Array of vertical Y coordinates, one per vertex. † |
| `padfZ` | `const: @double` | Optional array of elevation Z coordinates, one per vertex. † |

```c
SHPObject SHPAPI_CALL1 ( * ) SHPCreateSimpleObject ( int nSHPType , int nVertices , const double * padfX , const double * padfY , const double * padfZ )
```

**Native result:** `SHPObject SHPAPI_CALL1 ( * )`.

**Call form `SHPCreateSimpleObject`:** the extracted source declaration is unresolved; result: parenthesized declarator has no target

**C implementation:** [shpopen.c:1376](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshpopen.c&lang=en#line-1376)

Source: [shapefil.h:311](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-311) · [LMX description: geospatial_shapelib.lmx:113](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgeospatial_shapelib.lmx&lang=en#line-113)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [C source: shapefil.h:311 (shapelib: SHPCreateSimpleObject)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-311) · [LMX description: geospatial_shapelib.lmx:113](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgeospatial_shapelib.lmx&lang=en#line-113)


<a id="method-capi_31ecc794d54302bf"></a>
## `SHPCreateTree`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `hSHP` | `SHPHandle` | Opened Shapefile geometry dataset. † |
| `nDimension` | `int` | Number of coordinate dimensions used by the bounding boxes. † |
| `nMaxDepth` | `int` | Maximum subdivision depth of the spatial search tree. † |
| `padfBoundsMin` | `const: @double` | Minimum coordinates of the query or root bounding box, one per dimension. † |
| `padfBoundsMax` | `const: @double` | Maximum coordinates of the query or root bounding box, one per dimension. † |

```c
SHPTree SHPAPI_CALL1 ( * ) SHPCreateTree ( SHPHandle hSHP , int nDimension , int nMaxDepth , const double * padfBoundsMin , const double * padfBoundsMax )
```

**Native result:** `SHPTree SHPAPI_CALL1 ( * )`.

**Call form `SHPCreateTree`:** the extracted source declaration is unresolved; result: parenthesized declarator has no target

**C implementation:** [shptree.c:80](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshptree.c&lang=en#line-80)

Source: [shapefil.h:361](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-361) · [LMX description: geospatial_shapelib.lmx:114](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgeospatial_shapelib.lmx&lang=en#line-114)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [C source: shapefil.h:361 (shapelib: SHPCreateTree)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-361) · [LMX description: geospatial_shapelib.lmx:114](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgeospatial_shapelib.lmx&lang=en#line-114)


<a id="method-capi_7a08f69b99bbac8d"></a>
## `SHPDestroyObject`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `psObject` | `@SHPObject` | Shapefile geometry object with vertices and part boundaries. † |

```c
void SHPAPI_CALL SHPDestroyObject ( SHPObject * psObject )
```

**Native result:** `void`.

**Upstream usage excerpt:**

```c
{
    SHPObject *psShape = SHPReadObject(hSHP, i);
    if (SHPRewindObject(hSHP, psShape))
        nInvalidCount++;
    SHPWriteObject(hSHPOut, -1, psShape);
    SHPDestroyObject(psShape);
}

SHPClose(hSHP);
SHPClose(hSHPOut);

printf("%d objects rewound.\n", nInvalidCount);

```

Provide SHP and DBF files. Pass the names, fields and coordinates as arguments. Example license — MIT.

**Call shape [`SHPDestroyObject`](../geo.lm2#L5283):**

```lm2
geo\shapelib\SHPDestroyObject(input_psObject)
```

**C implementation:** [shpopen.c:2859](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshpopen.c&lang=en#line-2859)

Source: [shapefil.h:303](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-303) · [LMX adapter: geo.lm2:5274](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5274) · [shprewind.c:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fshapelib%2Fshprewind.c&lang=en#line-72)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [C source: shapefil.h:303 (shapelib: SHPDestroyObject)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-303) · [LMX adapter: geo.lm2:5274](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5274)


<a id="method-capi_5b182e810949179a"></a>
## `SHPDestroyTree`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `hTree` | `@SHPTree` | In-memory spatial tree retaining bounding boxes and shape identifiers. † |

```c
void SHPAPI_CALL SHPDestroyTree ( SHPTree * hTree )
```

**Native result:** `void`.

**Call shape [`SHPDestroyTree`](../geo.lm2#L5292):**

```lm2
geo\shapelib\SHPDestroyTree(input_hTree)
```

**C implementation:** [shptree.c:227](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshptree.c&lang=en#line-227)

Source: [shapefil.h:363](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-363) · [LMX adapter: geo.lm2:5288](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5288)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [C source: shapefil.h:363 (shapelib: SHPDestroyTree)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-363) · [LMX adapter: geo.lm2:5288](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5288)


<a id="method-capi_9b7c26a8f172ed1b"></a>
## `SHPGetInfo`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `hSHP` | `const: SHPHandle` | Opened Shapefile geometry dataset. † |
| `pnEntities` | `@int` | Receives the number of geometry records in the dataset. † |
| `pnShapeType` | `@int` | Receives the dataset's geometry-type code. † |
| `padfMinBound` | `@double` | Receives the minimum dataset bounds for X, Y, Z and M. † |
| `padfMaxBound` | `@double` | Receives the maximum dataset bounds for X, Y, Z and M. † |

```c
void SHPAPI_CALL SHPGetInfo ( const SHPHandle hSHP , int * pnEntities , int * pnShapeType , double * padfMinBound , double * padfMaxBound )
```

**Native result:** `void`.

**Upstream usage excerpt:**

```c

int nShapeType;
int nEntities;
double adfMinBound[4];
double adfMaxBound[4];
SHPGetInfo(hSHP, &nEntities, &nShapeType, adfMinBound, adfMaxBound);

/* -------------------------------------------------------------------- */
/*      Create output shapefile.                                        */
/* -------------------------------------------------------------------- */
SHPHandle hSHPOut = SHPCreate(argv[2], nShapeType);

if (hSHPOut == NULL)
```

Provide SHP and DBF files. Pass the names, fields and coordinates as arguments. Example license — MIT.

**Call shape [`SHPGetInfo`](../geo.lm2#L5072):**

```lm2
geo\shapelib\SHPGetInfo(input_hSHP input_pnEntities input_pnShapeType input_padfMinBound input_padfMaxBound)
```

**C implementation:** [shpopen.c:963](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshpopen.c&lang=en#line-963)

Source: [shapefil.h:295](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-295) · [LMX adapter: geo.lm2:5060](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5060) · [shprewind.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fshapelib%2Fshprewind.c&lang=en#line-47)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [C source: shapefil.h:295 (shapelib: SHPGetInfo)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-295) · [LMX adapter: geo.lm2:5060](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5060)


<a id="method-capi_b18d30bf83dba872"></a>
## `SHPOpen`

will be NULL as it is not necessary to keep the SHX file open

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pszShapeFile` | `const: @char` | Filesystem base path of the shapefile geometry dataset. † |
| `pszAccess` | `const: @char` | File-access mode selecting reading or updating of the dataset. † |

**LMX result type:** `SHPHandle`.

```c
SHPHandle SHPAPI_CALL SHPOpen ( const char * pszShapeFile , const char * pszAccess )
```

**Native result:** `SHPHandle`.

**Upstream usage excerpt:**

```c
}

/* -------------------------------------------------------------------- */
/*      Open the passed shapefile.                                      */
/* -------------------------------------------------------------------- */
SHPHandle hSHP = SHPOpen(argv[1], "rb");

if (hSHP == NULL)
{
    printf("Unable to open:%s\n", argv[1]);
    exit(1);
}

```

Provide SHP and DBF files. Pass the names, fields and coordinates as arguments. Example license — MIT.

**Call shape [`SHPOpen`](../geo.lm2#L4665):**

```lm2
geo\shapelib\SHPOpen(input_pszShapeFile input_pszAccess)
```

<a id="worked-capi_b18d30bf83dba872"></a>
**LMX example · `SHPOpen`**

Collect the inputs of `SHPOpen` in one method description.

```lm2
ReadSHPOpen:
    const: @char: pszShapeFile
    const: @char: pszAccess
    return: geo\shapelib\SHPHandle
    run:
        return: geo\shapelib\SHPOpen(pszShapeFile pszAccess)
```

Calling `run` yields a `SHPHandle` value that another method of the same input type can receive.

**C implementation:** [shpopen.c:225](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshpopen.c&lang=en#line-225)

Source: [shapefil.h:272](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-272) · [LMX adapter: geo.lm2:4657](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4657) · [shapefil.h:273](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-273) · [LMX adapter: geo.lm2:4657](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4657) · [shprewind.c:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fshapelib%2Fshprewind.c&lang=en#line-35)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [C source: shapefil.h:273 (shapelib: SHPOpen)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-273) · [LMX adapter: geo.lm2:4657](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4657)


<a id="method-capi_8a06921562df298b"></a>
## `SHPOpenDiskTree`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pszQIXFilename` | `const: @char` | Filesystem path of the QIX spatial-index file. † |
| `psHooks` | `const: @SAHooks` | Custom file-I/O, numeric-conversion and diagnostic hooks used to access the dataset. † |

**LMX result type:** `SHPTreeDiskHandle`.

```c
SHPTreeDiskHandle SHPAPI_CALL SHPOpenDiskTree ( const char * pszQIXFilename , const SAHooks * psHooks )
```

**Native result:** `SHPTreeDiskHandle`.

**Call shape [`SHPOpenDiskTree`](../geo.lm2#L5186):**

```lm2
geo\shapelib\SHPOpenDiskTree(input_pszQIXFilename input_psHooks)
```

**C implementation:** [shptree.c:674](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshptree.c&lang=en#line-674)

Source: [shapefil.h:383](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-383) · [LMX adapter: geo.lm2:5178](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5178)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [C source: shapefil.h:383 (shapelib: SHPOpenDiskTree)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-383) · [LMX adapter: geo.lm2:5178](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5178)


<a id="method-capi_8937de5c81c6209b"></a>
## `SHPOpenLL`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pszShapeFile` | `const: @char` | Filesystem base path of the shapefile geometry dataset. † |
| `pszAccess` | `const: @char` | File-access mode selecting reading or updating of the dataset. † |
| `psHooks` | `const: @SAHooks` | Custom file-I/O, numeric-conversion and diagnostic hooks used to access the dataset. † |

**LMX result type:** `SHPHandle`.

```c
SHPHandle SHPAPI_CALL SHPOpenLL ( const char * pszShapeFile , const char * pszAccess , const SAHooks * psHooks )
```

**Native result:** `SHPHandle`.

**Call shape [`SHPOpenLL`](../geo.lm2#L5115):**

```lm2
geo\shapelib\SHPOpenLL(input_pszShapeFile input_pszAccess input_psHooks)
```

**C implementation:** [shpopen.c:259](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshpopen.c&lang=en#line-259)

Source: [shapefil.h:275](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-275) · [LMX adapter: geo.lm2:5105](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5105)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [C source: shapefil.h:275 (shapelib: SHPOpenLL)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-275) · [LMX adapter: geo.lm2:5105](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5105)


<a id="method-capi_8c58646909f7a763"></a>
## `SHPOpenLLEx`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pszShapeFile` | `const: @char` | Filesystem base path of the shapefile geometry dataset. † |
| `pszAccess` | `const: @char` | File-access mode selecting reading or updating of the dataset. † |
| `psHooks` | `const: @SAHooks` | Custom file-I/O, numeric-conversion and diagnostic hooks used to access the dataset. † |
| `bRestoreSHX` | `int` | Nonzero allows rebuilding a missing or damaged SHX index from geometry records. † |

**LMX result type:** `SHPHandle`.

```c
SHPHandle SHPAPI_CALL SHPOpenLLEx ( const char * pszShapeFile , const char * pszAccess , const SAHooks * psHooks , int bRestoreSHX )
```

**Native result:** `SHPHandle`.

**Call shape [`SHPOpenLLEx`](../geo.lm2#L5146):**

```lm2
geo\shapelib\SHPOpenLLEx(input_pszShapeFile input_pszAccess input_psHooks input_bRestoreSHX)
```

**C implementation:** [shpopen.c:630](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshpopen.c&lang=en#line-630)

Source: [shapefil.h:278](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-278) · [LMX adapter: geo.lm2:5134](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5134)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [C source: shapefil.h:278 (shapelib: SHPOpenLLEx)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-278) · [LMX adapter: geo.lm2:5134](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5134)


<a id="method-capi_991d29616347106a"></a>
## `SHPPartTypeName`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `nPartType` | `int` | Multipatch part-type code whose name is requested. † |

```c
const char SHPAPI_CALL1 ( * ) SHPPartTypeName ( int nPartType )
```

**Native result:** `const char SHPAPI_CALL1 ( * )`.

**Call form `SHPPartTypeName`:** the extracted source declaration is unresolved; result: parenthesized declarator has no target

**Upstream usage excerpt:**

```c
for (int j = 0, iPart = 1; j < psShape->nVertices; j++)
{
    const char *pszPartType = "";

    if (j == 0 && psShape->nParts > 0)
        pszPartType = SHPPartTypeName(psShape->panPartType[0]);

    const char *pszPlus;
    if (iPart < psShape->nParts && psShape->panPartStart[iPart] == j)
    {
        pszPartType = SHPPartTypeName(psShape->panPartType[iPart]);
        iPart++;
        pszPlus = "+";
```

Provide SHP and DBF files. Pass the names, fields and coordinates as arguments. Example license — MIT.

**C implementation:** [shpopen.c:2828](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshpopen.c&lang=en#line-2828)

Source: [shapefil.h:320](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-320) · [LMX description: geospatial_shapelib.lmx:122](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgeospatial_shapelib.lmx&lang=en#line-122) · [shpdump.c:134](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fshapelib%2Fshpdump.c&lang=en#line-134)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [C source: shapefil.h:320 (shapelib: SHPPartTypeName)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-320) · [LMX description: geospatial_shapelib.lmx:122](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgeospatial_shapelib.lmx&lang=en#line-122)


<a id="method-capi_2fe98898c5771bee"></a>
## `SHPReadObject`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `hSHP` | `const: SHPHandle` | Opened Shapefile geometry dataset. † |
| `iShape` | `int` | Zero-based index of the geometry record to read. † |

```c
SHPObject SHPAPI_CALL1 ( * ) SHPReadObject ( const SHPHandle hSHP , int iShape )
```

**Native result:** `SHPObject SHPAPI_CALL1 ( * )`.

**Call form `SHPReadObject`:** the extracted source declaration is unresolved; result: parenthesized declarator has no target

**Upstream usage excerpt:**

```c
/* -------------------------------------------------------------------- */
int nInvalidCount = 0;

for (int i = 0; i < nEntities; i++)
{
    SHPObject *psShape = SHPReadObject(hSHP, i);
    if (SHPRewindObject(hSHP, psShape))
        nInvalidCount++;
    SHPWriteObject(hSHPOut, -1, psShape);
    SHPDestroyObject(psShape);
}

SHPClose(hSHP);
```

Provide SHP and DBF files. Pass the names, fields and coordinates as arguments. Example license — MIT.

**C implementation:** [shpopen.c:1963](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshpopen.c&lang=en#line-1963)

Source: [shapefil.h:299](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-299) · [LMX description: geospatial_shapelib.lmx:123](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgeospatial_shapelib.lmx&lang=en#line-123) · [shprewind.c:68](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fshapelib%2Fshprewind.c&lang=en#line-68)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [C source: shapefil.h:299 (shapelib: SHPReadObject)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-299) · [LMX description: geospatial_shapelib.lmx:123](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgeospatial_shapelib.lmx&lang=en#line-123)


<a id="method-capi_55725f896c611139"></a>
## `SHPRestoreSHX`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pszShapeFile` | `const: @char` | Filesystem base path of the shapefile geometry dataset. † |
| `pszAccess` | `const: @char` | File-access mode selecting reading or updating of the dataset. † |
| `psHooks` | `const: @SAHooks` | Custom file-I/O, numeric-conversion and diagnostic hooks used to access the dataset. † |

**LMX result type:** `int`.

```c
int SHPAPI_CALL SHPRestoreSHX ( const char * pszShapeFile , const char * pszAccess , const SAHooks * psHooks )
```

**Native result:** `int`.

**Call shape [`SHPRestoreSHX`](../geo.lm2#L5129):**

```lm2
geo\shapelib\SHPRestoreSHX(input_pszShapeFile input_pszAccess input_psHooks)
```

**C implementation:** [shpopen.c:653](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshpopen.c&lang=en#line-653)

Source: [shapefil.h:282](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-282) · [LMX adapter: geo.lm2:5119](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5119)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [C source: shapefil.h:282 (shapelib: SHPRestoreSHX)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-282) · [LMX adapter: geo.lm2:5119](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5119)


<a id="method-capi_25914c3275f012fe"></a>
## `SHPRewindObject`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `hSHP` | `const: SHPHandle` | Opened Shapefile geometry dataset. † |
| `psObject` | `@SHPObject` | Shapefile geometry object with vertices and part boundaries. † |

**LMX result type:** `int`.

```c
int SHPAPI_CALL SHPRewindObject ( const SHPHandle hSHP , SHPObject * psObject )
```

**Native result:** `int`.

**Upstream usage excerpt:**

```c
int nInvalidCount = 0;

for (int i = 0; i < nEntities; i++)
{
    SHPObject *psShape = SHPReadObject(hSHP, i);
    if (SHPRewindObject(hSHP, psShape))
        nInvalidCount++;
    SHPWriteObject(hSHPOut, -1, psShape);
    SHPDestroyObject(psShape);
}

SHPClose(hSHP);
SHPClose(hSHPOut);
```

Provide SHP and DBF files. Pass the names, fields and coordinates as arguments. Example license — MIT.

**Call shape [`SHPRewindObject`](../geo.lm2#L5055):**

```lm2
geo\shapelib\SHPRewindObject(input_hSHP input_psObject)
```

**C implementation:** [shpopen.c:2999](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshpopen.c&lang=en#line-2999)

Source: [shapefil.h:314](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-314) · [LMX adapter: geo.lm2:5048](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5048) · [shprewind.c:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fshapelib%2Fshprewind.c&lang=en#line-69)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [C source: shapefil.h:314 (shapelib: SHPRewindObject)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-314) · [LMX adapter: geo.lm2:5048](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5048)


<a id="method-capi_f0a5bf44ffab8850"></a>
## `SHPSearchDiskTree`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fp` | `@FILE` | C file stream used by the operation. † |
| `padfBoundsMin` | `@double` | Minimum coordinates of the query or root bounding box, one per dimension. † |
| `padfBoundsMax` | `@double` | Maximum coordinates of the query or root bounding box, one per dimension. † |
| `pnShapeCount` | `@int` | Receives the number of candidate shape identifiers returned by the spatial query. † |

```c
int SHPAPI_CALL1 ( * ) SHPSearchDiskTree ( FILE * fp , double * padfBoundsMin , double * padfBoundsMax , int * pnShapeCount )
```

**Native result:** `int SHPAPI_CALL1 ( * )`.

**Call form `SHPSearchDiskTree`:** the extracted source declaration is unresolved; result: parenthesized declarator has no target

**C implementation:** [shptree.c:889](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshptree.c&lang=en#line-889)

Source: [shapefil.h:378](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-378) · [LMX description: geospatial_shapelib.lmx:126](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgeospatial_shapelib.lmx&lang=en#line-126)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [C source: shapefil.h:378 (shapelib: SHPSearchDiskTree)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-378) · [LMX description: geospatial_shapelib.lmx:126](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgeospatial_shapelib.lmx&lang=en#line-126)


<a id="method-capi_1e152f7c09b5ebbe"></a>
## `SHPSearchDiskTreeEx`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `hDiskTree` | `const: SHPTreeDiskHandle` | Open disk-backed QIX spatial-index handle. † |
| `padfBoundsMin` | `@double` | Minimum coordinates of the query or root bounding box, one per dimension. † |
| `padfBoundsMax` | `@double` | Maximum coordinates of the query or root bounding box, one per dimension. † |
| `pnShapeCount` | `@int` | Receives the number of candidate shape identifiers returned by the spatial query. † |

```c
int SHPAPI_CALL1 ( * ) SHPSearchDiskTreeEx ( const SHPTreeDiskHandle hDiskTree , double * padfBoundsMin , double * padfBoundsMax , int * pnShapeCount )
```

**Native result:** `int SHPAPI_CALL1 ( * )`.

**Call form `SHPSearchDiskTreeEx`:** the extracted source declaration is unresolved; result: parenthesized declarator has no target

**C implementation:** [shptree.c:911](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshptree.c&lang=en#line-911)

Source: [shapefil.h:389](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-389) · [LMX description: geospatial_shapelib.lmx:127](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgeospatial_shapelib.lmx&lang=en#line-127)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [C source: shapefil.h:389 (shapelib: SHPSearchDiskTreeEx)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-389) · [LMX description: geospatial_shapelib.lmx:127](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgeospatial_shapelib.lmx&lang=en#line-127)


<a id="method-capi_a0282fee59cb9890"></a>
## `SHPSetFastModeReadObject`

type. It is illegal to free at hand any of the pointer members of the SHPObject structure

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `hSHP` | `SHPHandle` | Opened Shapefile geometry dataset. † |
| `bFastMode` | `int` | Nonzero enables reuse of an internal geometry object during reading. † |

```c
void SHPAPI_CALL SHPSetFastModeReadObject ( SHPHandle hSHP , int bFastMode )
```

**Native result:** `void`.

**Call shape [`SHPSetFastModeReadObject`](../geo.lm2#L4951):**

```lm2
geo\shapelib\SHPSetFastModeReadObject(input_hSHP input_bFastMode)
```

**C implementation:** [shpopen.c:942](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshpopen.c&lang=en#line-942)

Source: [shpopen.c:941](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshpopen.c&lang=en#line-941) · [shapefil.h:289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-289) · [LMX adapter: geo.lm2:4944](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4944) · [shapefil.h:290](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-290) · [LMX adapter: geo.lm2:4944](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4944)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [C source: shapefil.h:290 (shapelib: SHPSetFastModeReadObject)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-290) · [LMX adapter: geo.lm2:4944](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4944)


<a id="method-capi_5f7510919ab37825"></a>
## `SHPTreeAddShapeId`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `hTree` | `@SHPTree` | In-memory spatial tree retaining bounding boxes and shape identifiers. † |
| `psObject` | `@SHPObject` | Shapefile geometry object with vertices and part boundaries. † |

**LMX result type:** `int`.

```c
int SHPAPI_CALL SHPTreeAddShapeId ( SHPTree * hTree , SHPObject * psObject )
```

**Native result:** `int`.

**Call shape [`SHPTreeAddShapeId`](../geo.lm2#L5255):**

```lm2
geo\shapelib\SHPTreeAddShapeId(input_hTree input_psObject)
```

**C implementation:** [shptree.c:488](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshptree.c&lang=en#line-488)

Source: [shapefil.h:367](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-367) · [LMX adapter: geo.lm2:5248](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5248)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [C source: shapefil.h:367 (shapelib: SHPTreeAddShapeId)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-367) · [LMX adapter: geo.lm2:5248](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5248)


<a id="method-capi_d3c56df7173035f8"></a>
## `SHPTreeFindLikelyShapes`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `hTree` | `const: @SHPTree` | In-memory spatial tree retaining bounding boxes and shape identifiers. † |
| `padfBoundsMin` | `@double` | Minimum coordinates of the query or root bounding box, one per dimension. † |
| `padfBoundsMax` | `@double` | Maximum coordinates of the query or root bounding box, one per dimension. † |
| `arg4` | `@int` | Receives the number of candidate shape identifiers returned by the spatial query. † |

```c
int SHPAPI_CALL1 ( * ) SHPTreeFindLikelyShapes ( const SHPTree * hTree , double * padfBoundsMin , double * padfBoundsMax , int * )
```

**Native result:** `int SHPAPI_CALL1 ( * )`.

**Call form `SHPTreeFindLikelyShapes`:** the extracted source declaration is unresolved; result: parenthesized declarator has no target

**C implementation:** [shptree.c:570](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshptree.c&lang=en#line-570)

Source: [shapefil.h:372](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-372) · [LMX description: geospatial_shapelib.lmx:130](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgeospatial_shapelib.lmx&lang=en#line-130) · [shptree.c:570](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshptree.c&lang=en#line-570)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [C source: shapefil.h:372 (shapelib: SHPTreeFindLikelyShapes)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-372) · [LMX description: geospatial_shapelib.lmx:130](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgeospatial_shapelib.lmx&lang=en#line-130)


<a id="method-capi_85395151d9e10ae6"></a>
## `SHPTreeTrimExtraNodes`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `hTree` | `@SHPTree` | In-memory spatial tree retaining bounding boxes and shape identifiers. † |

```c
void SHPAPI_CALL SHPTreeTrimExtraNodes ( SHPTree * hTree )
```

**Native result:** `void`.

**Call shape [`SHPTreeTrimExtraNodes`](../geo.lm2#L5297):**

```lm2
geo\shapelib\SHPTreeTrimExtraNodes(input_hTree)
```

**C implementation:** [shptree.c:659](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshptree.c&lang=en#line-659)

Source: [shapefil.h:369](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-369) · [LMX adapter: geo.lm2:5288](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5288)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [C source: shapefil.h:369 (shapelib: SHPTreeTrimExtraNodes)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-369) · [LMX adapter: geo.lm2:5288](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5288)


<a id="method-capi_613f2e10d654faa4"></a>
## `SHPTypeName`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `nSHPType` | `int` | Geometry type code, such as point, polyline, polygon or multipatch. † |

```c
const char SHPAPI_CALL1 ( * ) SHPTypeName ( int nSHPType )
```

**Native result:** `const char SHPAPI_CALL1 ( * )`.

**Call form `SHPTypeName`:** the extracted source declaration is unresolved; result: parenthesized declarator has no target

**Upstream usage excerpt:**

```c
int nShapeType;
double adfMinBound[4];
double adfMaxBound[4];
SHPGetInfo(hSHP, &nEntities, &nShapeType, adfMinBound, adfMaxBound);

printf("Shapefile Type: %s   # of Shapes: %d\n\n", SHPTypeName(nShapeType),
       nEntities);

printf("File Bounds: (%.*g,%.*g,%.*g,%.*g)\n"
       "         to  (%.*g,%.*g,%.*g,%.*g)\n",
       nPrecision, adfMinBound[0], nPrecision, adfMinBound[1], nPrecision,
       adfMinBound[2], nPrecision, adfMinBound[3], nPrecision,
       adfMaxBound[0], nPrecision, adfMaxBound[1], nPrecision,
```

Provide SHP and DBF files. Pass the names, fields and coordinates as arguments. Example license — MIT.

**C implementation:** [shpopen.c:2773](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshpopen.c&lang=en#line-2773)

Source: [shapefil.h:319](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-319) · [LMX description: geospatial_shapelib.lmx:132](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgeospatial_shapelib.lmx&lang=en#line-132) · [shpdump.c:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fshapelib%2Fshpdump.c&lang=en#line-76)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [C source: shapefil.h:319 (shapelib: SHPTypeName)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-319) · [LMX description: geospatial_shapelib.lmx:132](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgeospatial_shapelib.lmx&lang=en#line-132)


<a id="method-capi_6f7d8482a9651d68"></a>
## `SHPWriteHeader`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `hSHP` | `SHPHandle` | Opened Shapefile geometry dataset. † |

```c
void SHPAPI_CALL SHPWriteHeader ( SHPHandle hSHP )
```

**Native result:** `void`.

**Call shape [`SHPWriteHeader`](../geo.lm2#L4566):**

```lm2
geo\shapelib\SHPWriteHeader(input_hSHP)
```

**C implementation:** [shpopen.c:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshpopen.c&lang=en#line-62)

Source: [shapefil.h:317](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-317) · [LMX adapter: geo.lm2:4557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4557)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [C source: shapefil.h:317 (shapelib: SHPWriteHeader)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-317) · [LMX adapter: geo.lm2:4557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4557)


<a id="method-capi_230f57fb958e9660"></a>
## `SHPWriteObject`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `hSHP` | `SHPHandle` | Opened Shapefile geometry dataset. † |
| `iShape` | `int` | Geometry record index to replace, or -1 to append a new record. † |
| `psObject` | `const: @SHPObject` | Shapefile geometry object with vertices and part boundaries. † |

**LMX result type:** `int`.

```c
int SHPAPI_CALL SHPWriteObject ( SHPHandle hSHP , int iShape , const SHPObject * psObject )
```

**Native result:** `int`.

**Upstream usage excerpt:**

```c
for (int i = 0; i < nEntities; i++)
{
    SHPObject *psShape = SHPReadObject(hSHP, i);
    if (SHPRewindObject(hSHP, psShape))
        nInvalidCount++;
    SHPWriteObject(hSHPOut, -1, psShape);
    SHPDestroyObject(psShape);
}

SHPClose(hSHP);
SHPClose(hSHPOut);

printf("%d objects rewound.\n", nInvalidCount);
```

Provide SHP and DBF files. Pass the names, fields and coordinates as arguments. Example license — MIT.

**Call shape [`SHPWriteObject`](../geo.lm2#L4965):**

```lm2
geo\shapelib\SHPWriteObject(input_hSHP input_iShape input_psObject)
```

**C implementation:** [shpopen.c:1390](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshpopen.c&lang=en#line-1390)

Source: [shapefil.h:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-300) · [LMX adapter: geo.lm2:4956](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4956) · [shprewind.c:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fshapelib%2Fshprewind.c&lang=en#line-71)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [C source: shapefil.h:300 (shapelib: SHPWriteObject)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-300) · [LMX adapter: geo.lm2:4956](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4956)


<a id="method-capi_4f9b22497cf685ed"></a>
## `SHPWriteTree`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `hTree` | `@SHPTree` | In-memory spatial tree retaining bounding boxes and shape identifiers. † |
| `pszFilename` | `const: @char` | Destination path for the serialized spatial tree. † |

**LMX result type:** `int`.

```c
int SHPAPI_CALL SHPWriteTree ( SHPTree * hTree , const char * pszFilename )
```

**Native result:** `int`.

**Call shape [`SHPWriteTree`](../geo.lm2#L5228):**

```lm2
geo\shapelib\SHPWriteTree(input_hTree input_pszFilename)
```

**C implementation:** [shptree.c:1042](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshptree.c&lang=en#line-1042)

Source: [shapefil.h:365](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-365) · [LMX adapter: geo.lm2:5221](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5221)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [C source: shapefil.h:365 (shapelib: SHPWriteTree)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-365) · [LMX adapter: geo.lm2:5221](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5221)


<a id="method-capi_82676b43bf6f6f65"></a>
## `SHPWriteTreeLL`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `hTree` | `@SHPTree` | In-memory spatial tree retaining bounding boxes and shape identifiers. † |
| `pszFilename` | `const: @char` | Destination path for the serialized spatial tree. † |
| `psHooks` | `const: @SAHooks` | Custom file-I/O, numeric-conversion and diagnostic hooks used to access the dataset. † |

**LMX result type:** `int`.

```c
int SHPAPI_CALL SHPWriteTreeLL ( SHPTree * hTree , const char * pszFilename , const SAHooks * psHooks )
```

**Native result:** `int`.

**Call shape [`SHPWriteTreeLL`](../geo.lm2#L5243):**

```lm2
geo\shapelib\SHPWriteTreeLL(input_hTree input_pszFilename input_psHooks)
```

**C implementation:** [shptree.c:1055](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshptree.c&lang=en#line-1055)

Source: [shapefil.h:393](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-393) · [LMX adapter: geo.lm2:5233](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5233)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [C source: shapefil.h:393 (shapelib: SHPWriteTreeLL)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-393) · [LMX adapter: geo.lm2:5233](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5233)
