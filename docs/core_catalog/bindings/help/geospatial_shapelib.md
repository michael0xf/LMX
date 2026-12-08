# geospatial:shapelib — method reference

Pinned source version: `1.6.3`. License: MIT.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a reviewed interpretation from the argument name, type and function context; supporting sources appear with the function.

<a id="method-capi_e62ed04d199d72a8"></a>
## `DBFAddField`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `hDBF` | `DBFHandle` | Opened DBF attribute table. † |
| `pszFieldName` | `const_char_ptr` | Database-field name to create or look up. † |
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

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: Имена и поля/координаты задаются аргументами; SHP/DBF fixtures не включены.

**Call shape [`DBFAddField`](../geo.lm2#L4741):**

```lm2
geo\shapelib\DBFAddField(input_hDBF input_pszFieldName input_eType input_nWidth input_nDecimals)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [dbfopen.c:786](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=en#line-786)

Source: [shapefil.h:505](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L505) · [dbfcreate.c:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/shapelib/dbfcreate.c#L48)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [Repository: shapelib: DBFAddField](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L505)


<a id="method-capi_6311a53e49a54560"></a>
## `DBFAddNativeFieldType`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `hDBF` | `DBFHandle` | Opened DBF attribute table. † |
| `pszFieldName` | `const_char_ptr` | Database-field name to create or look up. † |
| `chType` | `char` | Native one-character DBF field-type code. † |
| `nWidth` | `int` | Field width in bytes in each fixed-width DBF record. † |
| `nDecimals` | `int` | Number of decimal fractional digits declared for the numeric field. † |

**LMX result type:** `int`.

```c
int SHPAPI_CALL DBFAddNativeFieldType ( DBFHandle hDBF , const char * pszFieldName , char chType , int nWidth , int nDecimals )
```

**Native result:** `int`.

**Call shape [`DBFAddNativeFieldType`](../geo.lm2#L4759):**

```lm2
geo\shapelib\DBFAddNativeFieldType(input_hDBF input_pszFieldName input_chType input_nWidth input_nDecimals)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [dbfopen.c:831](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=en#line-831)

Source: [shapefil.h:508](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L508)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [Repository: shapelib: DBFAddNativeFieldType](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L508)


<a id="method-capi_f2143ce33fd2ba06"></a>
## `DBFAlterFieldDefn`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `psDBF` | `DBFHandle` | Opened DBF attribute table. † |
| `iField` | `int` | Zero-based index of the database column. † |
| `pszFieldName` | `const_char_ptr` | Database-field name to create or look up. † |
| `chType` | `char` | Native one-character DBF field-type code. † |
| `nWidth` | `int` | Field width in bytes in each fixed-width DBF record. † |
| `nDecimals` | `int` | Number of decimal fractional digits declared for the numeric field. † |

**LMX result type:** `int`.

```c
int SHPAPI_CALL DBFAlterFieldDefn ( DBFHandle psDBF , int iField , const char * pszFieldName , char chType , int nWidth , int nDecimals )
```

**Native result:** `int`.

**Call shape [`DBFAlterFieldDefn`](../geo.lm2#L4813):**

```lm2
geo\shapelib\DBFAlterFieldDefn(input_psDBF input_iField input_pszFieldName input_chType input_nWidth input_nDecimals)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [dbfopen.c:2191](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=en#line-2191)

Source: [shapefil.h:516](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L516)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [Repository: shapelib: DBFAlterFieldDefn](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L516)


<a id="method-capi_118b2ecd01496d0c"></a>
## `DBFCloneEmpty`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `psDBF` | `const_DBFHandle` | Opened DBF attribute table. † |
| `pszFilename` | `const_char_ptr` | Filesystem path of the DBF attribute file to open or create. † |

**LMX result type:** `DBFHandle`.

```c
DBFHandle SHPAPI_CALL DBFCloneEmpty ( const DBFHandle psDBF , const char * pszFilename )
```

**Native result:** `DBFHandle`.

**Call shape [`DBFCloneEmpty`](../geo.lm2#L5046):**

```lm2
geo\shapelib\DBFCloneEmpty(input_psDBF input_pszFilename)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [dbfopen.c:1747](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=en#line-1747)

Source: [shapefil.h:566](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L566)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [Repository: shapelib: DBFCloneEmpty](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L566)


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

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: Имена и поля/координаты задаются аргументами; SHP/DBF fixtures не включены.

**Call shape [`DBFClose`](../geo.lm2#L4476):**

```lm2
geo\shapelib\DBFClose(input_hDBF)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [dbfopen.c:594](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=en#line-594)

Source: [shapefil.h:569](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L569) · [dbfadd.c:41](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/shapelib/dbfadd.c#L41)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [Repository: shapelib: DBFClose](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L569)


<a id="method-capi_43432f4ea6b843f3"></a>
## `DBFCreate`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pszDBFFile` | `const_char_ptr` | Filesystem path of the DBF attribute file to open or create. † |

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

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: Имена и поля/координаты задаются аргументами; SHP/DBF fixtures не включены.

**Call shape [`DBFCreate`](../geo.lm2#L4711):**

```lm2
geo\shapelib\DBFCreate(input_pszDBFFile)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [dbfopen.c:643](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=en#line-643)

Source: [shapefil.h:496](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L496) · [dbfcreate.c:33](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/shapelib/dbfcreate.c#L33)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [Repository: shapelib: DBFCreate](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L496)


<a id="method-capi_1f800c34a0e6a274"></a>
## `DBFCreateEx`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pszDBFFile` | `const_char_ptr` | Filesystem path of the DBF attribute file to open or create. † |
| `pszCodePage` | `const_char_ptr` | Code-page identifier specifying the text encoding of DBF fields. † |

**LMX result type:** `DBFHandle`.

```c
DBFHandle SHPAPI_CALL DBFCreateEx ( const char * pszDBFFile , const char * pszCodePage )
```

**Native result:** `DBFHandle`.

**Call shape [`DBFCreateEx`](../geo.lm2#L4702):**

```lm2
geo\shapelib\DBFCreateEx(input_pszDBFFile input_pszCodePage)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [dbfopen.c:654](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=en#line-654)

Source: [shapefil.h:497](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L497)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [Repository: shapelib: DBFCreateEx](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L497)


<a id="method-capi_bbbc9d39eeb277e8"></a>
## `DBFCreateLL`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pszDBFFile` | `const_char_ptr` | Filesystem path of the DBF attribute file to open or create. † |
| `pszCodePage` | `const_char_ptr` | Code-page identifier specifying the text encoding of DBF fields. † |
| `psHooks` | `@const_SAHooks` | Custom file-I/O, numeric-conversion and diagnostic hooks used to access the dataset. † |

**LMX result type:** `DBFHandle`.

```c
DBFHandle SHPAPI_CALL DBFCreateLL ( const char * pszDBFFile , const char * pszCodePage , const SAHooks * psHooks )
```

**Native result:** `DBFHandle`.

**Call shape [`DBFCreateLL`](../geo.lm2#L5157):**

```lm2
geo\shapelib\DBFCreateLL(input_pszDBFFile input_pszCodePage input_psHooks)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [dbfopen.c:670](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=en#line-670)

Source: [shapefil.h:499](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L499)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [Repository: shapelib: DBFCreateLL](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L499)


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

**Call shape [`DBFDeleteField`](../geo.lm2#L4783):**

```lm2
geo\shapelib\DBFDeleteField(input_hDBF input_iField)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [dbfopen.c:1917](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=en#line-1917)

Source: [shapefil.h:512](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L512)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [Repository: shapelib: DBFDeleteField](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L512)


<a id="method-capi_9ad92e988e9cfd97"></a>
## `DBFGetCodePage`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `psDBF` | `const_DBFHandle` | Opened DBF attribute table. † |

```c
const char SHPAPI_CALL1 ( * ) DBFGetCodePage ( const DBFHandle psDBF )
```

**Native result:** `const char SHPAPI_CALL1 ( * )`.

**Call form `DBFGetCodePage`:** the extracted source declaration is unresolved; result: parenthesized declarator has no target

**C implementation:** [dbfopen.c:1904](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=en#line-1904)

Source: [shapefil.h:573](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L573)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [Repository: shapelib: DBFGetCodePage](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L573)


<a id="method-capi_cf7b23ed3f7790a9"></a>
## `DBFGetFieldCount`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `psDBF` | `const_DBFHandle` | Opened DBF attribute table. † |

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

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: Имена и поля/координаты задаются аргументами; SHP/DBF fixtures не включены.

**Call shape [`DBFGetFieldCount`](../geo.lm2#L4603):**

```lm2
geo\shapelib\DBFGetFieldCount(input_psDBF)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [dbfopen.c:1304](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=en#line-1304)

Source: [shapefil.h:503](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L503) · [dbfadd.c:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/shapelib/dbfadd.c#L37)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [Repository: shapelib: DBFGetFieldCount](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L503)


<a id="method-capi_d524bfcb5be7ea8c"></a>
## `DBFGetFieldIndex`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `psDBF` | `const_DBFHandle` | Opened DBF attribute table. † |
| `pszFieldName` | `const_char_ptr` | Database-field name to create or look up. † |

**LMX result type:** `int`.

```c
int SHPAPI_CALL DBFGetFieldIndex ( const DBFHandle psDBF , const char * pszFieldName )
```

**Native result:** `int`.

**Call shape [`DBFGetFieldIndex`](../geo.lm2#L5035):**

```lm2
geo\shapelib\DBFGetFieldIndex(input_psDBF input_pszFieldName)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [dbfopen.c:1824](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=en#line-1824)

Source: [shapefil.h:524](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L524)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [Repository: shapelib: DBFGetFieldIndex](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L524)


<a id="method-capi_dd4e9e59dd08320b"></a>
## `DBFGetFieldInfo`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `psDBF` | `const_DBFHandle` | Opened DBF attribute table. † |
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

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: Имена и поля/координаты задаются аргументами; SHP/DBF fixtures не включены.

**Call shape [`DBFGetFieldInfo`](../geo.lm2#L5101):**

```lm2
geo\shapelib\DBFGetFieldInfo(input_psDBF input_iField input_pszFieldName input_pnWidth input_pnDecimals)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [dbfopen.c:1328](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=en#line-1328)

Source: [shapefil.h:520](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L520) · [dbfadd.c:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/shapelib/dbfadd.c#L55)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [Repository: shapelib: DBFGetFieldInfo](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L520)


<a id="method-capi_7dd94e292b6d6e8d"></a>
## `DBFGetNativeFieldType`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `hDBF` | `const_DBFHandle` | Opened DBF attribute table. † |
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

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: Имена и поля/координаты задаются аргументами; SHP/DBF fixtures не включены.

**Call shape [`DBFGetNativeFieldType`](../geo.lm2#L5058):**

```lm2
geo\shapelib\DBFGetNativeFieldType(input_hDBF input_iField)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [dbfopen.c:1808](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=en#line-1808)

Source: [shapefil.h:571](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L571) · [dbfdump.c:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/shapelib/dbfdump.c#L87)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [Repository: shapelib: DBFGetNativeFieldType](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L571)


<a id="method-capi_f8c7fffdff3fb2f1"></a>
## `DBFGetRecordCount`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `psDBF` | `const_DBFHandle` | Opened DBF attribute table. † |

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

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: Имена и поля/координаты задаются аргументами; SHP/DBF fixtures не включены.

**Call shape [`DBFGetRecordCount`](../geo.lm2#L4608):**

```lm2
geo\shapelib\DBFGetRecordCount(input_psDBF)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [dbfopen.c:1315](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=en#line-1315)

Source: [shapefil.h:504](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L504) · [dbfadd.c:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/shapelib/dbfadd.c#L45)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [Repository: shapelib: DBFGetRecordCount](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L504)


<a id="method-capi_1cd9ebcaca83029b"></a>
## `DBFIsAttributeNULL`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `hDBF` | `const_DBFHandle` | Opened DBF attribute table. † |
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

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: Имена и поля/координаты задаются аргументами; SHP/DBF fixtures не включены.

**Call shape [`DBFIsAttributeNULL`](../geo.lm2#L5083):**

```lm2
geo\shapelib\DBFIsAttributeNULL(input_hDBF input_iShape input_iField)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [dbfopen.c:1286](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=en#line-1286)

Source: [shapefil.h:537](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L537) · [dbfdump.c:160](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/shapelib/dbfdump.c#L160)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [Repository: shapelib: DBFIsAttributeNULL](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L537)


<a id="method-capi_19f0b0ac9cd76dc8"></a>
## `DBFIsRecordDeleted`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `psDBF` | `const_DBFHandle` | Opened DBF attribute table. † |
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

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: Имена и поля/координаты задаются аргументами; SHP/DBF fixtures не включены.

**Call shape [`DBFIsRecordDeleted`](../geo.lm2#L5069):**

```lm2
geo\shapelib\DBFIsRecordDeleted(input_psDBF input_iShape)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [dbfopen.c:1845](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=en#line-1845)

Source: [shapefil.h:562](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L562) · [dbfdump.c:230](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/shapelib/dbfdump.c#L230)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [Repository: shapelib: DBFIsRecordDeleted](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L562)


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

**Call shape [`DBFMarkRecordDeleted`](../geo.lm2#L4887):**

```lm2
geo\shapelib\DBFMarkRecordDeleted(input_psDBF input_iShape input_bIsDeleted)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [dbfopen.c:1869](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=en#line-1869)

Source: [shapefil.h:563](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L563)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [Repository: shapelib: DBFMarkRecordDeleted](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L563)


<a id="method-capi_5bac70c4629dca64"></a>
## `DBFOpen`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pszDBFFile` | `const_char_ptr` | Filesystem path of the DBF attribute file to open or create. † |
| `pszAccess` | `const_char_ptr` | File-access mode selecting reading or updating of the dataset. † |

**LMX result type:** `DBFHandle`.

```c
DBFHandle SHPAPI_CALL DBFOpen ( const char * pszDBFFile , const char * pszAccess )
```

Normally only 254 characters should be used. We tolerate 255 historically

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

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: Имена и поля/координаты задаются аргументами; SHP/DBF fixtures не включены.

**Call shape [`DBFOpen`](../geo.lm2#L4691):**

```lm2
geo\shapelib\DBFOpen(input_pszDBFFile input_pszAccess)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [dbfopen.c:304](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=en#line-304)

Source: [shapefil.h:488](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L488) · [shapefil.h:491](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L491) · [dbfadd.c:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/shapelib/dbfadd.c#L29)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [Repository: shapelib: DBFOpen](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L491)


<a id="method-capi_ed7a8a5e03b1f371"></a>
## `DBFOpenLL`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pszDBFFile` | `const_char_ptr` | Filesystem path of the DBF attribute file to open or create. † |
| `pszAccess` | `const_char_ptr` | File-access mode selecting reading or updating of the dataset. † |
| `psHooks` | `@const_SAHooks` | Custom file-I/O, numeric-conversion and diagnostic hooks used to access the dataset. † |

**LMX result type:** `DBFHandle`.

```c
DBFHandle SHPAPI_CALL DBFOpenLL ( const char * pszDBFFile , const char * pszAccess , const SAHooks * psHooks )
```

**Native result:** `DBFHandle`.

**Call shape [`DBFOpenLL`](../geo.lm2#L5144):**

```lm2
geo\shapelib\DBFOpenLL(input_pszDBFFile input_pszAccess input_psHooks)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [dbfopen.c:337](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=en#line-337)

Source: [shapefil.h:493](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L493)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [Repository: shapelib: DBFOpenLL](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L493)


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

**Call shape [`DBFReadDateAttribute`](../geo.lm2#L4841):**

```lm2
geo\shapelib\DBFReadDateAttribute(input_hDBF input_iShape input_iField)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [dbfopen.c:1195](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=en#line-1195)

Source: [shapefil.h:535](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L535)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [Repository: shapelib: DBFReadDateAttribute](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L535)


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

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: Имена и поля/координаты задаются аргументами; SHP/DBF fixtures не включены.

**Call shape [`DBFReadDoubleAttribute`](../geo.lm2#L4854):**

```lm2
geo\shapelib\DBFReadDoubleAttribute(input_hDBF input_iShape input_iField)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [dbfopen.c:1151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=en#line-1151)

Source: [shapefil.h:529](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L529) · [dbfdump.c:189](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/shapelib/dbfdump.c#L189)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [Repository: shapelib: DBFReadDoubleAttribute](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L529)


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

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: Имена и поля/координаты задаются аргументами; SHP/DBF fixtures не включены.

**Call shape [`DBFReadIntegerAttribute`](../geo.lm2#L4867):**

```lm2
geo\shapelib\DBFReadIntegerAttribute(input_hDBF input_iShape input_iField)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [dbfopen.c:1133](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=en#line-1133)

Source: [shapefil.h:527](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L527) · [dbfdump.c:183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/shapelib/dbfdump.c#L183)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [Repository: shapelib: DBFReadIntegerAttribute](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L527)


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

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: Имена и поля/координаты задаются аргументами; SHP/DBF fixtures не включены.

**C implementation:** [dbfopen.c:1183](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=en#line-1183)

Source: [shapefil.h:534](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L534) · [dbfdump.c:195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/shapelib/dbfdump.c#L195)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [Repository: shapelib: DBFReadLogicalAttribute](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L534)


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

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: Имена и поля/координаты задаются аргументами; SHP/DBF fixtures не включены.

**C implementation:** [dbfopen.c:1170](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=en#line-1170)

Source: [shapefil.h:532](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L532) · [dbfdump.c:177](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/shapelib/dbfdump.c#L177)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [Repository: shapelib: DBFReadStringAttribute](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L532)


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

Source: [shapefil.h:558](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L558)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [Repository: shapelib: DBFReadTuple](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L558)


<a id="method-capi_0abc0284029bac60"></a>
## `DBFReorderFields`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `psDBF` | `DBFHandle` | Opened DBF attribute table. † |
| `panMap` | `const_int_ptr` | New-position array containing the old field index to place at each position. † |

**LMX result type:** `int`.

```c
int SHPAPI_CALL DBFReorderFields ( DBFHandle psDBF , const int * panMap )
```

**Native result:** `int`.

**Call shape [`DBFReorderFields`](../geo.lm2#L4771):**

```lm2
geo\shapelib\DBFReorderFields(input_psDBF input_panMap)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [dbfopen.c:2045](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=en#line-2045)

Source: [shapefil.h:514](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L514)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [Repository: shapelib: DBFReorderFields](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L514)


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

**Call shape [`DBFSetLastModifiedDate`](../geo.lm2#L4981):**

```lm2
geo\shapelib\DBFSetLastModifiedDate(input_psDBF input_nYYSince1900 input_nMM input_nDD)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [dbfopen.c:290](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=en#line-290)

Source: [shapefil.h:575](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L575)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [Repository: shapelib: DBFSetLastModifiedDate](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L575)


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

**Call shape [`DBFSetWriteEndOfFileChar`](../geo.lm2#L4793):**

```lm2
geo\shapelib\DBFSetWriteEndOfFileChar(input_psDBF input_bWriteFlag)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [dbfopen.c:2464](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=en#line-2464)

Source: [shapefil.h:578](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L578)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [Repository: shapelib: DBFSetWriteEndOfFileChar](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L578)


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

**Call shape [`DBFUpdateHeader`](../geo.lm2#L4481):**

```lm2
geo\shapelib\DBFUpdateHeader(input_hDBF)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [dbfopen.c:256](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=en#line-256)

Source: [shapefil.h:570](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L570)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [Repository: shapelib: DBFUpdateHeader](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L570)


<a id="method-capi_5972e37d939055b3"></a>
## `DBFWriteAttributeDirectly`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `psDBF` | `DBFHandle` | Opened DBF attribute table. † |
| `hEntity` | `int` | Zero-based row or shape-record index in the attribute table. † |
| `iField` | `int` | Zero-based index of the database column. † |
| `pValue` | `const_void_ptr` | Already formatted field bytes copied directly into the fixed-width record. † |

**LMX result type:** `int`.

```c
int SHPAPI_CALL DBFWriteAttributeDirectly ( DBFHandle psDBF , int hEntity , int iField , const void * pValue )
```

**Native result:** `int`.

**Call shape [`DBFWriteAttributeDirectly`](../geo.lm2#L4935):**

```lm2
geo\shapelib\DBFWriteAttributeDirectly(input_psDBF input_hEntity input_iField input_pValue)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [dbfopen.c:1516](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=en#line-1516)

Source: [shapefil.h:556](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L556)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [Repository: shapelib: DBFWriteAttributeDirectly](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L556)


<a id="method-capi_b580c8c6eb4a9194"></a>
## `DBFWriteDateAttribute`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `hDBF` | `DBFHandle` | Opened DBF attribute table. † |
| `iShape` | `int` | Zero-based row or shape-record index in the attribute table. † |
| `iField` | `int` | Zero-based index of the database column. † |
| `dateFieldValue` | `@const_SHPDate` | Date components to encode into the selected DBF field. † |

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

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: Имена и поля/координаты задаются аргументами; SHP/DBF fixtures не включены.

**Call shape [`DBFWriteDateAttribute`](../geo.lm2#L4997):**

```lm2
geo\shapelib\DBFWriteDateAttribute(input_hDBF input_iShape input_iField input_dateFieldValue)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [dbfopen.c:1653](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=en#line-1653)

Source: [shapefil.h:553](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L553) · [dbfadd.c:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/shapelib/dbfadd.c#L62)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [Repository: shapelib: DBFWriteDateAttribute](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L553)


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

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: Имена и поля/координаты задаются аргументами; SHP/DBF fixtures не включены.

**Call shape [`DBFWriteDoubleAttribute`](../geo.lm2#L4951):**

```lm2
geo\shapelib\DBFWriteDoubleAttribute(input_hDBF input_iShape input_iField input_dFieldValue)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [dbfopen.c:1586](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=en#line-1586)

Source: [shapefil.h:542](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L542) · [dbfadd.c:74](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/shapelib/dbfadd.c#L74)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [Repository: shapelib: DBFWriteDoubleAttribute](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L542)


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

**Call shape [`DBFWriteIntegerAttribute`](../geo.lm2#L4967):**

```lm2
geo\shapelib\DBFWriteIntegerAttribute(input_hDBF input_iShape input_iField input_nFieldValue)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [dbfopen.c:1599](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=en#line-1599)

Source: [shapefil.h:540](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L540)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [Repository: shapelib: DBFWriteIntegerAttribute](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L540)


<a id="method-capi_a1fb3a21a8baaaf0"></a>
## `DBFWriteLogicalAttribute`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `hDBF` | `DBFHandle` | Opened DBF attribute table. † |
| `iShape` | `int` | Zero-based row or shape-record index in the attribute table. † |
| `iField` | `int` | Zero-based index of the database column. † |
| `lFieldValue` | `const_char` | DBF logical-value character written to the selected field. † |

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

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: Имена и поля/координаты задаются аргументами; SHP/DBF fixtures не включены.

**Call shape [`DBFWriteLogicalAttribute`](../geo.lm2#L4903):**

```lm2
geo\shapelib\DBFWriteLogicalAttribute(input_hDBF input_iShape input_iField input_lFieldValue)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [dbfopen.c:1639](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=en#line-1639)

Source: [shapefil.h:550](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L550) · [dbfadd.c:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/shapelib/dbfadd.c#L69)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [Repository: shapelib: DBFWriteLogicalAttribute](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L550)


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

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: Имена и поля/координаты задаются аргументами; SHP/DBF fixtures не включены.

**Call shape [`DBFWriteNULLAttribute`](../geo.lm2#L4874):**

```lm2
geo\shapelib\DBFWriteNULLAttribute(input_hDBF input_iShape input_iField)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [dbfopen.c:1628](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=en#line-1628)

Source: [shapefil.h:547](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L547) · [dbfadd.c:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/shapelib/dbfadd.c#L54)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [Repository: shapelib: DBFWriteNULLAttribute](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L547)


<a id="method-capi_3a6e4069fc0c46fe"></a>
## `DBFWriteStringAttribute`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `hDBF` | `DBFHandle` | Opened DBF attribute table. † |
| `iShape` | `int` | Zero-based row or shape-record index in the attribute table. † |
| `iField` | `int` | Zero-based index of the database column. † |
| `pszFieldValue` | `const_char_ptr` | Text value written to the selected database field. † |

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

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: Имена и поля/координаты задаются аргументами; SHP/DBF fixtures не включены.

**Call shape [`DBFWriteStringAttribute`](../geo.lm2#L4919):**

```lm2
geo\shapelib\DBFWriteStringAttribute(input_hDBF input_iShape input_iField input_pszFieldValue)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [dbfopen.c:1614](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=en#line-1614)

Source: [shapefil.h:544](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L544) · [dbfadd.c:56](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/shapelib/dbfadd.c#L56)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [Repository: shapelib: DBFWriteStringAttribute](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L544)


<a id="method-capi_5b96a251d6b58187"></a>
## `DBFWriteTuple`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `psDBF` | `DBFHandle` | Opened DBF attribute table. † |
| `hEntity` | `int` | Zero-based row or shape-record index in the attribute table. † |
| `pRawTuple` | `const_void_ptr` | Complete raw fixed-width DBF record bytes to write. † |

**LMX result type:** `int`.

```c
int SHPAPI_CALL DBFWriteTuple ( DBFHandle psDBF , int hEntity , const void * pRawTuple )
```

**Native result:** `int`.

**Call shape [`DBFWriteTuple`](../geo.lm2#L4827):**

```lm2
geo\shapelib\DBFWriteTuple(input_psDBF input_hEntity input_pRawTuple)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [dbfopen.c:1677](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=en#line-1677)

Source: [shapefil.h:559](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L559)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [Repository: shapelib: DBFWriteTuple](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L559)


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

**Call shape [`SASetupDefaultHooks`](../geo.lm2#L5313):**

```lm2
geo\shapelib\SASetupDefaultHooks(input_psHooks)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [safileio.c:91](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fsafileio.c&lang=en#line-91)

Source: [shapefil.h:154](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L154)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [Repository: shapelib: SASetupDefaultHooks](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L154)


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

**Call shape [`SASetupUtf8Hooks`](../geo.lm2#L5318):**

```lm2
geo\shapelib\SASetupUtf8Hooks(input_psHooks)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [safileio.c:172](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fsafileio.c&lang=en#line-172)

Source: [shapefil.h:156](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L156)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [Repository: shapelib: SASetupUtf8Hooks](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L156)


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

**Call shape [`SBNCloseDiskTree`](../geo.lm2#L4510):**

```lm2
geo\shapelib\SBNCloseDiskTree(input_hSBN)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sbnsearch.c:498](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fsbnsearch.c&lang=en#line-498)

Source: [shapefil.h:405](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L405)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [Repository: shapelib: SBNCloseDiskTree](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L405)


<a id="method-capi_04ea363aa761df7f"></a>
## `SBNOpenDiskTree`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pszSBNFilename` | `const_char_ptr` | Filesystem path of the SBN spatial-index file. † |
| `psHooks` | `@const_SAHooks` | Custom file-I/O, numeric-conversion and diagnostic hooks used to access the dataset. † |

**LMX result type:** `SBNSearchHandle`.

```c
SBNSearchHandle SHPAPI_CALL SBNOpenDiskTree ( const char * pszSBNFilename , const SAHooks * psHooks )
```

**Native result:** `SBNSearchHandle`.

**Call shape [`SBNOpenDiskTree`](../geo.lm2#L5248):**

```lm2
geo\shapelib\SBNOpenDiskTree(input_pszSBNFilename input_psHooks)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sbnsearch.c:123](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fsbnsearch.c&lang=en#line-123)

Source: [shapefil.h:402](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L402)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [Repository: shapelib: SBNOpenDiskTree](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L402)


<a id="method-capi_f530265a350a0308"></a>
## `SBNSearchDiskTree`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `hSBN` | `const_SBNSearchHandle` | Open on-disk SBN spatial-index handle used to locate candidate shapes. † |
| `padfBoundsMin` | `const_double_ptr` | Minimum coordinates of the query or root bounding box, one per dimension. † |
| `padfBoundsMax` | `const_double_ptr` | Maximum coordinates of the query or root bounding box, one per dimension. † |
| `pnShapeCount` | `@int` | Receives the number of candidate shape identifiers returned by the spatial query. † |

```c
int SHPAPI_CALL1 ( * ) SBNSearchDiskTree ( const SBNSearchHandle hSBN , const double * padfBoundsMin , const double * padfBoundsMax , int * pnShapeCount )
```

**Native result:** `int SHPAPI_CALL1 ( * )`.

**Call form `SBNSearchDiskTree`:** the extracted source declaration is unresolved; result: parenthesized declarator has no target

**C implementation:** [sbnsearch.c:858](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fsbnsearch.c&lang=en#line-858)

Source: [shapefil.h:408](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L408)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [Repository: shapelib: SBNSearchDiskTree](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L408)


<a id="method-capi_791a9652eb0b7669"></a>
## `SBNSearchDiskTreeInteger`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `hSBN` | `const_SBNSearchHandle` | Open on-disk SBN spatial-index handle used to locate candidate shapes. † |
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

Source: [shapefil.h:413](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L413)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [Repository: shapelib: SBNSearchDiskTreeInteger](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L413)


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

**Call shape [`SBNSearchFreeIds`](../geo.lm2#L5355):**

```lm2
geo\shapelib\SBNSearchFreeIds(input_panShapeId)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sbnsearch.c:1015](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fsbnsearch.c&lang=en#line-1015)

Source: [shapefil.h:417](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L417)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [Repository: shapelib: SBNSearchFreeIds](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L417)


<a id="method-capi_37a064636768b6f6"></a>
## `SHPCheckBoundsOverlap`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const_double_ptr` | Minimum coordinate vector of one of the two compared bounding boxes. † |
| `arg2` | `const_double_ptr` | Maximum coordinate vector of one of the two compared bounding boxes. † |
| `arg3` | `const_double_ptr` | Minimum coordinate vector of one of the two compared bounding boxes. † |
| `arg4` | `const_double_ptr` | Maximum coordinate vector of one of the two compared bounding boxes. † |
| `arg5` | `int` | Number of coordinate dimensions used by the bounding boxes. † |

**LMX result type:** `int`.

```c
int SHPAPI_CALL SHPCheckBoundsOverlap ( const double * , const double * , const double * , const double * , int )
```

**Native result:** `int`.

**Call shape [`SHPCheckBoundsOverlap`](../geo.lm2#L5266):**

```lm2
geo\shapelib\SHPCheckBoundsOverlap(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [shptree.c:240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshptree.c&lang=en#line-240)

Source: [shapefil.h:374](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L374) · [shptree.c:240](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/shapelib/shptree.c#L240)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [Repository: shapelib: SHPCheckBoundsOverlap](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L374)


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

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: Имена и поля/координаты задаются аргументами; SHP/DBF fixtures не включены.

**Call shape [`SHPClose`](../geo.lm2#L4539):**

```lm2
geo\shapelib\SHPClose(input_hSHP)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [shpopen.c:896](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshpopen.c&lang=en#line-896)

Source: [shapefil.h:316](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L316) · [shprewind.c:56](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/shapelib/shprewind.c#L56)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [Repository: shapelib: SHPClose](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L316)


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

**Call shape [`SHPCloseDiskTree`](../geo.lm2#L4583):**

```lm2
geo\shapelib\SHPCloseDiskTree(input_hDiskTree)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [shptree.c:704](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshptree.c&lang=en#line-704)

Source: [shapefil.h:386](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L386)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [Repository: shapelib: SHPCloseDiskTree](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L386)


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

**Call shape [`SHPComputeExtents`](../geo.lm2#L5327):**

```lm2
geo\shapelib\SHPComputeExtents(input_psObject)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [shpopen.c:1203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshpopen.c&lang=en#line-1203)

Source: [shapefil.h:304](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L304)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [Repository: shapelib: SHPComputeExtents](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L304)


<a id="method-capi_11a4e0339e3e6710"></a>
## `SHPCreate`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pszShapeFile` | `const_char_ptr` | Filesystem base path of the shapefile geometry dataset. † |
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

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: Имена и поля/координаты задаются аргументами; SHP/DBF fixtures не включены.

**Call shape [`SHPCreate`](../geo.lm2#L5211):**

```lm2
geo\shapelib\SHPCreate(input_pszShapeFile input_nShapeType)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [shpopen.c:992](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshpopen.c&lang=en#line-992)

Source: [shapefil.h:292](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L292) · [shprewind.c:52](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/shapelib/shprewind.c#L52)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [Repository: shapelib: SHPCreate](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L292)


<a id="method-capi_7eeca180b22e557a"></a>
## `SHPCreateLL`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pszShapeFile` | `const_char_ptr` | Filesystem base path of the shapefile geometry dataset. † |
| `nShapeType` | `int` | Geometry type code, such as point, polyline, polygon or multipatch. † |
| `psHooks` | `@const_SAHooks` | Custom file-I/O, numeric-conversion and diagnostic hooks used to access the dataset. † |

**LMX result type:** `SHPHandle`.

```c
SHPHandle SHPAPI_CALL SHPCreateLL ( const char * pszShapeFile , int nShapeType , const SAHooks * psHooks )
```

**Native result:** `SHPHandle`.

**Call shape [`SHPCreateLL`](../geo.lm2#L5225):**

```lm2
geo\shapelib\SHPCreateLL(input_pszShapeFile input_nShapeType input_psHooks)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [shpopen.c:1008](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshpopen.c&lang=en#line-1008)

Source: [shapefil.h:293](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L293)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [Repository: shapelib: SHPCreateLL](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L293)


<a id="method-capi_b3659026b8636f48"></a>
## `SHPCreateObject`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `nSHPType` | `int` | Geometry type code, such as point, polyline, polygon or multipatch. † |
| `nShapeId` | `int` | Shape record identifier stored in the created geometry object. † |
| `nParts` | `int` | Number of constituent parts or rings in the geometry. † |
| `panPartStart` | `const_int_ptr` | Vertex-array starting index of each geometry part. † |
| `panPartType` | `const_int_ptr` | Type code of each geometry part, particularly for multipatch objects. † |
| `nVertices` | `int` | Total number of vertices in the supplied coordinate arrays. † |
| `padfX` | `const_double_ptr` | Array of horizontal X coordinates, one per vertex. † |
| `padfY` | `const_double_ptr` | Array of vertical Y coordinates, one per vertex. † |
| `padfZ` | `const_double_ptr` | Optional array of elevation Z coordinates, one per vertex. † |
| `padfM` | `const_double_ptr` | Optional array of per-vertex measure values. † |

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

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: Имена и поля/координаты задаются аргументами; SHP/DBF fixtures не включены.

**C implementation:** [shpopen.c:1238](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshpopen.c&lang=en#line-1238)

Source: [shapefil.h:306](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L306) · [shpadd.c:132](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/shapelib/shpadd.c#L132)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [Repository: shapelib: SHPCreateObject](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L306)


<a id="method-capi_0566945f89c56218"></a>
## `SHPCreateSimpleObject`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `nSHPType` | `int` | Geometry type code, such as point, polyline, polygon or multipatch. † |
| `nVertices` | `int` | Total number of vertices in the supplied coordinate arrays. † |
| `padfX` | `const_double_ptr` | Array of horizontal X coordinates, one per vertex. † |
| `padfY` | `const_double_ptr` | Array of vertical Y coordinates, one per vertex. † |
| `padfZ` | `const_double_ptr` | Optional array of elevation Z coordinates, one per vertex. † |

```c
SHPObject SHPAPI_CALL1 ( * ) SHPCreateSimpleObject ( int nSHPType , int nVertices , const double * padfX , const double * padfY , const double * padfZ )
```

**Native result:** `SHPObject SHPAPI_CALL1 ( * )`.

**Call form `SHPCreateSimpleObject`:** the extracted source declaration is unresolved; result: parenthesized declarator has no target

**C implementation:** [shpopen.c:1376](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshpopen.c&lang=en#line-1376)

Source: [shapefil.h:311](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L311)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [Repository: shapelib: SHPCreateSimpleObject](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L311)


<a id="method-capi_31ecc794d54302bf"></a>
## `SHPCreateTree`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `hSHP` | `SHPHandle` | Opened Shapefile geometry dataset. † |
| `nDimension` | `int` | Number of coordinate dimensions used by the bounding boxes. † |
| `nMaxDepth` | `int` | Maximum subdivision depth of the spatial search tree. † |
| `padfBoundsMin` | `const_double_ptr` | Minimum coordinates of the query or root bounding box, one per dimension. † |
| `padfBoundsMax` | `const_double_ptr` | Maximum coordinates of the query or root bounding box, one per dimension. † |

```c
SHPTree SHPAPI_CALL1 ( * ) SHPCreateTree ( SHPHandle hSHP , int nDimension , int nMaxDepth , const double * padfBoundsMin , const double * padfBoundsMax )
```

**Native result:** `SHPTree SHPAPI_CALL1 ( * )`.

**Call form `SHPCreateTree`:** the extracted source declaration is unresolved; result: parenthesized declarator has no target

**C implementation:** [shptree.c:80](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshptree.c&lang=en#line-80)

Source: [shapefil.h:361](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L361)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [Repository: shapelib: SHPCreateTree](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L361)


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

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: Имена и поля/координаты задаются аргументами; SHP/DBF fixtures не включены.

**Call shape [`SHPDestroyObject`](../geo.lm2#L5332):**

```lm2
geo\shapelib\SHPDestroyObject(input_psObject)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [shpopen.c:2859](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshpopen.c&lang=en#line-2859)

Source: [shapefil.h:303](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L303) · [shprewind.c:72](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/shapelib/shprewind.c#L72)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [Repository: shapelib: SHPDestroyObject](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L303)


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

**Call shape [`SHPDestroyTree`](../geo.lm2#L5341):**

```lm2
geo\shapelib\SHPDestroyTree(input_hTree)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [shptree.c:227](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshptree.c&lang=en#line-227)

Source: [shapefil.h:363](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L363)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [Repository: shapelib: SHPDestroyTree](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L363)


<a id="method-capi_9b7c26a8f172ed1b"></a>
## `SHPGetInfo`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `hSHP` | `const_SHPHandle` | Opened Shapefile geometry dataset. † |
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

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: Имена и поля/координаты задаются аргументами; SHP/DBF fixtures не включены.

**Call shape [`SHPGetInfo`](../geo.lm2#L5130):**

```lm2
geo\shapelib\SHPGetInfo(input_hSHP input_pnEntities input_pnShapeType input_padfMinBound input_padfMaxBound)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [shpopen.c:963](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshpopen.c&lang=en#line-963)

Source: [shapefil.h:295](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L295) · [shprewind.c:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/shapelib/shprewind.c#L47)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [Repository: shapelib: SHPGetInfo](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L295)


<a id="method-capi_b18d30bf83dba872"></a>
## `SHPOpen`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pszShapeFile` | `const_char_ptr` | Filesystem base path of the shapefile geometry dataset. † |
| `pszAccess` | `const_char_ptr` | File-access mode selecting reading or updating of the dataset. † |

**LMX result type:** `SHPHandle`.

```c
SHPHandle SHPAPI_CALL SHPOpen ( const char * pszShapeFile , const char * pszAccess )
```

will be NULL as it is not necessary to keep the SHX file open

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

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: Имена и поля/координаты задаются аргументами; SHP/DBF fixtures не включены.

**Call shape [`SHPOpen`](../geo.lm2#L4723):**

```lm2
geo\shapelib\SHPOpen(input_pszShapeFile input_pszAccess)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [shpopen.c:225](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshpopen.c&lang=en#line-225)

Source: [shapefil.h:272](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L272) · [shapefil.h:273](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L273) · [shprewind.c:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/shapelib/shprewind.c#L35)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [Repository: shapelib: SHPOpen](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L273)


<a id="method-capi_8a06921562df298b"></a>
## `SHPOpenDiskTree`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pszQIXFilename` | `const_char_ptr` | Filesystem path of the QIX spatial-index file. † |
| `psHooks` | `@const_SAHooks` | Custom file-I/O, numeric-conversion and diagnostic hooks used to access the dataset. † |

**LMX result type:** `SHPTreeDiskHandle`.

```c
SHPTreeDiskHandle SHPAPI_CALL SHPOpenDiskTree ( const char * pszQIXFilename , const SAHooks * psHooks )
```

**Native result:** `SHPTreeDiskHandle`.

**Call shape [`SHPOpenDiskTree`](../geo.lm2#L5237):**

```lm2
geo\shapelib\SHPOpenDiskTree(input_pszQIXFilename input_psHooks)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [shptree.c:674](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshptree.c&lang=en#line-674)

Source: [shapefil.h:383](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L383)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [Repository: shapelib: SHPOpenDiskTree](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L383)


<a id="method-capi_8937de5c81c6209b"></a>
## `SHPOpenLL`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pszShapeFile` | `const_char_ptr` | Filesystem base path of the shapefile geometry dataset. † |
| `pszAccess` | `const_char_ptr` | File-access mode selecting reading or updating of the dataset. † |
| `psHooks` | `@const_SAHooks` | Custom file-I/O, numeric-conversion and diagnostic hooks used to access the dataset. † |

**LMX result type:** `SHPHandle`.

```c
SHPHandle SHPAPI_CALL SHPOpenLL ( const char * pszShapeFile , const char * pszAccess , const SAHooks * psHooks )
```

**Native result:** `SHPHandle`.

**Call shape [`SHPOpenLL`](../geo.lm2#L5170):**

```lm2
geo\shapelib\SHPOpenLL(input_pszShapeFile input_pszAccess input_psHooks)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [shpopen.c:259](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshpopen.c&lang=en#line-259)

Source: [shapefil.h:275](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L275)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [Repository: shapelib: SHPOpenLL](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L275)


<a id="method-capi_8c58646909f7a763"></a>
## `SHPOpenLLEx`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pszShapeFile` | `const_char_ptr` | Filesystem base path of the shapefile geometry dataset. † |
| `pszAccess` | `const_char_ptr` | File-access mode selecting reading or updating of the dataset. † |
| `psHooks` | `@const_SAHooks` | Custom file-I/O, numeric-conversion and diagnostic hooks used to access the dataset. † |
| `bRestoreSHX` | `int` | Nonzero allows rebuilding a missing or damaged SHX index from geometry records. † |

**LMX result type:** `SHPHandle`.

```c
SHPHandle SHPAPI_CALL SHPOpenLLEx ( const char * pszShapeFile , const char * pszAccess , const SAHooks * psHooks , int bRestoreSHX )
```

**Native result:** `SHPHandle`.

**Call shape [`SHPOpenLLEx`](../geo.lm2#L5199):**

```lm2
geo\shapelib\SHPOpenLLEx(input_pszShapeFile input_pszAccess input_psHooks input_bRestoreSHX)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [shpopen.c:630](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshpopen.c&lang=en#line-630)

Source: [shapefil.h:278](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L278)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [Repository: shapelib: SHPOpenLLEx](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L278)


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

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: Имена и поля/координаты задаются аргументами; SHP/DBF fixtures не включены.

**C implementation:** [shpopen.c:2828](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshpopen.c&lang=en#line-2828)

Source: [shapefil.h:320](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L320) · [shpdump.c:134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/shapelib/shpdump.c#L134)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [Repository: shapelib: SHPPartTypeName](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L320)


<a id="method-capi_2fe98898c5771bee"></a>
## `SHPReadObject`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `hSHP` | `const_SHPHandle` | Opened Shapefile geometry dataset. † |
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

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: Имена и поля/координаты задаются аргументами; SHP/DBF fixtures не включены.

**C implementation:** [shpopen.c:1963](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshpopen.c&lang=en#line-1963)

Source: [shapefil.h:299](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L299) · [shprewind.c:68](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/shapelib/shprewind.c#L68)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [Repository: shapelib: SHPReadObject](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L299)


<a id="method-capi_55725f896c611139"></a>
## `SHPRestoreSHX`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pszShapeFile` | `const_char_ptr` | Filesystem base path of the shapefile geometry dataset. † |
| `pszAccess` | `const_char_ptr` | File-access mode selecting reading or updating of the dataset. † |
| `psHooks` | `@const_SAHooks` | Custom file-I/O, numeric-conversion and diagnostic hooks used to access the dataset. † |

**LMX result type:** `int`.

```c
int SHPAPI_CALL SHPRestoreSHX ( const char * pszShapeFile , const char * pszAccess , const SAHooks * psHooks )
```

**Native result:** `int`.

**Call shape [`SHPRestoreSHX`](../geo.lm2#L5183):**

```lm2
geo\shapelib\SHPRestoreSHX(input_pszShapeFile input_pszAccess input_psHooks)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [shpopen.c:653](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshpopen.c&lang=en#line-653)

Source: [shapefil.h:282](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L282)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [Repository: shapelib: SHPRestoreSHX](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L282)


<a id="method-capi_25914c3275f012fe"></a>
## `SHPRewindObject`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `hSHP` | `const_SHPHandle` | Opened Shapefile geometry dataset. † |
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

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: Имена и поля/координаты задаются аргументами; SHP/DBF fixtures не включены.

**Call shape [`SHPRewindObject`](../geo.lm2#L5113):**

```lm2
geo\shapelib\SHPRewindObject(input_hSHP input_psObject)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [shpopen.c:2999](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshpopen.c&lang=en#line-2999)

Source: [shapefil.h:314](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L314) · [shprewind.c:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/shapelib/shprewind.c#L69)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [Repository: shapelib: SHPRewindObject](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L314)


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

Source: [shapefil.h:378](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L378)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [Repository: shapelib: SHPSearchDiskTree](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L378)


<a id="method-capi_1e152f7c09b5ebbe"></a>
## `SHPSearchDiskTreeEx`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `hDiskTree` | `const_SHPTreeDiskHandle` | Open disk-backed QIX spatial-index handle. † |
| `padfBoundsMin` | `@double` | Minimum coordinates of the query or root bounding box, one per dimension. † |
| `padfBoundsMax` | `@double` | Maximum coordinates of the query or root bounding box, one per dimension. † |
| `pnShapeCount` | `@int` | Receives the number of candidate shape identifiers returned by the spatial query. † |

```c
int SHPAPI_CALL1 ( * ) SHPSearchDiskTreeEx ( const SHPTreeDiskHandle hDiskTree , double * padfBoundsMin , double * padfBoundsMax , int * pnShapeCount )
```

**Native result:** `int SHPAPI_CALL1 ( * )`.

**Call form `SHPSearchDiskTreeEx`:** the extracted source declaration is unresolved; result: parenthesized declarator has no target

**C implementation:** [shptree.c:911](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshptree.c&lang=en#line-911)

Source: [shapefil.h:389](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L389)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [Repository: shapelib: SHPSearchDiskTreeEx](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L389)


<a id="method-capi_a0282fee59cb9890"></a>
## `SHPSetFastModeReadObject`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `hSHP` | `SHPHandle` | Opened Shapefile geometry dataset. † |
| `bFastMode` | `int` | Nonzero enables reuse of an internal geometry object during reading. † |

```c
void SHPAPI_CALL SHPSetFastModeReadObject ( SHPHandle hSHP , int bFastMode )
```

type. It is illegal to free at hand any of the pointer members of the SHPObject structure

**Native result:** `void`.

**Call shape [`SHPSetFastModeReadObject`](../geo.lm2#L5009):**

```lm2
geo\shapelib\SHPSetFastModeReadObject(input_hSHP input_bFastMode)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [shpopen.c:942](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshpopen.c&lang=en#line-942)

Source: [shpopen.c:941](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shpopen.c#L941) · [shapefil.h:289](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L289) · [shapefil.h:290](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L290)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [Repository: shapelib: SHPSetFastModeReadObject](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L290)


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

**Call shape [`SHPTreeAddShapeId`](../geo.lm2#L5304):**

```lm2
geo\shapelib\SHPTreeAddShapeId(input_hTree input_psObject)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [shptree.c:488](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshptree.c&lang=en#line-488)

Source: [shapefil.h:367](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L367)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [Repository: shapelib: SHPTreeAddShapeId](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L367)


<a id="method-capi_d3c56df7173035f8"></a>
## `SHPTreeFindLikelyShapes`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `hTree` | `@const_SHPTree` | In-memory spatial tree retaining bounding boxes and shape identifiers. † |
| `padfBoundsMin` | `@double` | Minimum coordinates of the query or root bounding box, one per dimension. † |
| `padfBoundsMax` | `@double` | Maximum coordinates of the query or root bounding box, one per dimension. † |
| `arg4` | `@int` | Receives the number of candidate shape identifiers returned by the spatial query. † |

```c
int SHPAPI_CALL1 ( * ) SHPTreeFindLikelyShapes ( const SHPTree * hTree , double * padfBoundsMin , double * padfBoundsMax , int * )
```

**Native result:** `int SHPAPI_CALL1 ( * )`.

**Call form `SHPTreeFindLikelyShapes`:** the extracted source declaration is unresolved; result: parenthesized declarator has no target

**C implementation:** [shptree.c:570](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshptree.c&lang=en#line-570)

Source: [shapefil.h:372](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L372) · [shptree.c:570](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/shapelib/shptree.c#L570)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [Repository: shapelib: SHPTreeFindLikelyShapes](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L372)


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

**Call shape [`SHPTreeTrimExtraNodes`](../geo.lm2#L5346):**

```lm2
geo\shapelib\SHPTreeTrimExtraNodes(input_hTree)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [shptree.c:659](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshptree.c&lang=en#line-659)

Source: [shapefil.h:369](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L369)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [Repository: shapelib: SHPTreeTrimExtraNodes](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L369)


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

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: Имена и поля/координаты задаются аргументами; SHP/DBF fixtures не включены.

**C implementation:** [shpopen.c:2773](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshpopen.c&lang=en#line-2773)

Source: [shapefil.h:319](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L319) · [shpdump.c:76](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/shapelib/shpdump.c#L76)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [Repository: shapelib: SHPTypeName](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L319)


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

**Call shape [`SHPWriteHeader`](../geo.lm2#L4544):**

```lm2
geo\shapelib\SHPWriteHeader(input_hSHP)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [shpopen.c:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshpopen.c&lang=en#line-62)

Source: [shapefil.h:317](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L317)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [Repository: shapelib: SHPWriteHeader](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L317)


<a id="method-capi_230f57fb958e9660"></a>
## `SHPWriteObject`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `hSHP` | `SHPHandle` | Opened Shapefile geometry dataset. † |
| `iShape` | `int` | Geometry record index to replace, or -1 to append a new record. † |
| `psObject` | `@const_SHPObject` | Shapefile geometry object with vertices and part boundaries. † |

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

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: Имена и поля/координаты задаются аргументами; SHP/DBF fixtures не включены.

**Call shape [`SHPWriteObject`](../geo.lm2#L5023):**

```lm2
geo\shapelib\SHPWriteObject(input_hSHP input_iShape input_psObject)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [shpopen.c:1390](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshpopen.c&lang=en#line-1390)

Source: [shapefil.h:300](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L300) · [shprewind.c:71](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/shapelib/shprewind.c#L71)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [Repository: shapelib: SHPWriteObject](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L300)


<a id="method-capi_4f9b22497cf685ed"></a>
## `SHPWriteTree`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `hTree` | `@SHPTree` | In-memory spatial tree retaining bounding boxes and shape identifiers. † |
| `pszFilename` | `const_char_ptr` | Destination path for the serialized spatial tree. † |

**LMX result type:** `int`.

```c
int SHPAPI_CALL SHPWriteTree ( SHPTree * hTree , const char * pszFilename )
```

**Native result:** `int`.

**Call shape [`SHPWriteTree`](../geo.lm2#L5278):**

```lm2
geo\shapelib\SHPWriteTree(input_hTree input_pszFilename)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [shptree.c:1042](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshptree.c&lang=en#line-1042)

Source: [shapefil.h:365](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L365)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [Repository: shapelib: SHPWriteTree](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L365)


<a id="method-capi_82676b43bf6f6f65"></a>
## `SHPWriteTreeLL`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `hTree` | `@SHPTree` | In-memory spatial tree retaining bounding boxes and shape identifiers. † |
| `pszFilename` | `const_char_ptr` | Destination path for the serialized spatial tree. † |
| `psHooks` | `@const_SAHooks` | Custom file-I/O, numeric-conversion and diagnostic hooks used to access the dataset. † |

**LMX result type:** `int`.

```c
int SHPAPI_CALL SHPWriteTreeLL ( SHPTree * hTree , const char * pszFilename , const SAHooks * psHooks )
```

**Native result:** `int`.

**Call shape [`SHPWriteTreeLL`](../geo.lm2#L5292):**

```lm2
geo\shapelib\SHPWriteTreeLL(input_hTree input_pszFilename input_psHooks)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [shptree.c:1055](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshptree.c&lang=en#line-1055)

Source: [shapefil.h:393](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L393)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [Repository: shapelib: SHPWriteTreeLL](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L393)
